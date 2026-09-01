# Next Stop for V2 — Garhwali ↔ Hindi MT

**Status of V1:** training pipeline correct, model healthy, corpus unable to support a
generalization claim.
**Date:** 2026-09-01
**Model under review:** `mt5_garhwali_fine_tuned/` (mT5-small, 10 epochs, 300M params)

---

## 1. Where V1 actually landed

### 1.1 What was fixed

Three independent bugs in the data path were found and fixed. All three are confirmed
resolved in the trained artifact:

| # | Bug | Symptom it caused | Fix |
|---|---|---|---|
| 1 | `padding='max_length'` left `pad_token_id` (0) in labels; `DataCollatorForSeq2Seq` only rewrites padding *it* adds, so nothing became `-100` | ~86% of label positions were `<pad>` **scored by the loss**. Eval loss looked healthy (0.31) because predicting padding is trivial, while generation collapsed to 2 tokens + pad | tokenize with `padding=False`, let the collator pad dynamically to `-100` |
| 2 | `prefix = "translate Hindi to Garhwali: "` hardcoded for every row | Corpus is ~50/50 `hi-gbm`/`gbm-hi`, so half the rows trained the reverse of what the prefix said. Direction token carried zero information | `task_prefix(src, tgt)` built per row from `source_lang`/`target_lang` |
| 3 | `split_group` keyed on `pair_id`, which embeds direction (`...-hi-gbm` / `...-gbm-hi`) | The two directions of one sentence landed in different splits — 91.4% of val pairs had their twin in train | group on the hashed *unordered* text pair |

Evidence the fixes took: weights finite (0 nan/inf tensors), mean |Δ| of 0.0088 vs base
`google/mt5-small`, both directions produce direction-appropriate output, no `<extra_id_0>`,
no pad collapse.

### 1.2 Measured results

**In-domain test split** (`data/staging/experimental_splits/test.jsonl`) — *not trustworthy, see §2*:

| Direction | n | BLEU | chrF++ |
|---|---|---|---|
| gbm→hi | 186 | 93.14 | 95.60 |
| hi→gbm | 187 | 93.51 | 96.05 |

**IndicGenBench / FLORES** (human translations, eval-only, never trained on; 150-row sample, greedy):

| Direction | n | BLEU | chrF++ |
|---|---|---|---|
| gbm→hi | 150 | 1.84 | 15.79 |
| hi→gbm | 150 | 2.70 | 19.83 |

The ~75-point gap between these two tables is the entire subject of this document.

---

## 2. Why the in-domain score is not real

**91.2% of test outputs (340/373) are byte-identical to the reference.** No genuine MT
system does that. Cause: the test set near-duplicates the training set.

Every test row measured against its nearest training source:

| Similarity to nearest train row | Count | % |
|---|---|---|
| ≥0.95 (near-identical) | 22 | 5.9% |
| 0.85–0.95 | 244 | 65.4% |
| 0.70–0.85 | 88 | 23.6% |
| **<0.70 (genuinely new)** | **19** | **5.1%** |

Representative pairs:

```
test : म्यख फूल चाहिंदु।            train: म्यख फल चाहिंदु।
test : मेरे नानीजी गाँव में रहते हैं।   train: मेरे नानाजी गाँव में रहते हैं।
test : फल अंदर रख दो।              train: कल अंदर रख दो।
```

Scores split cleanly along that line:

- near-duplicates of train (n=266): **chrF++ 98.7**
- genuinely new (n=19): **chrF++ 58.7**

The fix in §1.1 #3 removed *exact* pair leakage and holds (0 cross-split group overlap).
Near-duplication is baked into the corpus and **no splitting strategy can remove it.**

---

## 3. Root cause: corpus composition

Corpus: 7,240 rows = 3,620 pairs × 2 directions, split 6,462 train / 405 validation / 373 test.

### 3.1 Length mismatch — the dominant factor

| Sentence length (words) | median | mean | p90 | max |
|---|---|---|---|---|
| Training corpus | 4 | 4.1 | 6 | 16 |
| IndicGenBench (scored on) | 23 | 24.5 | 35 | 68 |

