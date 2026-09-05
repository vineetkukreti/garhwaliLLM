"""FastAPI translation service."""

from __future__ import annotations

import asyncio
import datetime as _dt
import json
import os
import threading
from contextlib import asynccontextmanager
from pathlib import Path

import httpx

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field, model_validator

from garhwali_mt.inference import Translator
from garhwali_mt.io import sha256_text
from garhwali_mt.normalization import normalize_text
from garhwali_mt.quality import pair_warnings

from . import speech


class TranslationRequest(BaseModel):
    text: str = Field(min_length=1, max_length=4000)
    source_lang: str = Field(pattern="^(gbm|hi|en)$")
    target_lang: str = Field(pattern="^(gbm|hi|en)$")
    dialect: str | None = None
    num_beams: int = Field(default=4, ge=1, le=8)

    @model_validator(mode="after")
    def different_languages(self):
        if self.source_lang == self.target_lang:
            raise ValueError("source_lang and target_lang must differ")
        return self


class TTSRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2500)
    language: str = Field(pattern="^(gbm|hi)$")
    speaker: str = Field(default="shubh", max_length=40)


class FeedbackRequest(BaseModel):
    """A user-reported bad translation, with their corrected version.

    Written in the same schema `scripts/review_annotations.py` already reads
    from `data/staging/annotations.jsonl`, so this flows through the existing
    human-review -> gold promotion pipeline without a separate tool.
    """

    source_text: str = Field(min_length=1, max_length=4000)
    source_lang: str = Field(pattern="^(gbm|hi|en)$")
    target_lang: str = Field(pattern="^(gbm|hi|en)$")
    model_translation: str = Field(min_length=1, max_length=4000)
    corrected_translation: str = Field(min_length=1, max_length=4000)
    note: str | None = Field(default=None, max_length=2000)

    @model_validator(mode="after")
    def different_languages(self):
        if self.source_lang == self.target_lang:
            raise ValueError("source_lang and target_lang must differ")
        return self


translator: Translator | None = None
generation_lock = asyncio.Lock()

FEEDBACK_PATH = Path(__file__).parent.parent / "data" / "staging" / "annotations.jsonl"
_feedback_lock = threading.Lock()


@asynccontextmanager
async def lifespan(_: FastAPI):
    global translator
    model_path = os.getenv("GARHWALI_MODEL_PATH")
    if model_path:
        translator = await asyncio.to_thread(Translator, model_path)
    yield
    translator = None


app = FastAPI(title="Garhwali Translation API", version="0.1.0", lifespan=lifespan)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/ready")
def ready() -> dict:
    if translator is None:
        raise HTTPException(status_code=503, detail="Model is not loaded")
    return {"status": "ready", "model": translator.model_path}


@app.post("/v1/translate")
async def translate(request: TranslationRequest) -> dict:
    if translator is None:
        raise HTTPException(status_code=503, detail="Model is not loaded")
    async with generation_lock:
        try:
            return await asyncio.wait_for(
                asyncio.to_thread(
                    translator.translate,
                    request.text,
                    request.source_lang,
                    request.target_lang,
                    num_beams=request.num_beams,
                ),
                timeout=60,
            )
        except asyncio.TimeoutError as exc:
            raise HTTPException(status_code=504, detail="Translation timed out") from exc
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.post("/v1/feedback")
def submit_feedback(body: FeedbackRequest) -> dict:
    """Record a user correction to a bad live translation for the next training pass."""

    src_norm = normalize_text(body.source_text)
    tgt_norm = normalize_text(body.corrected_translation)
    if not src_norm or not tgt_norm:
        raise HTTPException(status_code=422, detail="Text must not be empty after normalization")

    now = _dt.datetime.now(_dt.timezone.utc).isoformat()
    direction = f"{body.source_lang}-{body.target_lang}"
    pair_id = "livefb-" + sha256_text(f"{src_norm}|{tgt_norm}|{now}")[7:27]
    note_payload = {
        "source": "live_ui_feedback",
        "model_translation_raw": body.model_translation,
        "flag_note": (body.note or "").strip() or None,
        "review_required": True,
    }
    record = {
        "pair_id": pair_id,
        "source_text_raw": body.source_text,
        "source_text_norm": src_norm,
        "target_text_raw": body.corrected_translation,
        "target_text_norm": tgt_norm,
        "source_lang": body.source_lang,
        "target_lang": body.target_lang,
        "source_script": "Deva",
        "target_script": "Deva",
        "direction": direction,
        "dialect": None,
        "region": None,
        "domain": None,
        "register": None,
        "source_id": "live_ui_feedback",
        "source_document_id": "live_ui_feedback",
        "source_segment_id": None,
        "license_id": "contributor-agreement-pending",
        "provenance_type": "human_corrected_synthetic",
        "synthetic_model": translator.model_path if translator else None,
        "translator_id": None,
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
    warnings = pair_warnings(record)
    if warnings:
        note_payload["pair_warnings"] = warnings
        record["notes"] = json.dumps(note_payload, ensure_ascii=False, sort_keys=True)

    FEEDBACK_PATH.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n"
    with _feedback_lock:
        with FEEDBACK_PATH.open("a", encoding="utf-8", newline="\n") as fh:
            fh.write(line)

    return {"ok": True, "pair_id": pair_id, "warnings": warnings}


# --------------------------------------------------------------------------
# Speech UI: speak Hindi -> Sarvam transcribes -> this model renders Garhwali.
# The Sarvam key stays server-side; the browser only ever posts audio bytes.
# --------------------------------------------------------------------------

TEMPLATES = Path(__file__).parent / "templates"


@app.get("/", response_class=HTMLResponse)
def speak_page() -> HTMLResponse:
    page = TEMPLATES / "speak.html"
    if not page.exists():
        raise HTTPException(status_code=404, detail="speak.html is missing")
    return HTMLResponse(page.read_text(encoding="utf-8"))


@app.get("/v1/speech/status")
def speech_status() -> dict:
    """Lets the page tell 'no API key' apart from 'transcription failed'."""
    return {
        "sarvam_configured": speech.api_key() is not None,
        "model_loaded": translator is not None,
    }


@app.post("/v1/transcribe")
async def transcribe(request: Request) -> dict:
    """Raw audio bytes in, Hindi text out.

    Takes the body directly rather than multipart so the service needs no
    python-multipart dependency.
    """
    audio = await request.body()
    try:
        return await speech.transcribe(
            audio,
            content_type=request.headers.get("content-type"),
            language_code=request.query_params.get("language_code", "hi-IN"),
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except httpx.TimeoutException as exc:
        raise HTTPException(status_code=504, detail="Sarvam request timed out") from exc


@app.post("/v1/tts")
async def tts(request: TTSRequest) -> dict:
    """Read translated text aloud with Sarvam.

    Sarvam has no Garhwali TTS language code, so Garhwali is intentionally sent
    as Hindi (`hi-IN`). This is the same proxy assumption used by the UI.
    """
    language_code = "hi-IN"
    try:
        return await speech.text_to_speech(
            request.text,
            language_code=language_code,
            speaker=request.speaker,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except httpx.TimeoutException as exc:
        raise HTTPException(status_code=504, detail="Sarvam TTS request timed out") from exc
