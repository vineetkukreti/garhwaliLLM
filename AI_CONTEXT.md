# Master AI Context & Project Specification: Kafal AI (Garhwali MT Platform)

This is the definitive context file for the **Garhwali Machine Translation ("Kafal AI")** platform. It must be provided to AI coding assistants at the start of every session to establish the domain context, architectural constraints, repository rules, and project objectives.

---

## 🎯 1. Project Vision & Goals

**Kafal AI** is an end-to-end research toolkit and full-stack web application designed for **Garhwali (`gbm`, Devanagari) ↔ Hindi (`hi`, Devanagari)** neural machine translation. It is NOT just a simple translation wrapper. It is a comprehensive platform built to handle:

1. **Robust Linguistic Research**: Diagnosing model failures, testing grammatical capability slices (e.g., gender, case, dialect variants like Srinagariya and Kumaoni).
2. **Data Curation Pipeline**: A strict pipeline for native speaker elicitation, blind second reviews, adjudication, and dialect purity enforcement.
3. **Model Fine-Tuning & Evaluation**: Standardized workflows for training Seq2Seq models (mT5, byT5, NLLB) with frozen benchmarks, deterministic seeds, and zero train/test leakage.
4. **Human-in-the-loop (HITL) UI**: A unified application where researchers and native speakers can interact with model generations, validate grammar, and label datasets.

---

## 🛠️ 2. Technology Stack

### **Frontend Interface (The Unified Workspace)**
- **Framework:** React + TypeScript + Vite.
- **Location:** `frontend/`
- **Key Modules:** Annotation Studio, Model Playground, Data Explorer, Infrastructure Health, and Checkpoint Comparisons.
- **Design Pattern:** Component-based UI with Slide-out Drawers (for audit trails/leakage checks), Modals (Feedback, Audio STT, Adjudication), and Dynamic Toasts.
- **Tooling:** Node.js, `npm run dev`, UI states prototyped strictly via `.pen` (Pencil) before implementation.

### **Backend Application (The API & Serving Layer)**
- **Framework:** FastAPI (Python 3.10+).
- **Location:** `backend/`
- **Architecture:** Uvicorn server running modular routers (`app/api/routes/inference.py`, `speech.py`, `annotation.py`). 
- **Rule:** The backend *only* serves API and UI requests. **No ML logic, training logic, or dataset manipulation exists here.**
- **Speech Integration:** Sarvam AI API (Saaras:v1 for Hindi-acoustic proxy STT; Bulbul:v3 for TTS).

### **ML Engine & Core Library**
- **Library:** PyTorch, Hugging Face `transformers` & `datasets`.
- **Models:** sequence-to-sequence models (`mT5-small`, `byT5-small`, `NLLB-600M`), leveraging QLoRA for efficient fine-tuning.
- **Location:** `src/garhwali_mt/`
- **Evaluation:** SacreBLEU, chrF++, length ratios, and customized linguistic challenge slicing.

---

## 🏗️ 3. Repository Architecture & Directory Purposes

The repository enforces extreme separation of concerns. Nothing is merged into `main` if it violates these boundaries.

```text
Garhwali MT model/
├── frontend/                   # 🖥️ Unified Web UI (React + TypeScript + Vite)
├── backend/                    # 🚀 FastAPI Unified Backend Service (app.main, routers)
├── pipelines/                  # ⚙️ ML Engineering (data prep, training, eval). Ran via pipeline_runner.py.
├── src/garhwali_mt/            # 🧠 Core Python library. Reusable, tested, importable ML/utility code.
├── configs/                    # 📋 Declarative YAML configs. Configs compose (base -> model -> data -> exp).
├── data/                       # 🗄️ Strict Data Layers:
│   ├── raw/                    # Untouched source data (Ignored in git, Append-only)
│   ├── staging/                # Candidates awaiting audit (Ignored)
│   ├── curated/                # Released versions (e.g., v4). Frozen. Tracked via manifests.
│   ├── benchmark/              # Evaluation sets. Frozen.
│   └── manifests/              # Tracked checksums (SHA256) of all datasets.
├── resources/                  # 📚 Linguistic rules, lexicons, grammar rules (Chatak 1959, core_117).
├── releases/                   # 📦 Frozen versions of released datasets/models. Ignored in git.
├── experiments/                # 🔬 One directory per experiment (EXP-NNN). Frozen once complete.
├── artifacts/                  # 🤖 Output models, checkpoints, and run metrics.
├── reports/                    # 📊 Generated metric logs and evaluations. Never hand-edited.
├── workflows/                  # 🛠️ Research/generation code and Jupyter notebooks. Can be messy.
├── tests/                      # 🧪 Pytest test suite mirroring src/. Must use fixtures, no network.
├── archive/                    # ⚰️ Deprecated code, old UI (legacy_app), unused datasets. Read-only.
├── scratch/                    # 🗑️ Personal throwaway space. Ignored by git. May be deleted anytime.
└── tmp/                        # ⏳ Machine-generated intermediates. Safe to rm -rf anytime.
```

