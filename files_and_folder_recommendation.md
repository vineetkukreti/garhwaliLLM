Here's a target schema for the repo, based on the architecture doc and what's actually in your tree.

## Proposed structure

```text
garhwali-mt/
│
├── src/garhwali_mt/              # ONE core codebase (importable, tested)
│   ├── config/
│   │   ├── settings.py
│   │   └── loader.py             # yaml → dataclass, config composition/overrides
│   ├── data/
│   │   ├── loader.py
│   │   ├── preprocessing.py
│   │   ├── normalization.py      # moved up from src/garhwali_mt/normalization.py
│   │   ├── splitting.py
│   │   ├── validation.py
│   │   └── leakage.py            # from scripts/check_leakage.py
│   ├── linguistics/              # NEW — currently scattered in pipelines/
│   │   ├── lexicon.py
│   │   ├── grammar_rules.py
│   │   ├── matrices.py
│   │   ├── dialect.py            # Srinagariya / Kumaoni filtering
│   │   └── templates.py          # controlled generation
│   ├── models/
│   │   ├── factory.py
│   │   ├── training.py
│   │   └── generation.py
│   ├── evaluation/
│   │   ├── evaluator.py
│   │   ├── metrics.py
│   │   └── diagnostics.py        # rule-slice / challenge-set scoring
│   ├── inference/
│   │   ├── engine.py             # from src/garhwali_mt/inference.py
│   │   └── batch.py
│   ├── pipelines/
│   │   ├── preparation.py
│   │   ├── training.py
│   │   └── evaluation.py
│   ├── services/
│   │   ├── feedback.py
│   │   └── review.py             # from src/garhwali_mt/review.py
│   ├── utils/
│   │   ├── paths.py
│   │   ├── logging.py
│   │   ├── metadata.py
│   │   ├── manifest.py           # run_manifest / sha256 writing
│   │   └── reproducibility.py
│   ├── io.py
│   └── exceptions.py
│
├── app/                          # serving layer only, no ML logic
│   ├── api/
│   │   ├── routes/{speech,system,translation}.py
│   │   ├── dependencies.py
│   │   └── schemas.py
│   ├── ui/
│   │   ├── server.py
│   │   ├── views.py
│   │   └── templates/{annotate,speak}.html   # single copy
│   ├── services/annotate.py
│   └── main.py
│
├── configs/
│   ├── base.yaml
│   ├── data/            v1_synthetic.yaml … v4_1_golden.yaml
│   ├── model/           mt5_small.yaml, byt5_small.yaml, nllb_600m.yaml
│   ├── linguistic/      gbm_grammar_rules.yaml, label_studio_translation.xml
│   ├── experiments/     exp_001_mt5_v1.yaml … exp_NNN_*.yaml
│   └── schemas/         corpus.schema.json, experiment.schema.json, manifest.schema.json
│
├── data/                         # git-ignored except manifests/README
│   ├── raw/
│   │   ├── linguistic_sources/{benjwal_scans,PahariLI,…}
│   │   ├── datasets/             # the loose CSV/docx/jsonl now at data/raw/
│   │   └── ocr_models/tessdata/
│   ├── staging/                  # candidates awaiting audit
│   │   ├── v3_candidates/
│   │   └── v4_candidates/
│   ├── curated/                  # ONE place for released dataset versions
│   │   ├── v1/{corpus.jsonl,splits/,manifest.json,README.md}
│   │   ├── v2/
│   │   ├── v3/
│   │   ├── v4/
│   │   └── v4_1/
│   ├── benchmark/
│   │   ├── indicgenbench/
│   │   ├── challenge/
│   │   └── diagnostic/           # rule_slices/ from grammar_and_lexicon
│   ├── archive/                  # frozen, never edited
│   └── manifests/                # source_registry.csv, *.sha256 (COMMITTED)
│
├── resources/                    # renamed grammar_and_lexicon/ — inputs, not data splits
│   ├── lexicon/     lexicon_core_117.jsonl, lexicon_master_expanded.jsonl, …
│   ├── grammar/     grammar_rules*.jsonl, morphology_paradigms.jsonl
│   ├── matrices/    *_matrix.json, matrix_synthetic_pairs*.jsonl
│   ├── review/      native_review_queue.jsonl, manual_audit_flags.json
│   └── manifest.json
│
├── experiments/                  # MISSING TODAY — the research record
│   ├── experiment_registry.csv
│   └── exp_014_mt5_v2_tuned/
│       ├── config.yaml           # frozen copy of configs/experiments/…
│       ├── metadata.json
│       ├── metrics.json
│       ├── predictions.jsonl
│       ├── notes.md              # hypothesis / result / decision
│       └── plots/
│
├── artifacts/                    # git-ignored, large binaries
│   ├── runs/<exp_id>/            # checkpoints, trainer_state, training_args
│   ├── promoted_models/garhwali_mt_v4_mt5/
│   └── README.md
│
├── workflows/                    # research code, allowed to be messy
│   ├── data_generation/
│   │   ├── v3/{plans/,scripts/,prompts/,archive/}
│   │   └── v4/{plans/,scripts/,prompts/}
│   ├── extraction/               # parse_dhyani, kruti_dev_converter, OCR
│   ├── audit/                    # multi_agent_corpus_audit, council quarantine
│   └── README.md
│
├── scripts/                      # thin CLIs only — argparse + call into src/
│   ├── prepare_data.py
│   ├── train.py
│   ├── evaluate.py
│   ├── predict.py
│   ├── build_splits.py
│   ├── check_leakage.py
│   ├── build_benchmark.py
│   ├── validate_corpus.py
│   └── dev_up.py
│
├── reports/
│   ├── baselines/m0/
│   ├── evaluation/<exp_id>/{metrics.json,predictions.jsonl}
│   ├── benchmarks/
│   ├── audits/                   # multi_agent_audit, quarantine ledgers
│   ├── stress_tests/
│   └── leakage/
│
├── releases/{v2,v3,v4,benchmarks}/
│
├── notebooks/
│   ├── exploration/
│   ├── experiments/  mt5_v1…v4.ipynb
│   ├── analysis/
│   └── archive/
│
├── docs/
│   ├── specifications/
│   ├── guides/
│   ├── milestones/{v2,v3,v4}/
│   ├── research/
│   ├── technical_handbook/
│   └── architecture.md
│
├── tests/                        # mirror src/ layout
│   ├── unit/{data,models,evaluation,linguistics}/
│   ├── integration/
│   └── fixtures/
│
├── AGENTS.md  CLAUDE.md  README.md
├── pyproject.toml  requirements.txt  .env.example  .gitignore
```

