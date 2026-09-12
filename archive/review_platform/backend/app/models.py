from __future__ import annotations

from datetime import datetime, timezone
from enum import StrEnum
from typing import Any, Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class ReviewStage(StrEnum):
    R1 = "r1"
    R2 = "r2"
    ADJUDICATION = "adjudication"


class ItemState(StrEnum):
    QUEUED_R1 = "queued_r1"
    QUEUED_R2 = "queued_r2"
    QUEUED_ADJUDICATION = "queued_adjudication"
    VERIFIED = "verified"
    REJECTED = "rejected"
    EXCLUDED = "excluded"


class DecisionValue(StrEnum):
    CORRECT = "correct"
    INCORRECT = "incorrect"
    UNSURE = "unsure"


class CanonicalRecord(BaseModel):
    """Lossless normalized source record. Original source fields remain in payload."""
    model_config = ConfigDict(extra="forbid")
    stable_id: str
    content_hash: str
    source_path: str
    source_kind: Literal["resource", "dataset"]
    resource_type: str
    source_version: str | None = None
    source_record_id: str | None = None
    source_text: str | None = None
    target_text: str | None = None
    source_lang: str | None = None
    target_lang: str | None = None
    direction: str | None = None
    split: str | None = None
    excluded_from_training: bool = False
    operational_status: str = "imported_unverified"
    # Source-delivered reviewer/gold labels are evidence to inspect, never platform decisions.
    originalClaims: dict[str, Any] = Field(default_factory=dict)
    payload: dict[str, Any] = Field(default_factory=dict)
    imported_at: datetime = Field(default_factory=utcnow)


class TagDefinition(BaseModel):
    code: str
    label: str
    category: Literal["hindi_leakage", "orthography", "grammar", "meaning", "dialect", "format", "provenance", "other"]
    requires_correction: bool = True
    description: str


class DecisionCreate(BaseModel):
    verdict: DecisionValue
    corrected_source_text: str | None = None
    corrected_target_text: str | None = None
    tags: list[str] = Field(default_factory=list)
    remarks: str | None = Field(default=None, max_length=4000)

    @model_validator(mode="after")
    def correction_required_when_not_correct(self):
        if self.verdict == DecisionValue.INCORRECT:
            if not (self.corrected_source_text or self.corrected_target_text):
                raise ValueError("incorrect items require a corrected source or target text")
            if not self.tags:
                raise ValueError("incorrect items require at least one error tag")
        return self


class Decision(BaseModel):
    model_config = ConfigDict(extra="forbid")
    item_id: str
    reviewer_id: str
    stage: ReviewStage
    verdict: DecisionValue
    corrected_source_text: str | None = None
    corrected_target_text: str | None = None
    tags: list[str] = Field(default_factory=list)
    remarks: str | None = None
    created_at: datetime = Field(default_factory=utcnow)


class Assignment(BaseModel):
    item_id: str
    reviewer_id: str
    stage: ReviewStage
    lease_until: datetime
    assigned_at: datetime = Field(default_factory=utcnow)
    completed_at: datetime | None = None


class ReviewItem(BaseModel):
    model_config = ConfigDict(extra="forbid")
    item_id: str
    canonical_id: str
    state: ItemState = ItemState.QUEUED_R1
    r1_reviewer_id: str | None = None
    r2_reviewer_id: str | None = None
    decisions: list[Decision] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=utcnow)
    updated_at: datetime = Field(default_factory=utcnow)


class QueueClaimRequest(BaseModel):
    reviewer_id: str = Field(min_length=1, max_length=128)
    stage: ReviewStage = ReviewStage.R1
    lease_minutes: int = Field(default=20, ge=5, le=120)


class AuditEvent(BaseModel):
    event_type: str
    actor_id: str | None = None
    item_id: str | None = None
    details: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=utcnow)
