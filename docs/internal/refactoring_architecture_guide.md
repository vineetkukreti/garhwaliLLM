You are a senior AI/ML engineer and Python software architect.

I want you to inspect and refactor this entire repository into a clean, maintainable, reusable, production-quality AI/ML project.

This is NOT a request to blindly rewrite the project.

First understand the existing repository, identify how data flows through the system, what models are trained, how preprocessing works, what notebooks/scripts are used, what outputs are generated, and what dependencies exist.

Then refactor the code incrementally while preserving the existing functionality.

# MAIN GOAL

I am an AI/ML engineer and this repository may contain:

- multiple dataset versions
- raw datasets
- cleaned datasets
- processed datasets
- training datasets
- evaluation/benchmark datasets
- notebooks
- preprocessing scripts
- training scripts
- evaluation scripts
- inference code
- multiple model versions
- checkpoints
- experiment outputs
- configuration files
- utility functions
- API/inference code
- temporary scripts
- generated files
- logs
- metrics
- plots
- model artifacts

I want the repository to clearly separate all of these concerns.

The final architecture should make it easy to answer:

1. Which dataset was used to train a model?
2. Which preprocessing pipeline was used?
3. Which configuration/hyperparameters were used?
4. Which model version produced a result?
5. How can I reproduce an old experiment?
6. How can I train a new version without changing source code?
7. How can I reuse preprocessing and inference logic?
8. How can notebooks use the same code as production scripts?
9. Where should a new model/dataset/experiment go?
10. Which files belong in Git and which should be ignored?

---

# PHASE 1 — UNDERSTAND THE CURRENT REPOSITORY

Before changing anything:

Inspect the complete repository recursively.

Understand:

- existing folders
- Python files
- notebooks
- datasets
- model files
- checkpoints
- configs
- APIs
- training scripts
- preprocessing scripts
- evaluation scripts
- utility functions
- duplicated code
- hardcoded paths
- hardcoded hyperparameters
- environment variables
- output directories
- naming conventions
- dependency files
- .gitignore
- README documentation

Create a short internal architecture map.

Identify:

- duplicated logic
- mixed responsibilities
- functions that should become reusable modules
- scripts containing reusable business/ML logic
- notebooks containing important logic that should move into Python modules
- hardcoded filesystem paths
- duplicated preprocessing
- duplicated model loading
- duplicated evaluation logic
- global variables
- magic numbers
- unnecessarily large files
- circular dependencies
- unused/dead code
- inconsistent naming
- versioned files such as `train_v1.py`, `train_v2.py`, `final2.py`, `latest.py`, etc.

Do NOT delete anything important without understanding its purpose.

---

# PHASE 2 — DESIGN THE TARGET ARCHITECTURE

Prefer an architecture similar to:

