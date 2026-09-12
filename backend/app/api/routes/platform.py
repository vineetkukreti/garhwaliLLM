"""Persistence endpoints shared by the Kafal AI application screens."""
from datetime import datetime, timezone
from fastapi import APIRouter
from ...models.schemas import UIStateUpsert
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
def audit(limit: int = 100):
    return list(review_repo.database.audit_events.find({}, {"_id": 0}).sort("occurred_at", -1).limit(min(max(limit, 1), 500)))
