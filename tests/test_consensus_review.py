"""Tests for multi-reviewer consensus engine, per-reviewer deduplication, conflict escalation,
authoritative adjudication, and workspace asset synchronization.
"""

from __future__ import annotations
import pytest
from backend.app.repository.review_repo import review_repo


@pytest.fixture(autouse=True)
def ensure_clean_test_items():
    """Clean up test items after testing."""
    created_ids = []
    yield created_ids
    if created_ids:
        review_repo.items.delete_many({"item_id": {"$in": created_ids}})
        review_repo.database.decisions.delete_many({"review_id": {"$regex": "^DEC-TEST"}})


def test_record_decision_single_approval(ensure_clean_test_items):
    item_id = "TEST-CONSENSUS-001"
    ensure_clean_test_items.append(item_id)

    review_repo.items.update_one(
        {"item_id": item_id},
        {"$set": {
            "item_id": item_id,
            "record_type": "sentence_pair",
            "source": "वह गाँव जा रहा है।",
            "target": "उ गौं जाणु च।",
            "status": "needs_review",
            "consensus_status": "pending",
            "consensus_target": 2,
            "approvals_count": 0,
            "rejections_count": 0,
            "corrections_count": 0,
            "reviewed_by": [],
            "reviews": [],
        }},
        upsert=True
    )

    res = review_repo.record_decision(
        item_id=item_id,
        reviewer_id="reviewer1@kafal.ai",
        decision="correct",
        notes="Looks accurate",
        reviewer_name="Reviewer One",
        reviewer_role="linguist"
    )

    assert res["ok"] is True
    assert res["status"] == "in_consensus"
    assert res["consensus_status"] == "pending"
    assert res["approvals_count"] == 1

    item = review_repo.items.find_one({"item_id": item_id})
    assert "reviewer1@kafal.ai" in item["reviewed_by"]
    assert len(item["reviews"]) == 1


def test_per_reviewer_deduplication(ensure_clean_test_items):
    item_id = "TEST-CONSENSUS-002"
    ensure_clean_test_items.append(item_id)

    review_repo.items.update_one(
        {"item_id": item_id},
        {"$set": {
            "item_id": item_id,
            "record_type": "sentence_pair",
            "source": "यह पानी ठंडा है।",
            "target": "यू पाणी ठंडु च।",
            "status": "needs_review",
            "consensus_status": "pending",
            "consensus_target": 2,
            "approvals_count": 0,
            "rejections_count": 0,
            "corrections_count": 0,
            "reviewed_by": [],
            "reviews": [],
        }},
        upsert=True
    )

    review_repo.record_decision(
        item_id=item_id,
        reviewer_id="user_a@kafal.ai",
        decision="correct",
        reviewer_name="User A",
    )

    res_a = review_repo.search_items(
        query=item_id,
        reviewer_id="user_a@kafal.ai",
        filter_mode="unreviewed_by_me",
        page=1,
        page_size=10
    )
    matching_ids_a = [r["item_id"] for r in res_a["records"]]
    assert item_id not in matching_ids_a

    res_b = review_repo.search_items(
        query=item_id,
        reviewer_id="user_b@kafal.ai",
        filter_mode="unreviewed_by_me",
        page=1,
        page_size=10
    )
    matching_ids_b = [r["item_id"] for r in res_b["records"]]
    assert item_id in matching_ids_b


def test_consensus_target_promotes_to_gold(ensure_clean_test_items):
    item_id = "TEST-CONSENSUS-003"
    ensure_clean_test_items.append(item_id)

    review_repo.items.update_one(
        {"item_id": item_id},
        {"$set": {
            "item_id": item_id,
            "record_type": "sentence_pair",
            "source": "हम सब मिलकर काम करेंगे।",
            "target": "हम सब मिलिकि काम कल्ला।",
            "status": "needs_review",
            "consensus_status": "pending",
            "consensus_target": 2,
            "approvals_count": 0,
            "rejections_count": 0,
            "corrections_count": 0,
            "reviewed_by": [],
            "reviews": [],
        }},
        upsert=True
    )

    review_repo.record_decision(
        item_id=item_id,
        reviewer_id="user_a@kafal.ai",
        decision="correct",
        reviewer_name="User A",
    )

    res_b = review_repo.record_decision(
        item_id=item_id,
        reviewer_id="user_b@kafal.ai",
        decision="correct",
        reviewer_name="User B",
    )

    assert res_b["ok"] is True
    assert res_b["approvals_count"] == 2
    assert res_b["status"] == "gold"
    assert res_b["consensus_status"] == "consensus_reached"

    gold_res = review_repo.search_items(
        query=item_id,
        filter_mode="consensus_gold"
    )
    assert any(r["item_id"] == item_id for r in gold_res["records"])


