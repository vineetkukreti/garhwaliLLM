# Garhwali MT Dataset Architecture

This directory houses the versioned corpora, evaluation benchmarks, candidate staging pools, and raw source materials for the Garhwali (`gbm`) ↔ Hindi (`hi`) translation system.

## Directory Structure

```text
data/
├── benchmark/               # Frozen evaluation sets (IndicGenBench Flores-IN, Challenge pool)
├── gold/                    # Authoritative Production Gold Release (v4.1 Golden Corpus)
│   ├── train.jsonl          # (31,548 audited directional rows)
│   ├── validation.jsonl     # (Adjudicated validation split)
│   ├── test.jsonl           # (Adjudicated held-out test split)
│   └── split_report.json    # Verification metrics
├── manifests/               # Data registries & cryptographic checksums (source_registry.csv)
├── raw/                     # Immutable external sources (scans, OCR models, source books)
│   ├── docx/                # Original glossary docx
│   ├── linguistic_sources/  # Chatak, Benjwal scans, Dhyani HTML, UOU CGL, PahariLI
│   └── ocr_models/          # Tesseract language models
├── samples/                 # Small schemas & example templates
├── staging/                 # Intermediate workspace & candidate generation pools
│   ├── annotations.jsonl    # Active live web annotations & user feedback
│   ├── v3_candidates/       # 34 batch generation candidate files
│   ├── v4_candidates/       # Aligned pairs, matrix synthetic, raw extractions
│   └── (backward-compatible symlinks to versioned splits)
├── v1/                      # v1 Experimental synthetic baseline splits & corpus
├── v2/                      # v2 Defensible Silver 10k CSV, 20k SFT, and JSONL splits
├── v3/                      # v3 5,000-pair Grammar-grounded Gold expansion splits
├── v4/                      # v4 31,548-row Multi-source production splits
├── archive/                 # Historical snapshots (garhwali_linguistic_extraction_v1)
└── DATASET_VERSIONS.md      # Detailed dataset specifications, tiers, and changelog
```

## Dataset Ladder & Quality Tiers

1. **`v1/` (Experimental)**: 7,240 synthetic template pairs. Baseline reproduction only.
2. **`v2/` (Defensible Silver)**: 10,000 pairs / 20k bidirectional SFT rows.
3. **`v3/` (Gold Expansion)**: 5,000 pairs / 10,000 rows across 14 domains with 7,580 vocabulary types.
4. **`v4/` (Production Candidate)**: 31,548 multi-source rows with grounded external references.
5. **`gold/` (Production Gold)**: Fully audited and adjudicated v4.1 Golden release.

For provenance and licensing policies, refer to [`DATASET_VERSIONS.md`](DATASET_VERSIONS.md) and [`manifests/source_registry.csv`](manifests/source_registry.csv).
