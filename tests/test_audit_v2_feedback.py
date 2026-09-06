"""Tests for the read-only V2 advisory feedback audit."""

from __future__ import annotations

import csv
import importlib.util
import json
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "workflows" / "audit" / "audit_v2_feedback.py"
spec = importlib.util.spec_from_file_location("audit_v2_feedback", SCRIPT)
audit_module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(audit_module)


def row(index: int, hindi: str = "यह साधारण वाक्य है।") -> dict[str, str]:
    return {
        "id": f"GH-{index:05d}",
        "garhwali_devanagari": f"यो साधारण वाक्य च {index}।",
        "hindi_devanagari": hindi,
        "direction_supported": "both",
        "domain": "everyday",
        "sentence_type": "statement",
        "difficulty": "medium",
        "dialect_label": "generic_central_garhwali_candidate",
        "split": "train",
        "quality_tier": "silver_defensible_v1",
        "validation_status": "PASS_CANDIDATE",
        "quality_score": "100",
        "human_verified": "NO",
        "review_status": "machine_screened_silver",
        "silver_training_candidate": "YES",
        "usable_for_silver_training": "YES",
        "training_ready_gold": "NO",
        "template_id": f"T{index}",
        "source_rules": "copula_present",
        "provenance_reference": "controlled_template",
        "semantic_gate": "controlled_slot_compatibility",
        "validator_version": "garhwali-conservative-v1.0",
        "source_candidate_id": f"CAND-{index}",
        "notes": "review required",
    }


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=audit_module.CANONICAL_REQUIRED_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def feedback() -> dict:
    return {
        "package_version": "1.0",
        "source_counts": {"grammar_rules": 1, "dictionary_entries": 1, "sentence_pairs": 1},
        "highest_priority_changes": [
            {"id": "FIX-ABLATIVE-SE", "change": "split", "why": "polyfunctional", "priority": "critical"},
            {"id": "FIX-DATIVE-KO", "change": "split", "why": "polyfunctional", "priority": "high"},
        ],
        "recommended_canonical_lexeme_schema": {
            **{field: "string" for field in audit_module.RECOMMENDED_LEXEME_FIELDS if field != "morphology"},
            "morphology": {field: "string" for field in audit_module.RECOMMENDED_MORPHOLOGY_FIELDS},
        },
    }


def write_feedback(path: Path, value: dict | None = None) -> None:
    path.write_text(json.dumps(value if value is not None else feedback(), ensure_ascii=False), encoding="utf-8")


def test_exact_token_matching_does_not_flag_seb_or_kodna():
    assert audit_module.hindi_tokens("सेब लेकर कोना देखो।") == ["सेब", "लेकर", "कोना", "देखो।"]
    assert audit_module.build_review_queue([row(1, "सेब लेकर कोना देखो।")]) == []


def test_queue_flags_hindi_se_and_ko_only():
    rows = [row(1, "गाँव से लौटो।"), row(2, "पिताजी को नमस्कार कहना।"), row(3, "गढ़वाली सेब अच्छा है।")]
    queue = audit_module.build_review_queue(rows)
    assert len(queue) == 2
    assert [(item["row_id"], item["feedback_id"], item["priority"]) for item in queue] == [
        ("GH-00001", "FIX-ABLATIVE-SE", "critical"),
        ("GH-00002", "FIX-DATIVE-KO", "high"),
    ]
    assert all(item["status"] == "needs_native_review" for item in queue)
    assert all("do_not_auto_correct" in item["action"] for item in queue)


def test_queue_uses_hindi_side_not_garhwali_side():
    item = row(1, "यह वाक्य है।")
    item["garhwali_devanagari"] = "से को"
    assert audit_module.build_review_queue([item]) == []


def test_feedback_schema_accepts_supplied_shape():
    assert audit_module.validate_feedback(feedback()) == []


def test_feedback_schema_reports_missing_and_invalid_fields():
    value = feedback()
    del value["source_counts"]
    value["highest_priority_changes"][0]["priority"] = "urgent"
    issues = audit_module.validate_feedback(value)
    codes = {issue["code"] for issue in issues}
    assert "MISSING_FEEDBACK_FIELD" in codes
    assert "INVALID_CHANGE_PRIORITY" in codes


