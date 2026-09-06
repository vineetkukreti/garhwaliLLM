from __future__ import annotations

import argparse
import hashlib
import os
import unicodedata
from collections import defaultdict
from typing import Any

from pymongo import UpdateOne

from .repository import MongoRepository


def normalized(value: str | None) -> str:
    return " ".join(unicodedata.normalize("NFC", value or "").casefold().split())


def semantic_key(record: dict[str, Any]) -> str:
    source = normalized(record.get("source_text"))
    target = normalized(record.get("target_text"))
    if source and target:
        payload = "\u241f".join(sorted((source, target)))
        return "pair:" + hashlib.sha256(payload.encode("utf-8")).hexdigest()
    return "record:" + record["content_hash"].removeprefix("sha256:")


def deduplicate(repo: MongoRepository, batch_size: int = 1000) -> dict[str, int]:
    canonical: dict[str, str] = {}
    duplicate_of: dict[str, str] = {}
    source_ops: list[UpdateOne] = []
    scanned = 0

    def flush_sources() -> None:
        nonlocal source_ops
        if source_ops:
            repo.db.source_records.bulk_write(source_ops, ordered=False)
            source_ops = []

    cursor = repo.db.source_records.find({}, {"source_text": 1, "target_text": 1, "content_hash": 1}).sort("_id", 1)
    for record in cursor:
        scanned += 1
        key = semantic_key(record)
        first = canonical.setdefault(key, record["_id"])
        source_ops.append(UpdateOne({"_id": record["_id"]}, {"$set": {"semantic_key": key}}))
        if first != record["_id"]:
            duplicate_of[record["_id"]] = first
        if len(source_ops) >= batch_size:
            flush_sources()
    flush_sources()

    item_ops: list[UpdateOne] = []
    for duplicate_id, canonical_id in duplicate_of.items():
        item_ops.append(UpdateOne(
            {"_id": duplicate_id, "state": "queued_r1", "decisions": {"$size": 0}},
            {"$set": {"state": "excluded", "duplicate_of": canonical_id, "exclusion_reason": "semantic_duplicate"}},
        ))
        if len(item_ops) >= batch_size:
            repo.db.review_items.bulk_write(item_ops, ordered=False)
            item_ops = []
    if item_ops:
        repo.db.review_items.bulk_write(item_ops, ordered=False)
    return {"scanned": scanned, "unique_semantic_items": len(canonical), "duplicate_occurrences_excluded": len(duplicate_of)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Exclude exact or direction-reversed semantic duplicates from review queues")
    parser.add_argument("--commit", action="store_true", help="Required acknowledgement; no changes are made without it")
    args = parser.parse_args()
    if not args.commit:
        parser.error("--commit is required")
    uri = os.environ.get("MONGO_URI")
    if not uri:
        parser.error("MONGO_URI is required")
    repo = MongoRepository(uri, os.getenv("MONGO_DATABASE", "garhwali_review"))
    print(deduplicate(repo))


if __name__ == "__main__":
    main()
