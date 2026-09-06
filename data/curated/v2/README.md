# Dataset v2 — Garhwali–Hindi defensible SILVER corpus (current)

**10,000 pairs. `human_verified = NO` for every row. This is SILVER, not GOLD.**

All 10k rows passed an automated grammar/semantic screen, but the dictionary and grammar references
they were generated from have not themselves been native-speaker adjudicated. The label is never to be
flipped to `YES` programmatically — only a human review pass may do that.

| File | Rows | Use |
|---|---|---|
| `garhwali_hindi_defensible_10k.csv` | 10,000 | **Canonical.** Full schema incl. `template_id` — required for honest template-grouped splits. This is what the pipeline reads. |
| `garhwali_hindi_defensible_10k_training.csv` | 10,000 | Slim 7-column variant. No `template_id`, so it can only reproduce the leaky vendor splits. |
| `garhwali_hindi_defensible_10k_sft_20k.csv` | 20,000 | Instruction-tuning format (instruction/input/output). For Gemma/Qwen/Llama SFT, not for `train_seq2seq.py`. |
| `garhwali_hindi_defensible_10k_audit.xlsx` | — | Audit workbook |
| `garhwali_hindi_defensible_10k_summary.json` | — | Generation + validation statistics |

## Known issue with the vendor `split` column

All 500 of its test rows belong to a template family that also appears in train (55 of 80 templates
span splits) — the same leak that produced V1's fake BLEU 93. `scripts/build_v2_corpus.py` therefore
regroups by `template_id` by default.

## Training notebook

Use `notebooks/mt5_v2_defensible_silver.ipynb` — the single canonical training
notebook. It runs unmodified on both Colab and Kaggle (section 2 detects the
platform), trains mT5-small on this canonical CSV, and creates the
template-grouped splits below. It replaces the former
`colab_mt5_synthetic_experiment.ipynb` and `colab_mt5_v2_defensible_silver.ipynb`,
both of which were removed to stop the two copies drifting apart.

## Building training splits

```bash
PYTHONPATH=src python scripts/build_v2_corpus.py \
  --input data/v2/garhwali_hindi_defensible_10k.csv \
  --output-dir data/staging/v2_splits \
  --split-by template --directions both
```

The current build rejects nine base pairs involved in one-to-many translation
conflicts and accepts 9,991 Silver pairs. It produces 17,922 train / 1,080
validation / 980 test direction-rows (each accepted pair expanded into
`gbm-hi` and `hi-gbm`, both directions pinned to the same split). Template
selection is stratified per domain: all six domains occur in every split, no
template spans splits, and `split_report.json` records distributions and
rejections. Train with `configs/mt5_v2_defensible.yaml`.

## Next version (v3)

Promote 1,000–2,000 of these pairs to a native-reviewed **Gold** validation/test corpus in
`data/gold/`. Until that exists, every BLEU/chrF number is measured against unverified references.

## Advisory source feedback (feedback_v1)

`changes_to_existing_sources.json` is advisory feedback about the upstream
grammar, lexicon, and validator. It is not a new dataset version and it does
not authorize edits to the three V2 CSVs. Run the read-only audit with:

```bash
PYTHONPATH=src python scripts/audit_v2_feedback.py
```

The deterministic outputs are in `data/v2/feedback_v1/`:

- `audit_report.json` records feedback/schema validation, conservative change
  classifications, input hashes, V2 invariants, and explicit non-actions. It
  also hashes and compares the advisory `source_counts` with
  `garhwali_hindi_defensible_10k_summary.json` using an explicit mapping; an
  incompatible summary is reported as `unavailable`, never treated as equal.
- `review_queue.csv` contains native-review items for Hindi `से` and `को`.
  These postpositions are polyfunctional, so the queue does not assign a
  Garhwali replacement or alter a training label.

The report also records that the recommended lexeme schema (senses, dialect
variants, morphology, and richer provenance) is not represented by this
sentence-pair CSV. Those fields are deferred for a separately reviewed schema
extension. Validator-policy advice such as the genitive and `मत` rules is
recorded but not silently patched here. No row is promoted to GOLD; all V2
rows remain `human_verified=NO` and `training_ready_gold=NO`. The 492 rows with
an empty `source_rules` value are reported as metadata warnings for follow-up.
This feedback pass therefore causes **no version bump**: V2 remains the current
defensible-silver corpus. The command exits nonzero when feedback, canonical
CSV, or a comparable summary fails validation, while retaining a report that
describes the failure.
