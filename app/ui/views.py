"""HTML view controllers decoupled from the backend REST API."""

from __future__ import annotations

from pathlib import Path
from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse

ui_router = APIRouter(tags=["Frontend UI"])
TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"


@ui_router.get("/", response_class=HTMLResponse)
def speak_page() -> HTMLResponse:
    """Render the translation and speech interaction interface."""
    page = TEMPLATES_DIR / "speak.html"
    if not page.exists():
        raise HTTPException(status_code=404, detail="speak.html template not found")
    return HTMLResponse(page.read_text(encoding="utf-8"))


@ui_router.get("/annotate", response_class=HTMLResponse)
def annotate_page() -> HTMLResponse:
    """Render the phone-first translation annotation tool."""
    page = TEMPLATES_DIR / "annotate.html"
    if not page.exists():
        raise HTTPException(status_code=404, detail="annotate.html template not found")
    return HTMLResponse(page.read_text(encoding="utf-8"))
