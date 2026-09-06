from __future__ import annotations

import os
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, HTTPException, Query

from .importer import import_project
from .models import DecisionCreate, QueueClaimRequest, ReviewStage
from .repository import MemoryRepository, MongoRepository
from .service import ReviewService


def build_service() -> ReviewService:
    uri = os.getenv("MONGO_URI")
    if not uri:
        # Explicitly non-persistent fallback for UI/API development; production must set MONGO_URI.
        return ReviewService(MemoryRepository())
    return ReviewService(MongoRepository(uri, os.getenv("MONGO_DATABASE", "garhwali_review")))


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.service = build_service()
    app.state.service.bootstrap()
    yield


app = FastAPI(title="Garhwali Review Platform API", version="0.1.0", lifespan=lifespan)


def service() -> ReviewService: return app.state.service


def configured_project_root() -> Path:
    """Import scope is fixed by deployment, never a caller-controlled filesystem path."""
    root = Path(os.getenv("REVIEW_PROJECT_ROOT", Path(__file__).resolve().parents[3])).resolve()
    if not (root / "resources").is_dir() or not (root / "data" / "curated").is_dir():
        raise HTTPException(500, "REVIEW_PROJECT_ROOT is not a Garhwali project root")
    return root


@app.get("/health")
def health(): return {"ok": True}

@app.get("/v1/tags")
def tags(): return service().repo.values("tag_definitions")

@app.get("/v1/dashboard")
def dashboard(): return service().dashboard()

@app.post("/v1/queue/claim")
def claim(request: QueueClaimRequest): return service().claim_next(request)

@app.post("/v1/items/{item_id}/decision")
def submit(item_id: str, reviewer_id: str, stage: ReviewStage, body: DecisionCreate):
    try: return service().submit(item_id, reviewer_id, stage, body)
    except KeyError as e: raise HTTPException(404, str(e))
    except PermissionError as e: raise HTTPException(403, str(e))
    except ValueError as e: raise HTTPException(409, str(e))

@app.get("/v1/search")
def search(q: str = "", state: str | None = None, limit: int = Query(50, ge=1, le=200)):
    return service().search(q, state, limit)

@app.get("/v1/release-preview")
def release_preview(): return service().release_preview()

@app.post("/v1/import/preview")
def import_preview():
    return import_project(service().repo, configured_project_root(), commit=False).as_dict()

# Intentionally an explicit operator endpoint. Deployment should put this behind admin auth.
@app.post("/v1/import/commit")
def import_commit():
    return import_project(service().repo, configured_project_root(), commit=True).as_dict()
