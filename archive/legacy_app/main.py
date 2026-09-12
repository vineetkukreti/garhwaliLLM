"""FastAPI Backend REST API Service for Garhwali MT.

Exposes endpoints for external consumption:
- POST /v1/translate   (Text translation between gbm, hi, en)
- POST /v1/feedback    (User correction reporting)
- POST /v1/transcribe  (Speech-to-text proxy)
- POST /v1/tts         (Text-to-speech proxy)
- GET  /v1/speech/status
- GET  /health
- GET  /ready

Interactive OpenAPI documentation is available at:
- /docs  (Swagger UI)
- /redoc (ReDoc)
"""

from __future__ import annotations

import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from garhwali_mt import __version__
from app.api import api_router
from app.api import dependencies as deps
from app import speech
from app.ui import ui_router

app = FastAPI(
    title="Garhwali Translation REST API",
    description="Production REST API for Garhwali (gbm) <-> Hindi (hi) neural translation and speech services.",
    version=__version__,
    lifespan=deps.lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# Enable CORS for external client applications (mobile, web, microservices)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount the core REST API
app.include_router(api_router)

# Mount the separate UI router (can be disabled in headless API deployments via SERVE_UI=0)
if os.getenv("SERVE_UI", "1").lower() not in ("0", "false", "no"):
    app.include_router(ui_router)

# Backward-compatibility references for existing tests and legacy scripts
translator = deps.translator
generation_lock = deps.generation_lock

__all__ = ["app", "speech", "translator", "generation_lock"]
