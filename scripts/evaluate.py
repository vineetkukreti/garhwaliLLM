#!/usr/bin/env python3
"""Evaluate a trained translation model against a frozen test file.

Canonical entrypoint (rule 7). Model type, decoding, and batching are config
fields: pass ``--set key=value`` (repeatable) to override, e.g.
``--set num_beams=1 --set fp16=true``.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from garhwali_mt.config import apply_overrides, load_config
from garhwali_mt.evaluation.metrics import translation_scores
from garhwali_mt.pipelines.evaluation import run_evaluation
from garhwali_mt.utils.logging import configure_logging

REQUIRED_KEYS = ("model_dir", "test_file", "output_dir")


def score(predictions: list[str], references: list[str]) -> dict[str, float]:
    """Backwards-compatible metric function."""

    return translation_scores(predictions, references)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument(
        "--set",
        dest="overrides",
        action="append",
        default=[],
        metavar="key=value",
        help="Override a config value, e.g. --set num_beams=1",
    )
    parser.add_argument("--dry-run", action="store_true", help="print the resolved config, do not evaluate")
    parser.add_argument("--log-level", choices=("DEBUG", "INFO", "WARNING", "ERROR"))
    args = parser.parse_args()
    configure_logging(args.log_level)
    config = apply_overrides(load_config(args.config, required_keys=REQUIRED_KEYS), args.overrides)
    if args.dry_run:
        print(json.dumps(config, ensure_ascii=False, indent=2, default=str))
        return 0
    metrics = run_evaluation(config)
    print(json.dumps(metrics, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
