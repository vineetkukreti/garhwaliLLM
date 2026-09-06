
# Repository Rules — Garhwali MT

Binding conventions for this repository. If a situation is not covered here, follow
**Rule 0** and then add the missing rule to this file in the same pull request.

**Rule 0 — When in doubt**
Put it in `scratch/<username>/`, get it working, then move it to its permanent home
before merging. Nothing merges from `scratch/`. Nothing stays in `scratch/` after merge.

---

## 1. Directory ownership

Every top-level directory has exactly one purpose. If your file does not clearly belong
to one of these, it belongs in `scratch/`.


| Directory                    | Contains                                         | Git                        | Mutable?                 |
| ------------------------------ | -------------------------------------------------- | ---------------------------- | -------------------------- |
| `src/garhwali_mt/`           | Reusable, tested, importable ML code             | Tracked                    | Yes                      |
| `app/`                       | API + UI serving layer. No ML logic.             | Tracked                    | Yes                      |
| `configs/`                   | YAML/JSON configuration and schemas              | Tracked                    | Yes                      |
| `data/raw/`                  | Untouched source material                        | Ignored                    | Append-only              |
| `data/staging/`              | Candidates awaiting audit                        | Ignored                    | Yes                      |
| `data/curated/`              | Released dataset versions                        | Ignored (metadata tracked) | **Frozen**               |
| `data/benchmark/`            | Evaluation sets                                  | Ignored (metadata tracked) | **Frozen**               |
| `data/manifests/`            | Checksums, source registry                       | Tracked                    | Append-only              |
| `resources/`                 | Lexicon, grammar, matrices — inputs, not splits | Tracked                    | Yes                      |
| `experiments/`               | Research records, one dir per experiment         | Tracked                    | **Frozen once complete** |
| `artifacts/runs/`            | Checkpoints, optimizer state, run manifests      | Ignored                    | **Frozen**               |
| `artifacts/promoted_models/` | Models that passed promotion gates               | Ignored                    | **Frozen**               |
| `workflows/`                 | Research/generation code. May be messy.          | Tracked                    | Yes                      |
| `scripts/`                   | Thin CLI entrypoints only                        | Tracked                    | Yes                      |
| `reports/`                   | Generated metrics, audits, predictions           | Tracked                    | **Generated only**       |
| `releases/`                  | Packaged zips for distribution                   | Ignored                    | **Frozen**               |
| `notebooks/`                 | Exploration and analysis                         | Tracked                    | Yes                      |
| `docs/`                      | Specifications, guides, ADRs                     | Tracked                    | Yes                      |
| `tests/`                     | Test suite mirroring`src/`                       | Tracked                    | Yes                      |
| `archive/`                   | Dead code and data kept for history              | Tracked                    | **Read-only**            |
| `scratch/`                   | Personal throwaway work                          | Ignored                    | Yes                      |
| `tmp/`                       | Machine-generated intermediates                  | Ignored                    | Yes                      |

**Frozen** means: never edit in place. Create a new version instead.
**Generated only** means: never hand-edit. If a number is wrong, fix the script and rerun.

---

## 2. Scratch space

- `scratch/<username>/` is git-ignored and personal. No review, no naming rules, no tests.
- Anything in `scratch/` may be deleted by anyone at any time without warning.
- Nothing in `scratch/` may be imported by `src/`, `scripts/`, `app/`, or a notebook that
  is committed.
- `tmp/` is for machine output (intermediate jsonl, OCR dumps, extracted archives). Any
  script writing there must be safe to run after `rm -rf tmp/`.
- If something in `scratch/` has been useful twice, it graduates: to `workflows/` if it is
  research code, to `src/` if it is reusable, to `notebooks/` if it is analysis.

---

## 3. Archiving vs deleting

Archive when the artifact carries research information. Delete when it does not.

**Archive** (`archive/code/`, `archive/data/`):

- Superseded generation scripts that produced a released dataset
- Failed pipelines whose failure is documented
- Data that was quarantined for linguistic reasons

