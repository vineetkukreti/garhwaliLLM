# Release, Publication, and 16-Week Execution Plan

## 1. Research contribution

The strongest publishable contribution is not “fine-tuned an LLM.” It is a reproducible package combining:

- A rights-audited Garhwali-Hindi parallel corpus.
- A protected multi-domain and dialect-aware benchmark.
- Baselines across subword, byte-level, and larger translation models.
- Human evaluation with Garhwali-specific errors.
- Transparent analysis of data size, dialect, spelling, and synthetic-data effects.

## 2. Research questions

1. How much reviewed parallel data is needed before useful transfer appears?
2. Does byte-level ByT5 handle Garhwali orthographic variation better than mT5?
3. Does Hindi-first training outperform English-first training under equal Garhwali data?
4. Does language-adaptive pretraining on monolingual Garhwali improve translation?
5. When does human-corrected synthetic data help or hurt?
6. How do models vary across regional varieties and domains?
7. Does a 4B translation model improve human adequacy enough to justify compute/latency?

## 3. Required release artifacts

### Dataset card

- Motivation and intended use.
- Languages/scripts and dialects.
- Collection and annotation.
- Rights and attribution.
- Personal-data handling.
- Statistics and quality audit.
- Splits and leakage controls.
- Known biases/limitations.
- Maintenance/contact.

### Benchmark card

- Evaluation-only rule.
- Construction and licenses.
- Hidden/public components.
- Domains/dialects.
- Metrics and human protocol.
- Baselines.

### Model card

- Base model/revision/license.
- Training data/version.
- Hyperparameters and compute.
- Evaluation by subgroup.
- Intended/out-of-scope use.
- Limitations and risks.
- Deployment and feedback process.

### Reproducibility bundle

- Frozen environment/lock file.
- Configs and seeds.
- Training/evaluation scripts.
- Dataset hashes.
- Metric signatures.
- Checkpoints/adapters as license permits.
- Experiment ledger.

## 4. 16-week plan

### Weeks 1-2: foundation

- Establish scope, licenses, consent, schema, repository.
- Freeze IndicGenBench evaluation set and local challenge design.
- Audit PahariLI and outreach leads.
- Recruit language lead plus 2-4 translators/reviewers.

Deliverable: governance pack, benchmark v0.1, 200-pair pilot.

### Weeks 3-4: pilot corpus and pipeline

- Revise guidelines after calibration.
- Reach 2,000 reviewed pairs.
- Implement normalization, validation, deduplication, and group split.
- Run mT5 smoke tests.

Deliverable: corpus v0.1 and reproducible E0 report.

### Weeks 5-6: first baselines

- Reach 5,000 pairs.
- Train mT5-small and ByT5-small.
- Run automatic and 300-output human evaluation.
- Build error taxonomy dashboard/report.

Deliverable: baseline technical report.

### Weeks 7-9: targeted data growth

- Collect data for highest-error categories.
- Build dictionaries/terminology with contextual examples.
- Add dialect-balanced collection.
- Negotiate institutional/source access.
- Reach 10,000-15,000 pairs.

Deliverable: corpus v0.2 and improved baselines.

### Weeks 10-11: ablations

- Gold-only vs human-corrected synthetic.
- With/without monolingual adaptation.
- Hindi-first vs English auxiliary transfer.
- Tokenizer/length analysis.

Deliverable: ablation report with confidence intervals.

### Weeks 12-13: advanced model

- QLoRA smoke test on a 4B translation model.
- Full run if memory and data gates pass.
- Compare quality, latency, memory, and license.

Deliverable: model selection decision.

### Weeks 14-15: product alpha

- FastAPI service and minimal UI.
- Input/output quality warnings.
- Feedback/consent workflow.
- Load, security, and regression tests.

Deliverable: private alpha.

### Week 16: release/paper package

- Dataset/model/benchmark cards.
- Final human evaluation.
- Reproducibility run.
- Paper/report draft and release checklist.

Deliverable: research release candidate.

## 5. Weekly review metrics

Track:

- Acquired source count by rights status.
- Gold pairs, reviewed pairs, adjudicated pairs.
- Rejection reasons.
- Domain/dialect distribution.
- Duplicate/leakage counts.
- Annotation throughput and agreement.
- Best model metrics by direction/subgroup.
- Critical error rate.
- GPU hours and failed-run causes.
- Next week's three data/model priorities.

## 6. Publication experiment table

| ID | Base model | Parallel data | Monolingual adaptation | Synthetic | Purpose |
|---|---|---:|---|---|---|
| E0 | mT5-small | 2k | No | No | Pipeline baseline |
| E1 | mT5-small | 5k | No | No | Data-scale baseline |
| E2 | ByT5-small | 5k | No | No | Tokenization robustness |
| E3 | mT5-small | 10k | No | No | Scale effect |
| E4 | mT5-small | 10k | Yes | No | Monolingual adaptation |
| E5 | mT5-small | 10k | No | Reviewed | Synthetic ablation |
| E6 | TranslateGemma 4B QLoRA | 30k | No | Reviewed | Capacity comparison |

## 7. Stop/go rules

- Do not scale annotation if pilot agreement/acceptance is poor.
- Do not train a larger model if the corpus has unresolved rights or benchmark leakage.
- Do not publish a benchmark if it appears in training.
- Do not release commercial weights trained on research-only/noncommercial data.
- Do not begin direct audio translation before gold-transcript text translation is evaluated.
- Pause model experimentation when corpus errors dominate model errors.

## 8. Partnership outreach package

Prepare a two-page proposal containing:

- Cultural and technical objective.
- Exact requested resources.
- Rights requested: research, redistribution, derivative models, commercial use.
- Privacy/consent safeguards.
- Attribution and co-authorship approach.
- What you return: cleaned corpus, metadata, tools, model, benchmark, reports.
- Controlled-access options when open release is impossible.

## 9. Final release checklist

- [ ] All source licenses/permissions present.
- [ ] Corpus schema validation passes.
- [ ] PII audit passes.
- [ ] Benchmark denylist/leakage checks pass.
- [ ] All splits are group-aware.
- [ ] Dataset/model/benchmark cards complete.
- [ ] Metrics reproducible with signatures/versions.
- [ ] Human evaluation completed and adjudicated.
- [ ] Limitations and dialect gaps disclosed.
- [ ] Model license is compatible with release.
- [ ] API model version/rollback tested.
- [ ] Source code and config recreate reported run.
- [ ] Attribution file included.

