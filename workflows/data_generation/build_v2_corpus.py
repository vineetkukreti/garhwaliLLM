#!/usr/bin/env python3
"""Convert the ``data/curated/v2`` defensible-silver CSV into project JSONL splits.

The V2 drop (``garhwali_hindi_defensible_10k*.csv``) is a machine-screened
*silver* corpus: every row passed an automated grammar/semantic gate but
``human_verified`` is ``NO`` for all 10k rows, so nothing here may be written to
``data/curated/gold/``. Output lands in ``data/curated/v2/splits/`` and every row keeps
``quality_status: candidate`` plus an ``EXPERIMENTAL_TRAINING_ONLY_NOT_GOLD``
stamp, exactly like the other staging corpora.

Two things this script deliberately does:

1. **Regroups the splits by ``template_id``** (``--split-by template``, the
   default). The CSV's own ``split`` column puts every one of its 500 test rows
   in a template family that also appears in train, which is the leakage that
   made V1 report a meaningless BLEU of 93. Template-grouped splits give a
   held-out set the model has not seen the surface pattern of. Pass
   ``--split-by provided`` to honour the CSV column instead (only useful for
   reproducing the vendor's own numbers).
2. **Expands each pair into both directions** when ``direction_supported`` is
   ``both``, so one CSV row becomes a ``gbm-hi`` and a ``hi-gbm`` training row.
   Both directions of a pair stay in the same split.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from garhwali_mt.normalization import normalize_text  # noqa: E402

SOURCE_ID = "garhwali_hindi_defensible_v2"
NOT_GOLD = "EXPERIMENTAL_TRAINING_ONLY_NOT_GOLD"


def read_rows(path: Path) -> list[dict]:
    # utf-8-sig: the vendor CSVs carry a BOM on the id header.
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def group_key(row: dict, split_by: str) -> str:
    """Return the grouping key a row must not be split away from."""

    if split_by == "template":
        return row.get("template_id") or f"_notemplate:{row['id']}"
    return row["split"]


def assign_splits(
    rows: list[dict], *, val_frac: float, test_frac: float, seed: int
) -> dict[str, str]:
    """Assign whole template groups with per-domain validation/test coverage.

    Each template belongs to one domain in the canonical V2 input.  For every
    domain, a deterministic subset-sum selection chooses test and validation
    template families close to the requested row quotas.  This avoids the old
    random allocation's empty agriculture/travel test slices while preserving
    the hard invariant that a template family never spans splits.
    """

    groups: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        groups[group_key(row, "template")].append(row)

    domains: dict[str, list[str]] = defaultdict(list)
    for name, members in groups.items():
        member_domains = {row.get("domain") or "unknown" for row in members}
        if len(member_domains) != 1:
            raise ValueError(f"template {name!r} spans domains: {sorted(member_domains)}")
        domains[next(iter(member_domains))].append(name)

    def choose(names: list[str], target: int, salt: str) -> set[str]:
        """Return a nonempty group subset whose row count is nearest target."""

        ordered = sorted(names)
        random.Random(f"{seed}:{salt}").shuffle(ordered)
        possibilities: dict[int, tuple[str, ...]] = {0: ()}
        for name in ordered:
            size = len(groups[name])
            additions = {
                total + size: chosen + (name,)
                for total, chosen in list(possibilities.items())
            }
            for total, chosen in additions.items():
                possibilities.setdefault(total, chosen)
        nonempty = {total: chosen for total, chosen in possibilities.items() if chosen}
        if not nonempty:
            return set()
        best_total = min(nonempty, key=lambda total: (abs(total - target), total > target, total))
        return set(nonempty[best_total])

    assignment: dict[str, str] = {name: "train" for name in groups}
    for domain, names in sorted(domains.items()):
        domain_total = sum(len(groups[name]) for name in names)
        test_names = choose(names, max(1, round(domain_total * test_frac)), f"{domain}:test")
        remaining = [name for name in names if name not in test_names]
        validation_names = choose(
            remaining,
            max(1, round(domain_total * val_frac)),
            f"{domain}:validation",
        )
        for name in test_names:
            assignment[name] = "test"
        for name in validation_names:
            assignment[name] = "validation"
    return assignment


def remove_conflicting_sources(records: list[dict]) -> tuple[list[dict], list[dict]]:
    """Drop every directional source that maps to more than one target."""

    targets: dict[tuple[str, str], set[str]] = defaultdict(set)
    for record in records:
        key = (record["direction"], record["source_text_norm"])
        targets[key].add(record["target_text_norm"])
    conflicts = {key for key, values in targets.items() if len(values) > 1}
    removed = [
        record for record in records
        if (record["direction"], record["source_text_norm"]) in conflicts
    ]
    kept = [
        record for record in records
        if (record["direction"], record["source_text_norm"]) not in conflicts
    ]
    return kept, removed


def remove_ambiguous_base_rows(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    """Drop whole bilingual pairs participating in a one-to-many conflict.

    Dropping the complete base pair keeps the two directional views symmetric;
    retaining the reverse direction of a contradictory row would make the
    nominally 50:50 corpus harder to audit and reproduce.
    """

    gbm_targets: dict[str, set[str]] = defaultdict(set)
    hi_targets: dict[str, set[str]] = defaultdict(set)
    normalized: dict[str, tuple[str, str]] = {}
    for row in rows:
        gbm = normalize_text(row["garhwali_devanagari"])
        hi = normalize_text(row["hindi_devanagari"])
        normalized[row["id"]] = gbm, hi
        gbm_targets[gbm].add(hi)
        hi_targets[hi].add(gbm)
    bad_ids = {
        row_id
        for row_id, (gbm, hi) in normalized.items()
        if len(gbm_targets[gbm]) > 1 or len(hi_targets[hi]) > 1
    }
    return (
        [row for row in rows if row["id"] not in bad_ids],
        [row for row in rows if row["id"] in bad_ids],
    )


def make_record(row: dict, direction: str, split: str) -> dict:
    gbm = normalize_text(row["garhwali_devanagari"])
    hin = normalize_text(row["hindi_devanagari"])
    if direction == "gbm-hi":
        src_lang, tgt_lang, src, tgt = "gbm", "hi", gbm, hin
    else:
        src_lang, tgt_lang, src, tgt = "hi", "gbm", hin, gbm

    template = row.get("template_id") or ""
    content = hashlib.sha256(f"{src}\t{tgt}".encode("utf-8")).hexdigest()
    return {
        "pair_id": f"{row['id']}-{direction}",
        "base_pair_id": row["id"],
        "direction": direction,
        "source_lang": src_lang,
        "target_lang": tgt_lang,
        "source_script": "Deva",
        "target_script": "Deva",
        "source_text_raw": row["garhwali_devanagari"] if src_lang == "gbm" else row["hindi_devanagari"],
        "target_text_raw": row["hindi_devanagari"] if tgt_lang == "hi" else row["garhwali_devanagari"],
        "source_text_norm": src,
        "target_text_norm": tgt,
        "content_hash": f"sha256:{content}",
        "split": split,
        # Both directions of a pair — and every row of a template family —
        # share this group so build_splits.py can never separate them.
        "split_group": f"template:{template}" if template else f"pair:{row['id']}",
        "template_id": template or None,
        "domain": row.get("domain") or None,
        "sentence_type": row.get("sentence_type") or None,
        "difficulty": row.get("difficulty") or None,
        "rules_used": [rule for rule in row.get("source_rules", "").split(";") if rule],
        "quality_score": int(row["quality_score"]) if row.get("quality_score") else None,
        "validator_version": row.get("validator_version") or None,
        "semantic_gate": row.get("semantic_gate") or None,
        "review_status": row.get("review_status") or None,
        "register": "mixed",
        "dialect": row.get("dialect_label") or None,
        "region": None,
        "source_id": SOURCE_ID,
        "source_document_id": "garhwali_hindi_defensible_10k",
        "source_segment_id": row["id"],
        "license_id": "silver-review-required",
        "provenance_type": "synthetic_controlled_generation",
        # human_verified is NO for all 10k rows upstream. Nothing here is gold.
        "quality_status": "candidate",
        "orthography_status": "review_required",
        "pii_status": "review_required",
        "reviewer_id": None,
        "adjudicator_id": None,
        "fluency": None,
        "adequacy": None,
        "translator_id": "controlled_template_generator",
        "synthetic_model": "controlled_template_generator",
        "notes": json.dumps(
            {
                "quality_tier": row.get("quality_tier"),
                "human_verified": row.get("human_verified", "NO"),
                "template_id": template or None,
                "review_required": True,
            },
            ensure_ascii=False,
        )
        + f" {NOT_GOLD}",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/curated/v2/garhwali_hindi_defensible_10k.csv"),
        help="V2 CSV. The full 10k file carries template_id (needed for "
        "--split-by template); the *_training.csv variant does not.",
    )
    parser.add_argument("--output-dir", type=Path, default=Path("data/curated/v2/splits"))
    parser.add_argument(
        "--split-by", choices=("template", "provided"), default="template",
        help="template (default): regroup so no template family spans splits. "
        "provided: trust the CSV's split column (leaks templates into test).",
    )
    parser.add_argument("--val-frac", type=float, default=0.05)
    parser.add_argument("--test-frac", type=float, default=0.05)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--directions", default="both", choices=("both", "gbm-hi", "hi-gbm"),
        help="Which translation directions to emit per CSV row.",
    )
    args = parser.parse_args()

    input_rows = read_rows(args.input)
    if not input_rows:
        raise SystemExit(f"no rows in {args.input}")
    rows, rejected_base_rows = remove_ambiguous_base_rows(input_rows)

    has_template = bool(rows and rows[0].get("template_id"))
    split_by = args.split_by
    if split_by == "template" and not has_template:
        print(
            f"WARNING: {args.input.name} has no template_id column; falling back "
            "to --split-by provided. Use the full garhwali_hindi_defensible_10k.csv "
            "for template-grouped splits.",
            file=sys.stderr,
        )
        split_by = "provided"

    if split_by == "template":
        assignment = assign_splits(
            rows, val_frac=args.val_frac, test_frac=args.test_frac, seed=args.seed
        )
        split_of = {r["id"]: assignment[group_key(r, "template")] for r in rows}
    else:
        split_of = {r["id"]: r["split"] for r in rows}

    directions = ("gbm-hi", "hi-gbm") if args.directions == "both" else (args.directions,)
    buckets: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        supported = (row.get("direction_supported") or "both").strip()
        for direction in directions:
            if supported != "both" and supported != direction:
                continue
            buckets[split_of[row["id"]]].append(make_record(row, direction, split_of[row["id"]]))

    # Detect contradictions globally, before split boundaries can hide them.
    # A repeated source with two targets is unsafe even if templates assigned
    # the two rows to different partitions.
    _, globally_removed = remove_conflicting_sources(
        [record for records in buckets.values() for record in records]
    )
    conflict_keys = {
        (record["direction"], record["source_text_norm"])
        for record in globally_removed
    }
    conflict_report: dict[str, list[dict]] = {}
    for split in ("train", "validation", "test"):
        records = buckets.get(split, [])
        removed = [
            record for record in records
            if (record["direction"], record["source_text_norm"]) in conflict_keys
        ]
        buckets[split] = [
            record for record in records
            if (record["direction"], record["source_text_norm"]) not in conflict_keys
        ]
        conflict_report[split] = [
            {
                "pair_id": record["pair_id"],
                "direction": record["direction"],
                "source_text_norm": record["source_text_norm"],
                "target_text_norm": record["target_text_norm"],
            }
            for record in removed
        ]

    args.output_dir.mkdir(parents=True, exist_ok=True)
    for split in ("train", "validation", "test"):
        path = args.output_dir / f"{split}.jsonl"
        records = buckets.get(split, [])
        with path.open("w", encoding="utf-8") as handle:
            for record in records:
                handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
        print(f"{path}: {len(records)} rows")

    def distributions(records: list[dict]) -> dict:
        return {
            "records": len(records),
            "base_pairs": len({record["base_pair_id"] for record in records}),
            "templates": len({record["template_id"] for record in records}),
            "directions": dict(sorted(Counter(record["direction"] for record in records).items())),
            "domains": dict(sorted(Counter(record.get("domain") for record in records).items())),
            "rules": dict(sorted(Counter(rule for record in records for rule in record["rules_used"]).items())),
            "sentence_types": dict(sorted(Counter(record.get("sentence_type") for record in records).items())),
        }

    report = {
        "input": str(args.input),
        "split_by": split_by,
        "seed": args.seed,
        "requested_fractions": {"validation": args.val_frac, "test": args.test_frac},
        "input_base_pairs": len(input_rows),
        "accepted_base_pairs": len(rows),
        "rejected_ambiguous_base_pairs": len(rejected_base_rows),
        "rejected_ambiguous_pair_ids": sorted(row["id"] for row in rejected_base_rows),
        "splits": {split: distributions(buckets.get(split, [])) for split in ("train", "validation", "test")},
        "removed_conflicting_records": {
            split: len(records) for split, records in conflict_report.items()
        },
        "conflicts": conflict_report,
        "status": NOT_GOLD,
    }
    (args.output_dir / "split_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    if split_by == "template":
        train_templates = {
            r["split_group"] for r in buckets["train"]
        }
        for split in ("validation", "test"):
            shared = sum(r["split_group"] in train_templates for r in buckets.get(split, []))
            print(f"{split} rows sharing a train template: {shared} (want 0)")
    else:
        print(
            "NOTE: --split-by provided keeps the vendor splits; its test set "
            "shares template families with train, so its scores are optimistic."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