**Delete outright**:

- Duplicate copies of files that exist elsewhere in the repo
- Symlinked shadow trees
- `scratch/` and `tmp/` contents
- Generated artifacts reproducible from a tracked script + tracked config

Every archive move appends a row to `archive/ARCHIVE_INDEX.md`:

```
| Date | Path archived | Reason | Replaced by | Experiments that used it |
```

Archived files are read-only. To reuse archived code, copy it out and modernise it — do
not import from `archive/`.

---

## 4. Deprecation

Code is not deleted the day it stops being canonical.

1. Add `# DEPRECATED: <date>, use <replacement>` at the top of the module.
2. Emit a `DeprecationWarning` on import if it is in `src/`.
3. Record it in `CHANGELOG.md`.
4. After one released dataset version, move it to `archive/code/`.

Configs are exempt from deprecation — an experiment config is never deprecated, because
it is a historical record.

---

## 5. Naming


| Thing             | Pattern                                    | Example                                         |
| ------------------- | -------------------------------------------- | ------------------------------------------------- |
| Experiment ID     | `EXP-NNN`                                  | `EXP-014`                                       |
| Experiment dir    | `exp_NNN_<model>_<data>_<change>`          | `exp_014_mt5_v2_tuned`                          |
| Experiment config | matches dir name                           | `configs/experiments/exp_014_mt5_v2_tuned.yaml` |
| Run dir           | `artifacts/runs/<exp_dir_name>/`           | —                                              |
| Report dir        | `reports/evaluation/<exp_dir_name>/`       | —                                              |
| Dataset version   | `vN` or `vN_M`, no adjectives              | `v4_1` not `v4_1_golden`                        |
| Resource file     | `<domain>_<content>.jsonl`                 | `lexicon_core_117.jsonl`                        |
| Notebook          | `NN_<topic>.ipynb`                         | `03_v4_error_analysis.ipynb`                    |
| ADR               | `ADR-NNN-<slug>.md`                        | `ADR-004-freeze-v4-splits.md`                   |
| Branch            | `<type>/<short-slug>`                      | `data/v5-candidates`, `exp/014-mt5-tuned`       |
| Release tag       | `data-v4.1`, `model-v4-mt5`, `code-v1.2.0` | —                                              |

**Banned in any tracked filename**: `final`, `new`, `old`, `latest`, `real`, `fixed`,
`copy`, `temp`, `test_<n>`, `v2` as a suffix on a script, dates in a script name,
personal names.

Numbers in experiment IDs are never reused, even after deletion.

---

## 6. Core code (`src/`)

- No file in `src/` reads a hardcoded path. Paths come from `utils/paths.py` or config.
- No file in `src/` prints. Use `utils/logging.py`.
- No file in `src/` calls `sys.exit()` or `argparse`. That is `scripts/`.
- Public functions have type hints and a docstring stating inputs, outputs, and raised
  exceptions.
- Every module in `src/` has a corresponding test file. A PR adding a `src/` module
  without a test does not merge.
- Anything imported by two or more experiments must live in `src/`, not `workflows/`.
- `src/` may not import from `workflows/`, `scripts/`, `notebooks/`, or `scratch/`.
  Dependency direction is one-way.

---

## 7. Scripts

- A script is argument parsing, config loading, a call into `src/`, and exit-code
  handling. Target ceiling: 100 lines.
- Every script accepts `--config`. Overrides use `--set key=value`, never new flags per
  hyperparameter.
- Every script supports `--dry-run` where it writes anything.
- Two scripts may not do the same job. If `train.py` and `train_seq2seq.py` both exist,
  one is deleted and the difference becomes a config field.
- Canonical invocations live in the `Makefile`. If a command is not in the `Makefile`,
  it is not a supported workflow.

---

## 8. Configuration

- Configs compose: `base.yaml` → `model/*.yaml` → `data/*.yaml` → `experiments/*.yaml`.
  Later layers override earlier ones.
