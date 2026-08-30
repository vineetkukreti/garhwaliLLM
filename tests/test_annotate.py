"""Tests for the phone-first annotation tool (app/annotate.py) and the
everyday-speech challenge benchmark pool."""

from __future__ import annotations

import importlib
import json
from collections import Counter
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from jsonschema import Draft202012Validator

from garhwali_mt.normalization import normalize_text

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((ROOT / "configs" / "corpus.schema.json").read_text("utf-8"))
CHALLENGE_POOL = ROOT / "data" / "benchmark" / "challenge" / "challenge_pool.jsonl"
SEED_POOL = ROOT / "data" / "staging" / "seed_pool.jsonl"

EXPECTED_CATEGORIES = {
    "dialect_variants",
    "honorifics_register",
    "agreement_gender_number_case",
    "negation_and_questions",
    "numbers_dates_money_measures",
    "names_and_uttarakhand_locations",
    "idioms_and_cultural_expressions",
    "hindi_garhwali_code_mixing",
}


def _read_jsonl(path: Path) -> list[dict]:
    return [json.loads(x) for x in path.read_text("utf-8").splitlines() if x.strip()]


@pytest.fixture()
def client(tmp_path, monkeypatch):
    seeds = tmp_path / "seed_pool.jsonl"
    seeds.write_text(
        "\n".join(
            json.dumps({"seed_id": f"s-{i}", "text_hi": f"यह वाक्य संख्या {i} है।",
                        "domain": "daily_conversation"})
            for i in range(4)
        ),
        encoding="utf-8",
    )
    prompts = tmp_path / "prompt_pool.jsonl"
    prompts.write_text(
        "\n".join(
            json.dumps({"prompt_id": f"p-{i}", "prompt_hi": f"विषय {i} पर बताइए।",
                        "prompt_gbm": f"विषय {i} पर बतावा।", "domain": "food"})
            for i in range(4)
        ),
        encoding="utf-8",
    )
    monkeypatch.setenv("ANNOTATE_SEED_POOL", str(seeds))
    monkeypatch.setenv("ANNOTATE_PROMPT_POOL", str(prompts))
    monkeypatch.setenv("ANNOTATE_OUTPUT", str(tmp_path / "annotations.jsonl"))
    monkeypatch.setenv("ANNOTATE_SKIPS", str(tmp_path / "skips.jsonl"))
    monkeypatch.setenv("ANNOTATE_SERVED", str(tmp_path / "served.jsonl"))

    import app.annotate as annotate

    importlib.reload(annotate)
    with TestClient(annotate.app) as c:
        c._paths = tmp_path  # type: ignore[attr-defined]
        yield c


def _validate(rec: dict) -> None:
    Draft202012Validator(SCHEMA).validate(rec)


# --- app: serving --------------------------------------------------------

def test_index_serves(client):
    r = client.get("/")
    assert r.status_code == 200
    assert "गढ़वळि" in r.text


def test_serve_hi_gbm_task(client):
    r = client.get("/task", params={"annotator_id": "sunita", "mode": "hi-gbm"})
    assert r.status_code == 200
    t = r.json()["task"]
    assert t["task_type"] == "hi-gbm"
    assert t["hindi_seed"]
    assert t["prompt_hi"] is None


def test_serve_gbm_hi_task(client):
    r = client.get("/task", params={"annotator_id": "sunita", "mode": "gbm-hi"})
    t = r.json()["task"]
    assert t["task_type"] == "gbm-hi"
    assert t["prompt_hi"]
    assert t["hindi_seed"] is None


def test_auto_mode_alternates(client):
    seen = []
    for _ in range(20):
        body = client.get("/task", params={"annotator_id": "meena", "mode": "auto"}).json()
        if not body["task"]:
            break
        seen.append(body["task"]["task_type"])
        t = body["task"]
        if t["task_type"] == "hi-gbm":
            client.post("/submit", json={"annotator_id": "meena", "task_type": "hi-gbm",
                                         "item_id": t["item_id"], "garhwali": "गढ़वळि वाक्य यखम।"})
        else:
            client.post("/submit", json={"annotator_id": "meena", "task_type": "gbm-hi",
                                         "item_id": t["item_id"], "garhwali": "मि घौर जाणु छौं।",
                                         "hindi": "मैं घर जा रहा हूँ।"})
    # first two served tasks are one of each direction (50/50 alternation)
    assert set(seen[:2]) == {"hi-gbm", "gbm-hi"}
    assert seen.count("hi-gbm") == 4 and seen.count("gbm-hi") == 4


