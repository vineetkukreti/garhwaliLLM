"""Tests for MongoDB and API pagination across all endpoints."""

import pytest
from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.repository.data_repo import data_repo

client = TestClient(app)


def test_corpus_pagination_navigation():
    """Verify that page 1 and page 2 return different subsets and correct metadata."""
    res_page_1 = data_repo.get_corpus_records(release="v4_1", page=1, page_size=10)
    assert res_page_1["page"] == 1
    assert res_page_1["page_size"] == 10
    assert res_page_1["total"] > 30000
    assert res_page_1["total_pages"] > 3000
    assert res_page_1["has_next"] is True
    assert res_page_1["has_prev"] is False
    assert len(res_page_1["records"]) == 10

    res_page_2 = data_repo.get_corpus_records(release="v4_1", page=2, page_size=10)
    assert res_page_2["page"] == 2
    assert res_page_2["page_size"] == 10
    assert res_page_2["has_next"] is True
    assert res_page_2["has_prev"] is True
    assert len(res_page_2["records"]) == 10

    # Ensure page 1 and page 2 do not have overlapping first records
    id_1 = res_page_1["records"][0].get("_id") or res_page_1["records"][0].get("pair_id")
    id_2 = res_page_2["records"][0].get("_id") or res_page_2["records"][0].get("pair_id")
    assert id_1 != id_2


def test_lexicon_pagination_metadata():
    """Verify lexicon pagination with page and page_size."""
    res = data_repo.get_lexicon(page=1, page_size=15)
    assert res["page"] == 1
    assert res["page_size"] == 15
    assert res["total"] >= 500
    assert len(res["records"]) == 15
    assert res["total_pages"] == (res["total"] + 14) // 15
    assert res["has_next"] is True


def test_diagnostic_slices_pagination():
    """Verify diagnostic slices pagination."""
    res = data_repo.get_diagnostic_slices(page=1, page_size=5)
    assert res["page"] == 1
    assert res["page_size"] == 5
    assert len(res["records"]) <= 5
    assert res["total"] >= 0


def test_api_records_page_params():
    """Verify HTTP endpoint /v1/data/records responds with complete pagination envelope."""
    resp = client.get("/v1/data/records?release=v4_1&page=1&page_size=20")
    assert resp.status_code == 200
    data = resp.json()
    assert data["page"] == 1
    assert data["page_size"] == 20
    assert data["total"] > 30000
    assert len(data["records"]) == 20
    assert data["has_next"] is True
    assert data["has_prev"] is False


def test_api_lexicon_page_params():
    """Verify HTTP endpoint /v1/linguistics/lexicon pagination envelope."""
    resp = client.get("/v1/linguistics/lexicon?page=2&page_size=10")
    assert resp.status_code == 200
    data = resp.json()
    assert data["page"] == 2
    assert data["page_size"] == 10
    assert len(data["records"]) == 10
    assert data["has_prev"] is True


def test_api_audit_pagination():
    """Verify HTTP endpoint /v1/platform/audit pagination envelope."""
    resp = client.get("/v1/platform/audit?page=1&page_size=10")
    assert resp.status_code == 200
    data = resp.json()
    assert data["page"] == 1
    assert data["page_size"] == 10
    assert "records" in data
    assert "total" in data


def test_api_review_search_pagination():
    """Verify HTTP endpoint /v1/search pagination envelope."""
    resp = client.get("/v1/search?page=1&page_size=10")
    assert resp.status_code == 200
    data = resp.json()
    assert data["page"] == 1
    assert data["page_size"] == 10
    assert "items" in data
    assert "total" in data


