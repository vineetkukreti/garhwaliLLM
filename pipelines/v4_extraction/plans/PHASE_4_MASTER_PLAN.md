# Phase 4 Master Plan: Production-Grade Hindi ↔ Garhwali Neural MT
**Author:** AI/ML Engineering & Central Pahari Computational Linguistics Team  
**Workspace Hub:** `v4_preparation/`  
**Target Milestone:** Garhwali MT v4 Production Release  
**Baseline Model:** `outputs/mt5-small-v3-gold-expansion/best` (V3 fine-tuned mT5)

---

## 1. Executive Summary & Problem Diagnosis

The Phase 3 model achieved critical milestones:
1. **Named Entity Recognition (NER) Hallucinations were 100% eradicated:** Places like *Kotdwar, Srinagar, Joshimath* and modern apps like *WhatsApp, State Bank* are now faithfully preserved rather than morphing into random nouns.
2. **Core Case Marking & Ergatives achieved 80% accuracy:** Garhwali ergative markers (`मैन`, `तैन`, `हमन`, `उन`) and key postpositions (`बटि`, `दगड़ि`, `मा`) are accurately deployed.

However, comprehensive stress testing (100 conversational items + 60 granular edge cases) uncovered **four systemic bottlenecks** preventing production deployment:

| Bottleneck | Observed Failure in V3 | Root Cause | Phase 4 Solution |
| :--- | :--- | :--- | :--- |
| **1. Complete Prohibitive Blind Spot** | 100% failure on Hindi `मत <verb>` (e.g. `शोर मत करो` $\rightarrow$ leaked Hindi `शोर मत करो`) | Zero instances of Garhwali prohibitive particle **`जन`** in the synthetic dataset | Programmatically inject 1,000+ imperative pairs pairing `मत` $\rightarrow$ `जन` with hard token weighting |
| **2. Numeral, Fraction & Currency Failure** | Failed 75% of counting tests: fractions (`अध्धो`, `देड`, `अढाई`), currency (`टका`), aggregatives (`दुय्यौं`, `तीय्यौं`), ordinals (`पैलो`, `दूजो`) leaked Hindi | Numbers were left as digits or generic Hindi copies in Phase 2/3 datasets | Generate a 1,500-pair Dedicated Numerals & Measures Corpus using `garhwali_numerals_counting_matrix.json` |
| **3. Inner Lexical Leakage ("Copula Shortcut")** | 68% of sentences exhibited inner Hindi copies (`रास्ता` $\rightarrow$ `रास्ता`, `बाहर` $\rightarrow$ `बाहर`, `अंदर` $\rightarrow$ `अंदर`) | Template generator relied on a tiny 200-word vocabulary dictionary | Inject the 634 verified native words from Scribd DOCX and Dr. Govind Chatak's lexicon |
| **4. Habitual Copula Over-generation** | Habitual verbs ended in redundant `च` (`सूरज बटि निकळु च`, `गाय देदि च`) | Model calqued Hindi copula `है` onto Garhwali habitual verbs | Enforce zero-copula termination (`-द / -दि / -दा`) in all habitual training pairs |

---

## 2. Phase 4 Target Metrics

| Metric | Phase 3 Baseline (Current) | Phase 4 Target | Verification Method |
| :--- | :---: | :---: | :--- |
| **chrF++ Score** | 23.80 | **> 36.00** | SacreBLEU on hold-out native gold test set |
| **BLEU Score** | 3.588 | **> 12.50** | SacreBLEU on hold-out native gold test set |
| **Edge-Case Pass Rate** | 48.33% | **> 90.00%** | Automated 60-item stress runner (`run_edge_case_stress_test.py`) |
| **Prohibition Accuracy (`जन`)** | 0.00% | **> 98.00%** | Regex test: `\bजन\b` present, `\bमत\b` absent |
| **Counting & Fraction Accuracy** | 25.00% | **> 92.00%** | Evaluation against `garhwali_numerals_counting_matrix.json` |
| **Inner Hindi Lexical Leakage** | ~68% of sentences | **< 8.00%** | Automated leakage detector in `quality.py` |

---

## 3. Four-Pillar Data Architecture (Target: 18,000–20,000 Gold/Silver Pairs)

```
                       ┌──────────────────────────────────────────────┐
                       │           V4 GOLD/SILVER CORPUS              │
                       │             (18,000 - 20,000)                │
                       └──────────────────────┬───────────────────────┘
                                              │
        ┌───────────────────┬─────────────────┴─────────────────┬───────────────────┐
        ▼                   ▼                                   ▼                   ▼
┌───────────────┐   ┌───────────────┐                   ┌───────────────┐   ┌───────────────┐
│   Pillar 1    │   │   Pillar 2    │                   │   Pillar 3    │   │   Pillar 4    │
│  Authentic    │   │   Grammar     │                   │ Conversational│   │ Anti-Calque   │
│  Literature   │   │   Matrices    │                   │  Life Domains │   │ Hard Negatives│
│ (2,500 pairs) │   │ (3,500 pairs) │                   │ (6,000 pairs) │   │ (8,000 pairs) │
└───────────────┘   └───────────────┘                   └───────────────┘   └───────────────┘
```

### Pillar 1: Authentic Literature & Scholarly Lexicons (2,500 pairs)
- **Dr. Govind Chatak (1959):** Linguistic extraction from `v4_preparation/linguistic_source_books/govind_chatak_gadwali_bhasha.txt`.
- **Dr. Anoop Chandola (University of Chicago):** Syntax tree rules and sentence pairs from Scribd dissertation.
- **Sir George A. Grierson (LSI Vol. IX Pt. IV):** Parallel parables across Srinagari, Rathi, Salani, Badhani, and Tehri.
- **DOCX Native Lexicon:** 634 verified native lemmas expanded into contextual sentence frames.

