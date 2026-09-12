#!/usr/bin/env python3
"""Validate and synchronize version-isolated Garhwali MT data to local MongoDB."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
URI = os.environ.get("GARHWALI_MONGODB_URI") or os.environ.get("MONGO_URI") or "mongodb://localhost:27017"

RELEASES = {
    "v1": {
        "database": "garhwali_mt_v1",
        "tier": "experimental",
        "files": [ROOT / f"data/curated/v1/splits/{split}.jsonl" for split in ("train", "validation", "test")],
    },
    "v2": {
        "database": "garhwali_mt_v2",
        "tier": "silver",
        "files": [ROOT / f"data/curated/v2/splits/{split}.jsonl" for split in ("train", "validation", "test")],
    },
    "v3": {
        "database": "garhwali_mt_v3",
        "tier": "candidate_silver",
        "files": [ROOT / f"data/curated/v3/{split}.jsonl" for split in ("train", "validation", "test")],
    },
    "v4": {
        "database": "garhwali_mt_v4",
        "tier": "candidate_silver",
        "files": [ROOT / f"data/curated/v4/{split}.jsonl" for split in ("train", "validation", "test")],
    },
    "v4.1": {
        "database": "garhwali_mt_v4_1",
        "tier": "claimed_gold_requires_independent_verification",
        "files": [ROOT / f"data/curated/gold/{split}.jsonl" for split in ("train", "validation", "test")],
    },
}

RESOURCE_COLLECTIONS = {
    "grammar_rules": [ROOT / "resources/grammar/grammar_rules_expanded_conservative.jsonl", ROOT / "resources/grammar/raw_supplied_grammar_rules.jsonl"],
    "morphology": [ROOT / "resources/grammar/morphology_paradigms.jsonl"],
    "templates": [ROOT / "resources/grammar/controlled_generation_templates.jsonl"],
    "lexicon": [ROOT / "resources/lexicon/lexicon_core_117.jsonl", ROOT / "resources/lexicon/lexicon_master_expanded.jsonl", ROOT / "resources/lexicon/sensory_and_sound_lexicon.jsonl"],
    "dialect_variants": [ROOT / "resources/lexicon/dialect_variants.jsonl"],
    "lexical_relations": [ROOT / "resources/lexicon/lexical_relations_source_backed.jsonl"],
    "matrices": [
        ROOT / "resources/matrices/garhwali_case_pronoun_matrix.json",
        ROOT / "resources/matrices/garhwali_numerals_counting_matrix.json",
        ROOT / "resources/matrices/garhwali_prohibitive_and_negation_matrix.json",
        ROOT / "resources/matrices/garhwali_verbal_aspect_matrix.json",
    ],
    "reference_pairs": [ROOT / "resources/matrices/sentence_pairs_reference_enriched.jsonl", ROOT / "resources/matrices/srinagariya_disambiguation_pairs.jsonl"],
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def jsonl(path: Path) -> Iterable[tuple[int, dict[str, Any]]]:
    with path.open(encoding="utf-8-sig") as stream:
        for line_no, line in enumerate(stream, 1):
            if line.strip():
                value = json.loads(line)
                if not isinstance(value, dict):
                    raise ValueError(f"{path}:{line_no}: expected a JSON object")
                yield line_no, value


def corpus_documents(release_id: str, spec: dict[str, Any], imported_at: str) -> list[dict[str, Any]]:
    documents: list[dict[str, Any]] = []
    seen: set[str] = set()
    for path in spec["files"]:
        if not path.is_file():
            raise FileNotFoundError(path)
        expected_split = path.stem
        file_hash = sha256(path)
        for line_no, row in jsonl(path):
            pair_id = row.get("pair_id")
            if not isinstance(pair_id, str) or not pair_id.strip():
                raise ValueError(f"{path}:{line_no}: missing pair_id")
            if row.get("split") not in (None, expected_split):
                raise ValueError(f"{path}:{line_no}: split {row.get('split')!r} != {expected_split!r}")
            row["split"] = expected_split
            stable_id = f"{release_id}:{pair_id}"
            if stable_id in seen:
                raise ValueError(f"duplicate ID across release splits: {stable_id}")
            seen.add(stable_id)
            row["_id"] = stable_id
            row["_dataset"] = {
                "release_id": release_id,
                "quality_tier": spec["tier"],
                "source_file": str(path.relative_to(ROOT)),
                "source_sha256": file_hash,
                "source_line": line_no,
                "imported_at": imported_at,
            }
            documents.append(row)
    return documents


def resource_documents(collection: str, paths: list[Path], imported_at: str) -> list[dict[str, Any]]:
    documents: list[dict[str, Any]] = []
    seen: set[str] = set()
    for path in paths:
        file_hash = sha256(path)
        rows = [(1, json.loads(path.read_text(encoding="utf-8-sig")))] if path.suffix == ".json" else jsonl(path)
        for line_no, row in rows:
            if not isinstance(row, dict):
                raise ValueError(f"{path}: expected a JSON object")
            native_id = str(row.get("id") or row.get("pair_id") or line_no)
            stable_id = f"{path.stem}:{native_id}"
            if stable_id in seen:
                raise ValueError(f"duplicate resource ID in {collection}: {stable_id}")
            seen.add(stable_id)
            row["_id"] = stable_id
            row["_resource"] = {
                "collection": collection,
                "source_file": str(path.relative_to(ROOT)),
                "source_sha256": file_hash,
                "source_line": line_no,
                "imported_at": imported_at,
            }
            documents.append(row)
    return documents


def run(command: list[str], *, stdin: str | None = None) -> str:
    result = subprocess.run(command, input=stdin, text=True, capture_output=True)
    if result.returncode:
        raise RuntimeError(f"command failed ({result.returncode}): {' '.join(command)}\n{result.stderr}")
    return result.stdout.strip()


def mongo_eval(javascript: str) -> str:
    return run(["mongosh", "--quiet", URI, "--eval", javascript])


def replace_collection(database: str, collection: str, documents: list[dict[str, Any]]) -> None:
    staging = f"__import_{collection}"
    mongo_eval(f'db.getSiblingDB({json.dumps(database)}).getCollection({json.dumps(staging)}).drop()')
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".jsonl") as output:
        for document in documents:
            output.write(json.dumps(document, ensure_ascii=False, separators=(",", ":")) + "\n")
        output.flush()
        run(["mongoimport", "--uri", URI, "--db", database, "--collection", staging, "--file", output.name])
    js = f"""