project-root/
│
├── README.md
├── pyproject.toml
├── requirements.txt
├── .gitignore
├── .env.example
│
├── configs/
│   ├── base.yaml
│   ├── data/
│   │   ├── v1.yaml
│   │   └── v2.yaml
│   ├── model/
│   │   ├── baseline.yaml
│   │   └── model_v2.yaml
│   └── experiments/
│       ├── exp001.yaml
│       ├── exp002.yaml
│       └── exp003.yaml
│
├── data/
│   ├── raw/
│   ├── external/
│   ├── interim/
│   ├── processed/
│   ├── training/
│   ├── validation/
│   ├── test/
│   └── benchmark/
│
├── notebooks/
│   ├── exploration/
│   ├── experiments/
│   ├── evaluation/
│   └── archive/
│
├── src/
│   └── <project_name>/
│       ├── __init__.py
│       │
│       ├── config/
│       │   ├── __init__.py
│       │   └── settings.py
│       │
│       ├── data/
│       │   ├── __init__.py
│       │   ├── loader.py
│       │   ├── preprocessing.py
│       │   ├── validation.py
│       │   └── splitting.py
│       │
│       ├── features/
│       │   ├── __init__.py
│       │   └── feature_engineering.py
│       │
│       ├── models/
│       │   ├── __init__.py
│       │   ├── factory.py
│       │   ├── training.py
│       │   ├── inference.py
│       │   └── serialization.py
│       │
│       ├── evaluation/
│       │   ├── __init__.py
│       │   ├── metrics.py
│       │   ├── evaluator.py
│       │   └── reports.py
│       │
│       ├── pipelines/
│       │   ├── __init__.py
│       │   ├── preprocessing_pipeline.py
│       │   ├── training_pipeline.py
│       │   ├── evaluation_pipeline.py
│       │   └── inference_pipeline.py
│       │
│       ├── utils/
│       │   ├── __init__.py
│       │   ├── logging.py
│       │   ├── paths.py
│       │   ├── reproducibility.py
│       │   └── io.py
│       │
│       └── exceptions.py
│
├── scripts/
│   ├── prepare_data.py
│   ├── train.py
│   ├── evaluate.py
│   ├── predict.py
│   └── benchmark.py
│
├── experiments/
│   ├── exp001/
│   ├── exp002/
│   └── README.md
│
├── artifacts/
│   ├── models/
│   ├── checkpoints/
│   ├── metrics/
│   ├── predictions/
│   └── reports/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── conftest.py
│
├── docs/
│   ├── architecture.md
│   ├── data_versioning.md
│   ├── training.md
│   └── experiments.md
│
└── logs/

Do NOT force this exact structure if the repository requires something different.

Adapt it intelligently to the current project.

---

# VERY IMPORTANT — SEPARATION OF CONCERNS

Refactor the project so responsibilities are clearly separated.

For example:

`data/loader.py`
should only know how to load datasets.

`data/preprocessing.py`
should contain reusable transformations.

`data/validation.py`
should validate schema/data quality.

`models/training.py`
should contain reusable training logic.

`models/inference.py`
should handle model loading and prediction.

`evaluation/metrics.py`
should contain metric implementations.

`pipelines/training_pipeline.py`
should orchestrate:

load data
→ validate
→ preprocess
→ split
→ create model
→ train
→ evaluate
→ save model
→ save metadata

Scripts such as:

scripts/train.py

should be THIN entry points.

They should call reusable code from `src/`.

Do NOT keep complex ML logic directly inside scripts.

---

# NOTEBOOK POLICY

Notebooks should primarily be used for:

- exploration
- visualization
- experimentation
- debugging
- analysis

Important reusable logic must NOT live only inside notebooks.

If a notebook contains:

- preprocessing
- dataset loading
- metric functions
- model construction
- inference
- reusable transformations

extract that logic into `src/`.

Then make notebooks import the reusable modules.

Example:

from project.data.preprocessing import preprocess_dataset
from project.models.training import train_model
from project.evaluation.metrics import calculate_metrics

Avoid copying functions between notebooks.

---

# DATA VERSIONING

The project may have things like:

data/v1/
data/v2/
dataset_final.csv
dataset_final2.csv
latest_dataset.csv

Clean this up.

Prefer meaningful versioning and metadata.

For example:

data/
    raw/
        v1/
        v2/

or:

data/
    processed/
        dataset_v1.csv
        dataset_v2.csv

depending on the project's current needs.

Create metadata where useful.

For example:

data/processed/v2/metadata.json

could contain:

{
  "version": "v2",
  "created_at": "...",
  "source": "...",
  "rows": 10000,
  "preprocessing_version": "v2",
  "description": "...",
  "parent_version": "v1"
}

Do not duplicate huge datasets unnecessarily.

If appropriate, recommend but do not automatically introduce heavy infrastructure such as DVC unless it clearly benefits the project.

---

# MODEL VERSIONING

Avoid random filenames such as:

model_final.pkl
model_latest.pt
best2.pt
new_model.pt

Use structured artifact directories.

Example:

artifacts/models/model_v1/
    model.pt
    config.yaml
    metrics.json
    metadata.json

artifacts/models/model_v2/
    model.pt
    config.yaml
    metrics.json
    metadata.json

Model metadata should ideally record:

- model version
- experiment ID
- dataset version
- preprocessing version
- training timestamp
- git commit if available
- model architecture
- hyperparameters
- metrics
- random seed
- framework/library versions

Example:

{
  "model_version": "v2",
  "experiment_id": "exp014",
  "dataset_version": "data_v3",
  "preprocessing_version": "prep_v2",
  "seed": 42,
  "metrics": {
    "bleu": 0.91,
    "chrf": 0.94
  }
}

Adapt metrics to the actual project.

---

# EXPERIMENT MANAGEMENT

Do NOT create:

train_v1.py
train_v2.py
train_v3.py
train_final.py
train_final_latest.py

Instead:

Keep ONE reusable training implementation.

Change experiments using configuration.

For example:

configs/experiments/exp001.yaml

dataset:
  version: v1

model:
  name: mt5-small

training:
  learning_rate: 0.0001
  epochs: 5
  batch_size: 8
  seed: 42

output:
  experiment_id: exp001

Then:

python scripts/train.py --config configs/experiments/exp001.yaml

Another experiment:

python scripts/train.py --config configs/experiments/exp002.yaml

The source code should generally not need to change just because:

- learning rate changes
- model changes
- dataset version changes
- batch size changes
- number of epochs changes
- preprocessing option changes

---

# CONFIGURATION MANAGEMENT

Move configurable values out of Python files when appropriate.

Examples:

- dataset paths
- model names
- epochs
- learning rate
- batch size
- seed
- max sequence length
- generation parameters
- train/test split
- checkpoint interval
- output directories

Use YAML/TOML/JSON/config objects as appropriate.

Do NOT over-engineer configuration.

Use environment variables for:

- API keys
- credentials
- tokens
- private endpoints

Create `.env.example`.

NEVER commit real secrets.

---

# PATH MANAGEMENT

Remove fragile paths such as:

../../../data/file.csv

or:

/home/user/project/data/file.csv

Create centralized path management.

Prefer pathlib.

Example concept:

PROJECT_ROOT
DATA_DIR
ARTIFACT_DIR
CONFIG_DIR

Paths should work regardless of where a script is executed from.

---

# REUSABILITY

Functions should preferably:

- have one responsibility
- receive inputs explicitly
- return outputs explicitly
- avoid hidden global state
- avoid modifying unrelated variables
- avoid hardcoded paths
- avoid hardcoded configuration
- be easy to unit test

For example, avoid:

def train():
    df = pd.read_csv("/some/path/data.csv")
    ...
    model.save("/some/path/model.pt")

Prefer:

def train_model(
    train_data,
    model,
    training_config,
):
    ...
    return trained_model, metrics

Let pipeline/orchestration code decide where data comes from and where artifacts go.

---

# MODEL FACTORY

If multiple models are supported, consider a model factory.

Conceptually:

create_model(config)

instead of spreading model initialization throughout different files.

Do not implement complicated design patterns unnecessarily.

---

# PIPELINES

Create clear reusable pipelines where appropriate.

For example:

prepare_data(config)

train_pipeline(config)

evaluate_pipeline(config)

predict_pipeline(config)

A training pipeline should be readable from top to bottom.

Avoid giant functions.

---

# LOGGING

Replace unnecessary `print()` statements with proper logging where appropriate.

Support levels:

DEBUG
INFO
WARNING
ERROR

Log important training information such as:

- experiment ID
- dataset version
- model name
- number of samples
- hyperparameters
- device
- training start/end
- checkpoint path
- evaluation metrics

Do not spam logs.

---

# REPRODUCIBILITY

Create reusable seed handling.

Set random seeds for libraries actually used by the project, for example:

- Python random
- NumPy
- PyTorch
- TensorFlow

when applicable.

Record the seed in experiment metadata.

---

# ERROR HANDLING

Add meaningful exceptions where appropriate.

Avoid things like:

except:
    pass

Avoid hiding important training failures.

Provide contextual errors such as:

DatasetValidationError
ModelLoadError
ConfigurationError

only where they improve clarity.

Do not create unnecessary custom exception classes.

---

