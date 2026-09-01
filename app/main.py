"""FastAPI translation service."""

from __future__ import annotations

import asyncio
import os
from contextlib import asynccontextmanager
from pathlib import Path

import httpx

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field, model_validator

from garhwali_mt.inference import Translator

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


translator: Translator | None = None
generation_lock = asyncio.Lock()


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
