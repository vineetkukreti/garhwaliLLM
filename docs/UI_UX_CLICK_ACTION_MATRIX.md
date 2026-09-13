# Kafal AI Pencil overhaul — click-action handoff

Design: [screen_design.pen](../screen_design.pen)  
Brief: [UI_UX_DESIGN_OVERHAUL_PROMPT.md](UI_UX_DESIGN_OVERHAUL_PROMPT.md)  
Date: 2026-09-13

## What changed

The public landing was rebuilt around Garhwali–Hindi translation and native contribution. Existing screens were organized into Public, Contributor, Reviewer and Admin zones, with shared feedback states in a separate area. Contributor, Reviewer and Admin sidebars are separate reusable components. The existing brand emblem was reused.

Added dedicated rejection, escalation, rule deprecation, API-key creation/revocation, invitation, manual-record and release-exception dialogs; provenance, blind-safe provenance, guidelines and filter drawers; async, empty, error, conflict, permission, session and receipt states; public and reviewer mobile navigation; a 375px public landing and 375/320px reviewer layouts.

The brand palette is defined in document variables. Devanagari uses Noto Sans Devanagari and a minimum 1.6 line height. Unsupported public Gold counts, benchmark claims and blanket release-license claims were removed from the rebuilt landing. Remaining legacy workspace metrics and named users are design fixtures, not verified operational facts.

## Readiness and limits

This is an editable visual design and engineering handoff, not a running application or clickable native prototype. The current Pencil schema exposes no native prototype-connection API; interaction contracts are stored in each mapped node's `context` and in this matrix.

There are **450 mapped controls**. Coverage includes identified buttons, fields, tabs, table selections and navigation items, plus shared component controls. Shared references inherit their component contracts. This is an inventory of explicit mapped controls, not proof that every possible runtime control or keyboard combination has been exercised. Text-only descriptions of interaction states still need implementation.

**API existence was checked in local source, not against a running server.** “Proposed” means the endpoint/contract must be implemented or agreed. Routes beginning `/api/` in the original prompt must not be assumed to exist. A server-enforced RBAC policy, blind-review data redaction, invitation delivery, artifact authorization and production promotion are not supplied by this design.

## Implementation contracts

- Modal: focus first applicable input, trap focus, Esc/cancel returns focus to the invoking control. Required fields display inline errors. Primary confirmation remains disabled until valid. Failed requests preserve values. Destructive actions require an explicit confirmation and audited server authorization.
- Drawer: 600px desktop width; full viewport on small screens. Esc/close restores focus. Blind review must use the separate masked drawer; do not fetch hidden identity, prior review or model recommendation fields.
- Async: show loading immediately, disable duplicate submissions, preserve drafts; then show the actual server response. No successful toast before server confirmation. Inference currently returns one JSON response: streaming text would require a new API.
- Shared states: bind return/cancel/retry to the invoking operation and record ID at runtime. The generic workspace links are visual reference destinations, not permission to lose a draft.
- Search: distinguish an empty assigned queue from filtered no-results. Clear filters resets page to 1. Preserve row selection explicitly across pages and show the exact bulk-action count.
- Review: approval is an individual decision, not Gold certification. Promotion requires independent linguistic review, adjudication where necessary, rights and release evidence. An exception cannot manufacture that evidence.
- API secret: show a newly created secret once, never log it, and do not reveal an existing stored key. Reauthentication is required for sensitive changes.
- Accessibility: implement semantic controls, accessible names, visible focus, live status messages, non-color error cues and target sizes of at least 44px for primary touch actions. Visual checks do not certify accessibility. Test keyboard, screen reader, IME composition, zoom, reduced motion and native-language correctness in the implementation.

## Existing API payloads verified in source

| Operation | Existing route | Payload / parameters |
|---|---|---|
| Translate | POST /v1/translate | `{text, source_lang: "hi", target_lang: "gbm", num_beams: 4}`; schema accepts hi/gbm/en, but schema acceptance does not verify language quality. Dialect selection has no dedicated request field. |
| Claim | POST /v1/queue/claim | `{reviewer_id, stage: "bilingual_first_pass" \| "independent_second_pass" \| "adjudication", preferred_type?}` |
| Review | POST /v1/items/{item_id}/decision?reviewer_id=... | `{decision: "correct" \| "needs_correction" \| "reject", corrected_text?, tags: [], notes?}`; mandatory reason enforcement is an implementation requirement. |
| Adjudicate | POST /v1/items/{item_id}/adjudicate?adjudicator_id=... | `{decision: "accept" \| "reject" \| "route", adjudicated_text?, rationale, tags: []}` |
| Annotation | POST /submit | `{annotator_id, task_type: "hi-gbm" \| "gbm-hi", item_id, garhwali, hindi?, dialect, region, flag_note?}` |
| Skip | POST /skip | `{annotator_id, task_type, item_id, reason, flag_note?}` |
| Search | GET /v1/search | q, status, record_type, domain, reviewer_id, filter_mode, page, page_size; dialect/date/confidence facets need extension. |
| Preferences | PUT /v1/platform/ui-state/{screen} | `{user_id, state: {...}}` |
| Gate preview | GET /v1/release-preview | Read-only preview; does not promote a model or release. |
| Diagnostics | POST /v1/benchmark/run | `{level: "all", num_beams: 4}` |

Source files: `backend/app/main.py`, `backend/app/api/routes/{annotation,review,inference,platform,diagnostics,data_catalog,speech}.py`, `backend/app/models/schemas.py`.

## Click-action matrix

Target IDs identify exact nodes in the Pencil canvas. A target may be a screen, dialog, drawer or shared state. Each mapped node contains its contract in `context`. Proposed APIs are explicit gaps; generic shared-state contracts require the invoking operation to supply the actual payload.