# TYPE HINTS AND DOCSTRINGS

Add type hints to important reusable code.

Use concise docstrings describing:

- purpose
- important parameters
- return value
- exceptional behavior when useful

Do NOT fill the project with obvious comments.

Prefer readable code.

---

# TESTING

Add tests for the most important reusable components.

Prioritize tests for:

- preprocessing
- dataset validation
- dataset splitting
- configuration loading
- metrics
- model loading
- inference formatting
- serialization
- critical utility functions

Do not make tests depend on full GPU training.

Use tiny fixtures/sample datasets where possible.

---

# DEPENDENCIES

Inspect dependencies.

Identify:

- unused packages
- duplicated packages
- missing version constraints
- notebook-only dependencies
- training dependencies
- inference dependencies

Do not arbitrarily upgrade libraries if this could break the project.

Preserve compatibility.

If appropriate, consolidate project metadata using `pyproject.toml`.

---

# GITIGNORE

Ensure large/generated files are handled correctly.

Typically investigate ignoring:

.env
__pycache__/
*.pyc
.ipynb_checkpoints/
logs/
artifacts/checkpoints/
temporary outputs
cache directories
local environment directories

Do NOT blindly ignore model/data files that are intentionally tracked.

Understand the repository first.

---

# API / INFERENCE SEPARATION

If this repository contains FastAPI, Flask, Streamlit, Gradio, CLI, or other interfaces:

Do not put ML implementation directly inside route handlers or UI callbacks.

Instead:

API/UI
→ service/inference layer
→ preprocessing
→ model inference
→ postprocessing

Example:

@app.post("/predict")
async def predict(...):
    return prediction_service.predict(...)

rather than loading models and implementing preprocessing inside the endpoint.

Models should normally load once and be reused rather than loaded for every request.

---

# TRAINING VS INFERENCE

Training and inference should share the SAME reusable preprocessing whenever possible.

Avoid having:

training_preprocess()

and a completely separate inconsistent:

api_preprocess()

unless there is a genuine reason.

Prevent training-serving skew.

---

# FILE NAMING

Replace unclear names such as:

test2.py
new.py
latest.py
final.py
final2.py
temp.py
copy.py
model1.py

with names based on responsibility.

Do not rename files unnecessarily if they are already clear.

---

# VERSIONING PRINCIPLE

Code versions should normally come from Git.

Dataset/model/experiment versions should be represented through metadata/configuration/artifact directories.

Avoid cloning source files simply to preserve old versions.

Bad:

train_v1.py
train_v2.py
train_v3.py

Better:

scripts/train.py

+

configs/experiments/exp001.yaml
configs/experiments/exp002.yaml
configs/experiments/exp003.yaml

Git preserves changes to `train.py`.

---

# OPTIONAL EXPERIMENT TRACKING

Inspect whether this project would benefit from:

- MLflow
- Weights & Biases
- TensorBoard
- Hugging Face Hub
- DVC

Do NOT introduce them automatically unless the existing project already uses them or they solve a real problem.

If MLflow already exists, organize it properly rather than creating another experiment system.

---

# BACKWARD COMPATIBILITY

While refactoring:

- preserve current behavior
- preserve existing model outputs where reasonably possible
- avoid changing dataset semantics
- avoid changing preprocessing behavior accidentally
- avoid silently changing model parameters
- avoid breaking existing APIs

If a breaking change is unavoidable, document it.

---

# REFACTORING STRATEGY

Do the work incrementally.

Recommended approach:

1. inspect repository
2. map current architecture
3. identify risky areas
4. create target architecture
5. centralize paths/config
6. extract reusable data logic
7. extract reusable preprocessing
8. extract model creation/training
9. extract evaluation
10. create pipeline orchestration
11. simplify scripts
12. simplify notebooks
13. organize artifacts/data
14. add tests
15. update documentation
16. run existing tests/checks
17. run lightweight smoke tests
18. remove obsolete duplication only after verifying it is safe

Do NOT perform a giant destructive rewrite.

---

# IMPORTANT: BEFORE MOVING FILES