def test_paginate_query_edge_cases():
    """Verify out-of-bounds, negative page normalization, and max limit capping."""
    from backend.app.repository.data_repo import paginate_query
    col = data_repo.client["garhwali_mt_v4_1"]["sentence_pairs"]

    # Negative page
    res_neg = paginate_query(col, query={}, page=-3, page_size=10)
    assert res_neg["page"] == 1
    assert res_neg["skip"] == 0

    # Max limit capping
    res_cap = paginate_query(col, query={}, page=1, page_size=500, max_limit=200)
    assert res_cap["page_size"] == 200
    assert len(res_cap["records"]) == 200

    # Beyond total pages
    tot = res_neg["total"]
    tot_pages = (tot + 10 - 1) // 10
    res_oob = paginate_query(col, query={}, page=tot_pages + 50, page_size=10)
    assert len(res_oob["records"]) == 0
    assert res_oob["has_next"] is False
    assert res_oob["has_prev"] is True

    # Empty query
    res_empty = paginate_query(col, query={"pair_id": "NON_EXISTENT_ID"}, page=1, page_size=10)
    assert res_empty["total"] == 0
    assert res_empty["total_pages"] == 1
    assert len(res_empty["records"]) == 0
    assert res_empty["has_next"] is False
    assert res_empty["has_prev"] is False


def test_api_validation_errors():
    """Verify HTTP 422 on invalid page or page_size query parameters."""
    resp_zero = client.get("/v1/data/records?page=0")
    assert resp_zero.status_code == 422

    resp_neg = client.get("/v1/data/records?page=-1")
    assert resp_neg.status_code == 422

    resp_too_large = client.get("/v1/data/records?page_size=201")
    assert resp_too_large.status_code == 422


def test_all_endpoints_page_disjointness():
    """Verify that page 1 and page 2 return disjoint records across endpoints."""
    # /v1/data/records
    r1 = client.get("/v1/data/records?release=v4_1&page=1&page_size=10").json()
    r2 = client.get("/v1/data/records?release=v4_1&page=2&page_size=10").json()
    p1 = {x["pair_id"] for x in r1["records"]}
    p2 = {x["pair_id"] for x in r2["records"]}
    assert len(p1.intersection(p2)) == 0

    # /v1/linguistics/lexicon
    l1 = client.get("/v1/linguistics/lexicon?page=1&page_size=10").json()
    l2 = client.get("/v1/linguistics/lexicon?page=2&page_size=10").json()
    lp1 = {x["lemma_gbm_deva"] for x in l1["records"]}
    lp2 = {x["lemma_gbm_deva"] for x in l2["records"]}
    assert len(lp1.intersection(lp2)) == 0

    # /v1/benchmarks/diagnostic
    d1 = client.get("/v1/benchmarks/diagnostic?page=1&page_size=5").json()
    d2 = client.get("/v1/benchmarks/diagnostic?page=2&page_size=5").json()
    dp1 = {(x["slice_name"], x["pair_id"]) for x in d1["records"]}
    dp2 = {(x["slice_name"], x["pair_id"]) for x in d2["records"]}
    assert len(dp1.intersection(dp2)) == 0

    # /v1/search
    s1 = client.get("/v1/search?page=1&page_size=5").json()
    s2 = client.get("/v1/search?page=2&page_size=5").json()
    sp1 = {x["item_id"] for x in s1["items"]}
    sp2 = {x["item_id"] for x in s2["items"]}
    assert len(sp1.intersection(sp2)) == 0


def test_mongodb_cursor_efficiency():
    """Verify that queries delegate pagination to cursor.skip() and cursor.limit()."""
    from backend.app.repository.data_repo import paginate_query
    col = data_repo.client["garhwali_mt_v4_1"]["sentence_pairs"]
    tracker = {}
    original_find = col.find

    def tracked_find(*args, **kwargs):
        cur = original_find(*args, **kwargs)
        orig_skip, orig_limit = cur.skip, cur.limit
        cur.skip = lambda n: tracker.update({"skip": n}) or orig_skip(n)
        cur.limit = lambda n: tracker.update({"limit": n}) or orig_limit(n)
        return cur

    col.find = tracked_find
    try:
        paginate_query(col, query={}, page=4, page_size=15)
        assert tracker.get("skip") == 45
        assert tracker.get("limit") == 15
    finally:
        col.find = original_find

