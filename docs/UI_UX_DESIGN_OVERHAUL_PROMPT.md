# Kafal AI — Production UI/UX Overhaul & Click-Action Master Specification

> **Target Design File:** `/home/vineet/Desktop/Garhwali MT model/screen_design.pen`  
> **Relevant Skill Guidelines:**  
> - `.agents/skills/ui-ux-product-design/SKILL.md`  
> - `.agents/skills/pencil-design/SKILL.md`  
> **Brand Palette & Tokens:** `/home/vineet/Desktop/Garhwali MT model/assets/brand_kit/brand_tokens.json`

---

## Master Execution Prompt

*You can copy and paste the entire prompt block below directly into your AI design agent, subagent, or prompt runner.*

```markdown
# MISSION: Production-Grade UI/UX Overhaul & Complete Click-Action State Architecture for Kafal AI

Target File: `/home/vineet/Desktop/Garhwali MT model/screen_design.pen`

You are acting as the Lead Product Designer and Senior Design System Architect for Kafal AI (the state-of-the-art neural machine translation and linguistic preservation platform for Garhwali and Central Pahadi languages).

---

## 1. OBJECTIVE & ROOT CAUSE ANALYSIS

### Current State & Developer Blockers
Frontend and full-stack engineers cannot code the application because `screen_design.pen` currently exhibits severe design-to-code gaps:
1. **Interactive Dead-Ends:** Buttons, table row clicks, filters, toggles, and status badges exist visually, but their corresponding target screens, confirmation dialogs, popovers, slide-over drawers, loading states, and error toasts are missing from the canvas.
2. **Entangled Portal Architecture:** The **Admin Portal** (RBAC, audit logs, cluster/system health, quality gate configs) and the **Reviewer Portal** (assigned queues, blind 2nd review, adjudication desk, linguistic consensus) are visually mixed together without clear role-based navigation or distinct permissions boundaries.
3. **Underwhelming Public Landing Page:** The landing page lacks the visual authority, conversion structure, and interactive demonstration required for a world-class AI research and open-source linguistic preservation initiative.
4. **Linguistic & Accessibility Defects:** Devanagari Hindi/Garhwali text containers suffer from matra-clipping due to insufficient line-heights, and interactive controls lack keyboard focus rings and high-contrast cues.

### Success Criteria
By the end of this overhaul, every interactive element must link to an explicit visual state on the canvas, the portals must be strictly separated, the landing page must be production-ready, and a comprehensive Click-Action Matrix must be generated for the engineering team.

---

## 2. PORTAL SEPARATION ARCHITECTURE

Segment the canvas into 4 distinct, independently navigable zones, each with dedicated layout shells and navigation headers/sidebars:

### Zone A: Public Experience & Heritage Portal (Open Access)
- **Role / Audience:** General public, researchers, native Garhwali speakers, community contributors.
- **Navigation Shell:** Public Navbar with Brand Emblem, Live Demo CTA, Dataset link, Research Manifesto, and Contributor Sign In.
- **Key Screens:**
  - `01 · Public Landing Page` (Complete high-conversion overhaul — see Section 4).
  - `02 · Sign In / SSO` & `03 · Request Access / Onboarding Questionnaire`.
  - `48 · About Founder & Mission`, `49 · Contact & Research Inquiries`.
  - `50 · Cultural AI Manifesto & Dialect Heritage Guide`.
  - `51 · Open Research, Model Checkpoints & Benchmark Releases`.

### Zone B: Contributor & Annotator Studio (Role: Annotator / Translator)
- **Role / Audience:** Bilingual native contributors creating parallel sentence pairs and audio recordings.
- **Navigation Shell:** Focused Studio Sidebar with progress gamification, shortcuts cheat-sheet trigger, and dialect selector.
- **Key Screens:**
  - `05 · Today Dashboard (Annotator Workspace Mode)`.
  - `09 · Annotation Studio — Core Translation Workspace` (Dual script editors, dictionary lookup).
  - `10 · Annotation History & Community Discussion Threads`.
  - `42 · Annotator Preferences & Keyboard Shortcuts Configurator`.
  - `43 · Translation Guidelines Cheat Sheet (Right-hand slide-over drawer)`.
  - `46 · Himalayan Voice & Folk Song Studio (STT / TTS / Jagar Audio)`.
  - `47 · Himalayan Computer Vision & Manuscript OCR (Birch-Bark & Aipan Art)`.

### Zone C: Expert Linguistic Review Portal (Role: Reviewer / Adjudicator)
- **Role / Audience:** Senior linguists, dialect experts, and adjudicators enforcing corpus rigor.
- **Navigation Shell:** Reviewer Workbench Header with Queue SLA counter, dialect filter, and Review Mode toggle (Standard vs Blind 2nd Review).
- **Key Screens:**
  - `11 · My Review Queue — Overview & SLA Burn-down`.
  - `12 · Assigned Records Table (Sortable by dialect, length, confidence)`.
  - `13 · Advanced Filter Popover & Bulk Action Bar`.
  - `14 · Single Record Decision Desk` (One-click Approve, Reject with Reason Code, Edit Suggestion, Flag for Adjudication).
  - `15 · Blind Second Review Workspace` (Strictly masked annotator metadata to eliminate reviewer bias).
  - `16 · Adjudication Desk & Linguistic Dispute Settlement` (Side-by-side diff between Reviewer 1 and Reviewer 2, dialect arbitrator).
  - `17 · Corpus Explorer & Lexicon Browser`, `18 · Morphology Workbench`, `19-20 · Grammar Rule Sandbox`.

### Zone D: Admin & Infrastructure Command Center (Role: Admin / ML Engineer)
- **Role / Audience:** System Administrators, ML Engineers, Repository Custodians.
- **Navigation Shell:** Enterprise Admin Console with persistent Environment Pill (`Production v4 Checkpoint`, `Audit Mode Active`).
- **Key Screens:**
  - `06 · Import Data — File Ingestion & Preview`.
  - `07 · Import Upload — Multi-state (Empty, Uploading Progress, Success, Parsing Failure)`.
  - `08 · Column Mapping, Schema Validation & Direct Commit Engine`.
  - `21 · Corpus Analytics Overview` & `22 · Data Quality Drill-Down`.
  - `23 · Model Playground — Quick Test` & `24 · Version & Decoding Hyperparameters`.
  - `25 · Compare Checkpoints (v1 vs v2 vs v3 vs v4) & Benchmark Suite`.
  - `26 · Diagnostic Stress Tester` (Challenging dialect idioms, unseen words).
  - `27 · Quality Gate Configuration` & `28 · Release Lock Engine (Sign-off & Promotion)`.
  - `30 · User Management & Invitations`, `31 · User Detail & Granular Permissions Matrix`.
  - `32 · Immutable Security & Data Audit Log`.
  - `41 · Dataset Export Pipeline (Parquet, JSONL, Hugging Face sync)`.
  - `44 · API Keys & Webhook Integrations`.
  - `29 / 52 · Unified Settings Command Center & Infrastructure Cluster Health`.

---

## 3. CLICK-ACTION & STATE SYSTEM SPECIFICATION
For every button, link, and interactive control across the 54+ screens, design and place the exact corresponding visual screen/overlay on canvas.

### 3.1. Destructive & Critical Confirmation Modals (2-Step Verification)
- **Reject Record Modal (`Reviewer · Modal · Reject Record`):**
  - Trigger: Clicking `Reject` in Record Decision Desk or Bulk Actions.
  - Controls: Dropdown with mandatory reason codes (`Unnatural phrasing`, `Grammar error`, `Incorrect dialect tag`, `Hallucination`, `Offensive content`), optional comment field, `Cancel` button, and destructive `Confirm Rejection` button.
- **Deprecate / Delete Grammar Rule Dialog (`Admin · Modal · Delete Rule`):**
  - Warning banner indicating how many existing records rely on this rule pattern.
- **Revoke API Key Dialog (`Admin · Modal · Revoke API Key`):**
  - Highlighting immediate cutoff for external services.
- **Quality Gate Override Dialog (`Admin · Modal · Gate Override`):**
  - Requires entering admin confirmation passkey and mandatory justification log.

### 3.2. Creation & Configuration Modals
- **Add Record Manually Modal (`Annotator · Modal · Add Record`):**
  - Inputs: Hindi source text, Garhwali target translation, Dialect selector (Srinagariya, Tihriyali, Salani, Rathi, etc.), Domain tag (Folklore, Everyday, Legal, Agricultural), and Reference citation.
- **Invite Contributor / Reviewer Dialog (`Admin · Modal · Invite User`):**
  - Email input, assigned role dropdown (Annotator, Reviewer, Adjudicator, Admin), dialect proficiency tags, daily quota allocation.
- **Create New API Key Modal (`Admin · Modal · Create Key`):**
  - Name, permission scopes (Read Corpus, Inference API, Write Staging), rate limit tier, one-time reveal secret box with copy button.

### 3.3. Slide-Over Drawers & Side Inspectors (600px width)
- **Record Provenance Drawer (`Reviewer · Drawer · Record Lineage`):**
  - Opens when clicking any record row in Queue or Corpus Explorer.
  - Displays complete audit trail: Source file ingestion date, Annotator username & timestamp, Reviewer 1 decision & comments, Reviewer 2 decision, confidence metrics, and linguistic token breakdown.
- **Translation Guidelines Slide-Over (`Annotator · Drawer · Guidelines`):**
  - Opens via floating book icon or `?` shortcut.
  - Contains searchable tabs: Orthography rules, Postpositions (`ma`, `ku`, `se`), Pronouns (`mi`, `hum`, `ve`), and Common false friends.
- **Deep Filter Query Drawer (`Shared · Drawer · Advanced Filters`):**
  - Faceted filters: Date range, Dialect, Quality Tier (Gold / Silver / Staging), Confidence range slider (0.00 - 1.00), Annotator filter.

### 3.4. System, Feedback & Async States
- **Empty States:**
  - `Queue Empty` ("All caught up! You have reviewed all assigned records for Srinagariya dialect today.").
  - `Adjudication Empty` ("Zero linguistic conflicts pending.").
  - `Search No Results` with "Clear all filters" CTA.
- **Loading & Skeleton States:**
  - Table row pulse skeletons.
  - Model inference streaming text animation with token latency badge (`142 ms`).
- **Notification Toasts:**
  - Floating top-right toasts: `Record approved (Ctrl+Enter)`, `Batch exported to Parquet`, `Checkpoint v4 promoted to production serving`.

---

## 4. PUBLIC LANDING PAGE OVERHAUL (PRODUCTION SPECIFICATION)
Transform artboard `01 · Public Landing Page` into an authoritative, world-class presentation:

1. **Header & Navigation:**
   - Brand Emblem: Kafal AI logo with Devanagari typography mark (`काफल AI`).
   - Links: Technology, Corpus & Dialects, Benchmarks, Cultural Manifesto, Open Data.
   - Dual CTAs: `Interactive Demo` (Ghost button) and `Contributor Portal` (Primary filled button in `$kafal_crimson`).
2. **Hero Section:**
   - Bold Headline: *"Preserving the Voice of the Himalayas with Defensible Machine Translation."*
   - Subtitle: *"Bridging Central Pahadi dialects and modern AI through human-in-the-loop linguist consensus, open benchmarks, and native speaker governance."*
   - **Interactive Translation Card (Live Demo Preview):**
     - Source language selector (`Hindi` / `English`), Target language selector (`Garhwali — Srinagariya`, `Tihriyali`, `Salani`).
     - Pre-filled sample chips: *"How are you?"*, *"Where is the village stream?"*, *"The harvest festival begins tomorrow."*
     - Translation output box showing Garhwali Devanagari translation, Romanized phonetic transliteration, and confidence score pill (`v4 Checkpoint · High Confidence`).
3. **Corpus & Dialect Metric Ribbon:**
   - High-contrast stat cards:
     - `12,000+` Gold-Standard Verified Pairs
     - `9` Himalayan Dialects Covered
     - `4` Iterative Model Checkpoints
     - `99.4%` Grammatical Defensibility Rate
4. **"How Kafal AI Works" Interactive Workflow Strip:**
   - Visual 5-stage pipeline:
     1. *Ingest & Digitize* (Oral recordings & historical manuscripts)
     2. *Native Annotation* (Bilingual community contributors)
     3. *Double-Blind Verification* (Independent peer review)
     4. *Adjudication & Consensus* (Linguistic dispute settlement)
     5. *Model Training & Promotion* (Automated quality gate release)
5. **Multimodal Cultural Preservation Showcase:**
   - Audio card previewing the Himalayan Voice Studio (Jagar / Mangal ceremonial folk recordings with waveform and Devanagari lyrics).
   - Vision card previewing Birch-bark manuscript OCR and traditional Aipan symbol extraction.
6. **Benchmark & Evaluation Transparency:**
   - Comparative chart comparing Kafal AI v4 against generic multilingual models (mT5-small, NLLB-200, IndicTrans2) across BLEU, chrF++, and grammar test suites.
7. **Footer & Trust Signals:**
   - Academic and research initiative badges (Graphic Era & BITS Pilani WILP alumni collaboration).
   - Links to Hugging Face dataset, GitHub repository, API documentation, and CC-BY-NC-SA open research license.

---

## 5. DESIGN SYSTEM & TOKEN ENFORCEMENT
All elements must strictly reference tokens from `brand_tokens.json`:
- **Primary Brand:** `himalayan_pine` (`#1B4332`)
- **Dark Neutral / Headings:** `alpine_spruce` (`#081C15`)
- **Active / Accent Mint:** `mountain_mint` (`#52B788`)
- **Brand Accent / Action:** `kafal_crimson` (`#C84B31`)
- **Destructive / Vibrant Berry:** `berry_ruby` (`#E63946`)
- **Clean Neutral Backgrounds:** `snow_crest` (`#FFFFFF`), Soft gray panels (`#F8F9FA`, `#F1F3F5`)
- **Body Text & Metadata:** `slate_ink` (`#17352B`)

