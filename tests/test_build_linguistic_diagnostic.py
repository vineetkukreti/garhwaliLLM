"""Tests for the review-first linguistic diagnostic builder."""

from __future__ import annotations

import csv
import importlib.util
import json
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "workflows" / "data_generation" / "build_linguistic_diagnostic.py"
spec = importlib.util.spec_from_file_location("build_linguistic_diagnostic", SCRIPT)
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


def write_jsonl(path: Path, rows: list[dict]) -> Path:
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows),
        encoding="utf-8",
    )
    return path


def reference(idx: int, *, flags: list[str] | None = None) -> dict:
    return {
        "id": f"REF-{idx}",
        "hi": f"हिंदी उदाहरण {idx}।",
        "gbm": f"गढ़वाली उदाहरण {idx}।",
        "domain": "everyday",
        "rules_used": ["copula_present"],
        "review_status": "needs_native_review",
        "quality_role": "reference_evidence_only",
        "human_verified": False,
        "training_ready_gold": False,
        "automatic_review_flags": flags or [],
    }


def run(tmp_path: Path, refs: list[dict], contamination: list[dict] | None = None):
    source = write_jsonl(tmp_path / "refs.jsonl", refs)
    training = write_jsonl(tmp_path / "train.jsonl", contamination or [])
    out = tmp_path / "out"
    report = builder.build(source, out, [training], [])
    return report, out


def load(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text("utf-8").splitlines()]


def test_clean_pair_expands_to_two_diagnostic_directions(tmp_path):
    report, out = run(tmp_path, [reference(1)])
    rows = load(out / "diagnostic_candidates.jsonl")
    assert report["diagnostic_base_pairs"] == 1
    assert {row["direction"] for row in rows} == {"gbm-hi", "hi-gbm"}
    assert {row["split"] for row in rows} == {"diagnostic_candidate"}


def test_source_flag_is_quarantined(tmp_path):
    report, out = run(tmp_path, [reference(1, flags=["MEANING_MISMATCH"])])
    assert report["quarantined_base_pairs"] == 1
    assert not load(out / "diagnostic_candidates.jsonl")
    rows = load(out / "quarantine.jsonl")
    assert len(rows) == 2
    assert "source_flag:MEANING_MISMATCH" in rows[0]["notes"]


def test_single_side_contamination_is_quarantined(tmp_path):
    contaminated = {
        "pair_id": "OLD-hi-gbm",
        "source_lang": "hi",
        "target_lang": "gbm",
        "source_text_norm": "हिंदी उदाहरण 1!",
        "target_text_norm": "दूसर गढ़वाली पाठ।",
    }
    report, out = run(tmp_path, [reference(1)], [contaminated])
    assert report["quarantined_base_pairs"] == 1
    assert "hindi_side_contamination" in load(out / "quarantine.jsonl")[0]["notes"]


def test_every_record_stays_candidate_and_training_ineligible(tmp_path):
    _, out = run(tmp_path, [reference(1), reference(2, flags=["CHECK"])])
    for row in load(out / "all_reference_candidates.jsonl"):
        assert row["quality_status"] == "candidate"
        assert row["training_eligible"] is False
        assert builder.NOT_GOLD in row["notes"]


def test_review_sheet_has_one_row_per_base_pair_and_blank_decisions(tmp_path):
    _, out = run(tmp_path, [reference(1), reference(2)])
    with (out / "native_review_sheet.csv").open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 2
    assert all(row["decision"] == "" for row in rows)
    assert all(row["corrected_garhwali"] == "" for row in rows)


def test_rule_slice_contains_only_clean_records(tmp_path):
    _, out = run(tmp_path, [reference(1), reference(2, flags=["CHECK"])])
    rows = load(out / "rule_slices" / "copula_present.jsonl")
    assert len(rows) == 2
    assert {row["pair_id"] for row in rows} == {"REF-1-gbm-hi", "REF-1-hi-gbm"}


def test_manual_audit_flag_is_quarantined(tmp_path):
    source = write_jsonl(tmp_path / "refs.jsonl", [reference(1)])
    training = write_jsonl(tmp_path / "train.jsonl", [])
    flags = tmp_path / "flags.json"
    flags.write_text(
        json.dumps(
            {"overrides": [{"reference_id": "REF-1", "flags": ["CHECK_MEANING"]}]}
        ),
        encoding="utf-8",
    )
    out = tmp_path / "out"
    report = builder.build(source, out, [training], [], flags)
    assert report["manual_audit_flagged_base_pairs"] == 1
    assert "manual_audit:CHECK_MEANING" in load(out / "quarantine.jsonl")[0]["notes"]
