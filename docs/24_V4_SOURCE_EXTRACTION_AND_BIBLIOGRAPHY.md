# 04: V4 Source Literature Extraction & Bibliography
**Garhwali Neural Machine Translation (Phase 4)**  
**Document Code:** `V4-DOC-04`  
**Status:** Scholarly Inventory & Extraction Register

---

## 1. Overview of Linguistic Assets

Phase 4 moves beyond automated synthetic generation by grounding the dataset directly in **authoritative scholarly grammars, native lexicons, and archival field records**. This document details the exact source inventory, extraction status, and integration strategy for V4.

---

## 2. Ingested Local Assets (`/home/vineet/Downloads/garhwali-wor_meaning/`)

### 2.1 Dr. Govind Chatak: *Garhwali Bhasha* (1959)
* **File:** `2015.347446.Gadwali-Bhasha_text.pdf`
* **Status:** **100% Extracted.** 2,951 lines stored at:  
  [`v4_preparation/linguistic_source_books/govind_chatak_gadwali_bhasha.txt`](file:///home/vineet/Desktop/Garhwali%20MT%20model/v4_preparation/linguistic_source_books/govind_chatak_gadwali_bhasha.txt)
* **Key Chapters Extracted for V4:**
  - **§81–88: Noun Morphology & Gender:** Suffixation for feminine conversion (`-इ`, `-इणी`, `-आणी`) and plural formation.
  - **§89–94: Case Systems (Karak & Parsarg):** The 8-case system of Garhwali, explicitly formalizing the ergative `-न` agent marker.
  - **§96–105: Pronominal Declensions:** Complete declension tables across 1st (*मी / हाम*), 2nd (*तू / तुम*), and 3rd (*यो / वो*) persons.
  - **§106–116: Adjectives & Numerals:** Cardinal numbers 1–100, fractions (*अध्धो, देड, अढाई*), and ordinal concord.
  - **§124–150: Verbal Morphology & Conjugation:** The synthetic habitual in `-द / -दि`, the progressive in `-णु / -णी`, and the compound auxiliaries.
  - **§153–159: Indeclinables & Negation:** Formal definition of the prohibitive particle **`जन`** and declarative **`नि`**.
  - **§163: Comparative Dialectology:** Parallel parables demonstrating dialectal shifts between *Srinagari, Salani, Rathi, Badhani, Dasaulya, Nagpuria, and Tehriyali*.

### 2.2 Native Speaker Vernacular Glossary (DOCX)
* **File:** `412073652-Garhwali-Hindi-docx.docx` (Scribd Document ID 412073652)
* **Status:** **100% Extracted.** 634 verified native word pairs stored at:  
  [`v4_preparation/linguistic_source_books/garhwali_hindi_glossary_from_docx.jsonl`](file:///home/vineet/Desktop/Garhwali%20MT%20model/v4_preparation/linguistic_source_books/garhwali_hindi_glossary_from_docx.jsonl)
* **Representative High-Value Lemmas Extracted:**
  - *मवासी* (परिवार / family)
  - *ओबरू* (भैंस बांधने की जगह / cattle shed)
  - *डोखरू / डोखरा* (खेत / terraced field)
  - *सेरा* (सिंचित खेत / irrigated field)
  - *बओलु* (नहर / water canal)
  - *उकाल* (चढ़ाई / uphill climb)
  - *उन्दार / उन्यार* (ढलान / downhill descent)
  - *बरखा-बत्वाणी* (बारिश और तेज हवा / rainstorm)
  - *कुड़ी* (मकान / house)
  - *खादारू* (दीवार की अलमारी / wall niche)
  - *डालू* (पेड़ / tree)
  - *च्यूं* (मशरूम / mushroom)
  - *खिकतात* (अकारण हँसना / laughing without reason)

### 2.3 Scanned Archival Dictionaries (Image Scans)
* **File 1:** `904074868-Garhwali-Hindi-Dictionary-Uttarakhand-Garwali-Gadwali.pdf` (239 pages, Scribd ID 904074868).
* **File 2:** `942688377-हिंदी-गढ-वाली-शब-दकोश.pdf` (32 pages, Scribd ID 942688377).
* **Usage:** Queued for targeted extraction of rare verbal roots and dialectal variants.

---

## 3. High-Priority Documents on Scribd Premium

To complete the Phase 4 corpus, download the following items using your **Scribd Premium** account (`https://www.scribd.com/home`) and save them to `/home/vineet/Downloads/garhwali-wor_meaning/`:

| Document Title | Author / Institution | Length | Value for Phase 4 MT |
| :--- | :--- | :---: | :--- |
| **Garhwali Syntax Analysis Dissertation** | **Dr. Anoop Chandra Chandola** (University of Chicago PhD) | 110 pages | **The ultimate syntactic authority.** Contains transformational phrase rules, postpositional hierarchies, and subordinating clauses. |
| **Common Garhwali Phrases and Translations** | Academic Lexicographer | 4–10 pages | Authentic everyday colloquial dialogue across greetings, buying, farming, and health. |
| **Dictionary of English-Garhwali-Hindi** | Lexicographical Team | Multilingual dictionary | Multi-thousand lexical alignments for expanding vocabulary breadth. |
| **Animal Commands of Garhwali and Linguistic Implications** | Dr. Anoop Chandra Chandola | Research monograph | Phonology, ideophones, and reduplication morphology. |
| **Garhwali Grammar & Phonology Articles** | **Bhishma Kukreti** | Monographs | Vowel length systems and central dialect grammatical boundaries. |

---

## 4. Open-Access Archival Reference

* **Title:** *Linguistic Survey of India (LSI), Vol. IX, Part IV: Pahari Languages and Gujuri*
* **Author:** Sir George Abraham Grierson (1916)
* **Accession:** Internet Archive ([`dli.pahar.2036`](https://archive.org/details/dli.pahar.2036))
* **Linguistic Significance:**
  - Provides side-by-side parallel text specimens of the *Parable of the Prodigal Son* across all Garhwali dialects.
  - Documents complete cardinal numerals from 1 to 100 with historical phonological shifts from Sanskrit and Prakrit.
