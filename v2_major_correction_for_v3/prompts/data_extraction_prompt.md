# Data Extraction Prompt (paste with the PDF + existing corpus)

Paste this into NotebookLM / Claude / Codex together with the PDF and sample rows from
`data/staging/experimental_hi_gbm_corpus.jsonl` + `data/staging/docx_glossary_gbm_hi_candidates.jsonl`.

---

You are helping build a Hindi ↔ Garhwali (gbm, Devanagari) machine-translation dataset.

I am giving you:
1. A Garhwali dictionary/grammar PDF (word + meaning, and grammar sections).
2. Samples of my existing corpus and glossary.

Produce THREE outputs as JSONL. One JSON object per line, no markdown, no commentary.

## Output 1 — GRAMMAR RULES (do this first, it is the most important)
From the PDF's grammar sections, extract every paradigm you can find. Especially:
copula (छौं/छै/छन्), present progressive (-णु/-णि/-णा vs Hindi रहा है), past/perfective
(-यो/-ई/-या), postpositions (कु/की/का, मा, बटे vs Hindi का/की/में/से), pronouns
(मि, त्यार, म्यार), negation (ना/नि), question words (कख, किलै, कब).

{"type":"rule","id":"present_progressive","description":"...","gbm_pattern":"V-{णु|णि|णा} + copula","hindi_contrast":"V-{रहा|रही|रहे} + {हूँ|है|हैं}","violation_regex":"(रहा|रही|रहे)\\s+(हूँ|है|हैं)","severity":"hard","examples":[{"hi":"मैं घर जा रहा हूँ।","gbm":"मि घौर जाणु छौं।"}],"source_pages":[12,13]}

`severity: hard` = any Garhwali sentence matching `violation_regex` is wrong Garhwali.

## Output 2 — DICTIONARY
Every headword in the PDF. Do not summarize or sample — go page by page.

{"type":"entry","gbm_deva":"कख","gbm_roman":"kakh","hi":"कहाँ","meaning_en":"where","part_of_speech":"adverb","example_gbm":"तू कख जाणु छै?","example_hi":"तुम कहाँ जा रहे हो?","source_page":41,"review_status":"needs_native_review"}

`source_page` is mandatory on every row. If a gloss is unclear, still emit it with
`"confidence":"low"` — do not silently drop it.

## Output 3 — SENTENCE PAIRS (the training data)
Write new Hindi ↔ Garhwali sentence pairs that obey the Output-1 rules and use Output-2
vocabulary.

{"type":"pair","hi":"...","gbm":"...","words":12,"domain":"everyday","rules_used":["present_progressive"],"review_status":"needs_native_review"}

**Length is a hard requirement.** My current corpus has a median of 4 words and nothing
above 16, which is why my model fails on real sentences. So:

| Length | Share |
|---|---|
| 3–7 words | 25% |
| 8–15 words | 40% |
| **16–30 words** | **35%** |

Long sentences must be natural connected speech — multi-clause, with conjunctions
(जब/तब, अर, पर, किलैकि), relative clauses, and reported speech — not two short sentences
glued with a comma.

Domains: everyday conversation 60%, family/social 15%, travel 10%, health 5%,
agriculture/village life 5%, education/admin 5%.

## Rules
- Devanagari only for both languages. No romanized Garhwali in `hi`/`gbm`.
- Garhwali must NOT be Hindi with changed spelling. If the Garhwali sentence would pass as
  ordinary Hindi, rewrite it using real Garhwali morphology from Output 1.
- Never copy example sentences from the PDF into Output 3 — write fresh ones.
- No duplicates and no template families: do not emit ten sentences that differ only in one
  noun. Every pair must be a distinct sentence pattern.
- Everything is unreviewed draft data pending a native speaker. Do not mark anything approved.
- Say what page ranges you could not read rather than inventing entries.
