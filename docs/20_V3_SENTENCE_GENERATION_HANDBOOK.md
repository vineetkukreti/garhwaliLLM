# 20 — V3 Sentence Generation Handbook

**Purpose:** this is the working document for actually producing the 5,000
Hindi→Garhwali sentence pairs. It is the human-readable face of
`plans/V3_DATASET_PLAN.json`; the JSON is the machine-readable contract and
wins any disagreement.

**Status of everything produced under this handbook: CANDIDATE, not gold.**
Every record is emitted with `human_verified: false` and
`training_ready_gold: false`. Nothing here may be trained on as gold until the
200-row native holdout has been rated and the `needs_native_review` queue is
cleared. This is not a formality — see §10 R2 and §11.

**Generated artefacts**

| Path | What it is |
|---|---|
| `plans/V3_DATASET_PLAN.json` | The full machine-readable plan (audit, 75 cells, 34 batches, rubric) |
| `plans/build_v3_plan.py` | Rebuilds the plan from `grammar_and_lexicon/`; arithmetic is asserted, not eyeballed |
| `plans/worker_prompts/B-01.md` … `B-34.md` | 34 paste-ready generator prompts, one per batch |
| `docs/20_V3_SENTENCE_GENERATION_HANDBOOK.md` | This document |

---

## 1. Before you generate a single sentence

Four things must be settled first. Three of them are blocking.

1. **BLOCKING — confirm the canonical dialect.** Everything below assumes
   Srinagariya. If that is wrong, it is wrong in all 5,000 rows. See §2.
2. **BLOCKING — adjudicate the 2sg future clash.** The grammar gives 2sg
   future as `-ली/-ले` while 3sg feminine is `-लि`. Batches containing
   `future_tense` cells cannot run until a native speaker rules on this.
3. **BLOCKING — elicit the numeral inventory.** Garhwali numeral forms are
   *not documented anywhere* in the extraction corpus (one numeral in 751
   lexicon entries). The 160 pairs in `numerals_measures_time` are blocked.
4. **Non-blocking but decide early** — is V3 replacing the V2 corpus or
   training jointly with it? Recommendation: **replace**. V2's 136-word closed
   vocabulary is actively harmful as training signal.

---

## 2. Canonical dialect — fix this once, obey it everywhere

Srinagariya (श्रीनगरी) Central Garhwali — canonical forms fixed as: 3sg present copula च, 2pl present copula छा, past copula छौ/छी/छा (not थौ/थी/था), genitive कु/की/का (not रा/रू/री), 1sg nominative मि (not मैं), locative मा. Any other attested variant goes in the dialect_variant_note field, never in garhwali_devanagari.

The rule that matters operationally: **one canonical form goes in
`garhwali_devanagari`. Every attested alternative goes in
`dialect_variant_note`.** Never mix variants silently into the target field —
that is how a model learns to emit free variation it cannot control.

---

## 3. Grammar cheat sheet

This is the audit condensed to what a generator needs at their elbow. Full
detail lives in `grammar_and_lexicon/grammar_rules_expanded_conservative.jsonl`
and `morphology_paradigms.jsonl`, and is embedded verbatim into each worker
prompt.

### 3.1 Copulas — the highest-leakage cell

| | Garhwali | Hindi (never use) |
|---|---|---|
| 1sg / 1pl present | छौं | हूँ / हैं |
| 2sg present | छै | है / हो |
| 2pl present | छा *(canonical)*, छौ, छन | हो / हैं |
| 3sg present | **च** *(canonical)*, छ | है |
| 3pl present | छन | हैं |
| past m.sg | छौ | था |
| past f.sg | छी | थी |
| past m.pl | छा | थे |
| past f.pl | छीं | थीं |

### 3.2 Aspect and tense

- **Habitual present:** stem + `-दु` (m.sg) / `-दि` (f.sg) / `-दा` (m.pl) / `-दीं` (f.pl) + copula. Replaces Hindi `-ता है / -ती है / -ते हैं`.
- **Progressive:** stem + `-णु` (m.sg) / `-णि` (f.sg) / `-णा` (pl) + copula. Hindi `रहा/रही/रहे` is a hard reject.
- **Past perfective, intransitive:** suppletive stems agreeing with the **subject** — ग्यो/गै/ग्या (go), आयो/ऐ/आया (come), बैठो/बैठी/बैठा (sit).
- **Past perfective, transitive — split ergativity:** subject takes `-न`, and the **verb agrees with the OBJECT** (`-यो` m.sg, `-ई` f.sg, `-या` pl). Hindi `ने` must not be copied. This is the deepest structural contrast with Hindi in the whole dataset, which is why it gets the largest budget (330 pairs).
- **Future:** `-ल` allomorphs — 1sg `-लूँ/-लु/-लो`, 1pl `-ला/-लों`, 2sg `-ली/-ले` *(disputed)*, 2pl `-ला/-ल्या`, 3sg.m `-लो/-लु`, 3sg.f `-लि`, 3pl `-ला`.

