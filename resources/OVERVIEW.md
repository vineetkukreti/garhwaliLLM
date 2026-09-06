# Linguistic Ground Truth & Grammatical Assets (`grammar_and_lexicon/`)

This directory houses the foundational linguistic specifications, lexicons, morphological paradigms, grammar matrices, and diagnostic benchmarks for Central Garhwali (Srinagariya) Machine Translation.

To maintain **scientific reproducibility**, **historical baseline tracking**, and **clean modularity**, all assets are organized **version-wise** across the project milestones.

---

## Directory Architecture

```
grammar_and_lexicon/
├── latest/ -> v4_archival_and_university/     # Canonical symlink pointing to newest literature assets
├── v1_classical_baseline/                     # [V1: Grierson & Chatak 1959 Foundation]
│   ├── lexicon_core_117.jsonl                 # Canonical 117-lemma baseline lexicon
│   ├── raw_sources/                           # Original unmodified extracts (dictionary, grammar, pairs)
│   ├── diagnostic_suite/                      # 120-sentence benchmark suite & 10 syntactic rule slices
│   └── manifests/                             # Audit records, changes log, and chapter inventories
│
├── v2_defensible_expansion/                   # [V2: Silver Grammar & Master Lexicon]
│   ├── lexicon_master_expanded.jsonl          # 751 verified lemmas with POS, gender & definitions
│   ├── grammar_rules_expanded_conservative.jsonl # 20 machine-checkable rules with regex validators
│   ├── morphology_paradigms.jsonl             # 32 inflection tables (noun/verb/pronoun declensions)
│   ├── controlled_generation_templates.jsonl  # 36 domain-specific generation templates
│   ├── lexical_relations_source_backed.jsonl  # Synonyms, antonyms, echo-words (75 relations)
│   ├── sensory_and_sound_lexicon.jsonl        # Onomatopoeic & sensory vocabulary (65 items)
│   ├── dialect_variants.jsonl                 # Srinagariya vs. Tehri/Pauri variants
│   ├── sentence_pairs_reference_enriched.jsonl# 120 verified & corrected reference pairs
│   └── native_review_queue.jsonl              # Review queue for native speaker validation
│
├── v3_anti_calque_matrices/                   # [V3: Hard-Negative Anti-Calque Matrices]
│   ├── matrices/                              # Algorithmic JSON specification matrices
│   │   ├── garhwali_case_pronoun_matrix.json  # Fused ergatives (मैन, तैन, व्वैन, हमन)
│   │   ├── garhwali_prohibitive_and_negation_matrix.json # Prohibitives (मत → जन/झनि)
│   │   ├── garhwali_verbal_aspect_matrix.json # Habitual zero-copula (-द/-दि)
│   │   └── garhwali_numerals_counting_matrix.json # Numerals 1-100, fractions, currency (टका)
│   └── synthetic_pairs/                       # Matrix-generated hard-negative pairs
│       ├── matrix_synthetic_pairs.jsonl       # Initial 831 matrix pairs
│       └── matrix_synthetic_pairs_expanded.jsonl # 5,000 expanded hard-negative pairs
│
└── v4_archival_and_university/                # [V4: University Curricula & Field Corpora]
    ├── srinagariya_disambiguation_pairs.jsonl # 1,500 polysemy disambiguation pairs (खुद, जन, कु)
    ├── uou_cgl_syllabus/                      # Uttarakhand Open University (CGL-103 & CGL-104)
    │   ├── uou_cgl_extracted_vocab.jsonl      # CGL-103 core vocabulary & cultural glossary
    │   ├── uou_cgl_proverbs_idioms.jsonl      # CGL-104 proverbs (पखाणा) & idioms (हबड़ा)
    │   └── cgl_vocab_parallel_sentences.jsonl # Contextual vocabulary sentence frames
    ├── benjwal_shabdkosh/                     # Benjwal Garhwali Shabdkosh (2004)
    │   ├── benjwal_srinagariya_lexicon.jsonl  # Extracted Srinagariya dictionary entries
    │   ├── benjwal_synthetic_parallel.jsonl   # Parallel dictionary usage examples
    │   └── benjwal_parallel_training_pairs.jsonl # High-precision training pairs
    ├── dhyani_folk_corpus/                    # Dr. Dhyani (1985) Field Documentation
    │   ├── dhyani_gold_parallel_sentences.jsonl # Gold folk and agrarian sentences
    │   └── dhyani_colloquial_dialogues.jsonl  # Natural colloquial dialogues
    └── docx_glossary/                         # Native DOCX Glossary
        └── garhwali_hindi_glossary_from_docx.jsonl # 509 curated lexical pairs
```

---

## Backward Compatibility Guarantee

For existing scripts, evaluation runners, and tests that reference root paths (such as `grammar_and_lexicon/lexicon_master_expanded.jsonl`), **relative symlinks** are maintained at the root level pointing directly to their versioned targets. 

All pytest suites (`pytest -q`) and project validators (`validate_corpus.py`) pass without configuration changes.
