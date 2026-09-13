# Garhwali MT Documentation

Welcome to the comprehensive documentation index for the **Garhwali (`gbm`) ↔ Hindi (`hi`) Neural Machine Translation** project.

---

## 1. System Foundations & Architecture

* **[System Architecture](architecture.md)**: Component boundary definitions, contracts, module responsibilities, and path resolution rules.
* **[Data Versioning & Promotion](data_versioning.md)**: Dataset lifecycle policies, quality tiers (`experimental`, `silver`, `gold`), and promotion requirements.
* **[Experiment Workflow](experiments.md)**: Experiment configuration, training protocols, run manifests, and metrics tracking.

---

## 2. Foundational Specifications (`docs/specifications/`)

* **[00 · Master Roadmap](specifications/00_MASTER_ROADMAP.md)**: Project vision, milestone ladder, and architectural constraints.
* **[01 · Data Sources & Rights](specifications/01_DATA_SOURCES_AND_RIGHTS.md)**: External source inventory, licenses, consent protocols, and copyright compliance.
* **[02 · Corpus Specification](specifications/02_CORPUS_SPECIFICATION.md)**: Canonical schema definition, field semantics, normalization contracts, and quality status rules.
* **[17 · Garhwali Linguistic Expert Guide](specifications/17_GARHWALI_LINGUISTIC_EXPERT_GUIDE.md)**: Comprehensive grammar rules, morpho-syntax, ergative case markers, and Srinagariya dialect conventions.
* **[Data Sources Register](specifications/SOURCES.md)**: Detailed source-by-source bibliography and data rights.
* **[UI Design Specification](specifications/UI_DESIGN_SPEC.md)**: Web interface UX specification and design systems.

---

## 3. Operational Guides & Runbooks (`docs/guides/`)

* **[03 · Annotation Handbook](guides/03_ANNOTATION_HANDBOOK.md)**: Native-speaker field guide for bidirectional translation collection.
* **[04 · Benchmark & Evaluation](guides/04_BENCHMARK_AND_EVALUATION.md)**: Held-out benchmarks, IndicGenBench FLORES-IN protocol, chrF++, and BLEU evaluation metrics.
* **[05 · Model Training Guide](guides/05_MODEL_TRAINING_GUIDE.md)**: Sequence-to-sequence fine-tuning on mT5, ByT5, and NLLB with hardware-specific optimizations.
* **[06 · Colab & Kaggle Runbook](guides/06_COLAB_KAGGLE_RUNBOOK.md)**: Hosted cloud execution runbook for free T4 GPUs.
* **[07 · Inference API & Product](guides/07_INFERENCE_API_AND_PRODUCT.md)**: Serving guidelines, batch prediction, and live service configuration.
* **[08 · Audio & YouTube Ingestion (Phase 2)](guides/08_AUDIO_YOUTUBE_PHASE2.md)**: Voice extraction, ASR transcription, and speech-translation alignment.
* **[09 · Release & Research Plan](guides/09_RELEASE_AND_RESEARCH_PLAN.md)**: Publication strategy, dataset releases, and academic credentials.
* **[10 · Command Reference](guides/10_COMMAND_REFERENCE.md)**: Complete CLI manual for training, evaluation, translation, and data auditing.
* **[11 · Code Walkthrough](guides/11_CODE_WALKTHROUGH.md)**: Tour of core modules, utilities, and test suites.
* **[12 · Current Status](guides/12_CURRENT_STATUS.md)**: Project state, completed milestones, and historical progression.
* **[13 · Deployment & Cloud Operations](guides/13_DEPLOYMENT_AND_OPERATIONS.md)**: Azure Container Apps, local automated CI/CD hook, and repository hygiene.

---

## 4. Phase Milestone Plans (`docs/milestones/`)

### Phase 2: Defensible Silver
* **[13 · V2 Plan](milestones/v2/13_V2_PLAN.md)**: 10k defensible dataset plan and closed-vocabulary diagnostics.
* **[14 · Grammar & Dictionary Plan](milestones/v2/14_GRAMMAR_AND_DICTIONARY_PLAN.md)**: Linguistic rule extraction and morphological matrix mapping ([HTML version](milestones/v2/14_GRAMMAR_AND_DICTIONARY_PLAN.html)).
* **[15 · Model & Linguistic Dataset Plan](milestones/v2/15_MODEL_AND_LINGUISTIC_DATASET_PLAN.md)**: Data quality fixes and evaluation ladder.

### Phase 3: Gold Expansion
* **[16 · Gold Dataset Expansion Plan](milestones/v3/16_GOLD_DATASET_EXPANSION_PLAN.md)**: 5,000-pair structural matrix design across 14 domains.
* **[18 · V3 Linguistic Audit Report](milestones/v3/18_V3_LINGUISTIC_AUDIT_AND_CORRECTION_REPORT.md)**: 75-cell vocabulary verification and leakage purge.
* **[19 · V3 Processing Runbook](milestones/v3/19_V3_PROCESSING_RUNBOOK.md)**: Batch execution and candidate validation.
* **[20 · V3 Sentence Generation Handbook](milestones/v3/20_V3_SENTENCE_GENERATION_HANDBOOK.md)**: Worker prompts and sentence synthesis rules.

### Phase 4: Production Grounding
* **[21 · V4 Linguistic Foundations](milestones/v4/21_V4_LINGUISTIC_FOUNDATIONS_AND_LEARNINGS.md)**: Real-world corpus grounding and dialect harmonization.
* **[22 · V4 Multi-Level Data Architecture](milestones/v4/22_V4_MULTI_LEVEL_DATA_ARCHITECTURE.md)**: Layered data engineering hierarchy.
* **[23 · V4 Data Pipeline & Quality Gate](milestones/v4/23_V4_DATA_PIPELINE_AND_QUALITY_GATE.md)**: Automated 7-point quality gate specification.
* **[24 · V4 Source Extraction & Bibliography](milestones/v4/24_V4_SOURCE_EXTRACTION_AND_BIBLIOGRAPHY.md)**: Literature, archives, and OCR extraction.
* **[25 · V4 Breakthrough Resources](milestones/v4/25_V4_BREAKTHROUGH_RESOURCES_AND_INGESTION.md)**: Ingestion of PahariLI, Dhyani, and UOU CGL assets.
* **[26 · V4 Production Readiness Audit](milestones/v4/26_V4_PRODUCTION_READINESS_AUDIT.md)**: Pre-flight production readiness evaluation.

---

## 5. Publications, Governance & Research

* **[Technical Handbook](technical_handbook/)**: Complete 50+ page engineering manual (`GARHWALI_MT_TECHNICAL_HANDBOOK.pdf`, `.tex`, `.html`).
* **[Research Governance](research/)**: Human evaluation templates, permission requests, and experiment ledgers.
* **[Internal Engineering](internal/)**: Refactoring guide and architectural design notes.
* **[Archive](archive/)**: Historical notes and superseded planning documents.
