# 03: V4 Data Pipeline & Automated Quality Gate
**Garhwali Neural Machine Translation (Phase 4)**  
**Document Code:** `V4-DOC-03`  
**Status:** Engineering Standard & Linter Specification

---

## 1. End-to-End Pipeline Overview

The V4 dataset pipeline converts raw scholarly texts, programmatic grammar matrices, and conversational templates into a clean, verified, machine-trainable parallel corpus:

```mermaid
flowchart TD
    A[Scribd & Local Archive Sources] -->|Extraction & Normalization| D[Raw Lemma Bank]
    B[4 Grammar Matrices] -->|Parametric Permutations| E[Matrix Synthetics]
    C[10 Conversational Domain Prompts] -->|Lexical Slot-Filling| F[Domain Synthetics]
    
    D --> G[Unified Candidate Staging Pool]
    E --> G
    F --> G
    
    G --> H[Automated Quality Gate & Linter]
    H -->|Fails Any Gate| I[Quarantine / Re-Write Engine]
    I --> H
    H -->|Passes All 6 Gates| J[V4 Verified Gold/Silver Corpus]
    
    J --> K[Train Split: 80% / 14,400]
    J --> L[Val Split: 10% / 1,800]
    J --> M[Test Split: 10% / 1,800]
```

---

## 2. Pipeline Execution Stages

### Stage 1: Ingestion & Text Normalization
* **Input Sources:**
  - `govind_chatak_gadwali_bhasha.txt` (2,951 extracted lines)
  - `garhwali_hindi_glossary_from_docx.jsonl` (634 verified native pairs)
  - Dr. Anoop Chandola's Chicago Dissertation (Scribd download)
  - Grierson's LSI Vol. IX Pt. IV parallel parables
* **Normalization Actions:**
  - Apply Python `unicodedata.normalize('NFC', text)` to eliminate decomposed characters.
  - Standardize retroflex `ळ` (`U+0933`) and unified Devanagari danda punctuation (`।`).
  - Strip excessive whitespace, control characters, and OCR artifacts.

### Stage 2: Matrix Permutation Engine
* Using the 4 grammar JSON matrices created in `v4_preparation/grammar_matrices/`:
  1. `garhwali_numerals_counting_matrix.json`: Generates 1,500 pairs covering 1–100 cardinals, fractions (*अध्धो, देड, अढाई*), currency (*टका*), and classifiers (*जाणा, मणा*).
  2. `garhwali_case_pronoun_matrix.json`: Generates 1,000 pairs cycling through all 6 cases across 1st, 2nd, and 3rd person pronouns.
  3. `garhwali_prohibitive_and_negation_matrix.json`: Generates 1,200 pairs strictly mapping Hindi `मत <verb>` $\rightarrow$ Garhwali `जन <verb>`.
  4. `garhwali_verbal_aspect_matrix.json`: Generates 800 pairs enforcing synthetic zero-copula habitual endings (`-द / -दि / -दा`).

### Stage 3: Lexical Slot-Filling Engine
* For conversational domain templates, slots are filled dynamically using the 634-word verified native glossary:
  - `{SLOT_FIELD}` $\in$ `['डोखरा', 'सेरा', 'सारि']`
  - `{SLOT_PATH}` $\in$ `['बाट', 'बाटो', 'डगर']`
  - `{SLOT_WATER}` $\in$ `['पाणी', 'गाड़', 'मंगरा']`
  - `{SLOT_BOY}` $\in$ `['नौना', 'नौन्याळ', 'लौड़ा']`
  - `{SLOT_GIRL}` $\in$ `['नौनी', 'लौड़ी']`
  - `{SLOT_PARENTS}` $\in$ `['बौजी', 'बुबा', 'बाबाजी']`

---

## 3. The Automated Quality Gate (Linguistic Linter)

Every sentence pair MUST pass the following six automated gates in `scripts/validate_v4_corpus.py`. If a sentence triggers even one violation, it is rejected from the training set.

