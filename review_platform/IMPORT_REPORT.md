# MongoDB import reconciliation

Date: 2026-09-07 (Asia/Kolkata)

Scope: machine-readable JSONL, JSON, and CSV under `resources/` and `data/curated/`. Benchmark directories were not part of the importer scope.

| Measure | Count |
|---|---:|
| Source occurrences scanned and stored | 184,463 |
| Review-item envelopes stored | 184,463 |
| Unique semantic review tasks queued for R1 | 73,347 |
| Exact or direction-reversed duplicate occurrences excluded from queues | 111,116 |
| Stored error-tag definitions | 75 |
| Human decisions created by import | 0 |

Idempotence check after commit: 184,463 unchanged, 0 create, 0 changed.

All source occurrences remain queryable. Duplicate exclusion changes only queue eligibility and adds `duplicate_of`, `exclusion_reason=semantic_duplicate`, and a shared `semantic_key`. It does not delete source data. The order-independent pair key prevents both Hindi→Garhwali and Garhwali→Hindi copies of the same pair from being reviewed twice.

Legacy V4/`gold` human-looking status, reviewer, adequacy, and fluency fields are preserved under `originalClaims`. They create no platform decision and no verified/Gold state.

Live local services at delivery:

- MongoDB: `127.0.0.1:27018`, authenticated, dedicated Docker volume.
- FastAPI: `http://127.0.0.1:8080`, loopback only.
- React development UI: `http://127.0.0.1:4179/#/dashboard`.
