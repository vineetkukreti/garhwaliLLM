# Repository Refactor Plan

Status: proposed (not executed)
Target: bring the tree into conformance with `REPO_RULES.md` and
`files_and_folder_recommendation.md`.

## 1. Measured starting state

| Fact | Value | Rule violated |
|---|---|---|
| `.git` pack size | 3.33 GiB, of which **3398 MB is one blob**: `results/garhwali_mt_results_20260905-0704.zip` | 16 (no file >10 MB in git) |
| `artifacts/runs/garhwali_mt_standalone/` | **14 GB**, a full second copy of the repo (configs, data, scripts, src) | 15, 24.1 |
| `artifacts/` total / `releases/` total | 23 GB / 3.4 GB, both untracked | — |
| Tracked files >10 MB | 4 (`data/v1/*`, `data/v1/splits*`) up to 13 MB | 16 |
| Symlinks between tracked dirs | 9 (`outputs`, `data/staging/*_splits`, `data/garhwali_linguistic_extraction_v1`, …) | 15 |
| Duplicate scripts | `train.py`+`train_seq2seq.py`, `evaluate.py`+`evaluate_model.py`, `predict.py`+`translate.py` | 7 |
| Duplicate templates | `app/templates/` == `app/ui/templates/` (byte-identical) | 15 |
| `pipelines/v3_generation/scripts/` | 120 files (`build_b01`…`b34`, `tune_b32_round3`, `fix_b33_c2`) | 24.2 |
| `pipelines/v4_extraction/scripts/` | 19 files | 1 |
| Missing top-level dirs | `experiments/`, `resources/`, `workflows/`, `archive/`, `scratch/`, `tmp/`, `data/curated/` | 1 |
| Missing files | `Makefile`, `CHANGELOG.md`, `DATA_LICENSES.md`, `configs/schemas/`, `docs/decisions/` | 7, 8, 10, 20, 21 |
| Tests | 18 test files vs 32 `src/` modules | 6, 18 |

Uncommitted work already in the tree: the `docs/` renumber into
`docs/{guides,milestones,specifications}/` is done but unstaged, alongside
`REPO_RULES.md` and `files_and_folder_recommendation.md`.

## 2. Sequencing principle

Each phase ends with `pytest -q` green and one conventional commit. No phase mixes a
file move with a code change — moves land first so `git log --follow` stays readable.

## Phase 0 — Safety net  (Opus, manual)
1. `git checkout -b refactor/repo-structure`
2. Commit the current working tree as-is (`chore: snapshot pre-refactor state`), so the
   docs renumber is recoverable.
3. Record the baseline: `pytest -q` result and `git rev-parse HEAD` into
   `docs/specifications/REFACTOR_PLAN.md` progress log below.

## Phase 1 — Git history surgery  (Opus, manual, **needs explicit consent**)
Removes the 3398 MB zip blob from all 8 commits with `git filter-repo`. Expected
`.git`: 3.33 GiB → ~40 MB. Requires `git push --force` to
`git@github.com:vineetkukreti/garhwaliLLM.git` and rewrites every commit SHA.
Deferred and skippable — nothing else in this plan depends on it.

## Phase 2 — Structural moves, zero code change  (Sonnet subagent)
- Create `experiments/ resources/ workflows/ archive/ scratch/ tmp/ data/curated/`
  each with a `README.md` stating its rule-1 purpose.
- `git rm -r` **`artifacts/runs/garhwali_mt_standalone/`** (14 GB, untracked on disk —
  preserve only its `outputs/` and `reports/` remapped to experiment IDs).
- Delete `app/templates/` (identical duplicate of `app/ui/templates/`); repoint
  `app/annotate.py` and `app/ui/server.py` at the surviving path.
- Resolve all 9 symlinks to their real location; delete the `outputs -> artifacts/outputs`
  link.
- `grammar_and_lexicon/` → `resources/{lexicon,grammar,matrices,review}/`;
  its `derived_diagnostic_v1/rule_slices/` → `data/benchmark/diagnostic/`.
- `pipelines/v3_generation/scripts/` (120 files) → `workflows/data_generation/v3/archive/`;
  `pipelines/v4_extraction/` → `workflows/extraction/`; `pipelines/prompts/worker_prompts/`
  → `workflows/data_generation/v3/prompts/`.
- `data/{v1,v2,v3,v4,gold}` → `data/curated/vN/`; append every move to
  `archive/ARCHIVE_INDEX.md`.
- Update `.gitignore` per the recommendation doc; untrack the 4 tracked >10 MB data files,
  writing their SHA256 into `data/manifests/`.

## Phase 3 — Script consolidation  (Sonnet subagent)
- Merge `train_seq2seq.py` into `train.py`, `evaluate_model.py` into `evaluate.py`,
  `translate.py` into `predict.py`. Differences become config fields, never new scripts.
- Every surviving script: `--config`, `--set key=value`, `--dry-run`, ≤100 lines,
  argparse + one call into `src/`.
- Write the `Makefile` with the canonical targets: `prepare`, `train`, `evaluate`,
  `predict`, `test`, `lint`, `leakage`.
- Move `build_*`/`import_*`/`audit_*` one-off scripts out of `scripts/` into `workflows/`.

## Phase 4 — `src/` layout  (Sonnet subagent)
- `normalization.py` → `data/normalization.py`; `quality.py` → `data/quality.py`;
  `inference.py` → `inference/engine.py`; `review.py` → `services/review.py`.
- New `src/garhwali_mt/linguistics/{lexicon,grammar_rules,matrices,dialect,templates}.py`
  holding logic currently duplicated across `pipelines/`.
- New `src/garhwali_mt/config/loader.py` implementing rule-8 config composition
  (`base` → `model` → `data` → `experiment`).
- New `utils/manifest.py` (run manifest + SHA256 writing).
- Each moved module leaves a shim emitting `DeprecationWarning` (rule 4), removed after
  the next dataset release.
- `task_prefix()` and `NLLB_LANG_CODES` keep their exact current behaviour — changing
  either defines a new experiment, so this phase must not touch them.

## Phase 5 — Experiment records  (Sonnet subagent)
- Backfill `experiments/exp_NNN_*/` from existing `reports/` and `artifacts/outputs/`,
  each with `config.yaml`, `metadata.json`, `metrics.json`, `notes.md`.
- Runs whose provenance cannot be reconstructed are recorded `status: exploratory`
  rather than invented.
- `scripts/build_experiment_registry.py` regenerates
  `experiments/experiment_registry.csv` from the `metadata.json` files;
  `docs/research/experiment_ledger.csv` is deleted.

## Phase 6 — Gates  (Sonnet subagent)
CI + pre-commit: duplicate tracked path check, >10 MB file reject, banned-filename check
(`final|new|old|latest|fixed|copy|temp`), symlink-between-tracked-dirs check, config
schema validation against `configs/schemas/`, `check_leakage.py`, `nbstripout`, `ruff`,
`pytest`.

## Phase 7 — Docs sync  (Opus)
Rewrite `CLAUDE.md` + `AGENTS.md` against the new tree (the current `CLAUDE.md` is
already wrong: it claims the repo is not a git repository). Create `CHANGELOG.md`,
`DATA_LICENSES.md`, `docs/decisions/` with ADR-001 recording this refactor.

## 3. Model assignment
Opus (this session) plans, reviews every subagent diff, and runs the destructive steps.
Sonnet subagents execute phases 2–6 — each is mechanical and independently verifiable.
There is no Codex CLI wired into this session; see the note in the handover.

## 4. Progress log
| Phase | Status | Commit | pytest |
|---|---|---|---|
| 0 | not started | — | — |
