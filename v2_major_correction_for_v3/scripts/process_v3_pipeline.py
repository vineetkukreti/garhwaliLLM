#!/usr/bin/env python3
"""
V3 Processing Pipeline CLI for Hindi <-> Garhwali MT
Consolidates ingestion, grammar filtering, status checking, and benchmark evaluation.
"""

import argparse
import glob
import json
import os
import re
import subprocess
import sys

def get_bundle_root():
    # Detect bundle root
    script_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.dirname(script_dir)

def cmd_status(args):
    root = get_bundle_root()
    print("=" * 60)
    print(" GARHWALI MT - V3 DATASET & PIPELINE STATUS REPORT")
    print("=" * 60)

    # 1. Raw batches
    raw_files = glob.glob(os.path.join(root, "data", "raw", "*.csv"))
    print(f"\n[1] RAW GENERATION BATCHES (data/raw/): {len(raw_files)} CSV files")
    for f in raw_files:
        line_count = sum(1 for _ in open(f, encoding="utf-8", errors="ignore"))
        print(f"    - {os.path.basename(f)}: ~{line_count-1} rows")

    # 2. Staging candidates
    staging_files = glob.glob(os.path.join(root, "data", "staging", "*.jsonl"))
    print(f"\n[2] STAGING CANDIDATES (data/staging/): {len(staging_files)} JSONL files")
    for f in staging_files:
        line_count = sum(1 for _ in open(f, encoding="utf-8", errors="ignore"))
        print(f"    - {os.path.basename(f)}: {line_count} records")

    # 3. Gold certified data
    gold_files = glob.glob(os.path.join(root, "data", "gold", "*.jsonl"))
    print(f"\n[3] GOLD CERTIFIED DATA (data/gold/): {len(gold_files)} JSONL files")
    for f in gold_files:
        line_count = sum(1 for _ in open(f, encoding="utf-8", errors="ignore"))
        print(f"    - {os.path.basename(f)}: {line_count} records")

    # 4. Master Lexicon
    lex_path = os.path.join(root, "grammar_and_lexicon", "lexicon_master_expanded.jsonl")
    if os.path.exists(lex_path):
        lex_count = sum(1 for _ in open(lex_path, encoding="utf-8"))
        print(f"\n[4] MASTER EXPANDED LEXICON: {lex_count} unique lemmas (grammar_and_lexicon/lexicon_master_expanded.jsonl)")

    # 5. Grammar Rules & Paradigms
    rules_path = os.path.join(root, "grammar_and_lexicon", "grammar_rules_expanded_conservative.jsonl")
    morph_path = os.path.join(root, "grammar_and_lexicon", "morphology_paradigms.jsonl")
    tmpl_path = os.path.join(root, "grammar_and_lexicon", "controlled_generation_templates.jsonl")
    
    r_count = sum(1 for _ in open(rules_path, encoding="utf-8")) if os.path.exists(rules_path) else 0
    m_count = sum(1 for _ in open(morph_path, encoding="utf-8")) if os.path.exists(morph_path) else 0
    t_count = sum(1 for _ in open(tmpl_path, encoding="utf-8")) if os.path.exists(tmpl_path) else 0
    print(f"\n[5] LINGUISTIC SPECIFICATIONS:")
    print(f"    - Grammar Rules (YAML/JSONL): {r_count} machine-checkable rules")
    print(f"    - Morphology Paradigms: {m_count} comprehensive paradigms")
    print(f"    - Generation Templates: {t_count} semantic domain templates")

    # 6. Benchmark
    bench_path = os.path.join(root, "data", "benchmark", "grammar_phenomena_benchmark.jsonl")
    if os.path.exists(bench_path):
        b_count = sum(1 for _ in open(bench_path, encoding="utf-8"))
        print(f"\n[6] GRAMMAR PHENOMENA BENCHMARK: {b_count} test cases (data/benchmark/)")

    print("\n" + "=" * 60)

