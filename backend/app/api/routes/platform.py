"""Persistence endpoints shared by the Kafal AI application screens."""
from datetime import datetime, timezone
from typing import Any, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from ...models.schemas import UIStateUpsert, UserSessionCreate
from ...repository.review_repo import review_repo
from ..auth import get_current_user, require_role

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
def record_user_session(body: UserSessionCreate, current_user: dict[str, Any] = Depends(get_current_user)):
    """Create or update a platform user and append a login/session event (requires authentication)."""
    # Verify the user is updating their own session or is admin
    if current_user.get("_id") != body.user_id and current_user.get("role") != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Cannot record session for another user.")
    return review_repo.record_user_session(body.model_dump())

@router.get("/ui-state/{user_id}/{screen}")
def get_ui_state(user_id: str, screen: str, current_user: dict[str, Any] = Depends(get_current_user)):
    """Retrieve UI state for authenticated user."""
    if current_user.get("_id") != user_id and current_user.get("role") != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Cannot access UI state of another user.")
    return review_repo.database.ui_state.find_one({"user_id": user_id, "screen": screen}, {"_id": 0}) or {"user_id": user_id, "screen": screen, "state": {}}

@router.put("/ui-state/{screen}")
def save_ui_state(screen: str, body: UIStateUpsert, current_user: dict[str, Any] = Depends(get_current_user)):
    """Persist UI state for authenticated user."""
    if current_user.get("_id") != body.user_id and current_user.get("role") != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Cannot modify UI state of another user.")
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
    _admin: dict[str, Any] = Depends(require_role(["admin"])),
):
    """Retrieve paginated immutable audit events from MongoDB (admin-only)."""
    return review_repo.get_audit_events(
        search=search,
        action=action,
        page=page,
        page_size=page_size,
        limit=limit,
        skip=skip,
    )