### Pillar 2: Programmatic Grammar Matrices (3,500 pairs)
- **Numerals & Fractions:** 1 to 100 cardinals, fractions (`अध्धो`, `पौण`, `सवा`, `देड`, `अढाई`), ordinals (`पैलो`, `दूजो`), aggregatives (`दुय्यौं`, `तीय्यौं`), currency (`टका`), and classifiers (`जाणा`, `मणा`).
- **Prohibitives & Negation:** Imperative pairs converting Hindi `मत` $\rightarrow$ Garhwali `जन` across all verb roots.
- **Pronominal Ergative Paradigms:** Systematic coverage of `मैन`, `तैन`, `व्वैन`, `हमन`, `तुमन`, `उन` across transitive past constructions.
- **Habitual Zero-Copula:** Verbs terminating strictly in `-द / -दि / -दा`.

### Pillar 3: Conversational Daily Life Domains (6,000 pairs)
Synthesizing dialogue pairs across 10 authentic Himalayan contexts:
1. Agriculture, terraced farming (*डोखरा, सेरा, मण्डुवा, झंगोरा*)
2. Animal husbandry & pastoralism (*बाखरि, गौ, भैंस, खर्क*)
3. Kitchen, food & foraging (*भात, दाल, काफली, च्यूं, पाणी*)
4. Weather & monsoon in the hills (*बरखा, त्वाण, हिंउ, घाम, स्याल*)
5. Mountain topography & trails (*उकाल, उन्यार, बाट, गाड़, धार*)
6. Village health, medical & emergencies (*बिमारी, अस्पताल, जड़ी-बूटी*)
7. Market trade & purchases (*बजार, टका, तोल, सेर, पाव*)
8. Kinship & family gatherings (*बौजी, बुबा, भुलि, भै, स्याणि, ब्वारी*)
9. Travel, transport & migration (*बस अड्डा, मोटर, परदेश, ग्वैठ*)
10. Shrines, festivals & folk customs (*बद्रीनाथ, केदारनाथ, जात्रा, पांडव नृत्य*)

### Pillar 4: Hard Negative Mining & Anti-Calque Augmentation (8,000 pairs)
Targeting the specific high-frequency Hindi words that the model is prone to leak:
- `रास्ता` $\rightarrow$ `बाट`
- `बाहर` $\rightarrow$ `भैर`
- `अंदर` $\rightarrow$ `भितर`
- `यहाँ` $\rightarrow$ `यख`
- `वहाँ` $\rightarrow$ `वख`
- `कहाँ` $\rightarrow$ `कख`
- `कल (yesterday)` $\rightarrow$ `ब्याळ`
- `कल (tomorrow)` $\rightarrow$ `भोल`
- `लड़का` $\rightarrow$ `नौन्याळ / नौना`
- `लड़की` $\rightarrow$ `नौनी`
- `रुपये` $\rightarrow$ `टका`
- `मत जाओ` $\rightarrow$ `जन जा / जन जावा`

---

## 4. Modeling & Training Strategy

### Option A: Enhanced mT5-Small (Fast, Stable, Lightweight)
- Continue fine-tuning from `outputs/mt5-small-v3-gold-expansion/best` (warm start) or train from `google/mt5-small` with the balanced V4 corpus.
- Hyperparameters:
  - Batch Size: 16 (effective batch size 32 with gradient accumulation 2)
  - Learning Rate: `3e-4` with cosine schedule and 500 warmup steps
  - Weight Decay: 0.01
  - Epochs: 8–10 (early stopping on validation chrF)
  - Label Smoothing: 0.1 (prevents overconfidence on synthetic templates)

### Option B: Scaled Foundation Model (NLLB-200 / MADLAD-400)
- Transfer learning with `facebook/nllb-200-distilled-600M` or `google/madlad400-3b-mt`.
- Leverages broader Indo-Aryan syntactic priors (Hindi, Nepali, Maithili) for smoother out-of-domain generalization.

---

## 5. Scribd Download Action Checklist for User

Using your Scribd Premium subscription (`https://www.scribd.com/home`), please search and download:
1. **[Garhwali Syntax Analysis Dissertation](https://www.scribd.com/search?query=Garhwali+Syntax+Analysis+Dissertation)** (Dr. Anoop Chandra Chandola, University of Chicago, 110 pages)
2. **[Common Garhwali Phrases and Translations](https://www.scribd.com/search?query=Common+Garhwali+Phrases+and+Translations)** (Phrasebook)
3. **[Dictionary of English-Garhwali-Hindi](https://www.scribd.com/search?query=Dictionary+of+English-Garhwali-Hindi)**
4. Save any downloaded PDFs/DOCX to:
   `/home/vineet/Downloads/garhwali-wor_meaning/`

---

## 6. Execution Timeline & Next Steps

```mermaid
gantt
    title Phase 4 Implementation Timeline
    dateFormat  YYYY-MM-DD
    section Data Synthesis
    Ingest Scribd & Chatak Lexicons        :active, 2026-09-06, 2d
    Generate Grammar & Numeral Matrices    :2026-09-07, 2d
    Build Anti-Calque Hard Negative Pairs  :2026-09-08, 3d
    section Quality Gate & Staging
    Linguistic Validation & NFC Check     :2026-09-10, 1d
    Prepare v4 Train/Val/Test Splits      :2026-09-11, 1d
    section Model Training & Eval
    Kaggle/Colab Training Execution       :2026-09-12, 2d
    Run 100-Stress & 60-Edge Suites       :2026-09-14, 1d
    section Serving Deployment
    Deploy to Web App & Voice UI          :2026-09-15, 1d
```
