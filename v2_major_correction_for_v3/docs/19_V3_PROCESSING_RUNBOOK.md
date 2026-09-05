# V3 Processing Runbook: Hindi ↔ Garhwali Dataset & Model Pipeline

**Status:** Operational Runbook for V3 Dataset Expansion & Training  
**Root Path:** `/home/vineet/Desktop/Garhwali MT model/v2_major_correction_for_v3`  
**Target Quality:** Native-verified Gold dataset (2,000–3,000 pairs) & zero Hindi leakage  

---

## 1. Directory Organization Map

This folder is structured as an end-to-end processing workbench:

```
v2_major_correction_for_v3/
├── configs/
│   ├── gbm_grammar_rules.yaml           # 20 machine-checkable Garhwali grammar rules & regexes
│   ├── corpus.schema.json               # JSON schema for all candidate/gold records
│   └── mt5_v2_defensible.yaml           # Training hyperparameter configuration
├── prompts/
│   └── PRODUCTION_GRADE_GARHWALI_DATASET_GENERATION_PROMPT.md  # Master LLM prompt for generation
├── templates/
│   └── ai_seed_batch_template.csv       # Standard 150-row CSV generation batch template
├── grammar_and_lexicon/
│   ├── lexicon_master_expanded.jsonl    # 751 unique Garhwali lemmas with glosses & examples
│   ├── morphology_paradigms.jsonl       # 32 morphological paradigms (verbs, nouns, pronouns)
│   ├── controlled_generation_templates.jsonl # 36 domain generation templates
│   └── derived_diagnostic_v1/
│       └── native_review_sheet.csv      # 120 audited reference sentence pairs (38 accept, 82 edit; 100% verified against reference JSONL)
├── data/
│   ├── raw/                             # Drop new AI-generated CSV batches here
│   ├── staging/                         # JSONL candidate files awaiting review
│   ├── gold/                            # Human-adjudicated training records (target: 2,000–3,000)
│   ├── benchmark/
│   │   ├── grammar_phenomena_benchmark.jsonl  # 112 challenge tests across 14 grammar categories
│   │   └── indicgenbench/               # Frozen evaluation benchmarks (FLORES-IN)
│   └── manifests/
│       └── source_registry.csv          # Catalog of all sources & license permissions
├── scripts/
│   ├── process_v3_pipeline.py           # Unified CLI tool for status, testing, and validation
│   ├── import_ai_seed_csv.py            # Converts raw CSV batches into staging JSONL candidates
│   ├── validate_corpus.py               # Validates schema and integrity of candidate files
│   ├── review_annotations.py            # Native review CLI for promoting candidates to Gold
│   ├── check_leakage.py                 # Cross-split pair leakage detector
│   ├── build_splits.py                  # Generates train/validation/test splits
│   ├── train_seq2seq.py                 # Local seq2seq training harness
│   └── evaluate_model.py                # Model evaluation harness (chrF++, BLEU, exact match)
└── notebooks/
    └── mt5_v2_defensible_silver.ipynb   # Canonical mT5-small training & evaluation notebook
```

---

## 2. Step-by-Step Processing Workflow for V3

Follow this 6-step lifecycle to process new data for the V3 model:

### Step 1: Check Current Pipeline Status
Before starting any batch, inspect the pipeline state:
```bash
python3 scripts/process_v3_pipeline.py status
```
This reports the count of raw batches in `data/raw/`, staging files in `data/staging/`, gold records in `data/gold/`, and active grammar rules.

---

### Step 2: Generate Candidate Batches (LLM Generation)
1. Open [`prompts/PRODUCTION_GRADE_GARHWALI_DATASET_GENERATION_PROMPT.md`](../prompts/PRODUCTION_GRADE_GARHWALI_DATASET_GENERATION_PROMPT.md).
2. Copy the prompt along with the desired domain templates from [`grammar_and_lexicon/controlled_generation_templates.jsonl`](../grammar_and_lexicon/controlled_generation_templates.jsonl) and lexicon entries from [`grammar_and_lexicon/lexicon_master_expanded.jsonl`](../grammar_and_lexicon/lexicon_master_expanded.jsonl).
3. Paste into an advanced LLM (ChatGPT-4o/o1 or Gemini 2.5 Pro) to produce a batch of 150–300 sentence pairs.
4. Save the generated batch as a CSV matching the columns of [`templates/ai_seed_batch_template.csv`](../templates/ai_seed_batch_template.csv) into `data/raw/`:
   ```bash
   # Example:
   cp templates/ai_seed_batch_template.csv data/raw/ai_pool_v3_batch_001.csv
   # (Populate with your generated rows)
   ```

