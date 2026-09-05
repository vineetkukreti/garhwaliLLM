# Grammar-Aware Synthetic Data — PDF Extraction Plan

**Companion to:** `docs/13_V2_PLAN.md` (§4A target data plan, §5 D-4 lexicon integration)
**Date:** 2026-09-01
**Status:** plan only — no PDF is in `data/raw/` yet; drop it there to start.

---

## 0. What problem this solves

V1's corpus is 100% AI-generated Hindi→Garhwali with **zero human review** (`docs/13_V2_PLAN.md` §3.3).
The failure mode nobody has measured yet is not duplication — dedup fixes that — it is that
**the synthetic Garhwali may simply be Hindi with a Garhwali accent**. The generator prompt
(`scripts/generate_synthetic_hi_gbm.py:build_prompt`) says only:

> "Avoid copying Hindi word order when a natural Garhwali construction exists."

That is a hope, not a constraint. Nothing in the pipeline checks whether the output actually
uses Garhwali morphology. A model trained on Hindi-shaped "Garhwali" will fluently produce
Hindi-shaped "Garhwali" and score well against equally Hindi-shaped references.

**The fix:** turn the PDF (word + meaning, and any grammar sections) into two machine-readable
assets, then use them to *constrain generation* and *automatically reject* output that violates
Garhwali morphology.


| Asset        | File                                                                  | Role                                                          |
| -------------- | ----------------------------------------------------------------------- | --------------------------------------------------------------- |
| Dictionary   | `data/staging/dictionary_gbm_hi.jsonl`                                | lexical grounding + dictionary product mode (§4A of V2 plan) |
| Grammar spec | `docs/15_GARHWALI_GRAMMAR_SPEC.md` + `configs/gbm_grammar_rules.yaml` | generation constraints + automatic validator                  |

The grammar spec is the new thing. The dictionary is a scaled-up version of what
`scripts/import_garhwali_hindi_docx_glossary.py` already does for the DOCX (510 entries).

---

## 1. Before anything: register the source

Project rule (`CLAUDE.md`): `validate_corpus.py` rejects rows whose `source_id` is not in
`data/manifests/source_registry.csv`.

Add a row **before** extraction, honestly reflecting what the PDF is:

```csv
garhwali-hindi-pdf-dictionary-<slug>,<Title of the book/PDF>,<Publisher/author>,<URL or "local scan">,2026-09-01,lexicon,gbm;hi,unknown,,,false,false,false,possible,lexicon_auxiliary,permission_required,"<n> pages; word-meaning dictionary; copyright status unverified"
```

Two things matter here and are easy to get wrong:

- **`status`.** If the PDF is a published book you do not hold rights to, it is
  `permission_required`, like `aakhar` and `english-garhwali-smt-2019` already are. That is
  fine — see §5 on the facts/expression distinction.
- **`training_bucket`.** `lexicon_auxiliary`, not `synthetic_experimental`. Dictionary entries
  are not sentence-parallel training rows and must not silently become them.

---

## 2. Extraction: what to pull out, in what order

The PDF has two kinds of content and they need completely different treatment.

### 2.1 Layer A — the word list (mechanical, high volume)

Target schema, matching the V2 plan's dictionary entry with provenance fields added:

```json
{
  "entry_id": "pdfdict-000417",
  "gbm_deva": "कख",
  "gbm_roman": "kakh",
  "hi": "कहाँ",
  "meaning_en": "where",
  "part_of_speech": "adverb",
  "inflections": {"oblique": null, "plural": null},
  "example_gbm": "तू कख जाणु छै?",
  "example_hi": "तुम कहाँ जा रहे हो?",
  "dialect": "unknown",
  "region": "unknown",
  "source_id": "garhwali-hindi-pdf-dictionary-<slug>",
  "source_page": 41,
  "extraction_method": "llm_vision | pdftotext | notebooklm",
  "review_status": "needs_native_review",
  "confidence": "high | low"
}
```

`source_page` is non-negotiable. Every entry must be traceable to a page so a reviewer can
check it in seconds instead of searching a 300-page book.

### 2.2 Layer B — the grammar (low volume, high value)

This is the part that actually changes translation quality, and it is the part NotebookLM is
worst at (it summarizes; you need exhaustive tables). Extract as explicit paradigms:


