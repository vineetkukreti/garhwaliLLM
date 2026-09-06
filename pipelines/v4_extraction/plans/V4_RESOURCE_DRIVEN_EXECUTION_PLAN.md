# Phase 4 Resource-Driven Master Execution Plan
**Project:** Production-Grade Hindi ↔ Garhwali Neural Machine Translation  
**Document Code:** `V4-PLAN-RESOURCE-01`  
**Hub:** `v4_preparation/`  
**Target Milestone:** Garhwali MT v4 Release (chrF > 36, BLEU > 12, Edge Pass > 90%)  
**Execution Date:** September 6, 2026

---

## 1. Executive Strategy: The Real-First Paradigm

In Phases 2 and 3, our dataset relied heavily on synthetic templates, resulting in out-of-domain brittle behavior ("The Copula-Only Shortcut", zero awareness of `जन`, and inner lexical leakage).

With the acquisition of:
1. **PahariLI:** 15,000 authentic human-authored Garhwali sentences from newspapers, literature, songs, and dialogues.
2. **Uttarakhand Open University (UOU):** 4 official CGL textbooks (`CGL-101` to `CGL-104`).
3. **Balkrishna D. Dhyani Quad-Lingual Lexicon:** Complete 4-page dictionary and dialogue bank.
4. **Scribd Topical Glossaries:** Crop, grain, calendar, and etymological lists.
5. **The 4 Grammar Matrices:** Machine-readable JSON specifications for counting, case marking, prohibitives (`जन`), and habitual zero-copula.

We execute a **5-stage operational roadmap** that combines human authenticity with programmatic precision.

---

## 2. The 5 Operational Stages & Progress Status

```mermaid
flowchart LR
    S1[Stage 1: Asset Ingestion] --> S2[Stage 2: Lexicon & Matrix Synthesis]
    S2 --> S3[Stage 3: Parallel Alignment & Back-Translation]
    S3 --> S4[Stage 4: Quality Gate & 22k Corpus Assembly]
    S4 --> S5[Stage 5: Kaggle Training & Benchmark Eval]
```

---

### Stage 1: Raw Asset Ingestion & Normalization (COMPLETED ✅)
* **PahariLI Corpus:** 15,000 sentences extracted, deduplicated, and NFC normalized to:  
  `v4_preparation/linguistic_source_books/paharili_clean_garhwali_sentences.jsonl`
* **Dhyani Quad-Lingual Corpus:** Scraped and parsed pages 1–4, extracting 109 gold parallel dialogue pairs to:  
  `v4_preparation/linguistic_source_books/dhyani_gold_parallel_sentences.jsonl` and `dhyani_colloquial_dialogues.jsonl`
* **Scribd Topical Glossaries:** Parsed Grains (Part 03) and Calendar/Days (Part 04) into:  
  `v4_preparation/linguistic_source_books/scribd_topical_vocab.jsonl`
* **Local Scholarly Texts:** 2,951 lines of Dr. Govind Chatak (1959) and 634 DOCX pairs verified.

---

### Stage 2: Matrix Permutation & Anti-Calque Generation (IN PROGRESS 🚀)
* **Objective:** Synthesize 4,500 targeted pairs to eliminate the 4 critical failure modes identified in the V3 benchmark.
* **First Batch Delivered (831 pairs):** Saved to `v4_preparation/grammar_matrices/matrix_synthetic_pairs.jsonl`
  - **440 Ergative `-न` Pairs:** `मैन`, `तैन`, `व्वैन`, `हमन`, `तुमन`, `उन` with transitive past verbs.
  - **173 Prohibitive `जन` Pairs:** Mandatory replacement of Hindi `मत <verb>` $\rightarrow$ `जन <verb>` (`शोर मत करो` $\rightarrow$ `हल्ला जन करा`).
  - **178 Numerals & Currency Pairs:** Enforces `रुपये` $\rightarrow$ `टका`, fractions (`अध्धो`, `देड`, `अढाई`), and classifiers (`जाणा`).
  - **40 Habitual Zero-Copula Pairs:** Eliminates redundant copula `च` after `-द / -दि`.
