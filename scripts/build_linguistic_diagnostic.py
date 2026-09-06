#!/usr/bin/env python3
"""Build a review-first diagnostic set from linguistic reference evidence.

The linguistic extraction package is source-backed, but every supplied pair is
still marked ``needs_native_review`` and ``training_ready_gold=false``.  This
builder therefore never creates train/validation/test splits.  It creates:

* a contamination-screened diagnostic candidate set for provisional testing;
* a quarantine set for source-flagged or previously seen sentences;
* a complete candidate copy for traceability;
* per-rule diagnostic slices; and
* a base-pair native-review sheet that can later drive an explicit promotion
  workflow.

All JSONL outputs remain ``quality_status=candidate`` and must not be used as a
gold benchmark or gold training data before native-speaker adjudication.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from garhwali_mt.io import read_jsonl, write_jsonl
from garhwali_mt.normalization import normalize_text

SOURCE_ID = "garhwali-linguistic-extraction-v1"
LICENSE_ID = "source-rights-and-native-review-required"
NOT_GOLD = "REFERENCE_EVIDENCE_ONLY_NOT_GOLD"
DEFAULT_SOURCE = Path(
    "data/garhwali_linguistic_extraction_v1/"
    "sentence_pairs_reference_enriched.jsonl"
)
DEFAULT_OUTPUT = Path(
    "data/garhwali_linguistic_extraction_v1/derived_diagnostic_v1"
)
DEFAULT_CONTAMINATION_JSONL = (Path("data/curated/v1/splits/train.jsonl"),)
DEFAULT_CONTAMINATION_CSV = (
    Path("data/curated/v2/garhwali_hindi_defensible_10k.csv"),
)
DEFAULT_MANUAL_FLAGS = Path(
    "data/garhwali_linguistic_extraction_v1/manual_audit_flags.json"
)


def compact_key(text: str) -> str:
    """Punctuation/whitespace-insensitive key for exact contamination checks."""

    normalized = normalize_text(text).casefold()
    return "".join(ch for ch in normalized if ch.isalnum())


def pair_key(hi: str, gbm: str) -> tuple[str, str]:
    return compact_key(hi), compact_key(gbm)


def read_reference_rows(path: Path) -> list[dict]:
    rows = list(read_jsonl(path))
    required = {"id", "hi", "gbm", "rules_used", "automatic_review_flags"}
    for index, row in enumerate(rows, start=1):
        missing = sorted(required - row.keys())
        if missing:
            raise ValueError(f"{path}:{index}: missing fields {missing}")
    return rows


def contamination_index(
    jsonl_paths: list[Path], csv_paths: list[Path]
) -> tuple[set[tuple[str, str]], dict[str, set[str]], dict[str, Counter]]:
    pairs: set[tuple[str, str]] = set()
    texts = {"hi": set(), "gbm": set()}
    counts: dict[str, Counter] = {}

    for path in jsonl_paths:
        counter = Counter()
        for row in read_jsonl(path):
            src_lang, tgt_lang = row.get("source_lang"), row.get("target_lang")
            if {src_lang, tgt_lang} != {"hi", "gbm"}:
                continue
            src = row.get("source_text_norm") or row.get("source_text_raw") or ""
            tgt = row.get("target_text_norm") or row.get("target_text_raw") or ""
            hi, gbm = (src, tgt) if src_lang == "hi" else (tgt, src)
            pairs.add(pair_key(hi, gbm))
            texts["hi"].add(compact_key(hi))
            texts["gbm"].add(compact_key(gbm))
            counter["rows"] += 1
        counts[str(path)] = counter

    for path in csv_paths:
        counter = Counter()
        with path.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                hi = row.get("hindi_devanagari") or row.get("hindi") or ""
                gbm = row.get("garhwali_devanagari") or row.get("garhwali") or ""
                if not hi or not gbm:
                    continue
                pairs.add(pair_key(hi, gbm))
                texts["hi"].add(compact_key(hi))
                texts["gbm"].add(compact_key(gbm))
                counter["rows"] += 1
        counts[str(path)] = counter

    return pairs, texts, counts


def quarantine_reasons(
    row: dict,
    known_pairs: set[tuple[str, str]],
    known_texts: dict[str, set[str]],
    manual_flags: dict[str, list[str]],
) -> list[str]:
    hi = normalize_text(row["hi"])
    gbm = normalize_text(row["gbm"])
    reasons = [f"source_flag:{flag}" for flag in row["automatic_review_flags"]]
    reasons.extend(f"manual_audit:{flag}" for flag in manual_flags.get(row["id"], []))
    if pair_key(hi, gbm) in known_pairs:
        reasons.append("exact_pair_contamination")
    if compact_key(hi) in known_texts["hi"]:
        reasons.append("hindi_side_contamination")
    if compact_key(gbm) in known_texts["gbm"]:
        reasons.append("garhwali_side_contamination")
    return sorted(set(reasons))


def read_manual_flags(path: Path | None) -> dict[str, list[str]]:
    if path is None:
        return {}
    payload = json.loads(path.read_text(encoding="utf-8"))
    result: dict[str, list[str]] = {}
    for item in payload.get("overrides", []):
        result[item["reference_id"]] = list(item.get("flags", []))
    return result


def make_record(row: dict, direction: str, reasons: list[str]) -> dict:
    hi = normalize_text(row["hi"])
    gbm = normalize_text(row["gbm"])
    if direction == "hi-gbm":
        source_lang, target_lang, source, target = "hi", "gbm", hi, gbm
    else:
        source_lang, target_lang, source, target = "gbm", "hi", gbm, hi
    content = hashlib.sha256(f"{source}\u241f{target}".encode("utf-8")).hexdigest()
    metadata = {
        "reference_id": row["id"],
        "rules_used": row.get("rules_used", []),
        "source_review_status": row.get("review_status"),
        "source_quality_role": row.get("quality_role"),
        "source_human_verified": bool(row.get("human_verified", False)),
        "source_training_ready_gold": bool(row.get("training_ready_gold", False)),
        "automatic_review_flags": row.get("automatic_review_flags", []),
        "quarantine_reasons": reasons,
        "diagnostic_eligible": not reasons,
        "near_duplicate_check": "not_performed_requires_review",
    }
    return {
        "pair_id": f"{row['id']}-{direction}",
        "direction": direction,
        "source_lang": source_lang,
        "target_lang": target_lang,
        "source_script": "Deva",
        "target_script": "Deva",
        "source_text_raw": row["hi"] if source_lang == "hi" else row["gbm"],
        "target_text_raw": row["gbm"] if target_lang == "gbm" else row["hi"],
        "source_text_norm": source,
        "target_text_norm": target,
        "content_hash": f"sha256:{content}",
        "split": "quarantine" if reasons else "diagnostic_candidate",
        "split_group": f"linguistic-reference:{row['id']}",
        "domain": row.get("domain"),
        "register": "unknown",
        "dialect": "unknown_needs_native_review",
        "region": None,
        "source_id": SOURCE_ID,
        "source_document_id": "sentence_pairs_reference_enriched",
        "source_segment_id": row["id"],
        "license_id": LICENSE_ID,
        "provenance_type": "unknown",
        "quality_status": "candidate",
        "orthography_status": "review_required",
        "pii_status": "review_required",
        "reviewer_id": None,
        "adjudicator_id": None,
        "fluency": None,
        "adequacy": None,
        "translator_id": None,
        "synthetic_model": None,
        "rules_used": row.get("rules_used", []),
        "evaluation_role": "provisional_diagnostic_not_gold",
        "training_eligible": False,
        "notes": json.dumps(metadata, ensure_ascii=False, sort_keys=True)
        + f" {NOT_GOLD}",
    }


def safe_rule_filename(rule: str) -> str:
    return re.sub(r"[^a-z0-9_-]+", "_", rule.casefold()).strip("_") or "unknown"


def write_review_sheet(path: Path, rows: list[dict], reasons_by_id: dict[str, list[str]]) -> None:
    fields = [
        "reference_id", "hindi_source", "garhwali_source", "domain", "rules_used",
        "automatic_review_flags", "quarantine_reasons", "decision",
        "corrected_hindi", "corrected_garhwali", "dialect_confirmed", "reviewer_id",
        "adequacy_1_to_5", "fluency_1_to_5", "review_notes",
    ]
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    "reference_id": row["id"],
                    "hindi_source": row["hi"],
                    "garhwali_source": row["gbm"],
                    "domain": row.get("domain", ""),
                    "rules_used": "|".join(row.get("rules_used", [])),
                    "automatic_review_flags": "|".join(row.get("automatic_review_flags", [])),
                    "quarantine_reasons": "|".join(reasons_by_id[row["id"]]),
                    "decision": "",
                    "corrected_hindi": "",
                    "corrected_garhwali": "",
                    "dialect_confirmed": "",
                    "reviewer_id": "",
                    "adequacy_1_to_5": "",
                    "fluency_1_to_5": "",
                    "review_notes": "",
                }
            )


def build(
    source: Path,
    output_dir: Path,
    contamination_jsonl: list[Path],
    contamination_csv: list[Path],
    manual_flags_path: Path | None = None,
) -> dict:
    rows = read_reference_rows(source)
    known_pairs, known_texts, indexed = contamination_index(
        contamination_jsonl, contamination_csv
    )
    manual_flags = read_manual_flags(manual_flags_path)
    reasons_by_id = {
        row["id"]: quarantine_reasons(row, known_pairs, known_texts, manual_flags)
        for row in rows
    }

    all_records: list[dict] = []
    clean_records: list[dict] = []
    quarantine_records: list[dict] = []
    slices: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        reasons = reasons_by_id[row["id"]]
        for direction in ("gbm-hi", "hi-gbm"):
            record = make_record(row, direction, reasons)
            all_records.append(record)
            if reasons:
                quarantine_records.append(record)
            else:
                clean_records.append(record)
                for rule in row.get("rules_used", []):
                    slices[rule].append(record)

    output_dir.mkdir(parents=True, exist_ok=True)
    write_jsonl(output_dir / "all_reference_candidates.jsonl", all_records)
    write_jsonl(output_dir / "diagnostic_candidates.jsonl", clean_records)
    write_jsonl(output_dir / "quarantine.jsonl", quarantine_records)
    slice_dir = output_dir / "rule_slices"
    slice_dir.mkdir(parents=True, exist_ok=True)
    for rule, records in sorted(slices.items()):
        write_jsonl(slice_dir / f"{safe_rule_filename(rule)}.jsonl", records)
    write_review_sheet(output_dir / "native_review_sheet.csv", rows, reasons_by_id)

    reason_counts = Counter(
        reason for reasons in reasons_by_id.values() for reason in reasons
    )
    report = {
        "dataset_name": "garhwali-linguistic-diagnostic-v1-candidate",
        "source": str(source),
        "status": "PROVISIONAL_DIAGNOSTIC_NOT_GOLD_NOT_TRAINING_DATA",
        "base_pairs": len(rows),
        "directional_records": len(all_records),
        "diagnostic_base_pairs": sum(not r for r in reasons_by_id.values()),
        "diagnostic_directional_records": len(clean_records),
        "quarantined_base_pairs": sum(bool(r) for r in reasons_by_id.values()),
        "quarantined_directional_records": len(quarantine_records),
        "source_flagged_base_pairs": sum(
            bool(row.get("automatic_review_flags")) for row in rows
        ),
        "manual_audit_flagged_base_pairs": sum(row["id"] in manual_flags for row in rows),
        "human_verified_base_pairs": sum(bool(row.get("human_verified")) for row in rows),
        "training_ready_gold_base_pairs": sum(
            bool(row.get("training_ready_gold")) for row in rows
        ),
        "reason_counts": dict(sorted(reason_counts.items())),
        "rule_slice_directional_records": {
            rule: len(records) for rule, records in sorted(slices.items())
        },
        "contamination_sources": {
            path: dict(counter) for path, counter in indexed.items()
        },
        "limitations": [
            "All references still require native-speaker review.",
            "Only compact-normalized exact contamination is screened automatically.",
            "Near-duplicate, semantic contamination, and source-rights review remain required.",
            "Metrics on this set are diagnostic and must not be reported as gold benchmark scores.",
        ],
    }
    (output_dir / "audit_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument(
        "--contamination-jsonl", type=Path, nargs="*",
        default=list(DEFAULT_CONTAMINATION_JSONL),
    )
    parser.add_argument(
        "--contamination-csv", type=Path, nargs="*",
        default=list(DEFAULT_CONTAMINATION_CSV),
    )
    parser.add_argument("--manual-flags", type=Path, default=DEFAULT_MANUAL_FLAGS)
    args = parser.parse_args()
    report = build(
        args.source,
        args.output_dir,
        list(args.contamination_jsonl),
        list(args.contamination_csv),
        args.manual_flags,
    )
    print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
