# Dataset versions

| Version | Location | Rows | Tier | Status |
|---|---|---|---|---|
| v1 | `data/v1/` | 7,240 pairs | experimental synthetic, 0 reviewed | **Superseded** — reproduction only |
| v2 | `data/v2/` | 10,000 pairs | defensible **silver**, `human_verified=NO` | **Current** training corpus |
| v3 | `data/gold/` | target 1,000–2,000 | **gold**, native-reviewed | Not started |

Tiers, strictly:

* **experimental** — machine-generated, unscreened. Staging only.
* **silver** — machine-generated and machine-screened. Trainable as an experiment; never a
  trustworthy evaluation reference.
* **gold** — adjudicated by a native speaker. The only tier allowed in `data/gold/`, and the only
  tier whose scores are reportable without caveat.

`data/benchmark/` (IndicGenBench) sits outside this ladder: it is frozen, evaluation-only, and
carries a canary. Never copy benchmark rows into any version above.

## Feedback audit (no version bump)

The advisory file `changes_to_existing_sources.json` is tracked as a
read-only feedback input, not as `v3` or a replacement for V2. Run
`PYTHONPATH=src python scripts/audit_v2_feedback.py` to create the deterministic
artifacts under `data/v2/feedback_v1/`:

* `audit_report.json` validates the advisory and canonical V2 schema, records
  conservative classifications and validator/schema gaps, confirms the
  silver/gold guardrails, and hashes/compares source counts with the V2
  generation summary when its fields are comparable.
* `review_queue.csv` queues Hindi `से` and `को` rows for native semantic-role
  review. It contains no automatic corrections.

The audit never rewrites any V2 CSV, infers gender/senses/morphology/dialect,
or promotes a row to gold. The recommended lexeme schema is a deferred
extension because V2 is sentence-pair data. Until native adjudication and a
deliberate dataset build occur, V2 remains the current `silver_defensible_v1`
corpus and the feedback audit does not change this version table.

The audit also accepts `--summary PATH` (defaulting to the V2 summary). It
returns a nonzero exit code for invalid feedback, canonical data, or a
comparable summary; an unavailable/incompatible summary is reported explicitly
and is not treated as an equality claim.