### 3.3 Case and postpositions

| Function | Garhwali | Hindi (reject) |
|---|---|---|
| Ergative | `-न` on the subject | ने |
| Dative / accusative *(animate only)* | तै / तैं / सणी / थैं | को |
| Instrumental | से / न / कन / करिक | — *(see §10, instrumental conflict)* |
| Ablative *(source/origin ONLY)* | बटि / बटे | से |
| Comitative | दगड़ / दगड़ि | के साथ |
| Genitive | कु (m.sg) / की (f.sg) / का (m.pl) | के |
| Locative | मा (in), पर / मुण्ड (on) | में |

**Genitive concord is the single most error-prone cell:** the form agrees with
the **possessed** noun, not the possessor.

**Inanimate direct objects take zero marker.** Include minimal pairs so the
model learns the animacy split rather than memorising तै everywhere.

### 3.4 Honorific tiers — an explicit generation axis

Hindi तू/तुम/आप map one-to-one onto तू/तुम/आप, but *the agreement that follows
is entirely different*. Tier is a field (`honorific_tier`), not an accident.

| Tier | Copula | Imperative | Genitive |
|---|---|---|---|
| तू (intimate) | छै | bare stem — जा, खा, कर | त्यर / त्यार |
| तुम (familiar) | छा | `-वा/-आ/-द्या` — जावा, करा, द्या | तुमर / तुमारु |
| आप (honorific) | छन | `-यां` — जायां, कर्यां | आपकु / आपकी / आपका |

### 3.5 Negation, questions, adjectives

- **Negation:** `नि` / `ना` declarative, `मत` prohibitive. Hindi `नहीं` is zero-tolerance.
- **Interrogatives:** कख (where), किलै (why), कति (how many), कै/क्यन (how), कब (when), क्या/के (what), कौण/को/क्वै (who). In-situ; no Hindi `क्या`-fronting calque for yes/no questions.
- **Adjective concord:** `-उ/-ओ` m.sg, `-इ` f.sg, `-आ` m.pl.

### 3.6 Do NOT generate these

Passive, causative, subjunctive/conditional, perfect tenses, compound/vector
verbs, modals, and numerals. **These paradigms do not exist in the source
grammar.** A generator asked for them will invent them, and invented morphology
is worse than a coverage hole because it is invisible to the validators. If a
source sentence needs one, skip the slot and route it to the elicitation queue.

---

## 4. The coverage matrix

5,000 pairs across **30 constructions / 75 cells**, deliberately allocated —
not a random pile. Minimum 70 pairs per construction (the spec floor was 15).

| Construction | Pairs | Cells |
|---|---:|---:|
| past_perfective_transitive_ergative | 330 | 4 |
| present_copula_predication | 280 | 4 |
| named_entity_passthrough | 280 | 4 |
| habitual_present | 260 | 3 |
| present_progressive | 260 | 3 |
| future_tense | 240 | 3 |
| pronoun_paradigm_drill | 240 | 3 |
| wh_question | 220 | 3 |
| past_copula_predication | 200 | 3 |
| past_perfective_intransitive | 200 | 3 |
| declarative_negation | 200 | 3 |
| genitive_concord | 200 | 3 |
| numerals_measures_time | 160 | 2 |
| discourse_multi_sentence | 160 | 2 |
| dative_accusative_tai | 150 | 2 |
| locative_ma_par | 150 | 2 |
| adjective_concord | 150 | 2 |
| conjunctive_participle | 140 | 2 |
| yes_no_question | 120 | 2 |
| ablative_bati | 120 | 2 |
| relative_clause | 120 | 2 |
| instrumental_se_n | 100 | 2 |
| comitative_dagad | 100 | 2 |
| idioms_and_proverbs | 100 | 2 |
| imperative_tu | 90 | 2 |
| imperative_tum | 90 | 2 |
| imperative_aap_polite | 90 | 2 |
| temporal_adverbs | 90 | 2 |
| spatial_terrain_adverbs | 90 | 2 |
| prohibitive_mat | 70 | 2 |

