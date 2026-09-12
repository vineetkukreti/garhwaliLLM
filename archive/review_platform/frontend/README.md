# Kafal AI · Garhwali Review Platform (frontend)

Isolated React + TypeScript + Vite prototype for bilingual quality review. It is intentionally fixture-backed: API persistence, authentication and MongoDB integration remain backend concerns and can be wired to the existing review schema without changing the interaction model.

## Run

```bash
npm install
npm run dev
npm run build
```

The app uses hash routes so every screen is linkable during the prototype phase:

`#/signin`, `#/dashboard`, `#/queue`, `#/review`, `#/lexicon`, `#/morphology`, `#/grammar`, `#/blind`, `#/comparison`, `#/adjudication`, `#/explorer`, `#/analytics`, `#/sources`, `#/import`, `#/users`, `#/taxonomy`, `#/audit`, `#/release`.

The fixture records mirror the repository’s `source_id`, `provenance_type`, `quality_status`, `review_status`, `human_verified`, `training_ready_gold`, source citation and reviewer fields. The sentence-pair screen enforces correction + tag completion for “Needs correction” and “Reject”, while “Looks correct” records a direct verification path. `1`, `2`, and `3` are keyboard shortcuts for the three decisions. The morphology table uses an accessible grid role and normal form controls for cell editing.
