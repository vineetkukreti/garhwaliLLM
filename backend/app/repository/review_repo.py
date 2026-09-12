"""Mongo-backed repository for mutable review-platform state."""
from __future__ import annotations
from datetime import datetime, timezone
from typing import Any, Optional
from uuid import uuid4
from pymongo import MongoClient, ReturnDocument
from pymongo.errors import PyMongoError
from ..config import settings

def utcnow() -> datetime:
    return datetime.now(timezone.utc)

class MongoReviewRepository:
    def __init__(self) -> None:
        self.client = MongoClient(settings.mongo_uri, serverSelectionTimeoutMS=3000)
        self.database = self.client[settings.mongo_db_name]
        self.client.admin.command("ping")
        self.items, self.audit, self.tags = self.database.items, self.database.audit_events, self.database.tag_definitions
        self._ensure_indexes_and_seed()

    def _ensure_indexes_and_seed(self) -> None:
        self.items.create_index("item_id", unique=True)
        self.items.create_index([("status", 1), ("record_type", 1)])
        self.audit.create_index([("occurred_at", -1)])
        self.tags.create_index("tag_id", unique=True)
        samples = [
            {"item_id": "V3-B03-0142", "record_type": "sentence_pair", "source": "मैं कल गाँव जा रहा हूँ।", "target": "मि काल गौं जाणु छौं।", "status": "candidate", "priority": "High", "batch": "B-03", "tags": ["HINDI_LEAKAGE", "PROGRESSIVE_ASPECT"]},
            {"item_id": "LEX-00042", "record_type": "lexeme", "source": "माँ", "target": "ब्वै", "status": "needs_review", "priority": "Medium", "batch": "core_117", "tags": ["GENDER_NUMBER"]},
            {"item_id": "V3-B02-0088", "record_type": "sentence_pair", "source": "वह घर पर था।", "target": "उ घौर पर छौ।", "status": "conflict", "priority": "High", "batch": "B-02", "tags": ["MORPHOLOGY"]},
        ]
        for sample in samples:
            sample.update(created_at=utcnow(), updated_at=utcnow())
            self.items.update_one({"item_id": sample["item_id"]}, {"$setOnInsert": sample}, upsert=True)

    @property
    def tag_definitions(self) -> list[dict[str, Any]]:
        return list(self.tags.find({}, {"_id": 0}).sort("tag_id", 1))

    def health(self) -> dict[str, Any]:
        self.client.admin.command("ping")
        return {"status": "connected", "database": settings.mongo_db_name}

    def get_dashboard_metrics(self) -> dict[str, Any]:
        return {"queue_count": self.items.count_documents({"status": {"$in": ["candidate", "needs_review", "needs_correction"]}}), "adjudication_count": self.items.count_documents({"status": "conflict"}), "verified_gold_count": self.items.count_documents({"status": "gold"}), "total_items": self.items.count_documents({})}

    def claim_next(self, reviewer_id: str, stage: str) -> Optional[dict[str, Any]]:
        item = self.items.find_one_and_update(
            {"status": {"$in": ["candidate", "needs_review"]}, "claimed_by": {"$in": [None, reviewer_id]}},
            {"$set": {"claimed_by": reviewer_id, "claimed_stage": stage, "claimed_at": utcnow(), "updated_at": utcnow()}},
            sort=[("created_at", 1)], return_document=ReturnDocument.AFTER, projection={"_id": 0})
        if item:
            self._audit(reviewer_id, "queue.claimed", "item", item["item_id"], {"stage": stage})
        return item

    def record_decision(self, item_id: str, reviewer_id: str, decision: str, corrected_text: Optional[str], tags: list[str], notes: Optional[str] = None) -> dict[str, Any]:
        status = {"correct": "reviewed", "needs_correction": "needs_correction", "reject": "rejected"}[decision]
        changes: dict[str, Any] = {"status": status, "updated_at": utcnow()}
        if corrected_text: changes["target"] = corrected_text
        item = self.items.find_one_and_update({"item_id": item_id}, {"$set": changes, "$addToSet": {"tags": {"$each": tags}}}, return_document=ReturnDocument.AFTER, projection={"_id": 0})
        if not item: return {"ok": False, "item_id": item_id, "status": "not_found"}
        decision_id = f"DEC-{uuid4().hex.upper()}"
        self.database.decisions.insert_one({"decision_id": decision_id, "item_id": item_id, "reviewer_id": reviewer_id, "stage": item.get("claimed_stage", "bilingual_first_pass"), "decision": decision, "corrected_text": corrected_text, "tags": tags, "notes": notes, "created_at": utcnow()})
        self._audit(reviewer_id, f"review.{decision}", "item", item_id, {"decision_id": decision_id})
        return {"ok": True, "item_id": item_id, "status": status, "decision_id": decision_id}

    def save_feedback(self, payload: dict[str, Any]) -> dict[str, Any]:
        feedback_id = f"FB-{uuid4().hex[:12].upper()}"
        self.database.feedback.insert_one({**payload, "feedback_id": feedback_id, "status": "candidate", "created_at": utcnow()})
        self._audit(str(payload.get("reviewer_id", "web_user")), "feedback.created", "feedback", feedback_id, {})
        return {"ok": True, "message": "Feedback saved to the human-review candidate queue.", "record_id": feedback_id}

    def search_items(self, query: str = "", limit: int = 50) -> list[dict[str, Any]]:
        selector: dict[str, Any] = {}
        if query: selector["$or"] = [{field: {"$regex": query, "$options": "i"}} for field in ("item_id", "source", "target")]
        return list(self.items.find(selector, {"_id": 0}).limit(limit))

    def _audit(self, actor_id: str, action: str, entity_type: str, entity_id: str, detail: dict[str, Any]) -> None:
        self.audit.insert_one({"event_id": f"AUD-{uuid4().hex.upper()}", "occurred_at": utcnow(), "actor": {"id": actor_id}, "action": action, "entity": {"type": entity_type, "id": entity_id}, "detail": detail})

try:
    review_repo = MongoReviewRepository()
except PyMongoError as exc:
    raise RuntimeError(f"MongoDB is required for review persistence: {exc}") from exc