def test_disagreement_routes_to_conflict(ensure_clean_test_items):
    item_id = "TEST-CONSENSUS-004"
    ensure_clean_test_items.append(item_id)

    review_repo.items.update_one(
        {"item_id": item_id},
        {"$set": {
            "item_id": item_id,
            "record_type": "sentence_pair",
            "source": "वह कल आया था।",
            "target": "उ ब्याली ऐ छौ।",
            "status": "needs_review",
            "consensus_status": "pending",
            "consensus_target": 2,
            "approvals_count": 0,
            "rejections_count": 0,
            "corrections_count": 0,
            "reviewed_by": [],
            "reviews": [],
        }},
        upsert=True
    )

    review_repo.record_decision(
        item_id=item_id,
        reviewer_id="user_a@kafal.ai",
        decision="correct",
    )

    res_b = review_repo.record_decision(
        item_id=item_id,
        reviewer_id="user_b@kafal.ai",
        decision="needs_correction",
        corrected_text="उ ब्याली आई छौ।",
        notes="Past tense feminine agreement disputed.",
    )

    assert res_b["ok"] is True
    assert res_b["status"] == "conflict"
    assert res_b["consensus_status"] == "conflict"

    conflict_res = review_repo.search_items(
        query=item_id,
        filter_mode="conflicts"
    )
    assert any(r["item_id"] == item_id for r in conflict_res["records"])


def test_authoritative_adjudication(ensure_clean_test_items):
    item_id = "TEST-CONSENSUS-005"
    ensure_clean_test_items.append(item_id)

    review_repo.items.update_one(
        {"item_id": item_id},
        {"$set": {
            "item_id": item_id,
            "record_type": "sentence_pair",
            "source": "वह घर पर था।",
            "target": "उ घौर पर था।",
            "status": "conflict",
            "consensus_status": "conflict",
            "consensus_target": 2,
            "approvals_count": 1,
            "rejections_count": 0,
            "corrections_count": 1,
            "reviewed_by": ["user_a@kafal.ai", "user_b@kafal.ai"],
            "reviews": [],
        }},
        upsert=True
    )

    adj_res = review_repo.record_adjudication(
        item_id=item_id,
        adjudicator_id="adjudicator@kafal.ai",
        decision="accept",
        adjudicated_text="उ घौर पर छौ।",
        rationale="Chatak 1959 masculine past copula confirms छौ.",
        tags=["MORPHOLOGY", "PAST_COPULA", "VERIFIED_GOLD"],
        adjudicator_name="Dr. Anita Sharma (Chief Linguist)"
    )

    assert adj_res["ok"] is True
    assert adj_res["status"] == "gold"
    assert adj_res["consensus_status"] == "adjudicated_gold"

    saved = review_repo.items.find_one({"item_id": item_id})
    assert saved["target"] == "उ घौर पर था।"
    assert saved["reviews"][-1]["adjudicated_text"] == "उ घौर पर छौ।"
    assert saved["status"] == "gold"
    assert saved["consensus_status"] == "adjudicated_gold"
    assert saved["adjudicated_by"] == "adjudicator@kafal.ai"


def test_repeat_review_is_append_only_without_double_counting(ensure_clean_test_items):
    item_id = "TEST-CONSENSUS-HISTORY"
    ensure_clean_test_items.append(item_id)
    review_repo.items.insert_one({
        "item_id": item_id,
        "record_type": "sentence_pair",
        "source": "मूल स्रोत",
        "target": "मूल लक्ष्य",
        "original_source": "मूल स्रोत",
        "original_target": "मूल लक्ष्य",
        "status": "needs_review",
        "consensus_status": "pending",
        "consensus_target": 2,
        "approvals_count": 0,
        "rejections_count": 0,
        "corrections_count": 0,
        "reviewed_by": [],
        "reviews": [],
    })

    first = review_repo.record_decision(
        item_id=item_id,
        reviewer_id="repeat@kafal.ai",
        decision="needs_correction",
        corrected_text="पहला सुझाव",
        notes="First opinion",
    )
    second = review_repo.record_decision(
        item_id=item_id,
        reviewer_id="repeat@kafal.ai",
        decision="correct",
        notes="Changed opinion",
    )

    saved = review_repo.items.find_one({"item_id": item_id})
    assert first["item"]["target"] == "मूल लक्ष्य"
    assert second["approvals_count"] == 1
    assert saved["target"] == "मूल लक्ष्य"
    assert len(saved["reviews"]) == 2
    assert saved["reviews"][0]["corrected_text"] == "पहला सुझाव"
    assert saved["reviews"][1]["supersedes_review_id"] == saved["reviews"][0]["review_id"]


def test_sync_workspace_assets():
    res = review_repo.sync_all_workspace_assets(limit_per_type=20)
    assert res["ok"] is True
    assert res["total_items"] > 0
    assert "sentence_pair" in res["synced"]
    assert "lexeme" in res["synced"]
    assert "morphology" in res["synced"]
    assert "grammar_rule" in res["synced"]
    assert "challenge" in res["synced"]


def test_consensus_metrics():
    metrics = review_repo.get_consensus_metrics(reviewer_id="vineet@kafal.ai")
    assert "waiting_user_review" in metrics
    assert "waiting_second_review" in metrics
    assert "consensus_gold" in metrics
    assert "in_adjudication" in metrics
    assert "by_category" in metrics
