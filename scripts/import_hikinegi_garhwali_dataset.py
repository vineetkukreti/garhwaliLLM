#!/usr/bin/env python3
"""Import hikinegi/Garhwali-Dataset as quarantined en->gbm candidates.

The Hugging Face dataset is small and has no license metadata in the dataset
API response. Keep these records out of gold training until permission/source
rights are verified.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from garhwali_mt.io import read_jsonl, sha256_text, write_jsonl
from garhwali_mt.normalization import normalize_text
from garhwali_mt.quality import pair_warnings


def _compact(value: dict) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def make_record(row: dict, index: int) -> dict:
    source = normalize_text(row["instruction"])
    target = normalize_text(row["output"])
    record = {
        "pair_id": f"hikinegi-garhwali-dataset-{index:04d}",
        "source_text_raw": row["instruction"],
        "source_text_norm": source,
        "target_text_raw": row["output"],
        "target_text_norm": target,
        "source_lang": "en",
        "target_lang": "gbm",
        "source_script": "Latn",
        "target_script": "Latn",
        "direction": "en-gbm",
        "dialect": None,
        "region": None,
        "domain": "daily_conversation",
        "register": "informal",
        "source_id": "hikinegi-garhwali-dataset",
        "source_document_id": "train.jsonl",
        "source_segment_id": str(index),
        "license_id": "unknown-hf-dataset-license-review-required",
        "provenance_type": "unknown",
        "synthetic_model": None,
        "translator_id": "hikinegi",
        "reviewer_id": None,
        "adjudicator_id": None,
        "quality_status": "candidate",
        "adequacy": None,
        "fluency": None,
        "orthography_status": "romanized_review_required",
        "pii_status": "review_required",
        "split_group": f"hikinegi-{index:04d}",
        "content_hash": sha256_text(source + "\u241f" + target),
        "notes": None,
    }
    record["notes"] = _compact(
        {
            "source_repo": "https://huggingface.co/datasets/hikinegi/Garhwali-Dataset",
            "hf_sha": "1f4c1f45d5dd788b82a153510cd2cbac2bade7a6",
            "license_review_required": True,
            "romanized_garhwali": True,
            "not_hi_gbm": True,
            "pair_warnings": pair_warnings(record),
        }
    )
    return record


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input", type=Path, default=Path("data/raw/hikinegi_garhwali_dataset_train.jsonl")
    )
    parser.add_argument(
        "--output", type=Path, default=Path("data/staging/hikinegi_en_gbm_candidates.jsonl")
    )
    args = parser.parse_args()

    records = []
    for index, row in enumerate(read_jsonl(args.input), start=1):
        if row.get("instruction") and row.get("output"):
            records.append(make_record(row, index))

    write_jsonl(args.output, records)
    print(f"Wrote {len(records)} quarantined candidate records to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
