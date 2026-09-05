# Corpus Specification and Preparation Pipeline

## 1. Storage layers

Never edit source files in place.

```text
raw -> staging -> silver -> gold -> train/validation
                      \
                       -> rejected

benchmark (separate, immutable, evaluation only)
```

- **Raw:** exact acquired bytes, license snapshot, checksum.
- **Staging:** extracted records with raw text and provenance.
- **Silver:** automatically normalized/aligned/generated candidates.
- **Gold:** human-reviewed and approved translation records.
- **Benchmark:** evaluation records unavailable to training.
- **Rejected:** retained identifiers and rejection reasons, without silently recycling them.

## 2. Canonical JSONL record

Each line is one translation relation:

```json
{
  "pair_id": "gbm-hi-community-000001",
  "source_text_raw": "...",
  "source_text_norm": "...",
  "target_text_raw": "...",
  "target_text_norm": "...",
  "source_lang": "gbm",
  "target_lang": "hi",
  "source_script": "Deva",
  "target_script": "Deva",
  "direction": "gbm-hi",
  "dialect": "unknown",
  "region": "Pauri Garhwal",
  "domain": "daily_conversation",
  "register": "informal",
  "source_id": "community-drive-001",
  "source_document_id": "session-2026-001",
  "source_segment_id": "17",
  "license_id": "consent-v1-cc-by-4.0",
  "provenance_type": "human_original",
  "synthetic_model": null,
  "translator_id": "tr-004",
  "reviewer_id": "rv-002",
  "adjudicator_id": null,
  "quality_status": "reviewed",
  "adequacy": 5,
  "fluency": 5,
  "orthography_status": "accepted_variant",
  "pii_status": "none",
  "created_at": "2026-08-30T00:00:00Z",
  "updated_at": "2026-08-30T00:00:00Z",
  "split_group": "session-2026-001",
  "content_hash": "sha256:...",
  "notes": ""
}
```

Never use an empty string to mean “unknown” when `null` or an explicit `unknown` category is appropriate.

## 3. Language and script codes

- Garhwali: ISO 639-3 `gbm`.
- Hindi: ISO 639-1 `hi`; use `hin` only where a tool requires ISO 639-3.
- English: `en`/`eng` according to tool requirements.
- Devanagari script: ISO 15924 `Deva`.
- Latin script: `Latn`.

Maintain one internal canonical code set and map to model-specific tags at the boundary.

## 4. Extraction

### Digital text

1. Save original HTML/JSON/XML/text.
2. Extract visible linguistic content.
3. Remove navigation, cookie notices, menus, duplicated sidebars, and comments unless intentionally collected.
4. Preserve paragraph and document boundaries.
5. Attach page/revision/source metadata to every segment.

### PDF/OCR

1. Render pages at adequate resolution.
2. OCR with a Devanagari-capable engine.
3. Preserve page number and bounding box where practical.
4. Detect repeated headers/footers.
5. Join line-wrapped words only under controlled rules.
6. Send low-confidence pages for human correction.
7. Never normalize away characters merely because the OCR engine is uncertain.

### Human collection

1. Give prompts by domain/intent, not word-for-word machine templates alone.
2. Collect Garhwali original and Hindi translation.
3. Ask for dialect/region and naturalness confirmation.
4. Store consent version.
5. Assign a collection session as the split group.

## 5. Unicode normalization

Use Unicode NFC as the default. Keep both raw and normalized text.

Safe baseline operations:

- Convert CRLF/CR line endings to LF.
- Normalize Unicode to NFC.
- Replace repeated ordinary spaces/tabs with one space.
- Trim leading/trailing whitespace.
- Standardize a small, documented set of quote and punctuation variants.
- Remove zero-width characters only after logging their presence and confirming they are not linguistically required.
- Normalize digit style only in a derived field; preserve original digits in raw text.

Do not blindly:

- Apply NFKC to all text.
- Replace `ळ` with `ल`.
- Remove nukta or chandrabindu.
- Convert Garhwali forms toward Hindi spelling.
- Strip punctuation or numbers.
- Lowercase English proper names without reason.

Every normalization function must be idempotent: normalizing twice produces the same output as once.

## 6. Sentence segmentation

Segment using Devanagari danda (`।`, `॥`), Latin punctuation, and paragraph boundaries, but protect:

- Decimal numbers.
- Abbreviations.
- Initials.
- URLs and email-like strings.
- Ellipses.
- Quoted sentences.

For dialogue, keep speaker turns. For songs/poetry, preserve line structure and tag the genre rather than forcing prose segmentation.

## 7. Filtering

Reject or quarantine records that meet any of these conditions:

- Empty source or target.
- Excessive markup or OCR garbage.
- Language mismatch confirmed by a human.
- Source and target are identical beyond legitimate named entities.
- Target is a transliteration when translation was requested.
- Severe length mismatch without a valid linguistic reason.
- Personal data not covered by consent.
- Rights status not approved.
- Benchmark content or a near duplicate of it.
- Translation contains explanations, labels, or commentary not in the source.

