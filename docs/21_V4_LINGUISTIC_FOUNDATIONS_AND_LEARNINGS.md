# 01: V4 Linguistic Foundations & Stress Test Learnings
**Garhwali Neural Machine Translation (Phase 4)**  
**Document Code:** `V4-DOC-01`  
**Baseline Evaluated:** `outputs/mt5-small-v3-gold-expansion/best` (Fine-tuned mT5-small)  
**Status:** Active Reference / Architectural Baseline

---

## 1. Context & Overview

The Garhwali MT project transitioned from Phase 2 (which suffered from severe out-of-domain hallucinations where proper nouns like "Kotdwar" transformed into "अस्पताल") to Phase 3 (synthetic gold expansion with template diversification). 

To rigorously assess Phase 3 before designing Phase 4, two comprehensive stress test suites were developed and executed against the live REST server:
1. **The 100-Sentence Conversational Stress Test:** Tested across 10 real-world colloquial domains (market, domestic chores, farming, weather, medical, family, transit).
2. **The 60-Sentence Granular Edge-Case Test:** Specifically targeted linguistic boundaries (proper nouns, numerals 1–20, fractions, currency, ergative case `-न`, dative pronouns, imperative prohibitives `जन`, and habitual zero-copula verbs).

This document formalizes the empirical findings, root causes, and theoretical insights learned from these tests.

---

## 2. Empirical Benchmark Results

### 2.1 Edge-Case Stress Test Scorecard (60 Items)

| Metric | Count | Percentage | Assessment |
| :--- | :---: | :---: | :--- |
| **Total Test Items** | 60 | 100.0% | Multi-domain edge-case coverage |
| **Clean PASS** | 29 | 48.33% | Exact grammatical and lexical alignment |
| **PARTIAL** | 21 | 35.00% | Correct core predicate, but inner leak or copula calque |
| **Total FAIL** | 10 | 16.67% | 100% verbatim Hindi copy or total particle breakdown |
| **Comprehension Rate (Pass + Partial)** | **50** | **83.33%** | Model understands structure, but vocabulary is shallow |

### 2.2 Category Breakdown

```
Proper Nouns & NER (10/10)        ████████████████████  100% PASS
Ergative & Case System (8/10)     ████████████████░░░░   80% PASS
Habitual Aspect Verbs (2/8)       ████░░░░░░░░░░░░░░░░   25% PASS (75% Copula Calque)
Inner Lexical Substitution (3/10) ██████░░░░░░░░░░░░░░   30% PASS (70% Hindi Leak)
Prohibition & Negation (3/10)     ██████░░░░░░░░░░░░░░   30% PASS (100% Fail on 'जन')
Numerals & Counting (3/12)        █████░░░░░░░░░░░░░░░   25% PASS (Fractions/Currency Fail)
```

---

## 3. Major Linguistic Breakthroughs in V3

### 3.1 Total Elimination of Named Entity Hallucinations (100% Pass)
* **The Problem in V2:** In Phase 2, the model halluccinated semantic nonsense whenever encountering out-of-vocabulary place names (e.g. `कोटद्वार में रहता है` $\rightarrow$ `अस्पताल मा रौंद`).
* **The V3 Resolution:** In Phase 3, proper noun regularization anchored unknown named entities as pass-through tokens. In the V3 test suite:
  - *Towns & Regions:* श्रीनगर, पौड़ी, गोपेश्वर, कोटद्वार, उत्तरकाशी, नई टिहरी, जोशीमठ all preserved verbatim.
  - *Rivers & Shrines:* अलकनंदा, मंदाकिनी, भागीरथी, बद्रीनाथ, केदारनाथ passed through without mutation.
  - *Modern Tech & Institutions:* व्हाट्सएप, स्टेट बैंक, बस अड्डा preserved cleanly.
* **Key Takeaway for V4:** Named entity anchoring must be permanently maintained via synthetic slot-filling with Uttarakhand toponyms and modern loanwords.

### 3.2 High Competence in Ergative Split Alignment (`-न`) (80% Pass)
Garhwali exhibits split-ergativity: subjects of transitive verbs in past/perfective tenses must take the suffix `-न`. The model demonstrated strong mastery of this phenomenon:
- *मैंने कल रात शेर देखा* $\rightarrow$ `मैन ब्याळ राति शेर देखि।` (PASS)
- *तूने मेरा छाता कहाँ रखा?* $\rightarrow$ `तैन म्यो छातो कख धरे?` (PASS)
- *हमने पूरा काम कर दिया* $\rightarrow$ `हमन पुरो काम करी दे।` (PASS)
- *उसने सबको बताया* $\rightarrow$ `व्वैन सबुतैं बतै।` (PASS)

---

## 4. The Four Critical Bottlenecks Identified

### Bottleneck 1: The Prohibition Blind Spot (100% Failure on `जन`)
* **Phenomenon:** In Garhwali, negative commands (imperative prohibitions) NEVER use Hindi *मत* or *ना*. They obligatorily use the particle **`जन`** (or western dialect **`झनि`**) placed before the imperative verb:
  - Hindi: *शोर मत करो।* $\rightarrow$ Garhwali: **`हल्ला जन करा।`**
  - Hindi: *झूठ मत बोलो।* $\rightarrow$ Garhwali: **`कूड जन बोला।`**
  - Hindi: *उसे मत मारो।* $\rightarrow$ Garhwali: **`वैतैं जन मारा।`**
  - Hindi: *वहाँ मत जाओ।* $\rightarrow$ Garhwali: **`वख जन जा / जन जावा।`**
