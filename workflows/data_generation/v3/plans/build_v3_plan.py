# -*- coding: utf-8 -*-
"""Builds V3_DATASET_PLAN.json: 5000-pair Hindi->Garhwali coverage plan."""
import json, os, itertools, collections

ROOT = "/home/vineet/Desktop/Garhwali MT model/v2_major_correction_for_v3"
GL = os.path.join(ROOT, "grammar_and_lexicon")

def jl(name):
    return [json.loads(l) for l in open(os.path.join(GL, name), encoding="utf-8") if l.strip()]

rules = {r["id"]: r for r in jl("grammar_rules_expanded_conservative.jsonl")}
morph = {m["id"]: m for m in jl("morphology_paradigms.jsonl")}

# ---------------------------------------------------------------- PHASE 1
grammar_audit = {
  "phonology": [
    "Script: Devanagari only. Roman is a REQUIRED SECOND FIELD for the Garhwali side (garhwali_roman) but never a training target.",
    "No Garhwali-specific characters beyond standard Devanagari; the load-bearing contrasts are vowel quality and nasalisation, not new glyphs.",
    "Nasalisation (chandrabindu / anusvara) is phonemic in inflection: 1sg copula छौं vs plural छा; future -लूँ vs -लु; fem pl -दीं vs masc pl -दा. Anusvara must never be silently dropped or normalised away.",
    "Word-final -उ / -ओ / -इ / -आ carry gender-number agreement (मस्कु/मस्कि, अपणु/अपणि/अपणा) — they are morphemes, not spelling noise. Conservative NFC-only normalisation must be preserved; no schwa-deletion rewriting.",
    "Documented phonological dialect signal: s > h lenition in some varieties (DIALECT-S-TO-H). Treat as variant, never as the canonical output.",
    "Source-side risk: the extraction corpus is OCR-derived from Grierson LSI IX.iv and Chatak (1959); one token is already quarantined for OCR uncertainty.",
  ],
  "morphology": [
    "Noun gender: masculine / feminine, marked by ending and by agreement; feminine derivational suffixes -इ, -णी, -आणि (MORPH-NOUN-GENDER, review queue RQ-002 closed).",
    "Noun number: direct vs oblique plural (-आ direct, -ओं/-अन oblique) (MORPH-NOUN-NUMBER).",
    "Case is postpositional and MUST NOT be copied from Hindi. Ergative -न; dative/accusative तै/तैं/सणी/थैं (animates only, inanimate = zero); instrumental से/न/कन/करिक; ablative बटि/बटे (source ONLY); comitative दगड़/दगड़ि; genitive कु/की/का with concord to the POSSESSED noun; locative मा (in) / पर / मुण्ड (on).",
    "Genitive concord is the single most error-prone cell: कु = masc sg, की = fem sg, का = masc pl. Hindi के is an error.",
    "Pronouns: full paradigms exist for 1sg, 1pl, 2sg, 2pl, honorific आप, 3sg proximate/remote, 3pl proximate/remote, relative जो/जु, interrogative, indefinite, reflexive अपणु/अपणि/अपणा (10 paradigms, MORPH-PRON-*). Each has distinct nominative / ergative / dative / genitive(m.sg, f.sg, m.pl) / ablative / locative slots.",
    "Adjective concord: -उ/-ओ masc sg, -इ fem sg, -आ masc pl (MORPH-ADJ-AGREEMENT).",
  ],
  "verb_system": [
    "Present copula by person/number: छौं (1sg/1pl), छै (2sg), छा/छौ/छन (2pl), च/छ (3sg), छन (3pl). Hindi है/हूँ/हो/हैं = hard violation.",
    "Past copula by gender/number: छौ (m.sg), छी (f.sg), छा (m.pl), छीं (f.pl); dialectal थौ/थी/था. Hindi था/थी/थे = hard violation.",
    "Habitual present: stem + -दु (m.sg) / -दि (f.sg) / -दा (m.pl) / -दीं (f.pl) + copula. Replaces Hindi -ता है/-ती है/-ते हैं.",
    "Progressive: stem + -णु (m.sg) / -णि (f.sg) / -णा (pl) + copula. Hindi रहा/रही/रहे = hard violation.",
    "Past perfective intransitive: suppletive stems agreeing with SUBJECT — ग्यो/गै/ग्या (go), आयो/ऐ/आया (come), बैठो/बैठी/बैठा (sit).",
    "Past perfective transitive: SPLIT ERGATIVITY — subject takes -न, verb agrees with the OBJECT (-यो m.sg, -ई f.sg, -या pl). Hindi ने must not be copied.",
    "Future: -ल allomorphs — 1sg -लूँ/-लु/-लो, 1pl -ला/-लों, 2sg -ली/-ले, 2pl -ला/-ल्या, 3sg.m -लो/-लु, 3sg.f -लि, 3pl -ला. Hindi -ऊँगा/-एगा/-एँगे rejected.",
    "Imperative by register: bare stem (तू), -वा/-आ/-द्या (तुम), -यां (आप). Prohibition मत (imperative) vs नि/ना (declarative).",
    "Conjunctive participle -इक/-क/-इ = Hindi -कर/करके (soft rule).",
    "Negation: नि / ना declarative, मत prohibitive. Hindi नहीं = zero-tolerance.",
  ],
  "syntax": [
    "Basic order SOV, postpositional, modifier-before-head — structurally parallel to Hindi, which is exactly why lexical/morphological leakage is the dominant failure mode rather than word-order error.",
    "Wh-questions use in-situ Garhwali interrogative lexemes: कख (where), किलै (why), कति (how many/much), कै/क्यन (how), कब (when), क्या/के (what), कौण/को/क्वै (who).",
    "Yes/no questions are formed intonationally / by particle, without a Hindi क्या fronting calque.",
    "Relative clauses use जो/जु with an oblique paradigm (जैन, जैतैं, जैकु).",
    "SPLIT ERGATIVITY is present and is the deepest syntactic contrast with Hindi in this dataset: perfective transitive clauses take ergative -न with object agreement.",
    "No dedicated passive paradigm is documented in the extraction corpus — FLAGGED as a gap (see conflicts_for_human_review).",
  ],
  "honorifics": [
    "Three address tiers with distinct pronoun AND verb morphology: तू (intimate, 2sg copula छै, bare imperative), तुम (familiar/plural, copula छा/छौ/छन, imperative -वा/-आ), आप (honorific, copula छन, imperative -यां, genitive आपकु/आपकी/आपका).",
    "Hindi तू/तुम/आप map one-to-one onto तू/तुम/आप, but the AGREEMENT that follows is entirely different — so honorific tier must be an explicit generation axis, not an incidental property.",
    "Elder-directed speech in this culture defaults to तुम or आप; child-directed defaults to तू. Register and honorific tier must co-vary realistically.",
  ],
  "dialect_identified": "The extraction corpus describes Central Garhwali (Chatak 1959) with a Grierson-derived variety inventory: श्रीनगरी (Srinagariya), बधाणी (Badhani), दसौल्या (Dasaulya), नागपुरिया (Nagpuriya), सलाणी (Salani), राठी (Rathi), विहरयाली/Tehriyali, plus one OCR-quarantined label. Copula, genitive and past-auxiliary variation are the documented axes (3sg च vs छ; genitive कु/की/का vs रा/रू/री in Ravolti; past छौ/छी/छा vs थौ/थी/था).",
  "coverage_gaps": [
    "PASSIVE / CAPABILITATIVE: no paradigm documented at all. Highest-severity gap — cannot be generated safely; must be elicited from a native speaker before any passive sentence enters the corpus.",
    "CAUSATIVES: named in the task spec but absent from grammar_rules and morphology_paradigms. Gap.",
    "COMPOUND / VECTOR VERBS (जाण, दीण, ल्हीण as light verbs): absent. Gap — and extremely frequent in real speech.",
    "SUBJUNCTIVE / CONDITIONAL / IRREALIS: no paradigm. Gap.",
    "OBLIGATIVE / MODAL constructions (must, should, be able to, want to): no paradigm; only the raw phrase 'मैन भौल जाण' appears as an unanalysed lexicon row.",
    "NUMERALS, dates, times, currency, measures: exactly ONE numeral in a 751-entry lexicon. Near-total gap; Garhwali numeral forms are undocumented here.",
    "PERFECT (present/past perfect, 'have done'): only simple perfective documented.",
    "COORDINATION and complex/subordinate clause linkers (अर, कि, तै भी, जब...तब): undocumented.",
    "LEXICAL: 539 of 751 lexicon entries are tagged traditional_life_cultural; everyday modern vocabulary (mobile, bank, hospital, bus, school, money) is almost absent — this is the direct cause of the observed OOV hallucination on inputs like 'Kotdwar'.",
    "LEXICAL: only 12 kinship entries, 9 body-part, 6 food, 1 geography, 1 numeral, 1 temporal. All core-vocabulary axes are under-covered.",
    "NAMED ENTITIES: no place-name, person-name or transliteration convention exists anywhere in the corpus.",
    "Only 120 reference sentence pairs exist in total, all marked reference_evidence_only / needs_native_review — there is ZERO gold training data.",
  ],
  "conflicts_for_human_review": [
    "Copula 2pl is listed as छा|छौ|छन and 3sg as च|छ with dialect assignment (Srinagariya च/छा vs Tehriyali छ/छौ vs Nagpuriya च/छन). Generators must NOT free-choose; the canonical dialect fixes one form. Needs native confirmation of the Srinagariya assignment.",
    "Past copula: छौ/छी/छा vs थौ/थी/था are given as equivalent variants without a distribution rule. Flagged.",
    "2sg future is given as -ली/-ले, but -ली is also the 3sg.f form (-लि). Homophony/orthography clash — needs adjudication before any 2sg future is generated.",
    "1sg genitive has three competing surface forms (म्यार / म्यर / मेरु); मेरु is suspiciously close to Hindi मेरा. Needs native ruling on whether मेरु is genuine or Hindi contamination.",
    "साथ is listed as an accepted comitative alongside दगड़ while the same rule calls Hindi 'के साथ' non-Garhwali. Contradiction — flagged.",
    "Instrumental से overlaps with Hindi से exactly, so the leakage validator cannot distinguish correct instrumental use from Hindi copy-through. Needs a disambiguation rule.",
    "'मैं' appears in the 1sg pronoun paradigm as both nominative and ergative while 'मि' is the primary nominative; 'मैं' is identical to Hindi. High contamination risk — flagged.",
    "The lexicon's part_of_speech field is unreliable: entries tagged 'verb' include nouns (साबण 'soap', मौण 'neck') and whole sentences ('तुमु कब आइन'). Do not drive verb selection from this field until it is re-tagged.",
    "dialect_variants.jsonl DIALECT-INVENTORY-GRIERSON contains one OCR-uncertain quarantined label ('मांक कुम्मया'); do not surface it as a dialect tag.",
    "Every single record in the linguistic base carries human_verified: false and training_ready_gold: false. The entire plan below therefore produces CANDIDATES, not gold.",
  ],
}

