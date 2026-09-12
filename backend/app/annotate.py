"""Phone-first web annotation tool for Garhwali<->Hindi translation.

Non-technical annotators open a URL on their phone, enter a name once, and work
through two alternating task types:

* ``hi-gbm`` — a Hindi seed sentence is shown; the annotator writes the Garhwali.
* ``gbm-hi`` — only a topic/prompt is shown; the annotator first writes a natural
  Garhwali sentence *the way they actually speak* (not a translation of any Hindi
  source), then supplies the Hindi meaning. The Garhwali is stored as the SOURCE.

Submissions are appended to ``data/staging/annotations.jsonl`` as schema-valid
``candidate`` records that still require human review before they can be gold.

Run:
    PYTHONPATH=src .venv/bin/python -m uvicorn app.annotate:app --host 0.0.0.0 --port 8000
or:
    PYTHONPATH=src .venv/bin/python app/annotate.py
"""

from __future__ import annotations

import datetime as _dt
import json
import os
import socket
import threading
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from garhwali_mt.io import read_jsonl, sha256_text
from garhwali_mt.normalization import normalize_text
from garhwali_mt.quality import pair_warnings
from garhwali_mt.utils.paths import project_root

# --- Paths (overridable via env so tests can use a scratch dir) ---------------

_ROOT = project_root()


def _p(env: str, default: Path) -> Path:
    return Path(os.environ[env]) if os.environ.get(env) else default


SEED_POOL_PATH = _p("ANNOTATE_SEED_POOL", _ROOT / "data" / "staging" / "seed_pool.jsonl")
PROMPT_POOL_PATH = _p("ANNOTATE_PROMPT_POOL", _ROOT / "data" / "staging" / "prompt_pool.jsonl")
ANNOTATIONS_PATH = _p("ANNOTATE_OUTPUT", _ROOT / "data" / "staging" / "annotations.jsonl")
SKIPS_PATH = _p("ANNOTATE_SKIPS", _ROOT / "data" / "staging" / "skips.jsonl")
SERVED_PATH = _p("ANNOTATE_SERVED", _ROOT / "data" / "staging" / "served.jsonl")

# Benchmark-bound challenge sentences must NEVER be served for training data.
# This path is intentionally NOT env-overridable: it is a hard integrity guard.
CHALLENGE_POOL_PATH = _ROOT / "data" / "benchmark" / "challenge" / "challenge_pool.jsonl"

LICENSE_ID = os.environ.get("ANNOTATE_LICENSE_ID", "contributor-agreement-pending")

TASK_TYPES = ("hi-gbm", "gbm-hi")

DIALECT_OPTIONS = [
    "Srinagariya (Srinagar valley)",
    "Rathi (Rath region)",
    "Salani (Salan region)",
    "Nagpuriya (Nagpur/Kedar valley)",
    "Badhani (Badhan region)",
    "Dessawali",
    "Majh Kumaiya",
    "Gangapariya",
    "unknown",
]
REGION_OPTIONS = [
    "Pauri Garhwal", "Tehri Garhwal", "Rudraprayag", "Chamoli",
    "Uttarkashi", "Dehradun", "Haridwar", "outside Uttarakhand", "unknown",
]
SKIP_REASONS = ["unclear", "not translatable", "offensive", "other"]

_WRITE_LOCK = threading.Lock()

app = FastAPI(title="Garhwali Annotation Tool", version="0.2.0")


# --- Pool loading ----------------------------------------------------------

def _challenge_norm_texts() -> set[str]:
    if not CHALLENGE_POOL_PATH.exists():
        return set()
    out = set()
    for row in read_jsonl(CHALLENGE_POOL_PATH):
        t = row.get("text_hi")
        if t:
            out.add(normalize_text(t))
    return out


def _load_seed_pool() -> list[dict]:
    if not SEED_POOL_PATH.exists():
        return []
    blocked = _challenge_norm_texts()
    pool = []
    for row in read_jsonl(SEED_POOL_PATH):
        if not (row.get("seed_id") and row.get("text_hi")):
            continue
        # Structural guard: a benchmark sentence can never be served for training.
        if normalize_text(row["text_hi"]) in blocked:
            continue
        pool.append({
            "item_id": row["seed_id"],
            "task_type": "hi-gbm",
            "domain": row.get("domain"),
            "hindi_seed": row["text_hi"],
        })
    return pool


def _load_prompt_pool() -> list[dict]:
    if not PROMPT_POOL_PATH.exists():
        return []
    pool = []
    for row in read_jsonl(PROMPT_POOL_PATH):
        if not (row.get("prompt_id") and row.get("prompt_hi")):
            continue
        pool.append({
            "item_id": row["prompt_id"],
            "task_type": "gbm-hi",
            "domain": row.get("domain"),
            "prompt_hi": row["prompt_hi"],
            "prompt_gbm": row.get("prompt_gbm"),
        })
    return pool


def _pool_for(task_type: str) -> list[dict]:
    return _load_seed_pool() if task_type == "hi-gbm" else _load_prompt_pool()


