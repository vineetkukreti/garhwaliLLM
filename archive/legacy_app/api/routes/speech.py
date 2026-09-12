"""Speech STT and TTS proxy endpoints."""

from __future__ import annotations

import httpx
from fastapi import APIRouter, HTTPException, Request

import app.api.dependencies as deps
import app.speech as speech
from app.api.schemas import TTSRequest

router = APIRouter(prefix="/v1", tags=["Speech"])


@router.get("/speech/status")
def speech_status() -> dict:
    """Report whether external speech API and translation model are configured."""
    return {
        "sarvam_configured": speech.api_key() is not None,
        "model_loaded": deps.translator is not None,
        "model_version": deps.translator.model_version if deps.translator else None,
    }


@router.post("/transcribe")
async def transcribe(request: Request) -> dict:
    """Raw audio bytes in, Hindi transcript out."""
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


@router.post("/tts")
async def tts(request: TTSRequest) -> dict:
    """Synthesize text to speech via Sarvam audio proxy."""
    try:
        return await speech.text_to_speech(
            request.text,
            language_code="hi-IN",
            speaker=request.speaker,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except httpx.TimeoutException as exc:
        raise HTTPException(status_code=504, detail="Sarvam TTS request timed out") from exc
