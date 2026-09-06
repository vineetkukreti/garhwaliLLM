#!/usr/bin/env python3
"""Compatibility CLI for sequence-to-sequence training.

New automation may use ``scripts/train.py``. This historical command remains
supported because notebooks and runbooks invoke it directly.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from garhwali_mt.config import load_config
from garhwali_mt.models.training import decodable, resolve_warmup, select_frozen
from garhwali_mt.pipelines.training import run_training
from garhwali_mt.utils.logging import configure_logging

__all__ = ["decodable", "load_config", "resolve_warmup", "select_frozen"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--log-level", choices=("DEBUG", "INFO", "WARNING", "ERROR"))
    args = parser.parse_args()
    configure_logging(args.log_level)
    run_training(args.config)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