Two allocations are deliberate and worth defending:

- **`past_perfective_transitive_ergative` (330)** is the largest cell because split ergativity is the structural feature Hindi does not share. If the model gets this wrong it is producing Hindi with Garhwali vocabulary.
- **`named_entity_passthrough` (280)** exists purely to kill the observed Kotdwar hallucination. Every row in it carries at least one place or person name that must be copied character-identical, half local Uttarakhand and half deliberately non-local (Delhi, Mumbai, bank, hospital, mobile) so the model does not collapse into "village only".

**Length distribution** across the matrix: short 3–6 words, medium 7–14, long
15–25, plus a dedicated 160-pair `discourse_multi_sentence` block of 2–4
sentence mini-narratives with pronoun coreference across sentence boundaries.

---

## 5. Record schema

Every generated row must carry every one of these keys.

```json
{
  "id": "string, ^V3-[A-Z]+-[0-9]{5}$, globally unique",
  "hindi_devanagari": "string, source sentence, Devanagari only, ends with poorna viram or ? or !",
  "garhwali_devanagari": "string, target sentence in the canonical dialect, Devanagari only",
  "garhwali_roman": "string, ISO-15919-lite romanisation of garhwali_devanagari",
  "pronunciation": "string, simple romanisation with nasalisation marked (~ or n) and stress-neutral syllabification",
  "gloss": "string, word-by-word Hindi gloss aligned to Garhwali tokens, separated by ' | '",
  "grammar_tags": "array[string], rule ids from grammar_rules_expanded_conservative.jsonl and MORPH-* ids",
  "domain": "enum: daily_conversation|family|agriculture_livestock|weather_mountains|travel_transport|health_clinic|school_education|market_money|government_public|festivals_religion|migration_city|folk_proverbs|modern_tech|emergency",
  "register": "enum: casual_peer|respectful_elder|child_directed|formal_written|question|command|exclamation|idiom",
  "honorific_tier": "enum: tu|tum|aap|none",
  "dialect": "string, always 'srinagariya_central' for the canonical field",
  "dialect_variant_note": "string|null, any attested variant form, NEVER placed in garhwali_devanagari",
  "entities": "array[{surface, type: place|person|org|number|date|time|currency|measure, copied_verbatim: bool}]",
  "length_bucket": "enum: short_3_6|medium_7_14|long_15_25|discourse_multi",
  "difficulty": "enum: easy|medium|hard",
  "source_rule": "string, the PRIMARY grammar rule id this row exercises (exactly one)",
  "confidence": "enum: high|medium|low",
  "needs_native_review": "bool",
  "code_mixed": "bool",
  "cell_id": "string, the coverage-matrix cell this row was generated for",
  "batch_id": "string",
  "provenance_type": "constant: 'synthetic_grammar_constrained_v3'",
  "human_verified": "constant false at generation time",
  "training_ready_gold": "constant false at generation time"
}
```

---

## 6. Rejection rules

Applied by the validator to every row. A `HARD-LEAK-*` hit rejects the row
outright — there is no partial credit.

