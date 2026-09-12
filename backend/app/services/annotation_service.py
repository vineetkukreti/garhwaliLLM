"""Annotation and Elicitation task management."""

from __future__ import annotations
import json
import time
from typing import Any
from uuid import uuid4
from ..config import settings
from ..models.schemas import AnnotationTask, TaskResponse, SubmitAnnotationRequest, SkipAnnotationRequest
from ..repository.review_repo import review_repo

TASKS_POOL: list[AnnotationTask] = [
    AnnotationTask(
        item_id="SEED-HI-0981",
        task_type="hi-gbm",
        domain="agriculture_and_farming",
        hindi_seed="आज मौसम बहुत अच्छा है और पहाड़ों में ठंडी हवा चल रही है।"
    ),
    AnnotationTask(
        item_id="TOPIC-GBM-0412",
        task_type="gbm-hi",
        domain="festivals_and_culture",
        prompt_hi="गाँव के मेले या त्योहार के बारे में अपना वाक्य",
        prompt_gbm="गौं कु कौथिक या त्यवार"
    ),
    AnnotationTask(
        item_id="SEED-HI-0982",
        task_type="hi-gbm",
        domain="daily_dialogue",
        hindi_seed="तुम सुबह कितने बजे सोकर उठते हो?"
    ),
    AnnotationTask(
        item_id="SEED-HI-0983",
        task_type="hi-gbm",
        domain="family_and_home",
        hindi_seed="मेरी माँ रोज़ सुबह घर की सफाई करती है।"
    )
]

class AnnotationService:
    def __init__(self):
        self.current_idx = 0
        self.submissions_file = settings.annotations_file

    def get_task(self, annotator_id: str, mode: str = "auto") -> TaskResponse:
        filtered = [t for t in TASKS_POOL if mode == "auto" or t.task_type == mode]
        task = filtered[self.current_idx % len(filtered)] if filtered else None
        return TaskResponse(
            task=task,
            done_today=14,
            remaining=36
        )

    def submit_annotation(self, req: SubmitAnnotationRequest) -> dict[str, Any]:
        self.current_idx += 1
        record = {
            "timestamp": time.time(),
            "annotator_id": req.annotator_id,
            "task_type": req.task_type,
            "item_id": req.item_id,
            "garhwali": req.garhwali,
            "hindi": req.hindi,
            "dialect": req.dialect,
            "region": req.region,
            "flag_note": req.flag_note,
            "provenance_type": "human_submitted_translation",
            "quality_status": "candidate_pending_independent_review"
        }
        
        record["annotation_id"] = f"ANN-{uuid4().hex.upper()}"
        review_repo.database.annotations.insert_one(record)
        review_repo._audit(req.annotator_id, "annotation.submitted", "annotation", record["annotation_id"], {"item_id": req.item_id})
            
        return {"ok": True, "item_id": req.item_id, "warnings": []}

    def skip_annotation(self, req: SkipAnnotationRequest) -> dict[str, Any]:
        self.current_idx += 1
        review_repo.database.annotations.insert_one({"annotation_id": f"SKIP-{uuid4().hex.upper()}", "timestamp": time.time(), "annotator_id": req.annotator_id, "item_id": req.item_id, "task_type": req.task_type, "status": "skipped", "reason": req.reason, "flag_note": req.flag_note})
        return {"ok": True, "item_id": req.item_id, "skipped": True}

annotation_service = AnnotationService()
