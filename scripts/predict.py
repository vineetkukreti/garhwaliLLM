#!/usr/bin/env python3
"""Translate one text from the command line.

Canonical entrypoint (rule 7). ``model_dir``, ``source_lang``, ``target_lang``,
and ``text`` are config fields; override any of them with ``--set``, e.g.
``--set text="..." --set source_lang=gbm --set target_lang=hi``.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from garhwali_mt.config import apply_overrides, load_config
from garhwali_mt.inference import Translator

REQUIRED_KEYS = ("model_dir", "source_lang", "target_lang", "text")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument(
        "--set",
        dest="overrides",
        action="append",
        default=[],
        metavar="key=value",
        help='Override a config value, e.g. --set text="..."',
    )
    parser.add_argument("--dry-run", action="store_true", help="print the resolved config, do not translate")
    args = parser.parse_args()
    config = apply_overrides(load_config(args.config, required_keys=REQUIRED_KEYS), args.overrides)
    if config["source_lang"] == config["target_lang"]:
        raise SystemExit("source and target languages must differ")
    if args.dry_run:
        print(json.dumps(config, ensure_ascii=False, indent=2, default=str))
        return 0
    translator = Translator(config["model_dir"])
    result = translator.translate(
        config["text"],
        config["source_lang"],
        config["target_lang"],
        num_beams=int(config.get("num_beams", 4)),
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
