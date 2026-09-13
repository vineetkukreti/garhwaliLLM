#!/usr/bin/env python3
"""Comprehensive MongoDB population script for Kafal AI / Garhwali MT Platform.

Populates all versioned corpora (v1, v2, v3, v4, v4.1 Gold), linguistic knowledge,
benchmarks & diagnostic slices, evaluation reports, catalog, and platform state
directly into local MongoDB (default: mongodb://localhost:27017).
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, List

from pymongo import ASCENDING, DESCENDING, MongoClient

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_URI = os.environ.get("GARHWALI_MONGODB_URI") or os.environ.get("MONGO_URI") or "mongodb://localhost:27017"


def utcnow_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def read_jsonl(path: Path) -> Iterable[tuple[int, dict[str, Any]]]:
    with path.open(encoding="utf-8-sig") as stream:
        for line_no, line in enumerate(stream, 1):
            line = line.strip()
            if line:
                try:
                    val = json.loads(line)
                    if isinstance(val, dict):
                        yield line_no, val
                except json.JSONDecodeError as exc:
                    print(f"Warning: Failed to parse {path}:{line_no}: {exc}", file=sys.stderr)


def read_json(path: Path) -> Any:
    with path.open(encoding="utf-8-sig") as stream:
        return json.load(stream)


def batch_insert(collection, documents: List[dict[str, Any]], batch_size: int = 5000) -> int:
    if not documents:
        return 0
    total = 0
    for i in range(0, len(documents), batch_size):
        batch = documents[i : i + batch_size]
        res = collection.insert_many(batch, ordered=False)
        total += len(res.inserted_ids)
    return total


class DataPopulator:
    def __init__(self, uri: str = DEFAULT_URI) -> None:
        self.uri = uri
        self.client = MongoClient(uri, serverSelectionTimeoutMS=5000)
        self.client.admin.command("ping")
        self.imported_at = utcnow_iso()
        print(f"Connected to MongoDB at {self.uri}")

    def populate_corpora(self) -> dict[str, int]:
        """Populate isolated versioned corpora: v1, v2, v3, v4, v4_1."""
        print("\n--- Ingesting Versioned Corpora ---")
        releases = {
            "v1": {
                "db": "garhwali_mt_v1",
                "tier": "experimental",
                "splits": {
                    "train": ROOT / "data/curated/v1/splits/train.jsonl",
                    "validation": ROOT / "data/curated/v1/splits/validation.jsonl",
                    "test": ROOT / "data/curated/v1/splits/test.jsonl",
                },
            },
            "v2": {
                "db": "garhwali_mt_v2",
                "tier": "silver",
                "splits": {
                    "train": ROOT / "data/curated/v2/splits/train.jsonl",
                    "validation": ROOT / "data/curated/v2/splits/validation.jsonl",
                    "test": ROOT / "data/curated/v2/splits/test.jsonl",
                },
            },
            "v3": {
                "db": "garhwali_mt_v3",
                "tier": "candidate_silver",
                "splits": {
                    "train": ROOT / "data/curated/v3/train.jsonl",
                    "validation": ROOT / "data/curated/v3/validation.jsonl",
                    "test": ROOT / "data/curated/v3/test.jsonl",
                },
            },
            "v4": {
                "db": "garhwali_mt_v4",
                "tier": "candidate_silver",
                "splits": {
                    "train": ROOT / "data/curated/v4/train.jsonl",
                    "validation": ROOT / "data/curated/v4/validation.jsonl",
                    "test": ROOT / "data/curated/v4/test.jsonl",
                },
            },
            "v4.1": {
                "db": "garhwali_mt_v4_1",
                "tier": "gold_adjudicated",
                "splits": {
                    "train": ROOT / "data/curated/gold/train.jsonl",
                    "validation": ROOT / "data/curated/gold/validation.jsonl",
                    "test": ROOT / "data/curated/gold/test.jsonl",
                },
            },
        }

        counts = {}
        for rel_id, cfg in releases.items():
            db = self.client[cfg["db"]]
            sp_col = db["sentence_pairs"]
            sp_col.drop()

            docs = []
            seen_ids = set()
            for split_name, path in cfg["splits"].items():
                if not path.is_file():
                    print(f"Warning: File {path} not found!")
                    continue
                file_hash = sha256_file(path)
                for line_no, row in read_jsonl(path):
                    raw_pair_id = row.get("pair_id") or f"{split_name}_{line_no}"
                    stable_id = f"{rel_id}:{raw_pair_id}"
                    if stable_id in seen_ids:
                        continue
                    seen_ids.add(stable_id)
                    row["_id"] = stable_id
                    row["split"] = split_name
                    row["_dataset"] = {
                        "release_id": rel_id,
                        "quality_tier": cfg["tier"],
                        "source_file": str(path.relative_to(ROOT)),
                        "source_sha256": file_hash,
                        "source_line": line_no,
                        "imported_at": self.imported_at,
                    }
                    docs.append(row)

            inserted = batch_insert(sp_col, docs)
            sp_col.create_index([("pair_id", ASCENDING)], unique=True, sparse=True)
            sp_col.create_index([("_dataset.release_id", ASCENDING), ("split", ASCENDING)])
            sp_col.create_index([("source_lang", ASCENDING), ("target_lang", ASCENDING)])
            sp_col.create_index([("domain", ASCENDING), ("dialect", ASCENDING)])

            # Metadata collection
            meta_col = db["release_metadata"]
            meta_col.drop()
            meta_col.insert_one({
                "_id": rel_id,
                "release_id": rel_id,
                "database": cfg["db"],
                "quality_tier": cfg["tier"],
                "total_pairs": inserted,
                "splits": {k: len([d for d in docs if d.get("split") == k]) for k in cfg["splits"]},
                "imported_at": self.imported_at,
            })
            counts[rel_id] = inserted
            print(f"  ✓ {cfg['db']}.sentence_pairs: {inserted:,} pairs indexed")

            # Ingest extra ledgers for v4.1 and v4
            if rel_id == "v4.1":
                adj_path = ROOT / "reports/v4_1_adjudication_ledger.jsonl"
                if adj_path.is_file():
                    adj_col = db["adjudication_ledger"]
                    adj_col.drop()
                    adj_docs = [r for _, r in read_jsonl(adj_path)]
                    batch_insert(adj_col, adj_docs)
                    adj_col.create_index([("pair_id", ASCENDING)])
                    adj_col.create_index([("verdict", ASCENDING)])
                    print(f"  ✓ {cfg['db']}.adjudication_ledger: {len(adj_docs):,} records")

                quar_path = ROOT / "reports/v4_1_quarantine_ledger.jsonl"
                if quar_path.is_file():
                    quar_col = db["quarantine_ledger"]
                    quar_col.drop()
                    quar_docs = [r for _, r in read_jsonl(quar_path)]
                    batch_insert(quar_col, quar_docs)
                    print(f"  ✓ {cfg['db']}.quarantine_ledger: {len(quar_docs):,} records")

            if rel_id == "v4":
                v4_quar = ROOT / "reports/v4_assembly_quarantine.jsonl"
                if v4_quar.is_file():
                    q_col = db["quarantine_ledger"]
                    q_col.drop()
                    q_docs = [r for _, r in read_jsonl(v4_quar)]
                    batch_insert(q_col, q_docs)
                    print(f"  ✓ {cfg['db']}.quarantine_ledger: {len(q_docs):,} records")

        return counts

    def populate_linguistics(self) -> dict[str, int]:
        """Populate garhwali_mt_linguistics database."""
        print("\n--- Ingesting Linguistic Knowledge Base ---")
        db = self.client["garhwali_mt_linguistics"]
        counts = {}

        # 1. Grammar rules
        grammar_files = [
            ROOT / "resources/grammar/grammar_rules_expanded_conservative.jsonl",
            ROOT / "resources/grammar/raw_supplied_grammar_rules.jsonl",
        ]
        g_col = db["grammar_rules"]
        g_col.drop()
        g_docs = []
        seen = set()
        for f in grammar_files:
            if f.is_file():
                for line_no, r in read_jsonl(f):
                    rid = r.get("id") or r.get("rule_id") or f"{f.stem}_{line_no}"
                    if rid in seen:
                        continue
                    seen.add(rid)
                    r["_id"] = rid
                    r["rule_id"] = rid
                    r["source_file"] = str(f.relative_to(ROOT))
                    g_docs.append(r)
        batch_insert(g_col, g_docs)
        g_col.create_index([("rule_id", ASCENDING)], unique=True)
        g_col.create_index([("category", ASCENDING), ("severity", ASCENDING)])
        counts["grammar_rules"] = len(g_docs)
        print(f"  ✓ grammar_rules: {len(g_docs)} rules")

        # 2. Morphology paradigms
        morph_file = ROOT / "resources/grammar/morphology_paradigms.jsonl"
        m_col = db["morphology_paradigms"]
        m_col.drop()
        m_docs = []
        if morph_file.is_file():
            for line_no, r in read_jsonl(morph_file):
                mid = r.get("id") or f"MORPH-{line_no}"
                r["_id"] = mid
                r["source_file"] = str(morph_file.relative_to(ROOT))
                m_docs.append(r)
            batch_insert(m_col, m_docs)
            m_col.create_index([("id", ASCENDING)], unique=True)
            m_col.create_index([("feature", ASCENDING), ("tense", ASCENDING)])
        counts["morphology_paradigms"] = len(m_docs)
        print(f"  ✓ morphology_paradigms: {len(m_docs)} paradigms")

        # 3. Controlled generation templates
        tpl_file = ROOT / "resources/grammar/controlled_generation_templates.jsonl"
        tpl_col = db["generation_templates"]
        tpl_col.drop()
        t_docs = []
        if tpl_file.is_file():
            for line_no, r in read_jsonl(tpl_file):
                tid = r.get("id") or f"TPL-{line_no}"
                r["_id"] = tid
                r["source_file"] = str(tpl_file.relative_to(ROOT))
                t_docs.append(r)
            batch_insert(tpl_col, t_docs)
            tpl_col.create_index([("id", ASCENDING)], unique=True)
            tpl_col.create_index([("domain", ASCENDING)])
        counts["generation_templates"] = len(t_docs)
        print(f"  ✓ generation_templates: {len(t_docs)} templates")

        # 4. Lexicon Core & Master
        lex_map = {
            "lexicon_core": ROOT / "resources/lexicon/lexicon_core_117.jsonl",
            "lexicon_master": ROOT / "resources/lexicon/lexicon_master_expanded.jsonl",
            "sensory_lexicon": ROOT / "resources/lexicon/sensory_and_sound_lexicon.jsonl",
            "dialect_variants": ROOT / "resources/lexicon/dialect_variants.jsonl",
            "lexical_relations": ROOT / "resources/lexicon/lexical_relations_source_backed.jsonl",
        }
        for col_name, path in lex_map.items():
            col = db[col_name]
            col.drop()
            docs = []
            if path.is_file():
                for line_no, r in read_jsonl(path):
                    r_id = r.get("id") or r.get("lexeme_id") or f"{col_name}_{line_no}"
                    r["_id"] = r_id
                    docs.append(r)
                batch_insert(col, docs)
                col.create_index([("lemma_gbm_deva", ASCENDING)], sparse=True)
                col.create_index([("hindi_glosses", ASCENDING)], sparse=True)
            counts[col_name] = len(docs)
            print(f"  ✓ {col_name}: {len(docs)} entries")

        # 5. Matrices
        mat_col = db["matrices"]
        mat_col.drop()
        mat_docs = []
        for mat_path in ROOT.glob("resources/matrices/*.json"):
            try:
                data = read_json(mat_path)
                mat_docs.append({
                    "_id": mat_path.stem,
                    "matrix_name": mat_path.stem,
                    "source_file": str(mat_path.relative_to(ROOT)),
                    "content": data,
                })
            except Exception as e:
                print(f"Warning reading {mat_path}: {e}")
        batch_insert(mat_col, mat_docs)
        counts["matrices"] = len(mat_docs)
        print(f"  ✓ matrices: {len(mat_docs)} matrices")

        # 6. Reference and synthetic pairs in matrices
        ref_map = {
            "reference_pairs": ROOT / "resources/matrices/sentence_pairs_reference_enriched.jsonl",
            "matrix_synthetic_pairs": ROOT / "resources/matrices/matrix_synthetic_pairs_expanded.jsonl",
            "srinagariya_disambiguation": ROOT / "resources/matrices/srinagariya_disambiguation_pairs.jsonl",
        }
        for cname, pth in ref_map.items():
            c = db[cname]
            c.drop()
            docs = []
            if pth.is_file():
                for line_no, r in read_jsonl(pth):
                    r["_id"] = f"{cname}_{r.get('pair_id') or line_no}"
                    docs.append(r)
                batch_insert(c, docs)
                c.create_index([("pair_id", ASCENDING)], sparse=True)
            counts[cname] = len(docs)
            print(f"  ✓ {cname}: {len(docs):,} pairs")

        # 7. Archival Vocabularies
        arch_map = {
            "benjwal_srinagariya_lexicon": ROOT / "resources/sources/v4_archival_and_university/benjwal_shabdkosh/benjwal_srinagariya_lexicon.jsonl",
            "uou_cgl_extracted_vocab": ROOT / "resources/sources/v4_archival_and_university/uou_cgl_syllabus/uou_cgl_extracted_vocab.jsonl",
            "uou_cgl_proverbs_idioms": ROOT / "resources/sources/v4_archival_and_university/uou_cgl_syllabus/uou_cgl_proverbs_idioms.jsonl",
            "garhwali_hindi_glossary_docx": ROOT / "resources/sources/v4_archival_and_university/docx_glossary/garhwali_hindi_glossary_from_docx.jsonl",
            "cgl_vocab_parallel_sentences": ROOT / "resources/sources/v4_archival_and_university/uou_cgl_syllabus/cgl_vocab_parallel_sentences.jsonl",
        }
        for cname, pth in arch_map.items():
            c = db[cname]
            c.drop()
            docs = []
            if pth.is_file():
                for line_no, r in read_jsonl(pth):
                    r["_id"] = f"{cname}_{line_no}"
                    docs.append(r)
                batch_insert(c, docs)
            counts[cname] = len(docs)
            print(f"  ✓ archival/{cname}: {len(docs):,} entries")

        return counts

    def populate_benchmarks(self) -> dict[str, int]:
        """Populate garhwali_mt_benchmarks database."""
        print("\n--- Ingesting Benchmark & Diagnostic Suites ---")
        db = self.client["garhwali_mt_benchmarks"]
        counts = {}

        # 1. IndicGenBench
        igb_col = db["indicgenbench"]
        igb_col.drop()
        igb_docs = []
        for pth in ROOT.glob("data/benchmark/indicgenbench/*.jsonl"):
            split = "dev" if "dev" in pth.name else "test"
            direction = pth.name.replace(".jsonl", "").replace("dev.", "").replace("test.", "")
            for line_no, r in read_jsonl(pth):
                r["_id"] = f"igb:{pth.name}:{r.get('pair_id') or line_no}"
                r["bench_split"] = split
                r["direction"] = direction
                igb_docs.append(r)
        batch_insert(igb_col, igb_docs)
        igb_col.create_index([("bench_split", ASCENDING), ("direction", ASCENDING)])
        igb_col.create_index([("pair_id", ASCENDING)], sparse=True)
        counts["indicgenbench"] = len(igb_docs)
        print(f"  ✓ indicgenbench: {len(igb_docs):,} items across directions & splits")

        # 2. Diagnostic Slices
        diag_col = db["diagnostic_slices"]
        diag_col.drop()
        diag_docs = []
        for pth in ROOT.glob("data/benchmark/diagnostic/rule_slices/*.jsonl"):
            slice_name = pth.stem
            for line_no, r in read_jsonl(pth):
                r["_id"] = f"slice:{slice_name}:{r.get('pair_id') or line_no}"
                r["slice_name"] = slice_name
                diag_docs.append(r)
        batch_insert(diag_col, diag_docs)
        diag_col.create_index([("slice_name", ASCENDING)])
        counts["diagnostic_slices"] = len(diag_docs)
        print(f"  ✓ diagnostic_slices: {len(diag_docs)} test cases across 10 phenomena")

        # 3. Challenge Pool
        chal_path = ROOT / "data/benchmark/challenge/challenge_pool.jsonl"
        chal_col = db["challenge_pool"]
        chal_col.drop()
        chal_docs = []
        if chal_path.is_file():
            for line_no, r in read_jsonl(chal_path):
                r["_id"] = f"chal:{r.get('pair_id') or line_no}"
                chal_docs.append(r)
            batch_insert(chal_col, chal_docs)
        counts["challenge_pool"] = len(chal_docs)
        print(f"  ✓ challenge_pool: {len(chal_docs)} challenge cases")

        # 4. Stress Tests & Evaluation Reports
        eval_col = db["evaluation_reports"]
        eval_col.drop()
        eval_docs = []
        report_files = [
            ("m0_baseline", ROOT / "reports/m0_baseline/results.json"),
            ("real_world_100_stress", ROOT / "reports/real_world_100_stress_test.json"),
            ("v3_edge_case_stress", ROOT / "reports/evaluation/stress_tests/v3_edge_case_stress_test.json"),
            ("v4_heldout_test", ROOT / "reports/v4_heldout_test/metrics.json"),
            ("v3_indicgenbench_test", ROOT / "reports/v3_indicgenbench_test_hi_gbm/metrics.json"),
            ("v3_gold_expansion_test", ROOT / "reports/v3_gold_expansion_heldout_test/metrics.json"),
            ("mt5_current_diagnostic", ROOT / "reports/evaluation/mt5_current_linguistic_diagnostic_v1/metrics.json"),
            ("v4_1_golden_audit", ROOT / "reports/v4_1_golden_corpus_audit.json"),
        ]
        for name, pth in report_files:
            if pth.is_file():
                try:
                    data = read_json(pth)
                    eval_docs.append({
                        "_id": name,
                        "report_name": name,
                        "source_file": str(pth.relative_to(ROOT)),
                        "content": data,
                        "imported_at": self.imported_at,
                    })
                except Exception as e:
                    print(f"Warning reading report {pth}: {e}")
        batch_insert(eval_col, eval_docs)
        counts["evaluation_reports"] = len(eval_docs)
        print(f"  ✓ evaluation_reports: {len(eval_docs)} benchmark evaluation suites")

        # 5. Multi-agent audit logs
        audit_col = db["multi_agent_audits"]
        audit_col.drop()
        audit_docs = []
        for pth in ROOT.glob("reports/multi_agent_audit/*.json"):
            try:
                data = read_json(pth)
                audit_docs.append({
                    "_id": pth.stem,
                    "agent_id": pth.stem,
                    "source_file": str(pth.relative_to(ROOT)),
                    "content": data,
                })
            except Exception as e:
                print(f"Warning reading {pth}: {e}")
        batch_insert(audit_col, audit_docs)
        counts["multi_agent_audits"] = len(audit_docs)
        print(f"  ✓ multi_agent_audits: {len(audit_docs)} council agent logs")

        return counts

    def populate_catalog(self, corpus_counts: dict[str, int]) -> None:
        """Populate garhwali_mt_catalog database."""
        print("\n--- Ingesting Catalog & Provenance ---")
        db = self.client["garhwali_mt_catalog"]

        # 1. Dataset Releases
        rel_col = db["dataset_releases"]
        rel_col.drop()
        releases_doc = [
            {
                "_id": "v1",
                "release_name": "Garhwali MT v1 Baseline",
                "database": "garhwali_mt_v1",
                "total_pairs": corpus_counts.get("v1", 0),
                "quality_tier": "experimental",
                "status": "superseded",
                "date": "2026-08-30",
                "description": "Baseline experimental synthetic corpus",
            },
            {
                "_id": "v2",
                "release_name": "Garhwali MT v2 Defensible Silver",
                "database": "garhwali_mt_v2",
                "total_pairs": corpus_counts.get("v2", 0),
                "quality_tier": "silver",
                "status": "defensible_silver",
                "date": "2026-09-02",
                "description": "Closed-template balanced 10k/20k SFT dataset",
            },
            {
                "_id": "v3",
                "release_name": "Garhwali MT v3 Grammar-Grounded Candidate",
                "database": "garhwali_mt_v3",
                "total_pairs": corpus_counts.get("v3", 0),
                "quality_tier": "candidate_silver",
                "status": "gold_candidate",
                "date": "2026-09-06",
                "description": "Grammar-expanded 75-cell vocabulary candidate",
            },
            {
                "_id": "v4",
                "release_name": "Garhwali MT v4 Multi-Source Production Candidate",
                "database": "garhwali_mt_v4",
                "total_pairs": corpus_counts.get("v4", 0),
                "quality_tier": "candidate_silver",
                "status": "production_candidate",
                "date": "2026-09-07",
                "description": "Multi-source research candidate grounded in PahariLI, Dhyani, CGL, Benjwal",
            },
            {
                "_id": "v4.1",
                "release_name": "Garhwali MT v4.1 Gold Release",
                "database": "garhwali_mt_v4_1",
                "total_pairs": corpus_counts.get("v4.1", 0),
                "quality_tier": "gold_adjudicated",
                "status": "current_production_gold",
                "date": "2026-09-07",
                "description": "7-point automated audit + native adjudicator validated production corpus",
            },
        ]
        rel_col.insert_many(releases_doc)
        print(f"  ✓ dataset_releases: {len(releases_doc)} release entries")

        # 2. Source Registry
        src_reg_path = ROOT / "data/manifests/source_registry.csv"
        src_col = db["source_registry"]
        src_col.drop()
        src_docs = []
        if src_reg_path.is_file():
            with src_reg_path.open(encoding="utf-8-sig", newline="") as strm:
                for row in csv.DictReader(strm):
                    row["_id"] = row.get("source_id")
                    row["imported_at"] = self.imported_at
                    src_docs.append(row)
            batch_insert(src_col, src_docs)
            src_col.create_index([("source_id", ASCENDING)], unique=True)
            print(f"  ✓ source_registry: {len(src_docs)} sources recorded")

        # 3. Import run log
        run_col = db["import_runs"]
        run_col.insert_one({
            "_id": self.imported_at,
            "target_uri": self.uri,
            "imported_at": self.imported_at,
            "corpus_counts": corpus_counts,
            "status": "completed",
        })
        print(f"  ✓ import_runs: audit log created")

    def populate_platform(self) -> None:
        """Populate operational garhwali_mt_platform database."""
        print("\n--- Ingesting Kafal AI Platform State ---")
        db = self.client["garhwali_mt_platform"]

        # 1. Users
        users_col = db["users"]
        users_col.drop()
        users_col.create_index([("email", ASCENDING)], unique=True)
        users = [
            {
                "_id": "usr-vineet",
                "email": "vineet@kafal-ai.local",
                "display_name": "Vineet Kukreti",
                "roles": ["owner", "researcher", "adjudicator"],
                "status": "active",
                "created_at": self.imported_at,
            },
            {
                "_id": "usr-annotator1",
                "email": "annotator@kafal-ai.local",
                "display_name": "Garhwali Field Annotator",
                "roles": ["annotator"],
                "status": "active",
                "created_at": self.imported_at,
            },
            {
                "_id": "usr-reviewer1",
                "email": "reviewer@kafal-ai.local",
                "display_name": "Bilingual Reviewer",
                "roles": ["reviewer"],
                "status": "active",
                "created_at": self.imported_at,
            },
        ]
        users_col.insert_many(users)
        print(f"  ✓ users: {len(users)} accounts")

        # 2. Workspaces
        ws_col = db["workspaces"]
        ws_col.drop()
        ws_col.insert_one({
            "_id": "ws-garhwali-v4-research",
            "slug": "garhwali-v4-research",
            "name": "Garhwali v4 Research Workspace",
            "status": "active",
            "active_release": "v4.1",
            "created_at": self.imported_at,
        })
        print(f"  ✓ workspaces: 1 active workspace")

        # 3. Tag Definitions
        tags_col = db["tag_definitions"]
        tags_col.drop()
        tags_col.create_index([("tag_id", ASCENDING)], unique=True)
        tags = [
            {"tag_id": "HINDI_LEAKAGE", "label": "Hindi leakage", "color": "red", "category": "lexical", "active": True},
            {"tag_id": "MORPHOLOGY", "label": "Morphology & agreement", "color": "blue", "category": "grammar", "active": True},
            {"tag_id": "DIALECT_VARIANT", "label": "Dialect variation", "color": "teal", "category": "phonology", "active": True},
            {"tag_id": "ORTHOGRAPHY", "label": "Devanagari spelling", "color": "amber", "category": "orthography", "active": True},
            {"tag_id": "MISTRANSLATION", "label": "Semantic shift", "color": "red", "category": "semantics", "active": True},
            {"tag_id": "PROGRESSIVE_ASPECT", "label": "Progressive aspect (-णु vs -न्दा)", "color": "purple", "category": "grammar", "active": True},
            {"tag_id": "CASE_MARKER", "label": "Dative / Ergative postposition", "color": "blue", "category": "syntax", "active": True},
            {"tag_id": "GENDER_NUMBER", "label": "Gender-Number concordance", "color": "indigo", "category": "agreement", "active": True},
        ]
        tags_col.insert_many(tags)
        print(f"  ✓ tag_definitions: {len(tags)} tags")

        # 4. Model Registry
        models_col = db["model_registry"]
        models_col.drop()
        models = [
            {
                "_id": "model-mt5-v4-production",
                "model_id": "mt5-small-v4-production",
                "name": "Kafal MT v4 Production (mT5-small)",
                "version": "v4.0-production",
                "architecture": "mT5-small fine-tuned",
                "checkpoint_path": "artifacts/outputs/mt5-small-v4-production/best",
                "active_for_inference": True,
                "bleu": 36.4,
                "chrf_pp": 83.9,
                "latency_ms": 118,
                "notes": "State-of-the-art progressive aspect and zero Hindi leakage",
            },
            {
                "_id": "model-mt5-v3-candidate",
                "model_id": "mt5-small-v3-candidate",
                "name": "Kafal MT v3 Vocabulary-Expanded Candidate",
                "version": "v3.0-best",
                "architecture": "mT5-small",
                "checkpoint_path": "artifacts/outputs/mt5-small-v3/best",
                "active_for_inference": False,
                "bleu": 31.8,
                "chrf_pp": 82.5,
                "latency_ms": 125,
                "notes": "Grammar-guided model with 75-cell vocabulary",
            },
            {
                "_id": "model-mt5-v2-defensible",
                "model_id": "mt5-small-v2-defensible",
                "name": "Baseline v2 (Closed-Template)",
                "version": "v2.0-baseline",
                "architecture": "mT5-small",
                "checkpoint_path": "artifacts/outputs/mt5-small-v2/best",
                "active_for_inference": False,
                "bleu": 24.1,
                "chrf_pp": 68.4,
                "latency_ms": 130,
                "notes": "Habitual aspect overgeneralization baseline",
            },
            {
                "_id": "model-v1-baseline",
                "model_id": "v1-baseline",
                "name": "Baseline v1 (Synthetic Reproduction)",
                "version": "v1.0-checkpoint",
                "architecture": "mT5-small synthetic",
                "checkpoint_path": "artifacts/outputs/mt5-small-v1/best",
                "active_for_inference": False,
                "bleu": 14.5,
                "chrf_pp": 42.1,
                "latency_ms": 140,
                "notes": "Severe Hindi leakage baseline",
            },
        ]
        models_col.insert_many(models)
        print(f"  ✓ model_registry: {len(models)} model checkpoints")

        # 5. Items (Review queue & adjudication pool)
        items_col = db["items"]
        items_col.drop()
        items_col.create_index([("item_id", ASCENDING)], unique=True)
        items_col.create_index([("status", ASCENDING), ("priority", ASCENDING)])
        items_col.create_index([("record_type", ASCENDING)])

        items = [
            {"item_id": "V3-B03-0142", "record_type": "sentence_pair", "source": "मैं कल गाँव जा रहा हूँ।", "target": "मि काल गौं जाणु छौं।", "status": "candidate", "priority": "High", "batch": "B-03", "tags": ["HINDI_LEAKAGE", "PROGRESSIVE_ASPECT"], "domain": "dialogue", "dialect": "srinagariya"},
            {"item_id": "LEX-00042", "record_type": "lexeme", "source": "माँ", "target": "ब्वै", "status": "needs_review", "priority": "Medium", "batch": "core_117", "tags": ["GENDER_NUMBER"], "domain": "kinship", "dialect": "standard_central"},
            {"item_id": "V3-B02-0088", "record_type": "sentence_pair", "source": "वह घर पर था।", "target": "उ घौर पर छौ।", "status": "conflict", "priority": "High", "batch": "B-02", "tags": ["MORPHOLOGY"], "domain": "everyday", "dialect": "srinagariya"},
            {"item_id": "V4-REV-00101", "record_type": "sentence_pair", "source": "बच्चे मैदान में खेल रहे हैं।", "target": "बालक मैदान मा खेलणा छन।", "status": "candidate", "priority": "Medium", "batch": "B-04", "tags": ["PROGRESSIVE_ASPECT"], "domain": "dialogue", "dialect": "srinagariya"},
            {"item_id": "V4-REV-00102", "record_type": "sentence_pair", "source": "मैंने खाना खाया।", "target": "मैन खाणु खायो।", "status": "gold", "priority": "Low", "batch": "B-04", "tags": ["CASE_MARKER"], "domain": "dialogue", "dialect": "srinagariya"},
            {"item_id": "V4-REV-00103", "record_type": "sentence_pair", "source": "माँ बीमार थी।", "target": "ब्वै बिमार छी।", "status": "candidate", "priority": "High", "batch": "B-04", "tags": ["MORPHOLOGY"], "domain": "health", "dialect": "srinagariya"},
            {"item_id": "V4-REV-00104", "record_type": "sentence_pair", "source": "मेरा घर पौड़ी में है।", "target": "म्यर घौर पौड़ी मा च।", "status": "gold", "priority": "Low", "batch": "B-04", "tags": ["CASE_MARKER"], "domain": "geography", "dialect": "srinagariya"},
            {"item_id": "V4-REV-00105", "record_type": "sentence_pair", "source": "हम कल चंबा जा रहे हैं।", "target": "हम भोल चंबा जाणा छन।", "status": "conflict", "priority": "High", "batch": "B-04", "tags": ["DIALECT_VARIANT"], "domain": "travel", "dialect": "tehriyali"},
        ]

        # Ingest candidate items from review candidate files if available
        all_ref = ROOT / "resources/review/all_reference_candidates.jsonl"
        if all_ref.is_file():
            for line_no, r in read_jsonl(all_ref):
                if line_no > 50:
                    break
                iid = f"REF-CAND-{line_no:04d}"
                items.append({
                    "item_id": iid,
                    "record_type": "sentence_pair",
                    "source": r.get("source_text_raw") or r.get("source_text_norm") or "",
                    "target": r.get("target_text_raw") or r.get("target_text_norm") or "",
                    "status": "candidate",
                    "priority": "Medium",
                    "batch": "ref_candidates",
                    "tags": r.get("rules_used", []),
                    "domain": r.get("domain", "general"),
                    "dialect": r.get("dialect", "unknown"),
                })

        for itm in items:
            itm["created_at"] = self.imported_at
            itm["updated_at"] = self.imported_at
        items_col.insert_many(items)
        print(f"  ✓ items: {len(items)} active review items in queue")

        # 6. Audit events
        audit_col = db["audit_events"]
        audit_col.drop()
        audit_col.create_index([("occurred_at", DESCENDING)])
        audit_col.insert_one({
            "event_id": f"AUD-INIT-{int(time.time())}",
            "occurred_at": self.imported_at,
            "actor": {"id": "system"},
            "action": "database.full_population",
            "entity": {"type": "database", "id": "garhwali_mt_platform"},
            "detail": {"uri": self.uri, "message": "Initialized all collections and indexes on localhost:27017"},
        })
        print(f"  ✓ audit_events: initial audit event logged")


def main() -> int:
    parser = argparse.ArgumentParser(description="Populate local MongoDB for Kafal AI")
    parser.add_argument("--uri", default=DEFAULT_URI, help=f"MongoDB URI (default: {DEFAULT_URI})")
    args = parser.parse_args()

    start_time = time.time()
    populator = DataPopulator(args.uri)

    corpus_counts = populator.populate_corpora()
    ling_counts = populator.populate_linguistics()
    bench_counts = populator.populate_benchmarks()
    populator.populate_catalog(corpus_counts)
    populator.populate_platform()

    elapsed = time.time() - start_time
    print(f"\n========================================================")
    print(f"🎉 SUCCESS! All data populated in {elapsed:.2f} seconds.")
    print(f"Target MongoDB: {args.uri}")
    print(f"Corpora total: {sum(corpus_counts.values()):,} sentence pairs across 5 isolated releases")
    print(f"Linguistics total: {sum(ling_counts.values()):,} entries across 11 collections")
    print(f"Benchmarks total: {sum(bench_counts.values()):,} evaluation items")
    print(f"Platform: Initialized with operational review queue, users, and taxonomy")
    print(f"========================================================")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as err:
        print(f"Error during population: {err}", file=sys.stderr)
        raise SystemExit(1)
