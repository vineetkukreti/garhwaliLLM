<claude-mem-context>
# Memory Context

# [Garhwali_MT_Project_Package_2026-08-30] recent context, 2026-08-31 1:11am GMT+5:30

Legend: 🎯session 🔴bugfix 🟣feature 🔄refactor ✅change 🔵discovery ⚖️decision 🚨security_alert 🔐security_note
Format: ID TIME TYPE TITLE
Fetch details: get_observations([IDs]) | Search: mem-search skill

Stats: 50 obs (17,814t read) | 836,736t work | 98% savings

### Aug 30, 2026
S2312 Garhwali MT: NLLB-600M OOM persists after bfloat16 fix — now trying parameter freezing to reduce gradient memory (Aug 30, 2:42 PM)
S2310 Session opened with a greeting — no substantive work requested yet (Aug 30, 2:42 PM)
S2311 Session greeting only — user said "hi", no task requested yet (Aug 30, 2:42 PM)
S2313 Garhwali MT: All systems green — annotation server verified live on LAN, 42/42 tests passing, training pipeline complete (Aug 30, 7:45 PM)
S2314 Garhwali MT: Full pipeline complete — all three training configs corrected to bf16+Adafactor, both smoke tests PASS, 42/42 tests, annotation server live (Aug 30, 7:48 PM)
S2315 Import new dataset: garhwali_hindi_3000_dataset (1).csv — adding a 3000-row AI-generated corpus on top of the completed DOCX glossary + seed CSV pipeline (Aug 30, 7:58 PM)
4894 11:50p 🟣 Synthetic Hi→Garhwali Corpus Generated (40 Sentences)
4895 " 🟣 Experimental Hi-GBM Corpus Assembled (44 Records) with Train/Val/Test Splits
4896 " 🟣 MT5-Small Synthetic Experiment Config Created
4897 " 🟣 MT5-Small First Training Run Completed on CPU
### Aug 31, 2026
4901 12:09a 🔵 Data Status Assessment: 44 Total Records — Well Below Viable Training Threshold
4899 12:11a 🔵 First Inference Test Returns <extra_id_0> Sentinel — Model Not Yet Functional
4900 " 🔵 Translator Class Architecture in garhwali_mt/inference.py
4902 12:40a 🔵 Gold Corpus Is Empty — 0 Reviewed Pairs, M1 Milestone Needs 2000
4903 " 🔵 Benchmark Dataset: 8336 Lines Across IndicGenBench + Challenge Pool — Evaluation-Only
4904 " 🔵 Source Registry Documents 6 Potential Data Sources — Most Quarantined
4905 " 🔵 Annotation Prompt Pool: 40 Bilingual Prompts Across 10 Domains Ready for Annotators
4906 12:44a 🔵 Three HuggingFace Garhwali Resources Identified for Evaluation
4907 " 🔵 hikinegi/Garhwali-Dataset Is Tiny: <1K Records, Single train.jsonl, ~2MB
4908 " 🔵 hikinegi/Garhwali-Dataset: English→Romanized Garhwali, ~50 Pairs, No Devanagari
4909 " 🔵 srivassid/whisper-small-garhwali: Apache-2.0 ASR Model, Trained on ARTPARK-IISc/Vaani
4910 " 🔵 akritidhasmana Wav2Vec2-BERT Garhwali ASR: No License, Minimal Documentation
4911 12:45a 🟣 import_hikinegi_garhwali_dataset.py — 53 Quarantined en-gbm Candidates Imported
4912 " 🔵 Corpus Validator Correctly Flags All 53 hikinegi Records as low_devanagari_fraction
4913 " ✅ source_registry.csv Updated with 3 New HuggingFace Garhwali Sources
4914 " 🔴 docs/SOURCES.md Patch Failed — Line Mismatch in apply_patch Context
4915 12:46a ✅ docs/SOURCES.md Successfully Updated with 3 New HuggingFace Entries
4918 " ⚖️ AI-Generated garhwali_hindi_seed_dataset.csv Approved for Current Use
4916 12:48a 🔴 hikinegi_en_gbm_candidates.jsonl: Validation Passes, All 53 Records Romanized
4917 " 🔴 Full Test Suite Green: 45 Passed, 1 Non-Blocking Deprecation Warning
4919 12:51a 🔵 garhwali_hindi_seed_dataset.csv: 183 Devanagari hi-gbm Pairs, Rich Metadata Schema
4920 " 🟣 scripts/import_ai_seed_csv.py: Importer for AI-Generated Garhwali-Hindi Seed CSV
4921 " 🔴 Validation Fails: 2 Duplicate Pairs Where Hindi=Garhwali Text Causes Bidirectional Hash Collision
4922 " 🔵 Staging Corpus Now at 463 Total Records Across 4 Files
4923 12:52a 🔴 import_ai_seed_csv.py: Identical-Text Guard Fixes Duplicate Hash Collision
4924 " 🔵 AI Seed Corpus: 26 Domains, Strong Coverage of Health, Agriculture, Daily Life
4925 " 🟣 scripts/build_experimental_corpus.py: Reproducible Experimental Corpus Merger
4926 " ✅ Experimental Splits Rebuilt: 328 Train / 44 Val / 36 Test (was 36/5/3)
4927 12:53a 🟣 tests/test_import_ai_seed_csv.py: 3 Unit Tests for AI Seed Importer, All Passing
4929 " 🔵 New Potential Corpus Source: Hindi-Garhwali Translation DOCX File
4928 " ✅ Full Test Suite: 48 Passed (up from 45) After AI Seed Import Session
4930 12:58a 🔵 DOCX File Is Valid Word 2007+; python-docx Not Installed, lxml Available
4931 " 🔵 DOCX Is a 702-Row Garhwali-Hindi Glossary Table, Not Sentence-Level Parallel Corpus
4932 " 🔵 DOCX Glossary: 523 Clean Devanagari Pairs, 37 Romanized, 6 Mixed-Script Out of 566 Usable Rows
4934 " 🟣 DOCX Glossary Pipeline Complete: 510 Validated gbm-hi Lexical Candidates + --include-lexicon Flag
4935 " 🟣 configs/mt5_lexicon_experiment.yaml + 2 New Tests for DOCX Glossary Importer
4933 12:59a ✅ DOCX Glossary Copied into Project Raw Data Directory
4937 1:03a 🔴 With-lexicon corpus direction imbalance: gbm-hi=691 vs hi-gbm=227 (3:1)
4939 1:06a 🟣 New dataset introduced: garhwali_hindi_3000_dataset (1).csv — ~16x larger than seed CSV
S2316 Inspect and characterize garhwali_hindi_3000_dataset (1).csv before importing into the corpus pipeline (Aug 31, 1:07 AM)
4940 1:07a 🔄 import_ai_seed_csv.py refactored to generic multi-CSV importer with CLI parameters and in-script dedup
4941 " 🟣 garhwali_hindi_3000_dataset.csv imported: 4900 records → data/staging/ai_3000_hi_gbm_candidates.jsonl
4942 1:08a 🟣 ai_3000_hi_gbm_candidates.jsonl validates clean: 4900 records, 0 warnings — perfectly balanced directions
4943 " 🟣 Experimental corpus rebuilt: base 408→5286 records, with-lexicon 918→5796 records after 3000-dataset ingestion
4944 " 🔴 Final corpus state: 5286 base (4242/510/534), 5796 with-lexicon (4650/557/589) — near-perfect direction balance
4945 " 🔴 test_import_ai_seed_csv.py broke after make_record() refactor — fixed by passing new required kwargs
4946 1:09a 🔴 Full pytest suite restored to 50 passed after test_import_ai_seed_csv.py fix

Access 837k tokens of past work via get_observations([IDs]) or mem-search skill.
</claude-mem-context>