const d=db.getSiblingDB({json.dumps(database)});
const c=d.getCollection({json.dumps(staging)});
c.createIndex({{'_dataset.release_id':1,split:1,direction:1}});
c.createIndex({{pair_id:1}},{{unique:true,sparse:true}});
c.createIndex({{source_id:1,source_document_id:1}});
c.createIndex({{quality_status:1,'_dataset.quality_tier':1}});
c.createIndex({{domain:1,dialect:1}});
c.renameCollection({json.dumps(collection)},true);
"""
    mongo_eval(js)


def replace_resources(collection: str, documents: list[dict[str, Any]]) -> None:
    replace_collection("garhwali_mt_linguistics", collection, documents)


def source_registry(imported_at: str) -> list[dict[str, Any]]:
    path = ROOT / "data/manifests/source_registry.csv"
    result = []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            row["_id"] = row["source_id"]
            row["_catalog"] = {"source_file": str(path.relative_to(ROOT)), "source_sha256": sha256(path), "imported_at": imported_at}
            result.append(row)
    return result


def catalog_document(release_id: str, spec: dict[str, Any], count: int, imported_at: str) -> dict[str, Any]:
    return {
        "_id": release_id,
        "release_id": release_id,
        "database": spec["database"],
        "collection": "sentence_pairs",
        "quality_tier": spec["tier"],
        "document_count": count,
        "source_files": [{"path": str(path.relative_to(ROOT)), "sha256": sha256(path)} for path in spec["files"]],
        "imported_at": imported_at,
        "authoritative_store": "versioned_files",
    }


def verify(expected: dict[str, int] | None = None) -> None:
    checks = {release: spec["database"] for release, spec in RELEASES.items()}
    payload = json.dumps(checks)
    expected_payload = json.dumps(expected or {})
    js = f"""
const checks={payload}; const expected={expected_payload}; const out={{}};
for (const [release,name] of Object.entries(checks)) {{
  const d=db.getSiblingDB(name), c=d.sentence_pairs;
  out[release]={{count:c.countDocuments({{}}),wrong_release:c.countDocuments({{'_dataset.release_id':{{$ne:release}}}}),indexes:c.getIndexes().length}};
  if (expected[release] !== undefined && out[release].count !== expected[release]) throw new Error(`count mismatch ${{release}}`);
  if (out[release].wrong_release) throw new Error(`release contamination ${{release}}`);
}}
print(JSON.stringify(out));
"""
    print(mongo_eval(js))


def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--dry-run", action="store_true", help="validate and count; do not write")
    mode.add_argument("--apply", action="store_true", help="replace managed collections from canonical files")
    mode.add_argument("--verify", action="store_true", help="check current MongoDB release isolation")
    args = parser.parse_args()
    if args.verify:
        verify()
        return 0

    imported_at = datetime.now(timezone.utc).isoformat()
    corpora = {release: corpus_documents(release, spec, imported_at) for release, spec in RELEASES.items()}
    resources = {name: resource_documents(name, paths, imported_at) for name, paths in RESOURCE_COLLECTIONS.items()}
    print(json.dumps({"corpora": {k: len(v) for k, v in corpora.items()}, "resources": {k: len(v) for k, v in resources.items()}}, indent=2))
    if args.dry_run:
        return 0

    mongo_eval('db.getSiblingDB("admin").runCommand({ping:1})')
    for release, documents in corpora.items():
        replace_collection(RELEASES[release]["database"], "sentence_pairs", documents)
        metadata = [catalog_document(release, RELEASES[release], len(documents), imported_at)]
        replace_collection(RELEASES[release]["database"], "release_metadata", metadata)
    for name, documents in resources.items():
        replace_resources(name, documents)
    release_catalog = [catalog_document(release, RELEASES[release], len(documents), imported_at) for release, documents in corpora.items()]
    replace_collection("garhwali_mt_catalog", "dataset_releases", release_catalog)
    replace_collection("garhwali_mt_catalog", "source_registry", source_registry(imported_at))
    import_run = {
        "_id": imported_at,
        "imported_at": imported_at,
        "release_counts": {release: len(documents) for release, documents in corpora.items()},
        "resource_counts": {name: len(documents) for name, documents in resources.items()},
        "result": "completed",
    }
    mongo_eval(f'db.getSiblingDB("garhwali_mt_catalog").import_runs.insertOne({json.dumps(import_run)})')
    verify({release: len(documents) for release, documents in corpora.items()})
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (FileNotFoundError, ValueError, json.JSONDecodeError, RuntimeError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
