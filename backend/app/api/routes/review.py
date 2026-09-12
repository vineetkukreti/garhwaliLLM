from fastapi import APIRouter, HTTPException, Query
from ...models.schemas import DecisionCreate, QueueClaimRequest
from ...repository.review_repo import review_repo

router = APIRouter(prefix="/v1", tags=["Review & Quality Control"])

@router.get("/tags")
def get_tags():
    return review_repo.tag_definitions

@router.get("/dashboard")
def get_dashboard():
    return review_repo.get_dashboard_metrics()

@router.post("/queue/claim")
def claim_queue_item(req: QueueClaimRequest):
    item = review_repo.claim_next(req.reviewer_id, req.stage)
    if not item:
        raise HTTPException(404, "No items available in queue.")
    return item

@router.post("/items/{item_id}/decision")
def submit_decision(item_id: str, reviewer_id: str, body: DecisionCreate):
    return review_repo.record_decision(
        item_id=item_id,
        reviewer_id=reviewer_id,
        decision=body.decision,
        corrected_text=body.corrected_text,
        tags=body.tags,
        notes=body.notes,
    )

@router.get("/persistence/health")
def persistence_health():
    return review_repo.health()

@router.get("/search")
def search_items(q: str = "", limit: int = Query(50, ge=1, le=200)):
    return review_repo.search_items(q, limit)

@router.get("/release-preview")
def release_preview():
    return {
        "status": "candidate_preview",
        "gates": {
            "bilingual_first_pass": "in_progress",
            "independent_second_pass": "in_progress",
            "adjudication": "blocked",
            "leakage_duplicate_audit": "passed"
        },
        "stats": review_repo.get_dashboard_metrics()
    }
