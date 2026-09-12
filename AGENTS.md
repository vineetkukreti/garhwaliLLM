<claude-mem-context>
# Memory Context

# [Garhwali MT model] recent context, 2026-09-12 12:43am GMT+5:30

Legend: 🎯session 🔴bugfix 🟣feature 🔄refactor ✅change 🔵discovery ⚖️decision 🚨security_alert 🔐security_note
Format: ID TIME TYPE TITLE
Fetch details: get_observations([IDs]) | Search: mem-search skill

Stats: 50 obs (24,513t read) | 421,222t work | 94% savings

### Sep 6, 2026
S2440 PhD Admission via Direct Supervisor Email — Mechanism, Limits, and Ranked Pathways Without Publications (Sep 6, 3:38 PM)
S2441 Parallel Remote PhD/MS During BITS WILP MTech — Feasibility, Blockers, and 2-Year Research Strategy (Sep 6, 3:47 PM)
S2442 Publication Cost, BITS WILP Funding, and Graphic Era Alumni Network as Research Resources for Garhwali MT Project (Sep 6, 3:51 PM)
S2443 Senior AI/ML lead engineer audit of Garhwali MT v4 corpus and production readiness assessment — including model architecture recommendation (mT5 vs NLLB vs IndicTrans2), dataset quality evaluation, and full HTML documentation report (Sep 6, 3:55 PM)
S2444 Garhwali MT v4 Audit + Model Recommendation for Kaggle 2×T4 + Request for Comprehensive Technical Learning PDF (Sep 6, 4:26 PM)
S2445 Generate a clean folder and file tree for the Garhwali MT model project, excluding __pycache__ and other cache artifacts (Sep 6, 4:47 PM)
S2446 Garhwali MT codebase refactor — planning and execution of 7-phase structural cleanup using tiered model strategy (Opus plans, Sonnet executes) (Sep 6, 10:46 PM)
5407 11:15p ✅ 14G garhwali_mt_standalone Deleted; artifacts/ Shrunk from 23G to 8.9G
5408 " ✅ Phase 2 Structural Moves Delegated to claude-sonnet-5 Subagent (async ab7672a057be418ca)
S2447 Full codebase refactor of Garhwali MT model project to conform with REPO_RULES.md — Phase 2 committed, Phase 3 now running (Sep 6, 11:15 PM)
5409 11:16p 🔵 All 9 Symlink Targets Mapped; app/templates Confirmed Identical; git Status Only 2 Dirty Files
5410 " ✅ Phase 2 Task 2: app/annotate.py Template Path Updated from app/templates/ to app/ui/templates/
5411 " 🔵 app/templates/ Files Are git-Tracked; Must Use git rm Before rmdir
5412 11:17p 🔵 10 Config Files and 1 Script Use outputs/ Symlink Path — Must Update Before Symlink Deletion
5413 " ✅ Phase 2 Task 3 (outputs symlink): Symlink Deleted, 10 Configs Updated to artifacts/outputs/
5414 " 🔵 Symlink data/garhwali_linguistic_extraction_v1 Is git-Tracked; 3 Scripts Reference Its Path
5415 11:18p ✅ data/garhwali_linguistic_extraction_v1 Symlink Replaced With Real Dir; data/archive Removed
5416 " 🔵 Complete Map of staging Symlink and data/vN Path References Requiring Update in Task 6
5417 " 🔵 Leakage Script Default Points to data/v1/splits/train.jsonl — Critical Path After data/curated/ Migration
5418 11:19p ✅ Staging Symlink References in Configs/Scripts Updated to Direct data/vN Paths (Intermediate State)
5419 " ✅ Task 3 Complete: All 9 Symlinks Removed, 125 Tests Still Passing
5420 " ✅ tests/test_grammar_leakage_validator.py Updated to Use resources/grammar/ Path Ahead of Task 4 Move
5421 " 🔵 grammar_and_lexicon/ Root-Level Files Inventoried for Task 4 Mapping to resources/
5422 11:20p 🔵 Full Reference Map for grammar_and_lexicon/ Files — 3 Code Files Need Path Updates in Task 4
5423 " 🔴 Task 4 git mv Complete — grammar_and_lexicon/ Fully Dissolved into resources/
5424 11:23p 🔴 Tasks 5 and 6 Complete — pipelines/ Migrated to workflows/ and data/vN → data/curated/vN
5425 " 🔴 Task 7 In Progress — .gitignore Updated; Large Files in data/curated/v1 Identified
5426 11:24p 🔴 Task 7 Complete — Large Files Untracked, Manifest Written, .gitignore Staged
5428 11:25p 🔵 Phase 2 Verified Clean — But grammar_and_lexicon/ Phantom Directory Persists on Disk
5429 " 🔵 grammar_and_lexicon/v4_archival_and_university/ — 9 Untracked .jsonl Files Missed by Task 4; data/garhwali_linguistic_extraction_v1 Has 13 Files Not Yet in resources/
5430 11:26p 🔵 grammar_and_lexicon/ Still Alive — Original Files Are Untracked Disk Copies Left by git mv
5431 " 🔵 grammar_and_lexicon/ Has Untracked Ghost Copies — 3 Unique Files Salvaged; README Mismatch Found
5432 11:27p 🔴 Phase 2 Fully Staged — 381 Changes Ready to Commit (253R + 92A + 27M + 9D); All 9 Deletions Verified Correct
S2448 Garhwali MT v4 model promotion: extract results, replace v3 with v4, add model version tag to translation UI (Sep 6, 11:28 PM)
5434 11:28p 🔵 Phase 3 Script Analysis — Merge Decision Map and Critical Test Dependencies
5435 11:29p 🔵 Phase 3 Blast-Radius Map — Full Reference Inventory for All Three Retired Scripts
5436 11:30p 🔴 Phase 3 Task 1 In Progress — train.py and evaluate.py Merged; apply_overrides Added to src/
5437 " 🔴 Phase 3 Task 1 Complete — All 3 Merges Done; Tests Updated; Retired Scripts git rm'd
5438 11:31p 🔴 Phase 3 Task 1 Tests Green — 125 Passed After All 3 Script Merges and Test File Renames
### Sep 7, 2026
5441 9:09a ⚖️ Garhwali MT v4 Model Promotion Decision
5442 9:10a 🔵 Garhwali MT Project Structure and v4 Artifact Contents Mapped
5443 9:11a 🔵 v3 Is Currently Live; v4 Target Path and Metrics Confirmed
5444 " 🟣 v4 Model and Reports Extracted to Project Artifacts
5445 " 🔵 Translation UI and Speech Status API Lack Model Version Visibility
5446 " 🟣 Model Version Tag Propagated Through Inference Layer and API Endpoints
5447 9:12a 🟣 Version Badge Pill Added to Translation UI Header
5448 " 🔵 `model_version()` Function Verified Against All Path Patterns
5449 " 🔵 Test Suite: 2 Pre-existing Failures Unrelated to v4 Promotion
5450 " 🔵 Grammar Test Failure Root Cause Isolated: Two Independent Issues
5451 " 🟣 v4 Model End-to-End Integration Test Passes — All Endpoints Return "v4"
5452 9:13a 🔵 Uvicorn Not Found in `.venv/bin/` — Live Server Start Failed
5453 " 🟣 v4 Model Live Server Running on Port 8011
5454 " ✅ Complete File Change Set for v4 Promotion Session
5455 9:15a ✅ v4 Server Restarted as Tracked Background Task on Port 8011
S2449 Garhwali MT v4 model promotion: extract v4 results, replace v3 with v4 in serving layer, add model version tag to translation UI (Sep 7, 9:16 AM)
### Sep 11, 2026
5498 8:24p 🔵 Garhwali MT App — UI/UX Completion Session Initiated
5499 " 🔵 Kafal AI — Garhwali MT Platform: Full Application Architecture Mapped
5500 " 🔵 All 21 View Titles, Subtitles & Workflows Catalogued for Design
5501 8:26p 🟣 First Design Screen Built: "How Kafal AI Works" Workflow Map
5502 " 🟣 Sidebar Component Designed in Pencil Canvas

Access 421k tokens of past work via get_observations([IDs]) or mem-search skill.
</claude-mem-context>

## Project UI/UX agents and skills

For Kafal AI UI/UX planning, design, implementation, or review, load `.agents/skills/ui-ux-product-design/SKILL.md`. For `.pen` work, also load `.agents/skills/pencil-design/SKILL.md`.

Specialist profiles and routing are documented in `.agents/agents/README.md`. Use only the roles relevant to the task, and have the UI/UX design lead synthesize cross-specialist work. Agent agreement is not a substitute for user research, stakeholder approval, native-language review, or accessibility certification.

## Agent and skill engineering

For requests to create, audit, or improve project skills or reusable agent profiles, load `.agents/skills/agent-skill-engineer/SKILL.md`. Its specialist profile is `.agents/agents/agent-skill-engineer.md`. Prefer improving an existing capability over creating a duplicate, and report whether created profiles are reusable prompt files or actually registered/running agents.
