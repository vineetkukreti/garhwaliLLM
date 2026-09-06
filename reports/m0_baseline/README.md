# M0 Baseline — Confirm Task Difficulty

**Milestone:** M0 (see `docs/00_MASTER_ROADMAP.md` §5).
**Purpose:** Establish the zero-shot / no-fine-tuning floor on the FROZEN benchmark.
Every later fine-tuned model must beat these numbers.

## Setup

- **Benchmark:** `data/benchmark/indicgenbench/` (IndicGenBench FLORES-IN derived views).
  EVALUATION-ONLY, canary-protected. Read-only here: nothing was trained, fit, or copied
  into any training path.
- **Split:** `dev` only. `test` was left untouched for the final report.
- **Directions:** `gbm-hi` and `hi-gbm` (the two priority directions).
- **Sample:** random fixed-seed subsample of **300 of 997** dev records per direction,
  `seed=13` (Python `random.Random(13).sample`, then sorted by `pair_id`).
- **Decoding:** beam search, `num_beams=4`, `do_sample=False`, `max_new_tokens=256`.
- **Hardware:** RTX 4050 6 GB, fp16 on GPU. No OOM; no CPU fallback was needed.
  mt5-small was additionally confirmed identical in fp32 (fp16 was not the cause of its
  garbage output).
- **Versions:** transformers 5.16.1, torch 2.13.0+cu130, sacrebleu 2.6.0. Model
  revision `main` for both checkpoints (no immutable commit pin was published upstream —
  a reviewer limitation).

## Results (dev, n=300/direction, seed=13)

| Model | Direction | SacreBLEU | chrF++ | Num. preservation | Wrong-script rate | Source-copy | Empty |
|---|---|---:|---:|---:|---:|---:|---:|
| `google/mt5-small` (no FT) | gbm→hi | 0.01 | 0.36 | 0.00 | 0.98 | 0.00 | 0.00 |
| `google/mt5-small` (no FT) | hi→gbm | 0.00 | 0.25 | 0.00 | 0.99 | 0.00 | 0.00 |
| `facebook/nllb-200-distilled-600M` (Hindi proxy) | gbm→hi | 19.66 | 44.80 | 0.99 | 0.00 | 0.00 | 0.00 |
| `facebook/nllb-200-distilled-600M` (Hindi proxy) | hi→gbm | 8.67 | 36.02 | 0.98 | 0.01 | 0.00 | 0.00 |

SacreBLEU signature: `nrefs:1|case:mixed|eff:no|tok:13a|smooth:exp|version:2.6.0`.
chrF++ = `sacrebleu.corpus_chrf(..., word_order=2)`.

## What M0 shows about task difficulty

1. **A pretraining-only checkpoint is useless for this task.** `mt5-small` with no
   fine-tuning produces `<extra_id_0>` sentinel spam and non-Devanagari fragments:
   BLEU ≈ 0, chrF++ 0.2–0.4 (pure character-noise floor), wrong-script rate ~98%,
   0% number preservation. This is the **expected and legitimate M0 result**, not a bug.
   It confirms the roadmap's premise: the corpus must teach the Garhwali mapping; the
   base model only contributes Devanagari/Hindi priors.

2. **A strong existing MT system does NOT solve Garhwali unaided.** NLLB-200 has **no
   Garhwali code**; Hindi (`hin_Deva`) was substituted on both sides (see limitation
   below). Even with that generous proxy:
   - `gbm→hi` reaches BLEU 19.7 / chrF++ 44.8 — but this largely reflects Garhwali's
     lexical closeness to Hindi (the model does light normalisation / partial
     rewriting and leaves untranslated Garhwali tokens such as `कन्ना`, `लीनू चेंदू`).
   - `hi→gbm` collapses to BLEU 8.7 / chrF++ 36.0: asked for Hindi it simply returns
     near-Hindi, which only partially overlaps a true Garhwali reference. Generation
     *into* Garhwali is the genuinely unsupported direction and the harder problem.
   - Number/entity preservation is good (~98%) — the one thing a mature MT stack gets
     for free.

3. **The floor to beat:** any fine-tuned model claiming progress must clear
   **chrF++ ≈ 45 (gbm→hi)** and **chrF++ ≈ 36 (hi→gbm)**, and must beat NLLB on
   human adequacy/fluency — automatic overlap alone is misleading here because the
   NLLB "score" is partly a language-similarity artefact, not translation skill.

## Limitations a reviewer must know

- **NLLB Hindi-proxy substitution.** `NLLB_LANG_CODES` maps both `gbm` and `hi` to
  `hin_Deva`. For `gbm→hi` the request degenerates to an approximate Hindi→Hindi
  clean-up; for `hi→gbm` there is no target Garhwali code at all. NLLB's scores are a
  proxy measurement of "how far does Hindi get you", **not** evidence of Garhwali
  capability.
- **300/997 subsample.** BLEU is unstable on small sets; treat ±1–2 BLEU as noise.
  Fixed seed 13 makes it reproducible. Full-dev and test runs are deferred to the
  final M-report.
- **Model revision `main`**, not a pinned commit hash — upstream could move.
- **mt5-small fp16.** Verified to give byte-identical metrics to fp32, so the fp16 path
  is not confounding the garbage result.
- Single seed, single run, no bootstrap CI — sufficient for a floor, not for model
  comparison.

## Files

- `results.json` — all metrics, config, and 10 example outputs per model/direction.
- `<model>/<direction>/metrics.json` + `predictions.jsonl` — raw per-run output from
  `scripts/evaluate_model.py`.
- `<model>/<direction>.log` — run logs.

## Reproduce

```
PYTHONPATH=src .venv/bin/python scripts/evaluate_model.py \
  --model-dir google/mt5-small --model-type mt5 \
  --test-file data/benchmark/indicgenbench/dev.gbm-hi.jsonl \
  --output-dir reports/m0_baseline/mt5-small/gbm-hi \
  --sample-size 300 --seed 13 --batch-size 16 --num-beams 4

PYTHONPATH=src .venv/bin/python scripts/evaluate_model.py \
  --model-dir facebook/nllb-200-distilled-600M --model-type nllb \
  --test-file data/benchmark/indicgenbench/dev.hi-gbm.jsonl \
  --output-dir reports/m0_baseline/nllb-200-distilled-600M/hi-gbm \
  --sample-size 300 --seed 13 --batch-size 8 --num-beams 4 --fp16

PYTHONPATH=src .venv/bin/python scripts/aggregate_m0_baseline.py
```
