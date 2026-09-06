# Benchmark and Evaluation Specification

## 1. Benchmark goals

The benchmark must answer four separate questions:

1. Does the model preserve meaning?
2. Does it generate natural Garhwali/Hindi?
3. Does it work across dialects, domains, lengths, and noisy spelling?
4. Is an improvement real rather than contamination or metric noise?

## 2. Benchmark suites

### Suite A: IndicGenBench FLORES-IN

Use the official `validation` and `test`-corresponding splits as published. Create derived evaluation views:

- `gbm-en`
- `en-gbm`
- `gbm-hi`
- `hi-gbm`

For `gbm-hi`, align records through stable common source information. Record the exact dataset revision and alignment script. Do not edit references to make a model score better. If an obvious reference error is corrected, publish both original and corrected evaluations.

### Suite B: Local natural-use test

Create 1,000-2,000 independently translated pairs from original prompts or permissioned source material. Suggested composition:

| Domain | Share |
|---|---:|
| Daily conversation | 25% |
| Public services and governance | 10% |
| Education | 10% |
| Agriculture/environment | 10% |
| Healthcare navigation, non-diagnostic | 10% |
| Travel/geography | 10% |
| Stories/culture | 10% |
| News/general information | 10% |
| Technology | 5% |

### Suite C: Challenge tests

Maintain small targeted sets:

- 100 names and Uttarakhand locations.
- 100 numbers/dates/units/currencies.
- 100 negations and questions.
- 100 gender/person/number agreement cases.
- 100 idioms/cultural expressions.
- 100 code-mixed/noisy spelling cases.
- At least 100 examples for each well-represented dialect.

### Suite D: Robustness transformations

Derive controlled variants without changing the gold reference:

- Alternate space/punctuation forms.
- Common Unicode/OCR confusions.
- Romanized Garhwali as a separate transliteration front-end test.
- Typographical noise at defined rates.

Report clean and noisy results separately.

## 3. Leakage prevention

Before every training run:

1. Compute benchmark text SHA-256 hashes.
2. Normalize a copy and compute normalized hashes.
3. Search candidate training data for exact collisions.
4. Run character n-gram near-duplicate matching.
5. Review semantic nearest neighbors above the selected threshold.
6. Store a signed/dated leakage report.

Never publish benchmark references inside training notebooks or prompt-generation data.

## 4. Automatic metrics

Report all metrics on detokenized Unicode text.

### chrF++ - primary automatic metric

Character n-gram matching is useful when inflection and spelling variation matter. Use SacreBLEU's chrF with `word_order=2`, which denotes chrF++.

### SacreBLEU - secondary

Report the complete SacreBLEU signature, tokenization, casing, and version. BLEU is helpful for comparison but unstable on small sets and penalizes valid alternate wording.

### Exact preservation checks

Calculate:

- Numeric value preservation rate.
- Named-entity preservation/transliteration rate.
- URL/email preservation where applicable.
- Empty-output rate.
- Source-copy rate.
- Repetition rate.
- Wrong-script/language rate.

### Neural metrics

COMET models based on XLM-R do not list Garhwali among their covered languages. You may report COMET experimentally, but do not make it the primary decision metric until its correlation with your Garhwali human judgments is measured.

## 5. Human evaluation

Adapt MQM-style explicit error analysis for Garhwali:

- Accuracy: mistranslation, omission, addition, named entity, number, negation.
- Fluency: grammar, word order, spelling, punctuation.
- Terminology.
- Register/politeness.
- Dialect validity/mismatch.
- Cultural/idiomatic adequacy.

For each major release:

- Sample at least 300 outputs per direction.
- Use at least two qualified raters per output.
- Randomize and blind model identities.
- Adjudicate critical errors and large score disagreements.
- Report mean adequacy/fluency, error counts, severity-weighted MQM score, and confidence intervals.

## 6. Statistical comparison

Use paired bootstrap resampling or paired approximate randomization over the same test sentences. SacreBLEU supports paired significance testing.

Do not claim that model B is better because its BLEU is 0.2 higher on one run. Compare:

- Multiple seeds where affordable.
- Confidence interval/significance.
- Human evaluation.
- Subgroup regressions.
- Latency and model size.

## 7. Evaluation output format

Each run writes:

```text
reports/<run_id>/
├── metrics.json
├── predictions.jsonl
├── errors.jsonl
├── subgroup_metrics.csv
├── leakage_report.json
├── generation_config.json
├── environment.txt
└── model_card_fragment.md
```

Prediction record:

```json
{
  "pair_id": "...",
  "source": "...",
  "reference": "...",
  "prediction": "...",
  "direction": "gbm-hi",
  "domain": "...",
  "dialect": "...",
  "numbers_ok": true,
  "source_copy": false
}
```

## 8. Release scorecard

A candidate model must have:

- No benchmark leakage.
- No unexplained regression larger than the defined tolerance in any priority dialect/domain.
- Lower critical-error rate than the current production model.
- Adequacy and fluency meeting the product threshold.
- Numeric/entity preservation meeting the use-case threshold.
- Acceptable p50/p95 latency and memory.
- Documented failure examples.

## 9. Benchmark publication

Publish:

- Benchmark purpose and domains.
- Construction and annotator process.
- Exact license.
- Data statement and dialect distribution.
- Known limitations.
- Baseline systems and configurations.
- Evaluation code and metric signatures.
- A clear “do not train” notice and canary.

Keep a hidden test portion if you intend to run a public leaderboard. Accept submitted predictions or run models in a controlled evaluator rather than distributing all references.