# --- app: submission + schema -----------------------------------------

def test_submit_hi_gbm_record(client):
    t = client.get("/task", params={"annotator_id": "u", "mode": "hi-gbm"}).json()["task"]
    r = client.post("/submit", json={
        "annotator_id": "u", "task_type": "hi-gbm", "item_id": t["item_id"],
        "garhwali": "यु वाक्य नंबर एक च।",
        "dialect": "Srinagariya (Srinagar valley)", "region": "Pauri Garhwal",
        "flag_note": "spelling unsure",
    })
    assert r.status_code == 200, r.text
    assert r.json()["direction"] == "hi-gbm"
    rec = _read_jsonl(client._paths / "annotations.jsonl")[0]
    _validate(rec)
    assert rec["source_lang"] == "hi" and rec["target_lang"] == "gbm"
    assert rec["source_text_raw"] == t["hindi_seed"]          # Hindi seed is SOURCE
    assert rec["target_text_raw"] == "यु वाक्य नंबर एक च।"      # Garhwali is TARGET
    assert rec["quality_status"] == "candidate"
    assert rec["provenance_type"] == "human_translation"
    assert rec["translator_id"] == "u"
    assert json.loads(rec["notes"])["task_type"] == "hi-gbm"


def test_submit_gbm_hi_field_ordering(client):
    t = client.get("/task", params={"annotator_id": "v", "mode": "gbm-hi"}).json()["task"]
    r = client.post("/submit", json={
        "annotator_id": "v", "task_type": "gbm-hi", "item_id": t["item_id"],
        "garhwali": "आज मि कोदा की रोटी अर झंगोरा की खीर खायी।",
        "hindi": "आज मैंने मंडुवे की रोटी और झंगोरे की खीर खाई।",
        "dialect": "Rathi (Rath region)", "region": "Tehri Garhwal",
    })
    assert r.status_code == 200, r.text
    assert r.json()["direction"] == "gbm-hi"
    rec = _read_jsonl(client._paths / "annotations.jsonl")[0]
    _validate(rec)
    # gbm-hi: Garhwali is SOURCE, Hindi is TARGET
    assert rec["source_lang"] == "gbm" and rec["target_lang"] == "hi"
    assert rec["direction"] == "gbm-hi"
    assert rec["source_text_raw"] == "आज मि कोदा की रोटी अर झंगोरा की खीर खायी।"
    assert rec["target_text_raw"] == "आज मैंने मंडुवे की रोटी और झंगोरे की खीर खाई।"
    assert rec["source_document_id"] == "prompt_pool"
    notes = json.loads(rec["notes"])
    assert notes["task_type"] == "gbm-hi"
    assert notes["authored_not_translated"] is True
    assert notes["elicitation_prompt"] == t["prompt_hi"]


def test_gbm_hi_requires_hindi(client):
    t = client.get("/task", params={"annotator_id": "w", "mode": "gbm-hi"}).json()["task"]
    r = client.post("/submit", json={"annotator_id": "w", "task_type": "gbm-hi",
                                     "item_id": t["item_id"], "garhwali": "मि घौर छौं।"})
    assert r.status_code == 422


def test_warnings_stored_not_blocking(client):
    t = client.get("/task", params={"annotator_id": "x", "mode": "hi-gbm"}).json()["task"]
    r = client.post("/submit", json={"annotator_id": "x", "task_type": "hi-gbm",
                                     "item_id": t["item_id"], "garhwali": t["hindi_seed"]})
    assert r.status_code == 200
    assert "identical_source_target" in r.json()["warnings"]
    rec = _read_jsonl(client._paths / "annotations.jsonl")[0]
    assert "identical_source_target" in json.loads(rec["notes"])["pair_warnings"]