| Phenomenon            | What to capture                                                                               | Why it matters for MT                                                                 |
| ----------------------- | ----------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| Copula                | छौं / छै / छन् / छौ by person-number-gender, plus past and negative                 | Highest-frequency token in conversational text; wrong copula = obviously non-Garhwali |
| Present progressive   | `-णु / -णि / -णा` + copula vs Hindi `रहा है`                                       | The single clearest Hindi-vs-Garhwali tell                                            |
| Past / perfective     | `-यो / -ई / -या`, agreement pattern                                                      |                                                                                       |
| Postpositions         | Garhwali`कु/की/का`, `मा`, `बटे/बटि` vs Hindi `का/की/के`, `में`, `से` | Trivially checkable, very frequently copied from Hindi by generators                  |
| Pronouns              | मि/मैं, तू/तुम, वो/सी, oblique forms म्यार/त्यार                      |                                                                                       |
| Negation              | `ना / नि` placement                                                                       |                                                                                       |
| Question words        | कख, कब, क्या/के, किलै                                                           | Overlaps Layer A but belongs in both                                                  |
| Honorifics / register | how politeness is marked                                                                      | Conversational corpus (D1=A) lives or dies on this                                    |

Output format — one YAML block per phenomenon so it is both human-readable and loadable:

```yaml
- id: present_progressive
  description: Present continuous uses the -णु/-णि/-णा participle plus a copula.
  gbm_pattern: "V-{णु|णि|णा} + {छौं|छै|छन्|छ}"
  hindi_contrast: "V-{रहा|रही|रहे} + {हूँ|है|हैं}"
  source_pages: [12, 13]
  # a violation is Garhwali output containing the Hindi form
  violation_regex: "(रहा|रही|रहे)\\s+(हूँ|है|हैं|था|थी|थे)"
  severity: hard        # hard = auto-reject the generated row
  examples:
    - hi: "मैं घर जा रहा हूँ।"
      gbm: "मि घौर जाणु छौं।"
  confidence: needs_native_review
```

`violation_regex` + `severity` is what makes this executable rather than decorative.

---

## 3. Extraction route: pick one per layer

You mentioned NotebookLM or handing the PDF to Claude/Codex. They are good at different halves.


| Route                                    | Best for                                                                                                                            | Weakness                                                                                                          |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| **NotebookLM**                           | Layer B — reading prose grammar chapters, asking "how is the present continuous formed?", cross-referencing scattered explanations | Will not enumerate 3,000 dictionary entries; summarizes, drops rows, no page-level fidelity, no structured output |
| **Claude/Codex over PDF pages directly** | Layer A — page-by-page structured extraction with page numbers                                                                     | Costs a pass per page; needs chunking                                                                             |
| **`pdftotext -layout` + parser script**  | Layer A when the PDF has a real text layer and consistent two-column layout                                                         | Fails completely on scans; column bleed                                                                           |

**Recommended split:**

1. `pdftotext -layout` first — one command, tells you within a minute whether there's a text
   layer. If there is, a deterministic parser gets you 80% of Layer A for free and the LLM only
   cleans up the residue. Check with:
   ```bash
   pdftotext -layout -f 20 -l 25 data/raw/<file>.pdf - | head -60
   ```
2. If it's a scan (no text or garbage): batch pages through an LLM vision pass, ~5–10 pages per
   call, emitting JSONL directly, one object per entry, `source_page` mandatory.
3. **Layer B by hand-in-the-loop with NotebookLM or Claude**, then *you* write the YAML. There
   will be maybe 15–30 rules. This is a few hours of careful work, not an automation problem,
   and it is the highest-leverage few hours in V2.

Whichever route: write raw extractor output to `data/staging/`, never `data/gold/`. The layer
separation in `CLAUDE.md` applies to dictionary data too.

---

## 4. Wiring it into generation and validation

This is where the extracted assets earn their cost. Three changes, in dependency order.

### G-1 · Grammar-constrained generation prompt

Extend `scripts/generate_synthetic_hi_gbm.py:build_prompt()` to inject, per request:

- the 5–8 **hard** rules from `configs/gbm_grammar_rules.yaml` with their contrast examples;
- 10–15 dictionary entries whose Hindi headword appears in the source sentence, as a
  "use these Garhwali words" block.

The vague "avoid copying Hindi word order" line is replaced by concrete paradigms and concrete
vocabulary. Keep the old prompt available behind a flag — the two prompts are an **ablation**
(§6.3 of the V2 plan), and "grammar prompting improved X" is a reportable result only if the
baseline was run too.

### G-2 · Grammar validator in `quality.py`

Add `grammar_warnings(text, rules)` alongside the existing `pair_warnings()`, following the
same contract already established there: **deterministic, explainable warnings, not silent
auto-reject**.

- `severity: hard` violations → the row is dropped from generation output and logged with the
  rule id that fired.
- `severity: soft` → warning attached to the row, surfaced to the reviewer in `app/annotate.py`.

Then run it over the **existing 6,462 training rows**. This is a cheap, immediate, and
genuinely informative measurement, and it can be done the same day the rules exist:

> *What fraction of V1's "Garhwali" training data contains Hindi progressive/copula forms?*

If that number is high, it is a finding of the same weight as the 91.2% exact-match discovery —
it means V1's corpus problem was never only duplication. Report it in the V2 write-up either
way, including if the answer is reassuringly low.

