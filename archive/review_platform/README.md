# Kafal AI — Garhwali Data Review Platform

Kafal AI is a review-first React/FastAPI/MongoDB workspace for converting the project's candidate and SILVER linguistic material into defensibly human-reviewed data. It supports sentence pairs, lexicon entries, morphology paradigms, grammar rules, source evidence, blind second review, adjudication, audit history, and release gates.

## What is implemented

- 18 responsive React routes covering the reviewer, linguist, adjudicator, curator, and release-manager journeys.
- A mandatory correction-and-tag gate when a reviewer marks a translation incorrect.
- Distinct R1, blind R2, disagreement, adjudication, verified, rejected, and excluded states.
- Import adapters for machine-readable files below `resources/` and `data/curated/`.
- Immutable original payloads and explicit `originalClaims` for unsupported legacy reviewer/Gold labels.
- MongoDB source records, review items, decisions, assignments, tags, and audit events.
- SHA-256 content identity, idempotent batched imports, leases, and release-preview blocking.
- A dedicated local MongoDB instance bound only to `127.0.0.1:27018`, leaving the existing project database untouched.

The React application is currently fixture-backed so that the full interaction design can be reviewed before binding every form to the API. The backend is a functional development foundation. Production deployment still requires OIDC authentication, role enforcement at every endpoint, TLS, transactional workflow updates on a replica set, backup/restore drills, and load/concurrency testing.

## Run the UI

```bash
cd review_platform/frontend
npm install
npm run dev
```

Open `http://127.0.0.1:5173/#/dashboard`.

## Run MongoDB and the API

The local secret is stored in the ignored `review_platform/.env`. The public template is `.env.example`.

```bash
docker compose -f review_platform/docker-compose.yml up -d mongo
set -a; source review_platform/.env; set +a
MONGO_URI="$MONGO_HOST_URI" \
  PYTHONPATH=review_platform/backend \
  review_platform/backend/.venv/bin/python -m app.cli --project-root .
```

The importer defaults to preview. Add `--commit` only after checking its reconciliation counts.

After importing new source material, collapse exact and direction-reversed semantic duplicates so reviewers see one task while every source occurrence remains stored:

```bash
MONGO_URI="$MONGO_HOST_URI" \
  PYTHONPATH=review_platform/backend \
  review_platform/backend/.venv/bin/python -m app.deduplicate --commit
```

To launch the containerized API:

```bash
docker compose -f review_platform/docker-compose.yml up -d api
curl http://127.0.0.1:8080/health
```

## Verification

```bash
cd review_platform/frontend && npm run build
cd ../..
PYTHONPATH=review_platform/backend \
  review_platform/backend/.venv/bin/pytest -q review_platform/backend/tests
```

Visual checks are in [artifacts/dashboard.png](artifacts/dashboard.png) and [artifacts/review-mobile.png](artifacts/review-mobile.png).

See [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) for architecture and workflow details and [PENCIL_SCREEN_SPEC.md](PENCIL_SCREEN_SPEC.md) for the complete design-frame inventory.

The performed database load and deduplication counts are recorded in [IMPORT_REPORT.md](IMPORT_REPORT.md).
