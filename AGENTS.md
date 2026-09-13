<claude-mem-context>
# Memory Context

# [Garhwali MT model] recent context, 2026-09-13 11:45am GMT+5:30

Legend: 🎯session 🔴bugfix 🟣feature 🔄refactor ✅change 🔵discovery ⚖️decision 🚨security_alert 🔐security_note
Format: ID TIME TYPE TITLE
Fetch details: get_observations([IDs]) | Search: mem-search skill

Stats: 50 obs (19,867t read) | 177,232t work | 89% savings

### Sep 13, 2026
5561 7:50a 🔴 ASR Fallback and False Speech Status Removed; Error CSS Added for Both Themes
5563 7:53a 🔵 No CI/CD Pipeline — GitHub Remote Exists but No Workflows Configured
5564 " 🔵 2.1GB Model Checkpoint Not in Git — Docker Build Requires Local Machine
5565 " 🔵 ACR Has Only v1 Tag; GitHub CLI Authenticated as vineetkukreti
5566 " 🔐 Azure Service Principal Created for GitHub Actions CI/CD — Credentials in Terminal Output
5567 7:55a 🟣 GitHub Secrets Set for CI/CD — ACR Admin Disabled Causing Empty ACR_PASSWORD
5568 7:56a 🔵 Container App Uses User-Assigned Managed Identity for ACR Pull — No Admin Credentials Needed
5569 " 🟣 AcrPush Role Granted to CI Service Principal on ACR
5570 " 🟣 Two-Layer Docker Strategy Implemented — Dockerfile.base Separates Model from App Code
5571 7:57a 🟣 Dockerfile Rewritten to Use Frozen Base Image with Build-Time Checkpoint Guard
5572 " 🟣 GitHub Actions CI/CD Workflow Created for Azure Container Apps Deploy
5573 " 🔵 ACR Login Blocked — Docker Credential Store (pass) Not Initialized
5574 " 🔴 Docker Credential Store Fixed — ACR Login Succeeded; Base Image Build Started
5575 " 🔵 Two Health Endpoints Live — CI Workflow Uses /health, Dockerfile HEALTHCHECK Uses /v1/persistence/health
5576 7:58a ✅ CI/CD Setup Documentation Written to deploy/CI_CD_SETUP.md
5577 " 🔵 Git Status Shows Frontend Source Changes Missing — Only Dockerfile and New Files Appear
5578 7:59a 🟣 kafal-base:v4 Image Built Successfully — Model and Dependencies Verified Inside Container
5579 8:00a 🔵 kafal-base:v4 Push Still In Progress — Repository Not Yet Visible in ACR
5580 " 🟣 kafal-base:v4 Successfully Pushed to ACR — CI/CD Pipeline Now Fully Unblocked
5581 8:01a 🟣 CI/CD Files Staged for Commit — All 4 Infrastructure Files Ready to Commit
5582 " 🟣 CI/CD Pipeline Committed as e2a7017 on refactor/repo-structure
5583 8:02a 🔵 CI Commit Unpushed — refactor/repo-structure 13 Ahead of main, 1 Ahead of Remote Branch
S2468 Waiting for kafal-base:v4 ACR propagation to stabilize before merging to main and triggering first automated deploy (Sep 13, 8:02 AM)
5584 8:03a 🔵 ACR Repository Listing Shows Eventual Consistency Inconsistency After Push
5585 " 🟣 CI Commit Pushed to GitHub — refactor/repo-structure Now at e2a7017
S2467 Complete CI/CD pipeline — waiting for kafal-base:v4 ACR propagation before merging to main and triggering first auto-deploy (Sep 13, 8:03 AM)
S2469 Deploy Kafal AI Platform (Garhwali MT) to Azure Container Apps, fix CI/CD pipeline, and verify live production deployment with neural model serving (Sep 13, 8:04 AM)
5586 8:07a 🔵 ACR at 33% Capacity; Container App Has No Cold Starts; HuggingFace CLI Available in .venv
S2470 Upload Garhwali MT model versions to Hugging Face Hub (private, versioned) and configure HF as model registry for CI/CD (Sep 13, 8:13 AM)
5591 8:16a ⚖️ Hugging Face Hub Chosen as Model Registry — Private Mode, Versioned by Training Run
5592 " 🔵 HF CLI Broken by Space in Working Directory Path; Three Versioned Checkpoints Found on Disk
5593 8:17a 🔵 HF CLI Workaround Found; No Auth Token Present; Version 1.29.0 Installed
5594 " 🟣 hf-cli Skill Installed Globally for Claude; HF Auth Still Needed
5595 " 🔵 Complete Checkpoint Inventory: Three Uploadable Best-Checkpoints (5.4GB Total), v2 Has Only Manifest
5596 " 🔴 Dockerfile ARG BASE_IMAGE Scoping Fix Committed as d444d0e
5597 " 🔵 v4 Evaluation Reports Found Under reports/; task_prefix Function at normalization.py:70
S2471 Upload Garhwali MT v4 model to Hugging Face Hub private repo — blocked on HF authentication; model card complete and ready (Sep 13, 8:17 AM)
5598 8:19a 🔵 v4 Edge-Case Diagnostic Results: 80% Pass Rate; Perfect on NER, Weakest on Numerals and Habitual Aspect
5599 " 🟣 HF Model Card Drafted for kafal-mt-v4 — 121 Lines with Eval Table, Task Prefix, and BLEU Caveat
S2472 Upload kafal-mt-v4 to Hugging Face Hub private repo — hard-blocked on HF authentication requiring user action; all preparation complete (Sep 13, 8:20 AM)
5600 8:21a 🔵 HF Cache Exists from Prior Use (Sep 6) But Token File Absent — Prior Downloads Were Likely Anonymous
S2473 Upload all Garhwali MT model versions (v2, v3, v4) to Hugging Face Hub with full model cards documenting version history, methodology, and improvements (Sep 13, 8:22 AM)
5601 8:26a ⚖️ HF Hub Repo Strategy: v4 Private, v1–v3 Public Under garhwali-mt Namespace
5602 " 🟣 HF Authentication Confirmed: vineetkukreti Logged In via .env HF_TOKEN
5603 " 🔵 HF Token Has read-only Scope — repos list Returns 403; Write Scope Required for Uploads
5604 " 🔵 Comprehensive Evaluation Reports Inventory Under reports/ — Full Version History Evidence
5605 " 🔵 Full Version Registry Decoded — Four-Generation mT5 Training Progression with Hindi Leakage as Key Metric
5606 " 🔵 Synthetic Experiment Was a Failed Early Run (BLEU 1.7, chrF 7.2) — Not a Production Checkpoint
5607 8:27a 🔵 v2 Model Weights Found Inside 3.4GB Benchmarks Zip — mt5-small-v2-defensible-tuned/best/model.safetensors (1.2GB)
5608 " 🟣 v2 Best Checkpoint Extracted to Scratch — Complete 1.2GB Model Files Ready for HF Upload
5609 8:28a 🟣 Three HF Model Repos Created — v4 Private, v2/v3 Public Under vineetkukreti Namespace
5610 " 🟣 Shared Version History Narrative Written for All HF Model Cards — 75-Line Progression Story
5611 " 🟣 v4 HF Model Card Finalized — 178 Lines With Metrics Discrepancy Warning and Full Version History
5612 " 🟣 v3 HF Model Card Written — 151 Lines Framing Synthetic Diversity Finding as Key Methodological Result
5613 " 🔴 v3 Model Card Written — 151 Lines Confirmed
5614 " ⚖️ HuggingFace Upload Strategy — v4 Private, v2–v3 Public, MT-Specific Naming
S2475 Upload all Garhwali MT model versions (v2, v3, v4) to Hugging Face with complete model cards documenting preparation, improvements, and lessons learned per version (Sep 13, 8:31 AM)
5615 8:39a 🟣 v4 Model Uploaded to HuggingFace — Commit Confirmed, Tag Created
S2474 Upload all Garhwali MT model versions (v2, v3, v4) to Hugging Face with complete model cards documenting preparation, improvements, and lessons learned per version (Sep 13, 8:39 AM)
S2476 Upload all Garhwali MT model versions (v2, v3, v4) to Hugging Face with complete model cards documenting preparation, improvements, and lessons learned per version (Sep 13, 8:42 AM)
**Investigated**: - v2 upload task output (bzzt0kira): confirmed exit code 0 and commit URL
    - v2 HF repo file tree: 9 files confirmed including 1.2GB model.safetensors, README.md (6.8KB), spiece.model (4.3MB), special_tokens_map.json — different tokenizer serialization from v4
    - v3 upload task (bcxce2m2n): still in progress at time of this check

