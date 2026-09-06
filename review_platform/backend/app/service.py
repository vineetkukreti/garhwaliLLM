from __future__ import annotations

from datetime import timedelta
from typing import Any

from .models import (Assignment, AuditEvent, Decision, DecisionCreate, DecisionValue,
                     ItemState, QueueClaimRequest, ReviewStage, utcnow)
from .tags import DEFAULT_TAGS


class ReviewService:
    def __init__(self, repo: Any): self.repo = repo

    def bootstrap(self) -> None:
        self.repo.bootstrap()
        for tag in DEFAULT_TAGS:
            self.repo.put("tag_definitions", tag.code, tag.model_dump(mode="json"))

    def _audit(self, event_type: str, actor_id: str | None = None, item_id: str | None = None, **details: Any) -> None:
        event = AuditEvent(event_type=event_type, actor_id=actor_id, item_id=item_id, details=details)
        self.repo.put("audit_events", f"{event.created_at.timestamp()}:{event_type}:{item_id or ''}", event.model_dump(mode="json"))

    def _active_assignment(self, item_id: str) -> dict[str, Any] | None:
        assignment = self.repo.get("assignments", item_id)
        if not assignment: return None
        if assignment.get("completed_at"):
            return None
        until = assignment["lease_until"]
        if isinstance(until, str):
            from datetime import datetime
            until = datetime.fromisoformat(until.replace("Z", "+00:00"))
        if until > utcnow(): return assignment
        self.repo.delete("assignments", item_id)
        self._audit("lease_expired", item_id=item_id)
        return None

    def claim_next(self, request: QueueClaimRequest) -> dict[str, Any] | None:
        target_state = {ReviewStage.R1: ItemState.QUEUED_R1, ReviewStage.R2: ItemState.QUEUED_R2,
                        ReviewStage.ADJUDICATION: ItemState.QUEUED_ADJUDICATION}[request.stage]
        if hasattr(self.repo, "claim_item"):
            lease_until = utcnow() + timedelta(minutes=request.lease_minutes)
            item = self.repo.claim_item(target_state.value, request.reviewer_id, request.stage.value, lease_until)
            if not item:
                return None
            assignment = Assignment(item_id=item["item_id"], reviewer_id=request.reviewer_id, stage=request.stage,
                                    lease_until=lease_until)
            self.repo.put("assignments", item["item_id"], assignment.model_dump(mode="json"))
            self._audit("item_claimed", request.reviewer_id, item["item_id"], stage=request.stage.value)
            record = self.repo.get("source_records", item["canonical_id"])
            return self._present(item, record, request.stage)
        for item in sorted(self.repo.values("review_items"), key=lambda x: x["created_at"]):
            if item["state"] != target_state.value: continue
            if self._active_assignment(item["item_id"]): continue
            # R2 must be independent and never be the R1 reviewer.
            if request.stage == ReviewStage.R2 and item.get("r1_reviewer_id") == request.reviewer_id: continue
            assignment = Assignment(item_id=item["item_id"], reviewer_id=request.reviewer_id, stage=request.stage,
                                    lease_until=utcnow() + timedelta(minutes=request.lease_minutes))
            self.repo.put("assignments", item["item_id"], assignment.model_dump(mode="json"))
            self._audit("item_claimed", request.reviewer_id, item["item_id"], stage=request.stage.value)
            record = self.repo.get("source_records", item["canonical_id"])
            return self._present(item, record, request.stage)
        return None

    def _present(self, item: dict[str, Any], record: dict[str, Any], stage: ReviewStage) -> dict[str, Any]:
        result = {"item": item, "record": record}
        if stage == ReviewStage.R2:
            # Blind R2: no earlier verdict, correction, tag, remark, or reviewer identity is exposed.
            result["item"] = {k: v for k, v in item.items() if k not in {"decisions", "r1_reviewer_id"}}
            result["blind_review"] = True
        return result

    def submit(self, item_id: str, reviewer_id: str, stage: ReviewStage, body: DecisionCreate) -> dict[str, Any]:
        item = self.repo.get("review_items", item_id)
        if not item: raise KeyError("review item not found")
        expected = {ReviewStage.R1: ItemState.QUEUED_R1, ReviewStage.R2: ItemState.QUEUED_R2,
                    ReviewStage.ADJUDICATION: ItemState.QUEUED_ADJUDICATION}[stage]
        if item["state"] != expected.value: raise ValueError("item is not awaiting this review stage")
        assignment = self._active_assignment(item_id)
        if not assignment or assignment["reviewer_id"] != reviewer_id or assignment["stage"] != stage.value:
            raise PermissionError("active assignment lease is required")
        if stage == ReviewStage.R2 and reviewer_id == item.get("r1_reviewer_id"):
            raise PermissionError("R2 must be completed by a different reviewer")
        valid_tags = {x["code"] for x in self.repo.values("tag_definitions")}
        unknown = set(body.tags) - valid_tags
        if unknown: raise ValueError(f"unknown tags: {sorted(unknown)}")
        decision = Decision(item_id=item_id, reviewer_id=reviewer_id, stage=stage, **body.model_dump())
        self.repo.put("decisions", f"{item_id}:{stage.value}", decision.model_dump(mode="json"))
        item["decisions"] = [x for x in item.get("decisions", []) if x["stage"] != stage.value] + [decision.model_dump(mode="json")]
        if stage == ReviewStage.R1:
            item["r1_reviewer_id"] = reviewer_id; item["state"] = ItemState.QUEUED_R2.value
        elif stage == ReviewStage.R2:
            item["r2_reviewer_id"] = reviewer_id
            r1 = next(x for x in item["decisions"] if x["stage"] == ReviewStage.R1.value)
            item["state"] = self._reconcile(r1, decision.model_dump(mode="json")).value
        else:
            item["state"] = ItemState.REJECTED.value if body.verdict == DecisionValue.UNSURE else ItemState.VERIFIED.value
            item["adjudicator_id"] = reviewer_id
        item.pop("lease_claim", None)
        item["updated_at"] = utcnow().isoformat()
        self.repo.put("review_items", item_id, item)
        assignment["completed_at"] = utcnow().isoformat(); self.repo.put("assignments", item_id, assignment)
        self._audit("decision_submitted", reviewer_id, item_id, stage=stage.value, verdict=body.verdict.value, tags=body.tags)
        return item

    @staticmethod
    def _reconcile(r1: dict[str, Any], r2: dict[str, Any]) -> ItemState:
        if r1["verdict"] != r2["verdict"] or r1["verdict"] == DecisionValue.UNSURE.value:
            return ItemState.QUEUED_ADJUDICATION
        if r1["verdict"] == DecisionValue.INCORRECT.value:
            same = (r1.get("corrected_source_text") == r2.get("corrected_source_text") and
                    r1.get("corrected_target_text") == r2.get("corrected_target_text"))
            return ItemState.VERIFIED if same else ItemState.QUEUED_ADJUDICATION
        return ItemState.VERIFIED

    def dashboard(self) -> dict[str, Any]:
        if hasattr(self.repo, "dashboard_summary"):
            return self.repo.dashboard_summary()
        items = self.repo.values("review_items")
        by_state: dict[str, int] = {}
        for i in items: by_state[i["state"]] = by_state.get(i["state"], 0) + 1
        return {"items": len(items), "by_state": by_state, "active_leases": sum(bool(self._active_assignment(i["item_id"])) for i in items)}

    def search(self, query: str = "", state: str | None = None, limit: int = 50) -> list[dict[str, Any]]:
        if hasattr(self.repo, "search_items"):
            return self.repo.search_items(query, state, limit)
        q = query.casefold().strip()
        results = []
        for item in self.repo.values("review_items"):
            if state and item["state"] != state: continue
            record = self.repo.get("source_records", item["canonical_id"])
            haystack = " ".join(str(record.get(k, "")) for k in ("source_text", "target_text", "source_path", "resource_type"))
            if not q or q in haystack.casefold(): results.append({"item": item, "record": record})
            if len(results) >= limit: break
        return results

    def release_preview(self) -> dict[str, Any]:
        eligible, blockers = [], []
        for item in self.repo.values("review_items"):
            record = self.repo.get("source_records", item["canonical_id"])
            if record.get("excluded_from_training"): continue
            if item["state"] == ItemState.VERIFIED.value: eligible.append(record["stable_id"])
            else: blockers.append({"id": record["stable_id"], "state": item["state"]})
        return {"eligible_record_ids": eligible, "eligible_count": len(eligible), "blockers": blockers,
                "note": "Preview only; approval does not overwrite original corpus files."}
