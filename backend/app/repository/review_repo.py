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
        self.client = MongoClient(settings.mongo_uri, serverSelectionTimeoutMS=8000)
        self.database = self.client[settings.mongo_db_name]
        self.client.admin.command("ping")
        self.items, self.audit, self.tags = self.database.items, self.database.audit_events, self.database.tag_definitions
        self.users, self.user_sessions = self.database.users, self.database.user_sessions
        self._ensure_indexes_and_seed()

    def _ensure_indexes_and_seed(self) -> None:
        self.items.create_index("item_id", unique=True)
        self.items.create_index([("status", 1), ("record_type", 1)])
        self.items.create_index("reviewed_by")
        self.items.create_index("consensus_status")
        self.items.create_index("approvals_count")
        self.audit.create_index([("occurred_at", -1)])
        self.tags.create_index("tag_id", unique=True)
        self.database.decisions.create_index("review_id", unique=True)
        self.database.decisions.create_index([("item_id", 1), ("reviewed_at", -1)])
        self.users.create_index(
            "user_id",
            unique=True,
            partialFilterExpression={"user_id": {"$type": "string"}},
        )
        try:
            self.users.create_index("email", unique=True)
        except Exception:
            pass
        self.user_sessions.create_index([("user_id", 1), ("started_at", -1)])

        # Ensure all existing items have multi-reviewer consensus defaults
        self.items.update_many(
            {"reviewed_by": {"$exists": False}},
            {"$set": {
                "reviewed_by": [],
                "reviews": [],
                "approvals_count": 0,
                "rejections_count": 0,
                "corrections_count": 0,
                "consensus_target": 2,
                "consensus_status": "pending"
            }}
        )
        # Raw imported values are immutable evidence. Reviews only propose alternatives.
        self.items.update_many(
            {"original_source": {"$exists": False}},
            [{"$set": {
                "original_source": "$source",
                "original_target": "$target",
            }}],
        )

        samples: list[dict[str, Any]] = [
            {"item_id": "V3-B03-0142", "record_type": "sentence_pair", "source": "मैं कल गाँव जा रहा हूँ।", "target": "मि काल गौं जाणु छौं।", "status": "candidate", "priority": "High", "batch": "B-03", "tags": ["HINDI_LEAKAGE", "PROGRESSIVE_ASPECT"], "domain": "dialogue", "reviewed_by": [], "reviews": [], "approvals_count": 0, "rejections_count": 0, "corrections_count": 0, "consensus_target": 2, "consensus_status": "pending"},
            {"item_id": "LEX-00042", "record_type": "lexeme", "source": "माँ", "target": "ब्वै", "status": "needs_review", "priority": "Medium", "batch": "core_117", "tags": ["GENDER_NUMBER"], "domain": "lexicon", "reviewed_by": [], "reviews": [], "approvals_count": 0, "rejections_count": 0, "corrections_count": 0, "consensus_target": 2, "consensus_status": "pending"},
            {"item_id": "V3-B02-0088", "record_type": "sentence_pair", "source": "वह घर पर था।", "target": "उ घौर पर छौ।", "status": "conflict", "priority": "High", "batch": "B-02", "tags": ["MORPHOLOGY"], "domain": "grammar", "reviewed_by": ["priya.rawat@kafal.ai", "suresh.bhatt@kafal.ai"], "reviews": [
                {"review_id": "REV-PRIYA-001", "reviewer_id": "priya.rawat@kafal.ai", "reviewer_name": "Priya Rawat", "reviewer_role": "reviewer", "decision": "correct", "tags": ["COMMUNITY_VALIDATED"], "notes": "Grammatically acceptable in Srinagar.", "reviewed_at": utcnow().isoformat()},
                {"review_id": "REV-SURESH-001", "reviewer_id": "suresh.bhatt@kafal.ai", "reviewer_name": "Suresh Bhatt", "reviewer_role": "reviewer", "decision": "reject", "tags": ["MORPHOLOGY"], "notes": "Dialect dispute over copula छौ vs छी.", "reviewed_at": utcnow().isoformat()}
            ], "approvals_count": 1, "rejections_count": 1, "corrections_count": 0, "consensus_target": 2, "consensus_status": "conflict"},
        ]
        for sample in samples:
            sample.update(
                original_source=sample.get("source"),
                original_target=sample.get("target"),
                created_at=utcnow(),
                updated_at=utcnow(),
            )
            self.items.update_one({"item_id": sample["item_id"]}, {"$setOnInsert": sample}, upsert=True)

    @property
    def tag_definitions(self) -> list[dict[str, Any]]:
        return list(self.tags.find({}, {"_id": 0}).sort("tag_id", 1))

    def health(self) -> dict[str, Any]:
        self.client.admin.command("ping")
        return {"status": "connected", "database": settings.mongo_db_name}

    def record_user_session(self, profile: dict[str, Any]) -> dict[str, Any]:
        now = utcnow()
        user_id = profile["user_id"]
        session_id = f"SES-{uuid4().hex.upper()}"
        immutable_profile = {**profile, "updated_at": now, "last_seen_at": now}
        self.users.update_one(
            {"user_id": user_id},
            {
                "$set": immutable_profile,
                "$setOnInsert": {"created_at": now},
                "$inc": {"login_count": 1},
            },
            upsert=True,
        )
        self.user_sessions.insert_one({
            "session_id": session_id,
            "user_id": user_id,
            "profile_snapshot": profile,
            "started_at": now,
        })
        self._audit(user_id, "user.session_started", "user", user_id, {"session_id": session_id})
        return {"ok": True, "user_id": user_id, "session_id": session_id, "recorded_at": now}

    def get_dashboard_metrics(self) -> dict[str, Any]:
        return {
            "queue_count": self.items.count_documents({"status": {"$in": ["candidate", "needs_review", "needs_correction", "in_consensus"]}}),
            "adjudication_count": self.items.count_documents({"status": "conflict"}),
            "verified_gold_count": self.items.count_documents({"status": "gold"}),
            "total_items": self.items.count_documents({}),
        }

    def get_consensus_metrics(self, reviewer_id: Optional[str] = None) -> dict[str, Any]:
        total = self.items.count_documents({})
        unreviewed = 0
        reviewed = 0
        if reviewer_id:
            unreviewed = self.items.count_documents({
                "reviewed_by": {"$ne": reviewer_id},
                "consensus_status": {"$in": ["pending", "candidate", "needs_review", "in_consensus"]}
            })
            reviewed = self.items.count_documents({"reviewed_by": reviewer_id})
        else:
            unreviewed = self.items.count_documents({"consensus_status": {"$in": ["pending", "candidate", "needs_review", "in_consensus"]}})

        waiting_second = self.items.count_documents({"approvals_count": 1, "consensus_status": "pending"})
        consensus_gold = self.items.count_documents({"consensus_status": {"$in": ["consensus_reached", "gold"]}})
        conflicts = self.items.count_documents({"consensus_status": "conflict"})

        by_type = {
            "sentence_pair": self.items.count_documents({"record_type": "sentence_pair"}),
            "lexeme": self.items.count_documents({"record_type": "lexeme"}),
            "morphology": self.items.count_documents({"record_type": "morphology"}),
            "grammar_rule": self.items.count_documents({"record_type": "grammar_rule"}),
            "challenge": self.items.count_documents({"record_type": "challenge"}),
        }

        return {
            "total_items": total,
            "unreviewed_by_me": unreviewed,
            "waiting_user_review": unreviewed,
            "reviewed_by_me": reviewed,
            "waiting_second_review": waiting_second,
            "consensus_gold": consensus_gold,
            "conflicts": conflicts,
            "in_adjudication": conflicts,
            "by_type": by_type,
            "by_category": by_type,
            "consensus_target": 2,
        }

    def claim_next(self, reviewer_id: str, stage: str) -> Optional[dict[str, Any]]:
        # Find item not yet reviewed by this reviewer
        item = self.items.find_one_and_update(
            {
                "status": {"$in": ["candidate", "needs_review", "in_consensus"]},
                "reviewed_by": {"$ne": reviewer_id},
                "claimed_by": {"$in": [None, reviewer_id]},
            },
            {"$set": {"claimed_by": reviewer_id, "claimed_stage": stage, "claimed_at": utcnow(), "updated_at": utcnow()}},
            sort=[("approvals_count", -1), ("created_at", 1)],
            return_document=ReturnDocument.AFTER,
            projection={"_id": 0}
        )
        if item:
            self._audit(reviewer_id, "queue.claimed", "item", item["item_id"], {"stage": stage})
        return item

    def record_decision(
        self,
        item_id: str,
        reviewer_id: str,
        decision: str,
        corrected_text: Optional[str] = None,
        tags: Optional[list[str]] = None,
        notes: Optional[str] = None,
        reviewer_name: Optional[str] = None,
        reviewer_role: Optional[str] = None,
    ) -> dict[str, Any]:
        item = self.items.find_one({"item_id": item_id})
        if not item:
            return {"ok": False, "item_id": item_id, "status": "not_found"}

        tags = tags or []
        decision_id = f"DEC-{uuid4().hex.upper()}"
        name = reviewer_name or reviewer_id.split("@")[0].replace(".", " ").title()
        role = reviewer_role or "reviewer"

        review_entry = {
            "review_id": decision_id,
            "reviewer_id": reviewer_id,
            "reviewer_name": name,
            "reviewer_role": role,
            "decision": decision,  # 'correct' | 'needs_correction' | 'reject'
            "corrected_text": corrected_text,
            "tags": tags,
            "notes": notes,
            "reviewed_at": utcnow().isoformat(),
        }

        # Append every submission. Earlier reviewer statements are immutable history.
        prior_reviews = item.get("reviews", [])
        prior_by_reviewer = [r for r in prior_reviews if r.get("reviewer_id") == reviewer_id]
        if prior_by_reviewer:
            review_entry["supersedes_review_id"] = prior_by_reviewer[-1].get("review_id")
        updated_reviews = prior_reviews + [review_entry]

        # Count only the latest submission per reviewer toward consensus.
        latest_reviews: dict[str, dict[str, Any]] = {}
        for review in updated_reviews:
            identity = review.get("reviewer_id")
            if identity and review.get("reviewer_role") != "adjudicator":
                latest_reviews[identity] = review
        active_reviews = list(latest_reviews.values())
        approvals_count = sum(1 for r in active_reviews if r.get("decision") in ("correct", "yes"))
        rejections_count = sum(1 for r in active_reviews if r.get("decision") in ("reject", "no"))
        corrections_count = sum(1 for r in active_reviews if r.get("decision") == "needs_correction")
        consensus_target = item.get("consensus_target", 2)

        # Multi-reviewer consensus evaluation
        if rejections_count > 0 and approvals_count > 0:
            # Disagreement between reviewers! Route to Adjudication
            status = "conflict"
            consensus_status = "conflict"
        elif corrections_count > 0 and approvals_count > 0:
            # Competing corrections / disagreements
            status = "conflict"
            consensus_status = "conflict"
        elif approvals_count >= consensus_target:
            # Multiple independent "Yes" votes reached -> Certified Gold
            status = "gold"
            consensus_status = "consensus_reached"
        elif rejections_count >= 2:
            status = "rejected"
            consensus_status = "rejected"
        elif approvals_count > 0:
            status = "in_consensus"
            consensus_status = "pending"
        elif corrections_count > 0:
            status = "needs_correction"
            consensus_status = "pending"
        else:
            status = "needs_review"
            consensus_status = "pending"

        changes: dict[str, Any] = {
            "status": status,
            "consensus_status": consensus_status,
            "approvals_count": approvals_count,
            "rejections_count": rejections_count,
            "corrections_count": corrections_count,
            "consensus_target": consensus_target,
            "reviews": updated_reviews,
            "updated_at": utcnow(),
        }

        updated_item = self.items.find_one_and_update(
            {"item_id": item_id},
            {
                "$set": changes,
                "$addToSet": {
                    "reviewed_by": reviewer_id,
                    "tags": {"$each": tags},
                },
            },
            return_document=ReturnDocument.AFTER,
            projection={"_id": 0},
        )

        self.database.decisions.insert_one({
            **review_entry,
            "item_id": item_id,
            "original_source": item.get("original_source", item.get("source")),
            "original_target": item.get("original_target", item.get("target")),
        })
        self._audit(
            reviewer_id,
            f"review.{decision}",
            "item",
            item_id,
            {
                "decision_id": decision_id,
                "approvals_count": approvals_count,
                "consensus_target": consensus_target,
                "consensus_status": consensus_status,
                "status": status,
            },
        )

        return {
            "ok": True,
            "item_id": item_id,
            "status": status,
            "consensus_status": consensus_status,
            "approvals_count": approvals_count,
            "consensus_target": consensus_target,
            "decision_id": decision_id,
            "item": updated_item,
        }

    def record_adjudication(
        self,
        item_id: str,
        adjudicator_id: str,
        decision: str,  # 'accept' | 'reject' | 'route'
        adjudicated_text: Optional[str] = None,
        rationale: Optional[str] = None,
        tags: Optional[list[str]] = None,
        adjudicator_name: Optional[str] = None,
    ) -> dict[str, Any]:
        item = self.items.find_one({"item_id": item_id})
        if not item:
            return {"ok": False, "item_id": item_id, "status": "not_found"}

        tags = tags or []
        decision_id = f"ADJ-{uuid4().hex.upper()}"
        name = adjudicator_name or adjudicator_id.split("@")[0].replace(".", " ").title()

        if decision == "accept":
            status = "gold"
            consensus_status = "adjudicated_gold"
        elif decision == "reject":
            status = "rejected"
            consensus_status = "adjudicated_rejected"
        elif decision == "route":
            status = "field_elicitation"
            consensus_status = "field_elicitation"
        else:
            status = "conflict"
            consensus_status = "conflict"

        adjudication_entry = {
            "review_id": decision_id,
            "reviewer_id": adjudicator_id,
            "reviewer_name": name,
            "reviewer_role": "adjudicator",
            "decision": f"adjudicate_{decision}",
            "adjudicated_text": adjudicated_text,
            "tags": tags,
            "notes": rationale,
            "reviewed_at": utcnow().isoformat(),
        }

        updated_reviews = item.get("reviews", []) + [adjudication_entry]

        changes: dict[str, Any] = {
            "status": status,
            "consensus_status": consensus_status,
            "adjudicated_by": adjudicator_id,
            "adjudication_rationale": rationale,
            "reviews": updated_reviews,
            "updated_at": utcnow(),
        }

        updated_item = self.items.find_one_and_update(
            {"item_id": item_id},
            {
                "$set": changes,
                "$addToSet": {
                    "reviewed_by": adjudicator_id,
                    "tags": {"$each": tags},
                },
            },
            return_document=ReturnDocument.AFTER,
            projection={"_id": 0},
        )

        self.database.decisions.insert_one({
            **adjudication_entry,
            "item_id": item_id,
            "original_source": item.get("original_source", item.get("source")),
            "original_target": item.get("original_target", item.get("target")),
        })
        self._audit(
            adjudicator_id,
            f"review.adjudicate_{decision}",
            "item",
            item_id,
            {
                "decision_id": decision_id,
                "decision": decision,
                "adjudicated_text": adjudicated_text,
                "rationale": rationale,
                "status": status,
                "consensus_status": consensus_status,
            },
        )

        return {
            "ok": True,
            "item_id": item_id,
            "status": status,
            "consensus_status": consensus_status,
            "decision_id": decision_id,
            "item": updated_item,
        }

    def save_feedback(self, payload: dict[str, Any]) -> dict[str, Any]:
        feedback_id = f"FB-{uuid4().hex[:12].upper()}"
        self.database.feedback.insert_one({**payload, "feedback_id": feedback_id, "status": "candidate", "created_at": utcnow()})
        self._audit(str(payload.get("reviewer_id", "web_user")), "feedback.created", "feedback", feedback_id, {})
        return {"ok": True, "message": "Feedback saved to the human-review candidate queue.", "record_id": feedback_id}

    def search_items(
        self,
        query: str = "",
        status: Optional[str] = None,
        record_type: Optional[str] = None,
        domain: Optional[str] = None,
        reviewer_id: Optional[str] = None,
        filter_mode: Optional[str] = None,
        page: int = 1,
        page_size: int = 25,
        limit: Optional[int] = None,
        skip: Optional[int] = None,
    ) -> dict[str, Any]:
        selector: dict[str, Any] = {}
        if query:
            selector["$or"] = [{field: {"$regex": query, "$options": "i"}} for field in ("item_id", "source", "target", "gloss", "domain")]
        if record_type and record_type != "all":
            selector["record_type"] = record_type
        if domain and domain != "all":
            selector["domain"] = domain

        # Multi-reviewer consensus & per-reviewer deduplication filtering
        if filter_mode == "unreviewed_by_me" and reviewer_id:
            # NEVER show items already reviewed by this user!
            selector["reviewed_by"] = {"$ne": reviewer_id}
            if not status or status == "all":
                selector["consensus_status"] = {"$in": ["pending", "candidate", "needs_review", "in_consensus"]}
        elif filter_mode == "reviewed_by_me" and reviewer_id:
            # Show items this user has already voted on
            selector["reviewed_by"] = reviewer_id
        elif filter_mode == "waiting_second_review":
            selector["approvals_count"] = 1
            selector["consensus_status"] = "pending"
        elif filter_mode in ("consensus_reached", "gold"):
            selector["consensus_status"] = {"$in": ["consensus_reached", "gold"]}
        elif filter_mode in ("conflict", "conflicts", "adjudication"):
            selector["consensus_status"] = "conflict"
        elif status and status != "all":
            selector["status"] = status

        from .data_repo import paginate_query
        return paginate_query(
            collection=self.items,
            query=selector,
            projection={"_id": 0},
            sort=[("created_at", -1), ("item_id", 1)],
            page=page,
            page_size=page_size,
            skip=skip,
            limit=limit,
        )

    def sync_all_workspace_assets(self, limit_per_type: int = 150) -> dict[str, Any]:
        """Ingest items from all workspace databases into review queue so that all assets are auditable."""
        synced_counts = {"sentence_pair": 0, "lexeme": 0, "morphology": 0, "grammar_rule": 0, "challenge": 0}

        # 1. Corpus Sentence Pairs from garhwali_mt_v4_1
        corpus_col = self.client["garhwali_mt_v4_1"]["sentence_pairs"]
        for doc in corpus_col.find({}).limit(limit_per_type):
            item_id = doc.get("pair_id") or str(doc.get("_id"))
            item = {
                "item_id": item_id,
                "record_type": "sentence_pair",
                "source": doc.get("source") or doc.get("source_text_raw") or "",
                "target": doc.get("target") or doc.get("target_text_raw") or "",
                "gloss": doc.get("gloss_en") or doc.get("domain") or "",
                "domain": doc.get("domain") or "general",
                "dialect": doc.get("dialect") or "srinagariya",
                "priority": "High" if doc.get("split") == "test" else "Medium",
                "batch": doc.get("split") or "v4_1_gold",
                "tags": doc.get("tags") or [doc.get("domain", "general")],
                "consensus_target": 2,
            }
            self.items.update_one(
                {"item_id": item_id},
                {"$setOnInsert": {
                    **item,
                    "status": "needs_review",
                    "consensus_status": "pending",
                    "approvals_count": 0,
                    "rejections_count": 0,
                    "corrections_count": 0,
                    "reviewed_by": [],
                    "reviews": [],
                    "created_at": utcnow(),
                    "updated_at": utcnow(),
                }},
                upsert=True
            )
            synced_counts["sentence_pair"] += 1

        # 2. Lexicon Master from garhwali_mt_linguistics
        lex_col = self.client["garhwali_mt_linguistics"]["lexicon_master"]
        for doc in lex_col.find({}).limit(limit_per_type):
            item_id = f"LEX-{doc.get('id') or doc.get('lemma_gbm_deva')}"
            hi = ", ".join(doc.get("hindi_glosses", [])) if isinstance(doc.get("hindi_glosses"), list) else str(doc.get("hindi_glosses", ""))
            item = {
                "item_id": item_id,
                "record_type": "lexeme",
                "source": hi or doc.get("english_gloss") or "—",
                "target": doc.get("lemma_gbm_deva") or "",
                "gloss": doc.get("english_gloss") or doc.get("part_of_speech") or "",
                "domain": "lexicon",
                "dialect": doc.get("dialect") or "standard_central",
                "priority": "Medium",
                "batch": "lexicon_master",
                "tags": [doc.get("part_of_speech", "noun"), "LEXICAL_ENTRY"],
                "consensus_target": 2,
            }
            self.items.update_one(
                {"item_id": item_id},
                {"$setOnInsert": {
                    **item,
                    "status": "needs_review",
                    "consensus_status": "pending",
                    "approvals_count": 0,
                    "rejections_count": 0,
                    "corrections_count": 0,
                    "reviewed_by": [],
                    "reviews": [],
                    "created_at": utcnow(),
                    "updated_at": utcnow(),
                }},
                upsert=True
            )
            synced_counts["lexeme"] += 1

        # 3. Morphology Paradigms from garhwali_mt_linguistics
        morph_col = self.client["garhwali_mt_linguistics"]["morphology_paradigms"]
        for doc in morph_col.find({}).limit(50):
            paradigms = doc.get("paradigms", [])
            feature = doc.get("feature") or doc.get("id") or "morphology"
            if isinstance(paradigms, list):
                for idx, entry in enumerate(paradigms[:4]):
                    item_id = f"MORPH-{doc.get('id')}-{idx+1}"
                    item = {
                        "item_id": item_id,
                        "record_type": "morphology",
                        "source": entry.get("hindi") or entry.get("base") or feature,
                        "target": entry.get("masc_sg") or entry.get("gbm") or entry.get("expected") or "",
                        "gloss": f"{feature} · {entry.get('person', '')} {entry.get('tense', '')}".strip(),
                        "domain": "morphology",
                        "dialect": "standard_central",
                        "priority": "Medium",
                        "batch": "chatak_1959_morph",
                        "tags": ["MORPHOLOGY_SLOT", feature],
                        "consensus_target": 2,
                    }
                    self.items.update_one(
                        {"item_id": item_id},
                        {"$setOnInsert": {
                            **item,
                            "status": "needs_review",
                            "consensus_status": "pending",
                            "approvals_count": 0,
                            "rejections_count": 0,
                            "corrections_count": 0,
                            "reviewed_by": [],
                            "reviews": [],
                            "created_at": utcnow(),
                            "updated_at": utcnow(),
                        }},
                        upsert=True
                    )
                    synced_counts["morphology"] += 1

        # 4. Grammar Rules from garhwali_mt_linguistics
        rule_col = self.client["garhwali_mt_linguistics"]["grammar_rules"]
        for doc in rule_col.find({}).limit(50):
            item_id = doc.get("rule_id") or f"RULE-{doc.get('id', 'unk')}"
            item = {
                "item_id": item_id,
                "record_type": "grammar_rule",
                "source": doc.get("description") or doc.get("name") or "",
                "target": doc.get("example_correct") or doc.get("pattern") or "",
                "gloss": doc.get("rule_target") or doc.get("category") or "Grammar Rule",
                "domain": "grammar",
                "dialect": "standard_central",
                "priority": "Medium",
                "batch": "grammar_rules",
                "tags": ["GRAMMAR_RULE", doc.get("category", "syntax")],
                "consensus_target": 2,
            }
            self.items.update_one(
                {"item_id": item_id},
                {"$setOnInsert": {
                    **item,
                    "status": "needs_review",
                    "consensus_status": "pending",
                    "approvals_count": 0,
                    "rejections_count": 0,
                    "corrections_count": 0,
                    "reviewed_by": [],
                    "reviews": [],
                    "created_at": utcnow(),
                    "updated_at": utcnow(),
                }},
                upsert=True
            )
            synced_counts["grammar_rule"] += 1

        # 5. Diagnostic Slices from garhwali_mt_benchmarks
        bench_col = self.client["garhwali_mt_benchmarks"]["diagnostic_slices"]
        for doc in bench_col.find({}).limit(50):
            item_id = doc.get("pair_id") or f"CHALLENGE-{doc.get('_id')}"
            item = {
                "item_id": item_id,
                "record_type": "challenge",
                "source": doc.get("source_text_raw") or doc.get("source") or "",
                "target": doc.get("target_text_raw") or doc.get("target") or "",
                "gloss": doc.get("notes") or doc.get("slice_name") or "Diagnostic benchmark slice",
                "domain": doc.get("slice_name") or "benchmark",
                "dialect": "standard_central",
                "priority": "High",
                "batch": "diagnostic_slices",
                "tags": ["BENCHMARK_CHALLENGE", doc.get("slice_name", "slice")],
                "consensus_target": 2,
            }
            self.items.update_one(
                {"item_id": item_id},
                {"$setOnInsert": {
                    **item,
                    "status": "needs_review",
                    "consensus_status": "pending",
                    "approvals_count": 0,
                    "rejections_count": 0,
                    "corrections_count": 0,
                    "reviewed_by": [],
                    "reviews": [],
                    "created_at": utcnow(),
                    "updated_at": utcnow(),
                }},
                upsert=True
            )
            synced_counts["challenge"] += 1

        self.items.update_many(
            {"original_source": {"$exists": False}},
            [{"$set": {"original_source": "$source", "original_target": "$target"}}],
        )
        self._seed_collaborative_states()
        return {"ok": True, "synced": synced_counts, "total_items": self.items.count_documents({})}

    def _seed_collaborative_states(self) -> None:
        """Seed realistic initial multi-reviewer consensus examples."""
        # 1. Waiting for second review (1 approval from Dr. Anita Sharma)
        item1 = self.items.find_one({"record_type": "sentence_pair", "approvals_count": 0})
        if item1:
            self.items.update_one(
                {"item_id": item1["item_id"]},
                {"$set": {
                    "approvals_count": 1,
                    "consensus_status": "pending",
                    "status": "in_consensus",
                    "reviewed_by": ["anita.sharma@kafal.ai"],
                    "reviews": [{
                        "review_id": "REV-ANITA-001",
                        "reviewer_id": "anita.sharma@kafal.ai",
                        "reviewer_name": "Dr. Anita Sharma",
                        "reviewer_role": "linguist",
                        "decision": "correct",
                        "tags": ["ACCURATE", "NATURAL"],
                        "notes": "Verified copula concord against Chatak 1959.",
                        "reviewed_at": utcnow().isoformat(),
                    }],
                }}
            )

        # 2. Consensus Gold (2 approvals from Vineet Kukreti and Dr. Anita Sharma)
        item2 = self.items.find_one({"record_type": "sentence_pair", "item_id": {"$ne": item1["item_id"] if item1 else ""}, "approvals_count": 0})
        if item2:
            self.items.update_one(
                {"item_id": item2["item_id"]},
                {"$set": {
                    "approvals_count": 2,
                    "consensus_status": "consensus_reached",
                    "status": "gold",
                    "reviewed_by": ["vineet@kafal.ai", "anita.sharma@kafal.ai"],
                    "reviews": [
                        {
                            "review_id": "REV-VINEET-002",
                            "reviewer_id": "vineet@kafal.ai",
                            "reviewer_name": "Vineet Kukreti",
                            "reviewer_role": "admin",
                            "decision": "correct",
                            "tags": ["VERIFIED_GOLD"],
                            "notes": "Primary bilingual review passed.",
                            "reviewed_at": utcnow().isoformat(),
                        },
                        {
                            "review_id": "REV-ANITA-002",
                            "reviewer_id": "anita.sharma@kafal.ai",
                            "reviewer_name": "Dr. Anita Sharma",
                            "reviewer_role": "linguist",
                            "decision": "correct",
                            "tags": ["ACCURATE"],
                            "notes": "Independent second review confirmed.",
                            "reviewed_at": utcnow().isoformat(),
                        }
                    ],
                }}
            )

        # 3. Conflicted Case waiting for Adjudication (Disagreement between Anita and Suresh)
        item3 = self.items.find_one({
            "record_type": "sentence_pair",
            "item_id": {"$nin": [item1["item_id"] if item1 else "", item2["item_id"] if item2 else ""]},
            "approvals_count": 0,
        })
        if item3:
            orig_target = item3.get("target", "उ घौर पर छौ।")
            self.items.update_one(
                {"item_id": item3["item_id"]},
                {"$set": {
                    "approvals_count": 1,
                    "corrections_count": 1,
                    "rejections_count": 0,
                    "consensus_status": "conflict",
                    "status": "conflict",
                    "reviewed_by": ["anita.sharma@kafal.ai", "suresh.bhatt@kafal.ai"],
                    "reviews": [
                        {
                            "review_id": "REV-ANITA-003",
                            "reviewer_id": "anita.sharma@kafal.ai",
                            "reviewer_name": "Dr. Anita Sharma",
                            "reviewer_role": "linguist",
                            "decision": "needs_correction",
                            "corrected_text": orig_target,
                            "tags": ["MORPHOLOGY", "PAST_COPULA"],
                            "notes": "Masculine singular subject agreed with छौ under the Chatak 1959 past copula paradigm.",
                            "reviewed_at": utcnow().isoformat(),
                        },
                        {
                            "review_id": "REV-SURESH-003",
                            "reviewer_id": "suresh.bhatt@kafal.ai",
                            "reviewer_name": "Suresh Bhatt",
                            "reviewer_role": "annotator",
                            "decision": "correct",
                            "tags": ["SPOKEN_VARIETY"],
                            "notes": "Spoken variety commonly accepted in local dialogue.",
                            "reviewed_at": utcnow().isoformat(),
                        }
                    ],
                }}
            )

    def get_audit_events(
        self,
        search: Optional[str] = None,
        action: Optional[str] = None,
        page: int = 1,
        page_size: int = 25,
        limit: Optional[int] = None,
        skip: Optional[int] = None,
    ) -> dict[str, Any]:
        selector: dict[str, Any] = {}
        if action and action != "all":
            if action == "review_decisions":
                selector["action"] = {"$regex": "^review\\.(correct|reject|needs_correction)"}
            elif action == "adjudications":
                selector["action"] = {"$regex": "^review\\.adjudicate|^adjudication\\."}
            elif action == "state_saves":
                selector["action"] = "ui.state_saved"
            elif action == "feedback":
                selector["action"] = {"$regex": "^feedback\\."}
            else:
                selector["action"] = action
        if search and search.strip():
            s = search.strip()
            selector["$or"] = [
                {"event_id": {"$regex": s, "$options": "i"}},
                {"actor.id": {"$regex": s, "$options": "i"}},
                {"action": {"$regex": s, "$options": "i"}},
                {"entity.id": {"$regex": s, "$options": "i"}},
            ]

        from .data_repo import paginate_query
        return paginate_query(
            collection=self.audit,
            query=selector,
            projection={"_id": 0},
            sort=[("occurred_at", -1), ("event_id", 1)],
            page=page,
            page_size=page_size,
            skip=skip,
            limit=limit,
        )

    def _audit(self, actor_id: str, action: str, entity_type: str, entity_id: str, detail: dict[str, Any]) -> None:
        self.audit.insert_one({"event_id": f"AUD-{uuid4().hex.upper()}", "occurred_at": utcnow(), "actor": {"id": actor_id}, "action": action, "entity": {"type": entity_type, "id": entity_id}, "detail": detail})

try:
    review_repo = MongoReviewRepository()
except PyMongoError as exc:
    raise RuntimeError(f"MongoDB is required for review persistence: {exc}") from exc