def cmd_test_benchmark(args):
    root = get_bundle_root()
    bench_path = os.path.join(root, "data", "benchmark", "grammar_phenomena_benchmark.jsonl")
    if not os.path.exists(bench_path):
        print(f"Error: Benchmark file not found at {bench_path}")
        sys.exit(1)

    print(f"Running self-verification on grammar benchmark ({bench_path})...")
    total = 0
    passed = 0
    failed = 0
    category_results = {}

    with open(bench_path, encoding="utf-8") as f:
        for line in f:
            total += 1
            t = json.loads(line)
            cat = t.get("category", "unknown")
            if cat not in category_results:
                category_results[cat] = {"passed": 0, "total": 0}
            category_results[cat]["total"] += 1

            gbm = t["reference_garhwali"]
            all_ok = True
            for rule in t.get("validation_rules", []):
                try:
                    exec(rule, {"gbm": gbm, "re": re})
                except Exception as e:
                    all_ok = False
                    break
            
            if all_ok:
                passed += 1
                category_results[cat]["passed"] += 1
            else:
                failed += 1

    print("\nCategory Breakdown:")
    for cat, stats in sorted(category_results.items()):
        pct = (stats["passed"] / stats["total"]) * 100
        print(f"  - {cat:30s}: {stats['passed']:2d}/{stats['total']:2d} ({pct:5.1f}%)")

    print("-" * 60)
    print(f"Benchmark Results: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
    if failed == 0:
        print("STATUS: ALL TESTS PASSED (100% OK)")
    else:
        print(f"STATUS: {failed} TESTS FAILED")

def cmd_validate_grammar(args):
    root = get_bundle_root()
    rules_path = os.path.join(root, "grammar_and_lexicon", "grammar_rules_expanded_conservative.jsonl")
    
    rules = []
    with open(rules_path, encoding="utf-8") as f:
        for line in f:
            rules.append(json.loads(line))

    input_file = args.input
    if not os.path.exists(input_file):
        print(f"Error: input file {input_file} does not exist.")
        sys.exit(1)

    print(f"Screening '{input_file}' against {len(rules)} Garhwali grammar violation rules...")
    total_checked = 0
    flagged = 0

    with open(input_file, encoding="utf-8") as f:
        for idx, line in enumerate(f):
            if not line.strip():
                continue
            total_checked += 1
            try:
                row = json.loads(line)
            except Exception:
                continue

            gbm_text = row.get("garhwali", row.get("target_text", row.get("gbm", "")))
            row_violations = []
            for r in rules:
                regex_pat = r.get("violation_regex")
                if regex_pat and re.search(regex_pat, gbm_text):
                    row_violations.append(r["id"])

            if row_violations:
                flagged += 1
                if flagged <= 10:
                    print(f"  [Line {idx+1}] VIOLATION ({', '.join(row_violations)}): \"{gbm_text}\"")

    clean_count = total_checked - flagged
    print("-" * 60)
    print(f"Checked: {total_checked} rows | Clean: {clean_count} ({clean_count/total_checked*100:.1f}%) | Flagged: {flagged}")

def cmd_verify_manifest(args):
    root = get_bundle_root()
    manifest_path = os.path.join(root, "BUNDLE_MANIFEST.sha256")
    print(f"Verifying SHA-256 bundle manifest ({manifest_path})...")
    res = subprocess.run(["sha256sum", "-c", "BUNDLE_MANIFEST.sha256"], cwd=root, capture_output=True, text=True)
    if res.returncode == 0:
        lines = res.stdout.strip().split("\n")
        print(f"ALL {len(lines)} BUNDLE FILES VERIFIED 100% OK!")
    else:
        print("CHECKSUM MISMATCH DETECTED:")
        for line in res.stdout.split("\n"):
            if "FAILED" in line:
                print("  " + line)

def main():
    parser = argparse.ArgumentParser(description="Central Garhwali MT V3 Pipeline CLI")
    subparsers = parser.add_subparsers(dest="subcommand", required=True)

    # status
    p_status = subparsers.add_parser("status", help="Show pipeline files, counts, and readiness")
    p_status.set_defaults(func=cmd_status)

    # test-benchmark
    p_bench = subparsers.add_parser("test-benchmark", help="Run self-verification on grammar benchmark")
    p_bench.set_defaults(func=cmd_test_benchmark)

    # validate-grammar
    p_val = subparsers.add_parser("validate-grammar", help="Screen candidates against grammar violation rules")
    p_val.add_argument("--input", required=True, help="Path to JSONL candidate file to screen")
    p_val.set_defaults(func=cmd_validate_grammar)

    # verify-manifest
    p_man = subparsers.add_parser("verify-manifest", help="Check integrity hashes of all bundled files")
    p_man.set_defaults(func=cmd_verify_manifest)

    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
