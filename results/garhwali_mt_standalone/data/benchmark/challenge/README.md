# Everyday-Speech Challenge Benchmark (`challenge-set-v1`)

## Purpose

Stage 1 of `docs/00_MASTER_ROADMAP.md` requires a local challenge set of 300–500
sentences. The frozen IndicGenBench benchmark used elsewhere in this project is
FLORES — Wikipedia / news prose — which does **not** reflect how Garhwali and
Hindi are actually spoken. This set is the approved second benchmark: 300
**everyday-speech** Hindi sentences to be translated into Garhwali later by
qualified annotators and used only to measure model quality on real spoken
language.

## Contents

`challenge_pool.jsonl` — 300 rows, one JSON object per line. Fields:

| field | meaning |
|---|---|
| `challenge_id` | unique id, `challenge-0001` … `challenge-0300` |
| `source_id` | always `challenge-set-v1` (benchmark provenance tag) |
| `text_hi` | the Hindi sentence (natural spoken register) |
| `category` | one of the 8 roadmap categories (below) |
| `domain` | rough topical domain, cycled across the 10 project domains |
| `direction_intended` | `hi-gbm` (Hindi shown, Garhwali to be produced) |
| `benchmark_only` | always `true` — see integrity rule |

## Category coverage

| category | count |
|---|---|
| `dialect_variants` | 38 |
| `honorifics_register` | 38 |
| `agreement_gender_number_case` | 38 |
| `negation_and_questions` | 38 |
| `numbers_dates_money_measures` | 37 |
| `names_and_uttarakhand_locations` | 37 |
| `idioms_and_cultural_expressions` | 37 |
| `hindi_garhwali_code_mixing` | 37 |
| **total** | **300** |

## CRITICAL INTEGRITY RULE — never train on this set

These sentences must **never** enter the training corpus (`data/staging/`,
`data/gold/`, or any training split). Guarantees:

1. **Location** — the set lives only under `data/benchmark/`. Nothing here is a
   training input.
2. **Row flags** — every row carries `benchmark_only: true` and the shared
   `source_id: "challenge-set-v1"` so it is identifiable anywhere it appears.
3. **App guard** — `app/annotate.py` loads `challenge_pool.jsonl` at startup and
   **removes from the served seed pool any sentence whose normalized text matches
   a challenge sentence** (`_load_seed_pool()` + `CHALLENGE_POOL_PATH`, which is
   deliberately not env-overridable). `tests/test_annotate.py` asserts zero
   normalized-text overlap between this pool and `data/staging/seed_pool.jsonl`,
   and asserts the category balance above.

When these sentences are translated for benchmarking, store the resulting pairs
under `data/benchmark/` as well — never under `data/staging/` or `data/gold/`.

## Regeneration

Authored by hand. The assembly helper used to serialize the sentence lists into
JSONL is kept outside the repo (scratchpad); editing `challenge_pool.jsonl`
directly is fine as long as the integrity test keeps passing.
