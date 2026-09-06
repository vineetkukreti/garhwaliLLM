from __future__ import annotations

from collections import defaultdict
from copy import deepcopy
from datetime import datetime
from typing import Any

COLLECTIONS = ("source_records", "review_items", "assignments", "decisions", "audit_events", "tag_definitions")


class MemoryRepository:
    """Small Mongo-shaped repository used by tests and local API fallback only."""
    def __init__(self):
        self.data: dict[str, dict[str, dict[str, Any]]] = defaultdict(dict)

    def bootstrap(self) -> None: pass
    def get(self, collection: str, key: str) -> dict[str, Any] | None:
        value = self.data[collection].get(key)
        return deepcopy(value) if value else None
    def put(self, collection: str, key: str, value: dict[str, Any]) -> None:
        self.data[collection][key] = deepcopy(value)
    def delete(self, collection: str, key: str) -> None: self.data[collection].pop(key, None)
    def values(self, collection: str) -> list[dict[str, Any]]: return [deepcopy(v) for v in self.data[collection].values()]
    def content_hashes(self, collection: str, keys: list[str]) -> dict[str, str]:
        return {key: self.data[collection][key]["content_hash"] for key in keys if key in self.data[collection]}
    def import_records(self, records: list[dict[str, Any]], new_ids: set[str], changed_ids: set[str]) -> None:
        from .models import ItemState, ReviewItem
        for record in records:
            key = record["stable_id"]
            self.put("source_records", key, record)
            if key in new_ids:
                state = ItemState.EXCLUDED if record.get("excluded_from_training") else ItemState.QUEUED_R1
                self.put("review_items", key, ReviewItem(item_id=key, canonical_id=key, state=state).model_dump(mode="json"))
            elif key in changed_ids:
                item = self.get("review_items", key)
                if item:
                    item["source_changed_after_review"] = True
                    self.put("review_items", key, item)


class MongoRepository:
    def __init__(self, uri: str, database: str):
        from pymongo import MongoClient
        self.client = MongoClient(uri, serverSelectionTimeoutMS=3000)
        self.db = self.client[database]

    def bootstrap(self) -> None:
        self.db.source_records.create_index("stable_id", unique=True)
        self.db.source_records.create_index("content_hash")
        self.db.source_records.create_index([("source_version", 1), ("resource_type", 1)])
        self.db.review_items.create_index("item_id", unique=True)
        self.db.review_items.create_index("state")
        self.db.assignments.create_index("item_id", unique=True)
        self.db.assignments.create_index([("reviewer_id", 1), ("lease_until", 1)])
        self.db.decisions.create_index([("item_id", 1), ("stage", 1)], unique=True)
        self.db.audit_events.create_index([("item_id", 1), ("created_at", -1)])
        self.db.tag_definitions.create_index("code", unique=True)

    def get(self, collection: str, key: str) -> dict[str, Any] | None:
        return self.db[collection].find_one({"_id": key}, {"_id": 0})
    def put(self, collection: str, key: str, value: dict[str, Any]) -> None:
        self.db[collection].replace_one({"_id": key}, {"_id": key, **value}, upsert=True)
    def delete(self, collection: str, key: str) -> None:
        self.db[collection].delete_one({"_id": key})
    def values(self, collection: str) -> list[dict[str, Any]]:
        return list(self.db[collection].find({}, {"_id": 0}))
    def content_hashes(self, collection: str, keys: list[str]) -> dict[str, str]:
        cursor = self.db[collection].find({"_id": {"$in": keys}}, {"content_hash": 1})
        return {doc["_id"]: doc["content_hash"] for doc in cursor}
    def import_records(self, records: list[dict[str, Any]], new_ids: set[str], changed_ids: set[str]) -> None:
        from pymongo import ReplaceOne, UpdateOne
        from .models import ItemState, ReviewItem
        source_ops = [ReplaceOne({"_id": record["stable_id"]}, {"_id": record["stable_id"], **record}, upsert=True) for record in records]
        if source_ops:
            self.db.source_records.bulk_write(source_ops, ordered=False)
        item_ops = []
        by_id = {record["stable_id"]: record for record in records}
        for key in new_ids:
            record = by_id[key]
            state = ItemState.EXCLUDED if record.get("excluded_from_training") else ItemState.QUEUED_R1
            item = ReviewItem(item_id=key, canonical_id=key, state=state).model_dump(mode="json")
            item_ops.append(UpdateOne({"_id": key}, {"$setOnInsert": {"_id": key, **item}}, upsert=True))
        for key in changed_ids:
            item_ops.append(UpdateOne({"_id": key}, {"$set": {"source_changed_after_review": True}}))
        if item_ops:
            self.db.review_items.bulk_write(item_ops, ordered=False)

    def claim_item(self, state: str, reviewer_id: str, stage: str, lease_until: datetime) -> dict[str, Any] | None:
        from pymongo import ReturnDocument
        now = datetime.now(lease_until.tzinfo)
        query: dict[str, Any] = {
            "state": state,
            "$or": [{"lease_claim": {"$exists": False}}, {"lease_claim.lease_until": {"$lte": now}}],
        }
        if stage == "r2":
            query["r1_reviewer_id"] = {"$ne": reviewer_id}
        item = self.db.review_items.find_one_and_update(
            query,
            {"$set": {"lease_claim": {"reviewer_id": reviewer_id, "stage": stage, "lease_until": lease_until}}},
            sort=[("created_at", 1)],
            return_document=ReturnDocument.AFTER,
        )
        if item:
            item.pop("_id", None)
        return item

    def dashboard_summary(self) -> dict[str, Any]:
        by_state = {row["_id"]: row["count"] for row in self.db.review_items.aggregate([
            {"$group": {"_id": "$state", "count": {"$sum": 1}}}
        ])}
        return {
            "items": sum(by_state.values()),
            "by_state": by_state,
            "active_leases": self.db.assignments.count_documents({"completed_at": None, "lease_until": {"$gt": datetime.now().astimezone()}}),
        }

    def search_items(self, query: str, state: str | None, limit: int) -> list[dict[str, Any]]:
        import re
        item_query: dict[str, Any] = {}
        if state:
            item_query["state"] = state
        if query.strip():
            pattern = re.escape(query.strip())
            source_query = {"$or": [
                {"source_text": {"$regex": pattern, "$options": "i"}},
                {"target_text": {"$regex": pattern, "$options": "i"}},
                {"source_path": {"$regex": pattern, "$options": "i"}},
                {"resource_type": {"$regex": pattern, "$options": "i"}},
            ]}
            source_ids = [doc["_id"] for doc in self.db.source_records.find(source_query, {"_id": 1}).limit(limit * 4)]
            item_query["canonical_id"] = {"$in": source_ids}
        items = list(self.db.review_items.find(item_query).limit(limit))
        ids = [item["canonical_id"] for item in items]
        records = {doc["_id"]: doc for doc in self.db.source_records.find({"_id": {"$in": ids}})}
        results = []
        for item in items:
            item.pop("_id", None)
            record = records.get(item["canonical_id"], {})
            record.pop("_id", None)
            results.append({"item": item, "record": record})
        return results