- HARD-LEAK-COPULA: है|हैं|हूँ|हो|था|थी|थे|थीं as a free token in garhwali_devanagari -> reject row.
- HARD-LEAK-NEG: नहीं anywhere in garhwali_devanagari -> reject row (zero tolerance).
- HARD-LEAK-LOC: में as a free token in garhwali_devanagari -> reject (must be मा).
- HARD-LEAK-DAT: को as a free dative token -> reject (must be तै/तैं).
- HARD-LEAK-PROG: रहा|रही|रहे -> reject (must be -णु/-णि/-णा + copula).
- HARD-LEAK-HAB: ता है|ती है|ते हैं -> reject (must be -दु/-दि/-दा + copula).
- HARD-LEAK-FUT: ऊँगा|एगा|एँगे|ेगी -> reject (must be -ल allomorph).
- HARD-LEAK-ERG: ने as ergative -> reject (must be -न suffixed to the subject).
- HARD-LEAK-GEN: के as genitive -> reject (must be कु/की/का with concord to the possessed noun).
- HARD-LEAK-COM: के साथ -> reject (must be दगड़/दगड़ि).
- AGREEMENT-GEN: genitive form must agree with the POSSESSED noun's gender/number, not the possessor.
- AGREEMENT-ERG: in perfective transitive rows the verb must agree with the OBJECT, not the subject; subject must carry -न.
- AGREEMENT-ADJ: adjective ending must match head-noun gender/number (-उ m.sg, -इ f.sg, -आ m.pl).
- AGREEMENT-COP: copula form must match the declared person/number and honorific_tier of the subject.
- NO-INVENTION: never coin a Garhwali word. If the lexeme is not in lexicon_master_expanded.jsonl, lexicon_core_117.jsonl, sensory_and_sound_lexicon.jsonl or the batch's REQUIRED VOCABULARY, produce the best attested form and set confidence=low AND needs_native_review=true.
- NO-UNTRANSLATED: no Hindi content word may remain in garhwali_devanagari when a Garhwali equivalent exists in the supplied lexicon; the validator diffs content tokens against the lexicon.
- ENTITY-VERBATIM: every entity with copied_verbatim=true must appear character-identical on both sides. A place or person name that changes form between hindi_devanagari and garhwali_devanagari is an automatic reject (this rule exists because of the observed 'Kotdwar' hallucination).
- NO-NEAR-DUP: reject if character 5-gram Jaccard similarity >= 0.80 against ANY previously accepted row, or if the (subject_lemma, verb_lemma, object_lemma) skeleton repeats within a batch.
- SCHEMA-VALID: all record_schema keys present, enums respected, ids unique and matching the batch prefix.
- GENDER-BALANCE: within each batch, human subjects must be 40-60 percent feminine.
- LENGTH-HONESTY: token count of hindi_devanagari must fall inside the declared length_bucket.
- NO-PASSIVE / NO-CAUSATIVE / NO-SUBJUNCTIVE: these paradigms are undocumented gaps. Any row using them must be routed to the native elicitation queue, not generated.
- SCRIPT-PURITY: garhwali_devanagari and hindi_devanagari contain Devanagari, spaces, and punctuation only; Latin characters only inside garhwali_roman/pronunciation.
- DIALECT-PURITY: only the canonical Srinagariya forms in garhwali_devanagari; every variant goes to dialect_variant_note.

---

## 7. How to actually run a batch

1. **Pick the batch.** Open `plans/worker_prompts/B-NN.md`. It is
   self-contained: canonical dialect, assigned cells with exact counts, the
   relevant grammar rules embedded verbatim, required vocabulary, required
   entities, five gold examples, hard rules, and the schema.
2. **Check it is not blocked.** Skip any batch containing `future_tense` cells
   until the `-ली/-ले` clash is adjudicated, and any containing
   `numerals_measures_time` until numerals are elicited (§1).
3. **Paste it into the generator verbatim.** Do not summarise it. The rules are
   embedded rather than referenced precisely because subordinates are literal.
4. **Save the raw JSON array** to `data/staging/v3_candidates/B-NN.raw.json`.
   Staging, never gold — the data-layer separation in `CLAUDE.md` applies.
5. **Validate** with the metrics in §8. Accept, regenerate, or escalate.
6. **Update the matrix** (§8.4) before starting the next batch. This step is
   what prevents the V2 failure from recurring — skipping it means later
   batches are free to repeat earlier vocabulary.

Batches are sized 100–175 and cell assignments never overlap, so duplicates are
prevented *structurally* rather than only being detected afterwards.

### Batch schedule

