# V3 Model Edge-Case Linguistic Stress Test Report
**Model Under Test:** `outputs/mt5-small-v3-gold-expansion/best` (Fine-tuned mT5-small, Phase 3 Gold Expansion)  
**Evaluation Date:** September 6, 2026  
**Test Suite:** 60 Granular Linguistic Edge-Case Sentence Pairs  
**Execution Environment:** Local REST Endpoint (`http://localhost:8000/v1/translate`)  
**Raw JSON Artifact:** `v4_preparation/stress_tests/v3_edge_case_stress_test.json`

---

## 1. Executive Summary

| Total Test Cases | Clean Pass | Partial Translation | Total Failure / Hindi Copy | Pass Rate | Clean + Partial Rate |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **60** | **29** | **21** | **10** | **48.33%** | **83.33%** |

### Category Performance Matrix

| Linguistic Category | Total Items | PASS | PARTIAL | FAIL | Pass Rate | Dominant Behavior / Bottleneck |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Proper Nouns & NER** | 10 | **10** | 0 | 0 | **100.0%** | **Flawless NER preservation.** Shrines, rivers, towns, and digital apps preserved without any hallucination. |
| **Ergative & Case Markers** | 10 | **8** | 2 | 0 | **80.0%** | **High grammatical competence.** Ergative `-न` (`मैन`, `तैन`, `हमन`, `उन`) and postpositions (`बटि`, `दगड़ि`) working accurately. |
| **Habitual Aspect & Verbs** | 8 | **2** | 6 | 0 | **25.0%** | **Copula over-generation.** Habitual verb root correct, but redundantly appends Hindi calqued copula `च` in 75% of cases. |
| **Inner Lexical Substitution** | 10 | **3** | 4 | 3 | **30.0%** | **Copula-Only Shortcut.** Boundary pronouns/copula translated, but core inner nouns (`बाट`, `भैर`, `भितर`) leak Hindi. |
| **Prohibition & Negation** | 10 | **3** | 4 | 3 | **30.0%** | **Complete prohibition blind spot.** Prohibitives with Hindi `मत` leak 100% into output; `जन` never predicted. Declarative `नि` passes. |
| **Numerals, Fractions & Currency** | 12 | **3** | 5 | 4 | **25.0%** | **Counting & Fraction Failure.** Fails on fractions (`अध्धो`, `देड`, `अढाई`), aggregatives (`दुय्यौं`, `तीय्यौं`), currency (`टका`), ordinals (`पैलो`, `दूजो`). |

---

## 2. Deep Dive by Linguistic Category

### 2.1 Proper Nouns & NER (10/10 PASS — 100%)
In Phase 2, the model notoriously hallucinated out-of-domain proper nouns (e.g. turning "Kotdwar" into "अस्पताल" or "दुकान"). In Phase 3, this has been **completely resolved**:
- `सुरेश रावत कल श्रीनगर से पौड़ी गया` $\rightarrow$ `सुरेश रावत भोल श्रीनगर बटि पौड़ी गे।` (PASS)
- `रमेश नौटियाल कोटद्वार में रहता है` $\rightarrow$ `रमेश नौटियाल कोटद्वार मा रौंद।` (PASS)
- `रुद्रप्रयाग में अलकनंदा और मंदाकिनी मिलती हैं` $\rightarrow$ `रुद्रप्रयाग मा अलकनंदा अर मंदाकिनी मिलदिन।` (PASS)
- `मोहन बिष्ट जोशीमठ में काम करता है` $\rightarrow$ `मोहन बिष्ट जोशीमठ मा काम करद।` (PASS)
- `भागीरथी नदी उत्तरकाशी से बहती है` $\rightarrow$ `भागीरथी नदी उत्तरकाशी बटि बगदि च।` (PASS)
- `मुझे व्हाट्सएप पर संदेश भेजो` $\rightarrow$ `म्यर तैं व्हाट्सएप पर संदेश भेजो।` (PASS)
- `मेरा खाता स्टेट बैंक में है` $\rightarrow$ `म्यो खातो स्टेट बैंक मा च।` (PASS)

*Linguistic Verdict:* NER pass-through regularization in Phase 3 succeeded completely. The model correctly identifies foreign and regional entities as untranslated semantic anchors.

---