CANONICAL_DIALECT = ("Srinagariya (श्रीनगरी) Central Garhwali — canonical forms fixed as: 3sg present copula च, "
  "2pl present copula छा, past copula छौ/छी/छा (not थौ/थी/था), genitive कु/की/का (not रा/रू/री), "
  "1sg nominative मि (not मैं), locative मा. Any other attested variant goes in the dialect_variant_note "
  "field, never in garhwali_devanagari.")

# ---------------------------------------------------------------- vocab plan
vocabulary_plan = {
  "core_verbs": [
    "जाण (जाना)", "औण (आना)", "करण (करना)", "खाण (खाना)", "पीण (पीना)", "बोन/बुन (कहना/बोलना)",
    "देखण (देखना)", "सुणन (सुनना)", "दीण (देना)", "ल्हीण (लेना)", "रौण (रहना)", "बैठण (बैठना)",
    "उठण (उठना)", "सोण (सोना)", "चलण (चलना)", "भागुणु (दौड़ना)", "पढ़ण (पढ़ना)", "लिखण (लिखना)",
    "काम करण (काम करना)", "बणाण (बनाना)", "धोण (धोना)", "नयुणु (नहाना)", "हँसण (हँसना)", "रौणु (रोना)",
    "मिलण (मिलना)", "जाणन (जानना)", "समझण (समझना)", "पूछण (पूछना)", "बुलाण (बुलाना)", "लाण (लाना)",
    "रखण (रखना)", "खोलण (खोलना)", "बंद करण (बंद करना)", "चढ़ण (चढ़ना)", "उतरण (उतरना)", "बौड़न (वापस आना)",
    "काटण (काटना)", "बोण (बोना)", "चराण (चराना)", "दुहण (दूध दुहना)", "पकाण (पकाना)", "बेचण (बेचना)",
    "खरीदण (खरीदना)", "डरण (डरना)", "चाहण (चाहना)", "मरण (मरना)", "जीण (जीना)", "बजौण (बजाना)",
    "बगौणु (बहाना)", "पछाणन (पहचानना)",
    "RULE: every verb on this list must appear in at least THREE distinct tense/aspect cells, never in only one.",
  ],
  "kinship": ["ब्वै (माँ)", "बुबा (पिता)", "दाजु (बड़ा भाई)", "दिदी (बड़ी बहन)", "भुली (छोटी बहन)",
    "भैणि (बहन)", "काका (चाचा)", "काकी (चाची)", "मामा", "मामी", "नौनु (बेटा/लड़का)", "नौनि (बेटी/लड़की)",
    "बेटु (बेटा)", "सस्या (सास)", "सुसुरु (ससुर)", "जिठान (जेठानी)", "दयुराण (देवरानी)", "नातींण (नातिन)",
    "संधिण (समधिन)", "धियांण (नवविवाहिता बेटी)", "दादा", "दादी", "नाति", "ज्वाँई (दामाद)"],
  "culture_specific": ["मंडुवा/मंडुआ", "झंगोरा", "कोदु", "गहत", "भट्ट", "चौंलाई", "उकाल (चढ़ाई)",
    "उन्दार (उतार)", "सारि/खेत (सीढ़ीदार खेत)", "गोठ (गोशाला)", "छाणि", "पंदेरु/धारा (जलस्रोत)",
    "इगास", "हरेला", "फूलदेई", "बग्वाल", "घ्यू संक्रांति", "जागर", "ढोल-दमौं", "छोलिया", "मसाण",
    "पंचायत/प्रधान", "बामण", "डाळि (पेड़)", "बण (जंगल)", "घास/लकड़ी", "बुरांश", "काफल", "तिमला",
    "रोट", "स्वाळि", "अरसा", "फाणु", "चैंसू", "बाड़ी", "पहाड़ी नमक/लूण"],
  "place_names": ["देहरादून", "पौड़ी", "श्रीनगर", "टिहरी", "रुद्रप्रयाग", "चमोली", "उत्तरकाशी",
    "जोशीमठ", "कर्णप्रयाग", "कोटद्वार", "लैंसडाउन", "गोपेश्वर", "मसूरी", "ऋषिकेश", "हरिद्वार",
    "केदारनाथ", "बद्रीनाथ", "गंगोत्री", "यमुनोत्री", "अलकनंदा", "मंदाकिनी", "भागीरथी", "नंदा देवी",
    "चौखंबा", "दिल्ली", "मुंबई", "देहरादून बस अड्डा", "अस्पताल", "बैंक", "स्कूल", "बाज़ार",
    "NOTE: place names are TRANSLITERATION-INVARIANT — they must be copied character-identical from the Hindi side unless a documented Garhwali form exists. This directly targets the observed Kotdwar hallucination."],
  "person_names": ["नेगी", "रावत", "बिष्ट", "पंवार", "चौहान", "नौटियाल", "धस्माना", "भंडारी", "कंडवाल",
    "सुयाल", "पुरुष: दीपक, महेश, जगदीश, हरीश, विनोद, प्रकाश", "स्त्री: सुनीता, बबीता, ममता, गीता, रेखा, कमला",
    "RULE: male and female subject names must be within 45-55 percent of each other across the whole 5000."],
  "numerals_and_measures": ["एक, दुई, तीन, चार, पाँच, छह, सात, आठ, नौ, दस, बीस, पचास, सौ, हज़ार",
    "समय: बजी, सुबेर, दुफरी, ब्याखुनी, रात", "दिन: भोल (कल-आगामी), ब्याली (कल-बीता), आज, परसों",
    "मुद्रा: रुपया, पैसा", "माप: किलो, लीटर, मीटर, कुंतल, मुट्ठी, पाथा, माण",
    "BLOCKER: Garhwali numeral forms are NOT documented in the extraction corpus (1 numeral in 751 lexicon entries). All numeral cells are marked needs_native_review=true by default and the numeral inventory MUST be elicited from a native speaker before batch B-NUM-01 runs."],
  "loanwords_policy": ("Keep loanwords that are genuinely used in spoken Garhwali in their spoken form "
    "(मोबाइल, बस, स्कूल, अस्पताल, बैंक, डाक्टर, गाड़ी, फोन, टिकट). Do NOT sanskritise them into "
    "invented native coinages. Code-mixing is permitted only where a native speaker would code-mix, "
    "and any such row sets code_mixed=true. English script must never appear in garhwali_devanagari."),
}

