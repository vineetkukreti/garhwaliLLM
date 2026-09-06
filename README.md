# Garhwali MT

Garhwali MT is a research toolkit and local application for Garhwali (`gbm`)
↔ Hindi (`hi`) translation in Devanagari. It fine-tunes multilingual
sequence-to-sequence models; it is not a general chatbot or a foundation model.

The code supports data normalization and validation, deterministic splitting,
configuration-driven mT5/ByT5/NLLB experiments, reproducible evaluation,
single-text inference, a FastAPI service, speech input/output, and native-speaker
annotation. Data quality labels are deliberately separate from technical schema
validation: candidate or SILVER corpora do not become Gold because a validator
passes.

## Current status

- The API/UI and annotation application are operational when their optional
  model/API dependencies are configured.
- V1 is an experimental synthetic reproduction corpus.
- V2 contains 9,991 accepted base pairs / 19,982 directional SILVER rows. It is
  suitable for experiments, not trustworthy evaluation claims.
- V3 files are candidate/SILVER material pending native-speaker review.
- V4/V4.1 artifacts contain mixed provenance. Their generated audit metadata is
  not independent evidence of human review; retain research/candidate status
  until reviewer identities and source rights are verified.
- Benchmark data is evaluation-only and must never enter training splits.

See [data versioning](docs/data_versioning.md) and [current historical status](docs/guides/12_CURRENT_STATUS.md)
before selecting a corpus.

## Architecture

```text
configs/experiment -> data load/validate -> shared preprocessing -> model factory
                  -> training pipeline -> manifest/checkpoints/best model
                  -> evaluation pipeline -> predictions/metrics
                  -> shared inference runtime -> CLI/FastAPI/UI
```

```text
.
├── app/                         # FastAPI routes, browser UI, speech/annotation adapters
├── artifacts/                   # Generated experiment/model/report convention
├── configs/                     # Base, model, dataset, and composed experiment YAMLs
│   ├── base.yaml
│   ├── data/                    # v1_synthetic, v2_silver, v3_gold, v4_production, v4_1_golden
│   ├── model/                   # mt5_small, byt5_small, nllb_600m
│   └── experiments/             # exp_v1_mt5, exp_v2_mt5, exp_v3_mt5, exp_v4_mt5
├── data/                        # Raw, staging, versioned (v1-v4), Gold (v4.1), benchmark
├── docs/                        # Complete technical roadmap (00–26), handbook, specs
│   └── technical_handbook/      # 50+ page engineering manual (PDF, TeX, HTML)
├── evaluation/                  # Diagnostics and stress tests
├── experiments/                 # Experiment policy and run tracking
├── grammar_and_lexicon/         # Linguistic ground truth, matrices, paradigms, lexicons
├── notebooks/                   # Versioned fine-tuning notebooks (v1 to v4)
├── pipelines/                   # Dedicated v3 generation and v4 extraction pipelines
├── prompts/                     # Orchestrator and worker prompt definitions
├── releases/                    # Release zip archives and verification manifests
├── reports/                     # Audit ledgers, benchmark summaries, quarantine logs
├── scripts/                     # Thin CLI entry points (train, eval, predict, audit)
├── src/garhwali_mt/             # Production Python package
└── tests/                       # CPU-safe unit and integration test suite
```

The detailed map and ownership rules are in [architecture.md](docs/architecture.md) and the comprehensive [Developer and Agent Architecture Guide](docs/specifications/DEVELOPER_AND_AGENT_ARCHITECTURE_GUIDE.md).

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e '.[dev]'
```

`requirements.txt` remains available for hosted notebooks and legacy setup.
`ffmpeg` is an external runtime dependency for browser WebM/Opus speech input.

Copy `.env.example` to `.env` only for local secrets. Never commit `.env`.

## Data preparation

The generic preparation command expects schema-shaped JSONL with raw text and a
stable `split_group`; it normalizes text, keeps groups together, writes three
splits, and records `metadata.json`:

```bash
python scripts/prepare_data.py \
  --input data/staging/my_candidates.jsonl \
  --output-dir data/staging/my_version_splits \
  --dataset-version my-version \
  --data-tier candidate
