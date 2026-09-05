# Garhwali Linguistic Extraction v1

This package restructures the uploaded Garhwali material into machine-readable resources for a Hindi ↔ Garhwali model. It is deliberately conservative: **source-backed does not mean native-verified**.

## What changed

The original working source has **10 grammar rules, 117 dictionary entries, and 120 sentence-pair references**. Those are useful seeds, but they are too flat for a morphology-rich, dialect-variable language. This package adds sense IDs, lexical relations, semantic categories, dialect records, morphology features, controlled generation templates, and an explicit native-review queue.

Two existing validator assumptions are specifically corrected:

- The old genitive regex must not reject `की`/`का`, because the source rule itself permits `कु / की / का`.
- `मत` must not be rejected globally; the source rule itself gives `आज जंगल मत जै।` as a Garhwali negative imperative.

## Files

- `manifest.json` — package counts and status.
- `changes_to_existing_sources.json` — exact recommended changes to your current source files.
- `lexicon_core_117.jsonl` — all 117 supplied dictionary entries, normalized into a richer schema.
- `lexical_relations_source_backed.jsonl` — word-pairs, synonym clusters, and polysemous headwords from the categorized dictionary material available in the uploaded sources.
- `sensory_and_sound_lexicon.jsonl` — taste, smell, touch/texture/temperature, and sound-symbolic vocabulary.
- `grammar_rules_expanded_conservative.jsonl` — revised rules + source-backed observations, with unsafe assumptions downgraded to review/extraction targets.
- `morphology_paradigms.jsonl` — compact feature structures for copula, aspect, cases, pronouns, and unresolved noun/future paradigms.
- `dialect_variants.jsonl` — subdialect inventory and observed grammatical/phonological variation.
- `controlled_generation_templates.jsonl` — templates for generating **silver candidates**, with semantic slot guards.
- `source_section_inventory.jsonl` — map of the grammar/dictionary sections still worth extracting deeply.
- `sentence_pairs_reference_enriched.jsonl` — the supplied 120 sentence pairs retained as review evidence, not gold.
- `native_review_queue.jsonl` — priority list for the next linguistic extraction pass.

## Most important next extraction

For the exact behavior you described — different forms by **gender, object/case, person and tense** — the highest-value pages are the grammar book's sections on:

1. `लिंग` and `स्त्री प्रत्यय`
2. `वचन` and `बहुवचन ज्ञापक शब्दावली`
3. `कारक`
4. `सर्वनाम`
5. `विशेष्य-विशेषण सम्बन्ध`
6. `क्रिया-पद`: वर्तमान, भूत, भविष्य, घटमान काल, कृदन्त, सहायक क्रिया
7. `प्रत्यय और उपसर्ग`

I have **not invented** the missing feminine suffix or complete noun/verb paradigms from Hindi. Where the current searchable source did not expose a reliable exact paradigm, the record is marked `extraction_target` / `needs_native_review`. That is safer for model training than creating an attractive but wrong grammar table.

## Recommended use

- **Gold MT training:** only after native-speaker review/adjudication.
- **Silver experiments:** use controlled templates plus reviewed lexemes; keep `human_verified=false`.
- **Validator:** use high-confidence copy signals (`में`, `नहीं`, Hindi copulas) carefully, but do not treat every `से`, `को`, `का/की` as a mechanical one-to-one mapping.
- **Lexicon training:** train contextual examples/senses, not only isolated word→word pairs.
- **Dialect handling:** store variants rather than deleting them.

## Derived diagnostic dataset

Run:

```bash
PYTHONPATH=src python scripts/build_linguistic_diagnostic.py
```

This creates `derived_diagnostic_v1/` with a provisional bidirectional
diagnostic set, a contamination/source-flag quarantine, per-rule slices, an
audit report, and `native_review_sheet.csv`. It deliberately does **not** create
training splits or gold data. A row is excluded from the diagnostic candidates
when either sentence side already occurs in the V1 training split or V2 silver
corpus, when the source supplied an automatic review flag, or when the
conservative follow-up audit in `manual_audit_flags.json` found a language,
meaning, naturalness, or rule-tag issue. The automatic
screen is exact after conservative normalization; near-duplicate and semantic
contamination still require review.

## Suggested next schema for a fully extracted grammar rule

```json
{
  "rule_id": "noun_gender_class_x",
  "feature": "gender",
  "condition": "...source-backed condition...",
  "masculine_pattern": "...",
  "feminine_pattern": "...",
  "exceptions": [],
  "examples": [{"gbm": "...", "hi": "..."}],
  "dialect": "...",
  "source_document": "...",
  "source_page": "...",
  "confidence": 0.0,
  "human_verified": false
}
```

This is the structure to use when the gender/number/case pages are transcribed exactly.
