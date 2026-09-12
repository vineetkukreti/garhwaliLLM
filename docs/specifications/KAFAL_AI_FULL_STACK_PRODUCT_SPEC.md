# Kafal AI full-stack product specification

Status: implementation baseline, 2026-09-12. Design source: `screen_design.pen` v2.17 (53 top-level frames). This document separates implemented behavior from designed or planned behavior.

## 1. Product boundary

Kafal AI is a controlled workspace for Garhwali-Hindi model testing, corpus exploration, native-speaker annotation, independent review, adjudication, data-quality analysis and release preparation. Public visitors see the landing and heritage pages. Authenticated research users see the application shell and only panels permitted by their role.

MongoDB is not itself a quality gate. User feedback and annotations enter candidate queues; they must not become training or Gold data without bilingual review, independent review, adjudication where needed, leakage checks, provenance checks and an immutable release export.

## 2. Design inventory and implementation mapping

| Pencil frames | Product area | React implementation | Persistent collections |
|---|---|---|---|
| 01-04 | Landing, sign-in, access request, workspace selector | Landing and sign-in implemented; access request and selector are next-stage designs | `users`, `workspaces`, `preferences`, `audit_events` |
| 05, 11-14 | Dashboard and review queue | Dashboard, queue and sentence review implemented | `items`, `assignments`, `decisions`, `audit_events` |
| 06-10 | Import and annotation | Import and annotation views implemented; multi-step import job orchestration remains to be wired | `imports`, `annotations`, `items`, `audit_events` |
| 15-17 | Blind review, adjudication, corpus explorer | Implemented views and review API baseline | `assignments`, `decisions`, `items` |
| 18-20 | Lexicon, morphology and grammar | Implemented views; corpus resources remain in versioned Mongo mirrors | `garhwali_mt_linguistics.*`; mutable proposals belong in `items` |
| 21-22 | Analytics and drill-down | Implemented overview; live aggregation is pending | operational collections plus release databases |
| 23-26 | Playground, decoding, comparison and diagnostics | Implemented | `feedback`, future `model_runs` |
| 27-28, 41 | Quality gates, release and publishing | Release preview implemented; export worker is pending | `release_jobs`, `audit_events` |
| 29-32, 44 | Infrastructure, users, permissions, audit, integrations | Users and audit views implemented; secure IAM and secret vault are pending | `users`, `api_integrations`, `audit_events` |
| 33-40 | Shared modal/drawer/toast/workflow states | Component/state designs; implemented selectively inside views | `ui_state`, `saved_views` where durable |
| 42-43 | Preferences and guidelines | Design complete; backend storage created | `preferences`, `ui_state` |
| 45 | Copilot/reviewer assistant | Design only; no autonomous promotion authority | future `assistant_sessions`, `audit_events` |
| 46-47 | Voice/Jagar and manuscript OCR studios | Design only; speech endpoints exist, OCR pipeline pending | future media metadata collections; binaries stay in object storage |
| 48-51 | Founder, contact, manifesto, open research | Public React pages implemented | contact persistence pending |

## 3. Access model

Public routes are `portal`, `about`, `contact`, `manifesto` and `research`. Protected routes redirect to `login`. The current sign-in is a client-side local-preview gate, not production authentication. Before deployment add an OIDC provider, server-issued secure cookies, CSRF protection, passwordless invitation flow, role checks on every protected API and MongoDB authentication/TLS.

Roles: `owner`, `admin`, `researcher`, `annotator`, `reviewer`, `second_reviewer`, `adjudicator`, `release_manager`, `viewer`. A translator may not review their own record. Blind second review must hide first-review identity and decision. Only an adjudicator resolves conflicts. Only a release manager can start a release export.

## 4. MongoDB topology

Immutable/query mirror databases: `garhwali_mt_v1`, `garhwali_mt_v2`, `garhwali_mt_v3`, `garhwali_mt_v4`, `garhwali_mt_v4_1`, `garhwali_mt_linguistics`, and `garhwali_mt_catalog`. Their canonical authority remains the hashed files in the repository.

Mutable application database: `garhwali_mt_platform`.

| Collection | Required purpose |
|---|---|
| `users`, `workspaces` | identity profile, roles, membership and selected workspace |
| `items` | reviewable projections, never an untracked replacement for canonical corpus rows |
| `assignments` | atomic claims, stage, reviewer and due time |
| `decisions` | append-only review decisions and corrections |
| `annotations`, `feedback` | candidate human inputs awaiting review |
| `imports` | upload checksum, mapping, validation report and commit status |
| `release_jobs` | gate snapshot, source hashes, exporter and output manifest |
| `tag_definitions` | controlled error taxonomy |
| `preferences`, `saved_views`, `ui_state` | durable user settings, filters and navigation state |
| `api_integrations` | integration metadata only; secrets must be encrypted outside ordinary documents |
| `audit_events` | append-only actor/action/entity/time/detail ledger |

Large audio, images, scans, archives and model weights must not be stored as MongoDB documents. Store immutable URIs, SHA-256 hashes, licences, consent and provenance metadata.

## 5. Implemented API baseline

- `GET /health`, `GET /ready`: process/model readiness.
- `POST /v1/translate`, `POST /v1/feedback`: inference and persistent candidate feedback.
- `GET /task`, `POST /submit`, `POST /skip`: annotation task flow persisted to MongoDB.
- `GET /v1/dashboard`, `GET /v1/search`: review overview and search.
- `POST /v1/queue/claim`, `POST /v1/items/{id}/decision`: atomic claim and persistent decision/audit event.
- `GET /v1/persistence/health`: Mongo connection status.
- `GET /v1/platform/bootstrap`: workspace, dashboard and taxonomy bootstrap.
- `GET/PUT /v1/platform/ui-state/{user}/{screen}`: persistent UI state.
- `GET /v1/platform/audit`: recent audit events.

## 6. Required completion work before production

1. Replace preview sign-in with server-enforced OIDC and role authorization.
2. Wire every form and bulk action to typed APIs; remove success simulations that claim storage while offline.
3. Add idempotency keys, optimistic concurrency/version fields and transactions for multi-document review transitions.
4. Implement import staging, validation reports, commit/rollback and immutable file hashes.
5. Implement blind-review separation, conflict detection and adjudication locks.
6. Build release jobs that query only approved snapshots and always rerun duplicate, conflict, identical-pair and split-leakage audits.
7. Add training snapshot manifests. Training consumes a signed exported snapshot, never live mutable collections.
8. Add backups, restore drills, Mongo authentication/TLS, secret management, rate limiting and monitoring.
9. Add browser end-to-end tests for all 53 designed states and accessibility checks.

## 7. Definition of done

A screen is complete only when its empty/loading/error/success states match the Pencil frame, keyboard and mobile behavior passes, every mutation persists through API restart, every mutation emits an audit event, authorization is enforced server-side, and automated tests prove the workflow. A design frame or static React mock alone is not a completed backend workflow.
