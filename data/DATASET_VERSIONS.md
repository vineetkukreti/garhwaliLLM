# Dataset versions

| Version | Primary Location | Staging / Fallback | Rows | Tier | Status |
|---|---|---|---|---|---|
| v1 | `data/v1/` | `data/staging/v1_candidates/` | 7,240 pairs | experimental synthetic, 0 reviewed | **Superseded** — baseline reproduction |
| v2 | `data/v2/` | `data/staging/v2_splits/` | 10,000 pairs / 20k SFT | defensible **silver**, `human_verified=NO` | **Defensible Silver** — failure mode benchmark |
| v3 | `data/v3/` | `data/staging/v3_splits/` | 5,000 pairs / 10,000 directional | Grammar-grounded candidate/SILVER | 75-cell vocabulary-expanded gold candidate |
| v4 | `data/v4/` | `data/staging/v4_splits/` | 31,548 directional rows | Multi-source production research candidate | Grounded in PahariLI, Dhyani, CGL, Chatak, Benjwal |
| v4.1 Gold | `data/gold/v4_1_golden/` | `releases/v4/garhwali_v4_1_gold_corpus.zip` | 31,548 directional rows | 7-point automated audit + adjudicated | **Current Production Gold Release** |

`data/gold/` remains reserved for records with independently evidenced native
review and adjudication. A folder name, schema pass, automated gate, or
model-generated reviewer identity cannot promote a corpus to Gold.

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
`PYTHONPATH=src python workflows/audit/audit_v2_feedback.py` to create the deterministic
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
