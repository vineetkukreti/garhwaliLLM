# Garhwali Negation Grammar & Quality Gate Specification (V4 / V4.1)

**Document ID:** `SPEC-GRAM-NEG-01`  
**Status:** Expert Curated & Verified  
**Linguistic Basis:** Central Garhwali Reference Base (Dr. Govind Chatak 1959, Grierson LSI Vol IX Pt IV, Uttarakhandi Bhasha Negation Tutorial, Hindwi Garhwali Lexicon)  
**Target Variety:** Central Srinagariya / Normalized Garhwali  

---

## 1. Executive Summary & Core Principle

In Hindi ↔ Garhwali Machine Translation, **negation is not a mechanical word replacement problem** (`नहीं → नि` or `मत → नि/जन`). It is a grammatical structural operation whose surface realization depends on:
1. **Sentence Type / Mood:** Declarative statement vs. Prohibitive imperative vs. Question tag.
2. **Predicate Class:** Finite action verb vs. Stative/copular verb vs. Existential clause.
3. **Particle Placement:** Negation particles in Garhwali normally **immediately precede** the verbal or copular element (`नि + VERB`, `नि + COPULA`).
4. **Lexicalization:** Idiomatic negative pronouns and adverbs (`क्वी ना`, `कुजणी`, `नथर`) supersede analytic construction.

---

## 2. Garhwali Negation Ontology

```
                         NEGATION (नषेध / निषेध)
                                    │
    ┌───────────────────────────────┼──────────────────────────────┐
    ▼                               ▼                              ▼
DECLARATIVE VERBAL              PROHIBITIVE                  LEXICALIZED
(निश्चयात्मक निषेध)            (आज्ञार्थक निषेध / मनाही)        (रूढ़ निषेध)
    │                               │                              │
    ├─ Present Habitual             ├─ Negative Command            ├─ Negative Pronoun
    │  (नि जांदु / नि द्यखुन्द)     │  (जन जा / नि बणा)           │  (क्वी ना / क्वे नि = कोई नहीं)
    ├─ Past Perfective              ├─ Particle Hierarchy          ├─ Idiomatic Adverb
    │  (नि गे / नि आयो)             │  (जन, झनि, नि, न, जनी)      │  (कुजणी = ना जाने)
    ├─ Future Tense                 └─ Hindi मत LEAK BANNED       └─ Conditional Negative
    │  (नि जौलु / नि होली)                                         │  (नथर = नहीं तो)
    └─ Copular / Existential                                       
       (नि छौ / नि च / नि छन)
```

---

## 3. Structural Rules & Templates

### Rule 1: Declarative Verbal Negation (`X + [OBJ] + नि + VERB`)
In declarative sentences, the primary negative marker is **नि** (dialectal: **ना**, **नी**, **न**). It must be placed **immediately before the finite verb**. The verbal element retains its full tense, aspect, person, number, and gender inflection.

* **Affirmative:** `मि फिल्म द्यखुन्द।` (मैं फिल्म देखता हूँ।)
* **Negative:** `मि फिल्म नि द्यखुन्द।` (मैं फिल्म नहीं देखता हूँ।)
* **Habitual:** `मि वख नि जांदु।` (मैं वहाँ नहीं जाता हूँ।)
* **Past:** `वो ब्याळ स्कूल नि गे।` (वह कल स्कूल नहीं गया।)
* **Future:** `मि नि जौलु।` (मैं नहीं जाऊँगा।)

> **Quality Gate Enforcement:** Hindi `नहीं` is an absolute zero-tolerance error in Garhwali target output (`GATE1_FAIL`). Post-verbal placement (`*द्यखुन्द नि`) is ungrammatical and rejected.

---

### Rule 2: Copular & Existential Negation (`X + Y + नि + COPULA`)
When negating copular or existential sentences with "होना" (`छौ`, `च`, `छन`, `छी`, `छा`), **नि** precedes the copula.

* **Copular (First Person):**
  * Hindi: `मैं शिक्षक नहीं हूँ।`
  * Garhwali: `मि मास्टर नि छौ।` (Complement + `नि` + Copula)
* **Copular (Provenance/Locative):**
  * Hindi: `मैं ऋषिकेश का नहीं हूँ।`
  * Garhwali: `मि रिसकेस को नि छौ।`
* **Demonstrative / Identifying:**
  * Hindi: `यह मेरा घर नहीं है।`
  * Garhwali: `यो म्यार घर नि च।`
* **Existential:**
  * Hindi: `हमारे पास पैसे नहीं हैं।`
  * Garhwali: `हमा दगड़ि टका नि छन।`

> **Quality Gate Enforcement:** Calqued reverse word order (`*च नि`, `*छौ नि`) is flagged as post-copular leakage (`GATE1_FAIL`).

---

### Rule 3: Negative Imperative / Prohibition (Hindi `मत` → Garhwali `जन` / `नि` / `झनि`)
Hindi prohibitive commands with **मत** are functionally distinct from declarative negation:
* **Hindi:** `तुम वहाँ नहीं जाते।` → Declarative (`NEG_DECLARATIVE`)
* **Hindi:** `तुम वहाँ मत जाओ।` → Prohibition (`NEG_IMPERATIVE / PROHIBITIVE`)

In Garhwali, prohibitions are expressed using **जन** or **झनि** (Central Srinagariya), or **नि / न** before the imperative verb:
* `वहाँ मत बना।` → `वख नि बणा।` / `वख जन बणा।`
* `वहाँ मत जाओ।` → `वख जन जा।` / `वख नि जावा।`
* `शोर मत करो।` → `हल्ला जन करा।`
* `झूठ मत बोलो।` → `कूड जन बोला।`
* `गंदा पानी मत पियो।` → `गंदो पाणी जन प्यावा।`

> **Quality Gate Enforcement:** Target containing Hindi `मत` is strictly banned (`GATE1_FAIL`). When Hindi source contains `मत`, target must employ native markers (`जन`, `झनि`, `जनी`, `नि`, `न`, `ना`).

---

### Rule 4: Lexicalized Negation
Specific Hindi negative collocations must be mapped to native lexical units:

| Hindi Expression | Semantic Category | Garhwali Equivalent | Example |
| :--- | :--- | :--- | :--- |
| **कोई नहीं** | Negative Indefinite Pronoun | `क्वी ना` / `क्वे नि` | `घर मा क्वी ना च।` (घर में कोई नहीं है।) |
| **ना जाने** | Lexicalized Epistemic Adverb | `कुजणी` | `कुजणी वो कख गे।` (ना जाने वह कहाँ गया।) |
| **नहीं तो** | Conditional Disjunctive | `नथर` | `छिटो करा नथर अबेर ह्वे जाळि।` (जल्दी करो नहीं तो देर हो जाएगी।) |

---

### Rule 5: Disambiguation of Question Tag `न`
The Devanagari particle **न** can function as:
1. Sentence-internal negative particle (e.g., `खिचखिच्याट भल न हुँछ`).
2. Sentence-final confirmation question tag (e.g., `तु जैल्यु न?` ≈ `तुम जाओगे न?`).

> **Rule:** Sentence-final tag questions carry **positive polarity** with `question_tag=true`. They must NOT be parsed or evaluated as sentence negation.
