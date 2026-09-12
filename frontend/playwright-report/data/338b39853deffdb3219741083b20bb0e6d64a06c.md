# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: 02-model-and-testing.spec.ts >> Model & Testing Screens - Automated Button Click Testing >> Model Checkpoint Comparison: custom prompt input and comparison button
- Location: tests/e2e/02-model-and-testing.spec.ts:101:3

# Error details

```
Error: expect(locator).toHaveCount(expected) failed

Locator:  locator('.model-version-card')
Expected: 3
Received: 0
Timeout:  5000ms

Call log:
  - Expect "toHaveCount" locator('.model-version-card') with timeout 5000ms
  - waiting for locator('.model-version-card')
    14 × locator resolved to 0 elements
       - unexpected value "0"

```

# Page snapshot

```yaml
- generic [ref=e3]:
  - complementary [ref=e4]:
    - generic [ref=e5]:
      - img "कafal AI" [ref=e6]
      - generic [ref=e7]:
        - strong [ref=e8]: कafal AI
        - generic [ref=e9]: Himalayan Cultural AI
      - button "Close menu" [ref=e10] [cursor=pointer]: ×
    - generic [ref=e11] [cursor=pointer]:
      - generic [ref=e13]:
        - strong [ref=e14]: कafal AI · v4.0
        - generic [ref=e15]: Admin Mode
      - generic [ref=e16]: ⚙
    - navigation [ref=e17]:
      - generic [ref=e18]:
        - generic [ref=e19]: MODEL & TESTING
        - button "▶ Model Playground" [ref=e20] [cursor=pointer]:
          - generic [ref=e21]: ▶
          - generic [ref=e22]: Model Playground
        - button "◒ Diagnostic Level Tester" [ref=e23] [cursor=pointer]:
          - generic [ref=e24]: ◒
          - generic [ref=e25]: Diagnostic Level Tester
        - button "⇄ Compare Checkpoints" [ref=e26] [cursor=pointer]:
          - generic [ref=e27]: ⇄
          - generic [ref=e28]: Compare Checkpoints
      - generic [ref=e29]:
        - generic [ref=e30]: DATA ANNOTATION
        - button "✎ Annotation Studio Live" [ref=e31] [cursor=pointer]:
          - generic [ref=e32]: ✎
          - generic [ref=e33]: Annotation Studio
          - generic [ref=e34]: Live
      - generic [ref=e35]:
        - generic [ref=e36]: EXPLORE ALL DATA
        - button "⌕ Corpus Explorer" [ref=e37] [cursor=pointer]:
          - generic [ref=e38]: ⌕
          - generic [ref=e39]: Corpus Explorer
        - button "⌁ Sources & Provenance" [ref=e40] [cursor=pointer]:
          - generic [ref=e41]: ⌁
          - generic [ref=e42]: Sources & Provenance
      - generic [ref=e43]:
        - generic [ref=e44]: REVIEW WORKSPACE
        - button "⌂ Overview" [ref=e45] [cursor=pointer]:
          - generic [ref=e46]: ⌂
          - generic [ref=e47]: Overview
        - button "≡ Review Queue 8" [ref=e48] [cursor=pointer]:
          - generic [ref=e49]: ≡
          - generic [ref=e50]: Review Queue
          - generic [ref=e51]: "8"
        - button "↔ Sentence Pairs" [ref=e52] [cursor=pointer]:
          - generic [ref=e53]: ↔
          - generic [ref=e54]: Sentence Pairs
        - button "◈ Lexicon Studio" [ref=e55] [cursor=pointer]:
          - generic [ref=e56]: ◈
          - generic [ref=e57]: Lexicon Studio
        - button "▦ Morphology" [ref=e58] [cursor=pointer]:
          - generic [ref=e59]: ▦
          - generic [ref=e60]: Morphology
        - button "✦ Grammar Rules" [ref=e61] [cursor=pointer]:
          - generic [ref=e62]: ✦
          - generic [ref=e63]: Grammar Rules
      - generic [ref=e64]:
        - generic [ref=e65]: QUALITY CONTROL
        - button "◉ Second Review 3" [ref=e66] [cursor=pointer]:
          - generic [ref=e67]: ◉
          - generic [ref=e68]: Second Review
          - generic [ref=e69]: "3"
        - button "⇄ Compare Decisions" [ref=e70] [cursor=pointer]:
          - generic [ref=e71]: ⇄
          - generic [ref=e72]: Compare Decisions
        - button "⚖ Adjudication Desk 2" [ref=e73] [cursor=pointer]:
          - generic [ref=e74]: ⚖
          - generic [ref=e75]: Adjudication Desk
          - generic [ref=e76]: "2"
        - button "◷ Audit Trail" [ref=e77] [cursor=pointer]:
          - generic [ref=e78]: ◷
          - generic [ref=e79]: Audit Trail
      - generic [ref=e80]:
        - generic [ref=e81]: SPEECH & TOOLS
        - button "∿ Voice & Song Studio" [ref=e82] [cursor=pointer]:
          - generic [ref=e83]: ∿
          - generic [ref=e84]: Voice & Song Studio
        - button "⊡ Vision & Manuscript OCR" [ref=e85] [cursor=pointer]:
          - generic [ref=e86]: ⊡
          - generic [ref=e87]: Vision & Manuscript OCR
        - button "⌥ Data Reviewer Copilot AI" [ref=e88] [cursor=pointer]:
          - generic [ref=e89]: ⌥
          - generic [ref=e90]: Data Reviewer Copilot
          - generic [ref=e91]: AI
      - generic [ref=e92]:
        - generic [ref=e93]: ADMIN & RELEASE
        - button "◒ Quality Analytics" [ref=e94] [cursor=pointer]:
          - generic [ref=e95]: ◒
          - generic [ref=e96]: Quality Analytics
        - button "⇧ Import Data" [ref=e97] [cursor=pointer]:
          - generic [ref=e98]: ⇧
          - generic [ref=e99]: Import Data
        - button "♙ Users & Roles" [ref=e100] [cursor=pointer]:
          - generic [ref=e101]: ♙
          - generic [ref=e102]: Users & Roles
        - button "⌘ Tag Taxonomy" [ref=e103] [cursor=pointer]:
          - generic [ref=e104]: ⌘
          - generic [ref=e105]: Tag Taxonomy
        - button "✓ Release Preview" [ref=e106] [cursor=pointer]:
          - generic [ref=e107]: ✓
          - generic [ref=e108]: Release Preview
        - button "🔐 Role Access Hub" [ref=e109] [cursor=pointer]:
          - generic [ref=e110]: 🔐
          - generic [ref=e111]: Role Access Hub
        - button "🔑 API Keys & Integrations" [ref=e112] [cursor=pointer]:
          - generic [ref=e113]: 🔑
          - generic [ref=e114]: API Keys & Integrations
        - button "⚙ Settings & Health" [ref=e115] [cursor=pointer]:
          - generic [ref=e116]: ⚙
          - generic [ref=e117]: Settings & Health
        - button "⚡ My Preferences" [ref=e118] [cursor=pointer]:
          - generic [ref=e119]: ⚡
          - generic [ref=e120]: My Preferences
    - generic [ref=e121]:
      - 'generic "Learn how कafal AI works: Data collection, review, verification, release & evaluation" [ref=e122] [cursor=pointer]':
        - generic [ref=e123]: "?"
        - generic [ref=e124]:
          - strong [ref=e125]: How कafal AI Works
          - generic [ref=e126]: Lifecycle Map & Guides
      - generic "Click to open Settings & Bio" [ref=e127] [cursor=pointer]:
        - generic [ref=e128]: VK
        - generic [ref=e129]:
          - strong [ref=e130]: Vineet Kukreti
          - generic [ref=e131]: Founder & Lead Researcher
        - generic [ref=e132]: ⚙
  - generic [ref=e133]:
    - banner [ref=e134]:
      - generic [ref=e135]:
        - button "Open sidebar menu" [ref=e136] [cursor=pointer]: ☰
        - generic [ref=e137]: Account & Governance / Role Access Hub
      - generic [ref=e138]:
        - button "Admin" [active] [ref=e139] [cursor=pointer]
        - button "Sign out" [ref=e142] [cursor=pointer]
    - main [ref=e143]:
      - generic [ref=e144]:
        - generic [ref=e145]:
          - generic [ref=e146]:
            - generic [ref=e147]: ACCESS CONTROL & RBAC
            - heading "Role Access & Permissions Hub" [level=1] [ref=e148]
            - paragraph [ref=e149]: Review active credentials, test how your workspace adapts per role, and inspect module-level permissions.
          - generic [ref=e151]:
            - button "Account Settings ⚙" [ref=e152] [cursor=pointer]
            - button "Open Lead Dashboard →" [ref=e153] [cursor=pointer]
        - generic [ref=e154]:
          - generic [ref=e155]:
            - generic [ref=e156]:
              - generic [ref=e157]: VK
              - generic [ref=e158]:
                - generic [ref=e159]:
                  - heading "Vineet Kukreti" [level=2] [ref=e160]
                  - generic [ref=e161]: ADMIN
                - paragraph [ref=e162]: vineet@kafal.ai · BITS Pilani WILP MTech · Graphic Era University Alum
            - generic [ref=e163]:
              - generic [ref=e164]: "Privilege Scope:"
              - generic [ref=e165]: 27 of 27 Modules Unlocked (100%)
          - generic [ref=e166]:
            - strong [ref=e167]: "Active Privilege Tier:"
            - text: 👑 Lead AI Researcher & Administrator. Full administrative rights across the foundation model pipeline, including model checkpoint promotion, Hugging Face release gates, zero-leakage split verification, and API key provisioning.
        - generic [ref=e168]:
          - generic [ref=e169]:
            - generic [ref=e170]:
              - heading "Simulate Workspace As Another Role" [level=3] [ref=e171]
              - paragraph [ref=e172]: Switch personas to observe how the left navigation, topbar badge, and module guards change instantly.
            - generic [ref=e173]: "Simulating: ADMIN"
          - generic [ref=e174]:
            - button "👑 Lead Admin (Vineet) All 27 tools · Full release gates · API Keys" [ref=e175] [cursor=pointer]:
              - generic [ref=e176]: 👑 Lead Admin (Vineet)
              - generic [ref=e177]: All 27 tools · Full release gates · API Keys
            - button "✍ Bilingual Reviewer (Anita) Annotation Studio · Review Queue · Copilot" [ref=e178] [cursor=pointer]:
              - generic [ref=e179]: ✍ Bilingual Reviewer (Anita)
              - generic [ref=e180]: Annotation Studio · Review Queue · Copilot
            - button "🔍 Community Explorer (Priya) Interactive playground · Voice & song studio" [ref=e181] [cursor=pointer]:
              - generic [ref=e182]: 🔍 Community Explorer (Priya)
              - generic [ref=e183]: Interactive playground · Voice & song studio
        - generic [ref=e184]:
          - generic [ref=e185]:
            - heading "Tailored Workspaces for ADMIN" [level=2] [ref=e186]
            - generic [ref=e187]: Primary hubs ready for your session
          - generic [ref=e188]:
            - generic [ref=e189]:
              - generic [ref=e190]:
                - generic [ref=e191]:
                  - generic [ref=e192]: ⌂
                  - generic [ref=e193]: Primary
                - strong [ref=e194]: Overview Dashboard
                - paragraph [ref=e195]: Platform metrics, annotation throughput, model benchmark milestones, and pending queue items.
              - button "Launch Dashboard →" [ref=e196] [cursor=pointer]
            - generic [ref=e197]:
              - generic [ref=e198]:
                - generic [ref=e199]:
                  - generic [ref=e200]: ✓
                  - generic [ref=e201]: Admin Only
                - strong [ref=e202]: Release Preview & Gates
                - paragraph [ref=e203]: Verify train/dev/test splits for 0% data leakage and publish validated dataset versions to HuggingFace.
              - button "Inspect Release Gates →" [ref=e204] [cursor=pointer]
            - generic [ref=e205]:
              - generic [ref=e206]:
                - generic [ref=e207]:
                  - generic [ref=e208]: ♙
                  - generic [ref=e209]: Team RBAC
                - strong [ref=e210]: Users & Permissions
                - paragraph [ref=e211]: Manage native speaker reviewers, assign batches, monitor agreement scores, and configure credentials.
              - button "Manage Roles →" [ref=e212] [cursor=pointer]
        - generic [ref=e213]:
          - generic [ref=e214]:
            - heading "Role-Based Access Control (RBAC) Matrix" [level=2] [ref=e215]
            - generic [ref=e216]:
              - generic [ref=e217]: "Filter:"
              - combobox [ref=e218]:
                - option "All Categories" [selected]
                - option "Model & Testing"
                - option "Data Annotation"
                - option "Data Exploration"
                - option "Review Workspace"
                - option "Quality Control"
                - option "Speech & Tools"
                - option "Admin & Release"
          - table [ref=e220]:
            - rowgroup [ref=e221]:
              - row [ref=e222]:
                - columnheader "Feature / Module" [ref=e223]
                - columnheader "Admin Access" [ref=e224]
                - columnheader "Reviewer Access" [ref=e225]
                - columnheader "Explorer Access" [ref=e226]
                - columnheader "Your Status" [ref=e227]
            - rowgroup [ref=e228]:
              - row [ref=e229]:
                - cell "Model & Testing • Interactive Model Playground Real-time IndicTrans2 bilingual translation with dialect tuning & Sarvam audio playback." [ref=e230]:
                  - generic [ref=e231]:
                    - generic [ref=e232]: Model & Testing
                    - generic [ref=e233]: •
                    - strong [ref=e234]: Interactive Model Playground
                  - generic [ref=e235]: Real-time IndicTrans2 bilingual translation with dialect tuning & Sarvam audio playback.
                - cell "Full Access" [ref=e236]
                - cell "Full Access" [ref=e238]
                - cell "Explore & Test" [ref=e240]
                - cell [ref=e242]:
                  - button "Open →" [ref=e243] [cursor=pointer]
              - row [ref=e244]:
                - cell "Model & Testing • Diagnostic Level Tester Run targeted test suites across morphology, honorifics, proverbs, and copula verbs." [ref=e245]:
                  - generic [ref=e246]:
                    - generic [ref=e247]: Model & Testing
                    - generic [ref=e248]: •
                    - strong [ref=e249]: Diagnostic Level Tester
                  - generic [ref=e250]: Run targeted test suites across morphology, honorifics, proverbs, and copula verbs.
                - cell "Full Diagnostic Run" [ref=e251]
                - cell "Run Tests" [ref=e253]
                - cell "Restricted 🔒" [ref=e255]
                - cell [ref=e257]:
                  - button "Open →" [ref=e258] [cursor=pointer]
              - row [ref=e259]:
                - cell "Model & Testing • Checkpoint Comparison Compare v1 vs v2 vs v3 vs v4-production checkpoints side-by-side with BLEU/chrF2++ metrics." [ref=e260]:
                  - generic [ref=e261]:
                    - generic [ref=e262]: Model & Testing
                    - generic [ref=e263]: •
                    - strong [ref=e264]: Checkpoint Comparison
                  - generic [ref=e265]: Compare v1 vs v2 vs v3 vs v4-production checkpoints side-by-side with BLEU/chrF2++ metrics.
                - cell "Inspect All Models" [ref=e266]
                - cell "Restricted 🔒" [ref=e268]
                - cell "Restricted 🔒" [ref=e270]
                - cell [ref=e272]:
                  - button "Open →" [ref=e273] [cursor=pointer]
              - row [ref=e274]:
                - cell "Data Annotation • Annotation Studio Curate, edit, and tokenize Garhwali sentence pairs with virtual Devanagari IME support." [ref=e275]:
                  - generic [ref=e276]:
                    - generic [ref=e277]: Data Annotation
                    - generic [ref=e278]: •
                    - strong [ref=e279]: Annotation Studio
                  - generic [ref=e280]: Curate, edit, and tokenize Garhwali sentence pairs with virtual Devanagari IME support.
                - cell "Full Curate & Commit" [ref=e281]
                - cell "Annotate & Save" [ref=e283]
                - cell "Restricted 🔒" [ref=e285]
                - cell [ref=e287]:
                  - button "Open →" [ref=e288] [cursor=pointer]
              - row [ref=e289]:
                - cell "Data Exploration • Corpus Explorer Filter and inspect 15,000+ verified parallel sentence pairs with dialect facets." [ref=e290]:
                  - generic [ref=e291]:
                    - generic [ref=e292]: Data Exploration
                    - generic [ref=e293]: •
                    - strong [ref=e294]: Corpus Explorer
                  - generic [ref=e295]: Filter and inspect 15,000+ verified parallel sentence pairs with dialect facets.
                - cell "Full Search & Export" [ref=e296]
                - cell "Search & Inspect" [ref=e298]
                - cell "Restricted 🔒" [ref=e300]
                - cell [ref=e302]:
                  - button "Open →" [ref=e303] [cursor=pointer]
              - row [ref=e304]:
                - cell "Data Exploration • Sources & Provenance Track origins across folkloric archives, village recordings, and published literature." [ref=e305]:
                  - generic [ref=e306]:
                    - generic [ref=e307]: Data Exploration
                    - generic [ref=e308]: •
                    - strong [ref=e309]: Sources & Provenance
                  - generic [ref=e310]: Track origins across folkloric archives, village recordings, and published literature.
                - cell "Audit Provenance" [ref=e311]
                - cell "Restricted 🔒" [ref=e313]
                - cell "Restricted 🔒" [ref=e315]
                - cell [ref=e317]:
                  - button "Open →" [ref=e318] [cursor=pointer]
              - row [ref=e319]:
                - cell "Review Workspace • Review Queue Review pending volunteer and scraped sentences, vote to accept, revise, or reject." [ref=e320]:
                  - generic [ref=e321]:
                    - generic [ref=e322]: Review Workspace
                    - generic [ref=e323]: •
                    - strong [ref=e324]: Review Queue
                  - generic [ref=e325]: Review pending volunteer and scraped sentences, vote to accept, revise, or reject.
                - cell "Full Triage" [ref=e326]
                - cell "Primary Queue Worker" [ref=e328]
                - cell "Restricted 🔒" [ref=e330]
                - cell [ref=e332]:
                  - button "Open →" [ref=e333] [cursor=pointer]
              - row [ref=e334]:
                - cell "Review Workspace • Sentence Pair Review Fine-grained lexical alignment, grammar validation, and syntactic rating." [ref=e335]:
                  - generic [ref=e336]:
                    - generic [ref=e337]: Review Workspace
                    - generic [ref=e338]: •
                    - strong [ref=e339]: Sentence Pair Review
                  - generic [ref=e340]: Fine-grained lexical alignment, grammar validation, and syntactic rating.
                - cell "Full Review" [ref=e341]
                - cell "Review & Rate" [ref=e343]
                - cell "Restricted 🔒" [ref=e345]
                - cell [ref=e347]:
                  - button "Open →" [ref=e348] [cursor=pointer]
              - row [ref=e349]:
                - cell "Review Workspace • Lexicon & Morphology Studios Maintain the 5,000-word vernacular dictionary, inflection paradigms, and POS tags." [ref=e350]:
                  - generic [ref=e351]:
                    - generic [ref=e352]: Review Workspace
                    - generic [ref=e353]: •
                    - strong [ref=e354]: Lexicon & Morphology Studios
                  - generic [ref=e355]: Maintain the 5,000-word vernacular dictionary, inflection paradigms, and POS tags.
                - cell "Approve & Publish" [ref=e356]
                - cell "Curate Paradigms" [ref=e358]
                - cell "Restricted 🔒" [ref=e360]
                - cell [ref=e362]:
                  - button "Open →" [ref=e363] [cursor=pointer]
              - row [ref=e364]:
                - cell "Review Workspace • Grammar Rules & Guardrails Configure and test regex/CFG rules enforcing ergative postposition and copula agreement." [ref=e365]:
                  - generic [ref=e366]:
                    - generic [ref=e367]: Review Workspace
                    - generic [ref=e368]: •
                    - strong [ref=e369]: Grammar Rules & Guardrails
                  - generic [ref=e370]: Configure and test regex/CFG rules enforcing ergative postposition and copula agreement.
                - cell "Manage Rules" [ref=e371]
                - cell "Test & Suggest" [ref=e373]
                - cell "Restricted 🔒" [ref=e375]
                - cell [ref=e377]:
                  - button "Open →" [ref=e378] [cursor=pointer]
              - row [ref=e379]:
                - cell "Quality Control • Blind Review & Comparison Dual-blind independent linguistic validation preventing confirmation bias." [ref=e380]:
                  - generic [ref=e381]:
                    - generic [ref=e382]: Quality Control
                    - generic [ref=e383]: •
                    - strong [ref=e384]: Blind Review & Comparison
                  - generic [ref=e385]: Dual-blind independent linguistic validation preventing confirmation bias.
                - cell "Administer Blinds" [ref=e386]
                - cell "Participate as Blind Reviewer" [ref=e388]
                - cell "Restricted 🔒" [ref=e390]
                - cell [ref=e392]:
                  - button "Open →" [ref=e393] [cursor=pointer]
              - row [ref=e394]:
                - cell "Quality Control • Adjudication Desk Resolve disputes when two native reviewers disagree on grammar or lexical accuracy." [ref=e395]:
                  - generic [ref=e396]:
                    - generic [ref=e397]: Quality Control
                    - generic [ref=e398]: •
                    - strong [ref=e399]: Adjudication Desk
                  - generic [ref=e400]: Resolve disputes when two native reviewers disagree on grammar or lexical accuracy.
                - cell "Final Arbiter" [ref=e401]
                - cell "Senior Reviewer Arbiter" [ref=e403]
                - cell "Restricted 🔒" [ref=e405]
                - cell [ref=e407]:
                  - button "Open →" [ref=e408] [cursor=pointer]
              - row [ref=e409]:
                - cell "Quality Control • Audit Trail Cryptographically hashed timeline of all approvals, rejects, and model edits." [ref=e410]:
                  - generic [ref=e411]:
                    - generic [ref=e412]: Quality Control
                    - generic [ref=e413]: •
                    - strong [ref=e414]: Audit Trail
                  - generic [ref=e415]: Cryptographically hashed timeline of all approvals, rejects, and model edits.
                - cell "View Audit Logs" [ref=e416]
                - cell "Restricted 🔒" [ref=e418]
                - cell "Restricted 🔒" [ref=e420]
                - cell [ref=e422]:
                  - button "Open →" [ref=e423] [cursor=pointer]
              - row [ref=e424]:
                - cell "Speech & Tools • Voice & Song Studio Sarvam AI speech synthesis (TTS) and speech-to-text (STT) for mountain folk chants." [ref=e425]:
                  - generic [ref=e426]:
                    - generic [ref=e427]: Speech & Tools
                    - generic [ref=e428]: •
                    - strong [ref=e429]: Voice & Song Studio
                  - generic [ref=e430]: Sarvam AI speech synthesis (TTS) and speech-to-text (STT) for mountain folk chants.
                - cell "Full Audio Engine" [ref=e431]
                - cell "Synthesize & Validate" [ref=e433]
                - cell "Playback & Explore" [ref=e435]
                - cell [ref=e437]:
                  - button "Open →" [ref=e438] [cursor=pointer]
              - row [ref=e439]:
                - cell "Speech & Tools • Vision Lab (Manuscript OCR) Extract handwritten Devanagari and Pahari lithographs from historical manuscripts." [ref=e440]:
                  - generic [ref=e441]:
                    - generic [ref=e442]: Speech & Tools
                    - generic [ref=e443]: •
                    - strong [ref=e444]: Vision Lab (Manuscript OCR)
                  - generic [ref=e445]: Extract handwritten Devanagari and Pahari lithographs from historical manuscripts.
                - cell "Full OCR Pipeline" [ref=e446]
                - cell "Restricted 🔒" [ref=e448]
                - cell "Restricted 🔒" [ref=e450]
                - cell [ref=e452]:
                  - button "Open →" [ref=e453] [cursor=pointer]
              - row [ref=e454]:
                - cell "Speech & Tools • Data Reviewer Copilot AI assistant analyzing syntactic consistency, dialect markers, and error patterns." [ref=e455]:
                  - generic [ref=e456]:
                    - generic [ref=e457]: Speech & Tools
                    - generic [ref=e458]: •
                    - strong [ref=e459]: Data Reviewer Copilot
                  - generic [ref=e460]: AI assistant analyzing syntactic consistency, dialect markers, and error patterns.
                - cell "Full AI Copilot" [ref=e461]
                - cell "Linguistic Copilot" [ref=e463]
                - cell "Restricted 🔒" [ref=e465]
                - cell [ref=e467]:
                  - button "Open →" [ref=e468] [cursor=pointer]
              - row [ref=e469]:
                - cell "Admin & Release • Quality Analytics & Metrics Inter-annotator agreement (Cohen kappa), throughput velocity, and dataset coverage." [ref=e470]:
                  - generic [ref=e471]:
                    - generic [ref=e472]: Admin & Release
                    - generic [ref=e473]: •
                    - strong [ref=e474]: Quality Analytics & Metrics
                  - generic [ref=e475]: Inter-annotator agreement (Cohen kappa), throughput velocity, and dataset coverage.
                - cell "Full Analytics" [ref=e476]
                - cell "Restricted 🔒" [ref=e478]
                - cell "Restricted 🔒" [ref=e480]
                - cell [ref=e482]:
                  - button "Open →" [ref=e483] [cursor=pointer]
              - row [ref=e484]:
                - cell "Admin & Release • Batch Import Wizard Ingest raw corpora, TSV pairs, and scraping feeds with automated deduplication." [ref=e485]:
                  - generic [ref=e486]:
                    - generic [ref=e487]: Admin & Release
                    - generic [ref=e488]: •
                    - strong [ref=e489]: Batch Import Wizard
                  - generic [ref=e490]: Ingest raw corpora, TSV pairs, and scraping feeds with automated deduplication.
                - cell "Batch Import" [ref=e491]
                - cell "Restricted 🔒" [ref=e493]
                - cell "Restricted 🔒" [ref=e495]
                - cell [ref=e497]:
                  - button "Open →" [ref=e498] [cursor=pointer]
              - row [ref=e499]:
                - cell "Admin & Release • Users & Permissions Assign role-based access control, manage reviewer invites, and audit team activity." [ref=e500]:
                  - generic [ref=e501]:
                    - generic [ref=e502]: Admin & Release
                    - generic [ref=e503]: •
                    - strong [ref=e504]: Users & Permissions
                  - generic [ref=e505]: Assign role-based access control, manage reviewer invites, and audit team activity.
                - cell "Manage Team" [ref=e506]
                - cell "Restricted 🔒" [ref=e508]
                - cell "Restricted 🔒" [ref=e510]
                - cell [ref=e512]:
                  - button "Open →" [ref=e513] [cursor=pointer]
              - row [ref=e514]:
                - cell "Admin & Release • Release Preview & Gold Gates Publish HuggingFace datasets, freeze train/dev/test gold splits, and verify zero-leakage." [ref=e515]:
                  - generic [ref=e516]:
                    - generic [ref=e517]: Admin & Release
                    - generic [ref=e518]: •
                    - strong [ref=e519]: Release Preview & Gold Gates
                  - generic [ref=e520]: Publish HuggingFace datasets, freeze train/dev/test gold splits, and verify zero-leakage.
                - cell "Publish & Gate" [ref=e521]
                - cell "Restricted 🔒" [ref=e523]
                - cell "Restricted 🔒" [ref=e525]
                - cell [ref=e527]:
                  - button "Open →" [ref=e528] [cursor=pointer]
              - row [ref=e529]:
                - cell "Admin & Release • API Keys & System Integrations Generate bearer tokens, configure Kaggle dual-T4 GPUs, and connect HuggingFace repos." [ref=e530]:
                  - generic [ref=e531]:
                    - generic [ref=e532]: Admin & Release
                    - generic [ref=e533]: •
                    - strong [ref=e534]: API Keys & System Integrations
                  - generic [ref=e535]: Generate bearer tokens, configure Kaggle dual-T4 GPUs, and connect HuggingFace repos.
                - cell "Manage Secrets" [ref=e536]
                - cell "Restricted 🔒" [ref=e538]
                - cell "Restricted 🔒" [ref=e540]
                - cell [ref=e542]:
                  - button "Open →" [ref=e543] [cursor=pointer]
        - generic [ref=e544]:
          - generic [ref=e545]:
            - heading "Request Role Elevation / Special Permissions" [level=2] [ref=e546]
            - generic [ref=e547]: Audited by Lead Administrator
          - generic [ref=e549]:
            - generic [ref=e550]:
              - generic [ref=e551]:
                - generic [ref=e552]: Desired Role or Privilege Level
                - combobox [ref=e553]:
                  - option "Bilingual Native Reviewer & Linguist (Queue & Studio Access)" [selected]
                  - option "Lead Administrator (Full Platform & Release Gate Access)"
                  - option "HuggingFace Gold Split & Bulk Export Token"
              - generic [ref=e554]:
                - generic [ref=e555]: Your Verified Email
                - textbox [ref=e556]: vineet@kafal.ai
            - generic [ref=e557]:
              - generic [ref=e558]: Linguistic Background & Justification
              - textbox "E.g., Native speaker of Srinagariya Garhwali documenting local folk tales; requesting reviewer access to triage community submissions." [ref=e559]
            - button "Submit Elevation Request →" [ref=e561] [cursor=pointer]
    - contentinfo [ref=e562]:
      - generic [ref=e563]:
        - generic [ref=e564]: कafal AI · Himalayan Cultural AI
        - generic [ref=e565]:
          - button "Public Portal" [ref=e566] [cursor=pointer]
          - button "About Founder" [ref=e567] [cursor=pointer]
          - button "Cultural Manifesto" [ref=e568] [cursor=pointer]
          - button "Open Research" [ref=e569] [cursor=pointer]
          - button "Contact Us" [ref=e570] [cursor=pointer]
        - generic [ref=e571]: © 2024–2026 Devbhoomi Uttarakhand
```

