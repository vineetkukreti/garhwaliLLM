#!/usr/bin/env python3
"""Create the operational MongoDB used by the Kafal AI UI.

Corpus release databases remain read-only mirrors. This database stores mutable
application state: users, workspaces, review assignments/decisions, annotations,
feedback, imports, release jobs, preferences, API integrations and audit events.
"""

from __future__ import annotations

import os
from datetime import datetime, timezone

from pymongo import ASCENDING, DESCENDING, MongoClient

URI = os.getenv("MONGO_URI", "mongodb://127.0.0.1:27117")
DB_NAME = os.getenv("MONGO_DATABASE", "garhwali_mt_platform")

INDEXES = {
    "users": [([("email", ASCENDING)], {"unique": True}), (["status"], {})],
    "workspaces": [([("slug", ASCENDING)], {"unique": True})],
    "items": [([("item_id", ASCENDING)], {"unique": True}), (["status", "record_type"], {}), (["dataset.release_id", "split"], {})],
    "assignments": [([("item_id", ASCENDING), ("stage", ASCENDING)], {"unique": True}), (["reviewer_id", "status", "due_at"], {})],
    "decisions": [([("item_id", ASCENDING), ("stage", ASCENDING), ("reviewer_id", ASCENDING)], {"unique": True}), (["created_at"], {})],
    "annotations": [([("item_id", ASCENDING), ("annotator_id", ASCENDING)], {"unique": True}), (["quality_status", "created_at"], {})],
    "feedback": [([("feedback_id", ASCENDING)], {"unique": True}), (["status", "created_at"], {})],
    "audit_events": [([("occurred_at", DESCENDING)], {}), (["entity.type", "entity.id"], {}), (["actor.id"], {})],
    "imports": [([("import_id", ASCENDING)], {"unique": True}), (["status", "created_at"], {})],
    "release_jobs": [([("release_id", ASCENDING)], {"unique": True}), (["status", "created_at"], {})],
    "tag_definitions": [([("tag_id", ASCENDING)], {"unique": True})],
    "preferences": [([("user_id", ASCENDING)], {"unique": True})],
    "api_integrations": [([("integration_id", ASCENDING)], {"unique": True})],
    "saved_views": [([("user_id", ASCENDING), ("name", ASCENDING)], {"unique": True})],
    "ui_state": [([("user_id", ASCENDING), ("screen", ASCENDING)], {"unique": True}), (["updated_at"], {})],
}


def keys(value):
    return [(item, ASCENDING) if isinstance(item, str) else item for item in value]


def main() -> None:
    client = MongoClient(URI, serverSelectionTimeoutMS=3000)
    client.admin.command("ping")
    database = client[DB_NAME]
    for collection, specs in INDEXES.items():
        if collection not in database.list_collection_names():
            database.create_collection(collection)
        for fields, options in specs:
            database[collection].create_index(keys(fields), **options)

    now = datetime.now(timezone.utc)
    database.workspaces.update_one(
        {"slug": "garhwali-v4-research"},
        {"$setOnInsert": {"name": "Garhwali v4 Research", "status": "active", "created_at": now}},
        upsert=True,
    )
    database.users.update_one(
        {"email": "vineet@kafal-ai.local"},
        {"$setOnInsert": {"display_name": "Vineet Kukreti", "roles": ["owner", "researcher", "adjudicator"], "status": "active", "created_at": now}},
        upsert=True,
    )
    for tag_id, label, color in (
        ("HINDI_LEAKAGE", "Hindi leakage", "red"),
        ("MORPHOLOGY", "Morphology and agreement", "blue"),
        ("DIALECT_VARIANT", "Dialect variation", "teal"),
        ("ORTHOGRAPHY", "Devanagari spelling", "amber"),
        ("MISTRANSLATION", "Semantic shift", "red"),
    ):
        database.tag_definitions.update_one(
            {"tag_id": tag_id}, {"$setOnInsert": {"label": label, "color": color, "active": True}}, upsert=True
        )
    print({"database": DB_NAME, "collections": sorted(database.list_collection_names())})


if __name__ == "__main__":
    main()
