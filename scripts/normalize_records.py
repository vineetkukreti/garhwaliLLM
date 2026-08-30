#!/usr/bin/env python3
"""Create conservative normalized fields and content hashes from staging JSONL."""

from __future__ import annotations

import argparse
from pathlib import Path

from garhwali_mt.io import read_jsonl, sha256_text, write_jsonl
from garhwali_mt.normalization import normalize_text


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--remove-zero-width", action="store_true")
    args = parser.parse_args()

    def records():
        for record in read_jsonl(args.input):
            output = dict(record)
            output["source_text_norm"] = normalize_text(
                output["source_text_raw"], remove_zero_width=args.remove_zero_width
            )
            output["target_text_norm"] = normalize_text(
                output["target_text_raw"], remove_zero_width=args.remove_zero_width
            )
            output["content_hash"] = sha256_text(
                output["source_text_norm"] + "\u241f" + output["target_text_norm"]
            )
            yield output

    write_jsonl(args.output, records())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

