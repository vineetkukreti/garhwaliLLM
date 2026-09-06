# Data Pipelines & Generation Workflows

This directory contains specialized dataset generation, OCR extraction, text alignment, and candidate building pipelines for the Garhwali MT project.

## Subdirectories

### 1. `v3_generation/`
Contains the 75-cell vocabulary expansion and grammar-grounded sentence generation pipeline.
- `plans/V3_DATASET_PLAN.json`: Complete 5,000-pair structural matrix and batch allocations.
- `plans/build_v3_plan.py`: Automated plan generator enforcing length tiers, domains, and TTR thresholds.
- `scripts/build_b01.py` ... `build_b34.py`: Deterministic batch synthesis scripts for batches 1 through 34.
- `scripts/validate_v3_batches.py`: Grammar leakage, length ratio, and vocabulary coverage validator.

### 2. `v4_extraction/`
Contains multi-source extraction, OCR transcription, font decoding, and alignment pipelines for the v4 production corpus.
- `scripts/align_paharili_hindi.py`: Lexicon-guided alignment for PahariLI sentences.
- `scripts/extract_uou_cgl_content.py`: Vocabulary and idiom extraction from Uttarakhand Open University CGL-103/104 course materials.
- `scripts/transcribe_benjwal_lexicon.py`: OCR parsing and Devanagari transcription of Benjwal Srinagariya dictionary scans.
- `scripts/kruti_dev_converter.py`: Legacy legacy font to Unicode Devanagari converter.
- `scripts/multi_agent_corpus_audit.py`: 7-point audit gate suite for automated quality verification.
- `scripts/build_v4_1_golden_corpus.py`: Adjudication and quarantine pipeline creating the final Golden corpus.