| Batch | Pairs | Constructions | Domains |
|---|---:|---|---|
| B-01 | 140 | present_copula_predication | daily_conversation, family |
| B-02 | 140 | present_copula_predication | agriculture_livestock, weather_mountains |
| B-03 | 134 | past_copula_predication | health_clinic, travel_transport |
| B-04 | 153 | habitual_present, past_copula_predication | market_money, school_education |
| B-05 | 173 | habitual_present | festivals_religion, government_public |
| B-06 | 174 | present_progressive | folk_proverbs, migration_city |
| B-07 | 153 | past_perfective_intransitive, present_progressive | emergency, modern_tech |
| B-08 | 133 | past_perfective_intransitive | daily_conversation, family |
| B-09 | 166 | past_perfective_transitive_ergative | agriculture_livestock, weather_mountains |
| B-10 | 164 | past_perfective_transitive_ergative | health_clinic, travel_transport |
| B-11 | 160 | future_tense | market_money, school_education |
| B-12 | 170 | future_tense, imperative_tu | festivals_religion, government_public, migration_city |
| B-13 | 135 | imperative_aap_polite, imperative_tum | emergency, folk_proverbs, modern_tech |
| B-14 | 115 | imperative_aap_polite, prohibitive_mat | agriculture_livestock, daily_conversation, family |
| B-15 | 134 | declarative_negation | travel_transport, weather_mountains |
| B-16 | 140 | declarative_negation, wh_question | health_clinic, school_education |
| B-17 | 146 | wh_question | government_public, market_money |
| B-18 | 120 | yes_no_question | festivals_religion, migration_city |
| B-19 | 140 | conjunctive_participle | folk_proverbs, modern_tech |
| B-20 | 134 | genitive_concord | daily_conversation, emergency |
| B-21 | 141 | dative_accusative_tai, genitive_concord | agriculture_livestock, family |
| B-22 | 150 | dative_accusative_tai, locative_ma_par | travel_transport, weather_mountains |
| B-23 | 135 | ablative_bati, locative_ma_par | health_clinic, school_education |
| B-24 | 160 | ablative_bati, instrumental_se_n | festivals_religion, government_public, market_money |
| B-25 | 175 | adjective_concord, comitative_dagad | folk_proverbs, migration_city, modern_tech |
| B-26 | 155 | adjective_concord, pronoun_paradigm_drill | daily_conversation, emergency |
| B-27 | 160 | pronoun_paradigm_drill | agriculture_livestock, family |
| B-28 | 165 | relative_clause, temporal_adverbs | health_clinic, travel_transport, weather_mountains |
| B-29 | 135 | spatial_terrain_adverbs, temporal_adverbs | government_public, market_money, school_education |
| B-30 | 140 | named_entity_passthrough | migration_city, travel_transport |
| B-31 | 140 | named_entity_passthrough | government_public, modern_tech |
| B-32 | 160 | numerals_measures_time | market_money, travel_transport |
| B-33 | 160 | discourse_multi_sentence | agriculture_livestock, family |
| B-34 | 100 | idioms_and_proverbs | folk_proverbs |

---

## 8. Evaluation loop

### 8.1 Metrics

- grammar_rule_compliance: percent of rows passing all HARD-LEAK-* regex validators in grammar_rules_expanded_conservative.jsonl (run via the existing grammar_flags() validator).
- agreement_compliance: percent of rows passing AGREEMENT-GEN / -ERG / -ADJ / -COP checks (sampled 30 rows per batch by a second-pass LLM auditor plus deterministic checks where regex-expressible).
- schema_validity: percent of rows with all keys present and enums respected.
- duplicate_rate: percent of rows with char-5gram Jaccard >= 0.80 against the accepted pool, plus SVO-skeleton repeat rate within batch.
- lexical_diversity: type-token ratio on the Garhwali side, and NEW-TYPE YIELD = count of Garhwali word types not already in the accepted pool (this is the metric that actually fixes the V2 failure).
- entity_balance: local vs non-local entity ratio, and entity verbatim-copy rate.
- gender_balance: feminine share of human subjects.
- coverage_delta: rows accepted per matrix cell vs cell target.
- review_load: share of rows with needs_native_review=true.

### 8.2 Accept thresholds

- `grammar_rule_compliance`: >= 0.98
- `schema_validity`: == 1.00
- `duplicate_rate`: <= 0.02
- `type_token_ratio_gbm`: >= 0.35
- `new_type_yield_per_100_rows`: >= 25
- `entity_verbatim_copy_rate`: == 1.00
- `gender_balance`: 0.40 - 0.60
- `cell_fill_accuracy`: every assigned cell within +/-2 of its target count

### 8.3 Regenerate / escalate

- `grammar_rule_compliance`: 0.85 - 0.98 -> regenerate only the failing rows, same batch id, suffix -R1
- `duplicate_rate`: 0.02 - 0.10 -> regenerate the duplicated rows with an explicit do-not-repeat list
- `new_type_yield_per_100_rows`: 10 - 25 -> regenerate with an expanded REQUIRED VOCABULARY block
- `max_regeneration_rounds`: 2

**Escalate to a human when:**

- grammar_rule_compliance < 0.85 on any batch -> stop the run, re-audit the embedded rules, escalate.
- Any row using a passive, causative, subjunctive or numeral form -> native elicitation queue.
- Any row touching an item in grammar_audit.conflicts_for_human_review (2sg future -ली/-ले, मेरु vs म्यर, साथ vs दगड़, instrumental से, मैं vs मि).
- needs_native_review rate > 0.35 in a batch -> the vocabulary supplied to that batch is too thin; escalate before regenerating.
- Two consecutive failed regeneration rounds on the same cell.
- Any batch whose new_type_yield collapses below 10 per 100 rows -> the generator has started template-looping, which is the exact V2 failure mode.

