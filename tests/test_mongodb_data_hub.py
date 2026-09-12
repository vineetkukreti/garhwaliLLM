"""Tests for MongoDB-backed data repository and catalog API endpoints."""

from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.repository.data_repo import data_repo

client = TestClient(app)

def test_data_repo_corpus_query():
    res = data_repo.get_corpus_records(release="v4_1", limit=10)
    assert res["release"] == "v4_1"
    assert res["total"] > 0
    assert len(res["records"]) <= 10
    first = res["records"][0]
    assert "source" in first or "source_text_raw" in first

def test_data_repo_linguistics_query():
    rules = data_repo.get_grammar_rules()
    assert len(rules) >= 20
    assert any("rule_id" in r for r in rules)

    paradigms = data_repo.get_morphology_paradigms()
    assert len(paradigms) >= 30

    sources = data_repo.get_sources_provenance()
    assert len(sources) >= 15

def test_api_records_endpoint():
    resp = client.get("/v1/data/records?release=v4_1&limit=5")
    assert resp.status_code == 200
    data = resp.json()
    assert data["total"] > 30000
    assert len(data["records"]) == 5

def test_api_grammar_endpoint():
    resp = client.get("/v1/linguistics/grammar")
    assert resp.status_code == 200
    rules = resp.json()
    assert len(rules) >= 20

def test_api_sources_endpoint():
    resp = client.get("/v1/catalog/sources")
    assert resp.status_code == 200
    sources = resp.json()
    assert len(sources) >= 15
