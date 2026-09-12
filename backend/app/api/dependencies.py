"""Shared dependencies, lifecycle management, and singleton instances for the API."""

from __future__ import annotations

import asyncio
import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException

from garhwali_mt.inference import Translator
from garhwali_mt.services.feedback import append_feedback
from garhwali_mt.utils.paths import project_root, resolve_project_path

translator: Translator | None = None
generation_lock = asyncio.Lock()

FEEDBACK_PATH = project_root() / "data" / "staging" / "annotations.jsonl"

MODEL_CANDIDATES = (
    "artifacts/outputs/mt5-small-v4-production/best",
    "artifacts/outputs/mt5-small-v3-gold-expansion/best",
    "outputs/mt5-small-v4-production/best",
    "outputs/mt5-small-v3-gold-expansion/best",
    "artifacts/models/v2/best",
    "artifacts/models/v1",
    "mt5_garhwali_fine_tuned",
)


def load_dotenv(path: Path | None = None) -> None:
    """Load simple KEY=VALUE lines without overriding the process environment."""
    if path is None:
        try:
            path = project_root() / ".env"
        except Exception:
            path = Path(".env")
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key, value = key.strip(), value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


def get_default_model_path() -> str | None:
    """Finds the best available model directory if not explicitly provided."""
    for rel_path in MODEL_CANDIDATES:
        try:
            resolved = resolve_project_path(rel_path)
            if resolved.is_dir():
                return str(resolved)
        except Exception:
            continue
    return None


def get_translator() -> Translator:
    """Dependency that returns the active model Translator instance or raises 503."""
    global translator
    if translator is not None:
        return translator
    try:
        from ..core.translator import engine
        if engine.translator is not None:
            translator = engine.translator
            return translator
    except Exception:
        pass
    raise HTTPException(status_code=503, detail="Model is not loaded")


def get_generation_lock() -> asyncio.Lock:
    """Dependency for ensuring single-threaded generation concurrency."""
    return generation_lock


def get_feedback_path() -> Path:
    """Returns the canonical annotations staging path."""
    return FEEDBACK_PATH


@asynccontextmanager
async def lifespan(_: FastAPI):
    """Initializes the Translator on startup if GARHWALI_MODEL_PATH is set or default is found."""
    global translator
    load_dotenv()
    model_path = os.getenv("GARHWALI_MODEL_PATH") or get_default_model_path()
    if model_path:
        resolved = resolve_project_path(model_path)
        if resolved.is_dir():
            translator = await asyncio.to_thread(Translator, resolved)
    yield
    translator = None