- An experiment config must declare `experiment_id`, `dataset_version`, `model`, `seed`.
- No secrets, tokens, absolute paths, or usernames in any config.
- Every config is validated against `configs/schemas/` in CI.
- Once an experiment has run, its config is immutable. To change a value, create the
  next experiment.

---

## 9. Data

- `data/raw/` is append-only. Never edit a raw file; write a corrected copy into
  `data/staging/`.
- `data/curated/vN/` is frozen at release. Any change means `vN+1` or `vN_M`.
- A new dataset version requires a meaningful **data** change. Training another model on
  the same data is a new experiment, not a new dataset version.
- Every curated version ships: `train.jsonl`, `validation.jsonl`, `test.jsonl`,
  `manifest.json`, `split_report.json`, `leakage_report.json`, `README.md`.
- `manifest.json` records: source list, parent dataset, record counts per split,
  preprocessing applied, creation date, git commit, SHA256 of each split file.
- SHA256 of every released split goes into `data/manifests/` and **is committed**, even
  though the data is not.
- **Leakage gate**: no dataset version is released until `check_leakage.py` reports zero
  train/test overlap under both exact and normalised matching. A failing gate blocks the
  release; it is never waived.
- Rejected records are never silently dropped. They go to a quarantine ledger
  (`reports/audits/<version>_quarantine.jsonl`) with a reason code.
- Benchmark and test splits are written once and never regenerated. If a benchmark must
  change, it becomes a new benchmark with a new name.

---

## 10. Linguistic resources

- Every lexicon entry, grammar rule, and sentence pair carries a `source` field
  identifying the book, page, URL, or generator that produced it.
- Records with no traceable source are marked `provenance: unverified` and may not enter
  a gold dataset version.
- Dialect purity is enforced at ingestion: non-Srinagariya and Kumaoni material is
  filtered, and the filter's output is written to a quarantine ledger, not deleted.
- Human-reviewed and AI-generated records are distinguishable by a `review_status` field.
  A "gold" version may contain only `review_status: native_reviewed`.
- Source rights are tracked in `DATA_LICENSES.md` before extraction begins, not after.
  Any source whose licence forbids redistribution is used for training only and is
  excluded from `releases/`.

---

## 11. Experiments

- Every training run that is discussed, reported, or compared has an experiment ID and a
  directory under `experiments/`.
- A run without an experiment record did not happen. It may not be cited in docs or
  reports.
- Required contents: `config.yaml` (frozen copy), `metadata.json`, `metrics.json`,
  `notes.md`.
- `metadata.json` must contain: `experiment_id`, `dataset_version`, `dataset_sha256`,
  `model`, `seed`, `git_commit`, `git_dirty`, `parent_experiment`, `status`,
  `description`, `started_at`, `finished_at`.
- If `git_dirty` is true, the experiment is marked `status: exploratory` and may not be
  promoted or cited as a result.
- `status` is one of: `planned`, `running`, `completed`, `failed`, `abandoned`,
  `exploratory`.
- `notes.md` follows: **Hypothesis / Setup / Result / Interpretation / Decision**.
- **Failed experiments are never deleted.** A negative result with a written
  interpretation is worth more than an undocumented positive one.
- `experiments/experiment_registry.csv` is the single ledger. It is regenerated from
  `metadata.json` files, never hand-edited. `docs/research/experiment_ledger.csv` is
  deleted.
- One variable per experiment where practical. If you change three things at once, say so
  in `notes.md` and expect the result to be uninterpretable.

---

## 12. Model promotion

A checkpoint moves through: `checkpoint` → `best` → `candidate` → `promoted`.

Promotion to `artifacts/promoted_models/` requires all of:

1. Beats the current promoted model on the held-out test set for the same direction.
2. Evaluated on the frozen benchmark set, not on validation.
3. Passes the linguistic diagnostic slices (no regression greater than the agreed
   threshold on any rule slice).
