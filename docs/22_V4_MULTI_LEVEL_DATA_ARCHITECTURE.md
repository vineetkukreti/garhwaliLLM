# 02: V4 Multi-Level Data Architecture & Length Geometry
**Garhwali Neural Machine Translation (Phase 4)**  
**Document Code:** `V4-DOC-02`  
**Status:** Canonical Design Specification

---

## 1. Architectural Philosophy

Machine translation between closely related languages (such as Hindi and Central Pahari Garhwali) presents a unique failure mode: **"The False Cognate / Lazy Transfer Trap"**. Because mT5 has seen billions of Hindi tokens during pre-training, it heavily favors copying Hindi tokens whenever the loss gradient on low-frequency Garhwali target tokens is ambiguous.

To defeat this tendency, the Phase 4 dataset cannot simply be a generic collection of sentences. It must be architected across **six hierarchical linguistic levels** with mathematically controlled **sentence length geometry**.

```
                       ┌─────────────────────────────────────────────────────────┐
                       │          V4 DATASET ARCHITECTURE: 6 LEVELS              │
                       └────────────────────────────┬────────────────────────────┘
                                                    │
        ┌───────────────┬───────────────┬───────────┴───┬───────────────┬───────────────┐
        ▼               ▼               ▼               ▼               ▼               ▼
 ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
 │   LEVEL 0   │ │   LEVEL 1   │ │   LEVEL 2   │ │   LEVEL 3   │ │   LEVEL 4   │ │   LEVEL 5   │
 │ Orthography │ │   Lexical   │ │ Morphologic │ │  Syntactic  │ │ Socioling.  │ │ Anti-Calque │
 │   & Script  │ │ Breadth/TTR │ │  Paradigms  │ │  & Clauses  │ │ & Registers │ │  Hard Neg.  │
 └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘
```

---

## 2. The 6-Level Hierarchy of V4 Data Design

### Level 0: Orthographic & Character-Level Normalization
* **The Retroflex Lateral Flap (`ळ` - U+0933):** Garhwali phonemically distinguishes dental `ल` and retroflex `ळ` (e.g., *गळा* - throat vs *गला* - melted, *सोळ* - sixteen vs *सोलह*, *बाळ* - hair vs *बाल* - child). All V4 training sentences must preserve `ळ` rather than degrading to Hindi `ल`.
* **Nasalization Consistency (`ँ` vs `ं`):** Locative plurals (*घामूं* - in the sun, *बाखर्यों* - of goats) and 1st-person verbs (*छौं*, *जांदौं*) must adhere to uniform chandrabindu / anusvara representations to prevent token fragmentation in mT5's SentencePiece vocabulary.
* **Unicode Normalization:** All text must be pre-processed with Unicode Normal Form C (`NFC`), collapsing decomposed diacritics into canonical single codepoints (e.g., ensuring `ड़` is `U+095C`, not `U+0921 + U+093C`).

---

### Level 1: Lexical Breadth & Zipfian Frequency Floor
* **Target Vocabulary Breadth:** At least **3,500 – 5,000 unique Garhwali lemmas** (nouns, verbs, adjectives, adverbs).
* **Zipfian Frequency Floor:** In neural models, a rare word cannot overcome pre-trained Hindi priors unless it achieves a critical occurrence threshold. Every core everyday Garhwali lemma must appear in **at least 25–40 diverse syntactic contexts**:
  - *बाट* (path / road) $\ge$ 40 occurrences
  - *भैर* (outside) $\ge$ 40 occurrences
  - *भितर* (inside) $\ge$ 40 occurrences
  - *डोखरा* (field) $\ge$ 30 occurrences
  - *पाणी* (water) $\ge$ 50 occurrences
  - *टका* (currency) $\ge$ 50 occurrences
  - *जाणा / मनखि* (people) $\ge$ 40 occurrences
* **Lexical Sourcing:** Integration of the 634-word DOCX glossary, Dr. Govind Chatak's vocabulary, and the Scribd dictionaries.

---

### Level 2: Morphological Paradigms (Inflectional Precision)
Garhwali is markedly more synthetic than modern analytic Hindi. Key markers must be modeled with complete paradigm tables:

| Paradigm | Hindi Source | Garhwali Form | Rule & Function |
| :--- | :--- | :--- | :--- |
| **Ergative Suffix** | मैंने, उसने, हमने, उन्होंने | **`मैंन, व्वैन, हमन, उन`** | Past transitive agent takes suffix `-न`. Hindi `ने` is banned. |
| **Dative / Accusative** | मुझको / मुझे, उसको / उसे | **`म्यतैं / मिकूं, वैतैं / व्वैतैं`** | Postpositions `तैं / कूं` directly attached or oblique. |
| **Ablative Source** | घर से, पेड़ से | **`घर बटि, डालि बटि`** | Postposition `बटि` marks separation, origin, and time elapsed. |
| **Comitative** | मेरे साथ, उसके साथ | **`म्ये दगड़ि, वै दगड़ि`** | Postposition `दगड़ि` marks accompaniment. |
| **Adjectival Agreement** | मीठा / मीठी, अच्छा / अच्छी | **`मीठो / मीठी, भलो / भली`** | Masculine singular terminates in `-ओ` agreeing with `-ओ` nouns. |
| **Direct Plurals** | बकरियाँ, गायें, नदियाँ | **`बाखरि, गौ / गौं, गाड़`** | Feminine nouns undergo vowel reduction or zero suffix. |

---

