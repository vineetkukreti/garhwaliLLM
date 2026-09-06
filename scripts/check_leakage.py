#!/usr/bin/env python3
"""Exact and normalized-text benchmark leakage check."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

# Robust source discovery regardless of working directory
_SRC = str(Path(__file__).resolve().parent.parent / "src")
if _SRC not in sys.path:
    sys.path.insert(0, _SRC)

from garhwali_mt.io import read_jsonl  # noqa: E402
from garhwali_mt.normalization import normalize_text  # noqa: E402


def text_key(text: str) -> str:
    compact = "".join(normalize_text(text).split())
    return hashlib.sha256(compact.encode("utf-8")).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--training-file", required=True, type=Path)
    parser.add_argument("--benchmark-files", required=True, type=Path, nargs="+")
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    benchmark_keys: dict[str, list[str]] = {}
    for path in args.benchmark_files:
        for record in read_jsonl(path):
            for field in ("source_text_norm", "target_text_norm"):
                key = text_key(record[field])
                benchmark_keys.setdefault(key, []).append(f"{path.name}:{record['pair_id']}:{field}")

    collisions: list[dict] = []
    for record in read_jsonl(args.training_file):
        for field in ("source_text_norm", "target_text_norm"):
            key = text_key(record[field])
            if key in benchmark_keys:
                collisions.append(
                    {
                        "training_pair_id": record["pair_id"],
                        "training_field": field,
                        "benchmark_matches": benchmark_keys[key],
                    }
                )
    result = {
        "training_file": str(args.training_file),
        "benchmark_files": [str(path) for path in args.benchmark_files],
        "collision_count": len(collisions),
        "collisions": collisions,
        "note": "Exact compact-normalized check only; also run near-duplicate and semantic review.",
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if collisions else 0


if __name__ == "__main__":
    raise SystemExit(main())