**Zero training rows (0.0%) reach the benchmark's median length.** The model has never seen
a sentence as long as a typical benchmark sentence. chrF++ 16–20 was the only possible
outcome — this is a categorical mismatch, not a tuning problem.

### 3.2 Template collapse

**60.5% of rows (4,377) share an identical sentence with another row once the first word is
removed.** Effective distinct patterns: roughly 1,400, not 7,240.

### 3.3 Provenance — 100% synthetic

| Rows | Source |
|---|---|
| 4,878 | `ai-generated-garhwali-hindi-3000-csv` |
| 1,967 | `ai-generated-garhwali-hindi-family-1000-csv` |
| 359 | `ai-generated-garhwali-hindi-seed-csv` |
| 36 | `garhwali_song_api_synthetic` |

No human-authored or human-reviewed Garhwali in the training corpus. Measured over the
6,462 training rows:

```
quality_status  : {'candidate': 6462}     # zero 'approved' / 'gold'
provenance_type : {'unknown': 6462}
reviewer_id set : 0
```

**Not one training row has been reviewed by a human.** Project rules (`CLAUDE.md`) require
synthetic output to stay in staging until a native speaker reviews it, and every row is
still tagged `EXPERIMENTAL_TRAINING_ONLY_NOT_GOLD` / `do_not_train_until_human_corrected`.
V1 trained in violation of that. This is the single biggest obstacle to reporting any V1 or
V2 result as a research finding.

### 3.4 Domain skew

`person_family_conversation` alone is 1,967 rows (27%). Remaining domains (travel,
agriculture, weather, family, education) sit at ~215 each.

### 3.5 Unused assets

- `data/raw/hikinegi_garhwali_dataset_train.jsonl` — 53 rows, **real** data, but English→Garhwali in **romanized** script (`"Myaar naam kamal cha"`), not Devanagari. Not directly usable without transliteration.
- `data/staging/docx_glossary_gbm_hi_candidates.jsonl` — 510 validated lexical pairs, only included via `--include-lexicon`, absent from the base corpus.

---

## 4. Blocking decisions

These gate the rest of the plan. Nothing in §5 should start before D1 is answered.

### D1 — Target register (**blocking**)

| Option | Implication |
|---|---|
| **A. Conversational translator** (short, everyday sentences) | Stop scoring on IndicGenBench — FLORES news prose is the wrong target and will always read as failure. Build a template-disjoint conversational test set. Honest starting baseline is already **chrF++ ≈ 58.7**. Cheapest path to a defensible result. |
| **B. General-purpose translator** | Requires long-sentence training data. IndicGenBench cannot supply it (eval-only license + canary). Needs a new acquisition effort. Much higher cost, much higher ceiling. |

Recommendation: **A for V2**, with B as V3. A gives a publishable, honest number within weeks;
B is a data-acquisition project measured in months.

### D2 — Script policy for romanized sources

The hikinegi data and 37 romanized glossary rows are unusable in a Devanagari-only pipeline.
Decide: (a) drop them, (b) build a romanized→Devanagari transliterator, (c) train a
script-agnostic model with byT5. Affects whether `configs/byt5_small.yaml` becomes relevant.

### D3 — Human review capacity

How many native-speaker review hours are actually available per week? This is the hard
constraint on §5.5 and therefore on the credibility of every V2 number.

---

## 4A. V2 target data plan

Garhwali and Hindi both use Devanagari, which is helpful: the model does not need to learn a
new script from zero. But Garhwali is not "Hindi only". The script overlaps, while grammar,
word forms, local vocabulary, dialect choices, and sentence rhythm differ. V2 should
therefore collect **sentence pairs plus a dictionary layer**, not only word lists.

### Recommended V2 target

The practical next target is:

| Asset | Target size | Why it matters |
|---|---:|---|
| reviewed Hindi-Garhwali sentence pairs | 10,000 | enough for a useful conversational retrain |
| dictionary / word-meaning entries | 1,000 | supports word lookup, spelling help, and review |
| hidden reviewed test sentences | 500 | gives an honest metric separate from training |
| reviewed correction examples from the UI | ongoing | converts real user failures into better data |