* **Expansion Target:** Scale to 4,500 pairs covering all 1–100 cardinals and 50+ verb roots.

---

### Stage 3: Parallel Alignment of 15,000 Human Garhwali Sentences
* **Objective:** Pair the 15,000 authentic Garhwali sentences from PahariLI with clean, natural Hindi source sentences.
* **Methodology:**
  1. High-precision rule-guided back-translation.
  2. Entity and alignment validation against the UOU and Dhyani bilingual dictionaries.
  3. Preservation of native Garhwali idioms (*पखाणा*) without distortion.

---

### Stage 4: Assembly of the 22,000 Master Corpus & Quality Gate
* **Corpus Sizing & Balance:**
  - **10,000 pairs (45%):** PahariLI human-authored sentences (natural everyday speech).
  - **3,000 pairs (14%):** Academic & University literature (UOU CGL-103/104, Chatak, Chandola).
  - **4,000 pairs (18%):** Lexical matrix synthetics (Dhyani Kosh, Scribd vocabularies, DOCX).
  - **5,000 pairs (23%):** Anti-calque hard negative pairs (`जन`, `टका`, `बाट`, `भैर`, `भितर`).
* **The 6 Quality Gates:**
  1. Prohibition check (`मत` in source $\rightarrow$ mandatory `जन` in target; `मत` banned in target).
  2. Ergative check (isolated `ने` banned; must use `-न`).
  3. Habitual copula check (no `च/छ` after `-द/-दि`).
  4. Currency check (`रुपये` $\rightarrow$ `टका`).
  5. Lexical leakage check (no unchanged Hindi nouns).
  6. Length ratio check ($0.85 \le R \le 1.20$).
* **Staged Partitioning:** 80% Train (~17,600) / 10% Val (~2,200) / 10% Hold-out Test (~2,200). Zero template leakage.

---

### Stage 5: Model Training, Evaluation & Deployment
* **Training Platform:** Kaggle Dual T4 / Single P100 or Colab GPU.
* **Model Checkpoint Strategy:**
  - **Track A (Fast):** Warm-start fine-tuning from `outputs/mt5-small-v3-gold-expansion/best`.
  - **Track B (Foundation):** Cold-start fine-tuning on `google/mt5-small` with cosine schedule and label smoothing (0.1).
* **Automated Evaluation Harness:**
  - Execute `v4_preparation/stress_tests/run_edge_case_stress_test.py` (60 items).
  - Execute `v4_preparation/stress_tests/REAL_WORLD_100_STRESS_TEST_REPORT.md` (100 items).
* **Production Deployment:** Update FastAPI serving weights, verify Sarvam TTS 1-click audio with 1s delay.

---

## 3. Actionable Checklist & Next Immediate Steps

| Task ID | Description | Status | Immediate Next Action |
| :--- | :--- | :---: | :--- |
| **ACT-01** | Ingest & clean PahariLI 15,000 sentences | **DONE ✅** | Ready for Hindi alignment |
| **ACT-02** | Scrape & parse Dhyani quad-lingual lexicon | **DONE ✅** | 109 parallel sentences saved |
| **ACT-03** | Parse Scribd Grains & Calendar glossaries | **DONE ✅** | 41 topical items saved |
| **ACT-04** | Build initial matrix synthesis generator | **DONE ✅** | 831 pairs generated |
| **ACT-05** | Scale matrix generator to 4,500 pairs | **READY ⏳** | Expand cardinals 1–100 and verb roots |
| **ACT-06** | Align 15,000 PahariLI sentences with Hindi | **READY ⏳** | Build high-precision alignment script |
| **ACT-07** | Run 6 Quality Gates on Master Pool | **QUEUED 📋** | Filter and quarantine outliers |
| **ACT-08** | Export final V4 Train/Val/Test splits | **QUEUED 📋** | Create `v4_splits/` JSONL files |