# ---------------------------------------------------------------- record schema
record_schema = {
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
  "training_ready_gold": "constant false at generation time",
}

rejection_rules = [
  "HARD-LEAK-COPULA: है|हैं|हूँ|हो|था|थी|थे|थीं as a free token in garhwali_devanagari -> reject row.",
  "HARD-LEAK-NEG: नहीं anywhere in garhwali_devanagari -> reject row (zero tolerance).",
  "HARD-LEAK-LOC: में as a free token in garhwali_devanagari -> reject (must be मा).",
  "HARD-LEAK-DAT: को as a free dative token -> reject (must be तै/तैं).",
  "HARD-LEAK-PROG: रहा|रही|रहे -> reject (must be -णु/-णि/-णा + copula).",
  "HARD-LEAK-HAB: ता है|ती है|ते हैं -> reject (must be -दु/-दि/-दा + copula).",
  "HARD-LEAK-FUT: ऊँगा|एगा|एँगे|ेगी -> reject (must be -ल allomorph).",
  "HARD-LEAK-ERG: ने as ergative -> reject (must be -न suffixed to the subject).",
  "HARD-LEAK-GEN: के as genitive -> reject (must be कु/की/का with concord to the possessed noun).",
  "HARD-LEAK-COM: के साथ -> reject (must be दगड़/दगड़ि).",
  "AGREEMENT-GEN: genitive form must agree with the POSSESSED noun's gender/number, not the possessor.",
  "AGREEMENT-ERG: in perfective transitive rows the verb must agree with the OBJECT, not the subject; subject must carry -न.",
  "AGREEMENT-ADJ: adjective ending must match head-noun gender/number (-उ m.sg, -इ f.sg, -आ m.pl).",
  "AGREEMENT-COP: copula form must match the declared person/number and honorific_tier of the subject.",
  "NO-INVENTION: never coin a Garhwali word. If the lexeme is not in lexicon_master_expanded.jsonl, lexicon_core_117.jsonl, sensory_and_sound_lexicon.jsonl or the batch's REQUIRED VOCABULARY, produce the best attested form and set confidence=low AND needs_native_review=true.",
  "NO-UNTRANSLATED: no Hindi content word may remain in garhwali_devanagari when a Garhwali equivalent exists in the supplied lexicon; the validator diffs content tokens against the lexicon.",
  "ENTITY-VERBATIM: every entity with copied_verbatim=true must appear character-identical on both sides. A place or person name that changes form between hindi_devanagari and garhwali_devanagari is an automatic reject (this rule exists because of the observed 'Kotdwar' hallucination).",
  "NO-NEAR-DUP: reject if character 5-gram Jaccard similarity >= 0.80 against ANY previously accepted row, or if the (subject_lemma, verb_lemma, object_lemma) skeleton repeats within a batch.",
  "SCHEMA-VALID: all record_schema keys present, enums respected, ids unique and matching the batch prefix.",
  "GENDER-BALANCE: within each batch, human subjects must be 40-60 percent feminine.",
  "LENGTH-HONESTY: token count of hindi_devanagari must fall inside the declared length_bucket.",
  "NO-PASSIVE / NO-CAUSATIVE / NO-SUBJUNCTIVE: these paradigms are undocumented gaps. Any row using them must be routed to the native elicitation queue, not generated.",
  "SCRIPT-PURITY: garhwali_devanagari and hindi_devanagari contain Devanagari, spaces, and punctuation only; Latin characters only inside garhwali_roman/pronunciation.",
  "DIALECT-PURITY: only the canonical Srinagariya forms in garhwali_devanagari; every variant goes to dialect_variant_note.",
]

