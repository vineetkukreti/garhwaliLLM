from __future__ import annotations

import csv
import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterator

from .models import CanonicalRecord, ItemState, ReviewItem

DATASET_FIELDS = {
    "source_text": ("source_text_norm", "source_text_raw", "hindi_devanagari", "hi"),
    "target_text": ("target_text_norm", "target_text_raw", "garhwali_devanagari", "gbm"),
}


def _hash(value: Any) -> str:
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True, default=str, separators=(",", ":")).encode()
    return "sha256:" + hashlib.sha256(encoded).hexdigest()


def _first(row: dict[str, Any], choices: tuple[str, ...]) -> str | None:
    return next((str(row[x]) for x in choices if row.get(x) not in (None, "")), None)


def _kind(path: Path) -> tuple[str, str, str | None]:
    parts = path.parts
    if "resources" in parts:
        return "resource", path.parent.name, None
    version = next((p for p in parts if p in {"v1", "v2", "v3", "v4", "gold"}), None)
    return "dataset", "parallel_corpus", version


def _rows(path: Path) -> Iterator[dict[str, Any]]:
    if path.suffix == ".jsonl":
        with path.open(encoding="utf-8") as f:
            for line in f:
                if line.strip(): yield json.loads(line)
    elif path.suffix == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as f:
            yield from csv.DictReader(f)
    elif path.suffix == ".json":
        value = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(value, list): yield from value
        elif isinstance(value, dict): yield value


def iter_records(project_root: Path) -> Iterator[CanonicalRecord]:
    roots = [project_root / "resources", project_root / "data" / "curated"]
    for root in roots:
        if not root.exists(): continue
        for path in sorted(root.rglob("*")):
            if path.suffix not in {".jsonl", ".json", ".csv"} or path.name in {"manifest.json", "split_report.json", "leakage_report.json"}:
                continue
            kind, resource_type, version = _kind(path)
            for index, row in enumerate(_rows(path), start=1):
                if not isinstance(row, dict): continue
                rel = str(path.relative_to(project_root))
                record_id = str(row.get("pair_id") or row.get("id") or index)
                stable_id = _hash({"path": rel, "record_id": record_id})
                original_claims = {key: row[key] for key in ("human_verified", "training_ready_gold", "quality_status", "review_status", "reviewer_id", "adjudicator_id", "adequacy", "fluency") if key in row}
                # Claims in the delivered V4/gold files are retained as historical claims only.
                unverified = version in {"v4", "gold"}
                source_text = _first(row, DATASET_FIELDS["source_text"])
                target_text = _first(row, DATASET_FIELDS["target_text"])
                excluded = "benchmark" in rel or bool(row.get("exclude_from_review", False))
                yield CanonicalRecord(
                    stable_id=stable_id, content_hash=_hash(row), source_path=rel, source_kind=kind,
                    resource_type=resource_type, source_version=version, source_record_id=record_id,
                    source_text=source_text, target_text=target_text,
                    source_lang=row.get("source_lang") or ("hi" if source_text else None),
                    target_lang=row.get("target_lang") or ("gbm" if target_text else None),
                    direction=row.get("direction"), split=row.get("split"), excluded_from_training=excluded,
                    operational_status="imported_unverified" if unverified else "imported_unverified",
                    originalClaims=original_claims, payload=row,
                )


@dataclass
class ImportReport:
    scanned: int = 0
    create: int = 0
    unchanged: int = 0
    changed: int = 0
    excluded: int = 0

    def as_dict(self) -> dict[str, int]: return self.__dict__.copy()


def _process_batch(repo: Any, records: list[CanonicalRecord], report: ImportReport, commit: bool) -> None:
    keys = [record.stable_id for record in records]
    prior_hashes = repo.content_hashes("source_records", keys)
    writes: list[dict[str, Any]] = []
    new_ids: set[str] = set()
    changed_ids: set[str] = set()
    for record in records:
        prior_hash = prior_hashes.get(record.stable_id)
        if prior_hash is None:
            report.create += 1
            new_ids.add(record.stable_id)
        elif prior_hash == record.content_hash:
            report.unchanged += 1
            continue
        else:
            report.changed += 1
            changed_ids.add(record.stable_id)
        if commit:
            writes.append(record.model_dump(mode="json"))
    if commit and writes:
        repo.import_records(writes, new_ids, changed_ids)


def import_project(repo: Any, project_root: Path, commit: bool = False, batch_size: int = 1000) -> ImportReport:
    report = ImportReport()
    batch: list[CanonicalRecord] = []
    for record in iter_records(project_root):
        report.scanned += 1
        if record.excluded_from_training: report.excluded += 1
        batch.append(record)
        if len(batch) >= batch_size:
            _process_batch(repo, batch, report, commit)
            batch.clear()
    if batch:
        _process_batch(repo, batch, report, commit)
    return report
