# Data Sources, Acquisition, and Rights

## 1. Verified source map

The research found no large, clearly licensed, directly downloadable Garhwali-Hindi training corpus. The available landscape must be handled by source class.

| Source | What it provides | Training use | Priority | Required action |
|---|---|---|---|---|
| Google IndicGenBench FLORES-IN | Professional English<->Garhwali and English<->Hindi multi-way translations | **No; benchmark only** | Immediate | Download, align, freeze, hash |
| PahariLI | Labeled monolingual sentences for Garhwali, Kumaoni, Dogri, Nepali; repo marked Apache-2.0 | Auxiliary only after provenance audit | High | Extract `gbm`; inspect duplicates/source history |
| English-Garhwali SMT study corpus | Paper reports 30k manually translated English-Garhwali pairs and 40k monolingual sentences | Potentially excellent, but unavailable/rights unknown | Highest outreach | Contact author/JNU and negotiate access/license |
| BHASHINI/Bhashadaan | Official collection initiative for Garhwali/Kumaoni text and voice | Only datasets whose download terms permit it | High | Search ULCA; contact DIBD/ITDA; record dataset terms |
| Aakhar dictionary | Garhwali/Hindi/English words and everyday expressions | No bulk use without permission | High outreach | Ask project for dataset/API and training license |
| Wikimedia Incubator `Wp/gbm` | Open Garhwali pages | Monolingual, with attribution/share-alike compliance | Medium | Export through Wikimedia APIs/dumps; store revision URLs |
| VAANI | District-level spontaneous speech and some transcripts across many Indian languages | Phase 2, if Garhwali/district records and license are confirmed | Later | Inspect exact language/district metadata and terms |
| Local authors, magazines, publishers, schools | Garhwali prose, stories, textbooks, articles | Only public-domain or written permission | High | Partnership and rights agreement |
| YouTube channels | Large amount of spoken/sung Garhwali | Only CC BY content that qualifies or explicit written permission | Later | Obtain permission; retain license snapshot and channel/video IDs |
| Community contributors | Original Garhwali sentences, translations, audio | Yes under signed contribution terms | Highest | Build consented collection workflow |
| IIT Bombay Hindi-English corpus | Large Hindi-English transfer/pivot corpus | Research use subject to corpus terms; not Garhwali data | Optional | Keep separate; verify intended deployment license |

## 2. The most important public resource: IndicGenBench

Google's IndicGenBench FLORES-IN dataset:

- Covers 29 Indic languages, including Garhwali (`gbm`), Hindi (`hi`), and English.
- Is multi-way parallel and contains professionally produced human translations.
- Is marked CC BY-SA 4.0.
- Explicitly states it is intended for evaluation and should not be included in LLM pretraining.
- Contains a benchmark canary string.

Use it to create:

- Garhwali -> English test.
- English -> Garhwali test.
- Garhwali -> Hindi test by aligning the common English source/example ID.
- Hindi -> Garhwali test by reversing the aligned pair.

Before aligning, verify that split, source text, and record ordering/identifier match across language files. Never assume two rows align only because they share an array index.

Store it only under `data/benchmark/indicgenbench/`. Add its text hashes to a denylist checked against every candidate training record.

## 3. PahariLI: useful but not parallel

The PahariLI repository reports 44,014 training sentences and 11,004 test sentences across four Pahari/Northern Indo-Aryan languages, with ISO language labels, and the repository displays an Apache-2.0 license.

Use its Garhwali rows for:

- Training or validating a Garhwali-vs-Hindi/Kumaoni language identifier.
- Tokenizer coverage analysis.
- Optional language-adaptive denoising/continued pretraining.
- Finding vocabulary and spelling variants for native-speaker review.

Do not turn it into parallel data by accepting automatic Hindi translations as gold. Machine translations can create a silver candidate pool, but native speakers must accept or correct each sentence used as gold.

Repository-level licensing may not fully establish the rights provenance of every underlying sentence. Before public or commercial release, inspect the paper/repository history and ask the maintainer to confirm source provenance.

## 4. Previously developed 30k English-Garhwali corpus

A 2019 paper by Arushi Uniyal reports:

- 40,000 monolingual Garhwali sentences drawn from a monthly magazine via OCR, Bible excerpts, and internet blogs.
- 30,000 manually translated English-Garhwali sentence pairs based on general-domain English sentences from ILCI.
- Moses and Microsoft Translator Hub systems trained on the corpus.

This proves that substantial work exists, but the paper does not provide a verified public dataset download or a reusable license. Treat it as an **outreach lead**, not as acquired data.

Recommended request:

1. Contact the author and JNU School of Sanskrit and Indic Studies.
2. Ask whether sentence pairs, split files, metadata, and orthography guidelines survive.
3. Ask who owns the ILCI source sentences and Garhwali translations.
4. Request explicit rights for research training, redistribution, derivative datasets, and commercial deployment separately.
5. Offer attribution, co-authorship where warranted, corpus cleanup, and a controlled-access release.

Do not reconstruct their data by scraping sources named in the paper.

## 5. BHASHINI, Bhashadaan, ITDA, and local institutions

