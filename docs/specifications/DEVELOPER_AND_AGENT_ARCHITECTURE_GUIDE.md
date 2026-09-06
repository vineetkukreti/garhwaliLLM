# AGENT & DEVELOPER ARCHITECTURE GUIDE — GARHWALI MT

> **MANDATORY NOTICE FOR ALL CODING AGENTS & DEVELOPERS:**
> Before proposing, planning, modifying, or creating any code, configurations, datasets, or documentation in this repository, **you must read and adhere strictly to this guide**.
> This document defines the architectural rules, directory ownership, lifecycle boundaries, coding patterns, and quality gates for the Garhwali Machine Translation (`gbm` ↔ `hi`) project.

---

## 1. Executive Summary & Purpose

The **Garhwali MT** project is a specialized research toolkit, data engineering pipeline, and local inference/annotation service for bidirectional translation between **Garhwali (`gbm`, Devanagari script)** and **Hindi (`hi`, Devanagari script)**.
- **Core Technology**: Fine-tuning pretrained multilingual sequence-to-sequence neural models (primarily Google `mT5-small`, with paths for `ByT5-small` and Meta `NLLB-200-distilled-600M`).
- **Target Hardware**: 6 GB laptop GPU (NVIDIA RTX 4050 / 3060) and Colab/Kaggle free tiers.
- **Primary Dialect Ground Truth**: Central Srinagariya Garhwali in standard Unicode Devanagari script.
- **What this is NOT**: This is not a from-scratch LLM, not an unconstrained chatbot, and not a generic text generation project. Every model decision is evaluated on bilingual BLEU, chrF++, and strict linguistic diagnostic rule slices.

---

## 2. Complete Repository Directory Map

Every directory has a single, unambiguous responsibility. Do not mix code or data across boundary lines.

