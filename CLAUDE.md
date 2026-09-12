# CLAUDE.md

This file provides guidance for development and agent workflows in this repository.

## What this is

An end-to-end research toolkit and production application for **Garhwali (`gbm`, Devanagari) ↔ Hindi (`hi`, Devanagari)** neural machine translation. It features a React + TypeScript frontend, a FastAPI backend, and reproducible training/evaluation pipelines for multilingual models (mT5-small baseline, byT5-small, NLLB-600M, and QLoRA).

## Repository Organization

- **`frontend/`**: Unified React + TypeScript + Vite UI with the editorial review platform aesthetic. Contains Model Playground, Diagnostic Benchmark Tester, Annotation Studio, Data Explorer, Review Desk, and Quality Gates.
- **`backend/`**: Unified FastAPI REST backend service mounting inference, speech (Sarvam STT/TTS), annotation, review, and diagnostic routes.
- **`pipelines/`**: ML Engineering pipelines (`data_preparation`, `training`, `evaluation`, `data_generation`, and `registry.py`).
- **`configs/`**: Declarative YAML configurations for data, models, and experiments.
- **`data/`**: Access-separated data layers (`data/raw`, `data/staging`, `data/curated`, `data/benchmark`).
- **`resources/`**: Linguistic ground truth (Chatak 1959 grammar rules, lexicons, morphology paradigms).
- **`releases/`**: Packaged model checkpoints, datasets, and Kaggle bundles.
- **`src/garhwali_mt/`**: Core library package.
- **`tests/`**: Pytest test suite (125 tests passing).

## Quick Commands

```bash
# Setup
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && pip install -e .

# Run Tests
pytest -q

# Run Unified Backend API
PYTHONPATH="backend:src" .venv/bin/python backend/run_server.py --port 8000

# Run Unified Frontend UI
cd frontend && npm run dev
cd frontend && npm run build

# Run Pipelines
PYTHONPATH="." .venv/bin/python -m pipelines.pipeline_runner --stage registry
PYTHONPATH="." .venv/bin/python -m pipelines.pipeline_runner --stage prepare
PYTHONPATH="." .venv/bin/python -m pipelines.pipeline_runner --stage train
PYTHONPATH="." .venv/bin/python -m pipelines.pipeline_runner --stage eval
```
