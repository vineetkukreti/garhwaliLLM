<claude-mem-context>
# Memory Context

# [Garhwali MT model] recent context, 2026-09-05 5:20pm GMT+5:30

Legend: 🎯session 🔴bugfix 🟣feature 🔄refactor ✅change 🔵discovery ⚖️decision 🚨security_alert 🔐security_note
Format: ID TIME TYPE TITLE
Fetch details: get_observations([IDs]) | Search: mem-search skill

Stats: 50 obs (22,221t read) | 644,692t work | 97% savings

### Sep 5, 2026
5276 3:25a 🚨 Plaintext API keys exposed in .env — OpenAI and Sarvam credentials readable by session tooling
5277 " ⚖️ NLLB-200 superseded by google/madlad400-3b-mt as primary serious-model candidate
5278 " 🔵 Full project directory structure mapped — evaluation results and research artifacts already exist
5279 " 🔄 Project root cleaned — 7 files moved to new archive/ directory
5280 3:26a ✅ Archive/ root cleanup reverted — all files restored to project root
5281 3:28a 🔵 garhwali_llm.ipynb is git-tracked; its .bak counterpart is not
5282 3:29a 🔵 Archive revert confirmed — all 7 files back in Garhwali MT model root
5283 " 🔄 Root cleanup completed — 8 files archived including git-tracked garhwali_llm.ipynb
5284 " 🔵 garhwali_llm.ipynb referenced in 6 docs — explains why archive move keeps being reverted
5285 " 🔵 Session history reveals prior Kaggle and Garhwali MT data loading sessions
5286 3:31a ✅ colab_mt5_synthetic_experiment.ipynb staged deletion reversed — notebook restored from HEAD
5287 9:38a 🔵 Kaggle Notebook NameError: RUN_TUNING Undefined
5288 " 🔵 RUN_TUNING NameError Root Cause: Cell Execution Order in Kaggle
5289 9:39a 🔵 configs/mt5_v2_defensible.yaml Is Written by %%writefile in Cell 17, Not from Data Zip
5290 9:46a 🔵 Kaggle Dataset Structure Mismatch Causes Double-Nesting in Data Copy
S2425 Debug `cudaErrorNoKernelImageForDevice` crash during mT5 training on Kaggle — identified as P100 GPU incompatibility with current PyTorch wheels, added early smoke-test guard (Sep 5, 9:48 AM)
5291 9:57a 🔵 CUDA Kernel Compatibility Error on Kaggle GPU During mT5 Training
5292 " 🔵 Notebook Does Not Install PyTorch — Relies on Kaggle Pre-installed Version
S2427 User asked which cell to change for hyperparameter tuning — cell 31, set `RUN_TUNING = True` (Sep 5, 9:57 AM)
S2429 User asked if the new trained model is connected to the Garhwali MT app (Sep 5, 10:44 AM)
S2426 User asked how to enable hyperparameter tuning — answered: set `RUN_TUNING = True` in cell 31 (Sep 5, 10:44 AM)
5300 4:22p 🔵 New Trained Model NOT Connected — GARHWALI_MODEL_PATH Env Var Missing
5301 " 🔵 Trained v2 Model Weights Found in results/ Directory — Not Yet Wired to App
S2430 User reported model failing on out-of-domain data (place names like "Kotdwar") — diagnosed two failure classes and fixed the decoding duplication artifact (Sep 5, 4:23 PM)
5302 4:24p 🔵 App's Correct venv is ./.venv — Not the Broken Package Path in VIRTUAL_ENV
5303 " 🔵 Garhwali MT App Full Architecture — Speech UI, Sarvam TTS/ASR, Translation API
5304 4:25p 🟣 v2-Defensible-Tuned Model Successfully Connected and Serving on Port 8000
5305 4:26p 🟣 Live Translation Test Confirmed — Hindi→Garhwali Working End-to-End
5306 4:29p 🔵 Two Competing Uvicorn Processes — Root's backend.main vs Garhwali's app.main on Port 8000
5307 4:30p 🔵 Poor Translation Quality Traced to Synthetic-Only Training Data with Template Overfitting
5308 4:44p 🔵 Sarvam TTS Implementation in speech.py — Model and Speaker Are Configurable Parameters
5309 " 🔵 TTS Speaker Hardcoded in Frontend Template — Two Locations Need Changing for Voice Switch
5310 4:45p 🔵 Sarvam bulbul:v3 Has 37 Available Speakers — Full List Retrieved from API Docs
5311 " 🟣 Voice Picker Added to speak.html — All 37 Sarvam bulbul:v3 Speakers Now Selectable in UI
5312 4:48p 🔵 Model Halluccinates Proper Nouns — Out-of-Domain Named Entities Not Passed Through
5313 4:49p 🔵 Proper Noun Hallucination Traced — "Kotdwar" Preserved But Predicate Hallucinated as "अस्पताल"
5314 " 🔵 Four Distinct MT Failure Modes Identified from Kotdwar Proper Noun Tests
5315 4:50p 🔵 Systematic Hallucination Confirmed Across Multiple Garhwal Place Names — Not Kotdwar-Specific
5316 " 🔵 no_repeat_ngram_size=3 Eliminates AGRI_COMPOUND Duplication — Semantic Hallucinations Persist
5317 4:51p 🔴 AGRI_COMPOUND Duplication Fixed — no_repeat_ngram_size=3 and repetition_penalty=1.3 Added as Defaults to inference.py
5318 " 🔴 Anti-Duplication Fix Confirmed Live — AGRI_COMPOUND "अर" Repetition Eliminated in Production
S2431 User reported out-of-domain failures (place names like "Kotdwar") — diagnosed two failure classes, fixed decoding duplication, confirmed live (Sep 5, 4:51 PM)
S2432 OOV hallucination fix + live feedback loop — built POST /v1/feedback endpoint and 🚩 correction UI so bad translations are captured as training candidates (Sep 5, 4:52 PM)
5319 4:53p 🔵 Annotation Tool Architecture — Phone-First Native Speaker Data Collection System
5320 " 🔵 Annotation-to-Training Pipeline — Corpus Schema and Review Script Define Quality Gate
5321 " 🔵 Annotation Submit Pipeline Detail — Human Records Tagged provenance_type="human_translation" with Full Schema Compliance
5322 4:54p 🔵 app/main.py Being Extended — New Imports Signal Contribution/Feedback Endpoint Under Construction
5323 4:55p 🔵 Live Feedback Loop End-to-End Verified — /v1/feedback POST Writes Schema-Valid Records to annotations.jsonl, Validation Passes
S2433 Grammar-based Hindi leakage detection added to Garhwali MT inference pipeline — grammar_flags() integrated into quality.py and UI (Sep 5, 4:56 PM)
5324 4:57p 🔵 10 Grammar Rule Violation Regexes — Machine-Checkable Hindi Leakage Detectors for Garhwali Inference Output
5325 " 🔵 grammar_rules_expanded_conservative.jsonl Contains Nuanced validator_policy — Several Raw violation_regex Rules Are Overly Strict and Would Cause False Positives
5327 4:58p 🔵 Dataset Quality Investigation Initiated — User Reports Model Failures on Out-of-Domain Input
S2434 Garhwali MT — corpus audit root cause diagnosis + gold dataset expansion plan (docs/16) (Sep 5, 5:01 PM)
5328 5:05p 🔵 Training Dataset Has Only 27 Templates With Zero Train/Val/Test Overlap — Root Cause of OOV Failure
5329 5:06p 🔵 Entire 19,982-Record Dataset Is 100% Unreviewed Synthetic — Zero Human-Verified Records
5330 5:08p 🔵 Two Existing Planning Documents Found — Grammar/Dictionary Plan (284 lines) and Model/Linguistic Dataset Plan (115 lines)
5331 " 🔵 docs/15_MODEL_AND_LINGUISTIC_DATASET_PLAN.md Contains Full Data Quality Fix Plan — 7-Step Route to Clean Data Already Written
5332 5:09p 🔵 scripts/ Directory Contains Full Data Pipeline — import_ai_seed_csv.py Marks AI Records do_not_train_until_human_corrected=True
5334 5:10p ✅ User Requested v2_major_correction_for_v3 Folder — Consolidation of Grammar Docs, Dataset, and Notebook
S2435 Create v2_major_correction_for_v3 folder consolidating docs/16, grammar files, V2 dataset, and notebooks (Sep 5, 5:17 PM)
**Investigated**: - Full data/ directory structure discovered via find commands
    - data/v2/ contains: garhwali_hindi_defensible_10k.csv, garhwali_hindi_defensible_10k_training.csv, garhwali_hindi_defensible_10k_sft_20k.csv, garhwali_hindi_defensible_10k_audit.xlsx, garhwali_hindi_defensible_10k_summary.json, README.md, feedback_v1/ (review_queue.csv, audit_report.json)
    - data/garhwali_linguistic_extraction_v1/ contains: grammar_rules_expanded_conservative.jsonl, lexicon_core_117.jsonl, morphology_paradigms.jsonl, dialect_variants.jsonl, sentence_pairs_reference_enriched.jsonl, controlled_generation_templates.jsonl, sensory_and_sound_lexicon.jsonl, lexical_relations_source_backed.jsonl, native_review_queue.jsonl, manifest.json, README.md; raw_supplied_sources/ (grammar_rules.jsonl, dictionary_entries.jsonl, sentence_pairs.jsonl); derived_diagnostic_v1/ (native_review_sheet.csv, audit_report.json, all_reference_candidates.jsonl, quarantine.jsonl, diagnostic_candidates.jsonl, validation_warnings.json, rule_slices/)
    - data/staging/ contains data/staging/v2_splits (the active training splits)
    - notebooks/ contains: mt5_v2_defensible_silver.ipynb and colab_mt5_synthetic_experiment.ipynb

