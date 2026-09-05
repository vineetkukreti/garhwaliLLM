#!/usr/bin/env python3
"""Import AI-generated Hindi/Garhwali seed CSV as review-required candidates."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from garhwali_mt.io import sha256_text, write_jsonl
from garhwali_mt.normalization import normalize_text
from garhwali_mt.quality import pair_warnings


def compact(value: dict) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def script_for(text: str) -> str:
    return "Deva" if any("\u0900" <= ch <= "\u097f" for ch in text) else "unknown"


def make_record(
    row: dict,
    *,
    direction: str,
    source_id: str,
    source_document_id: str,
    license_id: str,
    synthetic_model: str,
) -> dict:
    if direction == "hi-gbm":
        source_lang = "hi"
        target_lang = "gbm"
        source_raw = row["hindi_devanagari"]
        target_raw = row["garhwali_devanagari"]
    elif direction == "gbm-hi":
        source_lang = "gbm"
        target_lang = "hi"
        source_raw = row["garhwali_devanagari"]
        target_raw = row["hindi_devanagari"]
    else:
        raise ValueError(f"unsupported direction: {direction}")

    source_norm = normalize_text(source_raw)
    target_norm = normalize_text(target_raw)
    record = {
        "pair_id": f"ai-seed-{row['id'].lower()}-{direction}",
        "source_text_raw": source_raw,
        "source_text_norm": source_norm,
        "target_text_raw": target_raw,
        "target_text_norm": target_norm,
        "source_lang": source_lang,
        "target_lang": target_lang,
        "source_script": script_for(source_raw),
        "target_script": script_for(target_raw),
        "direction": direction,
        "dialect": row.get("dialect_label") or None,
        "region": None,
        "domain": row.get("domain") or None,
        "register": row.get("sentence_type") or None,
        "source_id": source_id,
        "source_document_id": source_document_id,
        "source_segment_id": row["id"],
        "license_id": license_id,
        "provenance_type": "unknown",
        "synthetic_model": synthetic_model,
        "translator_id": "ai_seed_dataset",
        "reviewer_id": None,
        "adjudicator_id": None,
        "quality_status": "candidate",
        "adequacy": None,
        "fluency": None,
        "orthography_status": "review_required",
        "pii_status": "review_required",
        "split_group": f"ai-seed-{row['id'].lower()}",
        "content_hash": sha256_text(source_norm + "\u241f" + target_norm),
        "notes": None,
    }
    record["notes"] = compact(
        {
            "source_csv": "garhwali_hindi_seed_dataset.csv",
            "source_type": row.get("source_type"),
            "human_verified": row.get("human_verified"),
            "review_status": row.get("review_status"),
            "csv_split": row.get("split"),
            "difficulty": row.get("difficulty"),
            "quality_tier": row.get("quality_tier"),
            "synthetic_draft": True,
            "review_required": True,
            "do_not_train_until_human_corrected": True,
            "pair_warnings": pair_warnings(record),
            "source_notes": row.get("notes"),
        }
    )
    return record


def directions_for(row: dict) -> list[str]:
    if normalize_text(row.get("hindi_devanagari", "")) == normalize_text(
        row.get("garhwali_devanagari", "")
    ):
        return ["hi-gbm"]
    value = (row.get("direction_supported") or "").strip().lower()
    if value == "both":
        return ["hi-gbm", "gbm-hi"]
    if value in {"hi-gbm", "gbm-hi"}:
        return [value]
    return ["hi-gbm"]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=Path("garhwali_hindi_seed_dataset.csv"))
    parser.add_argument(
        "--output", type=Path, default=Path("data/staging/ai_seed_hi_gbm_candidates.jsonl")
    )
    parser.add_argument("--source-id", default="ai-generated-garhwali-hindi-seed-csv")
    parser.add_argument("--source-document-id")
    parser.add_argument("--license-id", default="synthetic-ai-review-required")
    parser.add_argument("--synthetic-model", default="unknown_ai_generator")
    args = parser.parse_args()

    records = []
    seen: set[tuple[str, str, str]] = set()
    source_document_id = args.source_document_id or args.input.name
    with args.input.open("r", encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            if not row.get("id") or not row.get("hindi_devanagari") or not row.get(
                "garhwali_devanagari"
            ):
                continue
            for direction in directions_for(row):
                record = make_record(
                    row,
                    direction=direction,
                    source_id=args.source_id,
                    source_document_id=source_document_id,
                    license_id=args.license_id,
                    synthetic_model=args.synthetic_model,
                )
                key = (
                    record["direction"],
                    record["source_text_norm"],
                    record["target_text_norm"],
                )
                if key in seen:
                    continue
                seen.add(key)
                records.append(record)

    write_jsonl(args.output, records)
    print(f"Wrote {len(records)} AI-generated candidate records to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
