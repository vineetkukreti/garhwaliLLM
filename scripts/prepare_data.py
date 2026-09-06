#!/usr/bin/env python3
"""Normalize and group-split a versioned JSONL translation corpus."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from garhwali_mt.pipelines.preparation import prepare_data


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--dataset-version", required=True)
    parser.add_argument(
        "--data-tier", choices=("candidate", "experimental", "silver", "gold"), required=True
    )
    parser.add_argument("--preprocessing-version", default="nfc-v1")
    parser.add_argument("--train-ratio", type=float, default=0.90)
    parser.add_argument("--validation-ratio", type=float, default=0.05)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--remove-zero-width", action="store_true")
    args = parser.parse_args()
    metadata = prepare_data(
        args.input,
        args.output_dir,
        dataset_version=args.dataset_version,
        data_tier=args.data_tier,
        preprocessing_version=args.preprocessing_version,
        seed=args.seed,
        train_ratio=args.train_ratio,
        validation_ratio=args.validation_ratio,
        remove_zero_width=args.remove_zero_width,
    )
    print(json.dumps(metadata, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