def test_feedback_schema_rejects_wrong_version_and_unknown_change_id():
    value = feedback()
    value["package_version"] = "2.0"
    value["highest_priority_changes"].append(
        {"id": "NOT-A-REAL-CHANGE", "change": "?", "why": "?", "priority": "low"}
    )
    codes = {issue["code"] for issue in audit_module.validate_feedback(value)}
    assert {"INVALID_PACKAGE_VERSION", "UNKNOWN_CHANGE_ID"} <= codes


def test_audit_records_malformed_change_list_without_applying_it(tmp_path):
    feedback_path = tmp_path / "feedback.json"
    canonical_path = tmp_path / "canonical.csv"
    value = feedback()
    value["highest_priority_changes"] = None
    write_feedback(feedback_path, value)
    write_csv(canonical_path, [row(1)])
    result = audit_module.audit(feedback_path, canonical_path, tmp_path / "out")
    assert result["feedback_validation"]["status"] == "fail"
    assert result["change_classifications"] == []


def test_summary_counts_compare_using_explicit_mapping():
    summary = {"generation_basis": {
        "grammar_rules": 1,
        "dictionary_entries": 1,
        "sentence_pair_references": 1,
    }}
    result = audit_module.validate_summary(feedback(), summary)
    assert result["status"] == "pass"
    assert result["comparable"] is True
    assert result["field_mapping"] == audit_module.SUMMARY_COUNT_MAPPING


def test_summary_count_mismatch_is_a_validation_failure():
    summary = {"generation_basis": {
        "grammar_rules": 999,
        "dictionary_entries": 1,
        "sentence_pair_references": 1,
    }}
    result = audit_module.validate_summary(feedback(), summary)
    assert result["status"] == "fail"
    assert result["issues"][0]["code"] == "SOURCE_COUNT_MISMATCH"


def test_summary_without_comparable_structure_is_explicitly_unavailable():
    result = audit_module.validate_summary(feedback(), {"pair_rows": 10})
    assert result["status"] == "unavailable"
    assert result["comparable"] is False
    assert "not inferred" in result["reason"]


def test_canonical_audit_passes_without_gold_promotion():
    headers = list(audit_module.CANONICAL_REQUIRED_COLUMNS)
    result = audit_module.audit_canonical_csv(headers, [row(1)])
    assert result["status"] == "pass"
    assert result["gold_guardrail"] == {
        "human_verified_no": 1,
        "training_ready_gold_no": 1,
        "promotions": 0,
    }


def test_canonical_audit_records_schema_and_metadata_gaps():
    headers = list(audit_module.CANONICAL_REQUIRED_COLUMNS)
    item = row(1)
    item["source_rules"] = ""
    result = audit_module.audit_canonical_csv(headers, [item])
    by_code = {issue["code"]: issue for issue in result["issues"]}
    assert by_code["MISSING_SOURCE_RULES_METADATA"]["count"] == 1
    assert "LEXEME_SCHEMA_NOT_PRESENT" in by_code
    assert result["status"] == "pass", "warnings do not make a structurally valid CSV fail"


def test_canonical_audit_rejects_duplicate_and_gold_rows():
    headers = list(audit_module.CANONICAL_REQUIRED_COLUMNS)
    first = row(1)
    second = row(1)
    second["human_verified"] = "YES"
    result = audit_module.audit_canonical_csv(headers, [first, second])
    codes = {issue["code"] for issue in result["issues"]}
    assert result["status"] == "fail"
    assert {"DUPLICATE_ROW_IDS", "GOLD_GUARDRAIL_VIOLATION"} <= codes


def test_classifications_are_non_mutating_and_known_changes_are_mapped():
    changes = feedback()["highest_priority_changes"]
    mapped = audit_module.classify_changes(changes)
    assert [item["id"] for item in mapped] == ["FIX-ABLATIVE-SE", "FIX-DATIVE-KO"]
    assert all(item["applied"] is False and item["gold_promoted"] is False for item in mapped)
    assert mapped[0]["classification"] == "semantic_role_review"


