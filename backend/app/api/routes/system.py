from fastapi import APIRouter
from ...config import settings

router = APIRouter(tags=["System Status"])

@router.get("/health")
def health():
    return {"status": "ok", "app": settings.app_name, "version": settings.version}

@router.get("/ready")
def ready():
    try:
        from ...dependencies import get_translator
        translator = get_translator()
        ver = getattr(translator, "model_version", "v4.0-production")
    except Exception:
        ver = "v4.0-production"
    return {"status": "ready", "model_version": ver}