The current 3,641 unique text pairs are enough for a prototype. They are not enough for a
strong general translator because they are short, synthetic, and template-heavy.

### Model quality thresholds by data size

| Reviewed data size | Expected use |
|---:|---|
| current: ~3.6k unique candidate pairs | demo/prototype only |
| 10k-15k reviewed pairs | useful short conversational translator |
| 25k-30k reviewed pairs | stronger public demo with broader coverage |
| 50k+ reviewed pairs | beginning of a more general translator |

Use fewer high-quality reviewed rows over more noisy synthetic rows. A 10k reviewed corpus is
more valuable than 100k unreviewed generated rows.

### Human time estimate

Assuming short everyday sentences and a simple review UI:

| Team | Estimated calendar time for 10k reviewed pairs |
|---|---:|
| 1 native speaker, 1-2 hours/day | 2-3 months |
| 2-3 native speakers, 1-2 hours/day each | 4-6 weeks |
| 5 focused contributors | 2-3 weeks |

The bottleneck is not GPU time. It is native-speaker judgment.

### Recommended corpus mix

For V2, optimize for a conversational translator first:

| Domain | Target share |
|---|---:|
| everyday conversation | 60% |
| family/social | 15% |
| travel/local places | 10% |
| health/basic services | 5% |
| agriculture/village life | 5% |
| education/admin | 5% |

Within each domain, include both short and medium sentences. The current corpus is dominated
by 3-6 word sentences, so V2 must add more 8-15 word sentences even if the product remains
conversational.

### Dictionary / word-meaning layer

Add a second product mode beside sentence translation:

```text
1. Sentence Translator
2. Dictionary / Word Meaning / Spelling
```

Users will naturally ask:

```text
How do I say "home" in Garhwali?
What does "कख" mean?
How do I write this Garhwali word in Devanagari?
What is the Hindi meaning of this Garhwali word?
```

The current sentence model can guess word meanings, but it should not be trusted as a
dictionary. A dictionary entry should store:

```json
{
  "hi": "घर",
  "gbm_deva": "घर",
  "gbm_roman": "ghar",
  "meaning_en": "home, house",
  "example_hi": "मैं घर जा रहा हूँ।",
  "example_gbm": "मैं घर जाणु छौं।",
  "dialect": "unknown",
  "region": "unknown",
  "part_of_speech": "noun",
  "review_status": "needs_native_review"
}
```

The existing DOCX glossary gives a starting point of 510 candidate Garhwali -> Hindi lexical
entries. V2 should convert that into a proper searchable dictionary table, add Roman spelling
where useful, and attach example sentences. Some words are identical or near-identical in
Hindi and Garhwali, but sentence grammar still changes; the dictionary should not hide that.

Example:

```text
Hindi word:    घर
Garhwali word: घर

Hindi sentence:    मैं घर जा रहा हूँ।
Garhwali sentence: मैं घर जाणु छौं।
```

### Recommended data creation workflow

1. Keep the current translator as a draft generator, not the source of truth.
2. Add a correction button in the UI.
3. Native speaker reviews or corrects the model output.
4. Save corrected rows with reviewer, timestamp, domain, and dialect/region if known.
5. Promote only reviewed rows to the training corpus.
6. Retrain after every 2k-5k new reviewed pairs.
7. Keep 500 reviewed rows hidden as a never-train test set.

Each collected sentence pair should have at minimum:

```text
Hindi sentence
Garhwali sentence
domain
dialect/region if known
reviewer_id
review_status
source/provenance
```

Do not collect only isolated words. Words help the dictionary; sentences train the translator.

---

## 5. Data workstream

### D-1 · De-duplicate the templates (**highest priority, do first**)

Cluster on near-duplicate similarity and keep one row per pattern.

- Expected outcome: 3,620 pairs → ~1,400–2,000 distinct pairs.
- This *looks* like a regression and is not. It is the first corpus capable of producing a trustworthy number.
- Add a `--max-similarity` threshold to `scripts/build_experimental_corpus.py`, defaulting to 0.85 on the source side.
- Emit a dedup report: clusters found, rows dropped, exemplar retained per cluster.
- Unit test + version bump per project rules.