# ---------------------------------------------------------------- PHASE 2: matrix
DOMAINS = ["daily_conversation","family","agriculture_livestock","weather_mountains","travel_transport",
  "health_clinic","school_education","market_money","government_public","festivals_religion",
  "migration_city","folk_proverbs","modern_tech","emergency"]

# (construction, primary rule id, total budget, allowed registers, allowed length buckets, notes)
CONSTRUCTIONS = [
 ("present_copula_predication","copula_present",280,["casual_peer","respectful_elder","child_directed","formal_written"],["short_3_6","medium_7_14"],"Highest-frequency cell; all three honorific tiers required."),
 ("past_copula_predication","copula_past",200,["casual_peer","respectful_elder","formal_written"],["short_3_6","medium_7_14"],"Must cover m.sg/f.sg/m.pl/f.pl agreement evenly."),
 ("habitual_present","habitual_aspect",260,["casual_peer","respectful_elder","formal_written"],["medium_7_14","short_3_6"],"Daily-routine semantics; -दु/-दि/-दा/-दीं all four forms."),
 ("present_progressive","present_progressive",260,["casual_peer","child_directed","question"],["short_3_6","medium_7_14"],"Zero tolerance for रहा/रही/रहे."),
 ("past_perfective_intransitive","past_perfective_intransitive",200,["casual_peer","respectful_elder","folk_proverbs" ],["medium_7_14","short_3_6"],"Suppletive motion stems, subject agreement."),
 ("past_perfective_transitive_ergative","past_perfective_transitive",330,["casual_peer","respectful_elder","formal_written"],["medium_7_14","long_15_25"],"THE deepest Hindi contrast: -न subject, object agreement. Over-weighted deliberately."),
 ("future_tense","future_l_marker",240,["casual_peer","respectful_elder","question"],["medium_7_14","short_3_6"],"All -ल allomorphs; avoid the flagged 2sg -ली/-ले until adjudicated."),
 ("imperative_tu","imperative_mood",90,["command","child_directed"],["short_3_6"],"Bare stem."),
 ("imperative_tum","imperative_mood",90,["command","casual_peer"],["short_3_6","medium_7_14"],"-वा/-आ/-द्या."),
 ("imperative_aap_polite","imperative_mood",90,["command","respectful_elder"],["short_3_6","medium_7_14"],"-यां."),
 ("prohibitive_mat","negation_ni_na",70,["command","child_directed"],["short_3_6"],"मत, distinct from नि/ना."),
 ("declarative_negation","negation_ni_na",200,["casual_peer","respectful_elder","formal_written"],["short_3_6","medium_7_14"],"नि/ना across every tense already listed above."),
 ("wh_question","question_words_mapping",220,["question","casual_peer","respectful_elder"],["short_3_6","medium_7_14"],"All of कख/किलै/कति/कै/क्यन/कब/क्या/कौण."),
 ("yes_no_question","question_words_mapping",120,["question","casual_peer"],["short_3_6","medium_7_14"],"No Hindi क्या-fronting calque."),
 ("conjunctive_participle","conjunctive_participle",140,["casual_peer","formal_written"],["medium_7_14","long_15_25"],"-इक sequential clauses."),
 ("genitive_concord","postposition_genitive_concord",200,["casual_peer","respectful_elder","formal_written"],["short_3_6","medium_7_14"],"कु/की/का concord to possessed noun — top error cell."),
 ("dative_accusative_tai","postposition_dative_tai",150,["casual_peer","respectful_elder"],["medium_7_14"],"Animate marked, inanimate zero-marked; include minimal pairs."),
 ("locative_ma_par","postposition_locative_ma",150,["casual_peer","formal_written","question"],["short_3_6","medium_7_14"],"मा vs पर vs मुण्ड."),
 ("ablative_bati","postposition_ablative_origin",120,["casual_peer","respectful_elder"],["medium_7_14"],"Source/origin ONLY; contrast with instrumental."),
 ("instrumental_se_n","postposition_ablative_origin",100,["casual_peer","formal_written"],["medium_7_14"],"Instrument/means; must be minimal-paired against ablative बटि."),
 ("comitative_dagad","comitative_dagad",100,["casual_peer","respectful_elder"],["medium_7_14"],"दगड़/दगड़ि, never के साथ."),
 ("adjective_concord","adjective_gender_concord",150,["casual_peer","exclamation","formal_written"],["short_3_6","medium_7_14"],"-उ/-इ/-आ with head noun."),
 ("pronoun_paradigm_drill","personal_pronouns_core",240,["casual_peer","respectful_elder","child_directed"],["short_3_6","medium_7_14"],"All 10 MORPH-PRON-* paradigms incl. reflexive अपणु and relative जो/जु."),
 ("relative_clause","personal_pronouns_core",120,["formal_written","folk_proverbs"],["long_15_25"],"जो/जु with oblique forms."),
 ("temporal_adverbs","temporal_adverbs_core",90,["casual_peer","question"],["short_3_6","medium_7_14"],"भोल vs ब्याली — a known confusable."),
 ("spatial_terrain_adverbs","spatial_terrain_adverbs",90,["casual_peer","formal_written"],["medium_7_14"],"उकाल/उन्दार and mountain topography."),
 ("named_entity_passthrough","copula_present",280,["casual_peer","formal_written","question"],["medium_7_14","long_15_25"],"DEDICATED anti-hallucination cell: every row contains >=1 place or person entity that must be copied verbatim. Half local Uttarakhand, half non-local (Delhi, Mumbai, bank, hospital, mobile)."),
 ("numerals_measures_time","copula_present",160,["casual_peer","market_money","question"],["short_3_6","medium_7_14"],"BLOCKED on native elicitation of numeral forms; all rows default needs_native_review=true."),
 ("discourse_multi_sentence","conjunctive_participle",160,["casual_peer","folk_proverbs","formal_written"],["discourse_multi"],"2-4 sentence mini-narratives with pronoun coreference across sentences."),
 ("idioms_and_proverbs","conjunctive_participle",100,["idiom","folk_proverbs"],["short_3_6","medium_7_14"],"Non-compositional; ALL rows needs_native_review=true."),
]