**Learned**: - The V2 dataset lives in two separate locations: data/v2/ (the original CSVs and audit files) and data/staging/v2_splits/ (the JSONL splits used for training)
    - Two notebooks exist: mt5_v2_defensible_silver.ipynb (local training) and colab_mt5_synthetic_experiment.ipynb (Colab/cloud training)
    - The grammar/lexicon data lives entirely in data/garhwali_linguistic_extraction_v1/ with a clear raw_supplied_sources vs. derived structure

**Completed**: - docs/16_GOLD_DATASET_EXPANSION_PLAN.md written and confirmed (created twice — appears to be a write confirmation, not duplication)
    - v2_major_correction_for_v3/ folder created with four subdirectories: docs/, grammar_and_lexicon/, current_dataset_v2/, notebooks/
    - Directory structure confirmed created successfully (mkdir exit "made dirs")

**Next Steps**: - Copy files into the v2_major_correction_for_v3 subdirectories: docs/16 into docs/, grammar_rules_expanded_conservative.jsonl + lexicon files into grammar_and_lexicon/, data/v2 files + data/staging/v2_splits into current_dataset_v2/, both .ipynb files into notebooks/
    - Likely also copying docs/15 alongside docs/16 since it is the parent plan document


Access 645k tokens of past work via get_observations([IDs]) or mem-search skill.
</claude-mem-context>