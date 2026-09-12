"""Garhwali MT REST API package."""

from fastapi import APIRouter

from .routes.speech import router as speech_router
from .routes.system import router as system_router
from .routes.translation import router as translation_router

api_router = APIRouter()
api_router.include_router(system_router)
api_router.include_router(translation_router)
api_router.include_router(speech_router)

__all__ = ["api_router"]