4. Passes the edge-case / real-world stress test with a written report.
5. Has a complete experiment record with `git_dirty: false`.
6. Promotion is recorded in `CHANGELOG.md` and an ADR if it changes the default served
   model.

A model that beats the baseline on aggregate BLEU but regresses on a grammar slice is not
promoted without an explicit, written decision.

Exactly one model is the production default at a time. It is named in
`configs/base.yaml`, not hardcoded in `app/`.

---

## 13. Reports

- `reports/` is generated output. Hand-editing a metrics file is falsification.
- Report directories are keyed by experiment ID, not by model name or date.
- Every report includes the command and git commit that produced it.
- Stale reports for deleted experiments are removed, not left to rot.

---

## 14. Notebooks

- Notebooks are for exploration, analysis, and visualisation — not for canonical training
  runs. A result that only exists in a notebook is `status: exploratory`.
- Outputs are stripped before commit (`nbstripout` in a pre-commit hook). Committed
  notebooks contain code and markdown, not embedded images and stdout.
- A notebook may import from `src/`. It may not define a function that another notebook
  copy-pastes. Second use means it moves to `src/`.
- Notebooks that ran a released training job are moved to `notebooks/archive/` after the
  release and kept as historical record.

---

## 15. Duplication

Single source of truth, enforced in CI by a duplicate-path check.

- No file exists at two tracked paths.
- No shadow copy of the repo inside `artifacts/`, `releases/`, or anywhere else.
- **Symlinks between tracked directories are banned.** They hide provenance and break on
  Windows and in zip archives. Existing ones are resolved by choosing one real location.
- Templates, configs, and schemas exist once. `app/templates/` and `app/ui/templates/`
  cannot both exist.

---

## 16. Large files

- No file over 10 MB is committed to git. CI rejects it.
- Model weights, optimizer state, scans, and OCR data live outside git: DVC, a Hugging
  Face model repo, or object storage.
- What **is** committed for every large artifact: its SHA256, its size, its origin, and
  the command that reproduces or fetches it.
- Checkpoint retention: keep `best/` plus the final checkpoint. Intermediate checkpoints
  are deleted after the experiment is marked `completed`.
- `releases/*.zip` is built by a script, never assembled by hand.

---

## 17. Secrets and environment

- `.env` is git-ignored. `.env.example` is committed with every key present and every
  value blank or fake.
- No API key, token, or credential in code, config, notebook output, or a commit message.
- A leaked secret is rotated first, removed from history second.
- Local absolute paths belong in `.env`, never in `configs/`.

---

## 18. Testing

- Required tests: data validation, normalisation, splitting, leakage detection, metrics,
  config loading, and every API route.
- Optional tests: generation scripts in `workflows/`, notebooks.
- Every bug fix adds a regression test reproducing the bug.
- Tests use fixtures in `tests/fixtures/`, never real dataset files, never the network.
- The full suite runs in CI on every PR. A red suite blocks merge.

---

## 19. Git workflow

- Branch from `main`. Types: `feat/`, `fix/`, `data/`, `exp/`, `docs/`, `refactor/`,
  `chore/`.
- Commits are conventional: `type(scope): summary`, e.g. `data(v4): add PahariLI pairs`.
- One logical change per PR. Data changes and code changes go in separate PRs.
- A PR touching `data/curated/` or `data/benchmark/` requires the leakage and schema
  gates to pass and a second reviewer.
- `main` is always runnable: `make train` and `make evaluate` succeed on it.
- Tag every dataset release and every model promotion.

---

## 20. Decisions (ADRs)

Write an ADR in `docs/decisions/` when a choice is expensive to reverse:

- choosing a base model family or tokenizer
- freezing a benchmark or test split
- changing normalisation in a way that invalidates old comparisons
- adopting or dropping a data source
- changing the promotion criteria

Format: **Context / Options considered / Decision / Consequences / Status**. ADRs are
never edited after acceptance — they are superseded by a new ADR that references them.

