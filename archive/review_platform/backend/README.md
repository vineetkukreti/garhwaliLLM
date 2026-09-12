# Review platform backend

FastAPI + MongoDB backend for blind two-pass bilingual review. It imports only `resources/` and `data/curated/{v1,v2,v3,v4,gold}`. It does not import `data/benchmark`, and it treats source-provided V4/gold reviewer/status fields as `originalClaims`, not verified platform decisions.

Install dependencies in an isolated environment, then preview before any write:

```bash
cd review_platform/backend
pip install -r requirements.txt
MONGO_URI='mongodb://...' python -m app.cli --project-root ../..
MONGO_URI='mongodb://...' python -m app.cli --project-root ../.. --commit
pytest -q
```

`--commit` is idempotent by stable source path/record ID and content hash. A changed source is flagged without destroying completed human decisions. Mongo is started locally with `cp ../.env.example ../.env && docker compose -f ../docker-compose.yml up -d` after replacing the sample password.
