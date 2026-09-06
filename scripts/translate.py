#!/usr/bin/env python3
"""Translate one text from the command line."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Robust source discovery regardless of working directory
_SRC = str(Path(__file__).resolve().parent.parent / "src")
if _SRC not in sys.path:
    sys.path.insert(0, _SRC)

from garhwali_mt.inference import Translator  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", required=True, type=Path)
    parser.add_argument("--source-lang", required=True, choices=["gbm", "hi", "en"])
    parser.add_argument("--target-lang", required=True, choices=["gbm", "hi", "en"])
    parser.add_argument("--text", required=True)
    parser.add_argument("--num-beams", type=int, default=4)
    args = parser.parse_args()
    if args.source_lang == args.target_lang:
        raise SystemExit("source and target languages must differ")
    translator = Translator(args.model_dir)
    result = translator.translate(
        args.text, args.source_lang, args.target_lang, num_beams=args.num_beams
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
