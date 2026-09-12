# Garhwali MT · Neural Machine Translation & Linguistic Research Platform

Garhwali MT is an end-to-end research toolkit and full-stack application for **Garhwali (`gbm`, Devanagari) ↔ Hindi (`hi`, Devanagari)** neural translation. It supports multilingual sequence-to-sequence model fine-tuning (mT5-small, byT5-small, NLLB-600M, and QLoRA), diagnostic linguistic capability testing, native speaker elicitation, and human-in-the-loop review.

---

## 🏗️ Repository Architecture

```text
Garhwali MT model/
├── frontend/                   # 🖥️ Unified Web UI (React + TypeScript + Vite)
│   ├── src/views/              # Model Playground, Diagnostics, Annotator Studio, Data Explorer, Review Desk
│   ├── src/services/           # REST API & Audio STT / TTS integration
│   ├── src/components/         # Modular layout, stats, drawers, and modal controls
│   └── package.json
│
├── backend/                    # 🚀 Production FastAPI Unified Backend Service
│   ├── app/main.py             # Single FastAPI entrypoint mounting all modular routers
│   ├── app/api/routes/         # inference, speech, annotation, review, diagnostics, system
│   ├── app/core/               # Neural MT translator, Sarvam speech client, leakage validator
│   ├── app/services/           # AnnotationService, BenchmarkService, ReviewService
│   ├── app/models/             # Pydantic request/response schemas
│   └── run_server.py           # CLI server runner (python backend/run_server.py)
│
├── pipelines/                  # ⚙️ ML Engineering & Training Pipelines
│   ├── registry.py             # Version Registry tracking iterations V1 -> V4
│   ├── pipeline_runner.py      # Unified CLI runner (python -m pipelines.pipeline_runner)
│   ├── data_preparation/       # Normalization, schema validation, leakage gates & split builders
│   ├── training/               # HF Seq2Seq fine-tuning & QLoRA pipelines
│   └── evaluation/             # chrF++, SacreBLEU, length ratios & challenge slicing
│
├── configs/                    # 📋 Declarative YAML configs (data splits, model architectures, hyperparameters)
├── data/                       # 🗄️ Access-separated data layers (raw, staging, curated/gold, benchmark)
├── resources/                  # 📚 Linguistic knowledge bases (Chatak 1959 grammar, core_117 lexicon)
├── releases/                   # 📦 Versioned model releases & artifacts (v1, v2, v3, v4, kaggle_bundles)
├── experiments/                # 🔬 Experiment registry & tracking ledgers
├── reports/                    # 📊 Benchmark evaluation reports & audit logs
├── workflows/                  # 🛠️ Research & generation scripts (v3 generation, v4 extraction & preparation)
├── src/                        # 🧠 Core Python library (`garhwali_mt`)
└── tests/                      # 🧪 Pytest test suites (125 tests passing)
```

---

## ⚡ Quick Start

### 1. Environment Setup
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && pip install -e .
```

### 2. Run the Unified Backend API
```bash
PYTHONPATH="backend:src" python backend/run_server.py --port 8000
```
- Interactive Swagger API Documentation: `http://localhost:8000/docs`
- Redoc API Documentation: `http://localhost:8000/redoc`

### 3. Run the Unified Frontend UI
```bash
cd frontend
npm run dev
```
- Web Application: `http://localhost:5173`

---

## 📊 Model Version Registry

| Version | Name | Architecture | Dataset Size | chrF++ | BLEU | Leakage Rate | Status |
|---|---|---|---|---|---|---|---|
| **V1.0** | Classical Baseline | mT5-small | 48 pairs | 42.1 | 11.2 | 38.5% | `deprecated` |
| **V2.0** | Closed Template Baseline | mT5-small | 19,982 pairs | 68.4 | 24.5 | 22.1% | `archived` |
| **V3.0** | Balanced Multi-Aspect Batches | mT5-small | 5,000 pairs | 78.4 | 31.8 | 11.2% | `production_candidate` |
| **V4.0** | Archival & Native Gold Hybrid | mT5-small / byT5 | 8,642 pairs | 83.9 | 36.4 | 6.8% | `active_gold` |

---

## 🛠️ ML Engineering Pipelines

```bash
# View model iteration registry
PYTHONPATH=. python -m pipelines.pipeline_runner --stage registry

# Run data preparation & normalization
PYTHONPATH=. python -m pipelines.pipeline_runner --stage prepare

# Run fine-tuning training pipeline
PYTHONPATH=. python -m pipelines.pipeline_runner --stage train --config configs/mt5_small.yaml

# Run evaluation & challenge set diagnostics
PYTHONPATH=. python -m pipelines.pipeline_runner --stage eval
```

---

## 🧪 Testing & Verification

```bash
# Run the complete test suite (125 unit & integration tests)
pytest -q

# Build the frontend production bundle
cd frontend && npm run build
```
