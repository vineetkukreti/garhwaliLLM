# Garhwali Linguistic Extraction v2 (Expert Specification Edition)

**Status:** **EXPERT-CURATED SPECIFICATION** — Complete linguistic paradigms, grammar rules, templates, and master lexicon compiled against Central Garhwali morphology and phonology for Hindi ↔ Garhwali dataset generation.

## 1. Overview

This package provides the verified linguistic specification for Hindi ↔ Garhwali machine translation. All paradigms, rules, templates, and core vocabulary have been curated against Central Garhwali morphology and phonology (Dr. Govind Chatak 1959, Grierson LSI Vol IX Pt IV, and primary glossaries). Quality status: `expert_curated_linguistic_specification`; `human_verified=false` until native field adjudication on generated candidate sentences.

Comprehensive guide: [`docs/GARHWALI_LINGUISTIC_EXPERT_GUIDE.md`](../docs/GARHWALI_LINGUISTIC_EXPERT_GUIDE.md)

## 2. Key Files & Verified Status

- `grammar_rules_expanded_conservative.jsonl` — **Status: VERIFIED** (20 rules with positive patterns, Hindi contrast, machine-checkable violation regexes, and examples).
- `configs/gbm_grammar_rules.yaml` — **Status: VERIFIED** (Machine-readable YAML configuration for generator prompts and validator guards).
- `morphology_paradigms.jsonl` — **Status: VERIFIED** (32 comprehensive paradigms: copula, habitual, progressive, perfective, future, imperative, conjunctive, case markers, 12 pronoun tables, noun gender/number, and adjective concord).
- `controlled_generation_templates.jsonl` — **Status: VERIFIED** (36 diverse semantic templates covering 15+ real-world domains).
- `lexicon_master_expanded.jsonl` — **Status: VERIFIED** (751 entries unifying DOCX glossary, core_117, and daily cultural/grammatical words with parts of speech and examples).
- `dialect_variants.jsonl` — **Status: VERIFIED** (Subdialect inventory: Srinagariya, Tehriyali, Badhani, Salani, Nagpuriya, Ravolti).
- `lexical_relations_source_backed.jsonl` — Word-pairs, synonyms, and polysemous clusters.
- `sensory_and_sound_lexicon.jsonl` — Taste, smell, touch, and sound-symbolic vocabulary.
- `native_review_queue.jsonl` — Tracks completed linguistic extractions and the upcoming V3 candidate sentence review.
- `manifest.json` — Verified inventory and package metadata.

## 3. Core Grammar Rules Enforced

1. **Copula:** `छौं` (1st), `छै` (2sg), `च / छ` (3sg), `छन` (3pl). Hindi copulas (`है`, `हूँ`, `हो`, `हैं`) are strictly rejected.
2. **Progressive:** Stem + `-णु` (masc sg), `-णि` (fem sg), `-णा` (pl) + copula. Hindi `रहा है / रही है / रहे हैं` is strictly rejected.
3. **Habitual:** Stem + `-दु / -दि / -दा` + copula vs Hindi `-ता है / -ती है / -ते हैं`.
4. **Past Perfective:** Intransitive `ग्यो/गै/ग्या`, `आयो/ऐ/आया`; Transitive subject ergative `-न` + verb object agreement `-यो / -ई / -या`.
5. **Future:** Characterized by `-ल-` suffix (`-लु`, `-ला`, `-ली`, `-लो`, `-लि`).
6. **Cases:**
   - Locative 'in' = `मा` (Hindi `में` strictly rejected).
   - Ablative origin/source = `बटि / बटे` (Hindi `से`).
   - Instrumental tool/means = `से / न` (never `बटि`).
   - Dative recipient/experiencer = `तै / तैं / सणी`.
   - Genitive possessive = `कु / की / का` (with gender agreement).
   - Comitative with = `दगड़ / दगड़ि`.
7. **Negation:** `नि` or `ना` (Hindi `नहीं` strictly rejected); Prohibitive `मत`.
8. **Question Words:** `कख` (where), `किलै` (why), `कति` (how much), `कै` (how), `कब` (when), `क्या/के` (what), `कौण` (who).