```

Use specialized import/build/review scripts for their corresponding sources;
do not use this generic command to bypass corpus review or Gold promotion.

## Training

Run the composable example from any working directory after installation:

```bash
python scripts/train.py --config configs/experiments/exp_v2_mt5.yaml
```

Override any hyperparameter with a repeatable `--set key=value`, e.g.:

```bash
python scripts/train.py --config configs/mt5_v2_defensible.yaml --set learning_rate=0.0001
```

Every new run should have a unique `experiment_id` and `output_dir`. The output
contains `run_manifest.json`, checkpoints, `best/`, and `final_metrics.json`.
The manifest records config and dataset hashes, model revision, seed, Git commit,
timestamp, and relevant package versions.

## Evaluation

```bash
python scripts/evaluate.py --config configs/evaluate.yaml \
  --set model_dir=artifacts/experiments/exp-v2-mt5-defensible/best \
  --set test_file=data/staging/v2_splits/test.jsonl \
  --set output_dir=artifacts/reports/exp-v2-mt5-defensible-test \
  --set model_type=mt5 --set num_beams=4
```

This writes `predictions.jsonl` and `metrics.json` with SacreBLEU, chrF++, exact
match, per-direction/per-rule slices, latency, warning counts, and grammar flags.
Scores on synthetic/SILVER references must be labeled accordingly.

## Inference and application

```bash
python scripts/predict.py --config configs/predict.yaml \
  --set model_dir=artifacts/experiments/exp-v2-mt5-defensible/best \
  --set source_lang=hi --set target_lang=gbm --set text='मैं ठीक हूँ।'
```

Start the complete local stack with `Ctrl+Shift+B` in VS Code or:

```bash
python scripts/dev_up.py --model-path artifacts/experiments/exp-v2-mt5-defensible/best
```

The launcher selects free ports without stopping unrelated processes. For the
API alone:

```bash
export GARHWALI_MODEL_PATH=artifacts/experiments/exp-v2-mt5-defensible/best
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## Experiments and model versions

Code history belongs in Git. Dataset, model, and experiment identity belongs in
configuration and manifests—not copied `train_v2.py`/`final_model.py` files.
Follow [experiments.md](docs/experiments.md) to create a run and
[artifacts/README.md](artifacts/README.md) to publish one.

## Development

```bash
PYTHONPATH=.:src pytest -q
python -m compileall -q src scripts app tests
ruff check src scripts app tests
```

Tests are CPU-safe and do not require a full model download. A model-download
smoke test remains available through `scripts/smoke_test_training.py`.

## Project rules

- Never train on benchmark rows.
- Never call candidate/SILVER or synthetic agreement “Gold”.
- Keep raw and normalized text, provenance, license, and split-group fields.
- Keep both directions for one base pair in the same split.
- Pin remote model revisions for reportable runs.
- Do not overwrite an existing experiment directory.
- Keep reusable logic in `src/`; notebooks and scripts call that logic.
- Keep model weights, checkpoints, logs, local secrets, and generated reports out of Git.

## Documentation

Explore the complete **[Documentation Index (docs/README.md)](docs/README.md)**.

* **Core Architecture**: [Architecture](docs/architecture.md) · [Data Versioning](docs/data_versioning.md) · [Experiment Workflow](docs/experiments.md)
* **Specifications**: [Master Roadmap](docs/specifications/00_MASTER_ROADMAP.md) · [Corpus Spec](docs/specifications/02_CORPUS_SPECIFICATION.md) · [Linguistic Expert Guide](docs/specifications/17_GARHWALI_LINGUISTIC_EXPERT_GUIDE.md)
* **Operational Guides**: [Model Training Guide](docs/guides/05_MODEL_TRAINING_GUIDE.md) · [Evaluation Benchmark](docs/guides/04_BENCHMARK_AND_EVALUATION.md) · [Command Reference](docs/guides/10_COMMAND_REFERENCE.md)
* **Handbook**: [Technical Engineering Handbook (PDF/TeX/HTML)](docs/technical_handbook/)


Code licensing and dataset/model redistribution rights still require a final
release review. Public availability alone is not permission to train or publish.