### D-2 · Split by document, not by pair

Current `split_group` is per sentence-pair. Project rules require splitting by
document/speaker/channel/collection group. Use `source_document_id` + template cluster id as
the group so entire template families land in one split. This is what finally makes val/test
honest.

### D-3 · Length expansion

Only if D1 answer is **B**. Target a length distribution overlapping the eval set: at minimum
20% of rows at ≥15 words. Sources to investigate: Garhwali Wikipedia, folk-tale and song
corpora with clear licensing, government//public-domain translated material.

### D-4 · Lexicon integration

Fold the 510-entry DOCX glossary into the base corpus rather than behind `--include-lexicon`,
or justify in writing why single-word pairs are excluded. Measure the effect as an ablation
(§6.3), not as an assumption.

### D-5 · Real-text acquisition

The single highest-ceiling item and the slowest. Start in parallel with D-1, do not serialize
behind it. Targets: native-speaker elicitation via the existing LAN annotation server
(`app/annotate.py`), community sourcing, licensed folk material.

### D-6 · Human review of synthetic data

Per `CLAUDE.md`, synthetic output stays in staging until a native speaker reviews it. Route
the de-duplicated ~1,400 pairs through `app/annotate.py` → `scripts/review_annotations.py`.
Prioritize the eval set first: **a reviewed test set is worth more than a reviewed train set.**

---

## 6. Evaluation workstream

### E-1 · Build an honest in-domain test set

Template-disjoint from train (enforced by D-2), native-speaker reviewed, ~300–500 pairs
balanced across directions and domains. This becomes the primary V2 metric.

### E-2 · Always report both numbers

Every future result reports in-domain **and** independent-benchmark scores side by side. The
V1 failure mode was a single number that looked good in isolation.

### E-3 · Near-duplicate gate in CI

Extend `scripts/check_leakage.py` beyond exact-match to near-duplicate detection between
train and test, failing above a threshold. The current gate passed V1 cleanly while 71% of
the test set was a near-copy — that blind spot is what produced the false 93 BLEU.

### E-4 · Human evaluation

Project rules require human eval reported alongside BLEU/chrF++, and forbid calling any result
"accuracy". Define now: adequacy/fluency on a 1–5 scale, ≥100 sentences per direction, ≥2
raters, report inter-rater agreement.

### E-5 · Full-benchmark baseline

The V1 IndicGenBench figures are a 150-row greedy sample (the full 1,012 × 2 with beam 4 timed
out locally at 2 min). Re-run the full benchmark in the background for a citable number.

---

## 7. Training workstream

### T-1 · Re-establish the baseline on clean data

Retrain mT5-small unchanged on the de-duplicated corpus. Expect the in-domain score to
**drop sharply** — from 95 toward the high 50s / low 60s. That drop is the deliverable: it is
the first honest number the project has produced.

### T-2 · Hyperparameters

Current settings are sound and should not be the first thing changed:

```
mT5-small · fp32 (never fp16 — mT5 overflows) · Adafactor · lr 3e-4
effective batch 32 (4 × 8 accum) · 10 epochs · warmup 5% · best checkpoint by chrF++
```

With a ~1,400-pair corpus, revisit: epochs up (more passes over less data), and early
stopping on the clean val set to catch the memorization point.

### T-3 · Model scaling — gated, not automatic

**Do not scale to mT5-base until D-1 and E-1 are done.** On a templated corpus a larger model
memorizes faster; V1 already proves capacity is not the binding constraint. Revisit only once
a clean baseline exists and the corpus supports it.

### T-4 · Hardware

Local GPU is an **RTX 4050 Laptop, 6 GB, sm_89** — bf16-capable, matching the project's stated
6 GB target. mT5-small in bf16 with gradient checkpointing should fit, removing the Colab
dependency and its ~90-minute idle reclaim. Verify before committing; keep the Colab notebook
as fallback.

### T-5 · Curriculum

Only if D1 = **B**. Train short→long so the model sees length growth rather than a cliff.