A December 2025 Government of India press release states that BHASHINI and the Government of Uttarakhand are pursuing Garhwali and Kumaoni dataset collection through community participation, Bhashadaan, and state collaboration. This is a partnership opportunity, not confirmation of a currently downloadable training corpus.

Contact:

- Digital India BHASHINI Division/ULCA support.
- Information Technology Development Agency, Uttarakhand.
- NIC Uttarakhand.
- Hemvati Nandan Bahuguna Garhwal University language/linguistics departments.
- Uttarakhand Open University.
- SCERT Uttarakhand and schoolbook rights holders.
- Local language academies, publishers, and writers' associations.

Ask each organization for a data inventory and the exact terms for training, redistribution, model publication, and commercial use.

## 6. Aakhar and other dictionaries

Aakhar presents itself as an Uttarakhandi short dictionary covering Hindi, English, Garhwali, Kumaoni, and Jaunsari. It is a promising lexicon and phrase source, but the public site does not by itself grant permission to scrape or train on the entries.

Ask for:

- A structured export or API.
- Entry-level dialect and part-of-speech metadata.
- Contributor provenance.
- Permission for model training.
- Permission to redistribute derived examples or only trained weights.
- A preferred attribution statement.

Dictionary entries alone are insufficient for translation. For each approved word, native speakers should write 2-5 natural example sentences across distinct senses.

## 7. Wikimedia material

The Wikimedia Incubator has an open Garhwali test wiki (`Wp/gbm`). Wikimedia text is generally reusable under its stated CC BY-SA terms, subject to attribution, share-alike, revision history, and page-specific exceptions.

Acquisition rules:

- Use the official export/API rather than copying rendered pages manually.
- Save page title, revision ID, revision timestamp, URL, and license.
- Remove templates, menus, citations, and multilingual boilerplate.
- Deduplicate repeated article fragments.
- Keep it monolingual unless a human aligns/translates it.
- Preserve an attribution manifest in any dataset release.

## 8. Books, magazines, blogs, newspapers, and PDFs

Classify every item before extraction:

| Rights state | Action |
|---|---|
| Public domain confirmed | Ingest; record why and the jurisdiction/date basis |
| CC BY / CC BY-SA | Ingest with required attribution and compatible release plan |
| CC BY-NC | Research-only bucket; exclude from commercial model builds |
| Written permission | Ingest within the exact granted scope |
| “Free PDF” but no license | Quarantine; request permission |
| Copyrighted commercial book/song/magazine | Do not ingest without permission |
| Unknown | Quarantine |

OCR is a method of extraction, not a grant of rights.

For approved scanned material:

1. Preserve the original scan checksum.
2. OCR Devanagari.
3. Store raw OCR and corrected text separately.
4. Correct page headers, footers, broken lines, and character confusions.
5. Segment into sentences.
6. Retain page-level provenance.
7. Translate and review only after the monolingual text passes correction.

## 9. YouTube and online video

YouTube's Terms generally prohibit downloading or otherwise using content except as authorized by the service or with prior written permission from YouTube and relevant rights holders. YouTube's Creative Commons option uses CC BY, which permits reuse subject to attribution, but a uploader may not own all music, performances, or footage embedded in a video.

Admit a video only if one of these is true:

- It is your own recording and all speakers/performers consented.
- The channel owner gives written permission covering audio extraction, transcription, translation, model training, derived datasets, and intended commercial/research use.
- It is validly published under CC BY and no third-party rights conflict is apparent.

Songs are a low-priority source for general translation because lyrics are repetitive, poetic, copyrighted, and acoustically difficult. Prefer interviews, conversations, oral histories, public-service explanations, lectures, and storytelling.

## 10. Community collection: the recommended primary source

Build a simple contribution portal or spreadsheet with:

- Garhwali sentence.
- Hindi translation.
- Optional English translation.
- Dialect/region.
- Domain.
- Formality.
- Contributor ID (pseudonymous in public release).
- Whether the contributor wrote the source or translated a prompt.
- Consent/license checkbox plus signed version.
- Reviewer and adjudication status.

Pay contributors where possible. A fair, well-managed native-speaker program creates higher-quality and cleaner rights than opportunistic web scraping.

## 11. Source acceptance checklist

A source enters `raw/approved/` only when all answers are yes:

- Is the source identity stable and recorded?
- Do we have a license or written permission?
- Does it cover model training?
- Does it cover redistribution of text, or is redistribution prohibited?
- Does it cover commercial use if the target build is commercial?
- Are attribution requirements implementable?
- Are personal data and speaker consent handled?
- Can records be deleted later if consent is withdrawn?
- Is the content actually Garhwali rather than Hindi/Kumaoni/Jaunsari?
- Is the source kept out of the benchmark if used for training?

## 12. Rights manifest

Every source gets one row in `data/manifests/source_registry.csv` with:

```text
source_id,title,provider,url,acquired_at,content_type,language,
license_name,license_url,permission_file,commercial_allowed,
redistribution_allowed,attribution_required,personal_data,
training_bucket,status,notes
```

Training scripts should accept only `status=approved` and a bucket compatible with the intended release.