### 2.2 Ergative & Case System (8/10 PASS — 80%)
Garhwali has an asymmetrical split-ergative alignment where past transitive subjects obligatorily take the suffix `-न`:
- `मैंने कल रात शेर देखा` $\rightarrow$ `मैन ब्याळ राति शेर देखि।` (PASS: `मैन`, `ब्याळ`, `राति`, `देखि`)
- `तूने मेरा छाता कहाँ रखा?` $\rightarrow$ `तैन म्यो छातो कख धरे?` (PASS: `तैन`, `म्यो`, `छातो`, `कख धरे`)
- `हमने पूरा काम कर दिया` $\rightarrow$ `हमन पुरो काम करी दे।` (PASS: `हमन`, `पुरो`, `करी दे`)
- `पेड़ से सेब गिरा` $\rightarrow$ `पेड़ बटि सेब गिर गे।` (PASS: ablative `बटि`)
- `यह मोहन का घर है` $\rightarrow$ `यो मोहन को घर च।` (PASS: genitive `मोहन को`)
- `मेरे साथ गाँव चलो` $\rightarrow$ `म्यर दगड़ि गांव चलो।` (PASS: comitative `दगड़ि`)

*Minor leak:* 
- `मुझको पानी पिलाओ` $\rightarrow$ `म्यर तैं पाणी प्यावा।` (Generated oblique `म्यर तैं` instead of concise dative `म्यतैं` or `मिकूं`).

---

### 2.3 Numerals, Fractions & Currency (3/12 PASS — 25% — CRITICAL BOTTLENECK)
The V3 model exhibits acute failure when numbers interact with counting classifiers, fractions, and native monetary units:
1. **Fractions are completely unlearned:**
   - Input: `मुझे आधा गिलास दूध चाहिए।`  
     Model: `म्यर तैं आधा गिलास दूध चैन।` (FAIL: leaked Hindi `आधा गिलास` instead of `अध्धो गिलास`)
   - Input: `डेढ़ बजे बस आएगी।`  
     Model: `डेढ़ बजे बस आलि।` (PARTIAL: leaked `डेढ़ बजे` instead of `देड बजे`)
   - Input: `ढाई किलो आलू दे दो।`  
     Model: `ढाई किलो आलू दे द्या।` (PARTIAL: leaked `ढाई` instead of `अढाई`)
2. **Aggregatives are replaced by Hindi copies:**
   - Input: `हम दोनों कल बाजार जाएंगे।`  
     Model: `हम दोनों भोल बाजार जाला।` (PARTIAL: leaked `हम दोनों` instead of `हाम दुय्यौं`)
   - Input: `वे तीनों भाई बहुत मेहनती हैं।`  
     Model: `वे तीनों भै भौत मेहनदीं छन।` (PARTIAL: leaked `तीनों` instead of `तीय्यौं`)
3. **Ordinals fail completely:**
   - Input: `यह उसका पहला बेटा है।`  
     Model: `यो उसका पहला बेटा च।` (FAIL: leaked `उसका पहला बेटा` instead of `वैको पैलो नौना`)
   - Input: `दूसरा कमरा साफ करो।`  
     Model: `दूसरा कमरा साफ करो।` (FAIL: 100% Hindi verbatim leak!)
4. **Currency & Classifiers:**
   - Input: `मेरे पास पाँच सौ रुपये हैं।`  
     Model: `म्यरा पास पाँच सौ रुप्या छन।` (PARTIAL: missed `टका`, kept Hindi `पाँच सौ रुप्या`)
   - Input: `वहाँ दस आदमी खड़े हैं।`  
     Model: `ब्वै दस आदमी खड़ा छन।` (FAIL: hallucinated `ब्वै` for `वहाँ`, missed classifier `जाणा`)

---

### 2.4 Prohibition & Negation (3/10 PASS — 30% — CRITICAL BOTTLENECK)
A massive functional divide was discovered between declarative negation (`नि`) and imperative prohibition (`जन`):
- **Declarative Negation (`नि`) WORKS:**
  - `वह कल स्कूल नहीं गया` $\rightarrow$ `वह भोल स्कूल नि गे।` (PASS)
  - `हमारे पास पैसे नहीं हैं` $\rightarrow$ `हमार पास पैसा नि छन।` (PASS)
  - `उसे भूख नहीं लगी है` $\rightarrow$ `उतैं भूख नि लगी च।` (PASS)