---

## 8. Code and infrastructure

| Item | Action | Priority |
|---|---|---|
| `generation_config.json` has `max_length: 20` | Any direct `.generate()` caller gets 20-token output. `inference.py:31` passes `max_new_tokens=256` so the API and `translate.py` are safe — this is a trap for direct callers. One-line fix. | low, cheap |
| `garhwali_llm.ipynb` | Standalone and correct; carries all logic inline. Keep synchronized with `scripts/train_seq2seq.py` or the two will drift — V1's root cause was exactly such a drift. | medium |
| `scripts/build_experimental_corpus.py` | Add dedup (D-1) + document-level grouping (D-2). Unit test + version bump each. | high |
| `scripts/check_leakage.py` | Add near-duplicate detection (E-3). | high |
| `ruff` | Not installed in `.venv`; the lint gate in `CLAUDE.md` cannot currently run. `pip install ruff`. | low |
| Model revisions | Project rules require pinned immutable revisions for real runs, not `main`. V1 used `google/mt5-small` unpinned. | medium |

---

## 9. Sequencing

**Phase 0 — decide (blocking).** Answer D1, D2, D3. Nothing else starts first.

**Phase 1 — honest baseline (~1 week).** D-1 dedup → D-2 document splits → E-3 near-dup gate
→ T-1 retrain → E-2 both numbers reported. *Exit gate: a defensible in-domain number on a
template-disjoint test set, expected far below 95.*

**Phase 2 — credibility (~2–4 weeks, gated on D3).** E-1 reviewed test set → D-6 review of
train data → E-4 human evaluation protocol → E-5 full benchmark. *Exit gate: a result
reportable under project rules, with human eval alongside.*

**Phase 3 — capability (months).** D-5 real-text acquisition, D-3 length expansion if D1=B,
T-3 model scaling. *Exit gate: independent-benchmark chrF++ materially above V1's 16–20.*

Phase 1 is cheap and mostly mechanical. Phase 3 is the real project. Do not start Phase 3
before Phase 1, or you will not be able to tell whether new data helped.

---

## 10. Risks

| Risk | Mitigation |
|---|---|
| Dedup shrinks the corpus and scores drop hard | Expected and correct. Communicate up front that V1's 95 was an artifact, so the drop is not read as regression. |
| No native-speaker review capacity materializes | Phase 2 stalls and no result is reportable under project rules. Resolve D3 early; consider paid elicitation. |
| Chasing IndicGenBench under D1=A | Wrong target. If A is chosen, the benchmark becomes a secondary sanity check, not the goal. |
| Notebook and `train_seq2seq.py` drift again | Single source of truth for `task_prefix` and preprocessing; assert equivalence in a test. |
| Synthetic data quality is unknown, not just duplicated | Review sampling should score adequacy, not just spot-check. Dedup does not fix wrong translations. |

---

## 11. Definition of done for V2

1. Corpus de-duplicated, document-split, with a written dedup report.
2. Near-duplicate CI gate passing, and demonstrated to fail on the V1 corpus.
3. Test set native-speaker reviewed.
4. In-domain and independent-benchmark scores both reported for every run.
5. Human evaluation (adequacy/fluency, ≥2 raters, agreement reported) alongside every automatic metric.
6. No result described as "accuracy".
7. Model revision pinned; dataset and config hashes recorded with the run.

---

## Appendix A — reproducing the V1 findings

```bash
# in-domain scores + exact-match rate
PYTHONPATH=src .venv/bin/python -c "..."   # see reports/mt5-garhwali-eval/metrics.json

# corpus profile: length, templates, provenance
PYTHONPATH=src .venv/bin/python -c "..."   # §3 numbers

# rebuild splits with the direction-safe grouping
PYTHONPATH=src .venv/bin/python scripts/build_experimental_corpus.py
PYTHONPATH=src .venv/bin/python scripts/build_splits.py \
  --input data/staging/experimental_hi_gbm_corpus.jsonl \
  --output-dir data/staging/experimental_splits --seed 42
```

Full V1 metrics: `reports/mt5-garhwali-eval/metrics.json`.
