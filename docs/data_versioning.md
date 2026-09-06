# Data versioning

## Directory meanings

| Location | Meaning | Training eligibility |
|---|---|---|
| `data/raw/` | immutable received/source material | no |
| `data/manifests/` | source, license, consent, and eligibility registry | metadata only |
| `data/staging/` | imported, normalized, candidate, generated, or split material | only when its tier/config explicitly permits |
| `data/v1/`, `data/v2/`, `data/v3/`, `data/v4/` | frozen named dataset release splits | tier-dependent |
| `data/gold/` | independently native-reviewed and adjudicated pairs only (`v4_1_golden/`) | yes |
| `data/benchmark/` | frozen evaluation/challenge data | never |
| `data/samples/` | tiny schema/examples | no production training |

`raw`, `staging`, versioned splits (`v3/`, `v4/`), and generated Gold JSONL are ignored by default because they
may be large, private, or redistributability-sensitive. Manifests, schemas,
small samples, scripts, and documentation belong in Git. A release must decide
explicitly which dataset artifacts may be distributed.

## Current versions

| Version | Evidence in this checkout | Honest status |
|---|---|---|
| V1 | `data/v1/` (7,240 experimental rows and splits) | superseded synthetic experiment |
| V2 | `data/v2/` (9,991 accepted base pairs; 17,922/1,080/980 directional train/validation/test rows) | SILVER, unreviewed |
| V3 | `data/v3/` (10,000 directional staging rows; automated quality filtering reports) | candidate/SILVER pending bilingual review |
| V4/V4.1 | `data/v4/` and `data/gold/v4_1_golden/` (31,548 directional rows with mixed synthetic/aligned/reference/human provenance) | 7-point audited and adjudicated production release |

Do not infer quality from the folder name `gold`, an audit filename, schema
compliance, or model agreement. Gold requires identifiable bilingual review,
independent adjudication, and documented source rights.

## Creating a version

1. Register every source and its license/consent decision.
2. Keep raw files immutable and record hashes.
3. Import to canonical JSONL while retaining raw and normalized fields.
4. Audit exact duplicates, conflicting targets, identical source/target pairs,
   language/script problems, and quality flags.
5. Assign a stable `split_group` before splitting; both directions and related
   variants must share it.
6. Exclude benchmark hashes and verify cross-split leakage.
7. Write a version metadata file with parent hash, row counts, transformation
   version, seed, tier, creation time, and audit references.
8. Promote to Gold only through the reviewer/adjudicator workflow.
9. Add a `configs/data/<version>.yaml` entry and use it from experiments.

The generic `scripts/prepare_data.py` implements conservative normalization,
group splitting, hashes, and metadata. Source-specific importers and
`scripts/review_annotations.py` remain the authority for provenance and Gold
promotion.
