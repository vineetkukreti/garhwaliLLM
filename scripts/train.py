#!/usr/bin/env python3
"""Train one configuration-defined translation experiment.

Canonical entrypoint (rule 7). Differences between training runs are config
fields, never CLI flags: pass ``--set key=value`` (repeatable) to override any
value from the loaded YAML, e.g. ``--set learning_rate=0.0001``.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from garhwali_mt.config import apply_overrides, load_config
from garhwali_mt.models.training import decodable, resolve_warmup, select_frozen, train
from garhwali_mt.utils.logging import configure_logging

__all__ = ["decodable", "load_config", "resolve_warmup", "select_frozen"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument(
        "--set",
        dest="overrides",
        action="append",
        default=[],
        metavar="key=value",
        help="Override a config value, e.g. --set learning_rate=0.0001",
    )
    parser.add_argument("--dry-run", action="store_true", help="print the resolved config, do not train")
    parser.add_argument("--log-level", choices=("DEBUG", "INFO", "WARNING", "ERROR"))
    args = parser.parse_args()
    configure_logging(args.log_level)
    config = apply_overrides(load_config(args.config), args.overrides)
    if args.dry_run:
        print(json.dumps(config, ensure_ascii=False, indent=2, default=str))
        return 0
    train(config)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