```text
/home/vineet/Desktop/Garhwali MT model/
├── AGENTS.md                  # System prompt context & historical memory
├── CLAUDE.md                  # Claude Code onboarding reference
├── REPO_RULES.md              # Binding repository engineering & data governance rules
├── README.md                  # Project overview, installation, quickstart
├── pyproject.toml             # Package definitions, dependencies, ruff/pytest configs
├── requirements.txt           # Flat dependency list for notebook / legacy environments
│
├── app/                       # FASTAPI & UI SERVING LAYER (No ML training logic)
│   ├── main.py                # FastAPI endpoints (/health, /ready, /v1/translate, /v1/feedback)
│   ├── speech.py              # Audio I/O adapter (Sarvam AI TTS, browser WebM decoding)
│   ├── templates/             # Browser UI Jinja2 templates (speak.html, annotate.html)
│   └── static/                # CSS styling, client-side JS audio recorders
│
├── configs/                   # DECLARATIVE CONFIGURATION & EXPERIMENT DEFINITIONS
│   ├── base.yaml              # Global default hyperparams, seeds, generation bounds
│   ├── corpus.schema.json     # JSON Schema (Draft 2020-12) for dataset rows
│   ├── data/                  # Dataset references (v1_synthetic, v2_silver, v3_gold, v4_production, v4_1_golden)
│   ├── model/                 # Model-specific parameters (mt5_small, byt5_small, nllb_600m)
│   └── experiments/           # Composed, immutable experiment definitions (EXP-001+)
│
├── data/                      # 5-STAGE FORMAL DATA LIFECYCLE (Access Separated)
│   ├── raw/                   # Immutable original files (DOCX, CSVs, scans, OCR dumps)
│   ├── staging/               # Transient candidates, generation queues, unverified rows
│   ├── curated/               # Versioned, frozen dataset releases (v1, v2, v3, v4, gold)
│   ├── benchmark/             # Frozen, evaluation-only sets (IndicGenBench, diagnostic slices)
│   └── manifests/             # Cryptographic checksums (SHA256SUMS) & source registries
│
├── resources/                 # GROUND TRUTH LINGUISTIC ASSETS (Tracked in Git)
│   ├── lexicon/               # Core 117 lemma list, expanded dictionaries, sensory lexica
│   ├── grammar/               # Morphological paradigms, conservative rule definitions
│   ├── matrices/              # Prohibitive, verbal aspect, case, numeral anti-calque matrices
│   ├── sources/               # University syllabus extracts (UOU CGL-103/104), folk corpora
│   └── review/                # Adjudication queues, expert review sheets, quarantine records
│
├── src/garhwali_mt/           # SHARED PRODUCTION PYTHON PACKAGE (Importable, tested)
│   ├── __init__.py            # Package root and versioning metadata
│   ├── config/                # YAML configuration parsing, resolution, schema validation
│   ├── data/                  # Dataset loaders, preprocessors, deterministic splitters
│   ├── evaluation/            # Evaluation runners, SacreBLEU, chrF++, diagnostic rules
│   ├── inference.py           # Translator engine (thread-safe, shared by CLI and FastAPI)
│   ├── io.py                  # Streaming JSONL reader/writer, SHA-256 hash helpers
│   ├── models/                # HuggingFace model factory, tokenizers, generation parameters
│   ├── normalization.py       # Canonical Unicode Devanagari normalization (NFC, halant cleanup)
│   ├── pipelines/             # Clean end-to-end training and evaluation orchestration
│   ├── quality.py             # Rule-based validation, Hindi leakage detection, quality warnings
│   ├── review.py              # Human feedback review and adjudication mechanics
│   └── utils/                 # Path resolution, logging setup, seed reproducibility
│
├── scripts/                   # THIN CLI ENTRYPOINTS (Target ceiling <= 100 lines)
│   ├── train.py               # Invokes src.garhwali_mt.pipelines.train
│   ├── evaluate.py            # Invokes src.garhwali_mt.pipelines.evaluate
│   ├── predict.py             # Single-sentence CLI translator
│   ├── validate_corpus.py     # Schema and quality validation runner
│   ├── check_leakage.py       # Train vs Test/Benchmark n-gram/exact leakage detector
│   ├── build_splits.py        # Group-aware deterministic train/val/test splitter
│   ├── normalize_records.py   # Normalization pass over staging files
│   └── dev_up.py              # Developer environment and service bootstrapping
│
├── workflows/                 # EXPERIMENTAL, EXTRACTION & SCRAPING CODE
│   ├── extraction/            # OCR extraction, PDF to Devanagari, glossary parsers
│   ├── data_generation/       # Hard-negative matrix generators, synthetic pair builders
│   └── audit/                 # Batch audits, cross-model comparison harnesses
│
├── reports/                   # GENERATED AUDIT LEDGERS & BENCHMARKS (Never hand-edited)
│   ├── audits/                # Quarantine ledgers, multi-agent council adjudication logs
│   └── evaluation/            # Performance metrics per experiment ID (EXP-NNN)
│
├── releases/                  # PACKAGED DISTRIBUTION ARCHIVES (Zips + SHA256)
├── artifacts/                 # RUNTIME OUTPUTS (Checkpoints, models, run manifests)
├── experiments/               # EXPERIMENT DOCUMENTATION RECORDS (One folder per run)
├── notebooks/                 # JUPYTER NOTEBOOKS (Exploration only; stripped outputs)
├── tests/                     # PYTEST SUITE (Mirrors src/ and scripts/)
└── scratch/                   # PERSONAL THROWAWAY CODE (Git-ignored, never imported)
```

---

## 3. Dataset Lifecycle & Versioning Strategy

### 3.1 The 5-Stage Data Lifecycle
Data flows strictly in one forward direction across isolated tiers:

```text
[data/raw/]  (Immutable snapshots of external sources)
     │
     ▼ (workflows/extraction/*.py)
[data/staging/]  (Transient candidates, AI synthetic batches, unreviewed annotations)
     │
     ▼ (scripts/normalize_records.py + scripts/validate_corpus.py + Human Adjudication)
[data/curated/vN/]  (Frozen, certified dataset splits: train, validation, test)
     │
     ▼ (Evaluated against)
[data/benchmark/]  (Immutable, held-out evaluation benchmarks; NEVER seen during training)
     │
     ▼ (Documented in)
[data/manifests/]  (Cryptographic SHA256 checksums, source licensing registries)
```

### 3.2 Dataset Version Taxonomy (Never Overwrite Historical Versions)
Previous versions are immutable academic baselines used for thesis tracking and ablation studies:

- **`v1` (Synthetic Baseline)**: 1,000 synthetic pairs. Highly repetitive template-based reproduction corpus.
- **`v2` (Silver Corpus)**: 9,991 base pairs (19,982 directional rows). Identified root cause of failure: only 27 templates, 136-word closed vocabulary. Useful solely as an experimental contrast.
- **`v3` (Anti-Calque Matrices)**: Addition of 5,000 grammatical hard negatives (prohibitive `जन`, habitual zero-copula `-द`, ergative `-न`, currency `टका`).
- **`v4` (Archival & University Slices)**: Expansion to 31,548 raw candidates incorporating Uttarakhand Open University (UOU) CGL-103/104 syllabus, Benjwal dictionary, Dr. Dhyani folk dialogues, and PahariLI clean sentences.
- **`v4.1` (Golden Certified)**: 24,000 adjudicated, deduplicated, zero-leakage rows. Filtered by multi-agent council (audited by GPT-5.6 & Claude Opus), with 7,548 defective rows quarantined in `reports/audits/`.

**Golden Rule:** When modifying a dataset, **never edit an existing version in place**. Always create a new version directory (`data/curated/v5/`), write a corresponding `manifest.json`, generate checksums in `data/manifests/`, and log quarantined rows.

---

## 4. Coding Standards & Architectural Boundaries

### 4.1 Production Code (`src/garhwali_mt/`)
1. **Purity**: Reusable, modular library code.
2. **No Hardcoded Paths**: Always use `garhwali_mt.utils.paths` or configuration parameters.
3. **No `print()` or `sys.exit()`**: Use `garhwali_mt.utils.logging` for structured logging; raise explicit domain exceptions (`CorpusValidationError`, `ModelConfigurationError`).
4. **Typing & Docstrings**: All public functions and classes must include Python type annotations (`typing`) and docstrings detailing arguments, returns, and raised exceptions.
5. **No Downstream Imports**: `src/` must **never** import from `scripts/`, `workflows/`, `notebooks/`, or `scratch/`.

### 4.2 Thin CLIs (`scripts/`)
1. **Target Length**: Under 100 lines of code.
2. **Single Responsibility**: Parse CLI arguments (`argparse`), load the specified YAML configuration (`garhwali_mt.config`), call the corresponding pipeline in `src/garhwali_mt/pipelines/`, and return standard process exit codes (0 for success, non-zero for failure).
3. **Configuration Driven**: Use `--config configs/my_experiment.yaml` and `--set key=value` parameter overrides. Do not create proliferation flags like `--lr`, `--batch-size` on the CLI.

### 4.3 Research & Generation Pipelines (`workflows/`)
1. Place experimental crawlers, font transcoders (e.g. Kruti Dev to Unicode), and hard-negative mining routines in `workflows/data_generation/` or `workflows/extraction/`.
2. Do not leave temporary scripts in the repo root.
3. If an extraction logic is used across multiple pipelines, graduate it into `src/garhwali_mt/data/`.

### 4.4 Serving Layer (`app/`)
1. Contains FastAPI routing, HTTP error handling, request/response Pydantic models, and HTML UI rendering.
2. **Zero ML Logic**: Translators and tokenizers must be accessed strictly through `src.garhwali_mt.inference.Translator`.
3. Model checkpoints are specified via environment variable (`GARHWALI_MODEL_PATH`) or `configs/base.yaml`, never hardcoded in route files.

---

## 5. Mandatory Linguistic Quality Gates

Every candidate pair $(S_{hi}, T_{gbm})$ must pass through the 6 linguistic quality gates before entering a curated or gold split:

| Gate | Rule Target | Correct Pattern | Prohibited Failure Mode (Banned) |
|---|---|---|---|
| **1. Prohibitive Gate** | Hindi negative imperative `मत` | Garhwali `जन` or `झनि` (`जन जा`) | Literal calque using `मत` (`*मत जा`) |
| **2. Ergative Case Gate** | Hindi split ergative marker `ने` | Synthetic affix `-न` (`मैन`, `तैन`, `व्वैन`, `हमन`) | Floating Hindi postposition `*ने` (`*मैं ने`) |
| **3. Habitual Copula Gate** | Habitual present tense verbs | Bare stem with `-द` / `-दि` / `-दा` (`गौं जांद`) | Calqued auxiliary copula `*च` / `*छ` (`*जांद च`) |
| **4. Currency Gate** | Hindi currency `रुपये` | Garhwali `टका` (`दश टका`) | Unchanged Hindi loan `*रुपये` |
| **5. Spatial / Common Nouns** | Native core vocabulary | `बाट` (रास्ता), `भैर` (बाहर), `भितर` (अंदर) | Hindi lexical leakage |
| **6. Length Ratio Gate** | Sequence length balance | $0.80 \le \frac{\text{len}(gbm)}{\text{len}(hi)} \le 1.35$ | Truncated translations or catastrophic hallucination |

All text must be normalized via `garhwali_mt.normalization.normalize_text()` which enforces Unicode NFC normalization, fixes orphan halants, cleans zero-width spaces (`\u200b`, `\u200c`), and preserves authentic Garhwali orthographic variations (e.g. `ऐ` vs `अय`).

---

## 6. Testing & Continuous Integration Guide

The test suite ensures regression protection across data normalization, schema compliance, translation inference, and FastAPI serving.

### 6.1 Running Tests
Always run tests using the designated virtual environment:
```bash
# Run the entire test suite quietly
.venv/bin/pytest -q

# Run a specific test module
.venv/bin/pytest tests/test_normalization.py -q

# Run with verbose reporting and fail-fast
.venv/bin/pytest tests/test_refactored_architecture.py -v -x
```

### 6.2 Test Architecture Rules
- **Location**: All tests live under `tests/` and mirror the structure of `src/`.
- **Fixtures**: Tests must utilize synthetic mocks and fixtures in `tests/fixtures/`. **Never hit external APIs, never load 500 MB model weights in unit tests, and never require an active network connection.**
- **CPU Safe**: Unit tests must complete on CPU within seconds.
- **Leakage Gate**: `tests/test_splits.py` and `scripts/check_leakage.py` strictly verify that 0 identical source or target sentences leak between training and test sets under both raw and NFC-normalized string matching.

---

## 7. Model Training & Promotion Lifecycle

```text
[checkpoint] ──(Validation Loss / chrF++)──> [best/]
                                                │
                                                ▼ (Automated Benchmark Suite)
                                           [candidate]
                                                │
                                                ▼ (Diagnostic Slices + Stress Test)
                                           [promoted] ──> artifacts/promoted_models/
```

### Promotion Criteria to Production:
1. **Beats Prior Benchmark**: Higher SacreBLEU and chrF++ scores on held-out `data/benchmark/` (never on validation set).
2. **Zero Diagnostic Regression**: Regressions on individual grammar diagnostic slices (` जन `, `-न`, `-द`) must not exceed 0.5%.
3. **Clean Provenance**: Experiment must have a clean git state (`git_dirty: false`), a recorded `run_manifest.json`, and an archived entry in `experiments/`.
4. **Reproducibility**: Complete YAML configuration committed under `configs/experiments/exp_NNN_*.yaml`.

---

## 8. Operating Principles for AI Agents

When invoked in this repository, you must adopt the following workflow:

1. **Orientation First**:
   - Verify active branch (`git branch --show-current`).
   - Run `.venv/bin/pytest -q` to confirm existing tests are passing before making changes.
2. **Search Before Creating**:
   - Check `resources/` before writing new grammar rules or vocabulary.
   - Check `data/manifests/source_registry.csv` before processing new external data.
3. **Preserve Backward Compatibility**:
   - If refactoring directory structures, always leave backward-compatible relative symlinks or legacy module shims so existing pipelines and FastAPI servers don't crash.
4. **No Destructive Overwrites**:
   - Never delete previous training datasets or historical models.
   - If an experiment fails, record the failure in `experiments/` rather than erasing the run directory.
5. **Final Validation**:
   - Before completing any task, execute `.venv/bin/pytest -q` and ensure all tests pass (0 failures).

---
*Document Version: 1.0.0*  
*Last Updated: September 2026*  
*Maintainer: Garhwali MT Research Team*
