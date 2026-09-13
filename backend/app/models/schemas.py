"""Pydantic schemas for API request and response validation."""

from __future__ import annotations
from typing import Literal, Optional, Any
from pydantic import BaseModel, Field

# ==================== Inference & Translation ====================

class GrammarFlag(BaseModel):
    id: str
    title: str
    description: str
    severity: Literal["hard", "soft", "medium"] = "hard"
    matched_text: Optional[str] = None

class TranslationRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000)
    source_lang: Literal["hi", "gbm", "en"] = "hi"
    target_lang: Literal["hi", "gbm", "en"] = "gbm"
    num_beams: int = Field(default=4, ge=1, le=16)

class TranslationResponse(BaseModel):
    source_text: str
    source_lang: str
    target_lang: str
    translation: str
    latency_ms: float
    num_beams: int
    model_version: str
    grammar_flags: list[GrammarFlag] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)

class FeedbackRequest(BaseModel):
    source_text: str
    source_lang: str
    target_lang: str
    model_translation: str
    corrected_translation: str
    reviewer_id: Optional[str] = "web_user"
    reviewer_dialect: Optional[str] = "standard_central"
    notes: Optional[str] = None

class FeedbackResponse(BaseModel):
    ok: bool
    message: str
    record_id: str

# ==================== Speech Services ====================

class SpeechStatusResponse(BaseModel):
    model_loaded: bool
    model_version: str
    sarvam_configured: bool
    device: str

class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1)
    language: Literal["hi", "gbm", "en"] = "gbm"
    speaker: str = "shubh"
    pace: float = 1.0

class TTSResponse(BaseModel):
    audio_base64: str
    mime_type: str = "audio/wav"

# ==================== Annotation Tool ====================

class AnnotationTask(BaseModel):
    item_id: str
    task_type: Literal["hi-gbm", "gbm-hi"]
    domain: Optional[str] = "general"
    hindi_seed: Optional[str] = None
    prompt_hi: Optional[str] = None
    prompt_gbm: Optional[str] = None

class TaskResponse(BaseModel):
    task: Optional[AnnotationTask]
    done_today: int
    remaining: int

class SubmitAnnotationRequest(BaseModel):
    annotator_id: str
    task_type: Literal["hi-gbm", "gbm-hi"]
    item_id: str
    garhwali: str
    hindi: Optional[str] = None
    dialect: str = "srinagariya"
    region: str = "Pauri"
    flag_note: Optional[str] = None

class SubmitAnnotationResponse(BaseModel):
    ok: bool
    item_id: str
    warnings: list[str] = Field(default_factory=list)

class SkipAnnotationRequest(BaseModel):
    annotator_id: str
    task_type: Literal["hi-gbm", "gbm-hi"]
    item_id: str
    reason: str
    flag_note: Optional[str] = None

# ==================== Review Platform ====================

class DecisionCreate(BaseModel):
    decision: Literal["correct", "needs_correction", "reject"]
    corrected_text: Optional[str] = None
    tags: list[str] = Field(default_factory=list)
    notes: Optional[str] = None
    reviewer_name: Optional[str] = None
    reviewer_role: Optional[str] = None

class AdjudicationCreate(BaseModel):
    decision: Literal["accept", "reject", "route"]
    adjudicated_text: Optional[str] = None
    rationale: str = ""
    tags: list[str] = Field(default_factory=list)
    adjudicator_name: Optional[str] = None

class QueueClaimRequest(BaseModel):
    reviewer_id: str
    stage: Literal["bilingual_first_pass", "independent_second_pass", "adjudication"] = "bilingual_first_pass"
    preferred_type: Optional[str] = None

class SearchQuery(BaseModel):
    query: str = ""
    split: Optional[str] = None
    status: Optional[str] = None
    limit: int = 50

class UIStateUpsert(BaseModel):
    user_id: str = Field(..., min_length=1, max_length=120)
    state: dict[str, Any] = Field(default_factory=dict)

class UserSessionCreate(BaseModel):
    user_id: str = Field(..., min_length=1, max_length=120)
    username: str = Field(..., min_length=1, max_length=120)
    name: str = Field(..., min_length=1, max_length=200)
    email: str = Field(..., min_length=3, max_length=320)
    role: Literal["admin", "reviewer", "explorer"]
    role_title: Optional[str] = Field(None, max_length=200)
    department: Optional[str] = Field(None, max_length=200)

# ==================== Diagnostic Benchmark ====================

class DiagnosticTestItem(BaseModel):
    id: str
    level: str
    level_name: str
    category: str
    hindi: str
    expected_garhwali: str
    target_rule: str
    common_failure_mode: str

class BenchmarkRunRequest(BaseModel):
    level: Optional[str] = "all"
    num_beams: int = 4

class BenchmarkResultItem(BaseModel):
    id: str
    level: str
    hindi: str
    expected: str
    predicted: str
    chrf_score: float
    passed: bool
    leakage_detected: bool

class BenchmarkSummaryResponse(BaseModel):
    total_tests: int
    passed_tests: int
    pass_rate: float
    avg_chrf: float
    leakage_rate: float
    results: list[BenchmarkResultItem]
