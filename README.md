# Garhwali-Hindi Translation Model Project

An end-to-end, research-ready implementation package for building a text translation system between Garhwali (`gbm`, Devanagari) and Hindi (`hi`, Devanagari), with Garhwali-English as a later extension.

**Prepared for:** Vineet Kukreti
**Research snapshot:** 30 August 2026
**Target hardware:** RTX 4050 Laptop GPU (6 GB VRAM, 40 GB RAM), Google Colab free tier, and Kaggle free tier

## Start here

Read the documents in this order:

1. [`docs/00_MASTER_ROADMAP.md`](docs/00_MASTER_ROADMAP.md) - the complete project sequence and decisions.
2. [`docs/01_DATA_SOURCES_AND_RIGHTS.md`](docs/01_DATA_SOURCES_AND_RIGHTS.md) - verified sources, permissions, and what can be used for training or only evaluation.
3. [`docs/02_CORPUS_SPECIFICATION.md`](docs/02_CORPUS_SPECIFICATION.md) - canonical data schema, storage layers, normalization, filtering, deduplication, and splits.
4. [`docs/03_ANNOTATION_HANDBOOK.md`](docs/03_ANNOTATION_HANDBOOK.md) - instructions for translators, reviewers, and adjudicators.
5. [`docs/04_BENCHMARK_AND_EVALUATION.md`](docs/04_BENCHMARK_AND_EVALUATION.md) - benchmark construction, automatic metrics, human evaluation, and release rules.
6. [`docs/05_MODEL_TRAINING_GUIDE.md`](docs/05_MODEL_TRAINING_GUIDE.md) - model ladder, experiments, hyperparameters, checkpoints, and failure diagnosis.
7. [`docs/06_COLAB_KAGGLE_RUNBOOK.md`](docs/06_COLAB_KAGGLE_RUNBOOK.md) - exactly how to use your laptop, Colab, and Kaggle.
8. [`docs/07_INFERENCE_API_AND_PRODUCT.md`](docs/07_INFERENCE_API_AND_PRODUCT.md) - CLI, FastAPI, UI integration, quantization, and deployment.
9. [`docs/08_AUDIO_YOUTUBE_PHASE2.md`](docs/08_AUDIO_YOUTUBE_PHASE2.md) - legal and technical path for later audio use.
10. [`docs/09_RELEASE_AND_RESEARCH_PLAN.md`](docs/09_RELEASE_AND_RESEARCH_PLAN.md) - publication, dataset/model cards, reproducibility, and a 16-week execution plan.
11. [`docs/10_COMMAND_REFERENCE.md`](docs/10_COMMAND_REFERENCE.md) - copyable setup and run commands.
12. [`docs/11_CODE_WALKTHROUGH.md`](docs/11_CODE_WALKTHROUGH.md) - how every script fits together and how to extend it.
13. [`docs/SOURCES.md`](docs/SOURCES.md) - verified source register.

## What this project builds

Phase 1 delivers a **Garhwali <-> Hindi sentence translator**, not a general-purpose LLM trained from scratch. It fine-tunes an existing multilingual encoder-decoder model because this is the most reliable approach for a low-resource translation task and your compute budget.

The recommended model ladder is:

1. `google/mt5-small` - primary baseline.
2. `google/byt5-small` - robustness baseline for spelling and orthographic variation.
3. A compact T5Gemma checkpoint - optional newer encoder-decoder comparison.
4. `google/translategemma-4b-it` with 4-bit QLoRA - advanced cloud experiment after the corpus is large enough.

Do not start by pretraining a model from random weights. The first milestone is **10,000 high-quality human-reviewed Garhwali-Hindi pairs**, not a larger architecture.

## Repository layout

```text
garhwali_mt_project/
├── README.md
├── docs/                     # Detailed specifications and operating guides
├── configs/                  # Training configuration files
├── data/
│   ├── raw/                  # Immutable source snapshots
│   ├── staging/              # Parsed and normalized candidates
│   ├── gold/                 # Human-reviewed training/validation records
│   ├── benchmark/            # Immutable evaluation-only records
│   ├── manifests/            # Rights, provenance, and version manifests
│   └── samples/              # Non-production templates
├── src/garhwali_mt/          # Reusable Python modules
├── scripts/                  # Dataset, training, evaluation, and inference CLIs
├── app/                      # FastAPI service
├── tests/                    # Unit tests
└── research/                 # Claim/source ledger and experiment templates
```

## Five non-negotiable rules

1. **Never train on IndicGenBench.** Its dataset card explicitly reserves it for evaluation and includes a benchmark canary.
2. **Do not treat online availability as permission.** Store an explicit license or written permission for every source.
3. **Keep raw text and normalized text.** Garhwali spelling variation is linguistic information, not merely noise.
4. **Split by document, speaker, channel, or collection event**, never randomly by sentence when records share a source.
5. **Report human evaluation alongside automatic metrics.** BLEU alone is not sufficient for a low-resource, spelling-variable language.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python scripts/validate_corpus.py \
  --input data/gold/corpus.jsonl \
  --schema configs/corpus.schema.json

python scripts/build_indicgenbench_benchmark.py \
  --output-dir data/benchmark/indicgenbench

python scripts/check_leakage.py \
  --training-file data/gold/corpus.jsonl \
  --benchmark-files data/benchmark/indicgenbench/*.jsonl \
  --report reports/leakage.json

python scripts/build_splits.py \
  --input data/gold/corpus.jsonl \
  --output-dir data/gold/splits

python scripts/train_seq2seq.py \
  --config configs/mt5_small.yaml

python scripts/evaluate_model.py \
  --model-dir outputs/mt5-small/best \
  --test-file data/benchmark/test.jsonl \
  --output-dir reports/mt5-small

uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The sample records are templates only. Replace them with native-speaker-reviewed data before training.
