from fastapi import APIRouter
from ...config import settings

router = APIRouter(tags=["System Status"])

@router.get("/health")
def health():
    return {"status": "ok", "app": settings.app_name, "version": settings.version}

@router.get("/ready")
def ready():
    try:
        from ...core.translator import engine
        from ..dependencies import get_translator
        trans = engine.translator or get_translator()
        ver = getattr(trans, "model_version", "v4.0-production")
        return {"status": "ready", "model_version": ver}
    except Exception:
        return {"status": "degraded", "model_version": "simulated"}