assert sum(c[2] for c in CONSTRUCTIONS) == 5000, sum(c[2] for c in CONSTRUCTIONS)

# expand into cells (<=175 each, >=15 each)
cells = []
dom_cycle = itertools.cycle(DOMAINS)
for idx,(cons, rule, budget, regs, lens, note) in enumerate(CONSTRUCTIONS):
    n_cells = max(2, -(-budget // 90))          # aim ~<=90 per cell
    base, rem = divmod(budget, n_cells)
    for j in range(n_cells):
        cnt = base + (1 if j < rem else 0)
        reg = regs[j % len(regs)]
        ln  = lens[j % len(lens)]
        dom = next(dom_cycle)
        # keep domain sensible for a few constructions
        if cons == "numerals_measures_time": dom = ["market_money","travel_transport","health_clinic","daily_conversation"][j%4]
        if cons == "idioms_and_proverbs": dom = "folk_proverbs"
        if cons == "named_entity_passthrough": dom = ["travel_transport","migration_city","government_public","modern_tech","daily_conversation","market_money"][j%6]
        cells.append({
          "cell_id": f"C-{cons.upper().replace('_','-')}-{j+1:02d}",
          "grammar_construction": cons,
          "domain": dom,
          "register": reg if reg in ("casual_peer","respectful_elder","child_directed","formal_written","question","command","exclamation","idiom") else "casual_peer",
          "length_bucket": ln,
          "target_count": cnt,
          "required_vocabulary": [],
          "required_entities": [],
          "grammar_rules_to_embed": sorted(set([rule] + ( ["copula_present"] if cons not in ("present_copula_predication",) else [] ))),
          "notes": note,
        })

# attach vocab/entities deterministically
CORE_V = [v for v in vocabulary_plan["core_verbs"] if not v.startswith("RULE")]
KIN = vocabulary_plan["kinship"]
CULT = vocabulary_plan["culture_specific"]
PLACES = [p for p in vocabulary_plan["place_names"] if not p.startswith("NOTE")]
PEOPLE = [p for p in vocabulary_plan["person_names"] if not p.startswith("RULE")]
for i,c in enumerate(cells):
    c["required_vocabulary"] = [CORE_V[(i*3+k) % len(CORE_V)] for k in range(3)] + \
                               [KIN[(i*2+k) % len(KIN)] for k in range(2)] + \
                               [CULT[(i*2+k) % len(CULT)] for k in range(2)]
    if c["grammar_construction"] == "named_entity_passthrough":
        c["required_entities"] = [PLACES[(i*4+k) % len(PLACES)] for k in range(4)] + [PEOPLE[(i+1) % len(PEOPLE)]]
    else:
        c["required_entities"] = [PLACES[(i*2) % len(PLACES)], PEOPLE[i % len(PEOPLE)]]

total_alloc = sum(c["target_count"] for c in cells)
assert total_alloc == 5000, total_alloc

# min 15 per construction guaranteed by budgets; assert per cell
assert min(c["target_count"] for c in cells) >= 15, min(c["target_count"] for c in cells)

# ---------------------------------------------------------------- PHASE 4: batches
def rule_block(rid):
    r = rules.get(rid)
    if not r: return ""
    ex = "\n".join(f'      HI: {e["hi"]}   GBM: {e["gbm"]}' for e in (r.get("examples") or [])[:3])
    return (f'  [{r["id"]}] {r.get("title","")} (severity={r.get("severity","soft")})\n'
            f'    FORMS: {json.dumps(r.get("forms"), ensure_ascii=False)}\n'
            f'    PATTERN: {r.get("gbm_pattern","")}   HINDI-CONTRAST: {r.get("hindi_contrast","")}\n'
            f'    USAGE (verbatim): {r.get("usage_context","")}\n'
            f'    EXAMPLES:\n{ex}\n')

FEW_SHOT = [
 {"hindi_devanagari":"मैं घर जा रहा हूँ।","garhwali_devanagari":"मि घौर जाणु छौं।","garhwali_roman":"mi ghaur jāṇu chhauṃ.","gloss":"मि=मैं | घौर=घर | जाणु=जा रहा | छौं=हूँ","grammar_tags":["present_progressive","copula_present"],"source_rule":"present_progressive","honorific_tier":"none","register":"casual_peer","length_bucket":"short_3_6","confidence":"high","needs_native_review":False},
 {"hindi_devanagari":"माँ बीमार थी।","garhwali_devanagari":"ब्वै बिमार छी।","garhwali_roman":"bwai bimār chhī.","gloss":"ब्वै=माँ | बिमार=बीमार | छी=थी","grammar_tags":["copula_past"],"source_rule":"copula_past","honorific_tier":"none","register":"casual_peer","length_bucket":"short_3_6","confidence":"high","needs_native_review":False},
 {"hindi_devanagari":"उसने खेत में मंडुवा बोया।","garhwali_devanagari":"वैन सारि मा मंडुवा बोयो।","garhwali_roman":"vain sāri mā maṇḍuvā boyo.","gloss":"वैन=उसने(ERG) | सारि=खेत | मा=में | मंडुवा=मंडुवा | बोयो=बोया","grammar_tags":["past_perfective_transitive","postposition_locative_ma"],"source_rule":"past_perfective_transitive","honorific_tier":"none","register":"casual_peer","length_bucket":"medium_7_14","confidence":"medium","needs_native_review":True},
 {"hindi_devanagari":"आप कोटद्वार कब जाएँगे?","garhwali_devanagari":"आप कोटद्वार कब जाला?","garhwali_roman":"āp koṭadvār kab jālā?","gloss":"आप=आप | कोटद्वार=कोटद्वार | कब=कब | जाला=जाएँगे","grammar_tags":["future_l_marker","question_words_mapping","MORPH-PRON-HON"],"source_rule":"future_l_marker","honorific_tier":"aap","register":"question","length_bucket":"short_3_6","confidence":"medium","needs_native_review":True,"entities":[{"surface":"कोटद्वार","type":"place","copied_verbatim":True}]},
 {"hindi_devanagari":"मेरे भाई की किताब यहाँ नहीं है।","garhwali_devanagari":"म्यर भै की किताब यख नि च।","garhwali_roman":"myar bhai kī kitāb yakh ni ch.","gloss":"म्यर=मेरे | भै=भाई | की=की | किताब=किताब | यख=यहाँ | नि=नहीं | च=है","grammar_tags":["postposition_genitive_concord","negation_ni_na","copula_present"],"source_rule":"postposition_genitive_concord","honorific_tier":"none","register":"casual_peer","length_bucket":"medium_7_14","confidence":"high","needs_native_review":False},
]

WORKER_TEMPLATE = """You are a Hindi->Garhwali translation data generator working under a Dataset Architect.
Produce EXACTLY {N} translation pairs for batch {BATCH_ID}.

CANONICAL DIALECT: {DIALECT}

ASSIGNED CELLS (produce exactly the stated count for each; do not rebalance):
{CELL_SPECS}

GRAMMAR RULES YOU MUST FOLLOW (verbatim from the reference grammar):
{EMBEDDED_RULES}

REQUIRED VOCABULARY (use each at least once across this batch):
{VOCAB}

REQUIRED ENTITIES (copy character-identical to the Hindi side):
{ENTITIES}

GOLD EXAMPLES:
{FEW_SHOT}

HARD RULES
1. Never invent a Garhwali word. If unsure, still produce your best attested form but set
   "confidence": "low" and "needs_native_review": true.
2. Every sentence must be natural spoken Garhwali, not word-for-word transliterated Hindi.
3. No two sentences in this batch may share the same subject+verb+object skeleton.
4. Vary subject gender, person and number across the batch; human subjects 40-60 percent feminine.
5. Provide Devanagari AND Roman for the Garhwali side, plus a word-by-word gloss.
6. These tokens are ABSOLUTE REJECTS inside garhwali_devanagari: है हैं हूँ हो था थी थे थीं नहीं में को
   रहा रही रहे "ने" (as ergative) "के" (as genitive) "के साथ" and Hindi future endings -ऊँगा/-एगा/-एँगे.
7. Passive, causative and subjunctive constructions are UNDOCUMENTED for this language: do not generate
   them. If a source sentence requires one, skip it and emit nothing for that slot.
8. Place and person names must appear character-identical on both sides.
9. Only canonical-dialect forms go in garhwali_devanagari; any variant goes in dialect_variant_note.
10. Output a valid JSON array only. No commentary.

SCHEMA (every key required on every record):
{RECORD_SCHEMA}
"""

batches = []
cur, cur_cells, bidx = 0, [], 1
def flush():
    global cur, cur_cells, bidx
    if not cur_cells: return
    ids = [c["cell_id"] for c in cur_cells]
    rids, vocab, ents = [], [], []
    for c in cur_cells:
        rids += c["grammar_rules_to_embed"]; vocab += c["required_vocabulary"]; ents += c["required_entities"]
    rids = sorted(set(rids)); vocab = sorted(set(vocab)); ents = sorted(set(ents))
    specs = "\n".join(
      f'  - {c["cell_id"]}: {c["target_count"]} pairs | construction={c["grammar_construction"]} | '
      f'domain={c["domain"]} | register={c["register"]} | length={c["length_bucket"]}\n    note: {c["notes"]}'
      for c in cur_cells)
    wp = WORKER_TEMPLATE.format(
      N=cur, BATCH_ID=f"B-{bidx:02d}", DIALECT=CANONICAL_DIALECT, CELL_SPECS=specs,
      EMBEDDED_RULES="".join(rule_block(r) for r in rids),
      VOCAB=", ".join(vocab), ENTITIES=", ".join(ents),
      FEW_SHOT=json.dumps(FEW_SHOT, ensure_ascii=False, indent=2),
      RECORD_SCHEMA=json.dumps(record_schema, ensure_ascii=False, indent=2))
    batches.append({"batch_id": f"B-{bidx:02d}", "cell_ids": ids, "size": cur, "worker_prompt": wp})
    bidx += 1; cur, cur_cells = 0, []

for c in cells:
    if cur + c["target_count"] > 175 and cur >= 100:
        flush()
    cur += c["target_count"]; cur_cells.append(c)
flush()
assert sum(b["size"] for b in batches) == 5000
assert all(100 <= b["size"] <= 200 for b in batches), [b["size"] for b in batches]

plan = {
  "grammar_audit": grammar_audit,
  "canonical_dialect": CANONICAL_DIALECT,
  "coverage_matrix": cells,
  "total_allocated": total_alloc,
  "vocabulary_plan": vocabulary_plan,
  "record_schema": record_schema,
  "rejection_rules": rejection_rules,
  "batches": batches,
  "splits": {
    "train": 4300, "dev": 250, "test": 250, "native_review_holdout": 200,
    "test_split_strategy": (
      "NOT random. The 250-row test set is held out BY CONSTRUCTION x DOMAIN: reserve whole cells, not "
      "sampled rows. Specifically hold out (a) every row of C-NAMED-ENTITY-PASSTHROUGH-04 and -05 "
      "(unseen entity generalisation), (b) two whole domains - emergency and modern_tech - across all "
      "constructions, (c) C-PAST-PERFECTIVE-TRANSITIVE-ERGATIVE-04 (the hardest construction) and "
      "(d) all discourse_multi rows from C-DISCOURSE-MULTI-SENTENCE-02. Dev (250) is drawn the same way "
      "from different cells so dev and test never share a cell. No lexical type may appear in test that "
      "has zero occurrences in train - measure and report train/test vocabulary overlap explicitly, since "
      "the V2 failure was caused by an artificially disjoint template split that looked like a clean split. "
      "The 200-row native_review_holdout is stratified: 15 rows from each of the 10 highest-risk "
      "constructions plus 50 rows sampled from every needs_native_review=true row, and is NEVER trained on "
      "and NEVER auto-scored - it exists only for human adequacy/fluency rating. "
      "check_leakage.py must run on the final splits and exit nonzero on any collision."),
  },
  "evaluation_rubric": {
    "metrics": [
      "grammar_rule_compliance: percent of rows passing all HARD-LEAK-* regex validators in grammar_rules_expanded_conservative.jsonl (run via the existing grammar_flags() validator).",
      "agreement_compliance: percent of rows passing AGREEMENT-GEN / -ERG / -ADJ / -COP checks (sampled 30 rows per batch by a second-pass LLM auditor plus deterministic checks where regex-expressible).",
      "schema_validity: percent of rows with all keys present and enums respected.",
      "duplicate_rate: percent of rows with char-5gram Jaccard >= 0.80 against the accepted pool, plus SVO-skeleton repeat rate within batch.",
      "lexical_diversity: type-token ratio on the Garhwali side, and NEW-TYPE YIELD = count of Garhwali word types not already in the accepted pool (this is the metric that actually fixes the V2 failure).",
      "entity_balance: local vs non-local entity ratio, and entity verbatim-copy rate.",
      "gender_balance: feminine share of human subjects.",
      "coverage_delta: rows accepted per matrix cell vs cell target.",
      "review_load: share of rows with needs_native_review=true.",
    ],
    "accept_threshold": {
      "grammar_rule_compliance": ">= 0.98", "schema_validity": "== 1.00", "duplicate_rate": "<= 0.02",
      "type_token_ratio_gbm": ">= 0.35", "new_type_yield_per_100_rows": ">= 25",
      "entity_verbatim_copy_rate": "== 1.00", "gender_balance": "0.40 - 0.60",
      "cell_fill_accuracy": "every assigned cell within +/-2 of its target count",
    },
    "regenerate_threshold": {
      "grammar_rule_compliance": "0.85 - 0.98 -> regenerate only the failing rows, same batch id, suffix -R1",
      "duplicate_rate": "0.02 - 0.10 -> regenerate the duplicated rows with an explicit do-not-repeat list",
      "new_type_yield_per_100_rows": "10 - 25 -> regenerate with an expanded REQUIRED VOCABULARY block",
      "max_regeneration_rounds": 2,
    },
    "human_escalation_triggers": [
      "grammar_rule_compliance < 0.85 on any batch -> stop the run, re-audit the embedded rules, escalate.",
      "Any row using a passive, causative, subjunctive or numeral form -> native elicitation queue.",
      "Any row touching an item in grammar_audit.conflicts_for_human_review (2sg future -ली/-ले, मेरु vs म्यर, साथ vs दगड़, instrumental से, मैं vs मि).",
      "needs_native_review rate > 0.35 in a batch -> the vocabulary supplied to that batch is too thin; escalate before regenerating.",
      "Two consecutive failed regeneration rounds on the same cell.",
      "Any batch whose new_type_yield collapses below 10 per 100 rows -> the generator has started template-looping, which is the exact V2 failure mode.",
    ],
    "matrix_update_procedure": (
      "After each ACCEPTED batch: (1) append rows to the accepted pool and rebuild the 5-gram dup index; "
      "(2) decrement each cell's remaining count by the rows actually accepted for that cell; "
      "(3) recompute pool-wide TTR, entity balance and gender balance and write them to "
      "research/experiment_ledger.csv; (4) subtract every Garhwali word type now covered from the "
      "REQUIRED VOCABULARY pool so later batches are forced onto unseen vocabulary; (5) if a cell is "
      "short after two regeneration rounds, reallocate its deficit to the same construction in a "
      "different domain rather than dropping the construction."),
  },
  "risks_and_open_questions": [
    "R1 (critical): every input record is human_verified=false / training_ready_gold=false. This plan yields 5000 CANDIDATES. Nothing here may be trained on as gold until the 200-row native holdout is rated and the needs_native_review queue is cleared.",
    "R2 (critical): the generating LLM has almost no genuine Garhwali in pretraining. Grammar-rule compliance can be 0.99 while the output is still not natural Garhwali. The regex validators measure LEAKAGE, not ADEQUACY - only the human holdout measures adequacy. Do not report rule compliance as a quality score.",
    "R3: numeral forms are undocumented - 180 pairs (numerals_measures_time) are blocked on native elicitation before batch generation.",
    "R4: passive / causative / subjunctive / perfect / compound-verb paradigms are missing entirely, so the resulting model will have real capability holes even if this plan executes perfectly. Recommend a follow-up elicitation session before V4.",
    "R5: source material is OCR-derived from Grierson and Chatak; one token is already quarantined. Systematic OCR error in the paradigms would propagate into all 5000 rows.",
    "R6: 5000 pairs at ~35 percent TTR is still a small corpus. Expect it to fix hallucination-on-common-input, not to produce a generally fluent translator. Set expectations accordingly in the release notes.",
    "R7: the V2 test split looked clean and scored chrF++ 83 while the model was broken. Any V3 evaluation MUST report train/test vocabulary overlap and out-of-domain performance alongside BLEU/chrF++, and must never be described as accuracy.",
    "Q1: is Srinagariya the right canonical dialect for the intended users, or should Tehriyali be canonical? This choice is baked into every one of the 5000 rows.",
    "Q2: who is the native reviewer, and what is their realistic throughput? At 200 rows/hour the 200-row holdout is 1 hour but the full needs_native_review queue could be 20+ hours.",
    "Q3: should V3 replace the V2 corpus entirely or be trained jointly with it? Recommendation: replace - V2's 136-type closed vocabulary is actively harmful as training signal.",
    "Q4: the 2sg future -ली/-ले vs 3sg.f -लि clash must be adjudicated before batches containing future_tense cells are run.",
  ],
}

out = os.path.join(ROOT, "plans", "V3_DATASET_PLAN.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(plan, f, ensure_ascii=False, indent=2)

print("cells:", len(cells), "batches:", len(batches), "total:", total_alloc)
print("batch sizes:", sorted(set(b["size"] for b in batches)))
print("constructions:", len(CONSTRUCTIONS))
print("splits sum:", sum(v for k,v in plan["splits"].items() if isinstance(v,int)))
print("written:", out, os.path.getsize(out), "bytes")