def test_skip_handling(client):
    t = client.get("/task", params={"annotator_id": "raju", "mode": "hi-gbm"}).json()["task"]
    r = client.post("/skip", json={"annotator_id": "raju", "task_type": "hi-gbm",
                                   "item_id": t["item_id"], "reason": "unclear",
                                   "flag_note": "garbled source"})
    assert r.status_code == 200
    assert _read_jsonl(client._paths / "skips.jsonl")[0]["reason"] == "unclear"
    bad = client.post("/skip", json={"annotator_id": "raju", "task_type": "hi-gbm",
                                     "item_id": t["item_id"], "reason": "nonsense"})
    assert bad.status_code == 422


def test_no_duplicate_serving(client):
    served = []
    while True:
        body = client.get("/task", params={"annotator_id": "d", "mode": "auto"}).json()
        if not body["task"]:
            break
        t = body["task"]
        served.append(t["item_id"])
        payload = {"annotator_id": "d", "task_type": t["task_type"], "item_id": t["item_id"],
                   "garhwali": "गढ़वळि वाक्य यखम च।"}
        if t["task_type"] == "gbm-hi":
            payload["hindi"] = "यहाँ गढ़वली वाक्य है।"
        client.post("/submit", json=payload)
    assert len(served) == len(set(served)) == 8  # 4 seeds + 4 prompts, no repeats
    assert client.get("/task", params={"annotator_id": "d"}).json()["remaining"] == 0


def test_annotators_are_independent(client):
    a = client.get("/task", params={"annotator_id": "a", "mode": "hi-gbm"}).json()["task"]["item_id"]
    b = client.get("/task", params={"annotator_id": "b", "mode": "hi-gbm"}).json()["task"]["item_id"]
    assert a == b == "s-0"


# --- challenge benchmark pool -----------------------------------------

def test_challenge_pool_shape_and_integrity():
    rows = _read_jsonl(CHALLENGE_POOL)
    assert len(rows) == 300
    ids = {r["challenge_id"] for r in rows}
    assert len(ids) == 300
    for r in rows:
        assert r["benchmark_only"] is True
        assert r["source_id"] == "challenge-set-v1"
        assert r["category"] in EXPECTED_CATEGORIES
        assert r["text_hi"].strip()
    # stays under data/benchmark/ — never staging or gold
    assert "benchmark" in CHALLENGE_POOL.parts
    assert "staging" not in CHALLENGE_POOL.parts and "gold" not in CHALLENGE_POOL.parts


def test_challenge_pool_category_balance():
    rows = _read_jsonl(CHALLENGE_POOL)
    counts = Counter(r["category"] for r in rows)
    assert set(counts) == EXPECTED_CATEGORIES
    assert all(35 <= n <= 40 for n in counts.values()), counts


def test_challenge_pool_zero_overlap_with_seed_pool():
    challenge_norm = {normalize_text(r["text_hi"]) for r in _read_jsonl(CHALLENGE_POOL)}
    seed_norm = {normalize_text(r["text_hi"]) for r in _read_jsonl(SEED_POOL)}
    assert challenge_norm.isdisjoint(seed_norm), challenge_norm & seed_norm


def test_app_guard_excludes_challenge_sentences(tmp_path, monkeypatch):
    """A challenge sentence dropped into the seed pool must not be servable."""
    challenge_rows = _read_jsonl(CHALLENGE_POOL)
    poisoned = challenge_rows[0]["text_hi"]
    seeds = tmp_path / "seed_pool.jsonl"
    seeds.write_text(
        json.dumps({"seed_id": "ok-1", "text_hi": "यह एक सामान्य वाक्य है।", "domain": "x"})
        + "\n"
        + json.dumps({"seed_id": "bad-1", "text_hi": poisoned, "domain": "x"}),
        encoding="utf-8",
    )
    monkeypatch.setenv("ANNOTATE_SEED_POOL", str(seeds))
    monkeypatch.setenv("ANNOTATE_PROMPT_POOL", str(tmp_path / "none.jsonl"))
    monkeypatch.setenv("ANNOTATE_OUTPUT", str(tmp_path / "a.jsonl"))
    monkeypatch.setenv("ANNOTATE_SKIPS", str(tmp_path / "s.jsonl"))
    monkeypatch.setenv("ANNOTATE_SERVED", str(tmp_path / "v.jsonl"))
    import app.annotate as annotate

    importlib.reload(annotate)
    served_ids = {it["item_id"] for it in annotate._load_seed_pool()}
    assert served_ids == {"ok-1"}
    assert "bad-1" not in served_ids
