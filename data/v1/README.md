# Dataset v1 — experimental synthetic corpus (frozen snapshot)

**Status:** superseded by `data/v2/`. Kept for reproducing the V1 results only.
**Do not train new models on this.**

| File | Rows | What it is |
|---|---|---|
| `experimental_hi_gbm_corpus.jsonl` | 7,240 | Base synthetic hi↔gbm corpus (`GARHWALI_SONG_API` generated) |
| `experimental_with_lexicon_corpus.jsonl` | 7,767 | Same, plus DOCX glossary entries |
| `splits/` | 6,462 / 405 / 373 | train / validation / test for the base corpus |
| `splits_with_lexicon/` | — | train / validation / test for the lexicon-augmented corpus |

These are byte-identical copies of `data/staging/experimental_*`, which remain in place so
`configs/mt5_synthetic_experiment.yaml` and `configs/mt5_lexicon_experiment.yaml` keep working.
Regenerate with `scripts/build_experimental_corpus.py` + `scripts/build_splits.py`.

## Why it was superseded

* ~99.9% AI-generated, zero human-reviewed rows; every row stamped `EXPERIMENTAL_TRAINING_ONLY_NOT_GOLD`.
* Median training sentence is 4 words vs. IndicGenBench's median 23 — no training row reaches
  benchmark length.
* Random-template generation with 60.5% template collapse; the original splits leaked, giving a
  meaningless BLEU 93 on test while scoring BLEU 1.84 / chrF++ 15.79 on IndicGenBench.

Nothing here is gold. `quality_status` is `candidate` for all rows.
