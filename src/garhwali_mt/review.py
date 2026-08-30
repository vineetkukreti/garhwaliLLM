"""Reviewer-side promotion logic: candidate annotations -> gold corpus.

This module is deliberately separate from ``app/annotate.py`` (the writer side)
and from the existing ``src/garhwali_mt`` modules, which must not be modified.
It centralises the project's non-negotiable integrity rules so they are enforced
structurally rather than by convention:

* a record is never promoted when ``reviewer_id == translator_id``
  (:class:`SameReviewerError`);
* a record is never promoted when its normalized source or target text collides
  with the benchmark (challenge pool or IndicGenBench) (:class:`BenchmarkLeakError`);
* dialect / region labels are copied verbatim and never normalized;
* ``*_norm`` fields and ``content_hash`` are recomputed after every edit;
* promoted records are validated against ``configs/corpus.schema.json`` before
  they may be written.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Iterable

from .io import read_jsonl, sha256_text
from .normalization import normalize_text

try:  # jsonschema is a hard dependency of the project, but degrade gracefully.
    from jsonschema import Draft202012Validator
except ImportError:  # pragma: no cover
    Draft202012Validator = None


# --------------------------------------------------------------------------- #
# Errors
# --------------------------------------------------------------------------- #
class ReviewError(Exception):
    """Base class for all refusals to promote a record."""


class SameReviewerError(ReviewError):
    """Raised when the reviewer is the same person as the translator."""


class BenchmarkLeakError(ReviewError):
    """Raised when a record's text collides with the frozen benchmark."""


class SchemaValidationError(ReviewError):
    """Raised when a promoted record does not satisfy the corpus schema."""


# --------------------------------------------------------------------------- #
# content hashing / normalization  (formula matches app/annotate.py)
# --------------------------------------------------------------------------- #
def content_hash(source_norm: str, target_norm: str) -> str:
    return sha256_text(source_norm + "\n" + target_norm)


def recompute_derived(record: dict) -> dict:
    """Recompute ``*_norm`` and ``content_hash`` from the raw text in place.

    Dialect / region / domain / register labels are never touched here.
    """

    record["source_text_norm"] = normalize_text(record.get("source_text_raw", ""))
    record["target_text_norm"] = normalize_text(record.get("target_text_raw", ""))
    record["content_hash"] = content_hash(
        record["source_text_norm"], record["target_text_norm"]
    )
    return record


# --------------------------------------------------------------------------- #
# benchmark leak detection
# --------------------------------------------------------------------------- #
_LOOSE_RE = re.compile(r"[\s।॥.,!?;:\"'()\[\]{}\-—–_/\\]+")


def _loose_key(text: str) -> str:
    """Punctuation- and whitespace-insensitive key for near-duplicate matching."""

    return _LOOSE_RE.sub("", normalize_text(text or "")).casefold()


class BenchmarkIndex:
    """Set of every text the benchmark reserves; membership is O(1)."""

    def __init__(self) -> None:
        self.exact: set[str] = set()
        self.loose: set[str] = set()

    def add(self, text: str | None) -> None:
        if not text or not str(text).strip():
            return
        self.exact.add(normalize_text(str(text)))
        self.loose.add(_loose_key(str(text)))

    def __len__(self) -> int:  # pragma: no cover - convenience
        return len(self.exact)

    def hits(self, text: str | None) -> bool:
        if not text or not str(text).strip():
            return False
        return normalize_text(str(text)) in self.exact or _loose_key(str(text)) in self.loose


_BENCHMARK_TEXT_FIELDS = (
    "text_hi",
    "text_gbm",
    "source_text_raw",
    "source_text_norm",
    "target_text_raw",
    "target_text_norm",
)