---

## ⚖️ 4. Strict Coding Rules & Tenets

These rules are non-negotiable and strictly enforced by CI and peer review (extracted from `REPO_RULES.md`).

1. **Absolute Path Resolution:** NEVER hardcode paths like `"../data/..."`. Always use the robust resolver: `garhwali_mt.utils.paths.project_root()`.
2. **Environment & Import Safety:** Execution always requires setting the python path. E.g., `PYTHONPATH="backend:src"`. Do not use symlinks to fake imports.
3. **No Code Duplication:** No symlinks. No two scripts doing the same job (`train.py` vs `train_new.py` is banned). Differences must be handled via declarative YAML config.
4. **Data Immutability (The Frozen Rule):** Once a dataset (e.g., `v4.0`) is released in `data/curated/`, it is **frozen**. If data needs fixing, create a new version (e.g., `v4.1`), pass the leakage gate, and freeze it.
5. **The Leakage Gate:** A non-overrideable script (`check_leakage.py`) ensures 0% exact/normalized string overlap between `train` and `test` splits. Failing this blocks release permanently.
6. **No Phantom Artifacts:** No file over 10 MB in Git. Model weights and data are tracked outside via SHA256 manifests. Checkpoints are kept only as `best/` and the final step; intermediate checkpoints are scrubbed.
7. **Experiments Define Truth:** No model is discussed without an `EXP-NNN` directory. An experiment requires `config.yaml`, `metadata.json`, `metrics.json`, and `notes.md` (Hypothesis -> Setup -> Result -> Decision).
8. **Scripts vs. Core:** `scripts/` contains ONLY `argparse` routing (max ~100 lines). Actual logic resides in typed, tested functions within `src/`.
9. **Deprecation Pipeline:** Code doesn't just die. It gets a `# DEPRECATED: date` warning, then is eventually moved to `archive/`.

---

## 🚀 5. Execution Workflows & Daily Operations

### 1. Running the Platform (Unified Dev Mode)
The developer environment is multiplexed. Pressing `Ctrl+Shift+B` in VS Code/Zed triggers a combined tasks.json script that:
- Spawns the **FastAPI backend** on port `8000`.
- Spawns the **Vite frontend** on port `5173`.
- Opens the browser automatically via `npm run dev:open`.

*Manual Fallbacks:*
```bash
# Backend
PYTHONPATH="backend:src" python backend/run_server.py --port 8000

# Frontend
cd frontend && npm run dev
```

### 2. ML Pipeline Execution
All heavy lifting is done via the `pipeline_runner.py` entrypoint.
```bash
# Data normalization & split building
PYTHONPATH=. python -m pipelines.pipeline_runner --stage prepare

# Train the model based on a config
PYTHONPATH=. python -m pipelines.pipeline_runner --stage train --config configs/mt5_small.yaml

# Evaluate on benchmarks
PYTHONPATH=. python -m pipelines.pipeline_runner --stage eval
```

### 3. Adding New UI Features
When extending the frontend:
1. Always map out the UI in the Pencil design artifact (`screen_design.pen`) before writing code.
2. Ensure interaction flows (Button -> API Route -> Modal -> Toast) are explicit.
3. Keep modular UI components in `frontend/src/components/` and full view screens in `frontend/src/views/`.

### 4. Changing Core Logic
1. Work out the implementation in a `scratch/` script first.
2. Port the logic into `src/garhwali_mt/`.
3. Add a mirroring test in `tests/`. (A PR without tests will be rejected).
4. Update `app/` if the new logic needs to be exposed via the API.

---

## 📈 6. Model Registry (Current State)

| Version | Name | Architecture | Dataset Size | Status | Notes |
|---|---|---|---|---|---|
| **V1.0** | Classical Baseline | mT5-small | 48 pairs | `deprecated` | Overfitted |
| **V2.0** | Closed Template Baseline | mT5-small | 19,982 pairs | `archived` | High leakage |
| **V3.0** | Balanced Multi-Aspect | mT5-small | 5,000 pairs | `archived` | Better diversity |
| **V4.0** | Archival & Native Gold Hybrid | mT5-small/byT5 | 8,642 pairs | `active_gold` | Production Serving |

*When debugging model output, look at the active model tag in the Translation UI header to ensure you are routing to the correct V4 checkpoint.*
