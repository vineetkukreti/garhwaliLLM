#!/usr/bin/env python3
"""Merge review-required Devanagari candidates into an experimental corpus."""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from pathlib import Path

from garhwali_mt.io import read_jsonl, write_jsonl


DEFAULT_INPUTS = [
    Path("data/staging/annotations.jsonl"),
    Path("data/staging/synthetic_hi_gbm.jsonl"),
    Path("data/staging/ai_seed_hi_gbm_candidates.jsonl"),
    Path("data/staging/ai_3000_hi_gbm_candidates.jsonl"),
    Path("data/staging/ai_family_1000_hi_gbm_candidates.jsonl"),
]
LEXICON_INPUTS = [
    Path("data/staging/docx_glossary_gbm_hi_candidates.jsonl"),
]


def usable_for_text_experiment(record: dict) -> bool:
    if record.get("direction") not in {"hi-gbm", "gbm-hi"}:
        return False
    if record.get("source_script") != "Deva" or record.get("target_script") != "Deva":
        return False
    return bool(record.get("source_text_norm") and record.get("target_text_norm"))


def pair_split_group(record: dict) -> str:
    """Group both translation directions of one sentence pair together.

    ``pair_id`` embeds the direction (``...-hi-gbm`` / ``...-gbm-hi``), so using
    it as the split group put ``hi-gbm`` in train and its ``gbm-hi`` twin in
    validation.  Keying on the *unordered* text pair keeps both directions --
    and cross-source duplicates of the same pair -- in the same split.
    """
    key = "\x1f".join(
        sorted((record["source_text_norm"], record["target_text_norm"]))
    )
    return "pair:" + hashlib.sha256(key.encode("utf-8")).hexdigest()[:16]


def conflict_key(record: dict) -> tuple[str, str]:
    """Rows with the same source and direction should not teach different targets."""
    return (record["direction"], record["source_text_norm"])


def remove_ambiguous_training_rows(records: list[dict]) -> tuple[list[dict], Counter[str]]:
    """Drop rows that are exact copies or contradictory for supervised MT training."""
    target_sets: dict[tuple[str, str], set[str]] = {}
    for record in records:
        target_sets.setdefault(conflict_key(record), set()).add(record["target_text_norm"])

    conflicting_sources = {
        key for key, targets in target_sets.items() if len(targets) > 1
    }

    kept = []
    counts: Counter[str] = Counter()
    for record in records:
        if record["source_text_norm"] == record["target_text_norm"]:
            counts["dropped_identical_source_target"] += 1
            continue
        if conflict_key(record) in conflicting_sources:
            counts["dropped_conflicting_source_target"] += 1
            continue
        kept.append(record)

    return kept, counts


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, action="append", default=[])
    parser.add_argument("--output", type=Path, default=Path("data/curated/v1/experimental_hi_gbm_corpus.jsonl"))
    parser.add_argument("--include-lexicon", action="store_true")
    args = parser.parse_args()

    inputs = args.input or DEFAULT_INPUTS
    if args.include_lexicon:
        inputs = inputs + LEXICON_INPUTS
    records = []
    seen_pairs: set[tuple[str, str, str]] = set()
    for path in inputs:
        if not path.exists():
            continue
        for record in read_jsonl(path):
            if not usable_for_text_experiment(record):
                continue
            key = (
                record["direction"],
                record["source_text_norm"],
                record["target_text_norm"],
            )
            if key in seen_pairs:
                continue
            seen_pairs.add(key)
            output = dict(record)
            output["split_group"] = pair_split_group(record)
            notes = output.get("notes") or ""
            if "EXPERIMENTAL_TRAINING_ONLY_NOT_GOLD" not in notes:
                output["notes"] = f"{notes} EXPERIMENTAL_TRAINING_ONLY_NOT_GOLD".strip()
            records.append(output)

    records, quality_counts = remove_ambiguous_training_rows(records)

    write_jsonl(args.output, records)
    print(f"Wrote {len(records)} experimental Devanagari records to {args.output}")
    if quality_counts:
        print(dict(quality_counts))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