### G-3 · Dictionary as a first-class table

Merge PDF entries with the 510 DOCX entries (`data/staging/docx_glossary_gbm_hi_candidates.jsonl`),
deduplicating on `(gbm_deva, hi)`. Where the two sources disagree on a gloss, **keep both and
flag the conflict** — a disagreement between two independent sources is exactly the row a native
reviewer should see first. That conflict queue is the highest-value review work in the project.

Serves both the dictionary product mode from V2 plan §4A and G-1's lexical grounding.

---

## 5. Licensing — read this before extracting

The PDF is probably a published dictionary. Two distinctions decide what you may do:

- **A word and its meaning are facts.** Facts are not copyrightable. A dictionary's *selection,
  arrangement, and original example sentences* are.
- **Therefore:** extracting headword↔gloss pairs to ground your own generation is defensible.
  Republishing the book's example sentences, or redistributing a file that reconstitutes a
  substantial part of the dictionary, is not.

Practical rules for this project:

1. Register the source with `status: permission_required` and `redistribution_allowed: false`
   until someone actually checks the copyright page. Do not mark it approved to unblock yourself.
2. Keep PDF-derived example sentences **out of the training corpus**. Use them as reviewer
   reference only, or have a native speaker write fresh ones. This is the line most likely to be
   crossed by accident, because example sentences look exactly like the parallel data you want.
3. `data/staging/dictionary_gbm_hi.jsonl` is not redistributable until the license question is
   settled. If a public dictionary release is a V2 goal, that is a permission conversation with
   the publisher, started now rather than at release time.
4. Grammar *rules* — "the progressive is formed with -णु plus a copula" — are facts about a
   language, not the book's property. `configs/gbm_grammar_rules.yaml` is safe to ship.

---

## 6. Sequencing

Slots into `docs/13_V2_PLAN.md` §9. **Layer B is independent of D1** and can start immediately;
Layer A volume targets depend on it.

**Step 0 — triage (30 min).** `pdftotext -layout` on a few pages. Decides route in §3 and tells
you whether this is a day or a week. Register the source.

**Step 1 — grammar rules (1 day).** Layer B → `docs/15_GARHWALI_GRAMMAR_SPEC.md` +
`configs/gbm_grammar_rules.yaml`. 15–30 rules, ~8 marked `hard`.

**Step 2 — audit V1 (2 hours).** G-2 validator over the existing corpus. Produces a number that
may change the V2 plan. *Exit gate: reported Hindi-form contamination rate for the V1 corpus.*

**Step 3 — dictionary (1–3 days depending on route).** Layer A → merged with DOCX → conflict
queue for review.

**Step 4 — regenerate (parallel with V2 Phase 1).** G-1 grammar-constrained generation, run as
an A/B against the current prompt on the same source sentences. Native reviewer scores a sample
from each arm blind.

**Step 5 — retrain.** Only after V2 Phase 1's dedup and document-level splits are in, so the
grammar effect is measured against an honest baseline rather than against 93 BLEU of memorization.

---

## 7. What this does not fix

Stating it plainly, because the grammar layer is seductive:

- **It does not make synthetic data reviewed.** Rules catch Hindi morphology leaking through.
  They cannot catch a fluent, grammatical, *wrong* translation. D-6 and D3 (review capacity)
  remain the binding constraint on every reportable V2 number.
- **It does not fix the length mismatch** (§3.1 of the V2 plan). Dictionary entries are words;
  the corpus needs 8–15 word sentences.
- **A rule set from one book encodes one dialect.** Garhwali varies substantially by valley. The
  extracted rules should carry the book's region in `dialect`/`region` rather than being treated
  as "the" grammar, or V2 will confidently standardize on one variety without saying so.
- **Regex violation checks are a floor, not a judgment.** They find Hindi forms in Garhwali
  output. They say nothing about whether the Garhwali is natural.

---

## Appendix — files this plan creates


| Path                                              | Content                                                   |
| --------------------------------------------------- | ----------------------------------------------------------- |
| `docs/15_GARHWALI_GRAMMAR_SPEC.md`                | prose grammar reference, page-cited                       |
| `configs/gbm_grammar_rules.yaml`                  | machine-readable rules with`violation_regex` + `severity` |
| `data/staging/dictionary_gbm_hi.jsonl`            | merged PDF + DOCX dictionary,`needs_native_review`        |
| `scripts/import_pdf_dictionary.py`                | Layer A extractor (route chosen at Step 0)                |
| `reports/grammar_audit/v1_corpus.json`            | G-2 output: contamination rate per rule                   |
| new row in`data/manifests/source_registry.csv`    | PDF provenance                                            |
| unit tests for`grammar_warnings()` + version bump | per project rules                                         |
