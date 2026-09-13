"""Persistence endpoints shared by the Kafal AI application screens."""
from datetime import datetime, timezone
from typing import Optional
from fastapi import APIRouter, Query
from ...models.schemas import UIStateUpsert, UserSessionCreate
from ...repository.review_repo import review_repo

router = APIRouter(prefix="/v1/platform", tags=["Platform Persistence"])

@router.get("/bootstrap")
def bootstrap():
    db = review_repo.database
    return {
        "persistence": review_repo.health(),
        "dashboard": review_repo.get_dashboard_metrics(),
        "workspace": db.workspaces.find_one({"status": "active"}, {"_id": 0}),
        "tags": list(db.tag_definitions.find({"active": True}, {"_id": 0})),
    }

@router.post("/users/session")
def record_user_session(body: UserSessionCreate):
    """Create or update a platform user and append a login/session event."""
    return review_repo.record_user_session(body.model_dump())

@router.get("/ui-state/{user_id}/{screen}")
def get_ui_state(user_id: str, screen: str):
    return review_repo.database.ui_state.find_one({"user_id": user_id, "screen": screen}, {"_id": 0}) or {"user_id": user_id, "screen": screen, "state": {}}

@router.put("/ui-state/{screen}")
def save_ui_state(screen: str, body: UIStateUpsert):
    now = datetime.now(timezone.utc)
    review_repo.database.ui_state.update_one(
        {"user_id": body.user_id, "screen": screen},
        {"$set": {"state": body.state, "updated_at": now}, "$setOnInsert": {"created_at": now}},
        upsert=True,
    )
    review_repo._audit(body.user_id, "ui.state_saved", "screen", screen, {})
    return {"ok": True, "screen": screen, "updated_at": now}

@router.get("/audit")
def audit(
    search: Optional[str] = Query(None, description="Search term in actor, action, or entity"),
    action: Optional[str] = Query(None, description="Action filter"),
    page: int = Query(1, ge=1, description="1-indexed page number"),
    page_size: int = Query(25, ge=1, le=200, description="Events per page"),
    limit: Optional[int] = Query(None, ge=1, le=500),
    skip: Optional[int] = Query(None, ge=0),
):
    """Retrieve paginated immutable audit events from MongoDB."""
    return review_repo.get_audit_events(
        search=search,
        action=action,
        page=page,
        page_size=page_size,
        limit=limit,
        skip=skip,
    )
