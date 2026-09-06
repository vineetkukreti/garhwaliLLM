#!/usr/bin/env python3
"""Import a Garhwali-Hindi DOCX glossary as review-required lexicon candidates."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from zipfile import ZipFile

from lxml import etree

from garhwali_mt.io import sha256_text, write_jsonl
from garhwali_mt.normalization import devanagari_fraction, normalize_text
from garhwali_mt.quality import pair_warnings

WORD_NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def compact(value: dict) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def cell_text(cell) -> str:
    parts = []
    for para in cell.xpath(".//w:p", namespaces=WORD_NS):
        text = "".join(para.xpath(".//w:t/text()", namespaces=WORD_NS)).strip()
        if text:
            parts.append(text)
    return normalize_text(" ".join(parts))


def table_pairs(path: Path) -> list[tuple[str, str]]:
    with ZipFile(path) as archive:
        root = etree.fromstring(archive.read("word/document.xml"))
    tables = root.xpath(".//w:tbl", namespaces=WORD_NS)
    if not tables:
        return []

    pairs = []
    for row in tables[0].xpath("./w:tr", namespaces=WORD_NS):
        cells = [cell_text(cell) for cell in row.xpath("./w:tc", namespaces=WORD_NS)]
        if len(cells) >= 3 and cells[1] and cells[2]:
            pairs.append((cells[1], cells[2]))
    return pairs


def is_devanagari_pair(source: str, target: str) -> bool:
    return devanagari_fraction(source) >= 0.8 and devanagari_fraction(target) >= 0.8


def make_record(source: str, target: str, index: int, source_doc: str) -> dict:
    record = {
        "pair_id": f"docx-glossary-gbm-hi-{index:04d}",
        "source_text_raw": source,
        "source_text_norm": normalize_text(source),
        "target_text_raw": target,
        "target_text_norm": normalize_text(target),
        "source_lang": "gbm",
        "target_lang": "hi",
        "source_script": "Deva",
        "target_script": "Deva",
        "direction": "gbm-hi",
        "dialect": None,
        "region": None,
        "domain": "lexicon",
        "register": "glossary",
        "source_id": "garhwali-hindi-docx-glossary-412073652",
        "source_document_id": source_doc,
        "source_segment_id": str(index),
        "license_id": "unknown-docx-review-required",
        "provenance_type": "unknown",
        "synthetic_model": None,
        "translator_id": None,
        "reviewer_id": None,
        "adjudicator_id": None,
        "quality_status": "candidate",
        "adequacy": None,
        "fluency": None,
        "orthography_status": "review_required",
        "pii_status": "review_required",
        "split_group": f"docx-glossary-{index:04d}",
        "content_hash": None,
        "notes": None,
    }
    record["content_hash"] = sha256_text(
        record["source_text_norm"] + "\u241f" + record["target_text_norm"]
    )
    record["notes"] = compact(
        {
            "source_docx": source_doc,
            "lexicon_gloss": True,
            "not_sentence_parallel": True,
            "license_review_required": True,
            "review_required": True,
            "pair_warnings": pair_warnings(record),
        }
    )
    return record


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input", type=Path, default=Path("data/raw/garhwali_hindi_glossary_412073652.docx")
    )
    parser.add_argument(
        "--output", type=Path, default=Path("data/staging/docx_glossary_gbm_hi_candidates.jsonl")
    )
    parser.add_argument("--include-non-devanagari", action="store_true")
    args = parser.parse_args()

    records = []
    skipped = 0
    seen: set[tuple[str, str]] = set()
    for index, (source, target) in enumerate(table_pairs(args.input), start=1):
        if not args.include_non_devanagari and not is_devanagari_pair(source, target):
            skipped += 1
            continue
        key = (normalize_text(source), normalize_text(target))
        if key in seen:
            skipped += 1
            continue
        seen.add(key)
        records.append(make_record(source, target, len(records) + 1, args.input.name))

    write_jsonl(args.output, records)
    print(f"Wrote {len(records)} DOCX glossary candidate records to {args.output}")
    print(f"Skipped {skipped} rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
