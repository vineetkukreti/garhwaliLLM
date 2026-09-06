#!/usr/bin/env python3
"""Convert validated raw JSON batch to CSV and import into staging candidates JSONL."""

import argparse
import csv
import json
import subprocess
import sys
import os
from pathlib import Path


def convert_raw_to_csv(batch_num: int):
    raw_json_path = Path(f"data/staging/v3_candidates/B-{batch_num:02d}.raw.json")
    raw_csv_path = Path(f"data/raw/ai_pool_v3_batch_{batch_num:03d}.csv")
    staging_jsonl_path = Path(f"data/staging/ai_pool_v3_batch_{batch_num:03d}_candidates.jsonl")

    if not raw_json_path.exists():
        print(f"Error: {raw_json_path} does not exist", file=sys.stderr)
        return 1

    with open(raw_json_path, "r", encoding="utf-8") as f:
        records = json.load(f)

    raw_csv_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "id",
        "hindi_devanagari",
        "garhwali_devanagari",
        "dialect_label",
        "domain",
        "sentence_type",
        "source_type",
        "human_verified",
        "review_status",
        "split",
        "difficulty",
        "quality_tier",
        "notes",
        "direction_supported"
    ]

    with open(raw_csv_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in records:
            notes_obj = {
                "cell_id": r.get("cell_id", ""),
                "batch_id": r.get("batch_id", f"B-{batch_num:02d}"),
                "source_rule": r.get("source_rule", ""),
                "gloss": r.get("gloss", "")
            }
            writer.writerow({
                "id": r["id"],
                "hindi_devanagari": r["hindi_devanagari"],
                "garhwali_devanagari": r["garhwali_devanagari"],
                "dialect_label": r.get("dialect", "srinagariya_central"),
                "domain": r.get("domain", ""),
                "sentence_type": r.get("register", "casual_peer"),
                "source_type": "synthetic_grammar_constrained_v3",
                "human_verified": "false",
                "review_status": "unreviewed",
                "split": "train",
                "difficulty": r.get("difficulty", "easy"),
                "quality_tier": "tier1",
                "notes": json.dumps(notes_obj, ensure_ascii=False),
                "direction_supported": "both"
            })

    print(f"Exported {len(records)} pairs to {raw_csv_path}")

    # Now run import_ai_seed_csv.py
    cmd = [
        sys.executable,
        "scripts/import_ai_seed_csv.py",
        "--input", str(raw_csv_path),
        "--output", str(staging_jsonl_path),
        "--source-id", f"synthetic_v3_batch_{batch_num:03d}",
        "--source-document-id", raw_csv_path.name,
        "--license-id", "synthetic-grammar-constrained-v3",
        "--synthetic-model", "v3_grammar_constrained_engine"
    ]
    env = {**os.environ, "PYTHONPATH": "src"}
    res = subprocess.run(cmd, env=env, capture_output=True, text=True)
    print(res.stdout)
    if res.returncode != 0:
        print(res.stderr, file=sys.stderr)
        return res.returncode

    # Validate against corpus schema
    validate_cmd = [
        sys.executable,
        "scripts/validate_corpus.py",
        "--input", str(staging_jsonl_path),
        "--schema", "configs/corpus.schema.json",
        "--allow-unapproved"
    ]
    res_val = subprocess.run(validate_cmd, env=env, capture_output=True, text=True)
    print(res_val.stdout)
    if res_val.returncode != 0:
        print(res_val.stderr, file=sys.stderr)
        return res_val.returncode

    print(f"Successfully processed Batch B-{batch_num:02d}!")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("batch", type=int, help="Batch number (e.g. 4)")
    args = parser.parse_args()
    sys.exit(convert_raw_to_csv(args.batch))
