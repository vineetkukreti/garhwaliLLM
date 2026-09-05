# V2 major correction for V3 gold expansion

This is the self-contained working bundle for turning the current V2
Garhwali-Hindi corpus into a genuinely reviewed V3 gold dataset.

Start with `docs/16_GOLD_DATASET_EXPANSION_PLAN.md`.

## Status that must remain explicit

- The current V2 corpus is **SILVER**, not gold.
- It contains 9,991 accepted base pairs after conflict filtering and expands
  to 17,922 train, 1,080 validation, and 980 test direction rows.
- Its rows are machine-generated/machine-screened and are not native-verified.
- The grammar and lexicon resources are evidence and reviewer aids; they are
  also marked `needs_native_review` and must not be promoted automatically.
- The target is 2,000-3,000 reviewed training pairs plus a separately authored
  300-500-pair hidden benchmark that is never used for generation or training.

## Folder map

| Path | Purpose |
|---|---|
| `docs/16_GOLD_DATASET_EXPANSION_PLAN.md` | Primary strategy & expansion plan |
| `docs/17_GARHWALI_LINGUISTIC_EXPERT_GUIDE.md` | Master Linguistic Encyclopedia (phonology, verbs, nouns, pronouns, postpositions) |
| `docs/18_V3_LINGUISTIC_AUDIT_AND_CORRECTION_REPORT.md` | Comprehensive Audit Report of all created, checked, and corrected assets |
| `docs/19_V3_PROCESSING_RUNBOOK.md` | **Turnkey Operational Guide** for generation, ingestion, review, and training |
| `docs/README.md` | Full sequential documentation index (00 to 19) |
| `prompts/PRODUCTION_GRADE_GARHWALI_DATASET_GENERATION_PROMPT.md` | Master LLM prompt for generating V3 candidate batches |
| `configs/gbm_grammar_rules.yaml` | 20 machine-checkable grammar rules, positive patterns, and violation regexes |
| `grammar_and_lexicon/lexicon_master_expanded.jsonl` | 751 unique Central Garhwali lemmas with Hindi/English glosses and examples |
| `grammar_and_lexicon/morphology_paradigms.jsonl` | 32 comprehensive morphological paradigms |
| `grammar_and_lexicon/controlled_generation_templates.jsonl` | 36 domain semantic generation templates |
| `grammar_and_lexicon/derived_diagnostic_v1/native_review_sheet.csv` | 120 audited reference pairs (59 accepted, 61 edited with linguistic notes) |
| `data/benchmark/grammar_phenomena_benchmark.jsonl` | 112 production test cases spanning 14 grammar categories |
| `scripts/process_v3_pipeline.py` | Unified CLI tool for status, grammar validation, and benchmark evaluation |
| `current_dataset_v2/csv_source/` | Canonical V2 CSVs, audit workbook, summary, and feedback audit |
| `current_dataset_v2/train_val_test_splits/` | Current template-grouped bidirectional V2 splits |
| `notebooks/mt5_v2_defensible_silver.ipynb` | Canonical notebook used for mT5-small training & evaluation |
| `garhwali_data.zip` | Notebook-ready archive containing `data/v2` and `data/benchmark` |
| `data/raw/` | Drop new AI-generated CSV batches here |
| `data/staging/` | Imported candidates awaiting native review |
| `data/gold/` | Reviewed/adjudicated training records only (target: 2,000-3,000) |
| `templates/ai_seed_batch_template.csv` | Exact CSV header for a new 150-row pilot |
| `BUNDLE_MANIFEST.sha256` | Integrity hashes for every bundled file except the manifest itself |

The notebook's canonical input path is `data/v2/...` inside
`garhwali_data.zip`; the same current V2 files are exposed in this bundle under
`current_dataset_v2/csv_source/` for easy inspection.

## Recommended first pilot

From this folder:

```bash
python -m venv .venv
.venv/bin/pip install -e .

# Fill this copied template with about 150 draft rows first.
cp templates/ai_seed_batch_template.csv data/raw/ai_pool_v3_batch_001.csv

PYTHONPATH=src .venv/bin/python scripts/import_ai_seed_csv.py \
  --input data/raw/ai_pool_v3_batch_001.csv \
  --output data/staging/ai_pool_v3_batch_001_candidates.jsonl \
  --synthetic-model YOUR_ACTUAL_MODEL_NAME

PYTHONPATH=src .venv/bin/python scripts/validate_corpus.py \
  --input data/staging/ai_pool_v3_batch_001_candidates.jsonl \
  --schema configs/corpus.schema.json \
  --allow-unapproved

PYTHONPATH=src .venv/bin/python scripts/review_annotations.py \
  --input data/staging/ai_pool_v3_batch_001_candidates.jsonl \
  --reviewer-id reviewer-001 \
  --gold-out data/gold/corpus.jsonl
```

Replace `YOUR_ACTUAL_MODEL_NAME` and `reviewer-001` with accurate provenance.
The reviewer ID must not equal the candidate's translator ID. Run the explicit
leakage and split commands from doc 16 only after reviewed rows exist.

## Integrity check

```bash
sha256sum -c BUNDLE_MANIFEST.sha256
```

Do not add model checkpoints or the multi-gigabyte training-results archive to
this bundle; neither is an input to gold dataset expansion.
