#!/usr/bin/env python3
"""
V4 Master Corpus Assembly, Gate Filtering, Deduplication & Staged Partitioning.

Workflow:
  1. Ingests parallel candidate pairs from all project streams:
     - Grammar Matrices Synthetics (Numerals, Ergatives, Prohibitives, Habitual)
     - Dhyani Quad-lingual Gold Sentences & Dialogues
     - UOU / DOCX Native Glossaries & Scholarly Extractions
     - Screened V3 Gold Expansion & Multi-Domain Pools
  2. Applies the 6 Automated Quality Gates via validate_v4_corpus.py (Quarantine bad pairs).
  3. Deduplicates exact and NFC-normalized pairs.
  4. Groups by template_id / cluster to enforce ZERO TEMPLATE LEAKAGE.
  5. Partitions into Train (80%), Val (10%), Test (10%).
  6. Materializes bidirectional JSONL splits in data/staging/v4_splits/ and v4_preparation/v4_splits/.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

# Ensure import of validation module
sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_v4_corpus import extract_pair_from_record, normalize_devanagari, validate_pair


def compute_pair_hash(src: str, tgt: str) -> str:
    combined = f"{normalize_devanagari(src)}\u241f{normalize_devanagari(tgt)}"
    return hashlib.sha256(combined.encode("utf-8")).hexdigest()


def infer_domain(text: str, current_domain: Optional[str] = None) -> str:
    if current_domain and current_domain not in ("unknown", "", "general"):
        return current_domain
        
    t = text.lower()
    if re.search(r"टका|रुपये|रुपया|दुकान|बजार|खरीद|दुकानदार|भाव|मोल|सस्ता|महंगा|सिक्का|पैसा", t):
        return "market_money"
    if re.search(r"बाखरि|बकरी|गौ|गाय|भैंस|दूध|घास|खेत|डोखरा|हल|किसान|फसल|धान|मंडुवा|गेहूं|बीज", t):
        return "agriculture_livestock"
    if re.search(r"बरखा|बारिश|घाम|धूप|हिंउ|बर्फ|पहाड़|डांडा|हवा|जाड़ा|स्याल|मौसम", t):
        return "weather_mountains"
    if re.search(r"बाट|रास्ता|बस|मोटर|अड्डा|सड़क|सफर|गाड़ी|यात्रा", t):
        return "travel_transport"
    if re.search(r"बौजी|बुबा|भुलि|दिदी|दाजु|भै|भाई|स्याणि|ब्वारी|नौना|नौनी|परिवार|माजी", t):
        return "family"
    if re.search(r"भात|दाल|रोटी|काफली|च्याह|चाय|पाणी|पानी|भोजन|खाना|रसोई|गिलास", t):
        return "kitchen_food"
    if re.search(r"बिमारी|अस्पताल|दवाई|जड़ी-बूटी|दर्द|इलाज|डॉक्टर|वैद्य", t):
        return "health_clinic"
    if re.search(r"स्कूल|किताब|पढ़ाई|कागज|मास्टर|कक्षा|अक्षर", t):
        return "school_education"
    if re.search(r"बद्रीनाथ|केदारनाथ|जात्रा|पांडव|पूजा|मंदिर|त्यौहार|देवता|धार्मिक", t):
        return "festivals_religion"
    return "daily_conversation"


def load_candidate_records(input_paths: List[Path]) -> List[Dict[str, Any]]:
    """Loads records from JSONL and CSV candidate files."""
    records = []
    for p in input_paths:
        if not p.exists():
            print(f"Skipping missing path: {p}")
            continue
            
        print(f"Loading candidates from: {p}")
        if p.suffix == ".csv":
            with p.open(encoding="utf-8-sig", newline="") as f:
                for row in csv.DictReader(f):
                    row["_source_file"] = str(p)
                    records.append(row)
        else:
            with p.open(encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        row = json.loads(line)
                        row["_source_file"] = str(p)
                        records.append(row)
    return records


def assemble_and_stage_corpus(
    input_files: List[Path],
    output_dir: Path,
    alt_output_dir: Optional[Path] = None,
    min_ratio: float = 0.85,
    max_ratio: float = 1.25,
    seed: int = 42,
    quarantine_output: Optional[Path] = None
) -> Dict[str, Any]:
    """
    Main assembly pipeline:
      Ingest -> Quality Gate -> Deduplicate -> Group by Template -> Split -> Export Bidirectional
    """
    random.seed(seed)
    raw_candidates = load_candidate_records(input_files)
    print(f"\nTotal raw candidate rows loaded: {len(raw_candidates):,}")

    unique_pairs: Dict[str, Dict[str, Any]] = {}
    quarantined: List[Dict[str, Any]] = []
    gate_violations = Counter()

    for idx, cand in enumerate(raw_candidates, start=1):
        try:
            src, tgt, s_lang, t_lang = extract_pair_from_record(cand)
        except Exception as e:
            continue

        # Standardize pair orientation to (hindi, garhwali)
        if s_lang == "gbm" and t_lang == "hi":
            hi_text, gbm_text = tgt, src
        else:
            hi_text, gbm_text = src, tgt

        hi_norm = normalize_devanagari(hi_text)
        gbm_norm = normalize_devanagari(gbm_text)

        if not hi_norm or not gbm_norm:
            continue

        # Apply the 6 Automated Quality Gates
        violations = validate_pair(
            source_text=hi_norm,
            target_text=gbm_norm,
            source_lang="hi",
            target_lang="gbm",
            min_ratio=min_ratio,
            max_ratio=max_ratio,
            ratio_mode="either"
        )

        if violations:
            for v in violations:
                gate_violations[v.split(":")[0].strip()] += 1
            quarantined.append({
                "index": idx,
                "hindi": hi_norm,
                "garhwali": gbm_norm,
                "violations": violations,
                "source": cand.get("_source_file", "unknown")
            })
            continue

        pair_hash = compute_pair_hash(hi_norm, gbm_norm)
        if pair_hash in unique_pairs:
            continue

        # Determine template / group key to prevent template overlap
        template_id = (
            cand.get("template_id")
            or cand.get("split_group")
            or cand.get("cell_id")
            or cand.get("rule")
            or f"pair_{pair_hash[:12]}"
        )
        domain = infer_domain(hi_norm, cand.get("domain"))

        unique_pairs[pair_hash] = {
            "pair_hash": pair_hash,
            "hindi_norm": hi_norm,
            "garhwali_norm": gbm_norm,
            "template_id": template_id,
            "domain": domain,
            "source_origin": cand.get("_source_file", "v4_stream"),
            "raw_record": cand
        }

    print(f"Passed Quality Gates: {len(unique_pairs):,} unique pairs")
    print(f"Quarantined Records: {len(quarantined):,}")
    print(f"Gate Violation Breakdown: {dict(gate_violations)}")

    # Write quarantine output if requested
    if quarantine_output:
        quarantine_output.parent.mkdir(parents=True, exist_ok=True)
        with quarantine_output.open("w", encoding="utf-8") as f:
            for q in quarantined:
                f.write(json.dumps(q, ensure_ascii=False) + "\n")
        print(f"Quarantine log saved to: {quarantine_output}")

    # ==========================================================================
    # GROUPING BY TEMPLATE TO ENSURE ZERO TEMPLATE OVERLAP
    # ==========================================================================
    template_groups: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    for pair in unique_pairs.values():
        template_groups[pair["template_id"]].append(pair)

    group_keys = sorted(template_groups.keys())
    random.Random(seed).shuffle(group_keys)

    total_pairs = len(unique_pairs)
    val_target = int(total_pairs * 0.10)
    test_target = int(total_pairs * 0.10)

    val_groups: Set[str] = set()
    test_groups: Set[str] = set()
    train_groups: Set[str] = set()

    current_test_count = 0
    current_val_count = 0

    for g in group_keys:
        g_size = len(template_groups[g])
        if current_test_count + g_size <= test_target:
            test_groups.add(g)
            current_test_count += g_size
        elif current_val_count + g_size <= val_target:
            val_groups.add(g)
            current_val_count += g_size
        else:
            train_groups.add(g)

    # Verification of zero template overlap
    assert len(train_groups & val_groups) == 0, "Error: Template overlap between Train and Val!"
    assert len(train_groups & test_groups) == 0, "Error: Template overlap between Train and Test!"
    assert len(val_groups & test_groups) == 0, "Error: Template overlap between Val and Test!"

    split_pairs: Dict[str, List[Dict[str, Any]]] = {
        "train": [],
        "validation": [],
        "test": []
    }

    for g, pairs in template_groups.items():
        if g in test_groups:
            split_pairs["test"].extend(pairs)
        elif g in val_groups:
            split_pairs["validation"].extend(pairs)
        else:
            split_pairs["train"].extend(pairs)

    print("\nPair Distribution:")
    for s_name, pairs in split_pairs.items():
        print(f"  {s_name.upper():12s}: {len(pairs):,} pairs ({len(pairs)/total_pairs*100:.2f}%)")

    # ==========================================================================
    # EXPAND BIDIRECTIONAL RECORDS (HI->GBM and GBM->HI)
    # ==========================================================================
    output_dir.mkdir(parents=True, exist_ok=True)
    if alt_output_dir:
        alt_output_dir.mkdir(parents=True, exist_ok=True)

    split_records_count = {}
    for s_name, pairs in split_pairs.items():
        records_to_write = []
        for p in pairs:
            hi = p["hindi_norm"]
            gbm = p["garhwali_norm"]
            t_id = p["template_id"]
            dom = p["domain"]
            h = p["pair_hash"]

            # Row 1: hi-gbm
            row_hi_gbm = {
                "pair_id": f"v4-{h[:12]}-hi-gbm",
                "direction": "hi-gbm",
                "source_lang": "hi",
                "target_lang": "gbm",
                "source_script": "Deva",
                "target_script": "Deva",
                "source_text_norm": hi,
                "source_text_raw": hi,
                "target_text_norm": gbm,
                "target_text_raw": gbm,
                "domain": dom,
                "split": s_name,
                "split_group": t_id,
                "template_id": t_id,
                "quality_status": "candidate",
                "provenance_type": "v4_master_screened"
            }
            # Row 2: gbm-hi
            row_gbm_hi = {
                "pair_id": f"v4-{h[:12]}-gbm-hi",
                "direction": "gbm-hi",
                "source_lang": "gbm",
                "target_lang": "hi",
                "source_script": "Deva",
                "target_script": "Deva",
                "source_text_norm": gbm,
                "source_text_raw": gbm,
                "target_text_norm": hi,
                "target_text_raw": hi,
                "domain": dom,
                "split": s_name,
                "split_group": t_id,
                "template_id": t_id,
                "quality_status": "candidate",
                "provenance_type": "v4_master_screened"
            }
            records_to_write.extend([row_hi_gbm, row_gbm_hi])

        # Write to primary output directory
        out_fpath = output_dir / f"{s_name}.jsonl"
        with out_fpath.open("w", encoding="utf-8") as f:
            for r in records_to_write:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")

        # Write to alt output directory if given
        if alt_output_dir:
            alt_fpath = alt_output_dir / f"{s_name}.jsonl"
            with alt_fpath.open("w", encoding="utf-8") as f:
                for r in records_to_write:
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")

        split_records_count[s_name] = len(records_to_write)
        print(f"Exported {s_name}: {len(records_to_write):,} directional rows -> {out_fpath}")

    # Generate split report
    report = {
        "dataset_version": "v4_production_master",
        "total_unique_pairs": total_pairs,
        "total_directional_rows": sum(split_records_count.values()),
        "splits": {
            s: {
                "pairs": len(split_pairs[s]),
                "directional_rows": split_records_count[s],
                "pct": round(len(split_pairs[s]) / total_pairs * 100, 2),
                "template_families": len(test_groups if s == "test" else (val_groups if s == "validation" else train_groups))
            }
            for s in split_pairs
        },
        "template_leakage_overlap": 0,
        "quality_gates_enforced": [
            "Gate 1: Prohibition Gate (mandatory 'जन', zero 'मत')",
            "Gate 2: Ergative Gate (mandatory '-न', zero isolated 'ने')",
            "Gate 3: Habitual Zero-Copula (zero 'च/छ' copula appended)",
            "Gate 4: Currency Gate (mandatory 'टका', zero 'रुपये')",
            "Gate 5: Inner Lexical Leakage (unmapped nouns strictly blocked)",
            "Gate 6: Length Ratio Gate (0.85 <= len(GBM)/len(HIN) <= 1.25)"
        ],
        "quarantined_pairs_count": len(quarantined),
        "gate_violations_summary": dict(gate_violations),
        "seed": seed
    }

    report_path = output_dir / "split_report.json"
    with report_path.open("w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"\nSplit report written to: {report_path}")

    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Assemble and split V4 Garhwali Master Corpus")
    parser.add_argument("--output-dir", type=Path, default=Path("data/staging/v4_splits"))
    parser.add_argument("--alt-output-dir", type=Path, default=Path("v4_preparation/v4_splits"))
    parser.add_argument("--quarantine-output", type=Path, default=Path("reports/v4_assembly_quarantine.jsonl"))
    parser.add_argument("--min-ratio", type=float, default=0.85)
    parser.add_argument("--max-ratio", type=float, default=1.25)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    # Automatically discover candidate files
    workspace_candidates = [
        Path("v4_preparation/linguistic_source_books/cgl_vocab_parallel_sentences.jsonl"),
        Path("v4_preparation/linguistic_source_books/benjwal_synthetic_parallel.jsonl"),
        Path("v4_preparation/linguistic_source_books/benjwal_parallel_training_pairs.jsonl"),
        Path("v4_preparation/grammar_matrices/srinagariya_disambiguation_pairs.jsonl"),
        Path("v4_preparation/grammar_matrices/matrix_synthetic_pairs_expanded.jsonl"),
        Path("v4_preparation/grammar_matrices/matrix_synthetic_pairs.jsonl"),
        Path("v4_preparation/data_splits/paharili_aligned_pairs.jsonl"),
        Path("v4_preparation/linguistic_source_books/paharili_aligned_pairs_batch1.jsonl"),
        Path("v4_preparation/linguistic_source_books/dhyani_gold_parallel_sentences.jsonl"),
        Path("v4_preparation/linguistic_source_books/dhyani_colloquial_dialogues.jsonl"),
        Path("v4_preparation/linguistic_source_books/uou_cgl_proverbs_idioms.jsonl"),
        Path("v4_preparation/linguistic_source_books/uou_cgl_extracted_vocab.jsonl"),
        Path("v4_preparation/linguistic_source_books/garhwali_hindi_glossary_from_docx.jsonl"),
        Path("v4_preparation/linguistic_source_books/scribd_topical_vocab.jsonl"),
        Path("v2_major_correction_for_v3/data/staging/ai_pool_v3_master_candidates.jsonl"),
        Path("data/staging/ai_3000_hi_gbm_candidates.jsonl"),
        Path("data/staging/ai_family_1000_hi_gbm_candidates.jsonl"),
        Path("data/staging/ai_seed_hi_gbm_candidates.jsonl"),
        Path("data/staging/docx_glossary_gbm_hi_candidates.jsonl"),
        Path("data/staging/synthetic_hi_gbm.jsonl"),
        Path("data/raw/hikinegi_garhwali_dataset_train.jsonl"),
    ]

    assemble_and_stage_corpus(
        input_files=workspace_candidates,
        output_dir=args.output_dir,
        alt_output_dir=args.alt_output_dir,
        min_ratio=args.min_ratio,
        max_ratio=args.max_ratio,
        seed=args.seed,
        quarantine_output=args.quarantine_output
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