def test_unknown_advisory_is_deferred_conservatively():
    change = {"id": "NEW-UNKNOWN", "change": "do something", "why": "unknown", "priority": "low"}
    result = audit_module.classify_changes([change])
    assert result[0]["classification"] == "unmapped_advisory"
    assert result[0]["disposition"] == "deferred_unknown_change"
    assert result[0]["applied"] is False


def test_audit_writes_deterministic_report_and_queue(tmp_path):
    feedback_path = tmp_path / "feedback.json"
    canonical_path = tmp_path / "canonical.csv"
    output = tmp_path / "out"
    write_feedback(feedback_path)
    write_csv(canonical_path, [row(2, "पिताजी को नमस्कार कहना।"), row(1, "गाँव से लौटो।")])
    summary_path = tmp_path / "summary.json"
    summary_path.write_text(json.dumps({"generation_basis": {
        "grammar_rules": 1,
        "dictionary_entries": 1,
        "sentence_pair_references": 1,
    }}), encoding="utf-8")
    first = audit_module.audit(feedback_path, canonical_path, output, summary_path)
    report_bytes = (output / "audit_report.json").read_bytes()
    queue_bytes = (output / "review_queue.csv").read_bytes()
    second = audit_module.audit(feedback_path, canonical_path, output, summary_path)
    assert first == second
    assert report_bytes == (output / "audit_report.json").read_bytes()
    assert queue_bytes == (output / "review_queue.csv").read_bytes()
    assert first["review_queue"]["row_count"] == 2
    assert first["status"] == "advisory_only_no_version_bump"
    assert first["summary_validation"]["status"] == "pass"
    assert first["inputs"]["summary"]["sha256"].startswith("sha256:")


def test_audit_preserves_canonical_bytes(tmp_path):
    feedback_path = tmp_path / "feedback.json"
    canonical_path = tmp_path / "canonical.csv"
    write_feedback(feedback_path)
    write_csv(canonical_path, [row(1, "गाँव से लौटो।")])
    before = audit_module.sha256_file(canonical_path)
    audit_module.audit(feedback_path, canonical_path, tmp_path / "out")
    assert audit_module.sha256_file(canonical_path) == before


def test_main_returns_nonzero_for_invalid_feedback(tmp_path, monkeypatch):
    feedback_path = tmp_path / "feedback.json"
    canonical_path = tmp_path / "canonical.csv"
    value = feedback()
    value["package_version"] = "0.0"
    write_feedback(feedback_path, value)
    write_csv(canonical_path, [row(1)])
    monkeypatch.setattr(
        "sys.argv",
        [
            "audit_v2_feedback.py",
            "--feedback", str(feedback_path),
            "--canonical", str(canonical_path),
            "--summary", str(tmp_path / "missing-summary.json"),
            "--output-dir", str(tmp_path / "out"),
        ],
    )
    assert audit_module.main() == 1
    report = json.loads((tmp_path / "out" / "audit_report.json").read_text(encoding="utf-8"))
    assert report["feedback_validation"]["status"] == "fail"


def test_queue_writer_has_stable_header_and_utf8(tmp_path):
    destination = tmp_path / "nested" / "review_queue.csv"
    queue = audit_module.build_review_queue([row(1, "गाँव से लौटो।")])
    audit_module.write_queue(destination, queue)
    with destination.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == list(audit_module.QUEUE_COLUMNS)
        saved = list(reader)
    assert saved[0]["matched_terms"] == "से"


def test_read_csv_handles_bom(tmp_path):
    path = tmp_path / "input.csv"
    write_csv(path, [row(1)])
    headers, rows = audit_module.read_csv(path)
    assert headers[0] == "id"
    assert rows[0]["id"] == "GH-00001"


@pytest.mark.parametrize("term", ["से", "को"])
def test_queue_reason_explicitly_requires_semantic_role_review(term):
    queue = audit_module.build_review_queue([row(1, f"किसी {term} वाक्य।")])
    assert len(queue) == 1
    assert "semantic_role" in queue[0]["issue_type"]
    assert "native" in queue[0]["action"]
