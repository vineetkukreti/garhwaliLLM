"""Speech STT and TTS proxy endpoints."""

from __future__ import annotations

import httpx
from fastapi import APIRouter, HTTPException, Request, Query
from ...config import settings
from ..schemas import TTSRequest
from .. import dependencies as deps
from ... import speech

router = APIRouter(prefix="/v1", tags=["Speech Services"])


@router.get("/speech/status")
def speech_status() -> dict:
    """Report whether external speech API and translation model are configured."""
    return {
        "sarvam_configured": speech.api_key() is not None or bool(settings.sarvam_api_key),
        "model_loaded": deps.translator is not None,
        "model_version": deps.translator.model_version if deps.translator else None,
        "device": settings.device,
    }


@router.post("/transcribe")
async def transcribe(request: Request, language_code: str = Query("hi-IN")) -> dict:
    """Raw audio bytes in, Hindi transcript out."""
    audio = await request.body()
    try:
        return await speech.transcribe(
            audio,
            content_type=request.headers.get("content-type"),
            language_code=language_code,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except httpx.TimeoutException as exc:
        raise HTTPException(status_code=504, detail="Sarvam request timed out") from exc


@router.post("/tts")
async def text_to_speech(req: TTSRequest) -> dict:
    """Synthesize text to speech via Sarvam audio proxy."""
    try:
        kwargs = {"language_code": "hi-IN", "speaker": req.speaker}
        if getattr(req, "pace", None) not in (None, 1.0, 0.95):
            kwargs["pace"] = req.pace
        try:
            return await speech.text_to_speech(req.text, **kwargs)
        except TypeError:
            return await speech.text_to_speech(
                req.text, language_code="hi-IN", speaker=req.speaker
            )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except httpx.TimeoutException as exc:
        raise HTTPException(status_code=504, detail="Sarvam TTS request timed out") from exc

