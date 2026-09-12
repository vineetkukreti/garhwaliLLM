"""System health and readiness endpoints."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException

import app.api.dependencies as deps

router = APIRouter(tags=["System"])


@router.get("/health")
def health() -> dict:
    """Service liveness probe."""
    return {"status": "ok"}


@router.get("/ready")
def ready() -> dict:
    """Service readiness probe verifying model availability."""
    if deps.translator is None:
        raise HTTPException(status_code=503, detail="Model is not loaded")
    return {
        "status": "ready",
        "model": deps.translator.model_path,
        "model_version": deps.translator.model_version,
    }