# Test source

```ts
  14  |     const presetChip = page.locator('button.preset-chip', { hasText: 'Present Copula (1sg)' });
  15  |     await expect(presetChip).toBeVisible();
  16  |     await presetChip.click({ force: true });
  17  | 
  18  |     // Verify textarea populated with preset text
  19  |     const textarea = page.locator('textarea.playground-textarea');
  20  |     await expect(textarea).toHaveValue('मैं ठीक हूँ।');
  21  | 
  22  |     // Verify translation result appears with latency metric
  23  |     const resultText = page.locator('.translation-result-text');
  24  |     await expect(resultText).toBeVisible({ timeout: 10_000 });
  25  |     await expect(page.locator('.latency-badge')).toBeVisible();
  26  | 
  27  |     // 2. Click Report / Correct feedback button -> opens modal
  28  |     const reportBtn = page.getByRole('button', { name: /🚩 Report \/ Correct/i });
  29  |     await expect(reportBtn).toBeVisible();
  30  |     await reportBtn.click({ force: true });
  31  | 
  32  |     const modal = page.locator('.feedback-modal-card');
  33  |     await expect(modal).toBeVisible();
  34  |     await expect(modal.getByRole('heading', { name: 'Submit Translation Correction' })).toBeVisible();
  35  | 
  36  |     // Click modal close button (×)
  37  |     await modal.locator('button.close-btn').click({ force: true });
  38  |     await expect(page.locator('.feedback-modal-overlay')).toHaveCount(0);
  39  | 
  40  |     // Re-open and submit correction
  41  |     await reportBtn.click({ force: true });
  42  |     await modal.locator('textarea').fill('मि बिल्कुल ठीक छौं।');
  43  |     await modal.getByRole('button', { name: /Submit Verified Correction/i }).click({ force: true });
  44  |     await expect(page.locator('.feedback-modal-overlay')).toHaveCount(0);
  45  | 
  46  |     // 3. Click Copy button
  47  |     const copyBtn = page.getByRole('button', { name: /📋 Copy/i });
  48  |     await expect(copyBtn).toBeVisible();
  49  |     await copyBtn.click({ force: true });
  50  | 
  51  |     // 4. Click Swap button
  52  |     const swapBtn = page.locator('button.swap-round-btn');
  53  |     await expect(swapBtn).toBeVisible();
  54  |     await swapBtn.click({ force: true });
  55  | 
  56  |     // 5. Click Clear button
  57  |     const clearBtn = page.getByRole('button', { name: 'Clear' });
  58  |     await expect(clearBtn).toBeVisible();
  59  |     await clearBtn.click({ force: true });
  60  |     await expect(textarea).toHaveValue('');
  61  |     await expect(page.locator('.translation-result-text')).toHaveCount(0);
  62  | 
  63  |     // 6. Type new text and click Translate button
  64  |     await textarea.fill('मैं गाँव में रहता हूँ।');
  65  |     const translateBtn = page.getByRole('button', { name: /अनुवाद करें · Translate/i });
  66  |     await expect(translateBtn).toBeEnabled();
  67  |     await translateBtn.click({ force: true });
  68  |     await expect(resultText).toBeVisible({ timeout: 10_000 });
  69  |   });
  70  | 
  71  |   test('Diagnostic Level Tester: filter tab buttons, single test run, and diagnostic metrics', async ({ page }) => {
  72  |     await page.goto('/#/benchmark');
  73  |     await expect(page.getByRole('heading', { name: 'Diagnostic Level Tester' })).toBeVisible();
  74  | 
  75  |     // 1. Click capability level filter buttons
  76  |     const copulaFilter = page.locator('button.level-tab-btn', { hasText: 'Level 1: Copula' });
  77  |     await expect(copulaFilter).toBeVisible();
  78  |     await copulaFilter.click({ force: true });
  79  |     await expect(copulaFilter).toHaveClass(/active/);
  80  | 
  81  |     const aspectFilter = page.locator('button.level-tab-btn', { hasText: 'Level 2: Aspect' });
  82  |     await aspectFilter.click({ force: true });
  83  |     await expect(aspectFilter).toHaveClass(/active/);
  84  | 
  85  |     // Return to all levels
  86  |     const allFilter = page.locator('button.level-tab-btn', { hasText: 'All Levels (18)' });
  87  |     await allFilter.click({ force: true });
  88  |     await expect(allFilter).toHaveClass(/active/);
  89  | 
  90  |     // 2. Click single test run button "▶ Run"
  91  |     const firstCard = page.locator('.benchmark-card').first();
  92  |     const runBtn = firstCard.locator('button.run-single-btn');
  93  |     await expect(runBtn).toBeVisible();
  94  |     await runBtn.click({ force: true });
  95  | 
  96  |     // Verify candidate prediction renders and status badge is updated
  97  |     await expect(firstCard.locator('.prediction-text')).toBeVisible({ timeout: 10_000 });
  98  |     await expect(firstCard.locator('.right-status')).toContainText(/PASSED|FAILED/);
  99  |   });
  100 | 
  101 |   test('Model Checkpoint Comparison: custom prompt input and comparison button', async ({ page }) => {
  102 |     await page.goto('/#/comparison-model');
  103 |     await expect(page.getByRole('heading', { name: 'Model Checkpoint Comparison' })).toBeVisible();
  104 | 
  105 |     // Type prompt and click Compare Models button
  106 |     const input = page.locator('input.comparison-input');
  107 |     await input.fill('हम कल चंबा जा रहे हैं।');
  108 |     const compareBtn = page.getByRole('button', { name: /Compare Models/i });
  109 |     await expect(compareBtn).toBeVisible();
  110 |     await compareBtn.click({ force: true });
  111 | 
  112 |     // Verify all 3 model comparison cards are present with chrF and output
  113 |     const cards = page.locator('.model-version-card');
> 114 |     await expect(cards).toHaveCount(3);
      |                         ^ Error: expect(locator).toHaveCount(expected) failed
  115 |     await expect(cards.first().locator('.output-text')).toBeVisible();
  116 |     await expect(cards.nth(1).locator('.output-text')).toBeVisible();
  117 |     await expect(cards.nth(2).locator('.output-text')).toBeVisible();
  118 |   });
  119 | });
  120 | 
```