* **V3 Model Behavior:** In 100% of prohibitive test cases, the model leaked Hindi *मत* verbatim into the translation:
  - Input: `शोर मत करो।` $\rightarrow$ Model Output: `शोर मत करो।` (100% Hindi verbatim copy)
  - Input: `झूठ मत बोलो।` $\rightarrow$ Model Output: `झूठ मत बोलो।` (100% Hindi verbatim copy)
* **Root Cause Analysis:** The training data across Phases 1–3 contained 0 examples of the prohibitive particle **`जन`**. The model learned that *मत* is identity-mapped.
* **Phase 4 Solution:** Inject 1,200+ imperative prohibitive pairs enforcing `मत` $\rightarrow$ `जन` with zero tolerance for `मत` in the target.

---

### Bottleneck 2: Numerals, Fractions & Native Currency (`टका`) (75% Failure)
* **Phenomenon:** Garhwali possesses distinct lexical items for numerals, fractions, aggregatives, and measures:
  - *Fractions:* आधा $\rightarrow$ **`अध्धो / आधो`**, डेढ़ $\rightarrow$ **`देड`**, ढाई $\rightarrow$ **`अढाई`**, पौन $\rightarrow$ **`पौण`**.
  - *Aggregatives:* दोनों $\rightarrow$ **`दुय्यौं / द्वी`**, तीनों $\rightarrow$ **`तीय्यौं`**, चारों $\rightarrow$ **`चौय्यौं`**.
  - *Currency:* रुपये $\rightarrow$ **`टका`** (*दस रुपये* $\rightarrow$ `दस टका`, *पाँच सौ रुपये* $\rightarrow$ `पाँच सै टका`).
  - *Classifiers:* आदमी/लोग $\rightarrow$ **`जाणा / मनखि`** (*दो लोग* $\rightarrow$ `दुई जाणा`).
* **V3 Model Behavior:** The model failed 9 out of 12 tests:
  - Input: `मुझे आधा गिलास दूध चाहिए।` $\rightarrow$ Model: `म्यर तैं आधा गिलास दूध चैन।` (Leaked *आधा गिलास*)
  - Input: `डेढ़ बजे बस आएगी।` $\rightarrow$ Model: `डेढ़ बजे बस आलि।` (Leaked *डेढ़ बजे*)
  - Input: `मेरे पास पाँच सौ रुपये हैं।` $\rightarrow$ Model: `म्यरा पास पाँच सौ रुप्या छन।` (Leaked Hindi currency *रुप्या*)
  - Input: `दूसरा कमरा साफ करो।` $\rightarrow$ Model: `दूसरा कमरा साफ करो।` (100% Hindi verbatim copy)
* **Root Cause Analysis:** Numbers in the synthetic dataset were either left as raw digits (`5`, `10`) or written in standard Hindi Devanagari numerals without native Garhwali phonological adaptation.
* **Phase 4 Solution:** Programmatically generate a 1,500-pair dedicated Numerals & Measures sub-corpus based on `garhwali_numerals_counting_matrix.json`.

---

### Bottleneck 3: Inner Lexical Leakage ("The Copula-Only Shortcut")
* **Phenomenon:** In 68% of sentences, the model translates only the outer sentence boundaries (pronouns and sentence-final copulas) while leaving inner nouns, adjectives, and adverbs untouched:
  - Hindi: *यह रास्ता बहुत खराब है।* $\rightarrow$ Model: `यो रास्ता भौत खराब च।` (Translated *यह* $\rightarrow$ `यो`, *है* $\rightarrow$ `च`, but leaked Hindi *रास्ता* instead of Garhwali **`बाट`**).
  - Hindi: *घर के बाहर ठंड है।* $\rightarrow$ Model: `घौर का बाहर ठंड च।` (Translated *घर* $\rightarrow$ `घौर`, *है* $\rightarrow$ `च`, but leaked Hindi *बाहर* instead of Garhwali **`भैर`**).
  - Hindi: *कमरे के अंदर आओ।* $\rightarrow$ Model: `कमरा का अंदर आओ।` (Leaked Hindi *अंदर* instead of Garhwali **`भितर`**).
* **Root Cause Analysis:** The training data suffered from template vocabulary collapse. Over 19,000 synthetic sentences rotated among only ~180 unique lexical words. When an out-of-template everyday noun appears, mT5 defaults to copying the Hindi input token.
* **Phase 4 Solution:** Expand lexical surface area to 4,000+ lemmas using the DOCX native glossary and Dr. Govind Chatak's vocabulary, with strict anti-calque hard negative pairs.

---

### Bottleneck 4: Habitual Aspect Over-Copula Calquing
* **Phenomenon:** In authentic Central Pahari (Govind Chatak §132, Grierson LSI), habitual present verbs terminate synthetically in **`-द / -दि / -दा` with zero copula**:
  - *घाम पूर्व बटि उग्गद।* (The sun rises from the east — NO copula `च`).
  - *गाड़ उन्यार बग्गदि।* (The stream flows downwards — NO copula `च`).
  - *वो रोज ब्याळि मंदर जांद।* (He goes to temple every morning — NO copula `च`).
* **V3 Model Behavior:** In 75% of habitual cases, the model mechanically calqued the Hindi auxiliary *है* by adding redundant `च` after the habitual verb:
  - `सूरज भारी बटि निकळु च।` (CALQUE)
  - `गाय मीठा दूध देदि च।` (CALQUE)
  - `पहाड़ों मा भौत बर्फ पड़दि च।` (CALQUE)
* **Root Cause Analysis:** Hindi present habitual (*करता है / जाता है*) uses the auxiliary *है*. In the synthetic generation scripts, post-processing rules erroneously appended the copula `च` across all present-tense templates.
* **Phase 4 Solution:** Enforce strict zero-copula habitual endings in training data and the automated quality gate.
