#!/usr/bin/env python3
"""Audit advisory changes against the immutable V2 canonical CSV.

The feedback in ``changes_to_existing_sources.json`` is guidance about future
source extraction and validator policy.  This command intentionally does not
rewrite the V2 CSV, infer a Garhwali correction, or promote a row to gold.  It
emits a deterministic report and a native-review queue for the two
context-sensitive Hindi postpositions called out by the feedback.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any, Iterable


DEFAULT_FEEDBACK = Path("changes_to_existing_sources.json")
DEFAULT_CANONICAL = Path("data/curated/v2/garhwali_hindi_defensible_10k.csv")
DEFAULT_SUMMARY = Path("data/curated/v2/garhwali_hindi_defensible_10k_summary.json")
DEFAULT_OUTPUT = Path("data/curated/v2/feedback_v1")

CANONICAL_REQUIRED_COLUMNS = (
    "id",
    "garhwali_devanagari",
    "hindi_devanagari",
    "direction_supported",
    "domain",
    "sentence_type",
    "difficulty",
    "dialect_label",
    "split",
    "quality_tier",
    "validation_status",
    "quality_score",
    "human_verified",
    "review_status",
    "silver_training_candidate",
    "usable_for_silver_training",
    "training_ready_gold",
    "template_id",
    "source_rules",
    "provenance_reference",
    "semantic_gate",
    "validator_version",
    "source_candidate_id",
    "notes",
)

RECOMMENDED_LEXEME_FIELDS = (
    "lemma_gbm_deva",
    "surface_form",
    "sense_id",
    "hindi_glosses",
    "pos",
    "morphology",
    "dialect",
    "variants",
    "example_gbm",
    "example_hi",
    "source_document",
    "source_page",
    "confidence",
    "human_verified",
    "training_ready_gold",
)

RECOMMENDED_MORPHOLOGY_FIELDS = (
    "gender",
    "number",
    "case",
    "person",
    "tense",
    "aspect",
)

REQUIRED_CHANGE_FIELDS = ("id", "change", "why", "priority")
VALID_PRIORITIES = {"critical", "high", "medium", "low"}
VALID_DIRECTIONS = {"both", "gbm-hi", "hi-gbm"}
VALID_SPLITS = {"train", "validation", "test"}
VALID_SENTENCE_TYPES = {"statement", "question", "command"}
VALID_DIFFICULTIES = {"easy", "medium", "hard"}
VALID_BINARY = {"YES", "NO"}
KNOWN_CHANGE_IDS = frozenset(
    {
        "FIX-GENITIVE-REGEX",
        "FIX-NEGATION-MAT",
        "FIX-ABLATIVE-SE",
        "FIX-DATIVE-KO",
        "ADD-SENSE-IDS",
        "ADD-DIALECT",
        "ADD-MORPH-FEATURES",
        "NO-INVENTED-GENDER",
        "SEPARATE-GOLD-SILVER",
        "ADD-LEXICAL-RELATIONS",
        "ADD-PROVENANCE",
    }
)

SUMMARY_COUNT_MAPPING = {
    "grammar_rules": "grammar_rules",
    "dictionary_entries": "dictionary_entries",
    "sentence_pairs": "sentence_pair_references",
}

QUEUE_COLUMNS = (
    "queue_id",
    "row_id",
    "priority",
    "issue_type",
    "feedback_id",
    "field",
    "matched_terms",
    "hindi_text",
    "garhwali_text",
    "domain",
    "template_id",
    "split",
    "action",
    "status",
    "reason",
)

_TOKEN_RE = re.compile(r"[\u0900-\u097F]+")


# This is deliberately a disposition map, not a correction map.  The values
# describe what can safely be done with the advisory in this audit pass.
CHANGE_DISPOSITIONS: dict[str, dict[str, str]] = {
    "FIX-GENITIVE-REGEX": {
        "classification": "validator_policy",
        "disposition": "deferred_policy_change",
        "action": "record_advisory_only",
    },
    "FIX-NEGATION-MAT": {
        "classification": "validator_policy",
        "disposition": "deferred_policy_change",
        "action": "record_advisory_only",
    },
    "FIX-ABLATIVE-SE": {
        "classification": "semantic_role_review",
        "disposition": "queued_for_native_review",
        "action": "queue_hindi_se",
    },
    "FIX-DATIVE-KO": {
        "classification": "semantic_role_review",
        "disposition": "queued_for_native_review",
        "action": "queue_hindi_ko",
    },
    "ADD-SENSE-IDS": {
        "classification": "lexeme_schema_gap",
        "disposition": "deferred_schema_extension",
        "action": "record_missing_lexeme_fields",
    },
    "ADD-DIALECT": {
        "classification": "lexeme_schema_gap",
        "disposition": "deferred_schema_extension",
        "action": "record_missing_lexeme_fields",
    },
    "ADD-MORPH-FEATURES": {
        "classification": "lexeme_schema_gap",
        "disposition": "deferred_schema_extension",
        "action": "record_missing_lexeme_fields",
    },
    "NO-INVENTED-GENDER": {
        "classification": "safety_guardrail",
        "disposition": "enforced_as_non_action",
        "action": "do_not_infer_or_edit",
    },
    "SEPARATE-GOLD-SILVER": {
        "classification": "tier_guardrail",
        "disposition": "already_enforced",
        "action": "verify_no_gold_promotion",
    },
    "ADD-LEXICAL-RELATIONS": {
        "classification": "lexeme_schema_gap",
        "disposition": "deferred_schema_extension",
        "action": "record_missing_lexeme_fields",
    },
    "ADD-PROVENANCE": {
        "classification": "provenance_schema_gap",
        "disposition": "deferred_schema_extension",
        "action": "record_provenance_gaps",
    },
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return f"sha256:{digest.hexdigest()}"


def read_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    # The vendor files carry a BOM on the header.
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def hindi_tokens(text: str) -> list[str]:
    """Return Devanagari tokens, keeping postpositions distinguishable.

    Matching complete tokens avoids false positives such as ``सेब`` while
    still handling punctuation attached to a token.
    """

    return _TOKEN_RE.findall(text or "")


def validate_feedback(feedback: Any) -> list[dict[str, Any]]:
    """Return deterministic structural issues found in the advisory JSON."""

    issues: list[dict[str, Any]] = []
    if not isinstance(feedback, dict):
        return [{"code": "FEEDBACK_NOT_OBJECT", "severity": "error", "path": "$"}]

    for key in ("package_version", "source_counts", "highest_priority_changes", "recommended_canonical_lexeme_schema"):
        if key not in feedback:
            issues.append({"code": "MISSING_FEEDBACK_FIELD", "severity": "error", "path": key})

    if feedback.get("package_version") != "1.0":
        issues.append({
            "code": "INVALID_PACKAGE_VERSION",
            "severity": "error",
            "path": "package_version",
            "expected": "1.0",
            "actual": feedback.get("package_version"),
        })

    counts = feedback.get("source_counts")
    if not isinstance(counts, dict):
        issues.append({"code": "INVALID_SOURCE_COUNTS", "severity": "error", "path": "source_counts"})
    else:
        for key, value in sorted(counts.items()):
            if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                issues.append({
                    "code": "INVALID_SOURCE_COUNT",
                    "severity": "error",
                    "path": f"source_counts.{key}",
                })

    changes = feedback.get("highest_priority_changes")
    if not isinstance(changes, list):
        issues.append({"code": "INVALID_CHANGE_LIST", "severity": "error", "path": "highest_priority_changes"})
        changes = []
    ids: list[str] = []
    for index, change in enumerate(changes):
        path = f"highest_priority_changes[{index}]"
        if not isinstance(change, dict):
            issues.append({"code": "CHANGE_NOT_OBJECT", "severity": "error", "path": path})
            continue
        for key in REQUIRED_CHANGE_FIELDS:
            if key not in change:
                issues.append({"code": "MISSING_CHANGE_FIELD", "severity": "error", "path": f"{path}.{key}"})
        change_id = change.get("id")
        if isinstance(change_id, str):
            ids.append(change_id)
            if change_id not in KNOWN_CHANGE_IDS:
                issues.append({
                    "code": "UNKNOWN_CHANGE_ID",
                    "severity": "error",
                    "path": f"{path}.id",
                    "id": change_id,
                })
        priority = change.get("priority")
        if priority not in VALID_PRIORITIES:
            issues.append({"code": "INVALID_CHANGE_PRIORITY", "severity": "error", "path": f"{path}.priority"})
    for change_id, count in sorted(Counter(ids).items()):
        if count > 1:
            issues.append({"code": "DUPLICATE_CHANGE_ID", "severity": "error", "path": change_id, "count": count})

    schema = feedback.get("recommended_canonical_lexeme_schema")
    if not isinstance(schema, dict):
        issues.append({"code": "INVALID_LEXEME_SCHEMA", "severity": "error", "path": "recommended_canonical_lexeme_schema"})
    else:
        missing = [field for field in RECOMMENDED_LEXEME_FIELDS if field not in schema]
        if missing:
            issues.append({
                "code": "INCOMPLETE_LEXEME_SCHEMA",
                "severity": "error",
                "path": "recommended_canonical_lexeme_schema",
                "missing_fields": missing,
            })
        morphology = schema.get("morphology")
        if not isinstance(morphology, dict):
            issues.append({"code": "INVALID_MORPHOLOGY_SCHEMA", "severity": "error", "path": "recommended_canonical_lexeme_schema.morphology"})
        else:
            missing_morphology = [field for field in RECOMMENDED_MORPHOLOGY_FIELDS if field not in morphology]
            if missing_morphology:
                issues.append({
                    "code": "INCOMPLETE_MORPHOLOGY_SCHEMA",
                    "severity": "error",
                    "path": "recommended_canonical_lexeme_schema.morphology",
                    "missing_fields": missing_morphology,
                })
    return sorted(issues, key=lambda issue: (issue.get("path", ""), issue["code"]))


def _issue(code: str, severity: str, description: str, **extra: Any) -> dict[str, Any]:
    result: dict[str, Any] = {"code": code, "severity": severity, "description": description}
    result.update(extra)
    return result


def audit_canonical_csv(headers: list[str], rows: list[dict[str, str]]) -> dict[str, Any]:
    """Validate structural and tier invariants without changing any input row."""

    issues: list[dict[str, Any]] = []
    missing_columns = [column for column in CANONICAL_REQUIRED_COLUMNS if column not in headers]
    if missing_columns:
        issues.append(_issue("MISSING_CANONICAL_COLUMNS", "error", "Required canonical columns are absent.", columns=missing_columns))

    duplicate_ids = [row_id for row_id, count in sorted(Counter(row.get("id", "") for row in rows).items()) if row_id and count > 1]
    if duplicate_ids:
        issues.append(_issue("DUPLICATE_ROW_IDS", "error", "Canonical row IDs must be unique.", count=len(duplicate_ids), row_ids=duplicate_ids))

    required_text = ("id", "garhwali_devanagari", "hindi_devanagari", "domain", "split", "template_id")
    blank_counts = {column: sum(not (row.get(column) or "").strip() for row in rows) for column in required_text if column in headers}
    blank_counts = {column: count for column, count in blank_counts.items() if count}
    if blank_counts:
        issues.append(_issue("BLANK_REQUIRED_VALUES", "error", "Required canonical fields contain blank values.", counts=blank_counts))

    enum_columns = {
        "direction_supported": VALID_DIRECTIONS,
        "domain": {"agriculture_village", "education_admin", "everyday", "family_social", "health", "travel"},
        "sentence_type": VALID_SENTENCE_TYPES,
        "difficulty": VALID_DIFFICULTIES,
        "split": VALID_SPLITS,
        "human_verified": VALID_BINARY,
        "silver_training_candidate": VALID_BINARY,
        "usable_for_silver_training": VALID_BINARY,
        "training_ready_gold": VALID_BINARY,
    }
    invalid_enums: dict[str, list[str]] = {}
    for column, allowed in enum_columns.items():
        if column not in headers:
            continue
        bad = sorted({row.get(column, "") for row in rows if row.get(column, "") not in allowed})
        if bad:
            invalid_enums[column] = bad
    if invalid_enums:
        issues.append(_issue("INVALID_ENUM_VALUES", "error", "Canonical enum fields contain unsupported values.", values=invalid_enums))

    bad_scores: list[str] = []
    if "quality_score" in headers:
        for row in rows:
            value = row.get("quality_score", "")
            try:
                valid = 0 <= int(value) <= 100
            except (TypeError, ValueError):
                valid = False
            if not valid:
                bad_scores.append(row.get("id", ""))
    if bad_scores:
        issues.append(_issue("INVALID_QUALITY_SCORE", "error", "quality_score must be an integer from 0 through 100.", count=len(bad_scores), row_ids=bad_scores))

    empty_rules = sum(not (row.get("source_rules") or "").strip() for row in rows)
    if empty_rules:
        issues.append(_issue(
            "MISSING_SOURCE_RULES_METADATA",
            "warning",
            "Rows have no source_rules value; the feedback requires provenance and rule context to remain reviewable.",
            count=empty_rules,
        ))

    # The recommended schema is for lexemes. V2 is sentence-pair data, so the
    # absence is recorded as a scope/schema gap rather than filled heuristically.
    missing_lexeme_fields = [field for field in RECOMMENDED_LEXEME_FIELDS if field not in headers]
    if missing_lexeme_fields:
        issues.append(_issue(
            "LEXEME_SCHEMA_NOT_PRESENT",
            "info",
            "The recommended lexeme schema is not represented by this sentence-pair CSV; no fields were invented.",
            missing_fields=missing_lexeme_fields,
            applicable_schema="recommended_canonical_lexeme_schema",
        ))

    no_gold_violations: dict[str, int] = {}
    for column in ("human_verified", "training_ready_gold"):
        if column in headers:
            count = sum(row.get(column) != "NO" for row in rows)
            if count:
                no_gold_violations[column] = count
    if no_gold_violations:
        issues.append(_issue(
            "GOLD_GUARDRAIL_VIOLATION",
            "error",
            "V2 feedback audit cannot promote rows to gold; these fields must remain NO.",
            counts=no_gold_violations,
        ))

    return {
        "status": "pass" if not any(issue["severity"] == "error" for issue in issues) else "fail",
        "row_count": len(rows),
        "column_count": len(headers),
        "columns": headers,
        "missing_required_columns": missing_columns,
        "issues": issues,
        "issue_counts": dict(sorted(Counter(issue["code"] for issue in issues).items())),
        "gold_guardrail": {
            "human_verified_no": sum(row.get("human_verified") == "NO" for row in rows),
            "training_ready_gold_no": sum(row.get("training_ready_gold") == "NO" for row in rows),
            "promotions": 0,
        },
    }


def classify_changes(changes: Iterable[Any]) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    if not isinstance(changes, (list, tuple)):
        return result
    for change in changes:
        if not isinstance(change, dict):
            continue
        change_id = change.get("id")
        metadata = CHANGE_DISPOSITIONS.get(change_id, {
            "classification": "unmapped_advisory",
            "disposition": "deferred_unknown_change",
            "action": "record_advisory_only",
        })
        result.append({
            "id": change_id,
            "priority": change.get("priority"),
            "change": change.get("change"),
            "classification": metadata["classification"],
            "disposition": metadata["disposition"],
            "action": metadata["action"],
            "applied": False,
            "gold_promoted": False,
        })
    return sorted(result, key=lambda item: (str(item.get("id")), str(item.get("priority"))))


def validate_summary(feedback: Any, summary: Any) -> dict[str, Any]:
    """Compare feedback source counts to the summary when fields are comparable."""

    if not isinstance(summary, dict):
        return {
            "status": "unavailable",
            "comparable": False,
            "reason": "summary is not a JSON object; equality was not inferred",
            "issues": [],
        }
    generation_basis = summary.get("generation_basis")
    if not isinstance(generation_basis, dict):
        return {
            "status": "unavailable",
            "comparable": False,
            "reason": "summary has no generation_basis object; equality was not inferred",
            "issues": [],
        }
    source_counts = feedback.get("source_counts") if isinstance(feedback, dict) else None
    if not isinstance(source_counts, dict):
        return {
            "status": "unavailable",
            "comparable": False,
            "reason": "feedback source_counts is not an object; equality was not inferred",
            "issues": [],
        }
    missing = [key for key in SUMMARY_COUNT_MAPPING.values() if key not in generation_basis]
    if missing:
        return {
            "status": "unavailable",
            "comparable": False,
            "reason": "generation_basis lacks mapped count fields; equality was not inferred",
            "missing_summary_fields": missing,
            "issues": [],
        }
    expected = {key: source_counts[key] for key in SUMMARY_COUNT_MAPPING if key in source_counts}
    actual = {
        feedback_key: generation_basis[summary_key]
        for feedback_key, summary_key in SUMMARY_COUNT_MAPPING.items()
        if feedback_key in source_counts
    }
    issues: list[dict[str, Any]] = []
    unmapped = sorted(set(source_counts) - set(SUMMARY_COUNT_MAPPING))
    if unmapped:
        issues.append({
            "code": "UNMAPPED_SOURCE_COUNT_KEYS",
            "severity": "error",
            "keys": unmapped,
        })
    invalid_summary_counts = [
        key for key in SUMMARY_COUNT_MAPPING.values()
        if not isinstance(generation_basis.get(key), int) or isinstance(generation_basis.get(key), bool)
    ]
    if invalid_summary_counts:
        issues.append({
            "code": "INVALID_SUMMARY_COUNTS",
            "severity": "error",
            "fields": invalid_summary_counts,
        })
    if set(expected) != set(SUMMARY_COUNT_MAPPING):
        issues.append({
            "code": "INCOMPLETE_SOURCE_COUNTS",
            "severity": "error",
            "missing_feedback_fields": sorted(set(SUMMARY_COUNT_MAPPING) - set(expected)),
        })
    elif not issues:
        mismatches = {
            key: {"feedback": expected[key], "summary": actual[key]}
            for key in sorted(expected)
            if expected[key] != actual[key]
        }
        if mismatches:
            issues.append({"code": "SOURCE_COUNT_MISMATCH", "severity": "error", "mismatches": mismatches})
    return {
        "status": "pass" if not issues else "fail",
        "comparable": True,
        "field_mapping": SUMMARY_COUNT_MAPPING,
        "feedback_source_counts": expected,
        "summary_generation_basis_counts": actual,
        "issues": issues,
    }


def build_review_queue(rows: Iterable[dict[str, str]]) -> list[dict[str, str]]:
    """Create one deterministic review item per Hindi row containing से or को."""

    queue: list[dict[str, str]] = []
    specs = {
        "से": ("critical", "FIX-ABLATIVE-SE", "hindi_se_semantic_role"),
        "को": ("high", "FIX-DATIVE-KO", "hindi_ko_semantic_role"),
    }
    for row in rows:
        terms = sorted(set(hindi_tokens(row.get("hindi_devanagari", ""))) & set(specs))
        for term in terms:
            priority, feedback_id, issue_type = specs[term]
            row_id = row.get("id", "")
            queue.append({
                "queue_id": f"{row_id}:{feedback_id}",
                "row_id": row_id,
                "priority": priority,
                "issue_type": issue_type,
                "feedback_id": feedback_id,
                "field": "hindi_devanagari",
                "matched_terms": term,
                "hindi_text": row.get("hindi_devanagari", ""),
                "garhwali_text": row.get("garhwali_devanagari", ""),
                "domain": row.get("domain", ""),
                "template_id": row.get("template_id", ""),
                "split": row.get("split", ""),
                "action": "native_semantic_role_review;do_not_auto_correct",
                "status": "needs_native_review",
                "reason": (
                    "Hindi से is polyfunctional; distinguish source/origin from instrument, cause, "
                    "comparison, or company before any Garhwali mapping."
                    if term == "से" else
                    "Hindi को is polyfunctional; distinguish recipient/experiencer from object or "
                    "temporal marking before any Garhwali mapping."
                ),
            })
    return sorted(queue, key=lambda item: (0 if item["priority"] == "critical" else 1, item["row_id"], item["feedback_id"]))


def make_report(
    feedback: Any,
    feedback_path: Path,
    canonical_path: Path,
    headers: list[str],
    rows: list[dict[str, str]],
    queue: list[dict[str, str]],
    summary_path: Path | None = None,
    summary: Any = None,
) -> dict[str, Any]:
    changes = feedback.get("highest_priority_changes", []) if isinstance(feedback, dict) else []
    if not isinstance(changes, list):
        changes = []
    classifications = classify_changes(changes)
    canonical_audit = audit_canonical_csv(headers, rows)
    feedback_issues = validate_feedback(feedback)
    summary_validation = validate_summary(feedback, summary)
    summary_input: dict[str, Any] = {"path": str(summary_path) if summary_path else None}
    if summary_path is not None and summary_path.exists():
        summary_input["sha256"] = sha256_file(summary_path)
    else:
        summary_input["sha256"] = None
    queue_counts = Counter(item["feedback_id"] for item in queue)
    class_counts = Counter(item["classification"] for item in classifications)
    disposition_counts = Counter(item["disposition"] for item in classifications)
    return {
        "audit_version": "feedback_v1",
        "status": "advisory_only_no_version_bump",
        "inputs": {
            "feedback": {"path": str(feedback_path), "sha256": sha256_file(feedback_path)},
            "canonical_csv": {"path": str(canonical_path), "sha256": sha256_file(canonical_path)},
            "summary": summary_input,
        },
        "feedback_validation": {
            "status": "pass" if not feedback_issues else "fail",
            "issues": feedback_issues,
            "issue_count": len(feedback_issues),
        },
        "summary_validation": summary_validation,
        "canonical_csv_audit": canonical_audit,
        "change_classifications": classifications,
        "classification_counts": dict(sorted(class_counts.items())),
        "disposition_counts": dict(sorted(disposition_counts.items())),
        "review_queue": {
            "path": "data/curated/v2/feedback_v1/review_queue.csv",
            "row_count": len(queue),
            "by_feedback_id": dict(sorted(queue_counts.items())),
            "by_issue_type": dict(sorted(Counter(item["issue_type"] for item in queue).items())),
            "semantic_role_policy": "review only; no automatic correction or gold promotion",
        },
        "non_actions": [
            "Canonical V2 CSVs were read only and are not rewritten by this audit.",
            "No Garhwali form, gender, sense, dialect, morphology, or case role was inferred.",
            "No row was promoted to human_verified=YES or training_ready_gold=YES.",
            "Validator policy changes remain deferred until a separately reviewed validator change.",
        ],
    }


def write_queue(path: Path, queue: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=QUEUE_COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(queue)


def audit(
    feedback_path: Path = DEFAULT_FEEDBACK,
    canonical_path: Path = DEFAULT_CANONICAL,
    output_dir: Path = DEFAULT_OUTPUT,
    summary_path: Path | None = DEFAULT_SUMMARY,
) -> dict[str, Any]:
    """Run the audit and write both deterministic artifacts."""

    feedback = read_json(feedback_path)
    headers, rows = read_csv(canonical_path)
    summary = read_json(summary_path) if summary_path is not None and summary_path.exists() else None
    queue = build_review_queue(rows)
    report = make_report(feedback, feedback_path, canonical_path, headers, rows, queue, summary_path, summary)
    output_dir.mkdir(parents=True, exist_ok=True)
    write_queue(output_dir / "review_queue.csv", queue)
    (output_dir / "audit_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--feedback", type=Path, default=DEFAULT_FEEDBACK)
    parser.add_argument("--canonical", type=Path, default=DEFAULT_CANONICAL)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--summary", type=Path, default=DEFAULT_SUMMARY)
    args = parser.parse_args()
    report = audit(args.feedback, args.canonical, args.output_dir, args.summary)
    print(json.dumps({
        "status": report["status"],
        "canonical_rows": report["canonical_csv_audit"]["row_count"],
        "review_queue_rows": report["review_queue"]["row_count"],
        "feedback_validation": report["feedback_validation"]["status"],
        "canonical_validation": report["canonical_csv_audit"]["status"],
    }, ensure_ascii=False, sort_keys=True))
    valid = (
        report["feedback_validation"]["status"] == "pass"
        and report["canonical_csv_audit"]["status"] == "pass"
        and report["summary_validation"]["status"] in {"pass", "unavailable"}
    )
    return 0 if valid else 1


if __name__ == "__main__":
    raise SystemExit(main())