def _item(task_type: str, item_id: str) -> dict | None:
    for it in _pool_for(task_type):
        if it["item_id"] == item_id:
            return it
    return None


# --- Progress / dedup ----------------------------------------------------

def _ids_in(path: Path, annotator: str) -> set[str]:
    if not path.exists():
        return set()
    seen = set()
    for row in read_jsonl(path):
        if row.get("annotator_id") == annotator and row.get("item_id"):
            seen.add(row["item_id"])
    return seen


def _handled_ids(annotator: str) -> set[str]:
    """Item ids this annotator has been served, has skipped, or has submitted."""
    out: set[str] = set()
    out |= _ids_in(SERVED_PATH, annotator)
    out |= _ids_in(SKIPS_PATH, annotator)
    if ANNOTATIONS_PATH.exists():
        for row in read_jsonl(ANNOTATIONS_PATH):
            if row.get("translator_id") == annotator and row.get("source_id"):
                out.add(row["source_id"])
    return out


def _count_today(annotator: str) -> int:
    if not ANNOTATIONS_PATH.exists():
        return 0
    today = _dt.date.today().isoformat()
    n = 0
    for row in read_jsonl(ANNOTATIONS_PATH):
        if row.get("translator_id") == annotator and str(row.get("submitted_at", "")).startswith(today):
            n += 1
    return n


def _next_item(annotator: str, mode: str) -> dict | None:
    """Pick the next unhandled item.

    ``mode`` is 'auto' (alternate ~50/50 by handled count parity) or one of the
    explicit task types. Whatever the mode, if the preferred pool is exhausted we
    fall back to the other so the annotator is never blocked.
    """
    handled = _handled_ids(annotator)
    if mode in TASK_TYPES:
        order = [mode] + [t for t in TASK_TYPES if t != mode]
    else:  # auto
        first = "hi-gbm" if len(handled) % 2 == 0 else "gbm-hi"
        order = [first] + [t for t in TASK_TYPES if t != first]
    for task_type in order:
        for it in _pool_for(task_type):
            if it["item_id"] not in handled:
                return it
    return None


def _remaining(annotator: str) -> int:
    return len(_all_item_ids() - _handled_ids(annotator))


def _all_item_ids() -> set[str]:
    return {it["item_id"] for it in _load_seed_pool()} | {it["item_id"] for it in _load_prompt_pool()}


def _lan_ip() -> str:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except OSError:
        return "127.0.0.1"


# --- API models ------------------------------------------------------------

class SubmitBody(BaseModel):
    annotator_id: str = Field(min_length=1, max_length=120)
    task_type: str
    item_id: str = Field(min_length=1)
    garhwali: str = Field(min_length=1, max_length=4000)
    hindi: str | None = Field(default=None, max_length=4000)
    dialect: str | None = Field(default=None, max_length=120)
    region: str | None = Field(default=None, max_length=120)
    flag_note: str | None = Field(default=None, max_length=2000)


class SkipBody(BaseModel):
    annotator_id: str = Field(min_length=1, max_length=120)
    task_type: str
    item_id: str = Field(min_length=1)
    reason: str
    flag_note: str | None = Field(default=None, max_length=2000)