def build_benchmark_index(
    challenge_pool: str | Path,
    indicgenbench_dir: str | Path | None = None,
    extra_files: Iterable[str | Path] = (),
) -> BenchmarkIndex:
    """Index the challenge pool + every IndicGenBench file so leaks are blocked."""

    index = BenchmarkIndex()
    files: list[Path] = []

    cp = Path(challenge_pool)
    if cp.exists():
        files.append(cp)
    if indicgenbench_dir is not None:
        d = Path(indicgenbench_dir)
        if d.is_dir():
            files.extend(sorted(d.glob("*.jsonl")))
    files.extend(Path(p) for p in extra_files)

    for path in files:
        if not path.exists():
            continue
        for row in read_jsonl(path):
            for field in _BENCHMARK_TEXT_FIELDS:
                if field in row:
                    index.add(row.get(field))
    return index


def benchmark_leak_fields(record: dict, index: BenchmarkIndex) -> list[str]:
    """Return the record fields whose text collides with the benchmark."""

    leaked = []
    for field in ("source_text_norm", "target_text_norm", "source_text_raw", "target_text_raw"):
        if index.hits(record.get(field)):
            leaked.append(field)
    return sorted(set(leaked))


# --------------------------------------------------------------------------- #
# notes helpers (app stores a JSON string in `notes`)
# --------------------------------------------------------------------------- #
def load_notes(record: dict) -> dict:
    raw = record.get("notes")
    if not raw:
        return {}
    if isinstance(raw, dict):
        return dict(raw)
    try:
        parsed = json.loads(raw)
        return parsed if isinstance(parsed, dict) else {"_original_notes": raw}
    except (ValueError, TypeError):
        return {"_original_notes": raw}


def dump_notes(data: dict) -> str:
    return json.dumps(data, ensure_ascii=False, sort_keys=True)


# --------------------------------------------------------------------------- #
# schema validation
# --------------------------------------------------------------------------- #
def load_schema(schema_path: str | Path) -> dict:
    return json.loads(Path(schema_path).read_text(encoding="utf-8"))


def schema_errors(record: dict, schema: dict) -> list[str]:
    if Draft202012Validator is not None:
        return [e.message for e in Draft202012Validator(schema).iter_errors(record)]
    errors = [
        f"missing required property: {key}"
        for key in schema.get("required", [])
        if key not in record
    ]
    for key, definition in schema.get("properties", {}).items():
        if key in record and "enum" in definition and record[key] not in definition["enum"]:
            errors.append(f"{key} is not one of {definition['enum']}")
    return errors


# --------------------------------------------------------------------------- #
# promotion / rejection
# --------------------------------------------------------------------------- #
def apply_edit(record: dict, new_target_raw: str) -> dict:
    """Correct the target text, preserving the original as provenance.

    Recomputes ``target_text_norm`` and ``content_hash``. The source side and all
    dialect/region labels are left untouched.
    """

    record = dict(record)
    if not new_target_raw or not new_target_raw.strip():
        raise ReviewError("edited target text may not be empty")

    notes = load_notes(record)
    if "reviewer_edit" not in notes:
        notes["original_target_text_raw"] = record.get("target_text_raw")
        notes["original_target_text_norm"] = record.get("target_text_norm")
        notes["original_content_hash"] = record.get("content_hash")
    notes["reviewer_edit"] = True
    record["notes"] = dump_notes(notes)

    record["target_text_raw"] = new_target_raw
    recompute_derived(record)
    return record


