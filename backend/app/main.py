"""Unified FastAPI Production Application for Garhwali MT Platform."""

from __future__ import annotations
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
import os
from .api.routes import inference, speech as speech_router, annotation, review, diagnostics, system, platform, data_catalog, auth
from . import speech as speech_module
from .api import dependencies as deps

is_container = bool(
    os.getenv("CONTAINER_APP_NAME")
    or os.getenv("KUBERNETES_SERVICE_HOST")
    or os.getenv("AZURE_CONTAINER_APPS_ENVIRONMENT_ID")
)
is_prod = settings.environment.lower() in ("production", "prod") or os.getenv("ENVIRONMENT", "").lower() in ("production", "prod") or is_container
enable_docs = os.getenv("ENABLE_DOCS", "false").lower() in ("true", "1")
docs_url = "/docs" if (not is_prod or enable_docs) else None
redoc_url = "/redoc" if (not is_prod or enable_docs) else None
openapi_url = "/openapi.json" if (not is_prod or enable_docs) else None

app = FastAPI(
    title=settings.app_name,
    description="Unified REST API for Neural MT Translation, Sarvam Audio, Annotation Studio, Review Platform, and Diagnostic Benchmarks.",
    version=settings.version,
    docs_url=docs_url,
    redoc_url=redoc_url,
    openapi_url=openapi_url,
)

# Enable CORS for Frontend UI
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount all unified routers
app.include_router(system.router)
app.include_router(auth.router)
app.include_router(inference.router)
app.include_router(speech_router.router)
app.include_router(annotation.router)
app.include_router(review.router)
app.include_router(diagnostics.router)
app.include_router(platform.router)
app.include_router(data_catalog.router)

import os
from starlette.responses import RedirectResponse

@app.get("/space")
async def redirect_to_live_space():
    """Permanent vanity redirect to the live Kafal AI platform on Azure."""
    target = os.getenv("LIVE_SPACE_URL", "https://www.kafalai.in")
    return RedirectResponse(url=target, status_code=307)

# Backward-compatibility references for existing tests and legacy scripts
from .core.translator import engine
speech = speech_module
translator = engine.translator or deps.translator
generation_lock = deps.generation_lock

# Serve Frontend SPA if built dist exists
from pathlib import Path
from fastapi import HTTPException
from starlette.responses import FileResponse
from fastapi.staticfiles import StaticFiles

PROJECT_ROOT = Path(__file__).resolve().parents[2]
dist_dir = PROJECT_ROOT / "frontend" / "dist"

if dist_dir.is_dir() and (dist_dir / "index.html").is_file():
    assets_dir = dist_dir / "assets"
    if assets_dir.is_dir():
        app.mount("/assets", StaticFiles(directory=str(assets_dir)), name="assets")

    @app.get("/")
    async def serve_root():
        return FileResponse(dist_dir / "index.html")

    @app.get("/{full_path:path}")
    async def serve_spa(full_path: str):
        if full_path.startswith(("v1", "docs", "redoc", "health", "openapi.json")):
            raise HTTPException(status_code=404, detail="Not Found")
        target = dist_dir / full_path
        if target.is_file():
            return FileResponse(target)
        return FileResponse(dist_dir / "index.html")
else:
    @app.get("/")
    def root_index():
        return {
            "platform": settings.app_name,
            "version": settings.version,
            "docs": "/docs",
            "health": "/health",
            "status": "online"
        }

__all__ = ["app", "speech", "translator", "generation_lock"]