Before moving/renaming important files:

Search for references/imports throughout the entire repository.

Update:

- imports
- scripts
- notebook references where practical
- documentation
- shell commands
- config paths
- CI/CD paths
- Docker references
- API imports

Do not leave broken references.

---

# README

Update the README so another AI/ML engineer can understand:

## Project Overview

What the project does.

## Architecture

Explain major directories.

## Installation

How to create environment/install dependencies.

## Data

Where datasets live and how versions work.

## Prepare Data

Example command.

## Training

Example:

python scripts/train.py --config configs/experiments/exp001.yaml

## Evaluation

Example command.

## Inference

Example command.

## Experiments

Explain experiment configuration/versioning.

## Models

Explain where trained models/checkpoints are stored.

## Reproducibility

Explain seeds/configuration/version metadata.

## Development

Explain tests and code structure.

---

# ARCHITECTURE DOCUMENT

Create:

docs/architecture.md

Explain:

Data
↓
Validation
↓
Preprocessing
↓
Feature Engineering / Tokenization
↓
Training
↓
Evaluation
↓
Model Artifact
↓
Inference
↓
API/Application

Adapt this flow to the real repository.

---

# EXPERIMENT DOCUMENTATION

Create:

docs/experiments.md

Explain how I should create a new experiment.

For example:

1. create `configs/experiments/exp015.yaml`
2. select dataset version
3. select model configuration
4. select preprocessing options
5. run training
6. metrics/artifacts are saved automatically
7. metadata links model ↔ experiment ↔ dataset

---

# DATA DOCUMENTATION

Create:

docs/data_versioning.md

Explain the actual project's:

raw data
processed data
training data
validation data
test data
benchmark data

and how a new dataset version should be created.

---

# CODE QUALITY

Aim for:

- high cohesion
- low coupling
- clear interfaces
- reusable functions
- testable components
- predictable paths
- configuration-driven behavior
- minimal duplicated logic
- explicit data flow
- reproducible ML experiments

But avoid enterprise-level over-engineering.

This should remain practical for an AI/ML engineer working alone or in a small team.

---

# VERY IMPORTANT RULES

1. Do not delete datasets or trained models unless clearly safe.
2. Do not overwrite historical experiments.
3. Do not expose or print secrets.
4. Do not modify model behavior unnecessarily.
5. Do not introduce abstractions just for the sake of abstraction.
6. Do not convert every function into a class.
7. Prefer simple functions unless state/lifecycle genuinely requires a class.
8. Do not duplicate code.
9. Do not put reusable logic in notebooks.
10. Do not hardcode machine-specific paths.
11. Keep scripts thin.
12. Keep configuration outside training implementation.
13. Keep UI/API separate from ML logic.
14. Preserve reproducibility.
15. Use Git rather than duplicated Python files for source-code version history.

---

# EXPECTED WORKFLOW

First show me a concise assessment containing:

- current architecture
- major maintainability problems
- duplicated logic
- risky areas
- proposed target architecture
- files/folders you intend to create
- files you intend to move/refactor
- things you intentionally will NOT change

Then begin the refactoring.

Do not stop after merely giving recommendations.

Actually modify the repository.

After each major refactoring stage:

- verify imports
- run relevant tests
- run Python compile/import checks
- run a lightweight smoke test where possible

Continue fixing problems you introduce.

---

# FINAL OUTPUT

When finished, give me:

1. Final folder tree
2. Main architectural changes
3. Files created
4. Files moved/renamed
5. Files removed and why
6. Important reusable modules created
7. Configuration system
8. Data versioning approach
9. Model versioning approach
10. Experiment management approach
11. Tests added
12. Commands for:
   - preparing data
   - training
   - evaluating
   - inference
   - tests
13. Any remaining technical debt
14. Recommended next improvements

The most important objective is:

A new AI/ML engineer should be able to clone this repository, understand the architecture, select a dataset/configuration, reproduce an existing experiment, train a new model version, evaluate it, and use it for inference without needing to understand random notebooks or duplicated scripts.

Start by inspecting the repository.