Automatic filters propose decisions; reviewers decide borderline cases.

Useful soft warnings:

- Character length ratio outside `0.35-3.0`.
- More than 30% Latin characters in a Devanagari target.
- Repetition of the same 3-gram four or more times.
- Unbalanced quotes/brackets.
- Numbers present in source but missing or changed in target.
- Source/target embedding similarity below an empirically selected threshold.

## 8. Language identification

Generic language detectors often confuse Garhwali, Hindi, Kumaoni, and related Devanagari languages. Use a cascade:

1. Script check.
2. Character/word heuristic warnings.
3. A PahariLI-based classifier expanded with Hindi and code-mixed examples.
4. Native-speaker review for gold and benchmark data.

Language-ID confidence is not translation quality.

## 9. Deduplication and leakage control

Run four levels:

1. Exact raw hash.
2. Exact normalized hash.
3. Near duplicate within language using character n-gram MinHash/SimHash.
4. Cross-lingual semantic duplicate detection for benchmark leakage.

Group all versions of the same source document, story, video, contributor session, or translated template into one split.

For the current experimental Hindi-Garhwali corpus, the build step also applies a stricter training cleanup:

- exact duplicate directed triples are kept once: `(direction, source_text_norm, target_text_norm)`
- both directions of one text pair share a split group based on the unordered normalized text pair
- rows with identical `source_text_norm == target_text_norm` are dropped from training
- rows where the same `(direction, source_text_norm)` has multiple different targets are dropped from training rather than guessed

This conservative policy removed only a small number of rows in the current package, but it prevents the model from learning copy behavior or contradictory targets.

Current cleaned package audit:

| Check | Result |
|---|---:|
| total rows | 7,240 |
| train / validation / test | 6,462 / 405 / 373 |
| exact directed duplicate groups | 0 |
| identical source-target rows | 0 |
| same-source conflicting target groups | 0 |
| cross-split pair overlap | 0 |

Benchmark denylist checks should include:

- Exact source hash.
- Exact target hash.
- Punctuation/space-insensitive hash.
- Character 5-gram similarity.
- Semantic nearest-neighbor review for the top matches.

## 10. Alignment

For naturally parallel documents:

1. Align headings/paragraphs using stable identifiers.
2. Generate candidate sentence alignments using length and multilingual embeddings.
3. Allow 1:1, 1:2, 2:1, and explicit unaligned cases.
4. Present candidates to a bilingual reviewer.
5. Store alignment type and confidence.

Do not concatenate unrelated sentences merely to force 1:1 rows.

## 11. Silver and synthetic data

Allowed generation patterns:

- Hindi sentence -> teacher Garhwali candidate -> native correction.
- Garhwali monolingual sentence -> Hindi candidate -> native correction.
- Gold pair -> controlled paraphrase -> bilingual verification.
- Back-translation cycle -> rank candidates -> human selection.

Required metadata:

- Teacher model and exact revision.
- Prompt/template version.
- Generation parameters.
- Whether the human accepted unchanged, edited, or rejected it.
- Edit distance from candidate to final.

Recommended mixing for early training:

- 70-90% human-original or human-translated gold.
- 10-30% human-corrected synthetic.
- 0% unreviewed synthetic in the main gold run.

Run a separate ablation to measure synthetic data's effect.

## 12. Train/validation/test policy

- Public benchmark: evaluation-only, immutable.
- Local hidden test: 1,000-2,000 independently translated sentences.
- Development set: 500-1,000 gold sentences for iteration.
- Training: everything else that meets rights/quality gates.

Use group-aware split ratios such as 90/5/5 for internally collected data, but do not move public benchmark records into those ratios.

Stratify coverage by:

- Direction.
- Dialect/region.
- Domain.
- Length bucket.
- Formality.
- source type.
- human/synthetic provenance.

## 13. Dataset versioning

Use semantic versions:

- Patch (`1.0.1`): metadata or obvious typo corrections with no changed split membership.
- Minor (`1.1.0`): new records or revised annotations.
- Major (`2.0.0`): schema, rights, split, or orthography policy changes.

Each release contains:

- JSONL/Parquet files.
- Source registry.
- License/attribution file.
- Dataset card.
- Quality report.
- Checksums.
- Dedup/leakage report.
- Change log.

## 14. Data quality gates

Before training:

- Schema validation: 100% pass.
- Approved rights: 100% pass.
- Benchmark exact-hash collision: 0.
- Empty/identical pairs: 0 unless specifically justified.
- PII unresolved: 0.
- Human-reviewed status: 100% for gold.
- Random audit acceptance: at least 95% for a release candidate.
- Direction/domain/dialect distribution report generated.