---

## 21. Documentation

- `README.md` — what the project is, how to install, how to run the three main commands.
- `docs/specifications/` — what we intend to build. Updated before the work.
- `docs/guides/` — how to operate the system. Updated with the work.
- `docs/milestones/` — what happened in each version. Written after, never rewritten.
- `docs/decisions/` — why. Append-only.
- `CHANGELOG.md` — dataset releases, model promotions, breaking code changes.
- A doc that contradicts the code is a bug. Fix it in the same PR that caused it.
- Numbered docs keep their numbers forever. New docs get the next number.

---

## 22. Agent and AI-generated contributions

- `AGENTS.md` / `CLAUDE.md` describe repository conventions for automated contributors and
  must stay in sync with this file.
- AI-generated data is labelled at the record level (`generator`, `generator_version`,
  `prompt_id`) and never silently mixed with human-verified data.
- AI-generated code is reviewed under the same rules as human code — no exemption from
  tests, naming, or placement.
- Generation prompts are versioned in `workflows/data_generation/*/prompts/` and are part
  of the dataset's provenance.

---

## 23. Reproducibility floor

Every experiment must answer: *"How exactly was this model produced?"*

Minimum recorded: experiment ID, dataset version + checksum, model, full config, seed,
git commit, environment (Python + key package versions), hardware, metrics, checkpoint
location, date, notes.

- Seeds are set for Python, NumPy, and Torch in `utils/reproducibility.py`.
- If a result cannot be reproduced from its record, the record is incomplete and the
  result is downgraded to `exploratory`.

---

## 24. Anti-patterns — reject on sight

1. A second copy of the repo nested inside itself.
2. `train_v2.py`, `train_final.py`, `build_b33_perfect.py`, `tune_b32_round3.py`.
3. Symlinks standing in for real directory structure.
4. A dataset version created because a new model was trained.
5. Hand-edited `metrics.json`.
6. A model promoted on validation-set numbers.
7. Checkpoints in git.
8. Results cited in a doc with no experiment ID behind them.
9. Deleting a failed experiment because it "didn't work".
10. Business or ML logic inside `app/`.
11. Data filtered with no quarantine ledger.
12. A file whose name contains `final`, `new`, `latest`, or `fixed`.

---

## Checklist — new dataset version

- [ ]  Sources listed in `data/manifests/source_registry.csv` with licence status
- [ ]  Rights confirmed in `DATA_LICENSES.md`
- [ ]  Candidates built into `data/staging/`
- [ ]  Schema validation passes
- [ ]  Dialect / quality audit run, quarantine ledger written
- [ ]  Splits built with a fixed seed, `split_report.json` produced
- [ ]  Leakage gate passes against all prior test sets and benchmarks
- [ ]  `manifest.json` complete, SHA256 committed to `data/manifests/`
- [ ]  `README.md` written, `data/DATASET_VERSIONS.md` updated
- [ ]  Frozen, tagged, `CHANGELOG.md` updated

## Checklist — new experiment

- [ ]  Next free `EXP-NNN` reserved in the registry
- [ ]  Config written, validated, committed
- [ ]  Working tree clean before launch
- [ ]  Hypothesis written in `notes.md` **before** the run
- [ ]  Run completes; `metadata.json` and `metrics.json` written
- [ ]  Evaluated on the frozen test set and diagnostic slices
- [ ]  Result and interpretation written, including if it failed
- [ ]  Registry regenerated
- [ ]  Promotion considered against Rule 12, decision recorded

## Checklist — promoting a model

- [ ]  Beats current production model on held-out test
- [ ]  No unexplained regression on any diagnostic slice
- [ ]  Stress-test report written
- [ ]  Experiment record complete, `git_dirty: false`
- [ ]  Weights pushed to external storage, checksum committed
- [ ]  `configs/base.yaml` default updated
- [ ]  ADR written if the serving default changed
- [ ]  Tagged and recorded in `CHANGELOG.md`
