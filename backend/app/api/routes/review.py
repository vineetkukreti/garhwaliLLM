from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from ...models.schemas import DecisionCreate, AdjudicationCreate, QueueClaimRequest
from ...repository.review_repo import review_repo

router = APIRouter(prefix="/v1", tags=["Review & Quality Control"])

@router.get("/tags")
def get_tags():
    return review_repo.tag_definitions

@router.get("/dashboard")
def get_dashboard():
    return review_repo.get_dashboard_metrics()

@router.get("/review/consensus-stats")
def get_consensus_stats(reviewer_id: Optional[str] = Query(None)):
    """Retrieve multi-reviewer consensus metrics, per-reviewer queue progress, and breakdown by asset category."""
    return review_repo.get_consensus_metrics(reviewer_id=reviewer_id)

from ..auth import require_role

@router.post("/review/sync-assets")
def sync_workspace_assets(
    limit_per_type: int = Query(150, ge=10, le=500),
    _admin: dict = Depends(require_role(["admin"])),
):
    """Synchronize representative assets from across all workspace collections into the review queue (admin-only)."""
    return review_repo.sync_all_workspace_assets(limit_per_type=limit_per_type)

@router.post("/queue/claim")
def claim_queue_item(
    req: QueueClaimRequest,
    _user: dict = Depends(require_role(["admin", "reviewer", "explorer"])),
):
    item = review_repo.claim_next(req.reviewer_id, req.stage)
    if not item:
        raise HTTPException(404, "No items available in queue.")
    return item

@router.post("/items/{item_id}/decision")
def submit_decision(
    item_id: str,
    reviewer_id: str,
    body: DecisionCreate,
    _user: dict = Depends(require_role(["admin", "reviewer"])),
):
    return review_repo.record_decision(
        item_id=item_id,
        reviewer_id=reviewer_id,
        decision=body.decision,
        corrected_text=body.corrected_text,
        tags=body.tags,
        notes=body.notes,
        reviewer_name=body.reviewer_name,
        reviewer_role=body.reviewer_role,
    )

@router.post("/items/{item_id}/adjudicate")
def submit_adjudication(
    item_id: str,
    adjudicator_id: str,
    body: AdjudicationCreate,
    _admin: dict = Depends(require_role(["admin"])),
):
    return review_repo.record_adjudication(
        item_id=item_id,
        adjudicator_id=adjudicator_id,
        decision=body.decision,
        adjudicated_text=body.adjudicated_text,
        rationale=body.rationale,
        tags=body.tags,
        adjudicator_name=body.adjudicator_name,
    )

@router.get("/persistence/health")
def persistence_health():
    return review_repo.health()

@router.get("/search")
def search_items(
    q: str = "",
    status: Optional[str] = Query(None, description="Item status filter"),
    record_type: Optional[str] = Query(None, description="Record type filter: sentence_pair, lexeme, morphology, grammar_rule, challenge"),
    domain: Optional[str] = Query(None, description="Domain/category filter"),
    reviewer_id: Optional[str] = Query(None, description="Current reviewer ID for deduplication"),
    filter_mode: Optional[str] = Query(None, description="Consensus filter mode: unreviewed_by_me, reviewed_by_me, waiting_second_review, consensus_gold, conflicts, all"),
    page: int = Query(1, ge=1, description="1-indexed page number"),
    page_size: int = Query(25, ge=1, le=200, description="Items per page"),
    limit: Optional[int] = Query(None, ge=1, le=200),
    skip: Optional[int] = Query(None, ge=0),
):
    return review_repo.search_items(
        query=q,
        status=status,
        record_type=record_type,
        domain=domain,
        reviewer_id=reviewer_id,
        filter_mode=filter_mode,
        page=page,
        page_size=page_size,
        limit=limit,
        skip=skip,
    )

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
