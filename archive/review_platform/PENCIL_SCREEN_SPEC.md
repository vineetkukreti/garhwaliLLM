# Pencil screen specification

Target desktop frame: 1440×1024. Target mobile frame: 390×844. Use Noto Sans Devanagari for review content, 20–24 px paired text, line-height near 1.7, visible language labels, 44 px minimum targets, persistent focus indicators, and no color-only status.

The implemented React prototype combines related states into 18 routes. The complete Pencil information architecture contains these 28 frames:

| # | Frame | React route/status |
|---:|---|---|
| 1 | Sign in / invite | `#/signin`, implemented |
| 2 | Reviewer language/dialect profile | planned state of Users/Profile |
| 3 | Consent and data-use agreement | planned onboarding state |
| 4 | Calibration/qualification set | planned onboarding state |
| 5 | Reviewer dashboard | `#/dashboard`, implemented |
| 6 | Queue browser and filters | `#/queue`, implemented |
| 7 | Desktop sentence-pair review | `#/review`, implemented |
| 8 | Mobile sentence-pair review | responsive `#/review`, implemented |
| 9 | Lexeme and sense review | `#/lexicon`, implemented |
| 10 | Morphology paradigm grid | `#/morphology`, implemented |
| 11 | Grammar rule and regex test | `#/grammar`, implemented |
| 12 | Controlled template and slot review | planned specialized editor |
| 13 | Matrix row/table review | planned specialized editor |
| 14 | Proverbs/idioms/riddles review | planned specialized editor |
| 15 | Source evidence viewer | represented in review/provenance; split view planned |
| 16 | Blind second review | `#/blind`, implemented |
| 17 | R1/R2 comparison | `#/comparison`, implemented |
| 18 | Adjudication merge | `#/adjudication`, implemented |
| 19 | My history and corrected records | represented in `#/audit`; personal filter planned |
| 20 | Data explorer | `#/explorer`, implemented |
| 21 | Quality/error analytics | `#/analytics`, implemented |
| 22 | Provenance and license dashboard | `#/sources`, implemented |
| 23 | Import wizard | `#/import`, implemented |
| 24 | Import reconciliation report | planned final wizard state |
| 25 | Users, qualification, RBAC | `#/users`, implemented visual model |
| 26 | Taxonomy and guidelines | `#/taxonomy`, implemented |
| 27 | Audit explorer | `#/audit`, implemented |
| 28 | Gold release gate and manifest | `#/release`, implemented |

## Core pair-review frame

```text
┌ Queue progress · immutable item ID · version · dialect · source ┐
├──────────────────────────┬───────────────────────────────────────┤
│ Hindi source             │ Garhwali candidate                    │
│ large Devanagari text    │ highlighted machine-warning spans     │
├──────────────────────────┴───────────────────────────────────────┤
│ Evidence · grammar references · provenance · legacy-claim notice │
├──────────────────────────────────────────────────────────────────┤
│ Looks correct | Needs correction | Reject/escalate               │
│ Error-tag chips · severity · span selection                      │
│ Corrected field editor · remarks                                 │
├──────────────────────────────────────────────────────────────────┤
│ Save draft · skip with reason · submit and claim next            │
└──────────────────────────────────────────────────────────────────┘
```

Interaction rules: choosing correct submits the unchanged snapshot; choosing incorrect reveals correction fields and keeps submit disabled until content differs and at least one tag is selected; reject/escalate is only for unusable source, duplicate, rights/PII, unsupported dialect, or insufficient evidence. R2 receives the same content without R1 identity, verdict, correction, tags, or remarks.

The Pencil MCP connection was unavailable during this delivery, so no encrypted `.pen` file was fabricated through filesystem writes. These frame specifications and the visually validated React screens are the authoritative design handoff until the Pencil canvas is reconnected.
