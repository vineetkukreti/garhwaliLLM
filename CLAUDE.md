
# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

An end-to-end toolkit for building a **Garhwali (`gbm`, Devanagari) ↔ Hindi (`hi`, Devanagari)** sentence translator by fine-tuning an existing multilingual encoder-decoder model (mT5-small is the primary baseline; byT5-small, NLLB-600M, and a QLoRA TranslateGemma path also have configs). It is **not** a from-scratch LLM. Garhwali–English is a later extension. Target hardware is a 6 GB laptop GPU plus Colab/Kaggle free tiers.

`docs/00_MASTER_ROADMAP.md` → `docs/11_CODE_WALKTHROUGH.md` are the authoritative design docs; `docs/10_COMMAND_REFERENCE.md` has copyable commands. Read the walkthrough before extending any script.

Note: `.git/` exists but is empty — this is **not currently a git repository**. `AGENTS.md` has been overwritten by a claude-mem hook and contains no project guidance.

## Setup & commands

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && pip install -e .   # optional extras: .[qlora] .[dev]

pytest -q                                    # full suite (~50 tests); pyproject sets pythonpath=src
pytest tests/test_normalization.py -q         # single file
pytest tests/test_quality.py::test_name -q     # single test
ruff check .                                   # lint (line-length 100, py310)

# scripts that import garhwali_mt need src on the path:
PYTHONPATH=src python scripts/<script>.py ...
```

### Pipeline (run in this order — see `docs/11_CODE_WALKTHROUGH.md` §1)

```bash
python scripts/normalize_records.py --input data/staging/X.jsonl --output data/staging/X.normalized.jsonl
python scripts/validate_corpus.py --input data/gold/corpus.jsonl --schema configs/corpus.schema.json
python scripts/build_indicgenbench_benchmark.py --output-dir data/benchmark/indicgenbench
python scripts/check_leakage.py               # nonzero exit on train/benchmark collision — CI gate
python scripts/build_splits.py --input data/gold/corpus.jsonl --output-dir data/gold/splits --seed 42
python scripts/train.py --config configs/mt5_small.yaml
python scripts/evaluate.py --config configs/evaluate.yaml --set model_dir=outputs/mt5-small/best --set test_file=data/benchmark/test.jsonl --set output_dir=reports/mt5-small
python scripts/predict.py --config configs/predict.yaml --set model_dir=outputs/mt5-small/best --set source_lang=gbm --set target_lang=hi --set text="..."

PYTHONPATH=src .venv/bin/python scripts/smoke_test_training.py   # throwaway end-to-end plumbing check
```

### API

```bash
export GARHWALI_MODEL_PATH="outputs/mt5-small/best"
uvicorn app.main:app --host 0.0.0.0 --port 8000    # /health /ready /v1/translate
```

`app/annotate.py` + `app/templates/annotate.html` is a separate LAN annotation server; `scripts/review_annotations.py` promotes reviewed pairs.

## Architecture

**Data layers are access-separated and must stay that way** (`data/raw` immutable snapshots → `data/staging` parsed candidates → `data/gold` human-reviewed training data → `data/benchmark` immutable eval-only). Never copy benchmark rows into gold/staging; never train on IndicGenBench (it carries a canary and an eval-only license).

**`src/garhwali_mt/` is the shared core; scripts and `app/` are thin CLIs over it:**

- `normalization.py` — `normalize_text()` does conservative NFC-only cleanup that *preserves* Garhwali spelling variation (raw text is kept alongside normalized). `task_prefix()` builds the direction prefix (`"translate Garhwali to Hindi: "`) and is the contract shared by data prep, training, and inference — changing it defines a new experiment. `NLLB_LANG_CODES` maps `gbm → hin_Deva` (Hindi proxy, since NLLB has no Garhwali code).
- `io.py` — streaming JSONL read/write + SHA-256 helpers. JSONL is the canonical format.
- `quality.py` — deterministic explainable *warnings* (not auto-reject): script fraction, length ratio, benchmark near-dup, etc.
- `inference.py` — `Translator` loads tokenizer/model once and exposes `.translate()`; both `scripts/predict.py` and `app/main.py` call it so manual tests and production can't drift.
- `review.py` — annotation review / adjudication workflow logic.

**Training** (`scripts/train.py`): YAML config → HF `datasets` → per-direction prefix → separate source/target tokenization → `Seq2SeqTrainer` → SacreBLEU + chrF++ at eval → best checkpoint by **chrF++** → writes dataset/config hashes + metrics. Configs in `configs/*.yaml` differ by model + experiment (synthetic, lexicon-augmented, etc.). For QLoRA, create a *separate* `train_qlora.py` — do not modify the baseline script.

**Corpus building**: `workflows/extraction/import_*.py` parse a specific source (AI seed CSV, DOCX glossary, hikinegi HF dataset) into staging JSONL; `workflows/data_generation/build_experimental_corpus.py` merges sources into reproducible splits (`--include-lexicon` adds DOCX glossary entries). `corpus_status.py` / `workflows/audit/aggregate_m0_baseline.py` report state.

## Project-specific rules

- Every data transformation gets a unit test + a version bump; rebuild normalized fields, never edit raw text.
- `validate_corpus.py` checks each row's source against `data/manifests/source_registry.csv` — add an approved registry row (representing a real license/consent) before using a new source. `--allow-unapproved` is for schema-only staging tests, never real training.
- Split by document/speaker/channel/collection group, never randomly by sentence.
- Pin immutable model revisions for real training runs (not `main`). Keep `report_to=[]`; wire MLflow/W&B via env vars only.
- Always report human evaluation alongside BLEU/chrF++; never call a result "accuracy".
- Synthetic output (`workflows/data_generation/generate_synthetic_hi_gbm.py`, reads `GARHWALI_SONG_API` from `.env`) stays in staging until a native speaker reviews it.
