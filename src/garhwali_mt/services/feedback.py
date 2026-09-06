"""Translation-feedback record construction and persistence."""

from __future__ import annotations

import datetime as dt
import json
import threading
from pathlib import Path
from typing import Any

from garhwali_mt.io import sha256_text
from garhwali_mt.normalization import normalize_text
from garhwali_mt.quality import pair_warnings

_WRITE_LOCK = threading.Lock()


def build_feedback_record(
    *,
    source_text: str,
    source_lang: str,
    target_lang: str,
    model_translation: str,
    corrected_translation: str,
    note: str | None = None,
    model_path: str | None = None,
    submitted_at: str | None = None,
) -> tuple[dict[str, Any], list[str]]:
    """Build one review-required canonical candidate from a user correction."""

    source_norm = normalize_text(source_text)
    target_norm = normalize_text(corrected_translation)
    if not source_norm or not target_norm:
        raise ValueError("Text must not be empty after normalization")
    timestamp = submitted_at or dt.datetime.now(dt.timezone.utc).isoformat()
    notes = {
        "source": "live_ui_feedback",
        "model_translation_raw": model_translation,
        "flag_note": (note or "").strip() or None,
        "review_required": True,
    }
    record = {
        "pair_id": "livefb-" + sha256_text(f"{source_norm}|{target_norm}|{timestamp}")[7:27],
        "source_text_raw": source_text,
        "source_text_norm": source_norm,
        "target_text_raw": corrected_translation,
        "target_text_norm": target_norm,
        "source_lang": source_lang,
        "target_lang": target_lang,
        "source_script": "Deva",
        "target_script": "Deva",
        "direction": f"{source_lang}-{target_lang}",
        "dialect": None,
        "region": None,
        "domain": None,
        "register": None,
        "source_id": "live_ui_feedback",
        "source_document_id": "live_ui_feedback",
        "source_segment_id": None,
        "license_id": "contributor-agreement-pending",
        "provenance_type": "human_corrected_synthetic",
        "synthetic_model": model_path,
        "translator_id": None,
        "reviewer_id": None,
        "adjudicator_id": None,
        "quality_status": "candidate",
        "adequacy": None,
        "fluency": None,
        "orthography_status": "review_required",
        "pii_status": "review_required",
        "split_group": "unassigned",
        "content_hash": sha256_text(source_norm + "\n" + target_norm),
        "notes": "",
        "submitted_at": timestamp,
    }
    warnings = pair_warnings(record)
    if warnings:
        notes["pair_warnings"] = warnings
    record["notes"] = json.dumps(notes, ensure_ascii=False, sort_keys=True)
    return record, warnings


def append_feedback(path: str | Path, record: dict[str, Any]) -> None:
    """Append one UTF-8 JSONL record safely within this server process."""

    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n"
    with _WRITE_LOCK:
        with output.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(line)