### Level 3: Syntactic & Clause-Level Variety
V4 must move past simple Subject-Object-Verb sentences:
1. **Compound Auxiliaries & Vector Verbs:**
   - *दे देना* $\rightarrow$ **`दे द्या / दे दिने`**
   - *खा लेना* $\rightarrow$ **`खै ल्या / खै दे`**
   - *चला जाना* $\rightarrow$ **`हिटि गे / गे`**
   - *बोल उठना* $\rightarrow$ **`कुड़्यै उठि`**
2. **Correlative & Subordinating Clauses:**
   - *जब बारिश रुकी, तब हम निकले* $\rightarrow$ **`जब बरखा थमी, तब हाम निकळा।`**
   - *जो मेहनत करेगा, वही जीतेगा* $\rightarrow$ **`जु महनत करलो, सोइ जीतलो।`**
3. **Causative Verb Morphology:**
   - *करना* (to do) $\rightarrow$ *कराना* $\rightarrow$ **`कराण / करौण`**
   - *खाना* (to eat) $\rightarrow$ *खिलाना* $\rightarrow$ **`ख्वौण / ख्वाण`**

---

### Level 4: Sociolinguistic Registers & Dialect Anchoring
* **Standard Target Dialect:** Anchor on **Srinagari-Salani** (the lingua franca of Pauri-Garhwal, used in regional literature and broadcasts).
* **Honorific Triad:**
  - **Intimate (तू):** *तू खा / तू आ* $\rightarrow$ `तू खा / तू ऐ`
  - **Familiar (तुम):** *तुम खाओ / तुम आओ* $\rightarrow$ `तुम खाया / तुम आवा`
  - **Honorific (आप):** *आप खाइए / आप आइए* $\rightarrow$ `आप खां / आप औं` (or `आप खाया / आप ऐजा`)

---

### Level 5: Hard Negative Mining (Anti-Calque Pairs)
Deliberately designed pairs that penalize the "lazy transfer" behavior of the model:
1. **Prohibitive Mandate:** 1,200+ imperative sentences converting Hindi `मत <verb>` $\rightarrow$ **`जन <verb>`**. Target outputs containing `मत` receive an automated 100% rejection penalty.
2. **Inner Noun Flips:** Sentences forcing frequent Hindi words to flip to native equivalents:
   - *रास्ता* $\rightarrow$ **`बाट`**
   - *बाहर* $\rightarrow$ **`भैर`**
   - *अंदर* $\rightarrow$ **`भितर`**
   - *यहाँ / वहाँ / कहाँ* $\rightarrow$ **`यख / वख / कख`**
   - *कल (yesterday)* $\rightarrow$ **`ब्याळ`**
   - *कल (tomorrow)* $\rightarrow$ **`भोल`**
   - *रुपये* $\rightarrow$ **`टका`**
3. **Habitual Zero-Copula Enforcement:** Habitual statements ending strictly in **`-द / -दि / -दा`** without the appended copula `च` (*सूरज निकलता है* $\rightarrow$ `घाम उग्गद`).

---

## 3. Sentence Length Geometry & Token Distribution

To prevent length bias, the 18,000–20,000 dataset is partitioned into three precise length buckets:

```
┌────────────────────────────────────────────────────────────────────────┐
│               SENTENCE LENGTH DISTRIBUTION (18,000 PAIRS)              │
├──────────────────────────┬─────────────────────────────┬───────────────┤
│ Tier 1: Short (Snappy)   │ 2 – 5 words (3 – 8 tokens)  │ 20% (3,600)   │
│ Tier 2: Medium (Dialogue)│ 6 – 12 words (8 – 18 tokens)│ 55% (9,900)   │
│ Tier 3: Long (Complex)   │ 13 – 22 words (19 – 35 tok) │ 25% (4,500)   │
└──────────────────────────┴─────────────────────────────┴───────────────┘
```

### Purpose of Length Tiers:
* **Tier 1 (Short):** Forces the model to learn sharp boundary tokens, copulas, particles (`जन`, `नि`), single-word commands, and numerical measures without contextual fuzziness.
* **Tier 2 (Medium):** Simulates natural colloquial everyday dialogue (family life, agriculture, travel, shopping, weather).
* **Tier 3 (Long):** Prevents premature sequence termination (`</s>`) on multi-clause inputs and enforces long-range case dependencies across subordinate clauses.

### Token Length Ratio Bounds ($R = \frac{\text{len}(GBM)}{\text{len}(HIN)}$):
* **Permissible Range:** **$0.85 \le R \le 1.20$**
* Any synthetic pair where $R < 0.70$ (word dropping) or $R > 1.35$ (hallucinatory repetition loop) is quarantined and eliminated during preprocessing.

---

## 4. Target Corpus Balance (The 4 Pillars)

| Pillar | Category | Pair Count | Proportion | Source & Construction |
| :--- | :--- | :---: | :---: | :--- |
| **Pillar 1** | **Authentic Literature & Lexicons** | 2,500 | 14% | Chatak (1959), Chandola Dissertation, Grierson LSI, DOCX Glossary |
| **Pillar 2** | **Programmatic Grammar Matrices** | 3,500 | 19% | Numerals 1–100, Fractions, Currency `टका`, Ergative `-न`, Prohibitive `जन` |
| **Pillar 3** | **Conversational Life Domains** | 6,000 | 33% | 10 Himalayan Domains (Farming, Livestock, Kitchen, Weather, Medicine, etc.) |
| **Pillar 4** | **Anti-Calque Hard Negatives** | 6,000 | 34% | High-frequency Hindi leakage targets (`मत`, `रास्ता`, `बाहर`, `अंदर`, `रुपये`) |
| **TOTAL** | **V4 Production Dataset** | **18,000** | **100%** | **Balanced across all 6 levels and 3 length tiers** |
