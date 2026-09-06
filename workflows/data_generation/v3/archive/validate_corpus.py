#!/usr/bin/env python3
"""Validate schema, normalization, IDs, rights status, and basic quality warnings."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
except ImportError:  # Lightweight fallback for pre-install smoke checks.
    Draft202012Validator = None

from garhwali_mt.io import read_jsonl, sha256_text
from garhwali_mt.normalization import normalize_text
from garhwali_mt.quality import pair_warnings


def approved_sources(registry_path: Path, allowed_bucket: str | None) -> set[str]:
    if not registry_path.exists():
        return set()
    accepted: set[str] = set()
    with registry_path.open("r", encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get("status") != "approved":
                continue
            if row.get("training_bucket") == "benchmark_only":
                continue
            if allowed_bucket == "commercial" and row.get("commercial_allowed", "").lower() != "true":
                continue
            accepted.add(row["source_id"])
    return accepted


def schema_errors(record: dict, schema: dict) -> list[str]:
    """Use jsonschema when installed; otherwise check required fields and enums."""

    if Draft202012Validator is not None:
        return [error.message for error in Draft202012Validator(schema).iter_errors(record)]
    errors = [f"missing required property: {key}" for key in schema.get("required", []) if key not in record]
    for key, definition in schema.get("properties", {}).items():
        if key in record and "enum" in definition and record[key] not in definition["enum"]:
            errors.append(f"{key} is not one of {definition['enum']}")
        if key in record and isinstance(record[key], str) and definition.get("minLength", 0) > len(record[key]):
            errors.append(f"{key} is shorter than minLength")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--schema", required=True, type=Path)
    parser.add_argument(
        "--source-registry", type=Path, default=Path("data/manifests/source_registry.csv")
    )
    parser.add_argument("--release-bucket", choices=["research", "commercial"], default="research")
    parser.add_argument("--allow-unapproved", action="store_true")
    parser.add_argument("--warnings-output", type=Path)
    args = parser.parse_args()

    schema = json.loads(args.schema.read_text(encoding="utf-8"))
    rights = approved_sources(args.source_registry, args.release_bucket)
    seen_ids: set[str] = set()
    seen_hashes: set[str] = set()
    errors: list[dict] = []
    warnings: list[dict] = []
    counts = Counter()

    for index, record in enumerate(read_jsonl(args.input), start=1):
        counts["records"] += 1
        row_errors = schema_errors(record, schema)
        pair_id = str(record.get("pair_id", f"line-{index}"))
        if pair_id in seen_ids:
            row_errors.append("duplicate pair_id")
        seen_ids.add(pair_id)

        for field in ("source_text_raw", "target_text_raw"):
            if field in record:
                expected_field = field.replace("_raw", "_norm")
                if record.get(expected_field) != normalize_text(record[field]):
                    row_errors.append(f"{expected_field} does not match conservative normalization")

        if record.get("quality_status") in {"reviewed", "adjudicated"}:
            if record.get("adequacy", 0) < 4 or record.get("fluency", 0) < 4:
                row_errors.append("gold status requires adequacy and fluency >= 4")

        if not args.allow_unapproved and record.get("source_id") not in rights:
            row_errors.append("source_id is not approved for this training bucket")

        pair_hash = sha256_text(
            record.get("source_text_norm", "") + "\u241f" + record.get("target_text_norm", "")
        )
        if pair_hash in seen_hashes:
            row_errors.append("duplicate normalized pair")
        seen_hashes.add(pair_hash)

        if row_errors:
            errors.append({"line": index, "pair_id": pair_id, "errors": row_errors})
        row_warnings = pair_warnings(record)
        if row_warnings:
            warnings.append({"line": index, "pair_id": pair_id, "warnings": row_warnings})
            counts.update(f"warning:{warning}" for warning in row_warnings)

    if args.warnings_output:
        args.warnings_output.parent.mkdir(parents=True, exist_ok=True)
        args.warnings_output.write_text(
            json.dumps(warnings, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    print(json.dumps({"counts": counts, "errors": errors[:100]}, ensure_ascii=False, indent=2))
    if errors:
        print(f"Validation failed with {len(errors)} invalid records.", file=sys.stderr)
        return 1
    print(f"Validation passed: {counts['records']} records; {len(warnings)} warning records.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