**Learned**: - v2 uses spiece.model + special_tokens_map.json tokenizer format vs v4's tokenizer.json — different serialization from different training run epochs, but both load correctly via AutoTokenizer
    - v2 model.safetensors is 1.2GB (vs v4's 2.2GB) — likely same mT5-small architecture, size difference probably from different safetensors packing or quantization applied during v2 training
    - v2 .gitattributes was timestamped Sep 13 02:57 (pre-upload) while all other files are 03:11 — indicates HF auto-created .gitattributes on repo creation before weights arrived

**Completed**: - v4: uploaded (commit 517249a1, 2.2GB), tagged v4.0-production, private ✓
    - v2: uploaded (commit 90829251, 1.2GB), tagged v2.0-baseline, public ✓ — https://huggingface.co/vineetkukreti/garhwali-hindi-mt-v2
    - All model cards (v2.md 162 lines, v3.md 151 lines, v4.md 178 lines) include full shared version history with preparation details, improvements, and learnings per version
    - Hindi leakage progression documented across all cards: 38.5% (v1) → 22.1% (v2) → 11.2% (v3) → 6.8% (v4)

**Next Steps**: - Poll v3 upload (background task bcxce2m2n) until complete, then verify file sizes and create v3.0-synthetic tag
    - After all three confirmed: push Dockerfile fix commit d444d0e to origin/main
    - Flag serving API metrics discrepancy: API reports v4 BLEU 38.4/chrF++ 94.2 vs authoritative registry.py values 36.4/83.9


Access 177k tokens of past work via get_observations([IDs]) or mem-search skill.
</claude-mem-context>

## Project UI/UX agents and skills

For Kafal AI UI/UX planning, design, implementation, or review, load `.agents/skills/ui-ux-product-design/SKILL.md`. For `.pen` work, also load `.agents/skills/pencil-design/SKILL.md`.

Specialist profiles and routing are documented in `.agents/agents/README.md`. Use only the roles relevant to the task, and have the UI/UX design lead synthesize cross-specialist work. Agent agreement is not a substitute for user research, stakeholder approval, native-language review, or accessibility certification.

## Agent and skill engineering

For requests to create, audit, or improve project skills or reusable agent profiles, load `.agents/skills/agent-skill-engineer/SKILL.md`. Its specialist profile is `.agents/agents/agent-skill-engineer.md`. Prefer improving an existing capability over creating a duplicate, and report whether created profiles are reusable prompt files or actually registered/running agents.
