"""Shared dependencies, lifecycle management, and singleton instances for the API."""

from __future__ import annotations

import asyncio
import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException

from garhwali_mt.inference import Translator

translator: Translator | None = None
generation_lock = asyncio.Lock()

FEEDBACK_PATH = Path(__file__).resolve().parents[2] / "data" / "staging" / "annotations.jsonl"


def get_translator() -> Translator:
    """Dependency that returns the active model Translator instance or raises 503."""
    if translator is None:
        raise HTTPException(status_code=503, detail="Model is not loaded")
    return translator


def get_generation_lock() -> asyncio.Lock:
    """Dependency for ensuring single-threaded generation concurrency."""
    return generation_lock


def get_feedback_path() -> Path:
    """Returns the canonical annotations staging path."""
    return FEEDBACK_PATH


@asynccontextmanager
async def lifespan(_: FastAPI):
    """Initializes the Translator on startup if GARHWALI_MODEL_PATH is set."""
    global translator
    model_path = os.getenv("GARHWALI_MODEL_PATH")
    if model_path:
        translator = await asyncio.to_thread(Translator, model_path)
    yield
    translator = None
