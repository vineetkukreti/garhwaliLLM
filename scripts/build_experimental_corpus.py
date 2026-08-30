#!/usr/bin/env python3
"""Merge review-required Devanagari candidates into an experimental corpus."""

from __future__ import annotations

import argparse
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


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, action="append", default=[])
    parser.add_argument("--output", type=Path, default=Path("data/staging/experimental_hi_gbm_corpus.jsonl"))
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
            output["split_group"] = output.get("pair_id") or output["content_hash"]
            notes = output.get("notes") or ""
            if "EXPERIMENTAL_TRAINING_ONLY_NOT_GOLD" not in notes:
                output["notes"] = f"{notes} EXPERIMENTAL_TRAINING_ONLY_NOT_GOLD".strip()
            records.append(output)

    write_jsonl(args.output, records)
    print(f"Wrote {len(records)} experimental Devanagari records to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