```
┌────────────────────────────────────────────────────────────────────────┐
│                   THE 6 QUALITY GATES (ZERO TOLERANCE)                 │
├─────────────────────────┬──────────────────────────────────────────────┤
│ Gate 1: Prohibition Gate│ Source 'मत' MUST map to 'जन'; 'मत' in target │
│                         │ triggers INSTANT REJECTION.                  │
├─────────────────────────┼──────────────────────────────────────────────┤
│ Gate 2: Ergative Gate   │ Source 'मैंने/उसने' MUST map to 'मैन/व्वैन'; │
│                         │ isolated 'ने' in target triggers REJECTION.  │
├─────────────────────────┼──────────────────────────────────────────────┤
│ Gate 3: Habitual Copula │ Target habitual verbs ending in '-द/-दि'     │
│         Gate            │ followed by 'च' trigger REJECTION.           │
├─────────────────────────┼──────────────────────────────────────────────┤
│ Gate 4: Currency Gate   │ Source 'रुपये' MUST map to 'टका';            │
│                         │ target containing 'रुपये' triggers REJECTION.│
├─────────────────────────┼──────────────────────────────────────────────┤
│ Gate 5: Lexical Leakage │ High-leak nouns ('रास्ता', 'बाहर', 'अंदर')   │
│         Gate            │ appearing unchanged trigger REJECTION.       │
├─────────────────────────┼──────────────────────────────────────────────┤
│ Gate 6: Length Ratio    │ Target/Source token ratio outside [0.85,1.20]│
│         Gate            │ triggers INSTANT REJECTION.                  │
└─────────────────────────┴──────────────────────────────────────────────┘
```

### Gate Implementation Rules (Python Regex Specification):

```python
# Gate 1: Prohibition Rule
if re.search(r'\bमत\b', hin_text):
    if not re.search(r'\b(जन|झनि)\b', gbm_text):
        return FAIL("Missing prohibitive particle 'जन'")
    if re.search(r'\bमत\b', gbm_text):
        return FAIL("Leaked Hindi 'मत' in Garhwali target")

# Gate 2: Ergative Rule
if re.search(r'\b(मैंने|उसने|तूने|हमने|उन्होंने)\b', hin_text):
    if re.search(r'\bने\b', gbm_text):
        return FAIL("Leaked separate Hindi postposition 'ने'")
    if not re.search(r'\b(मैंन|मैन|व्वैन|वैन|तैन|हमन|हामुन|उन)\b', gbm_text):
        return FAIL("Missing fused Garhwali ergative marker '-न'")

# Gate 3: Habitual Zero-Copula Rule
if re.search(r'\b(उग्गद|बग्गदि|जांद|रौंद|खांद|करद|देदि|पड़दि)\s+[चछ]', gbm_text):
    return FAIL("Redundant copula 'च/छ' appended to synthetic habitual verb")

# Gate 4: Currency Rule
if re.search(r'\b(रुपये|रुपया)\b', hin_text):
    if not re.search(r'\b(टका|रुप्या)\b', gbm_text):
        return FAIL("Failed to translate currency to 'टका'")

# Gate 5: Inner Lexical Leakage Rule
LEAK_PAIRS = [
    (r'\bरास्ता\b', r'\bबाट\b'),
    (r'\bबाहर\b', r'\bभैर\b'),
    (r'\bअंदर\b', r'\bभितर\b'),
    (r'\bयहाँ\b', r'\bयख\b'),
    (r'\bवहाँ\b', r'\bवख\b')
]
for hin_pat, gbm_pat in LEAK_PAIRS:
    if re.search(hin_pat, hin_text) and not re.search(gbm_pat, gbm_text):
        return FAIL(f"Hindi lexical leak: expected {gbm_pat}")
```

---

## 4. Dataset Partitioning & Leakage Prevention

The final verified corpus of 18,000 pairs will be partitioned into:
* **Train Split:** **14,400 pairs (80%)**
* **Validation Split:** **1,800 pairs (10%)**
* **Hold-Out Test Split:** **1,800 pairs (10%)**

### Strict Partitioning Guards:
1. **Zero Template Overlap:** Sentences generated from the same template skeleton MUST NOT appear in both Train and Test. Entire template families are quarantined exclusively to either Train, Val, or Test.
2. **Lexical Generalization Guarantee:** The hold-out Test set contains at least 300 unseen lexical combinations to objectively verify that the model generalizes rather than memorizing template IDs.
