# Kafal AI system design

## Product boundary

The source JSONL/JSON/CSV files remain immutable research artifacts. MongoDB is the operational review store, not the only copy. Mechanical validation may create warnings, but only attributable bilingual decisions can create verified data.

```mermaid
flowchart LR
  A[resources and curated datasets] --> B[typed discovery and SHA-256 importer]
  B --> C[(MongoDB operational store)]
  C --> D[FastAPI workflow service]
  D --> E[React reviewer workbenches]
  E --> F[R1 bilingual decision]
  F --> G[blind R2 decision]
  G -->|agreement| H[verified candidate]
  G -->|disagreement| I[adjudication]
  I --> H
  H --> J[release preview and manifest]
```

## Workflow invariants

```mermaid
stateDiagram-v2
  [*] --> QueuedR1: import as unverified
  QueuedR1 --> QueuedR2: R1 submits
  QueuedR2 --> Verified: independent agreement
  QueuedR2 --> QueuedAdjudication: disagreement or unsure
  QueuedAdjudication --> Verified: final accepted form
  QueuedAdjudication --> Rejected: unusable evidence
  [*] --> Excluded: benchmark or training exclusion
```

- Correct means accept the displayed snapshot and advance.
- Incorrect requires at least one controlled error tag and a changed correction.
- R2 cannot equal R1 and cannot see R1's answer before submitting.
- Completed items do not return to that reviewer at the same stage.
- Imported V4/`gold` human-looking labels are retained only under `originalClaims`; platform status starts unverified.
- Benchmark material is outside the normal review/training queue.
- Original text and review events are never silently overwritten.

## Workbench types

| Kind | Primary editor | Important checks |
|---|---|---|
| Sentence pair | Hindi/Garhwali comparison and corrected target | meaning, omission/addition, named entities, Hindi leakage, agreement |
| Lexeme | lemma, gloss, POS, gender, sense, dialect, example | wrong gloss, missing/polysemous sense, source citation |
| Morphology | polymorphic nested field/grid editor | person, number, gender, case, suffix, dialect distribution |
| Grammar rule | rule statement, patterns, examples, regex tests | false positives/negatives, exceptions, attestation |
| Template/matrix | pattern, slots, generated pair | slot constraints, unnatural template output, duplicates |
| Cultural expression | proverb/idiom/riddle plus explanation | literal vs idiomatic meaning, register, cultural notes |

## Error taxonomy

The backend stores stable codes; interfaces may localize labels.

- Meaning/alignment: `MISTRANSLATION`, `OMISSION`, `ADDITION`, `WRONG_SENSE`, `ENTITY_CHANGED`, `PAIR_MISALIGNED`.
- Hindi leakage: `HI_TOKEN_COPIED`, `HI_COPULA_LEAK`, `HI_ERGATIVE_NE_LEAK`, `HI_NEGATION_NAHIN_LEAK`, `HI_POSTPOSITION_LEAK`, `UNTRANSLATED_SPAN`, `IDENTICAL_SOURCE_TARGET`.
- Morphosyntax: `PERSON_AGREEMENT`, `NUMBER_AGREEMENT`, `GENDER_AGREEMENT`, `CASE_MARKING`, `PRONOUN_FORM`, `COPULA_AUXILIARY`, `VERB_INFLECTION`, `ASPECT_FORM`, `WORD_ORDER`.
- Orthography: `L_VS_RETROFLEX_L`, `NASALIZATION`, `UNICODE_NORMALIZATION`, `DEVANAGARI_SPELLING`, `ROMANIZED_CONTAMINATION`, `SPACING`, `OCR_ERROR`.
- Resource/provenance: `WRONG_GLOSS`, `MISSING_SENSE`, `WRONG_POS`, `DIALECT_LABEL`, `EXAMPLE_MISMATCH`, `SOURCE_CITATION`, `LICENSE_UNCLEAR`, `PII`, `DUPLICATE`.

An error occurrence should eventually support `fieldPath`, offending span offsets, expected replacement, severity, and a reviewer remark.

## Collections

- `source_records`: immutable normalized envelope plus full original payload, source path, content hash, version, and original claims.
- `review_items`: canonical workflow state and reviewer separation fields.
- `assignments`: active/expired/completed leases.
- `decisions`: immutable R1/R2/adjudication verdicts, corrections, tags, remarks, actor and time.
- `audit_events`: append-only workflow events.
- `tag_definitions`: versionable controlled error vocabulary.

Future production collections: users, role bindings, qualification profiles, guideline versions, import batches, adjudications, source assets, release snapshots, and export jobs.

## Security boundary

The included deployment is local development infrastructure: authenticated MongoDB, ignored credentials, and loopback-only ports. Before inviting external reviewers, add an identity provider, server-derived reviewer identity, RBAC dependencies, CSRF/session controls, TLS reverse proxy, rate limits, secrets management, Mongo least-privilege users, replica-set transactions, encrypted backups, and monitoring. Never treat the demo sign-in or client-side role screens as authentication.

## Production acceptance gates

1. Concurrent claims prove only one active lease per item/stage.
2. Wrong cannot submit without a changed correction and tag.
3. R2 identity differs from R1/contributor and remains blind until submit.
4. Stale snapshots return HTTP 409.
5. Every mutation records actor, server time, prior/new hash, guideline version, and request ID.
6. Import is idempotent and reconciles record counts and hashes.
7. Benchmarks cannot enter review-for-training or release exports.
8. Only agreement/adjudication plus rights clearance can enter Gold.
9. Keyboard-only and mobile workflows pass WCAG AA checks.
10. Restore drills and release reproduction succeed.