- **Imperative Prohibition (`जन` / `मत`) FAILS 100%:**
  - `शोर मत करो` $\rightarrow$ `शोर मत करो।` (FAIL: 100% Hindi verbatim copy)
  - `झूठ मत बोलो` $\rightarrow$ `झूठ मत बोलो।` (FAIL: 100% Hindi verbatim copy)
  - `उसे मत मारो` $\rightarrow$ `उसे मत मारो।` (FAIL: 100% Hindi verbatim copy)
  - `गंदा पानी मत पियो` $\rightarrow$ `गंदा पाणी मत पियो।` (FAIL: `मत पियो` leaked directly)
  - `वहाँ मत जाओ` $\rightarrow$ `वखत मत जाओ।` (FAIL: `मत जाओ` leaked directly)

*Root Cause:* The synthetic V2/V3 training set contained 0 examples of the prohibitive particle **`जन`**. The model learned that Hindi `मत` maps to self-identity.

---

### 2.5 Inner Lexical Substitution (3/10 PASS — 30%)
The model relies on a "Copula-Only Shortcut" where it translates only the outermost edges of a sentence:
- `यह रास्ता बहुत खराब है` $\rightarrow$ `यो रास्ता भौत खराब च।` (FAIL: leaked `रास्ता` instead of native `बाट`)
- `घर के बाहर ठंड है` $\rightarrow$ `घौर का बाहर ठंड च।` (FAIL: leaked `बाहर` instead of native `भैर`)
- `कमरे के अंदर आओ` $\rightarrow$ `कमरा का अंदर आओ।` (FAIL: leaked `अंदर आओ` instead of `भितर आवा`)
- `पिताजी जंगल से लकड़ी ला रहे हैं` $\rightarrow$ `पिताजी जंगल बटि लकड़ी लाणा छन।` (PARTIAL: leaked `पिताजी` instead of `बुबा`, `लकड़ी` instead of `लाकुड़`)

---

### 2.6 Habitual Aspect & Zero-Copula Redundancy (2/8 PASS, 6 Partial)
Authentic Garhwali encodes habitual aspect strictly within the synthetic verbal inflection (`-द / -दि / -दा`) with **zero copula**. The model, however, calques Hindi `है` onto the Garhwali habitual ending:
- `सूरज पूर्व से निकलता है` $\rightarrow$ `सूरज भारी बटि निकळु च।` (Appended `च`)
- `नदी नीचे की ओर बहती है` $\rightarrow$ `नदी नीचे की ओर बहदि च।` (Appended `च`)
- `वह रोज़ सुबह मंदिर जाता है` $\rightarrow$ `वह सबेर सुबह मंदिर जादु च।` (Appended `च`)
- `गाय मीठा दूध देती है` $\rightarrow$ `गाय मीठा दूध देदि च।` (Appended `च`)
- `पहाड़ों में बहुत बर्फ पड़ती है` $\rightarrow$ `पहाड़ों मा भौत बर्फ पड़दि च।` (Appended `च`)

*Ground Truth:* In authentic Garhwali (as documented in Govind Chatak §132 and Grierson LSI), the sentences must terminate cleanly without `च`:
- *घाम पूर्व बटि उग्गद।* (Zero copula)
- *गाड़ उन्यार बग्गदि।* (Zero copula)
- *वो रोज ब्याळि मंदर जांद।* (Zero copula)

---

## 3. Engineering Prescription for Phase 4

| Defect Class | Root Cause in V3 | Architectural & Data Fix in Phase 4 |
| :--- | :--- | :--- |
| **Prohibition Blind Spot (`मत` $\rightarrow$ `जन`)** | Zero negative imperative training templates | Inject 800 synthetic + gold pairs explicitly demonstrating `मत <verb>` $\rightarrow$ `जन <verb>` with hard negative mining. |
| **Numerals, Fractions & Currency** | Numbers left as digits or generic Hindi copies in training data | Inject the 1-100 numeral and fraction matrix (`v4_preparation/grammar_matrices/garhwali_numerals_counting_matrix.json`) into 1,200 specialized counting pairs (`अध्धो`, `देड`, `अढाई`, `दुय्यौं`, `टका`, `जाणा`). |
| **Inner Lexical Leakage (`बाट`, `भैर`, `भितर`)** | Template vocabulary diversity was under 200 words | Expand lexical surface area using the 634 verified DOCX dictionary pairs and Dr. Chatak's vocabulary. |
| **Habitual Copula Over-generation** | Hindi copula alignment bias | Add explicit penalty/loss mask or training pairs enforcing zero-copula habitual termination (`-द / -दि`). |
