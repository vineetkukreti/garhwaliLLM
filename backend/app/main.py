"""Unified FastAPI Production Application for Garhwali MT Platform."""

from __future__ import annotations
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .api.routes import inference, speech as speech_router, annotation, review, diagnostics, system, platform, data_catalog
from . import speech as speech_module
from .api import dependencies as deps

app = FastAPI(
    title=settings.app_name,
    description="Unified REST API for Neural MT Translation, Sarvam Audio, Annotation Studio, Review Platform, and Diagnostic Benchmarks.",
    version=settings.version,
    docs_url="/docs",
    redoc_url="/redoc"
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
app.include_router(inference.router)
app.include_router(speech_router.router)
app.include_router(annotation.router)
app.include_router(review.router)
app.include_router(diagnostics.router)
app.include_router(platform.router)
app.include_router(data_catalog.router)

# Backward-compatibility references for existing tests and legacy scripts
from .core.translator import engine
speech = speech_module
translator = engine.translator or deps.translator
generation_lock = deps.generation_lock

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