def _append(path: Path, record: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n"
    with _WRITE_LOCK:
        with path.open("a", encoding="utf-8", newline="\n") as fh:
            fh.write(line)


# --- Routes --------------------------------------------------------------

@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/config")
def config() -> dict:
    return {
        "dialect_options": DIALECT_OPTIONS,
        "region_options": REGION_OPTIONS,
        "skip_reasons": SKIP_REASONS,
        "task_types": list(TASK_TYPES),
    }


@app.get("/task")
def task(annotator_id: str, mode: str = "auto") -> dict:
    annotator_id = annotator_id.strip()
    if not annotator_id:
        raise HTTPException(status_code=422, detail="annotator_id is required")
    if mode not in ("auto", *TASK_TYPES):
        raise HTTPException(status_code=422, detail=f"mode must be auto or one of {TASK_TYPES}")

    pool_total = len(_load_seed_pool()) + len(_load_prompt_pool())
    done_today = _count_today(annotator_id)
    it = _next_item(annotator_id, mode)
    if it is None:
        return {"task": None, "done_today": done_today, "remaining": 0,
                "pool_total": pool_total, "message": "All done. Thank you!"}

    _append(SERVED_PATH, {
        "annotator_id": annotator_id,
        "item_id": it["item_id"],
        "task_type": it["task_type"],
        "served_at": _dt.datetime.now(_dt.timezone.utc).isoformat(),
    })
    return {
        "task": {
            "task_type": it["task_type"],
            "item_id": it["item_id"],
            "domain": it.get("domain"),
            "hindi_seed": it.get("hindi_seed"),
            "prompt_hi": it.get("prompt_hi"),
            "prompt_gbm": it.get("prompt_gbm"),
        },
        "done_today": done_today,
        "remaining": _remaining(annotator_id),
        "pool_total": pool_total,
    }


def _build_record(body: SubmitBody, it: dict, warnings: list[str]) -> dict:
    now = _dt.datetime.now(_dt.timezone.utc).isoformat()
    garhwali = body.garhwali.strip()

    if body.task_type == "hi-gbm":
        # Hindi seed is the source; annotator-written Garhwali is the target.
        src_raw, tgt_raw = it["hindi_seed"], garhwali
        source_lang, target_lang, direction = "hi", "gbm", "hi-gbm"
        source_document_id = "seed_pool"
        elicitation = None
    else:  # gbm-hi: annotator-authored Garhwali is the SOURCE; their Hindi is the target.
        src_raw, tgt_raw = garhwali, (body.hindi or "").strip()
        source_lang, target_lang, direction = "gbm", "hi", "gbm-hi"
        source_document_id = "prompt_pool"
        elicitation = it.get("prompt_hi")

    src_norm = normalize_text(src_raw)
    tgt_norm = normalize_text(tgt_raw)
    dialect = (body.dialect or "").strip() or None
    region = (body.region or "").strip() or None
    note_payload = {
        "annotator_id": body.annotator_id,
        "task_type": body.task_type,
        "elicitation_prompt": elicitation,
        "authored_not_translated": body.task_type == "gbm-hi",
        "pair_warnings": warnings,
        "flag_note": (body.flag_note or "").strip() or None,
        "review_required": True,
        "handbook_version": "docs/guides/03_ANNOTATION_HANDBOOK.md",
    }
    pair_id = "annot-" + sha256_text(f"{it['item_id']}|{body.annotator_id}|{now}")[7:27]
    return {
        "pair_id": pair_id,
        "source_text_raw": src_raw,
        "source_text_norm": src_norm,
        "target_text_raw": tgt_raw,
        "target_text_norm": tgt_norm,
        "source_lang": source_lang,
        "target_lang": target_lang,
        "source_script": "Deva",
        "target_script": "Deva",
        "direction": direction,
        "dialect": dialect,
        "region": region,
        "domain": it.get("domain"),
        "register": None,
        "source_id": it["item_id"],
        "source_document_id": source_document_id,
        "source_segment_id": None,
        "license_id": LICENSE_ID,
        "provenance_type": "human_translation",
        "synthetic_model": None,
        "translator_id": body.annotator_id,
        "reviewer_id": None,
        "adjudicator_id": None,
        "quality_status": "candidate",
        "adequacy": None,
        "fluency": None,
        "orthography_status": "review_required",
        "pii_status": "review_required",
        "split_group": "unassigned",
        "content_hash": sha256_text(src_norm + "\n" + tgt_norm),
        "notes": json.dumps(note_payload, ensure_ascii=False, sort_keys=True),
        "submitted_at": now,
    }


@app.post("/submit")
def submit(body: SubmitBody) -> dict:
    if body.task_type not in TASK_TYPES:
        raise HTTPException(status_code=422, detail=f"task_type must be one of {TASK_TYPES}")
    it = _item(body.task_type, body.item_id)
    if it is None:
        raise HTTPException(status_code=404, detail="unknown item_id for this task_type")
    if not body.garhwali.strip():
        raise HTTPException(status_code=422, detail="Garhwali text is empty")
    if body.task_type == "gbm-hi" and not (body.hindi or "").strip():
        raise HTTPException(status_code=422, detail="Hindi meaning is required for a gbm-hi task")

    record = _build_record(body, it, [])
    warnings = pair_warnings(record)
    if warnings:
        record = _build_record(body, it, warnings)
    _append(ANNOTATIONS_PATH, record)
    return {"ok": True, "pair_id": record["pair_id"], "direction": record["direction"],
            "warnings": warnings}


@app.post("/skip")
def skip(body: SkipBody) -> dict:
    if body.reason not in SKIP_REASONS:
        raise HTTPException(status_code=422, detail=f"reason must be one of {SKIP_REASONS}")
    if body.task_type not in TASK_TYPES:
        raise HTTPException(status_code=422, detail=f"task_type must be one of {TASK_TYPES}")
    if _item(body.task_type, body.item_id) is None:
        raise HTTPException(status_code=404, detail="unknown item_id")
    _append(SKIPS_PATH, {
        "annotator_id": body.annotator_id,
        "item_id": body.item_id,
        "task_type": body.task_type,
        "reason": body.reason,
        "flag_note": (body.flag_note or "").strip() or None,
        "skipped_at": _dt.datetime.now(_dt.timezone.utc).isoformat(),
    })
    return {"ok": True}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return (Path(__file__).resolve().parent / "ui" / "templates" / "annotate.html").read_text("utf-8")


def main() -> None:
    import uvicorn

    port = int(os.environ.get("ANNOTATE_PORT", "8000"))
    ip = _lan_ip()
    print("\n  Garhwali annotation tool")
    print(f"  On this computer : http://127.0.0.1:{port}/")
    print(f"  On the same WiFi : http://{ip}:{port}/   <- text this link to annotators")
    print(f"  Writing to       : {ANNOTATIONS_PATH}\n")
    uvicorn.run(app, host="0.0.0.0", port=port)


if __name__ == "__main__":
    main()
