import json
from pathlib import Path
from app.importer import import_project
from app.repository import MemoryRepository
from app.service import ReviewService
from app.deduplicate import semantic_key


def test_import_is_dry_run_idempotent_and_preserves_v4_claims(tmp_path: Path):
    (tmp_path / "resources" / "grammar").mkdir(parents=True)
    (tmp_path / "data" / "curated" / "v4").mkdir(parents=True)
    (tmp_path / "resources" / "grammar" / "rules.jsonl").write_text(json.dumps({"id":"x", "title":"Rule"}) + "\n", encoding="utf-8")
    (tmp_path / "data" / "curated" / "v4" / "train.jsonl").write_text(json.dumps({"pair_id":"v4-x", "source_text_raw":"मैं", "target_text_raw":"मि", "human_verified":True, "training_ready_gold":True}) + "\n", encoding="utf-8")
    repo = MemoryRepository(); svc = ReviewService(repo); svc.bootstrap()
    assert import_project(repo, tmp_path).as_dict()["create"] == 2
    assert not repo.values("source_records")
    first = import_project(repo, tmp_path, commit=True); assert first.create == 2
    second = import_project(repo, tmp_path, commit=True); assert second.unchanged == 2
    v4 = next(x for x in repo.values("source_records") if x["source_version"] == "v4")
    assert v4["operational_status"] == "imported_unverified"
    assert v4["originalClaims"]["training_ready_gold"] is True


def test_semantic_pair_key_collapses_direction_and_unicode_spacing():
    forward = {"source_text": "मैं  घर हूँ", "target_text": "मि घौर छौं", "content_hash": "sha256:a"}
    reverse = {"source_text": " मि घौर छौं ", "target_text": "मैं घर हूँ", "content_hash": "sha256:b"}
    assert semantic_key(forward) == semantic_key(reverse)