| Source screen | Control (node ID) | Trigger | Target frame (ID) | API / contract |
|---|---|---|---|---|
| 01 · Public Landing Page | Contributor portal (`yGBTS`) | click | 02 · Sign In (`DjcyY`) | Client state |
| 01 · Public Landing Page | Become a contributor (`n2Beze`) | click | 03 · Request Access & Account Setup (`miCII`) | Client state |
| 01 · Public Landing Page | Hindi ▾ (`AlmrE`) | click | Public · Language options (`zHy4W`) | Client state |
| 01 · Public Landing Page | Garhwali · Srinagariya ▾ (`dCzcI`) | click | Public · Language options (`zHy4W`) | Client state |
| 01 · Public Landing Page | Translate (`QVkVx`) | click | Public · Inference loading (`Hg6TU`) | POST /v1/translate |
| 01 · Public Landing Page | Learn more (`MdEcE`) | click | 03 · Request Access & Account Setup (`miCII`) | Client state |
| 01 · Public Landing Page | Learn more (`eDH45`) | click | 03 · Request Access & Account Setup (`miCII`) | Client state |
| 01 · Public Landing Page | Learn more (`wFeJh`) | click | 03 · Request Access & Account Setup (`miCII`) | Client state |
| 01 · Public Landing Page | Learn more (`FgNBN`) | click | 03 · Request Access & Account Setup (`miCII`) | Client state |
| 01 · Public Landing Page | Learn more (`sGGyI`) | click | 51 · Open Research, Models & Dataset Releases (`ez15rV`) | Client state |
| 01 · Public Landing Page | Explore the studio (`fkzh3`) | click | 02 · Sign In (`DjcyY`) | Client state |
| 01 · Public Landing Page | Explore the studio (`l8h3gp`) | click | 02 · Sign In (`DjcyY`) | Client state |
| 01 · Public Landing Page | Explore evaluation reports (`V4oDCS`) | click | 51 · Open Research, Models & Dataset Releases (`ez15rV`) | GET /v1/benchmarks/reports |
| 01 · Public Landing Page | Join the contributor community (`e9Swcp`) | click | 03 · Request Access & Account Setup (`miCII`) | Client state |
| 01 · Public Landing Page | Founder & mission (`y4Cu5H`) | click | 48 · About the Founder & Mission (About Me) (`cTAu1c`) | Client state |
| 01 · Public Landing Page | Contact (`ui7L1`) | click | 49 · Contact Us & Community Research Inquiries (`fQqZ3G`) | Client state |
| 01 · Public Landing Page | Cultural manifesto (`vgigl`) | click | 50 · Cultural AI Manifesto & Dialect Heritage Guide (`c7JO3W`) | Client state |
| 01 · Public Landing Page | Models, data & licenses (`fofvG`) | click | 51 · Open Research, Models & Dataset Releases (`ez15rV`) | Client state |
| 03 · Request Access & Account Setup | Submit request (`qH06G`) | submit | Shared · Success receipt (`KcLF8`) | Proposed: access request / contact API |
| 05 · Today Dashboard | Open queue → (`USkYd`) | click | 12 · My Queue — Assigned Records (`aig91`) | GET /v1/search |
| 05 · Today Dashboard | Adjudicate → (`p3pkt`) | submit | 16 · Adjudication Desk (`uD6lb`) | POST /v1/items/{item_id}/adjudicate |
| 05 · Today Dashboard | Run tester → (`w7qh7M`) | click | Shared · Loading (`a5mn1`) | POST /v1/benchmark/run |
| 06 · Import Data — File Preview | Replace file (`mNQxq`) | click | 07 · Import Upload — Empty, Progress, Success & Failure (`zgwSO`) | Proposed: POST /api/imports |
| 06 · Import Data — File Preview | Tehri field notes 2026 ⌄ (`pe9uW`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 06 · Import Data — File Preview | CC BY 4.0 ⌄ (`nH50B`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 06 · Import Data — File Preview | Tehri ⌄ (`w1WRv`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 06 · Import Data — File Preview | Auto-balance across 4 reviewers ⌄ (`X1JC6n`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 06 · Import Data — File Preview | Import 1,198 valid rows → (`pab0i`) | click | 07 · Import Upload — Empty, Progress, Success & Failure (`zgwSO`) | Proposed: POST /api/imports |
| 09 · Annotation Studio — Core Translation | सब्जी वळा से पुछा कि टमाटर कतगा का छन। (`q0sbJT`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 09 · Annotation Studio — Core Translation | Submit & next (Ctrl+Enter) (`gCAil`) | submit | Shared · Success receipt (`KcLF8`) | POST /submit |
| 09 · Annotation Studio — Core Translation | Add record manually (`kPPJB`) | click | Annotator · Modal · Add Record (`H5OPj`) | Client state |
| 10 · Annotation Studio — Collaboration & History | Submit for review (`X7vqf`) | submit | Shared · Success receipt (`KcLF8`) | POST /v1/items/{item_id}/decision |
| 11 · My Review Queue — Overview | Show: / All / 8 / Sentence pairs / 5 / Lexemes / 3 (`SKXu7`) | click | Shared · Drawer · Advanced Filters (`cLFNj`) | GET /v1/search (extended facets proposed) |
| 11 · My Review Queue — Overview | All / 8 (`avk0P`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 11 · My Review Queue — Overview | Sentence pairs / 5 (`f0MBWC`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 11 · My Review Queue — Overview | Lexemes / 3 (`xtxNu`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 11 · My Review Queue — Overview | V3-B03-0141 / B-03 / Dialect: Tehri / HIGH / मैं कल बाज़ार नहीं जाऊँगा। / मि भोळ बजार नि जौंलु। / 2d old / Review → (`Yb7eG`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 11 · My Review Queue — Overview | Review → (`qnOxa`) | click | 14 · Review a Record — Decision (`dKIOK`) | Client navigation |
| 11 · My Review Queue — Overview | V3-B03-0142 / B-03 / Dialect: Tehri / HIGH / वह घर पर है। / वु घौर मा च। / 2d old / Review → (`b7KUn`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 11 · My Review Queue — Overview | Review → (`i7sP1w`) | click | 14 · Review a Record — Decision (`dKIOK`) | Client navigation |
| 11 · My Review Queue — Overview | V3-B02-0088 / B-02 / Dialect: Pauri / MED / क्या तुम खाना खाओगे? / का तुम खाणु खैलो? / 5d old / Review → (`nNIun`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 11 · My Review Queue — Overview | Review → (`ddz2N`) | click | 14 · Review a Record — Decision (`dKIOK`) | Client navigation |
| 11 · My Review Queue — Overview | V3-B02-0091 / B-02 / Dialect: Pauri / MED / मुझे पानी चाहिए। / मेरी पाणि चैन। / 5d old / Review → (`lEjoA`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 11 · My Review Queue — Overview | Review → (`w46ANP`) | click | 14 · Review a Record — Decision (`dKIOK`) | Client navigation |
| 11 · My Review Queue — Overview | V3-B01-0033 / B-01 / Dialect: Srinagar / LOW / वह बहुत थका हुआ है। / वु बोत थैकि रौ। / 8d old / Review → (`St38i`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 11 · My Review Queue — Overview | Review → (`AMJBf`) | click | 14 · Review a Record — Decision (`dKIOK`) | Client navigation |
| 12 · My Queue — Assigned Records | Claim 10 more (`V9mcr`) | click | 12 · My Queue — Assigned Records (`aig91`) | POST /v1/queue/claim |
| 12 · My Queue — Assigned Records | Start reviewing → (`mS86P`) | click | 14 · Review a Record — Decision (`dKIOK`) | POST /v1/queue/claim |
| 12 · My Queue — Assigned Records | All · 8 / Sentence pairs · 5 / Lexemes · 3 / Returned to me · 1 / Search ID or text… (`X5G3ae`) | click | Shared · Drawer · Advanced Filters (`cLFNj`) | GET /v1/search (extended facets proposed) |
| 12 · My Queue — Assigned Records | All · 8 (`Lp0hT`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 12 · My Queue — Assigned Records | Sentence pairs · 5 (`Af9Ni`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 12 · My Queue — Assigned Records | Lexemes · 3 (`xzyiU`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 12 · My Queue — Assigned Records | Returned to me · 1 (`UuX4z`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 12 · My Queue — Assigned Records | Search ID or text… (`oukiA`) | input / submit | Shared · Search no results (`xW6AG`) | GET /v1/search?q={query} |
| 12 · My Queue — Assigned Records | V3-B03-0139 / मैं कल बाज़ार नहीं जाऊँगा → मि भोळ बजार नि जौंलु / Pair / B-03 / 2 d / Returned · fix (`C1e1Xq`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 12 · My Queue — Assigned Records | V3-B03-0141 / वह पानी पी रहा है → वु पाणी पेणु छ / Pair / B-03 / 2 d / New (`pNW78`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 12 · My Queue — Assigned Records | V3-B03-0142 / हम घर जा रहे हैं → हम घौर जाणा छां / Pair / B-03 / 1 d / New (`iUllk`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 12 · My Queue — Assigned Records | LEX-0412 / भोळ · adverb · tomorrow / Lexeme / L-07 / 1 d / New (`AeHrd`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 12 · My Queue — Assigned Records | V3-B03-0150 / बच्चे स्कूल गए → नौना स्कूल गैनि / Pair / B-03 / 20 h / New (`cHIIc`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 12 · My Queue — Assigned Records | LEX-0415 / घाम · noun · sunshine / Lexeme / L-07 / 9 h / New (`MSRUE`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 12 · My Queue — Assigned Records | V3-B04-0003 / तुम कहाँ हो → तुम कख छौ / Pair / B-04 / 3 h / Draft saved (`V9Vym`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 12 · My Queue — Assigned Records | LEX-0419 / उकाळ · noun · uphill climb / Lexeme / L-07 / 1 h / New (`Mmxpy`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 14 · Review a Record — Decision | A / Approve / Meaning and grammar are correct. Goes to blind second review. (`jtn6v`) | click | 33 · UI States — Modals & Dialogs (`AOxyB`) | Client state |
| 14 · Review a Record — Decision | C / Correct it / Mostly right. You edit the Garhwali text below. (`WoxSZ`) | click | 33 · UI States — Modals & Dialogs (`AOxyB`) | Client state |
| 14 · Review a Record — Decision | R / Reject / Wrong meaning or unusable. Removed from training. (`t2jAtu`) | click | Reviewer · Modal · Reject Record (`C1XTj0`) | Client state |
| 14 · Review a Record — Decision | S / Skip / unsure / Send to someone else. No penalty. (`Pqsfn`) | click | 12 · My Queue — Assigned Records (`aig91`) | Client state |
| 14 · Review a Record — Decision | Save & next record (Enter) (`oM5ID`) | submit | Shared · Success receipt (`KcLF8`) | POST /v1/items/{item_id}/decision |
| 14 · Review a Record — Decision | Flag for adjudication (`VNiNF`) | click | Reviewer · Modal · Flag Conflict (`JWCSK`) | Client state |
| 15 · Blind Second Review | Approve independently / Correct meaning and grammar (`c0uSt3`) | click | 33 · UI States — Modals & Dialogs (`AOxyB`) | Client state |
| 15 · Blind Second Review | Disagree — needs change / Opens a text box for your version (`J7IlNl`) | click | 33 · UI States — Modals & Dialogs (`AOxyB`) | Client state |
| 15 · Blind Second Review | Reject with reason / Not usable as training data (`mhyzO`) | click | Reviewer · Modal · Reject Record (`C1XTj0`) | Client state |
| 15 · Blind Second Review | Submit independent decision (`e9wvBj`) | submit | Reviewer · Blind result (`AK7dA`) | POST /v1/items/{item_id}/decision |
| 17 · Corpus Explorer & Lexicon Browser | Filter Leakage (6.8%) (`L5ePQ`) | click | Shared · Drawer · Advanced Filters (`cLFNj`) | GET /v1/search (extended facets proposed) |
| 17 · Corpus Explorer & Lexicon Browser | Export JSONL (`fIozJ`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 17 · Corpus Explorer & Lexicon Browser | Add Record (`Lbj92`) | click | Annotator · Modal · Add Record (`H5OPj`) | Proposed: POST /api/corpus/records |
| 17 · Corpus Explorer & Lexicon Browser | Search Hindi or Garhwali keywords (e.g. बद्रीनाथ, बरखा)... / Split: All (8,642) / Version: V4 Gold / Dialect: All (`cfVUG`) | click | Shared · Drawer · Advanced Filters (`cLFNj`) | GET /v1/search (extended facets proposed) |
| 17 · Corpus Explorer & Lexicon Browser | Search Hindi or Garhwali keywords (e.g. बद्रीनाथ, बरखा)... (`Mo0mk`) | input / submit | Shared · Search no results (`xW6AG`) | GET /v1/search?q={query} |
| 17 · Corpus Explorer & Lexicon Browser | GBM-0491 / हम कल सुबह बद्रीनाथ धाम जाएँगे। / हमि भोल ब्याळ बद्रीनाथ धाम जाला। / train / v4_gold / 94.2 / Verified / Inspect Drawer → (`uyCxo`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 17 · Corpus Explorer & Lexicon Browser | Inspect Drawer → (`tAjyn`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 17 · Corpus Explorer & Lexicon Browser | GBM-0824 / गाँव में बहुत तेज बारिश हो रही है। / गौं मा भौत तेज बरखा हूणी च। / val / v4_gold / 91.8 / Verified / Inspect Drawer → (`X5tAb`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 17 · Corpus Explorer & Lexicon Browser | Inspect Drawer → (`io9H0`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 17 · Corpus Explorer & Lexicon Browser | GBM-1102 / उसने खाना खा लिया था। / वेन भात खै ले छौ। / train / v3_gold / 88.5 / Approved / Inspect Drawer → (`LRx91`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 17 · Corpus Explorer & Lexicon Browser | Inspect Drawer → (`H4QZ2`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 17 · Corpus Explorer & Lexicon Browser | GBM-1405 / तुम कहाँ जा रहे हो? / तुमि कख जाणा छाँ? / test / v4_gold / 96.0 / Held-out / Inspect Drawer → (`AMAdw`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 17 · Corpus Explorer & Lexicon Browser | Inspect Drawer → (`ilZHX`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 17 · Corpus Explorer & Lexicon Browser | GBM-2018 / यह रास्ता बहुत कठिन है। / यो बाटो भौत औखो च। / train / v4_gold / 89.4 / Verified / Inspect Drawer → (`ZJOGF`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 17 · Corpus Explorer & Lexicon Browser | Inspect Drawer → (`hFe1x`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 17 · Corpus Explorer & Lexicon Browser | GBM-2250 / पेड़ पर मीठे सेब लगे हैं। / रुख पर मीठा सेब लग्यां छन। / train / v2_synth / 72.1 / Flagged Leak / Inspect Drawer → (`sVUfG`) | click | Reviewer · Modal · Flag Conflict (`JWCSK`) | Client state |
| 17 · Corpus Explorer & Lexicon Browser | Inspect Drawer → (`nx42X`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 17 · Corpus Explorer & Lexicon Browser | Showing records 1–25 of 8,642 total bilingual pairs / Previous / Page 1 of 346 / Next (`KDtU8`) | click | 17 · Corpus Explorer & Lexicon Browser (`BzXp2`) | GET /v1/search?page={page} |
| 17 · Corpus Explorer & Lexicon Browser | Previous (`itPwn`) | click | 17 · Corpus Explorer & Lexicon Browser (`BzXp2`) | GET /v1/search?page={page} |
| 17 · Corpus Explorer & Lexicon Browser | Next (`Q0vxe`) | click | 17 · Corpus Explorer & Lexicon Browser (`BzXp2`) | GET /v1/search?page={page} |
| 20 · Grammar Rule Editor & Test Sandbox | Save draft (`ksDz5`) | submit | Shared · Success receipt (`KcLF8`) | Proposed: PUT /api/grammar/{id}/draft |
| 22 · Data Quality Analysis Drill-Down | Save view (`j3RMY`) | submit | Shared · Success receipt (`KcLF8`) | PUT /v1/platform/ui-state/{screen} |
| 23 · Model Playground — Quick Test | Greeting (`Qaxnb`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 23 · Model Playground — Quick Test | Copula (है → छ) (`sUgrR`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 23 · Model Playground — Quick Test | Future tense (`mcLpg`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 23 · Model Playground — Quick Test | Negation (`AngW3`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 23 · Model Playground — Quick Test | Postposition (`lu4XX`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 23 · Model Playground — Quick Test | Long sentence (`GWv8z`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 23 · Model Playground — Quick Test | Speak (`DZwKY`) | click | Shared · Loading (`a5mn1`) | POST /v1/tts |
| 23 · Model Playground — Quick Test | Listen (`eemfm`) | click | Shared · Loading (`a5mn1`) | POST /v1/tts |
| 25 · Compare Checkpoints & Benchmark Evaluation | Trigger Evaluation Run (`q37CR`) | click | Shared · Loading (`a5mn1`) | POST /v1/benchmark/run |
| 25 · Compare Checkpoints & Benchmark Evaluation | Download LaTeX/MD Report (`Lj4o9`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 28 · Quality Gates & Release | Request gate exception (`qhUKv`) | click | Admin · Modal · Gate Override (`NxcBe`) | Client state |
| 29 · Settings & Infrastructure Health | Reload Model Weights (`Nku0J`) | click | Shared · Confirm action (`HawYg`) | Client state |
| 29 · Settings & Infrastructure Health | Flush Server Cache (`xhShZ`) | click | Shared · Confirm action (`HawYg`) | Client state |
| 31 · Admin — User Detail, Roles & Permissions | Reset MFA (`e3OeR`) | click | Shared · Confirm action (`HawYg`) | Proposed: POST /api/admin/users/{id}/mfa-reset |
| 31 · Admin — User Detail, Roles & Permissions | Save changes (`XygO6`) | submit | Shared · Success receipt (`KcLF8`) | Proposed: PATCH /api/admin/users/{id} |
| 33 · UI States — Modals & Dialogs | Srinagariya (Central Standard) (`r2Xxm`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 33 · UI States — Modals & Dialogs | Added missing 'धाम' and morning timing 'ब्याळ' (`kusvK`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 33 · UI States — Modals & Dialogs | Cancel (`tesAu`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client state |
| 33 · UI States — Modals & Dialogs | Submit Correction (Ctrl+Enter) (`nXRp5`) | click | 33 · UI States — Modals & Dialogs (`AOxyB`) | Client state |
| 33 · UI States — Modals & Dialogs | Discard (`n8NHT`) | click | Shared · Confirm action (`HawYg`) | Client state |
| 33 · UI States — Modals & Dialogs | Stop & Transcribe (`Umjl1`) | click | 33 · UI States — Modals & Dialogs (`AOxyB`) | POST /v1/transcribe; browser microphone permission |
| 33 · UI States — Modals & Dialogs | Reviewer 1 correctly used the present continuous Garhwali copula 'हूणी च'. (`eeWEP`) | click | 33 · UI States — Modals & Dialogs (`AOxyB`) | Client state |
| 33 · UI States — Modals & Dialogs | Cancel (`zjmdQ`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client state |
| 33 · UI States — Modals & Dialogs | Confirm & Release to Gold (`t4Pkq`) | click | Admin · Release confirmation (`AeI3j`) | GET /v1/release-preview; promotion endpoint proposed |
| 34 · UI States — Drawers & Inspectors | Auto-replace with 'च' (`m3p28`) | click | Shared · Form ready (`W8d5T`) | Client draft edit; explicit save required |
| 34 · UI States — Drawers & Inspectors | Auto-replace with 'बरखा' (`RwNPn`) | click | Shared · Form ready (`W8d5T`) | Client draft edit; explicit save required |
| 34 · UI States — Drawers & Inspectors | Dismiss (`TBgh8`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client state |
| 34 · UI States — Drawers & Inspectors | Apply All Fixes (`2nbzO`) | click | Shared · Form ready (`W8d5T`) | Client draft edit; explicit save required |
| 34 · UI States — Drawers & Inspectors | Close Drawer (`wr7J0`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client state |
| 34 · UI States — Drawers & Inspectors | Export JSON Audit Record (`PszCe`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 35 · UI States — Toasts, Empty & Loading | Claim 10 More Records (`ep3mn`) | click | 12 · My Queue — Assigned Records (`aig91`) | POST /v1/queue/claim |
| 35 · UI States — Toasts, Empty & Loading | Retry Connection (`pAnQE`) | click | Shared · Loading (`a5mn1`) | GET /health or operation-specific retry |
| 36 · UI States — Review & Adjudication | मि भोळ बजार नि जौंलु। (`IyoSs`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 36 · UI States — Review & Adjudication | Cancel Edit (Esc) (`aWsCP`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client state |
| 36 · UI States — Review & Adjudication | Save & Next (Enter) (`USJP1`) | submit | Shared · Success receipt (`KcLF8`) | POST /v1/items/{item_id}/decision |
| 36 · UI States — Review & Adjudication | Contains severe Hindi leakage and cannot be salvaged by editing. (`QXopb`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 36 · UI States — Review & Adjudication | Cancel (Esc) (`CFluf`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client state |
| 36 · UI States — Review & Adjudication | Confirm Removal (Enter) (`TC7tP`) | click | Shared · Confirm action (`HawYg`) | Client state |
| 36 · UI States — Review & Adjudication | वा रोज सुबेर मंदिर जांदि छ। (`wXBai`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 36 · UI States — Review & Adjudication | Grammar Rule G-12 (Habitual aspect: fem. sg. -दि with copula छ). (`LOH0e`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 36 · UI States — Review & Adjudication | Cancel (`WuId8`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client state |
| 36 · UI States — Review & Adjudication | Submit Final Binding Ruling (`E0DMW`) | submit | Shared · Success receipt (`KcLF8`) | POST /v1/items/{item_id}/decision |
| 37 · UI States — Diagnostics & Release Lock | Export 4 Failure Cases to Staging (`VLQyw`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 37 · UI States — Diagnostics & Release Lock | Close Drill-Down (`PlNnC`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client state |
| 37 · UI States — Diagnostics & Release Lock | Cancel (`WHMCp`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client state |
| 37 · UI States — Diagnostics & Release Lock | Confirm & Lock Release (Permanent) (`pZRHq`) | click | Admin · Release confirmation (`AeI3j`) | GET /v1/release-preview; promotion endpoint proposed |
| 38 · UI States — Import, Blind Reveal & Add Record | Dismiss (`2XSRB`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client state |
| 38 · UI States — Import, Blind Reveal & Add Record | Go to My Queue (8 Pending) → (`ZISBh`) | click | 12 · My Queue — Assigned Records (`aig91`) | GET /v1/search |
| 38 · UI States — Import, Blind Reveal & Add Record | Next Blind Record (Enter) → (`259j5`) | click | 15 · Blind Second Review (`kD6lj`) | POST /v1/queue/claim (stage=independent_second_pass) |
| 38 · UI States — Import, Blind Reveal & Add Record | यहाँ बहुत सुंदर पहाड़ दिखाई दे रहे हैं। (`SkOYb`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 38 · UI States — Import, Blind Reveal & Add Record | याख भौत सुग्घर डांडा दिखणा छन। (`3aQcT`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 38 · UI States — Import, Blind Reveal & Add Record | Cancel (`GXwBX`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client state |
| 38 · UI States — Import, Blind Reveal & Add Record | Save Record to Corpus (`THQPQ`) | click | Annotator · Modal · Add Record (`H5OPj`) | Proposed: POST /api/corpus/records |
| 41 · Dataset Export & Publishing Pipeline | Download Manifest (`79X3Lt`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 41 · Dataset Export & Publishing Pipeline | Freeze & Publish Snapshot (`G4Aw4m`) | click | Admin · Release confirmation (`AeI3j`) | GET /v1/release-preview; promotion endpoint proposed |
| 41 · Dataset Export & Publishing Pipeline | Release Tag & Identifier / v4.2-gold-release-20260911 (`zimGGB`) | click | Admin · Release confirmation (`AeI3j`) | GET /v1/release-preview; promotion endpoint proposed |
| 41 · Dataset Export & Publishing Pipeline | Quality Inclusion Gates / Human Gold Only (2x human verified or adjudicated) / Confidence Score >= 0.85 (exclude unvetted) / Zero Grammar Flags (Chatak 1959 compliant) (`jD7mSA`) | click | Reviewer · Modal · Flag Conflict (`JWCSK`) | Client state |
| 41 · Dataset Export & Publishing Pipeline | Target Export Artifacts / Hugging Face Datasets (.jsonl + manifest) / Fairseq / NLLB TSV (parallel source/target) / CoNLL-U Morphology TSV (POS & Lemmas) / Kaggle 2×T4 Bundle (.tar (`opfvxI`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 41 · Dataset Export & Publishing Pipeline | Run Pre-Flight Leakage Check & Package (`HZBrRi`) | click | Shared · Loading (`a5mn1`) | POST /v1/benchmark/run |
| 41 · Dataset Export & Publishing Pipeline | Download .tar.gz (`pZG9lg`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 41 · Dataset Export & Publishing Pipeline | Download .tar.gz (`oNFXQ7`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 41 · Dataset Export & Publishing Pipeline | v3.2-prod / checkpoint-v3-train / 8,950 pairs / 7,160 / 895 / 895 / ✓ 0.00% Leakage / JSONL, HF / Aug 15, 2026 / Download .tar.gz (`eK9R7v`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 41 · Dataset Export & Publishing Pipeline | Download .tar.gz (`t8HPfE`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 41 · Dataset Export & Publishing Pipeline | v3.0-baseline / pilot-extraction / 5,200 pairs / 4,160 / 520 / 520 / ✓ Passed (0.01%) / JSONL / Jul 28, 2026 / Download .tar.gz (`eylYVl`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 41 · Dataset Export & Publishing Pipeline | Download .tar.gz (`y8NaXg`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 42 · Annotator Preferences & Shortcuts | Reset to Factory Defaults (`54Gd1u`) | click | Shared · Confirm action (`HawYg`) | Client state |
| 42 · Annotator Preferences & Shortcuts | Save Preferences (`GEPyjm`) | submit | Shared · Success receipt (`KcLF8`) | PUT /v1/platform/ui-state/{screen} |
| 42 · Annotator Preferences & Shortcuts | Srinagariya (Standard Literary Garhwali — Pauri/Tehri) (`9Kfix0`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 43 · Translation Guidelines Cheat Sheet (Drawer) | Approve & Commit (Ctrl+Enter) (`mcDZtq`) | submit | Shared · Success receipt (`KcLF8`) | POST /v1/items/{item_id}/decision |
| 43 · Translation Guidelines Cheat Sheet (Drawer) | Listen (Sarvam TTS) (`NqrkXz`) | click | Shared · Loading (`a5mn1`) | POST /v1/tts |
| 43 · Translation Guidelines Cheat Sheet (Drawer) | Flag Issue (`xRr0s1`) | click | Reviewer · Modal · Flag Conflict (`JWCSK`) | Client state |
| 43 · Translation Guidelines Cheat Sheet (Drawer) | Btn Close (`5cM6of`) | click | 04 · Workspace & Project Selector (`mtESy`) | Client state |
| 43 · Translation Guidelines Cheat Sheet (Drawer) | Search guidelines (e.g. ळ, honorifics, postpositions...) (`HWQC81`) | click | Annotator · Drawer · Guidelines (`LzLQs`) | Client state |
| 43 · Translation Guidelines Cheat Sheet (Drawer) | Copy Rule to Review Comment (`CUY12d`) | click | Shared · Copied (`Kvqok`) | Client state |
| 43 · Translation Guidelines Cheat Sheet (Drawer) | Full Grammar Manual (PDF) (`EO0E1U`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 44 · API Keys & Integrations | Test All Connections (`uAxMLK`) | click | Shared · Loading (`a5mn1`) | POST /v1/benchmark/run |
| 44 · API Keys & Integrations | Add New Integration (`cHWMsw`) | click | Shared · Form ready (`W8d5T`) | Proposed: integration configuration API |
| 44 · API Keys & Integrations | Reveal (`3ul3bJ`) | click | Admin · One-time key reveal (`AFCT0`) | Proposed: POST /api/auth/api-keys (new secrets only) |
| 44 · API Keys & Integrations | Copy (`al0vdb`) | click | Shared · Copied (`Kvqok`) | Clipboard API |
| 44 · API Keys & Integrations | Rotate (`6gEA3b`) | click | Admin · Modal · Create Key (`hN9BG`) | Client state |
| 44 · API Keys & Integrations | Reveal (`pHYsqY`) | click | Admin · One-time key reveal (`AFCT0`) | Proposed: POST /api/auth/api-keys (new secrets only) |
| 44 · API Keys & Integrations | Check (`X10afS`) | click | Shared · Loading (`a5mn1`) | GET /health or operation-specific retry |
| 44 · API Keys & Integrations | Manage (`r3rXcW`) | click | Shared · Form ready (`W8d5T`) | Proposed: integration configuration API |
| 44 · API Keys & Integrations | Add Webhook Endpoint (`DgUKJY`) | click | Shared · Form ready (`W8d5T`) | Proposed: integration configuration API |
| 44 · API Keys & Integrations | Generate key (`zfZO0`) | click | Admin · Modal · Create Key (`hN9BG`) | Client state |
| 44 · API Keys & Integrations | Revoke key (`PbvKF`) | click | Admin · Modal · Revoke API Key (`oBZHE`) | Client state |
| 45 · System Copilot & Data Reviewer Assistant | Clear Conversation (`Jptf99`) | click | Shared · Confirm action (`HawYg`) | Client state |
| 45 · System Copilot & Data Reviewer Assistant | Export Log (`QogoeE`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 45 · System Copilot & Data Reviewer Assistant | Does record #GWH-0842 violate retroflex 'ळ' rule? (`QuV1dF`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 45 · System Copilot & Data Reviewer Assistant | Explain difference between 'तैं' and 'कु' (`ekmhVE`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 45 · System Copilot & Data Reviewer Assistant | Why did model v4 outperform v3 in BLEU? (`k1DHs4`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 45 · System Copilot & Data Reviewer Assistant | How do I prompt the model for Garhwali folk songs? (`JlojKj`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 45 · System Copilot & Data Reviewer Assistant | When should I route a record to Adjudication? (`nHxtX2`) | submit | 16 · Adjudication Desk (`uD6lb`) | POST /v1/items/{item_id}/adjudicate |
| 45 · System Copilot & Data Reviewer Assistant | Approve in Queue (`5dGArk`) | submit | Shared · Success receipt (`KcLF8`) | POST /v1/items/{item_id}/decision |
| 45 · System Copilot & Data Reviewer Assistant | Listen TTS (`WASIdA`) | click | Shared · Loading (`a5mn1`) | POST /v1/tts |
| 45 · System Copilot & Data Reviewer Assistant | Send Query (`ccH98K`) | submit | Shared · Service unavailable (`mPwQC`) | Proposed: copilot API |
| 45 · System Copilot & Data Reviewer Assistant | Open in Annotation Studio (`JO01kh`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | GET /task |
| 45 · System Copilot & Data Reviewer Assistant | View Chatak Cheat Sheet (Drawer) (`L3HqBe`) | click | Annotator · Drawer · Guidelines (`LzLQs`) | Client state |
| 45 · System Copilot & Data Reviewer Assistant | Test in Model Playground (`CcuUZi`) | click | 23 · Model Playground — Quick Test (`u0KugW`) | Client navigation |
| 46 · Himalayan Voice & Folk Song Studio (STT / TTS / Jagar Audio) | Import Oral Audio File (`pAbBKG`) | click | 07 · Import Upload — Empty, Progress, Success & Failure (`zgwSO`) | Proposed: POST /api/imports |
| 46 · Himalayan Voice & Folk Song Studio (STT / TTS / Jagar Audio) | Record New Elder Oral Session (`YioWTv`) | click | 33 · UI States — Modals & Dialogs (`AOxyB`) | POST /v1/transcribe; browser microphone permission |
| 46 · Himalayan Voice & Folk Song Studio (STT / TTS / Jagar Audio) | Commit to Oral Archive (`v4LKVg`) | click | Shared · Form ready (`W8d5T`) | Proposed: archive consent and metadata API |
| 46 · Himalayan Voice & Folk Song Studio (STT / TTS / Jagar Audio) | Tag Herbal/Lore (`HijwjL`) | click | Shared · Form ready (`W8d5T`) | Proposed: archive consent and metadata API |
| 46 · Himalayan Voice & Folk Song Studio (STT / TTS / Jagar Audio) | Export Master Audio (.wav) (`TqjgFk`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 46 · Himalayan Voice & Folk Song Studio (STT / TTS / Jagar Audio) | Listen Pronunciation (`cwIrEn`) | click | Shared · Loading (`a5mn1`) | POST /v1/tts |
| 47 · Himalayan Computer Vision & Manuscript OCR (Birch-Bark & Aipan Art) | Upload Manuscript Scan (`iv64IB`) | click | 07 · Import Upload — Empty, Progress, Success & Failure (`zgwSO`) | Proposed: POST /api/imports |
| 47 · Himalayan Computer Vision & Manuscript OCR (Birch-Bark & Aipan Art) | Run OCR & Art Vectorizer (`gVvWMJ`) | click | Shared · Service unavailable (`mPwQC`) | Proposed: OCR service API |
| 47 · Himalayan Computer Vision & Manuscript OCR (Birch-Bark & Aipan Art) | Add to Training Corpus (`I8d3U5`) | click | Annotator · Modal · Add Record (`H5OPj`) | Proposed: POST /api/corpus/records |
| 47 · Himalayan Computer Vision & Manuscript OCR (Birch-Bark & Aipan Art) | Inspect Glyphs (`4uHdjM`) | click | Shared · Service unavailable (`mPwQC`) | Proposed: OCR service API |
| 47 · Himalayan Computer Vision & Manuscript OCR (Birch-Bark & Aipan Art) | Export SVG & High-Res PNG (`0BO74I`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 47 · Himalayan Computer Vision & Manuscript OCR (Birch-Bark & Aipan Art) | Explore Heritage Flora Catalog (`7vgaWT`) | click | Shared · Service unavailable (`mPwQC`) | Proposed: OCR service API |
| 48 · About the Founder & Mission (About Me) | Open Playground (`NULsb3`) | click | 01 · Public Landing Page (`ADvBdk`) | Client public demo navigation |
| 48 · About the Founder & Mission (About Me) | Download Research Curriculum Vitae (`XWQONW`) | input / submit | Shared · Search no results (`xW6AG`) | GET /v1/search?q={query} |
| 49 · Contact Us & Community Research Inquiries | Open Playground (`84jZhX`) | click | 01 · Public Landing Page (`ADvBdk`) | Client public demo navigation |
| 49 · Contact Us & Community Research Inquiries | Your Full Name / Dr. Rajeshwar Semwal (`lsvgnl`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 49 · Contact Us & Community Research Inquiries | Email Address / r.semwal@hnbgu.ac.in (`G7BiWY`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 49 · Contact Us & Community Research Inquiries | Affiliation / University / Village / Department of Linguistics, HNB Garhwal University, Srinagar (`j7x0sT`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 49 · Contact Us & Community Research Inquiries | Proposed Collaboration or Linguistic Query / We have 40 hours of recorded folk oral songs from Chamoli elders and would like to integrate them into कafal AI's STT corpus... (`cpeNY4`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 49 · Contact Us & Community Research Inquiries | Submit Collaboration Proposal (`VveeRh`) | submit | Shared · Success receipt (`KcLF8`) | Proposed: access request / contact API |
| 50 · Cultural AI Manifesto & Dialect Heritage Guide | Open Playground (`JorPxv`) | click | 01 · Public Landing Page (`ADvBdk`) | Client public demo navigation |
| 50 · Cultural AI Manifesto & Dialect Heritage Guide | Read Linguistic Specification (PDF) (`P1xpLI`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 51 · Open Research, Models & Dataset Releases | Open Playground (`wo4SD1`) | click | 01 · Public Landing Page (`ADvBdk`) | Client public demo navigation |
| 51 · Open Research, Models & Dataset Releases | MODEL & CHECKPOINT / BASE ARCHITECTURE / BENCHMARKS / ACTIONS (`prl7be`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 51 · Open Research, Models & Dataset Releases | Weights (1.2G) (`KnUSb1`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 51 · Open Research, Models & Dataset Releases | HF Card (`VFmMBn`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 51 · Open Research, Models & Dataset Releases | Weights (980M) (`34sKi4`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 51 · Open Research, Models & Dataset Releases | HF Card (`bSl57m`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 51 · Open Research, Models & Dataset Releases | API Specs (`Aesdhm`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 51 · Open Research, Models & Dataset Releases | OCR Pipeline (`jcv7TV`) | click | Shared · Service unavailable (`mPwQC`) | Proposed: OCR service API |
| 51 · Open Research, Models & Dataset Releases | Download Complete Corpus (.tar.gz, 48 MB) (`8Knlvb`) | click | Shared · Artifact download (`AzYPa`) | Proposed: artifact manifest / authorized download URL |
| 51 · Open Research, Models & Dataset Releases | Copy BibTeX (`1S0CA4`) | click | Shared · Copied (`Kvqok`) | Clipboard API |
| 52 · Unified Settings Command Center & Multi-Role Hub | Profile & Bio / VK (`s52Tab1`) | click | 42 · Annotator Preferences & Shortcuts (`gqXBwf`) | Client navigation |
| 52 · Unified Settings Command Center & Multi-Role Hub | Reviewer Preferences (`s52Tab2`) | click | 53 · Settings — Reviewer Workstation & Explorer Hub States (`s53Set`) | Client navigation |
| 52 · Unified Settings Command Center & Multi-Role Hub | API Keys & Integrations (`s52Tab3`) | click | 24 · Model Playground — Version & Decoding Controls (`NavVx`) | Client navigation |
| 52 · Unified Settings Command Center & Multi-Role Hub | Security & Roles (`s52Tab4`) | click | 44 · API Keys & Integrations (`3JsBzY`) | Client navigation |
| 52 · Unified Settings Command Center & Multi-Role Hub | Infrastructure Health (`s52Tab5`) | click | 31 · Admin — User Detail, Roles & Permissions (`BY1P4`) | Client navigation |
| 52 · Unified Settings Command Center & Multi-Role Hub | Explorer Hub (`s52Tab6`) | click | 29 · Settings & Infrastructure Health (`PtHQN`) | Client navigation |
| 52 · Unified Settings Command Center & Multi-Role Hub | Native Dialect & Standard Competence / Srinagariya (Literary Standard · Chatak 1959) ▾ (`s52Field1`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 52 · Unified Settings Command Center & Multi-Role Hub | Srinagariya (Literary Standard · Chatak 1959) ▾ (`s52Inp1`) | change | Shared · Form ready (`W8d5T`) | Client state; preserve draft and selection |
| 52 · Unified Settings Command Center & Multi-Role Hub | Cultural Heritage Bio & Research Mission / Founder & lead AI researcher building the open-source Devanagari foundation model for Garhwali and Himalayan oral heritage. (`s52Field2`) | input / submit | Shared · Search no results (`xW6AG`) | GET /v1/search?q={query} |
| 52 · Unified Settings Command Center & Multi-Role Hub | Save Profile Changes (`s52SaveBtn`) | submit | Shared · Success receipt (`KcLF8`) | PUT /v1/platform/ui-state/{screen} |
| 53 · Settings — Reviewer Workstation & Explorer Hub States | Edit reviewer preferences (`cAhlh`) | click | 42 · Annotator Preferences & Shortcuts (`gqXBwf`) | Client state |
| C · Contributor studio sidebar | Today (`hUML9`) | click | 05 · Today Dashboard (`CZp0r`) | Client navigation |
| C · Contributor studio sidebar | Annotation studio (`yzjnW`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client navigation |
| C · Contributor studio sidebar | History (`GTQno`) | click | 10 · Annotation Studio — Collaboration & History (`IefIi`) | Client navigation |
| C · Contributor studio sidebar | Voice studio (`S3VTcV`) | click | 46 · Himalayan Voice & Folk Song Studio (STT / TTS / Jagar Audio) (`DnsmYl`) | Client navigation |
| C · Contributor studio sidebar | Manuscripts & OCR (`OaAtw`) | click | 47 · Himalayan Computer Vision & Manuscript OCR (Birch-Bark & Aipan Art) (`my70xR`) | Client navigation |
| C · Contributor studio sidebar | Guidelines (`umJmt`) | click | 43 · Translation Guidelines Cheat Sheet (Drawer) (`YVCuxn`) | Client navigation |
| C · Contributor studio sidebar | Preferences (`I6a0n`) | click | 42 · Annotator Preferences & Shortcuts (`gqXBwf`) | Client navigation |
| C · Linguistic review sidebar | My review queue (`CDuvQ`) | click | 11 · My Review Queue — Overview (`rk2a1`) | Client navigation |
| C · Linguistic review sidebar | Assigned records (`Qmfhd`) | click | 12 · My Queue — Assigned Records (`aig91`) | Client navigation |
| C · Linguistic review sidebar | Decision desk (`CnRps`) | click | 14 · Review a Record — Decision (`dKIOK`) | Client navigation |
| C · Linguistic review sidebar | Blind second review (`XjcFK`) | click | 15 · Blind Second Review (`kD6lj`) | Client navigation |
| C · Linguistic review sidebar | Adjudication (`MDzPh`) | click | 16 · Adjudication Desk (`uD6lb`) | Client navigation |
| C · Linguistic review sidebar | Corpus & lexicon (`VvWgg`) | click | 17 · Corpus Explorer & Lexicon Browser (`BzXp2`) | Client navigation |
| C · Linguistic review sidebar | Morphology (`y3Pxh8`) | click | 18 · Lexical Morphology Workbench (`hxMXm`) | Client navigation |
| C · Linguistic review sidebar | Grammar rules (`Bo62w`) | click | 19 · Grammar Rules Library (`w2mJXO`) | Client navigation |
| C · Linguistic review sidebar | Preferences (`L8yWp5`) | click | 53 · Settings — Reviewer Workstation & Explorer Hub States (`s53Set`) | Client navigation |
| C · Admin & infrastructure sidebar | Import data (`p7aZ4v`) | click | 06 · Import Data — File Preview (`bMFyR`) | Client navigation |
| C · Admin & infrastructure sidebar | Corpus analytics (`pERdS`) | click | 21 · Corpus Analytics Overview (`RttfZ`) | Client navigation |
| C · Admin & infrastructure sidebar | Quality & releases (`N50lvd`) | click | 28 · Quality Gates & Release (`bgcni`) | Client navigation |
| C · Admin & infrastructure sidebar | Model playground (`bdQdg`) | click | 23 · Model Playground — Quick Test (`u0KugW`) | Client navigation |
| C · Admin & infrastructure sidebar | Benchmarks (`Vh1BG`) | click | 25 · Compare Checkpoints & Benchmark Evaluation (`Bxx3J`) | Client navigation |
| C · Admin & infrastructure sidebar | Users & permissions (`HqezH`) | click | 30 · Admin — Users & Invitations (`LoXLn`) | Client navigation |
| C · Admin & infrastructure sidebar | Audit log (`EuXd2`) | click | 32 · Admin — Audit Log & Security (`kbSkp`) | Client navigation |
| C · Admin & infrastructure sidebar | Export dataset (`sGCzx`) | click | 41 · Dataset Export & Publishing Pipeline (`mXfXGu`) | Client navigation |
| C · Admin & infrastructure sidebar | Keys & integrations (`MrS3j`) | click | 44 · API Keys & Integrations (`3JsBzY`) | Client navigation |
| C · Admin & infrastructure sidebar | System health (`O0V0ne`) | click | 29 · Settings & Infrastructure Health (`PtHQN`) | Client navigation |
| Reviewer · Modal · Reject Record | Reason * ▾ (`VyafX`) | input/change | Reviewer · Modal · Reject Record (`C1XTj0`) | Client validation |
| Reviewer · Modal · Reject Record | Unnatural phrasing / Grammar error / Incorrect dialect tag (`PqEXg`) | input/change | Reviewer · Modal · Reject Record (`C1XTj0`) | Client validation |
| Reviewer · Modal · Reject Record | Hallucination / Offensive content (`F7NdD`) | input/change | Reviewer · Modal · Reject Record (`C1XTj0`) | Client validation |
| Reviewer · Modal · Reject Record | Comment (optional) (`g4jLU`) | input/change | Reviewer · Modal · Reject Record (`C1XTj0`) | Client validation |
| Reviewer · Modal · Reject Record | Cancel (`xnx0r`) | click | 14 · Review a Record — Decision (`dKIOK`) | Client state |
| Reviewer · Modal · Reject Record | Confirm rejection (`RtNd3`) | click | Shared · Success receipt (`KcLF8`) | POST /v1/items/{item_id}/decision |
| Reviewer · Modal · Flag Conflict | Conflict category * ▾ (`TW1uE`) | input/change | Reviewer · Modal · Flag Conflict (`JWCSK`) | Client validation |
| Reviewer · Modal · Flag Conflict | Rationale * (`jFUrS`) | input/change | Reviewer · Modal · Flag Conflict (`JWCSK`) | Client validation |
| Reviewer · Modal · Flag Conflict | Suggested translation (optional) (`HxcLR`) | input/change | Reviewer · Modal · Flag Conflict (`JWCSK`) | Client validation |
| Reviewer · Modal · Flag Conflict | Cancel (`txrDI`) | click | 14 · Review a Record — Decision (`dKIOK`) | Client state |
| Reviewer · Modal · Flag Conflict | Send to adjudication (`YKYOO`) | click | Shared · Success receipt (`KcLF8`) | Proposed: POST /api/review/escalate |
| Admin · Modal · Delete Rule | Affected records: loading… (`GPlnk`) | input/change | Admin · Modal · Delete Rule (`MFG3B`) | Client validation |
| Admin · Modal · Delete Rule | Justification * (`Z3fZp`) | input/change | Admin · Modal · Delete Rule (`MFG3B`) | Client validation |
| Admin · Modal · Delete Rule | Type DEPRECATE * (`U2mZm`) | input/change | Admin · Modal · Delete Rule (`MFG3B`) | Client validation |
| Admin · Modal · Delete Rule | Cancel (`CUK6G`) | click | 20 · Grammar Rule Editor & Test Sandbox (`uAx3D`) | Client state |
| Admin · Modal · Delete Rule | Confirm deprecation (`oQDf8`) | click | Shared · Success receipt (`KcLF8`) | Proposed: POST /api/grammar/{id}/deprecate |
| Admin · Modal · Revoke API Key | Key: corpus-export • last used recently (`Y6ck1`) | input/change | Admin · Modal · Revoke API Key (`oBZHE`) | Client validation |
| Admin · Modal · Revoke API Key | Type REVOKE * (`b1mvr`) | input/change | Admin · Modal · Revoke API Key (`oBZHE`) | Client validation |
| Admin · Modal · Revoke API Key | Cancel (`dkK7f`) | click | 44 · API Keys & Integrations (`3JsBzY`) | Client state |
| Admin · Modal · Revoke API Key | Revoke key (`pLDaS`) | click | Shared · Success receipt (`KcLF8`) | Proposed: DELETE /api/auth/api-keys/{id} |
| Admin · Modal · Gate Override | Gate and impact * (`T2p7nj`) | input/change | Admin · Modal · Gate Override (`NxcBe`) | Client validation |
| Admin · Modal · Gate Override | Mandatory justification * (`b66x3E`) | input/change | Admin · Modal · Gate Override (`NxcBe`) | Client validation |
| Admin · Modal · Gate Override | Admin reauthentication / passkey * (`wda23`) | input/change | Admin · Modal · Gate Override (`NxcBe`) | Client validation |
| Admin · Modal · Gate Override | Cancel (`EdFYW`) | click | 28 · Quality Gates & Release (`bgcni`) | Client state |
| Admin · Modal · Gate Override | Review exception request (`rio0S`) | click | Admin · Release blocked (`c7HyI`) | Proposed: POST /api/releases/exception-requests |
| Annotator · Modal · Add Record | Hindi source * (`JPR2J`) | input/change | Annotator · Modal · Add Record (`H5OPj`) | Client validation |
| Annotator · Modal · Add Record | Garhwali translation * (`X4RGF`) | input/change | Annotator · Modal · Add Record (`H5OPj`) | Client validation |
| Annotator · Modal · Add Record | Dialect *: Srinagariya / Tihriyali / Salani / Rathi (`aXECi`) | input/change | Annotator · Modal · Add Record (`H5OPj`) | Client validation |
| Annotator · Modal · Add Record | Domain *: Everyday / Folklore / Legal / Agricultural (`zXJof`) | input/change | Annotator · Modal · Add Record (`H5OPj`) | Client validation |
| Annotator · Modal · Add Record | Reference citation and source rights * (`xBygD`) | input/change | Annotator · Modal · Add Record (`H5OPj`) | Client validation |
| Annotator · Modal · Add Record | Cancel (`gOc5m`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client state |
| Annotator · Modal · Add Record | Save to staging (`HuR5b`) | click | Shared · Success receipt (`KcLF8`) | Proposed: POST /api/corpus/records |
| Admin · Modal · Invite User | Email address * (`AiWw5`) | input/change | Admin · Modal · Invite User (`UybRb`) | Client validation |
| Admin · Modal · Invite User | Role *: Annotator / Reviewer / Adjudicator / Admin (`TwrUx`) | input/change | Admin · Modal · Invite User (`UybRb`) | Client validation |
| Admin · Modal · Invite User | Dialect proficiency * (`nqo86`) | input/change | Admin · Modal · Invite User (`UybRb`) | Client validation |
| Admin · Modal · Invite User | Daily quota * (`n5a1bS`) | input/change | Admin · Modal · Invite User (`UybRb`) | Client validation |
| Admin · Modal · Invite User | Cancel (`TelGc`) | click | 30 · Admin — Users & Invitations (`LoXLn`) | Client state |
| Admin · Modal · Invite User | Send invitation (`TNibw`) | click | Shared · Success receipt (`KcLF8`) | Proposed: POST /api/admin/invitations |
| Admin · Modal · Create Key | Key name * (`tSADC`) | input/change | Admin · Modal · Create Key (`hN9BG`) | Client validation |
| Admin · Modal · Create Key | Scopes: Read corpus / Inference / Write staging (`HUIvA`) | input/change | Admin · Modal · Create Key (`hN9BG`) | Client validation |
| Admin · Modal · Create Key | Rate limit tier * (`YVAEM`) | input/change | Admin · Modal · Create Key (`hN9BG`) | Client validation |
| Admin · Modal · Create Key | Cancel (`PFTU9`) | click | 44 · API Keys & Integrations (`3JsBzY`) | Client state |
| Admin · Modal · Create Key | Create key (`JLa7A`) | click | Admin · One-time key reveal (`AFCT0`) | Proposed: POST /api/auth/api-keys |
| Reviewer · Drawer · Record Lineage | Close (`tfVaB`) | click | 12 · My Queue — Assigned Records (`aig91`) | Client state |
| Annotator · Drawer · Guidelines | Search orthography, postpositions, pronouns… (`dZxhM`) | input / submit | Shared · Search no results (`xW6AG`) | GET /v1/search?q={query} |
| Annotator · Drawer · Guidelines | Back to annotation (`Q6EFgA`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client state |
| Shared · Drawer · Advanced Filters | Clear all filters (`hpXSn`) | click | 12 · My Queue — Assigned Records (`aig91`) | Client state |
| Shared · Drawer · Advanced Filters | Apply filters (`rv0XY`) | click | 12 · My Queue — Assigned Records (`aig91`) | GET /v1/search (dialect/date/confidence filters proposed) |
| Reviewer · Drawer · Blind-safe Lineage | Submit an independent decision before seeing outcomes. (`CTIcR`) | click | 15 · Blind Second Review (`kD6lj`) | Client navigation |
| Reviewer · Drawer · Blind-safe Lineage | Return to blind review (`ckoCz`) | click | 15 · Blind Second Review (`kD6lj`) | Client state |
| Public · Language options | Apply languages (`Ow97e`) | click | Public · Demo ready (`NQFgg`) | Client state |
| Public · Demo ready | Translate (`Y5zPMV`) | click | Public · Inference loading (`Hg6TU`) | Client state |
| Public · Inference loading | Cancel (`JkqFV`) | click | Public · Demo ready (`NQFgg`) | Client state |
| Public · Inference result | Copy translation (`bLHR1`) | click | Shared · Copied (`Kvqok`) | Client state |
| Shared · Request failed | Retry (`H5ylB4`) | click | Shared · Loading (`a5mn1`) | Client state |
| Shared · Loading | Cancel (`pOvh0`) | click | 12 · My Queue — Assigned Records (`aig91`) | Client state |
| Reviewer · Queue empty | Return to overview (`FMMxF`) | click | 11 · My Review Queue — Overview (`rk2a1`) | Client state |
| Reviewer · Adjudication empty | Open review queue (`nWMZ8`) | click | 11 · My Review Queue — Overview (`rk2a1`) | Client state |
| Shared · Search no results | Clear all filters (`PwMID`) | click | 12 · My Queue — Assigned Records (`aig91`) | Client state |
| Shared · Success receipt | Return to workspace (`I5slj`) | click | 04 · Workspace & Project Selector (`mtESy`) | Client state |
| Shared · Copied | Close (`VICPR`) | click | 01 · Public Landing Page (`ADvBdk`) | Client state |
| Admin · One-time key reveal | Copy key (`VfF3C`) | click | Shared · Copied (`Kvqok`) | Client state |
| Admin · Release blocked | Review quality gates (`a3H5Z`) | click | 27 · Quality Gate Configuration (`oSsFD`) | Client state |
| Shared · Permission denied | Choose workspace (`c7qt3`) | click | 04 · Workspace & Project Selector (`mtESy`) | Client state |
| Shared · Session expired | Sign in (`JmtNe`) | click | 02 · Sign In (`DjcyY`) | Client state |
| Shared · Concurrent edit | Reload latest record (`lQtEB`) | click | 14 · Review a Record — Decision (`dKIOK`) | Client state |
| Shared · Unsaved changes | Keep editing (`owuMW`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | Client state |
| Reviewer · Blind result | Open adjudication (`K3y06S`) | click | 16 · Adjudication Desk (`uD6lb`) | Client state |
| Shared · Service unavailable | Return to workspace (`DnJnj`) | click | 04 · Workspace & Project Selector (`mtESy`) | Client state |
| Shared · Selection updated | Review bulk action (`VZoV5`) | click | Reviewer · Modal · Bulk decision (`h2jNqg`) | Client state |
| Reviewer · Modal · Bulk decision | Confirm selected records (`CnOab`) | click | Shared · Success receipt (`KcLF8`) | Proposed: POST /api/review/bulk-decision |
| Reviewer · Modal · Bulk decision | Cancel (`rvalg`) | click | 13 · Review Queue — Filters, Bulk Actions & SLA (`LPAFV`) | Client state |
| Shared · Form ready | Save changes (`sFwgA`) | click | Shared · Success receipt (`KcLF8`) | Proposed: operation-specific write endpoint |
| Shared · Form error | Return to form (`yKGD2`) | click | Shared · Form ready (`W8d5T`) | Client state |
| Shared · Partial completion | Retry failed items (`W1IMjF`) | click | Shared · Loading (`a5mn1`) | Proposed: operation-specific retry endpoint |
| Admin · Release confirmation | Review gate evidence (`FEOy8`) | click | 28 · Quality Gates & Release (`bgcni`) | GET /v1/release-preview |
| Shared · Toast gallery | Dismiss (`PGj7G`) | click | 04 · Workspace & Project Selector (`mtESy`) | Client state |
| Shared · Focus and control states | Focused action (`BZcOT`) | click | Shared · Success receipt (`KcLF8`) | Client state |
| Public · Mobile menu | Contributor portal (`x6xNYe`) | click | 02 · Sign In (`DjcyY`) | Client navigation |
| Public · Mobile menu | Interactive demo (`HC4xG`) | click | 01 · Public Landing Page (`ADvBdk`) | Client state |
| Public · Mobile menu | Technology (`mhHWJ`) | click | landing-workflow (`ek3fE`) | Client state |
| Public · Mobile menu | Corpus & dialects (`wPRxh`) | click | 50 · Cultural AI Manifesto & Dialect Heritage Guide (`c7JO3W`) | Client state |
| Public · Mobile menu | Benchmarks (`LwjZa`) | click | 51 · Open Research, Models & Dataset Releases (`ez15rV`) | Client state |
| Public · Mobile menu | Cultural manifesto (`nkbvS`) | click | 50 · Cultural AI Manifesto & Dialect Heritage Guide (`c7JO3W`) | Client state |
| Public · Mobile menu | Open data (`uxRFU`) | click | 51 · Open Research, Models & Dataset Releases (`ez15rV`) | Client state |
| A · Public landing · Mobile 375 | Menu (`JmV4Z`) | click | Public · Mobile menu (`MkTIn`) | Client state |
| A · Public landing · Mobile 375 | Become a contributor (`fdPt9`) | click | 03 · Request Access & Account Setup (`miCII`) | Client state |
| A · Public landing · Mobile 375 | Hindi ▾ (`ZuwHQ`) | click | Public · Language options (`zHy4W`) | Client state |
| A · Public landing · Mobile 375 | Garhwali · Srinagariya ▾ (`IUzVS`) | click | Public · Language options (`zHy4W`) | Client state |
| A · Public landing · Mobile 375 | Translate (`K6fUJs`) | click | Public · Inference loading (`Hg6TU`) | POST /v1/translate |
| A · Public landing · Mobile 375 | Learn more (`UHUqS`) | click | 03 · Request Access & Account Setup (`miCII`) | Client state |
| A · Public landing · Mobile 375 | Learn more (`aRXdn`) | click | 03 · Request Access & Account Setup (`miCII`) | Client state |
| A · Public landing · Mobile 375 | Learn more (`Dc9ZB`) | click | 03 · Request Access & Account Setup (`miCII`) | Client state |
| A · Public landing · Mobile 375 | Learn more (`e8dgnX`) | click | 03 · Request Access & Account Setup (`miCII`) | Client state |
| A · Public landing · Mobile 375 | Learn more (`woBl8`) | click | 51 · Open Research, Models & Dataset Releases (`ez15rV`) | Client state |
| A · Public landing · Mobile 375 | Explore the studio (`jlPxr`) | click | 02 · Sign In (`DjcyY`) | Client state |
| A · Public landing · Mobile 375 | Explore the studio (`LrCHJ`) | click | 02 · Sign In (`DjcyY`) | Client state |
| A · Public landing · Mobile 375 | Explore evaluation reports (`q9iRu`) | click | 51 · Open Research, Models & Dataset Releases (`ez15rV`) | GET /v1/benchmarks/reports |
| A · Public landing · Mobile 375 | Join the contributor community (`LVljb`) | click | 03 · Request Access & Account Setup (`miCII`) | Client state |
| A · Public landing · Mobile 375 | Founder & mission (`U67l1c`) | click | 48 · About the Founder & Mission (About Me) (`cTAu1c`) | Client state |
| A · Public landing · Mobile 375 | Contact (`wYkK7`) | click | 49 · Contact Us & Community Research Inquiries (`fQqZ3G`) | Client state |
| A · Public landing · Mobile 375 | Cultural manifesto (`aSKc7`) | click | 50 · Cultural AI Manifesto & Dialect Heritage Guide (`c7JO3W`) | Client state |
| A · Public landing · Mobile 375 | Models, data & licenses (`h3fplq`) | click | 51 · Open Research, Models & Dataset Releases (`ez15rV`) | Client state |
| C · Reviewer decision · Mobile 375 | Open navigation (`cOqb5`) | click | Public · Mobile menu (`MkTIn`) | Client state |
| C · Reviewer decision · Mobile 375 | Approve (`AFY13`) | click | Shared · Form ready (`W8d5T`) | Client state |
| C · Reviewer decision · Mobile 375 | Suggest correction (`FNZL9`) | click | Shared · Form ready (`W8d5T`) | Client state |
| C · Reviewer decision · Mobile 375 | Reject (`myVSp`) | click | Reviewer · Modal · Reject Record (`C1XTj0`) | Client state |
| C · Reviewer decision · Mobile 375 | View provenance (`uaOXs`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Client state |
| C · Reviewer decision · Reflow 320 | Open navigation (`kJK6p`) | click | Public · Mobile menu (`MkTIn`) | Client state |
| C · Reviewer decision · Reflow 320 | Approve (`T2hwK`) | click | Shared · Form ready (`W8d5T`) | Client state |
| C · Reviewer decision · Reflow 320 | Suggest correction (`k2nd8A`) | click | Shared · Form ready (`W8d5T`) | Client state |
| C · Reviewer decision · Reflow 320 | Reject (`isujE`) | click | Reviewer · Modal · Reject Record (`C1XTj0`) | Client state |
| C · Reviewer decision · Reflow 320 | View provenance (`D0KX7`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Client state |
| Shared · Confirm action | Cancel (`ZGxbn`) | click | 04 · Workspace & Project Selector (`mtESy`) | Client state |
| Shared · Confirm action | Confirm action (`Ej2y5`) | click | Shared · Success receipt (`KcLF8`) | Proposed: operation-specific write endpoint |
| Reviewer · Mobile navigation | My queue (`yBHqS`) | click | 11 · My Review Queue — Overview (`rk2a1`) | Client state |
| Reviewer · Mobile navigation | Blind second review (`d7AepF`) | click | 15 · Blind Second Review (`kD6lj`) | Client state |
| Reviewer · Mobile navigation | Adjudication (`I16P8d`) | click | 16 · Adjudication Desk (`uD6lb`) | Client state |
| Reviewer · Mobile navigation | Preferences (`wf2rL`) | click | 53 · Settings — Reviewer Workstation & Explorer Hub States (`s53Set`) | Client state |
| Admin · Settings tabs and permissions | Profile and dialect (`slyxH`) | click | 42 · Annotator Preferences & Shortcuts (`gqXBwf`) | Client state |
| Admin · Settings tabs and permissions | Reviewer preferences (`jn88o`) | click | 53 · Settings — Reviewer Workstation & Explorer Hub States (`s53Set`) | Client state |
| Admin · Settings tabs and permissions | Model configuration (`o3xJj`) | click | 24 · Model Playground — Version & Decoding Controls (`NavVx`) | Client state |
| Admin · Settings tabs and permissions | Integrations (`a7oz7s`) | click | 44 · API Keys & Integrations (`3JsBzY`) | Client state |
| Admin · Settings tabs and permissions | User permissions (`mOYEW`) | click | 31 · Admin — User Detail, Roles & Permissions (`BY1P4`) | Client state |
| Admin · Settings tabs and permissions | Infrastructure health (`FraZB`) | click | 29 · Settings & Infrastructure Health (`PtHQN`) | Client state |
| Shared · Artifact download | Download artifact (`v2POQ`) | click | Shared · Success receipt (`KcLF8`) | Proposed: server-validated operation |
| Public · Password recovery | Send recovery link (`h0g9pZ`) | click | Shared · Success receipt (`KcLF8`) | Proposed: server-validated operation |
| Public · SSO callback | Back to sign-in (`QmwGe`) | click | 02 · Sign In (`DjcyY`) | Proposed: server-validated operation |
| Public · Access request receipt | Return home (`Nd8km`) | click | 01 · Public Landing Page (`ADvBdk`) | Proposed: server-validated operation |
| 02 · Sign In | Sign in (`NOC8M`) | click | 04 · Workspace & Project Selector (`mtESy`) | Proposed: POST /api/auth/signin |
| 02 · Sign In | ☑ Remember this device / Forgot password? (`ma6Ci`) | click | Public · Password recovery (`s2DeDC`) | Client navigation |
| 03 · Request Access & Account Setup | Request access / Accounts are invitation-based so corpus provenance remains attributable. (`asprs`) | click | 03 · Request Access & Account Setup (`miCII`) | Client navigation |
| 04 · Workspace & Project Selector | Create project (`uCh0O`) | click | Shared · Form ready (`W8d5T`) | Proposed: POST /api/projects |
| 04 · Workspace & Project Selector | Open workspace (`kJ91L`) | click | 05 · Today Dashboard (`CZp0r`) | Client authorized workspace navigation |
| 04 · Workspace & Project Selector | Open workspace (`z1fGi`) | click | 11 · My Review Queue — Overview (`rk2a1`) | Client authorized workspace navigation |
| 05 · Today Dashboard | Start reviewing → (`D404J`) | click | 09 · Annotation Studio — Core Translation (`Q5hL8V`) | GET /task |
| 06 · Import Data — File Preview | ✓ / Upload file (`hbi9X`) | click | 07 · Import Upload — Empty, Progress, Success & Failure (`zgwSO`) | Client navigation |
| 06 · Import Data — File Preview | 2 / Validate (`g5BmP0`) | click | 08 · Import Mapping, Validation & Commit (`iaBBd`) | Proposed: POST /api/imports/{id}/validate |
| 07 · Import Upload — Empty, Progress, Success & Failure | Choose file (`r6xQ3`) | click | 07 · Import Upload — Empty, Progress, Success & Failure (`zgwSO`) | Browser file picker |
| 07 · Import Upload — Empty, Progress, Success & Failure | Map columns (`kbKqR`) | click | 08 · Import Mapping, Validation & Commit (`iaBBd`) | Client navigation |
| 07 · Import Upload — Empty, Progress, Success & Failure | Choose another (`JZ5DM`) | click | 07 · Import Upload — Empty, Progress, Success & Failure (`zgwSO`) | Browser file picker |
| 07 · Import Upload — Empty, Progress, Success & Failure | Encoding error / Row 4,221 contains invalid UTF-8 bytes. / Download affected rows → (`bblu5`) | click | Shared · Artifact download (`AzYPa`) | Proposed: GET /api/imports/{id}/errors |
| 07 · Import Upload — Empty, Progress, Success & Failure | Schema mismatch / Required field target_text is missing. / Open column mapping → (`nIyrZ`) | click | 08 · Import Mapping, Validation & Commit (`iaBBd`) | Client navigation |
| 07 · Import Upload — Empty, Progress, Success & Failure | Duplicate upload / This SHA-256 was imported on Sep 08. / View prior import → (`SCtnO`) | click | 06 · Import Data — File Preview (`bMFyR`) | Proposed: GET /api/imports/{id} |
| 08 · Import Mapping, Validation & Commit | Commit 11,412 rows to staging (`Griou`) | click | Shared · Success receipt (`KcLF8`) | Proposed: POST /api/imports/{id}/commit |
| 08 · Import Mapping, Validation & Commit | Download 574-row error report (`VbvA3`) | click | Shared · Artifact download (`AzYPa`) | Proposed: GET /api/imports/{id}/errors |
| 16 · Adjudication Desk | Choose this version (`eJldo`) | click | Shared · Form ready (`W8d5T`) | Client adjudication draft |
| 16 · Adjudication Desk | Choose this version (`UTRhW`) | click | Shared · Form ready (`W8d5T`) | Client adjudication draft |
| 18 · Lexical Morphology Workbench | Add lemma (`yA0xW`) | click | Shared · Form ready (`W8d5T`) | Proposed: POST /api/lexicon |
| 19 · Grammar Rules Library | Run test suite (`XcHO4`) | click | Shared · Loading (`a5mn1`) | POST /v1/benchmark/run |
| 19 · Grammar Rules Library | Add rule (`qPAnk`) | click | 20 · Grammar Rule Editor & Test Sandbox (`uAx3D`) | Client navigation |
| 19 · Grammar Rules Library | Edit draft (`EwdLa`) | click | 20 · Grammar Rule Editor & Test Sandbox (`uAx3D`) | Client navigation |
| 20 · Grammar Rule Editor & Test Sandbox | Run rule (`wBntC`) | click | Shared · Loading (`a5mn1`) | Proposed: POST /api/grammar/{id}/test |
| 21 · Corpus Analytics Overview | Export report (`o8YPsB`) | click | Shared · Artifact download (`AzYPa`) | Proposed: GET /api/analytics/export |
| 21 · Corpus Analytics Overview | Open quality drill-down (`fOwHX`) | click | 22 · Data Quality Analysis Drill-Down (`FlXRd`) | Client navigation |
| 22 · Data Quality Analysis Drill-Down | Create cleanup batch (`hx2Kf`) | click | Shared · Confirm action (`HawYg`) | Proposed: POST /api/cleanup-batches |
| 24 · Model Playground — Version & Decoding Controls | Run both models (`dKjft`) | click | Shared · Loading (`a5mn1`) | POST /v1/translate (checkpoint selection proposed) |
| 26 · Diagnostic Tester | Run all tiers again (`SfsBT`) | click | Shared · Loading (`a5mn1`) | POST /v1/benchmark/run |
| 27 · Quality Gate Configuration | Create gate (`dccCY`) | click | Shared · Form ready (`W8d5T`) | Proposed: POST /api/quality-gates |
| 28 · Quality Gates & Release | Double-reviewed ≥ 95% / 93.1% of Gold has two independent reviews. / Open Blind Second Review → (`ZB9zb`) | click | 15 · Blind Second Review (`kD6lj`) | Client navigation |
| 30 · Admin — Users & Invitations | Invite user (`DnYRt`) | click | Admin · Modal · Invite User (`UybRb`) | Client state |
| 32 · Admin — Audit Log & Security | Export signed audit bundle (`cCllz`) | click | Shared · Artifact download (`AzYPa`) | GET /v1/platform/audit (signed export proposed) |
| 48 · About the Founder & Mission (About Me) | Home (01) / About the Founder (48) / Contact & Community (49) / Cultural Manifesto (50) / Open Research & Data (51) (`UfvDmA`) | click | 51 · Open Research, Models & Dataset Releases (`ez15rV`) | Client navigation |
| 49 · Contact Us & Community Research Inquiries | Home (01) / About the Founder (48) / Contact & Community (49) / Cultural Manifesto (50) / Open Research & Data (51) (`Ai85BL`) | click | 51 · Open Research, Models & Dataset Releases (`ez15rV`) | Client navigation |
| 50 · Cultural AI Manifesto & Dialect Heritage Guide | Home (01) / About the Founder (48) / Contact & Community (49) / Cultural Manifesto (50) / Open Research & Data (51) (`E5AgFX`) | click | 51 · Open Research, Models & Dataset Releases (`ez15rV`) | Client navigation |
| 51 · Open Research, Models & Dataset Releases | Home (01) / About the Founder (48) / Contact & Community (49) / Cultural Manifesto (50) / Open Research & Data (51) (`8BbNpJ`) | click | 51 · Open Research, Models & Dataset Releases (`ez15rV`) | Client navigation |
| 13 · Review Queue — Filters, Bulk Actions & SLA | Export (`S2HgS0`) | click | Shared · Artifact download (`AzYPa`) | Proposed: review queue export |
| 13 · Review Queue — Filters, Bulk Actions & SLA | Claim next record (`TndMy`) | click | 14 · Review a Record — Decision (`dKIOK`) | POST /v1/queue/claim |
| 13 · Review Queue — Filters, Bulk Actions & SLA | Stage: Review ▾ (`Mik4B`) | click | Shared · Drawer · Advanced Filters (`cLFNj`) | GET /v1/search (extended facets proposed) |
| 13 · Review Queue — Filters, Bulk Actions & SLA | Risk: All ▾ (`inzIr`) | click | Shared · Drawer · Advanced Filters (`cLFNj`) | GET /v1/search (extended facets proposed) |
| 13 · Review Queue — Filters, Bulk Actions & SLA | Domain: All ▾ (`nB5ID`) | click | Shared · Drawer · Advanced Filters (`cLFNj`) | GET /v1/search (extended facets proposed) |
| 13 · Review Queue — Filters, Bulk Actions & SLA | Dialect: All ▾ (`jQwsQ`) | click | Shared · Drawer · Advanced Filters (`cLFNj`) | GET /v1/search (extended facets proposed) |
| 13 · Review Queue — Filters, Bulk Actions & SLA | Due: Soonest ▾ (`IWvrW`) | click | Shared · Drawer · Advanced Filters (`cLFNj`) | GET /v1/search (extended facets proposed) |
| 13 · Review Queue — Filters, Bulk Actions & SLA | ⌕ Search ID or text (`azwtq`) | click | Shared · Search no results (`xW6AG`) | GET /v1/search?q={query} |
| 13 · Review Queue — Filters, Bulk Actions & SLA | □ (`WGqPQ`) | click | Shared · Selection updated (`rnYFF`) | Client row selection |
| 13 · Review Queue — Filters, Bulk Actions & SLA | □ (`b07RQU`) | click | Shared · Selection updated (`rnYFF`) | Client row selection |
| 13 · Review Queue — Filters, Bulk Actions & SLA | □ (`LhiIA`) | click | Shared · Selection updated (`rnYFF`) | Client row selection |
| 13 · Review Queue — Filters, Bulk Actions & SLA | □ (`bBoQB`) | click | Shared · Selection updated (`rnYFF`) | Client row selection |
| 13 · Review Queue — Filters, Bulk Actions & SLA | □ (`in3ZG`) | click | Shared · Selection updated (`rnYFF`) | Client row selection |
| 13 · Review Queue — Filters, Bulk Actions & SLA | □ (`geHXH`) | click | Shared · Selection updated (`rnYFF`) | Client row selection |
| 13 · Review Queue — Filters, Bulk Actions & SLA | GBM-4421 (`Mtlzx`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 13 · Review Queue — Filters, Bulk Actions & SLA | GBM-3920 (`DpuzV`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 13 · Review Queue — Filters, Bulk Actions & SLA | GBM-5028 (`QX1Nu`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 13 · Review Queue — Filters, Bulk Actions & SLA | GBM-2191 (`dH78G`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 13 · Review Queue — Filters, Bulk Actions & SLA | GBM-6102 (`eJxXR`) | click | Reviewer · Drawer · Record Lineage (`EmAeI`) | Proposed: GET /api/records/{id}/provenance |
| 13 · Review Queue — Filters, Bulk Actions & SLA | Assign reviewer (`Pxhzb`) | click | Shared · Form ready (`W8d5T`) | Proposed: POST /api/review/assign |
| 13 · Review Queue — Filters, Bulk Actions & SLA | Set priority (`T11s20`) | click | Shared · Form ready (`W8d5T`) | Proposed: PATCH /api/review/priority |
| 13 · Review Queue — Filters, Bulk Actions & SLA | Release selection (`IihGv`) | click | Shared · Confirm action (`HawYg`) | Proposed: POST /api/review/unclaim |

## Evidence

See [UI_UX_OVERHAUL_VERIFICATION.md](UI_UX_OVERHAUL_VERIFICATION.md) for final layout results, screenshot paths and untested gates.

