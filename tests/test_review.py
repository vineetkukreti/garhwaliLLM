"""Reviewer promotion pipeline: integrity guards, edits, resumability."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest

from garhwali_mt.io import read_jsonl
from garhwali_mt.normalization import normalize_text
from garhwali_mt.review import (
    BenchmarkLeakError,
    SameReviewerError,
    apply_edit,
    build_benchmark_index,
    load_schema,
    promote_record,
    reject_record,
    schema_errors,
)

_ROOT = Path(__file__).resolve().parent.parent
SCHEMA = load_schema(_ROOT / "configs" / "corpus.schema.json")

# import scripts/review_annotations.py (scripts/ is not a package)
_spec = importlib.util.spec_from_file_location(
    "review_annotations", _ROOT / "scripts" / "review_annotations.py"
)
review_cli = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(review_cli)


# --------------------------------------------------------------------------- #
# fixtures
# --------------------------------------------------------------------------- #
def _candidate(pair_id="annot-0001", *, translator_id="tr-1", direction="hi-gbm",
               source="यह लड़का बहुत शरारती है।", target="यू छोरु भौत नटखट च।",
               dialect="Srinagariya (Srinagar valley)", region="Pauri Garhwal"):
    src_norm = normalize_text(source)
    tgt_norm = normalize_text(target)
    return {
        "pair_id": pair_id,
        "source_text_raw": source,
        "source_text_norm": src_norm,
        "target_text_raw": target,
        "target_text_norm": tgt_norm,
        "source_lang": "hi" if direction == "hi-gbm" else "gbm",
        "target_lang": "gbm" if direction == "hi-gbm" else "hi",
        "source_script": "Deva",
        "target_script": "Deva",
        "direction": direction,
        "dialect": dialect,
        "region": region,
        "domain": "daily_conversation",
        "register": None,
        "source_id": "seed-042",
        "source_document_id": "seed_pool",
        "source_segment_id": None,
        "license_id": "contributor-agreement-pending",
        "provenance_type": "human_translation",
        "synthetic_model": None,
        "translator_id": translator_id,
        "reviewer_id": None,
        "adjudicator_id": None,
        "quality_status": "candidate",
        "adequacy": None,
        "fluency": None,
        "orthography_status": "review_required",
        "pii_status": "review_required",
        "split_group": "unassigned",
        "content_hash": "sha256:deadbeef",
        "notes": json.dumps({"pair_warnings": [], "review_required": True,
                             "annotator_id": translator_id}),
        "submitted_at": "2026-08-30T10:00:00Z",
    }


@pytest.fixture
def benchmark_dir(tmp_path):
    d = tmp_path / "bench"
    (d / "indicgenbench").mkdir(parents=True)
    challenge = d / "challenge_pool.jsonl"
    challenge.write_text(
        json.dumps({"text_hi": "तू कहाँ जा रहा है इतनी सुबह?"}, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (d / "indicgenbench" / "test.hi-gbm.jsonl").write_text(
        json.dumps({"source_text_norm": "यह एक बेंचमार्क वाक्य है।",
                    "target_text_norm": "यू बेंचमार्क वाक्य च।"}, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return d


@pytest.fixture
def index(benchmark_dir):
    return build_benchmark_index(benchmark_dir / "challenge_pool.jsonl",
                                 benchmark_dir / "indicgenbench")


def _promote(record, index, **kw):
    params = dict(reviewer_id="rv-9", benchmark_index=index, schema=SCHEMA,
                  adequacy=5, fluency=5, timestamp="2026-08-30T12:00:00Z")
    params.update(kw)
    return promote_record(record, **params)


# --------------------------------------------------------------------------- #
# promotion advances status + stays schema-valid
# --------------------------------------------------------------------------- #
def test_promotion_advances_status_and_validates(index):
    promoted = _promote(_candidate(), index)
    assert promoted["quality_status"] == "reviewed"
    assert promoted["reviewer_id"] == "rv-9"
    assert promoted["adequacy"] == 5 and promoted["fluency"] == 5
    assert json.loads(promoted["notes"])["review"]["reviewed_at"] == "2026-08-30T12:00:00Z"
    assert schema_errors(promoted, SCHEMA) == []


def test_promotion_preserves_dialect_and_region_verbatim(index):
    rec = _candidate(dialect="Rathi (Rath region)", region="Tehri Garhwal")
    promoted = _promote(rec, index)
    assert promoted["dialect"] == "Rathi (Rath region)"
    assert promoted["region"] == "Tehri Garhwal"


def test_low_scores_are_refused(index):
    with pytest.raises(Exception):
        _promote(_candidate(), index, adequacy=3, fluency=5)


# --------------------------------------------------------------------------- #
# edits recompute derived fields
# --------------------------------------------------------------------------- #
def test_edit_recomputes_hash_and_norm(index):
    original = _candidate()
    edited = apply_edit(original, "  यू  छोरु  भारी नटखट  च।  ")
    assert edited["target_text_raw"] == "  यू  छोरु  भारी नटखट  च।  "
    assert edited["target_text_norm"] == normalize_text("यू छोरु भारी नटखट च।")
    assert edited["target_text_norm"] != original["target_text_norm"]
    assert edited["content_hash"] != original["content_hash"]
    assert edited["content_hash"].startswith("sha256:")
    notes = json.loads(edited["notes"])
    assert notes["reviewer_edit"] is True
    assert notes["original_target_text_raw"] == original["target_text_raw"]

    promoted = _promote(edited, index, action="edit")
    assert schema_errors(promoted, SCHEMA) == []
    # validate_corpus.py recomputes norms and expects them to match:
    assert promoted["target_text_norm"] == normalize_text(promoted["target_text_raw"])
    assert promoted["source_text_norm"] == normalize_text(promoted["source_text_raw"])


# --------------------------------------------------------------------------- #
# translator == reviewer refusal
# --------------------------------------------------------------------------- #
def test_translator_cannot_review_own_record(index):
    rec = _candidate(translator_id="rv-9")
    with pytest.raises(SameReviewerError):
        _promote(rec, index)


def test_independent_reviewer_is_allowed(index):
    rec = _candidate(translator_id="tr-77")
    assert _promote(rec, index, reviewer_id="rv-9")["reviewer_id"] == "rv-9"


# --------------------------------------------------------------------------- #
# benchmark leak guard
# --------------------------------------------------------------------------- #
def test_benchmark_leak_from_challenge_pool_is_blocked(index):
    leaked = _candidate(source="तू कहाँ जा रहा है इतनी सुबह?")
    with pytest.raises(BenchmarkLeakError):
        _promote(leaked, index)


def test_benchmark_leak_from_indicgenbench_is_blocked(index):
    leaked = _candidate(source="प्रस्तावना", target="यू बेंचमार्क वाक्य च।")
    with pytest.raises(BenchmarkLeakError):
        _promote(leaked, index)


def test_benchmark_leak_is_punctuation_insensitive(index):
    leaked = _candidate(source="तू कहाँ जा रहा है इतनी सुबह")  # danda removed
    with pytest.raises(BenchmarkLeakError):
        _promote(leaked, index)


def test_clean_record_is_not_flagged_as_leak(index):
    assert _promote(_candidate(), index)["quality_status"] == "reviewed"


# --------------------------------------------------------------------------- #
# rejects preserved with reasons
# --------------------------------------------------------------------------- #
def test_reject_preserves_record_and_reason():
    rec = _candidate()
    rejected = reject_record(rec, reviewer_id="rv-9", reason="mistranslation: negation lost",
                             timestamp="2026-08-30T12:00:00Z")
    assert rejected["quality_status"] == "rejected"
    assert rejected["source_text_raw"] == rec["source_text_raw"]
    assert json.loads(rejected["notes"])["review"]["reject_reason"] == "mistranslation: negation lost"


def test_reject_requires_a_reason():
    with pytest.raises(Exception):
        reject_record(_candidate(), reviewer_id="rv-9", reason="  ",
                      timestamp="2026-08-30T12:00:00Z")


# --------------------------------------------------------------------------- #
# CLI: end-to-end flow, dry-run, resumability
# --------------------------------------------------------------------------- #
class _Answers:
    def __init__(self, answers):
        self.answers = list(answers)

    def __call__(self, prompt=""):
        if not self.answers:
            raise EOFError
        return self.answers.pop(0)


def _args(tmp_path, benchmark_dir, staging, **kw):
    ns = review_cli.build_parser().parse_args(
        ["--reviewer-id", kw.pop("reviewer_id", "rv-9")]
    )
    ns.input = staging
    ns.gold_out = tmp_path / "gold" / "corpus.jsonl"
    ns.rejected_out = tmp_path / "staging" / "rejected.jsonl"
    ns.schema = _ROOT / "configs" / "corpus.schema.json"
    ns.challenge_pool = benchmark_dir / "challenge_pool.jsonl"
    ns.indicgenbench_dir = benchmark_dir / "indicgenbench"
    ns.dry_run = kw.pop("dry_run", False)
    ns.limit = kw.pop("limit", None)
    ns.direction = kw.pop("direction", None)
    for k, v in kw.items():
        setattr(ns, k, v)
    return ns


def _write_staging(tmp_path, records):
    p = tmp_path / "staging" / "annotations.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")
    return p


def test_cli_accept_edit_reject_and_dry_run(tmp_path, benchmark_dir):
    staging = _write_staging(tmp_path, [
        _candidate("annot-A", translator_id="tr-1"),
        _candidate("annot-B", translator_id="tr-2"),
        _candidate("annot-C", translator_id="tr-3"),
    ])

    # dry run: decisions made, nothing written
    dry = _args(tmp_path, benchmark_dir, staging, dry_run=True)
    review_cli.run(dry, input_fn=_Answers(
        ["a", "5", "5", "none", "s", "r", "addition"]), print_fn=lambda *a: None)
    assert not dry.gold_out.exists() and not dry.rejected_out.exists()

    # real run: accept A, edit B, reject C
    real = _args(tmp_path, benchmark_dir, staging)
    answers = _Answers([
        "a", "5", "5", "none",                       # A: accept
        "e", "यू छोरु भारी नटखट च।", "4", "4", "none",  # B: edit + accept
        "r", "addition: extra clause",               # C: reject
    ])
    review_cli.run(real, input_fn=answers, print_fn=lambda *a: None)

    gold = list(read_jsonl(real.gold_out))
    rej = list(read_jsonl(real.rejected_out))
    assert {r["pair_id"] for r in gold} == {"annot-A", "annot-B"}
    assert all(r["quality_status"] == "reviewed" for r in gold)
    assert all(schema_errors(r, SCHEMA) == [] for r in gold)
    from garhwali_mt.review import content_hash
    b = next(r for r in gold if r["pair_id"] == "annot-B")
    assert b["target_text_raw"] == "यू छोरु भारी नटखट च।"
    assert b["content_hash"] == content_hash(b["source_text_norm"], b["target_text_norm"])
    assert [r["pair_id"] for r in rej] == ["annot-C"]
    assert json.loads(rej[0]["notes"])["review"]["reject_reason"] == "addition: extra clause"


def test_cli_is_resumable_no_double_presentation(tmp_path, benchmark_dir):
    staging = _write_staging(tmp_path, [
        _candidate("annot-A", translator_id="tr-1"),
        _candidate("annot-B", translator_id="tr-2"),
    ])
    first = _args(tmp_path, benchmark_dir, staging)
    review_cli.run(first, input_fn=_Answers(["a", "5", "5", "none", "q"]), print_fn=lambda *a: None)
    assert [r["pair_id"] for r in read_jsonl(first.gold_out)] == ["annot-A"]

    presented = []
    second = _args(tmp_path, benchmark_dir, staging)
    review_cli.run(
        second,
        input_fn=_Answers(["s"]),
        print_fn=lambda *a: presented.append(a[0] if a else ""),
    )
    # only annot-B should have been presented (annot-A was already accepted)
    action_lines = [p for p in presented if isinstance(p, str) and "record(s) to review" in p]
    assert action_lines and "1 record(s) to review" in action_lines[0]

    from garhwali_mt.review import load_candidates, processed_pair_ids
    done = processed_pair_ids(second.gold_out, second.rejected_out)
    todo = load_candidates(staging, exclude_ids=done)
    assert [r["pair_id"] for r in todo] == ["annot-B"]


def test_cli_direction_filter_and_limit(tmp_path, benchmark_dir):
    staging = _write_staging(tmp_path, [
        _candidate("annot-A", direction="hi-gbm", translator_id="tr-1"),
        _candidate("annot-B", direction="gbm-hi", translator_id="tr-2",
                   source="यू छोरु भौत नटखट च।", target="यह लड़का बहुत शरारती है।"),
    ])
    ns = _args(tmp_path, benchmark_dir, staging, direction="gbm-hi")
    review_cli.run(ns, input_fn=_Answers(["a", "5", "5", "none"]), print_fn=lambda *a: None)
    gold = list(read_jsonl(ns.gold_out))
    assert [r["pair_id"] for r in gold] == ["annot-B"]