## Naming conventions

| Thing | Pattern | Example |
|---|---|---|
| Experiment | `exp_NNN_<model>_<data>_<change>` | `exp_014_mt5_v2_tuned` |
| Config | matches experiment dir | `configs/experiments/exp_014_mt5_v2_tuned.yaml` |
| Run dir | `artifacts/runs/<exp_id>/` | `artifacts/runs/exp_014_mt5_v2_tuned/` |
| Dataset | `vN` / `vN_M` only | `data/curated/v4_1/` |
| Report | `reports/evaluation/<exp_id>/` | keyed to experiment, not model name |

Every run writes `metadata.json` with: `experiment_id, dataset_version, dataset_sha256, model, seed, git_commit, parent_experiment, status, description`.

## Migration mapping from your current tree

| Current | Action |
|---|---|
| `artifacts/runs/garhwali_mt_standalone/{configs,data,scripts,src}` | **Delete.** It's a full second copy of the repo — the exact anti-pattern the doc forbids. Keep only its `outputs/` and `reports/`, remapped to experiment IDs. |
| `app/templates/` vs `app/ui/templates/` | Duplicate files. Keep `app/ui/templates/`, delete the other. |
| `scripts/train.py` + `scripts/train_seq2seq.py` | Merge into one `scripts/train.py`; model choice comes from config. |
| `scripts/evaluate.py` + `scripts/evaluate_model.py` | Same — merge. |
| `pipelines/v3_generation/scripts/` (~130 files: `build_b01`…`b34`, `tune_b32_round3`, `fix_b33_c2`, `test_ttr_boost`…) | Move to `workflows/data_generation/v3/archive/`. Keep only `build_splits.py`, `check_leakage.py`, `validate_corpus.py`, `process_v3_pipeline.py` as live — and those should be duplicates of `scripts/`, so delete and point at the canonical ones. |
| `pipelines/v4_extraction/scripts/` | `workflows/extraction/` + promote `align_*`, `validate_v4_corpus.py` logic into `src/garhwali_mt/linguistics/`. |
| `data/v1…v4`, `data/gold/`, `data/staging/*_splits` symlinks | Flatten into `data/curated/vN/`. Drop the symlink layer — it makes provenance ambiguous. |
| `data/archive/garhwali_linguistic_extraction_v1/` vs `grammar_and_lexicon/` | Same content twice. Keep `resources/`, archive the other. |
| `grammar_and_lexicon/derived_diagnostic_v1/rule_slices/` | → `data/benchmark/diagnostic/` (it's an eval set, not a resource). |
| `outputs -> artifacts/outputs` | Delete symlink; use the real path. |
| `docs/research/experiment_ledger.csv` | → `experiments/experiment_registry.csv` (single source of truth). |
| `artifacts/models/{v1,v2}`, `artifacts/outputs/mt5-*` | Rename by experiment ID, move under `artifacts/runs/`; only validated ones go to `promoted_models/`. |
| `.agents`, `.claude`, `.codex`, `.zed`, `.vscode` | Fine, leave at root. |

## .gitignore additions

```gitignore
artifacts/**/*.safetensors
artifacts/**/*.pt
artifacts/**/*.pth
artifacts/**/*.bin
artifacts/**/*.model
data/raw/**
data/staging/**
data/curated/**
!data/**/README.md
!data/**/manifest.json
!data/**/split_report.json
!data/manifests/**
releases/**/*.zip
.env
```

Track the large binaries with DVC or push checkpoints to a Hugging Face repo — `model.safetensors` × ~20 checkpoints in git will make the repo unusable.

The single highest-value change is deleting `artifacts/runs/garhwali_mt_standalone/` and creating `experiments/` with the registry. Everything else is cosmetic by comparison.