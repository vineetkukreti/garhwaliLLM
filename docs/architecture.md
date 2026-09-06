# Architecture

## System flow

```text
source files
    ↓ import / provenance capture
candidate JSONL
    ↓ normalization + schema/quality validation
versioned group-aware train / validation / test splits
    ↓ shared source formatting + tokenization
configuration-selected model factory
    ↓ training pipeline
run manifest + checkpoints + best model + validation metrics
    ↓ evaluation pipeline on a held-out or benchmark split
predictions + aggregate/sliced metrics
    ↓ shared Translator service
predict CLI / FastAPI / browser UI
```

## Responsibility map

| Area | Owns | Must not own |
|---|---|---|
| `garhwali_mt.config` | YAML composition, required keys, root-relative paths | model construction |
| `garhwali_mt.data.loader` | loading configured dataset files | normalization policy |
| `garhwali_mt.data.preprocessing` | shared input formatting and tokenization | file locations |
| `garhwali_mt.data.validation` | fast pipeline contracts | Gold promotion |
| `garhwali_mt.data.splitting` | deterministic `split_group` assignment | corpus authorship |
| `garhwali_mt.models.factory` | tokenizer/model loading | training orchestration |
| `garhwali_mt.models.training` | Trainer construction and training lifecycle | CLI parsing |
| `garhwali_mt.models.generation` | deterministic decoding defaults | API routing |
| `garhwali_mt.evaluation` | generation, metrics, evaluation reports | training data mutation |
| `garhwali_mt.pipelines` | readable end-to-end orchestration | UI behavior |
| `garhwali_mt.services` | feedback record construction/persistence | HTTP validation |
| `garhwali_mt.inference.Translator` | long-lived single-item translation service | HTTP concerns |
| `app/` | request validation, concurrency, HTTP/status mapping | model algorithms |
| `scripts/` | arguments, logging setup, output presentation | reusable ML logic |

Legacy modules `garhwali_mt.io`, `normalization`, `quality`, and `review` remain
stable public interfaces. The refactor builds around them rather than forcing a
breaking move.

## Configuration and paths

Experiment YAML may declare `extends` as one path or a list. Parent paths are
relative to the declaring YAML. Later parents and the experiment file override
earlier values recursively. Dataset and artifact paths resolve against the
checkout root, so execution does not depend on the current directory.

Secrets never belong in YAML. Runtime credentials come from environment
variables documented in `.env.example`.

## Training-serving consistency

`format_source_text()` is used by training, evaluation, and inference. mT5/ByT5
receive the same normalized task prefix; NLLB receives normalized text and its
language-code convention. Decoding defaults live in `models/generation.py` and
are shared by evaluation and live inference.

## Artifact lineage

Before training, the pipeline writes `run_manifest.json` containing:

- experiment/model/dataset/preprocessing versions and data tier;
- full resolved configuration;
- SHA-256 hashes for every composed YAML and both input splits;
- remote model name and revision;
- seed, UTC timestamp, Git commit, Python/platform, and library versions.

The directory is then populated with Trainer checkpoints, `best/`, and final
metrics. Existing experiment directories are historical evidence; assign a new
ID/output path instead of overwriting them.

## Backward compatibility

`train_seq2seq.py`, `evaluate_model.py`, and `translate.py` were merged into
their canonical counterparts (`train.py`, `evaluate.py`, `predict.py`) during
the Phase 3 script consolidation; the separate compatibility scripts no longer
exist. Existing data/model files were not moved or deleted.