### Typography & Script Formatting
- **Devanagari Safety:** Ensure all Hindi and Garhwali text layers have a minimum `lineHeight: 1.6` and `textGrowth: "fill_container"` to prevent upper and lower matra truncation.
- **Font Hierarchy:** DM Sans / Inter for English metadata; Noto Sans Devanagari / Kohinoor Devanagari for Indic scripts.

---

## 6. DELIVERABLE CHECKLIST
1. Update `screen_design.pen` with all new artboards, modals, drawers, and polished landing page.
2. Group artboards logically by portal zone with clean coordinates.
3. Provide a markdown summary table documenting every interactive control, its trigger, target frame, and backend API endpoint for the developers.
```

---

## Developer Click-Action Matrix (Engineering Reference)

| Source Screen | UI Element / Trigger | Action Type | Target Frame Name | Backend API Route / Payload |
| :--- | :--- | :--- | :--- | :--- |
| **01 · Landing Page** | Click `Try Interactive Demo` | Scroll / Focus | `01 · Hero Translation Card` | `POST /api/translate` |
| **01 · Landing Page** | Click `Contributor Portal` | Navigation | `02 · Sign In` | N/A (Frontend Route `/auth/signin`) |
| **09 · Annotation Studio** | Click `+ Add Record Manually` | Modal | `Annotator · Modal · Add Record` | `POST /api/corpus/records` |
| **09 · Annotation Studio** | Press `?` or Click `Guidelines` | Drawer | `43 · Translation Guidelines Drawer` | N/A (Client state) |
| **12 · Assigned Records** | Click any Record Row | Slide-Over | `Reviewer · Drawer · Record Lineage` | `GET /api/records/{id}/provenance` |
| **13 · Review Queue** | Click `Filter` Button | Popover | `Shared · Popover · Advanced Filters` | `GET /api/review/queue?params` |
| **13 · Review Queue** | Select rows + Click `Bulk Approve` | Toast + Action | `Shared · Toast · Batch Success` | `POST /api/review/bulk-decision` |
| **14 · Record Decision** | Click `Reject Record` | Modal | `Reviewer · Modal · Reject Record` | `POST /api/review/decision` (`status: rejected`) |
| **14 · Record Decision** | Click `Flag for Adjudication` | Confirmation | `Reviewer · Modal · Flag Conflict` | `POST /api/review/escalate` |
| **15 · Blind 2nd Review** | Click `Reveal Annotator Info` | Modal Warning | `38 · UI States — Blind Reveal` | `POST /api/review/blind-reveal` |
| **28 · Quality Gates** | Click `Override Gate & Release` | Modal Dialog | `Admin · Modal · Gate Override` | `POST /api/model/promote` (`force: true`) |
| **30 · Admin Users** | Click `+ Invite Contributor` | Modal | `Admin · Modal · Invite User` | `POST /api/admin/invitations` |
| **44 · API Keys** | Click `Generate Key` | Modal | `Admin · Modal · Create Key` | `POST /api/auth/api-keys` |
