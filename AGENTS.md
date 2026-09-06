<claude-mem-context>
# Memory Context

# [Garhwali MT model] recent context, 2026-09-06 4:24pm GMT+5:30

Legend: 🎯session 🔴bugfix 🟣feature 🔄refactor ✅change 🔵discovery ⚖️decision 🚨security_alert 🔐security_note
Format: ID TIME TYPE TITLE
Fetch details: get_observations([IDs]) | Search: mem-search skill

Stats: 50 obs (25,562t read) | 1,131,682t work | 98% savings

### Sep 5, 2026
5311 4:45p 🟣 Voice Picker Added to speak.html — All 37 Sarvam bulbul:v3 Speakers Now Selectable in UI
5312 4:48p 🔵 Model Halluccinates Proper Nouns — Out-of-Domain Named Entities Not Passed Through
5313 4:49p 🔵 Proper Noun Hallucination Traced — "Kotdwar" Preserved But Predicate Hallucinated as "अस्पताल"
5314 " 🔵 Four Distinct MT Failure Modes Identified from Kotdwar Proper Noun Tests
5315 4:50p 🔵 Systematic Hallucination Confirmed Across Multiple Garhwal Place Names — Not Kotdwar-Specific
5316 " 🔵 no_repeat_ngram_size=3 Eliminates AGRI_COMPOUND Duplication — Semantic Hallucinations Persist
5317 4:51p 🔴 AGRI_COMPOUND Duplication Fixed — no_repeat_ngram_size=3 and repetition_penalty=1.3 Added as Defaults to inference.py
5318 " 🔴 Anti-Duplication Fix Confirmed Live — AGRI_COMPOUND "अर" Repetition Eliminated in Production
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
S2435 Create v2_major_correction_for_v3 folder consolidating docs/16, grammar files, V2 dataset, and notebooks (Sep 5, 5:12 PM)
S2436 Garhwali MT v3 Dataset Plan — generate a full PLAN_SCHEMA-compliant JSON plan for 5,000 Hindi→Garhwali training pairs using the v2_major_correction_for_v3 bundle as the linguistic foundation (Sep 5, 5:17 PM)
5335 11:47p ⚖️ Garhwali MT v3 Planning Session Initiated
5336 " 🔵 v2_major_correction_for_v3 Bundle Structure Mapped
5337 " 🔵 Full Garhwali Grammar Rule Inventory Confirmed in v2 Bundle
5338 11:48p 🔵 V2 Corpus Root Cause: 136-Word Closed Vocabulary with Template-Only Generation
5339 " 🔵 Lexicon Master Composition: Heavily Noun/Traditional-Life Skewed
5340 11:52p 🟣 V3_DATASET_PLAN.json Generated (473KB, 5000 pairs, 75 cells, 34 batches)
5341 " 🟣 V3 Plan Integrity Verified and Worker Prompt Structure Confirmed
S2437 Create documentation for Garhwali MT v3 word generation — produce a human-readable handbook and paste-ready worker prompts from the V3_DATASET_PLAN.json (Sep 5, 11:53 PM)
5342 11:57p 🟣 34 Paste-Ready Worker Prompt Files Generated in plans/worker_prompts/
5343 " 🟣 V3 Sentence Generation Handbook Written (doc 20, 392 lines, 24KB)
S2438 Data quantity analysis for Garhwali MT — how much data is needed for confident results, answered with actual corpus metrics and diagnostic evaluation scores (Sep 5, 11:59 PM)
### Sep 6, 2026
5344 12:04a 🔵 V2 Corpus Splits and Evaluation Report Inventory Confirmed
5345 " 🔵 V2 Model Catastrophically Regressed from V1 on Out-of-Template Linguistic Diagnostic
5347 " 🟣 First V3 Generated Batches Present: B-01, B-02, B-03 (414 pairs) with Full Schema
S2439 PhD Pathway Assessment — Garhwali↔Hindi MT Project as Research Credential for PhD Admission (Sep 6, 12:04 AM)
5348 " 🟣 V3 Batch Validator Built and Run: 567 Rows Validated, Two Critical Issues Found
5346 12:05a 🔵 V2 Vocabulary Collapse Quantified: 136 Types, 27 Templates, TTR 0.00078
5349 3:38p ⚖️ Academic Trajectory: MTech (BITS WILP) → PhD via Garhwali MT Project
S2440 PhD Admission via Direct Supervisor Email — Mechanism, Limits, and Ranked Pathways Without Publications (Sep 6, 3:38 PM)
5350 3:46p 🔵 PhD Direct Admission via Supervisor Email — Mechanism and Realistic Limits
S2441 Parallel Remote PhD/MS During BITS WILP MTech — Feasibility, Blockers, and 2-Year Research Strategy (Sep 6, 3:47 PM)
5351 3:51p ⚖️ Parallel Remote PhD/MS Constraint Added to Academic Plan
5352 3:55p 🔵 BITS Pilani Alumni Status and WILP Enrollment as Publication Support Resources
S2442 Publication Cost, BITS WILP Funding, and Graphic Era Alumni Network as Research Resources for Garhwali MT Project (Sep 6, 3:55 PM)
5353 4:15p ⚖️ V4 Dataset Production Readiness Assessment Initiated with Model Selection Review
5354 4:16p 🔵 Garhwali MT V4 Dataset Structure and Quality Gate Audit Results
5355 " 🔵 V4 Lexical Diversity Analysis — 21K Types, 52% Hapax Rate, Strong Sentence Uniqueness
5356 " 🔵 V4 Source Inventory Reveals ChatGPT-Extracted Content and Multiple Copyright-Risk Sources
5357 4:17p 🔵 PahariLI License Confirmed Apache 2.0 — But 11% of GBM Sentences Are Biblical Text
5358 " 🔵 V4 Length Tier Distribution Deviates from Spec — Short Sentences Overshooting by 54%
5359 " 🔵 V4 Training Config Targets mT5-Small on RTX 4050 (6 GB VRAM) with chrF Metric
5360 4:18p 🔵 Full Defect Audit: V4 Corpus Has 20.4% Untranslated Hindi and 74 Test/Train Exact Overlaps
5361 " 🔵 V4 Source Provenance: ~25% of Corpus from AI-Generated Sources Explicitly Flagged "Do Not Train"
5362 " 🔵 V3 Baseline Performance and V4 Targeted Fixes Verified

Access 1132k tokens of past work via get_observations([IDs]) or mem-search skill.
</claude-mem-context>