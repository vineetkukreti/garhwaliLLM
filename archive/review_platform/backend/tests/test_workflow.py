from app.models import DecisionCreate, DecisionValue, ItemState, QueueClaimRequest, ReviewStage, ReviewItem
from app.repository import MemoryRepository
from app.service import ReviewService


def seeded_service():
    repo = MemoryRepository(); svc = ReviewService(repo); svc.bootstrap()
    repo.put("source_records", "one", {"stable_id": "one", "source_text": "मैं ठीक हूँ।", "target_text": "मि ठीक छौं।", "excluded_from_training": False})
    repo.put("review_items", "one", ReviewItem(item_id="one", canonical_id="one").model_dump(mode="json"))
    return svc


def test_incorrect_requires_correction_and_tag():
    try:
        DecisionCreate(verdict=DecisionValue.INCORRECT)
        assert False, "must reject incomplete correction"
    except ValueError: pass


def test_two_pass_is_blind_and_different_reviewer():
    svc = seeded_service()
    r1 = svc.claim_next(QueueClaimRequest(reviewer_id="r1")); assert r1["item"]["item_id"] == "one"
    svc.submit("one", "r1", ReviewStage.R1, DecisionCreate(verdict=DecisionValue.CORRECT))
    assert svc.claim_next(QueueClaimRequest(reviewer_id="r1", stage=ReviewStage.R2)) is None
    r2 = svc.claim_next(QueueClaimRequest(reviewer_id="r2", stage=ReviewStage.R2))
    assert r2["blind_review"] is True and "decisions" not in r2["item"] and "r1_reviewer_id" not in r2["item"]
    done = svc.submit("one", "r2", ReviewStage.R2, DecisionCreate(verdict=DecisionValue.CORRECT))
    assert done["state"] == ItemState.VERIFIED.value
    assert svc.claim_next(QueueClaimRequest(reviewer_id="r3")) is None


def test_disagreement_goes_to_adjudication():
    svc = seeded_service(); svc.claim_next(QueueClaimRequest(reviewer_id="a"))
    svc.submit("one", "a", ReviewStage.R1, DecisionCreate(verdict=DecisionValue.CORRECT))
    svc.claim_next(QueueClaimRequest(reviewer_id="b", stage=ReviewStage.R2))
    result = svc.submit("one", "b", ReviewStage.R2, DecisionCreate(verdict=DecisionValue.INCORRECT, corrected_target_text="मि ठीक छौं।", tags=["HI_LEAKAGE_H"]))
    assert result["state"] == ItemState.QUEUED_ADJUDICATION.value
    svc.claim_next(QueueClaimRequest(reviewer_id="judge", stage=ReviewStage.ADJUDICATION))
    result = svc.submit("one", "judge", ReviewStage.ADJUDICATION, DecisionCreate(verdict=DecisionValue.CORRECT))
    assert result["state"] == ItemState.VERIFIED.value
