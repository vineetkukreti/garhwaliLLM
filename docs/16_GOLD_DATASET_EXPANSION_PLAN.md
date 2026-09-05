# Gold dataset expansion plan (2026-09-05)

## Why this is needed

Diagnosed this session: the entire V2 training corpus (17,922 train / 1,080
val / 980 test rows) is generated from ~27-28 slot-fill templates per split
over a **closed vocabulary of only 136 unique Garhwali word-types and 145
Hindi word-types**. Every row is `provenance_type: synthetic_controlled_generation`,
`human_verified: NO`, `quality_status: candidate`. Ordinary words (मौसम,
नाम, सुंदर, अच्छा, कैसे) appear zero times in training data on either side,
which is why the deployed model hallucinates on anything outside the
template family, even though its template-family eval score (chrF++ 83,
BLEU 77) looks strong. This confirms and extends the finding already
recorded in `docs/15_MODEL_AND_LINGUISTIC_DATASET_PLAN.md` ("Linguistic
extraction decision"): nothing gold exists yet anywhere in this project.

This plan does not replace `docs/15`; it is the concrete execution plan for
the "Route to genuinely clean data" section at the bottom of that doc.

## Question 1: switch training models?

**No — keep mT5-small as the baseline.** That decision was already made in
`docs/15` and nothing here changes it: the model is not the bottleneck, the
*data* is. A 3B-parameter model trained on the same 136-word closed
vocabulary will hallucinate in exactly the same way, just more fluently.
Revisit MADLAD-400 3B + QLoRA (already the documented next step) only
*after* a real gold set exists — otherwise you can't tell whether a bigger
model actually helped or just interpolated the same narrow template family
better.

## Question 2: ChatGPT vs Gemini for generating candidate data

Both are viable; **neither one "knows" real spoken Garhwali better than the
other** — it's a low-resource language with almost no presence in any LLM's
pretraining data, confirmed by your own `docs/15` note that even MADLAD's
audited Garhwali exposure is small. So whichever you use, its output is a
**candidate draft that requires native-speaker review before it touches
training data** — same rule this project already applies to every other
synthetic source. Practical difference for this specific task:

- **A high-reasoning ChatGPT tier** (o-series/GPT-5-high) tends to hold to a
  strict output schema and an explicit "use only this vocabulary list, only
  these grammar rules" constraint more reliably across a long generation
  run — useful since you want CSV rows that exactly match
  `scripts/import_ai_seed_csv.py`'s expected columns, not prose.
- **Gemini (2.5/3 Pro)** has a much larger context window, so you can paste
  the *entire* `lexicon_core_117.jsonl`, the DOCX glossary, and all 10
  grammar rules into one prompt without truncation — useful for bulk
  generation in fewer calls.

Recommendation: **use whichever you have higher-tier access to**, generate
in batches of 150-300 rows so you can spot-check each batch before
continuing, and don't mix unreviewed output from both into the same batch
(keep `synthetic_model` accurate per batch so a bad batch is traceable).

## Target shape for the new candidate pool

Current problem is vocabulary coverage, not row count — so optimize
generation for **unique words and sentence shapes**, not raw pair count.

| Dimension | Current V2 | Target for new pool |
|---|---|---|
| Unique Garhwali word-types | 136 | 1,500+ |
| Sentence templates/shapes | ~76 fixed slot templates | Free-authored sentences, no fixed template |
| Domains | 6, 88% in 2 domains | 10+, roughly even weight |
| Provenance | 100% synthetic_controlled_generation | Mixed: AI-drafted + lexicon-grounded + free composition |
| Human verification | 0% | 100% of anything promoted to gold |

Use `data/garhwali_linguistic_extraction_v1/lexicon_core_117.jsonl` and the
grammar rules as **grounding context fed into the generation prompt**, not
as training pairs themselves (their own `training_ready_gold: false` /
`needs_native_review` flags mean they were never meant to be used directly).

## Generation prompt shape

Feed the AI model:
1. The grammar rules from
   `data/garhwali_linguistic_extraction_v1/raw_supplied_sources/grammar_rules.jsonl`
   verbatim (10 rules with `gbm_pattern`/`hindi_contrast`/examples) as hard
   constraints.
2. The 117-entry lexicon as a preferred-vocabulary list, explicitly allowing
   new words beyond it (that's the whole point — this pool exists to widen
   vocabulary beyond 136 words) but require the model to flag any word not
   already in the lexicon so a reviewer can prioritize checking it.
3. An explicit instruction to produce **free-composed, naturalistic Hindi
   sentences first** (everyday topics: weather, greetings, names, feelings,
   directions, food, chores — exactly the categories that broke in testing
   this session), then translate each into Garhwali applying the grammar
   rules, not the other way around — this avoids the template-slot trap.
4. Required output columns, matching `scripts/import_ai_seed_csv.py` exactly:
   `id, hindi_devanagari, garhwali_devanagari, dialect_label, domain,
   sentence_type, source_type, human_verified, review_status, split,
   difficulty, quality_tier, notes, direction_supported`. Set
   `human_verified=NO` and `review_status=needs_native_review` for every row
   — the AI should never claim verification.

## Ingestion → review → gold pipeline (uses tooling that already exists)

```bash
# 1. AI output lands as a CSV, e.g. data/raw/garhwali_hindi_ai_pool_v3.csv
PYTHONPATH=src .venv/bin/python scripts/import_ai_seed_csv.py \
  --input data/raw/garhwali_hindi_ai_pool_v3.csv \
  --output data/staging/ai_pool_v3_candidates.jsonl \
  --synthetic-model gpt-5-high   # or gemini-2.5-pro, etc — be accurate per batch

# 2. Schema check before anyone reviews a single row
PYTHONPATH=src .venv/bin/python scripts/validate_corpus.py \
  --input data/staging/ai_pool_v3_candidates.jsonl --schema configs/corpus.schema.json

# 3. Native-speaker review — promotes accepted/edited rows into data/gold/corpus.jsonl
PYTHONPATH=src .venv/bin/python scripts/review_annotations.py \
  --input data/staging/ai_pool_v3_candidates.jsonl \
  --reviewer-id reviewer-001 \
  --gold-out data/gold/corpus.jsonl

# 4. Leakage guard against the corpus-shaped frozen benchmarks, mandatory
# before any training use. Add the separately authored hidden-benchmark JSONL
# to --benchmark-files as soon as that artifact exists.
PYTHONPATH=src .venv/bin/python scripts/check_leakage.py \
  --training-file data/gold/corpus.jsonl \
  --benchmark-files \
    data/benchmark/indicgenbench/dev.hi-gbm.jsonl \
    data/benchmark/indicgenbench/dev.gbm-hi.jsonl \
    data/benchmark/indicgenbench/test.hi-gbm.jsonl \
    data/benchmark/indicgenbench/test.gbm-hi.jsonl \
  --report data/gold/leakage_report.json

# 5. Only reviewed/adjudicated rows go into the frozen gold splits
PYTHONPATH=src .venv/bin/python scripts/build_splits.py \
  --input data/gold/corpus.jsonl --output-dir data/gold/splits --seed 42
```

`review_annotations.py` also blocks exact/normalized collisions with the
300-sentence everyday challenge pool and all IndicGenBench JSONL files during
promotion. Replace `reviewer-001` with the real reviewer's pseudonymous ID; it
must differ from the candidate row's `translator_id`.

Per `docs/15`'s own stricter rule for anything claiming "gold": **two
independent native reviews, or one reviewer plus one adjudicator**, before
`quality_status` moves past `reviewed` to `adjudicated`. `review_annotations.py`
already supports single-pass promotion to `reviewed`; adjudication is a
second manual pass you run yourself (or hand to a second reviewer) — nothing
here should skip that gate just because a batch looks fluent.

## What "the final gold set" concretely means

Two separate artifacts, not one:

1. **Gold training set** — target **2,000-3,000 human-reviewed pairs**
   (~1,000-1,500 base sentences × 2 directions), vocabulary and domain
   balanced per the table above. This replaces (or is blended cautiously
   with, clearly flagged) the current synthetic V2 corpus. `quality_status:
   reviewed` is the minimum bar to leave staging.
2. **Hidden benchmark** — a *separate* **300-500 pairs**, authored and
   adjudicated independently, that were never seen during prompting,
   generation, template design, or model selection — this is the number
   `docs/15` already specified and it still stands. It must never share a
   `template_id`, `base_pair_id`, or near-duplicate sentence with the
   training gold set; `scripts/check_leakage.py` is the automated gate for
   this.

Do not train on the hidden benchmark, ever, even by accident during a future
corpus merge — it's the only way you'll know if a future model is actually
generalizing rather than re-learning another closed vocabulary.

## Immediate next steps

1. Decide who does native review — this is the actual bottleneck, not model
   choice or generation volume. If you don't have a fluent Garhwali speaker
   lined up yet, that's the thing to solve before generating thousands of
   rows nobody can verify.
2. Generate one pilot batch (~150 rows) with your chosen AI model, run it
   through the pipeline above end-to-end including a real review pass, and
   check how much correction reviewers actually needed — that tells you the
   real cost-per-gold-row before committing to the full 2,000-3,000 target.
3. Re-run the vocabulary/template diversity audit from this session (word
   type count, domain balance) against the new pool before declaring it
   ready, the same way this session did for V2.
