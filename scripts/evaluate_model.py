#!/usr/bin/env python3
"""Compatibility CLI for reproducible translation evaluation."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from garhwali_mt.evaluation.metrics import translation_scores
from garhwali_mt.pipelines.evaluation import run_evaluation
from garhwali_mt.utils.logging import configure_logging


def score(predictions: list[str], references: list[str]) -> dict[str, float]:
    """Backwards-compatible metric function."""

    return translation_scores(predictions, references)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-dir", required=True, type=str)
    parser.add_argument("--test-file", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--model-type", choices=("mt5", "byt5", "nllb"), default="mt5")
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--num-beams", type=int, default=4)
    parser.add_argument("--max-source-length", type=int, default=256)
    parser.add_argument("--max-new-tokens", type=int, default=256)
    parser.add_argument("--no-repeat-ngram-size", type=int, default=3)
    parser.add_argument("--repetition-penalty", type=float, default=1.3)
    parser.add_argument("--sample-size", type=int, default=0)
    parser.add_argument("--seed", type=int, default=13)
    parser.add_argument("--device", choices=("auto", "cuda", "cpu"), default="auto")
    parser.add_argument("--fp16", action="store_true")
    parser.add_argument("--revision", type=str, default="main")
    parser.add_argument("--log-level", choices=("DEBUG", "INFO", "WARNING", "ERROR"))
    args = parser.parse_args()
    configure_logging(args.log_level)
    metrics = run_evaluation(vars(args))
    print(json.dumps(metrics, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