def promote_record(
    record: dict,
    *,
    reviewer_id: str,
    benchmark_index: BenchmarkIndex,
    schema: dict,
    adequacy: int,
    fluency: int,
    pii_status: str = "none",
    orthography_status: str | None = None,
    timestamp: str,
    action: str = "accept",
) -> dict:
    """Return a schema-valid ``reviewed`` record, or raise a :class:`ReviewError`.

    Enforces, structurally and in this order:
      1. reviewer != translator
      2. no benchmark leak
      3. schema conformance of the finished record
    """

    reviewer_id = (reviewer_id or "").strip()
    if not reviewer_id:
        raise ReviewError("reviewer_id is required")

    translator_id = record.get("translator_id")
    if translator_id is not None and reviewer_id == translator_id:
        raise SameReviewerError(
            f"reviewer '{reviewer_id}' is also the translator of {record.get('pair_id')}; "
            "an independent reviewer is required (annotation handbook §2)"
        )

    if adequacy < 4 or fluency < 4:
        raise ReviewError(
            "gold acceptance requires adequacy >= 4 and fluency >= 4 "
            f"(got adequacy={adequacy}, fluency={fluency}); reject instead"
        )

    promoted = dict(record)
    promoted = recompute_derived(promoted)  # defensive: never trust upstream norms

    leaked = benchmark_leak_fields(promoted, benchmark_index)
    if leaked:
        raise BenchmarkLeakError(
            f"{record.get('pair_id')} collides with the frozen benchmark on {leaked}; "
            "promoting it would silently invalidate every evaluation result"
        )

    promoted["quality_status"] = "reviewed"
    promoted["reviewer_id"] = reviewer_id
    promoted["adequacy"] = int(adequacy)
    promoted["fluency"] = int(fluency)
    if pii_status:
        promoted["pii_status"] = pii_status
    if orthography_status:
        promoted["orthography_status"] = orthography_status
    # Group all variants of one seed/prompt into a single split (leakage control).
    promoted["split_group"] = record.get("source_id") or record.get("split_group")
    promoted["updated_at"] = timestamp

    notes = load_notes(promoted)
    notes["review"] = {
        "reviewer_id": reviewer_id,
        "reviewed_at": timestamp,
        "action": action,
    }
    notes["review_required"] = False
    promoted["notes"] = dump_notes(notes)

    errors = schema_errors(promoted, schema)
    if errors:
        raise SchemaValidationError(
            f"{record.get('pair_id')} would not validate against the corpus schema: {errors}"
        )
    return promoted


def reject_record(
    record: dict,
    *,
    reviewer_id: str,
    reason: str,
    timestamp: str,
) -> dict:
    """Return a ``rejected`` record carrying the reason. Never deletes anything."""

    reason = (reason or "").strip()
    if not reason:
        raise ReviewError("a rejection reason is required")

    rejected = dict(record)
    rejected["quality_status"] = "rejected"
    rejected["reviewer_id"] = (reviewer_id or "").strip() or None
    rejected["updated_at"] = timestamp

    notes = load_notes(rejected)
    notes["review"] = {
        "reviewer_id": rejected["reviewer_id"],
        "reviewed_at": timestamp,
        "action": "reject",
        "reject_reason": reason,
    }
    notes["review_required"] = False
    rejected["notes"] = dump_notes(notes)
    return rejected


# --------------------------------------------------------------------------- #
# resumability
# --------------------------------------------------------------------------- #
def processed_pair_ids(*paths: str | Path) -> set[str]:
    """pair_ids already accepted or rejected in any of the given output files."""

    seen: set[str] = set()
    for path in paths:
        p = Path(path)
        if not p.exists():
            continue
        for row in read_jsonl(p):
            pid = row.get("pair_id")
            if pid:
                seen.add(pid)
    return seen


def load_candidates(
    path: str | Path,
    *,
    direction: str | None = None,
    exclude_ids: set[str] | None = None,
) -> list[dict]:
    """Candidate records awaiting review, filtered and de-duplicated."""

    exclude_ids = exclude_ids or set()
    out: list[dict] = []
    p = Path(path)
    if not p.exists():
        return out
    for row in read_jsonl(p):
        if row.get("quality_status") != "candidate":
            continue
        if direction and row.get("direction") != direction:
            continue
        if row.get("pair_id") in exclude_ids:
            continue
        out.append(row)
    return out


def append_jsonl(path: str | Path, record: dict) -> None:
    """Append one record as a sorted-key JSON line (matches repo convention)."""

    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
