"""Translation and feedback REST API endpoints."""

from __future__ import annotations

import asyncio

from fastapi import APIRouter, HTTPException

import app.api.dependencies as deps
from app.api.schemas import FeedbackRequest, TranslationRequest
from garhwali_mt.services.feedback import append_feedback, build_feedback_record

router = APIRouter(prefix="/v1", tags=["Translation"])


@router.post("/translate")
async def translate(request: TranslationRequest) -> dict:
    """Translate text between Garhwali (gbm), Hindi (hi), and English (en)."""
    translator = deps.get_translator()
    lock = deps.get_generation_lock()

    async with lock:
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


@router.post("/feedback")
def submit_feedback(body: FeedbackRequest) -> dict:
    """Record a user correction to a translation into annotations staging."""
    try:
        record, warnings = build_feedback_record(
            **body.model_dump(),
            model_path=deps.translator.model_path if deps.translator else None,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    deps.append_feedback(deps.get_feedback_path(), record)
    return {"ok": True, "pair_id": record["pair_id"], "warnings": warnings}
