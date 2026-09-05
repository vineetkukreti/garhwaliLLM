#!/usr/bin/env python3
"""Deterministic group-aware split builder."""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

from garhwali_mt.io import read_jsonl, write_jsonl


def group_score(group: str, seed: int) -> float:
    digest = hashlib.sha256(f"{seed}:{group}".encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "big") / 2**64


def assign(group: str, seed: int, train_ratio: float, validation_ratio: float) -> str:
    value = group_score(group, seed)
    if value < train_ratio:
        return "train"
    if value < train_ratio + validation_ratio:
        return "validation"
    return "test"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--train-ratio", type=float, default=0.90)
    parser.add_argument("--validation-ratio", type=float, default=0.05)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    if not 0 < args.train_ratio < 1:
        raise SystemExit("train ratio must be between 0 and 1")
    if args.validation_ratio <= 0 or args.train_ratio + args.validation_ratio >= 1:
        raise SystemExit("ratios must leave a positive test portion")

    buckets: dict[str, list[dict]] = defaultdict(list)
    group_assignment: dict[str, str] = {}
    for record in read_jsonl(args.input):
        group = record["split_group"]
        split = group_assignment.setdefault(
            group, assign(group, args.seed, args.train_ratio, args.validation_ratio)
        )
        output = dict(record)
        output["split"] = split
        buckets[split].append(output)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    for split in ("train", "validation", "test"):
        write_jsonl(args.output_dir / f"{split}.jsonl", buckets[split])

    report = {
        "seed": args.seed,
        "ratios": {
            "train": args.train_ratio,
            "validation": args.validation_ratio,
            "test": 1 - args.train_ratio - args.validation_ratio,
        },
        "records": {split: len(buckets[split]) for split in buckets},
        "groups": dict(Counter(group_assignment.values())),
    }
    (args.output_dir / "split_report.json").write_text(
        json.dumps(report, indent=2, sort_keys=True), encoding="utf-8"
    )
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