### 8.4 Updating the matrix after each accepted batch

After each ACCEPTED batch: (1) append rows to the accepted pool and rebuild the 5-gram dup index; (2) decrement each cell's remaining count by the rows actually accepted for that cell; (3) recompute pool-wide TTR, entity balance and gender balance and write them to research/experiment_ledger.csv; (4) subtract every Garhwali word type now covered from the REQUIRED VOCABULARY pool so later batches are forced onto unseen vocabulary; (5) if a cell is short after two regeneration rounds, reallocate its deficit to the same construction in a different domain rather than dropping the construction.

---

## 9. Splits

| Split | Rows |
|---|---:|
| train | 4300 |
| dev | 250 |
| test | 250 |
| native_review_holdout | 200 |
| **total** | **5000** |

NOT random. The 250-row test set is held out BY CONSTRUCTION x DOMAIN: reserve whole cells, not sampled rows. Specifically hold out (a) every row of C-NAMED-ENTITY-PASSTHROUGH-04 and -05 (unseen entity generalisation), (b) two whole domains - emergency and modern_tech - across all constructions, (c) C-PAST-PERFECTIVE-TRANSITIVE-ERGATIVE-04 (the hardest construction) and (d) all discourse_multi rows from C-DISCOURSE-MULTI-SENTENCE-02. Dev (250) is drawn the same way from different cells so dev and test never share a cell. No lexical type may appear in test that has zero occurrences in train - measure and report train/test vocabulary overlap explicitly, since the V2 failure was caused by an artificially disjoint template split that looked like a clean split. The 200-row native_review_holdout is stratified: 15 rows from each of the 10 highest-risk constructions plus 50 rows sampled from every needs_native_review=true row, and is NEVER trained on and NEVER auto-scored - it exists only for human adequacy/fluency rating. check_leakage.py must run on the final splits and exit nonzero on any collision.

---

## 10. Risks and open questions

- R1 (critical): every input record is human_verified=false / training_ready_gold=false. This plan yields 5000 CANDIDATES. Nothing here may be trained on as gold until the 200-row native holdout is rated and the needs_native_review queue is cleared.
- R2 (critical): the generating LLM has almost no genuine Garhwali in pretraining. Grammar-rule compliance can be 0.99 while the output is still not natural Garhwali. The regex validators measure LEAKAGE, not ADEQUACY - only the human holdout measures adequacy. Do not report rule compliance as a quality score.
- R3: numeral forms are undocumented - 180 pairs (numerals_measures_time) are blocked on native elicitation before batch generation.
- R4: passive / causative / subjunctive / perfect / compound-verb paradigms are missing entirely, so the resulting model will have real capability holes even if this plan executes perfectly. Recommend a follow-up elicitation session before V4.
- R5: source material is OCR-derived from Grierson and Chatak; one token is already quarantined. Systematic OCR error in the paradigms would propagate into all 5000 rows.
- R6: 5000 pairs at ~35 percent TTR is still a small corpus. Expect it to fix hallucination-on-common-input, not to produce a generally fluent translator. Set expectations accordingly in the release notes.
- R7: the V2 test split looked clean and scored chrF++ 83 while the model was broken. Any V3 evaluation MUST report train/test vocabulary overlap and out-of-domain performance alongside BLEU/chrF++, and must never be described as accuracy.
- Q1: is Srinagariya the right canonical dialect for the intended users, or should Tehriyali be canonical? This choice is baked into every one of the 5000 rows.
- Q2: who is the native reviewer, and what is their realistic throughput? At 200 rows/hour the 200-row holdout is 1 hour but the full needs_native_review queue could be 20+ hours.
- Q3: should V3 replace the V2 corpus entirely or be trained jointly with it? Recommendation: replace - V2's 136-type closed vocabulary is actively harmful as training signal.
- Q4: the 2sg future -ली/-ले vs 3sg.f -लि clash must be adjudicated before batches containing future_tense cells are run.

---

## 11. The one thing to keep in mind

Rule compliance measures **Hindi leakage, not naturalness.** A generator with
almost no real Garhwali in its pretraining can score 0.99 on every regex in §6
and still produce Garhwali that no speaker would say. The validators cannot see
this. Only the 200-row native holdout can.

So: never report rule compliance as a quality score, always report human
evaluation alongside BLEU/chrF++, and never call any of it "accuracy".
V2 scored chrF++ 83 while the model was broken.