---

### Step 3: Ingest Raw CSV into Staging
Ingest the raw CSV into canonical JSONL candidate format with traceable provenance:
```bash
PYTHONPATH=src python3 scripts/import_ai_seed_csv.py \
  --input data/raw/ai_pool_v3_batch_001.csv \
  --output data/staging/ai_pool_v3_batch_001_candidates.jsonl \
  --synthetic-model "gpt-4o-2026-09"
```
*Note:* The importer automatically marks synthetic candidate rows as `do_not_train_until_human_corrected=True` to guarantee safety.

---

### Step 4: Automated Grammar Screening & Schema Validation
Filter candidates against the 20 Central Garhwali grammar violation rules:
```bash
# 1. Screen against Hindi grammatical leakage (copulas, में, नहीं, रहा है, etc.):
python3 scripts/process_v3_pipeline.py validate-grammar \
  --input data/staging/ai_pool_v3_batch_001_candidates.jsonl

# 2. Validate structural schema compliance:
PYTHONPATH=src python3 scripts/validate_corpus.py \
  --input data/staging/ai_pool_v3_batch_001_candidates.jsonl \
  --schema configs/corpus.schema.json \
  --allow-unapproved
```
Any row violating hard grammatical rules (like using Hindi `में` instead of Garhwali `मा`, or `नहीं` instead of `नि`) must be corrected before proceeding.

---

### Step 5: Native Speaker Adjudication (Gold Promotion)
Adjudicate candidate rows with native Garhwali speakers to promote them to `data/gold/`:
```bash
PYTHONPATH=src python3 scripts/review_annotations.py \
  --input data/staging/ai_pool_v3_batch_001_candidates.jsonl \
  --reviewer-id "native_reviewer_srinagar_01" \
  --gold-out data/gold/corpus.jsonl
```
*Criteria for Gold Promotion:*
- **Adequacy:** 4 or 5 (meaning fully preserved between Hindi and Garhwali).
- **Fluency:** 4 or 5 (natural mountain phrasing; zero Hindi grammatical artifacts).
- **Reviewer ID:** Must identify the human reviewer (never the synthetic model ID).

---

### Step 6: Leakage Audit & Training Split Creation
Once `data/gold/corpus.jsonl` contains reviewed pairs:
```bash
# 1. Audit for duplicate or leaking pairs:
PYTHONPATH=src python3 scripts/check_leakage.py \
  --corpus data/gold/corpus.jsonl

# 2. Build non-overlapping train/val/test splits:
PYTHONPATH=src python3 scripts/build_splits.py \
  --input data/gold/corpus.jsonl \
  --output-dir data/gold/splits/ \
  --train-ratio 0.85 \
  --val-ratio 0.075 \
  --test-ratio 0.075
```

---

## 3. Benchmark Verification & Model Evaluation

Before and after model fine-tuning, evaluate against the frozen benchmark:

```bash
# 1. Self-verify all 112 grammar benchmark assertions:
python3 scripts/process_v3_pipeline.py test-benchmark

# 2. Evaluate model checkpoint outputs against the benchmark:
PYTHONPATH=src python3 scripts/evaluate_model.py \
  --predictions data/benchmark/model_predictions.jsonl \
  --targets data/benchmark/grammar_phenomena_benchmark.jsonl
```

---

## 4. Package Integrity Verification

Whenever you add, modify, or inspect files in this bundle, verify bundle checksums:
```bash
python3 scripts/process_v3_pipeline.py verify-manifest
# Or directly:
sha256sum -c BUNDLE_MANIFEST.sha256
```
