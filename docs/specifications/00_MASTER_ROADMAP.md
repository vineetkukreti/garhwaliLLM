# Master Roadmap: Garhwali-Hindi Translation System

## Current prototype snapshot

As of 2026-09-01, the repository has a working mT5-small prototype for Hindi <-> Garhwali text translation, a cleaned experimental corpus package, a standalone Colab notebook, and a local FastAPI/browser demo.

Current prototype facts:

- Working directions: `hi -> gbm` and `gbm -> hi`.
- Current experimental training package: `garhwali_mt_colab_train_data_2026-08-31.zip`.
- Current cleaned split counts: train 6,462 / validation 405 / test 373.
- Duplicate/conflict audit: 0 exact directed duplicates, 0 identical source-target rows, 0 same-source conflicting target groups.
- Cross-split leakage audit: 0 pair-group overlap across train/validation/test.
- Local demo: `app.main:app` serves the translator UI at `/`, API docs at `/docs`, and translation at `/v1/translate`.
- Speech demo: Sarvam speech-to-text for dictation and Sarvam text-to-speech for output playback; Garhwali speech is proxied through Hindi (`hi-IN`) because Sarvam has no Garhwali code.

This is still a prototype. The current corpus is useful for pipeline validation and demonstration, but it is not a replacement for the 10,000+ native-speaker-reviewed pair target below.

## 1. Direct recommendation

Build **Garhwali <-> Hindi first**. Hindi and Garhwali use Devanagari, Hindi translators are easier to recruit locally, and Hindi can later serve as a pivot to English. Treat English as a second language pair, not an equal requirement in the first release.

The final product should initially be a specialized machine-translation service:

```text
Garhwali text -> normalization -> language/direction check -> translation model
              -> safety/quality checks -> translated Hindi -> API/UI response
```

This is still built using a pretrained language model, but it is not sensible to train a new foundational LLM from scratch on your hardware. Fine-tuning gives you pretrained Devanagari, Hindi, grammar, and general semantic knowledge while your corpus teaches the Garhwali mapping.

## 2. Definition of success

Version 1 is complete when all of the following are true:

- It translates both `gbm -> hi` and `hi -> gbm`.
- It accepts Unicode Devanagari text and returns Unicode Devanagari text.
- It has a frozen benchmark that never entered training.
- Every training row has provenance and a rights status.
- At least 10,000 pairs have passed bilingual review; at least 2,000 have passed independent adjudication.
- It reports chrF++, SacreBLEU, entity/number preservation, and human adequacy/fluency.
- A FastAPI endpoint and command-line client can run the selected model.
- Model, dataset, benchmark, and experiment cards document limitations.

Do not set a target such as “90% accuracy.” Translation does not have a single natural accuracy measure. Establish a baseline, compare fixed metrics, and define product thresholds using human judgments.

## 3. System architecture

```mermaid
flowchart TD
    A[Licensed source material] --> B[Raw immutable storage]
    B --> C[Extraction and provenance]
    C --> D[Normalization and filtering]
    D --> E[Translation annotation]
    E --> F[Review and adjudication]
    F --> G[Gold corpus]
    G --> H[Model training]
    I[Immutable benchmark] --> J[Evaluation]
    H --> J
    J --> K[Model registry]
    K --> L[CLI and FastAPI]
```

The benchmark has no arrow into training. Enforce this structurally by storing it in a separate directory and hashing it.

## 4. Project stages and exit gates

### Stage 0 - Governance and scope

Decide:

- Primary pair: Garhwali-Hindi.
- Script: Devanagari; optionally retain original Romanized input as a separate field.
- Initial domain: everyday conversation, public services, education, agriculture, healthcare navigation, stories, and general information.
- Dialect policy: preserve dialect labels when known; never silently rewrite all variants into one form.
- Release intent: research-only or commercial. This controls which datasets can enter the corpus.

Exit gate: a one-page scope statement, contributor consent form, annotation agreement, and rights policy exist.

### Stage 1 - Benchmark before training

Build the evaluation set first. Google IndicGenBench FLORES-IN is a professionally translated, multi-way parallel benchmark that includes English, Hindi, and Garhwali. Align the Garhwali and Hindi records through their common English source or stable example identifier, but keep the result evaluation-only. Its dataset card explicitly says it must not appear in model pretraining.

Also build a local challenge set of 300-500 sentences covering:

- Dialect variants.
- Honorifics and social register.
- Gender, number, and case agreement.
- Negation and questions.
- Dates, money, measurements, and phone-like numbers.
- Names and Uttarakhand locations.
- Idioms and culturally specific expressions.
- Hindi-Garhwali code mixing.

Exit gate: benchmark files, source manifest, hash manifest, and evaluation script are frozen.

### Stage 2 - Seed corpus

Create 2,000-5,000 gold pairs manually. Start with sentences that are:

- Short enough for unambiguous annotation.
- Representative of daily use.
- Balanced across domains and grammatical structures.
- Written by or reviewed by native speakers.

Avoid constructing the whole corpus by translating a list of nearly identical Hindi templates. Diversity matters.

Exit gate: at least 95% of sampled records pass language, meaning, and provenance audit.

### Stage 3 - Baseline models

Train the same corpus on:

1. mT5-small.
2. ByT5-small.
3. A no-fine-tuning or prompt-only multilingual model for comparison.

Keep data, splits, decoding settings, and evaluation fixed. Change one important variable at a time.

Exit gate: reproducible baseline report and error taxonomy.

### Stage 4 - Corpus expansion

Use baseline errors to decide what data to collect next. Expand toward 10,000-30,000 reviewed pairs through:

- Native-speaker translation.
- Permissioned magazines/books/blogs with manual sentence alignment.
- Community submissions.
- Dictionary-driven examples reviewed in context.
- Back-translation candidates that humans accept or correct.

Do not automatically label synthetic output as gold.

Exit gate: a new corpus version improves at least two quality dimensions without materially regressing another.

### Stage 5 - Advanced model

Once the corpus is large and stable, run 4-bit QLoRA on TranslateGemma 4B or another verified translation-oriented model. This is a comparison, not an automatic replacement for the smaller baseline.

Exit gate: select the smallest model meeting the product threshold.

### Stage 6 - Productization

Package the model behind FastAPI, add request validation, direction selection, timeouts, logging without raw personal text, and a feedback mechanism.

Exit gate: load test, rollbackable model versions, monitoring, and a model card.

### Stage 7 - Audio extension

Only after text translation is stable, add:

1. Garhwali audio -> Garhwali transcript.
2. Transcript -> Hindi translation.
3. Optional direct speech translation later.

Exit gate: separately evaluated ASR and translation stages, with speaker consent and content rights.

## 5. Milestone targets

| Milestone | Gold pairs | Benchmark | Models | Expected outcome |
|---|---:|---:|---|---|
| M0 | 0 | Frozen public + local set | Existing models | Confirm task difficulty |
| M1 | 2,000 | Unchanged | mT5-small | Pipeline proof |
| M2 | 5,000 | Unchanged | mT5 + ByT5 | Useful research baseline |
| M3 | 10,000 | Unchanged | Tuned baselines | First limited demo |
| M4 | 30,000 | Expanded challenge set | Advanced QLoRA | Candidate beta |
| M5 | 50,000+ | Dialect/domain suites | Selected model | Broader public beta |

These are planning thresholds, not promises of a particular score.

## 6. Roles, even for a small team

- **Project owner:** scope, budget, partnerships, release decisions.
- **Corpus engineer:** ingestion, normalization, provenance, deduplication, versions.
- **Language lead:** orthography policy, dialect labels, annotation adjudication.
- **Translators:** produce target sentences.
- **Reviewers:** independently check meaning and naturalness.
- **ML engineer:** training, evaluation, inference, experiment tracking.
- **Rights reviewer:** verifies licenses and permissions.

One person may hold multiple roles, but translator and final reviewer should not be the same person for the benchmark.

## 7. Decision rules

- If two models are within one practical quality point, select the smaller/faster one.
- If automatic metrics improve but human adequacy falls, reject the run.
- If a source has unclear rights, quarantine it; do not “temporarily” mix it into training.
- If a spelling difference is a real dialect/orthographic form, tag it instead of deleting it.
- If data generation depends on an LLM, record model name, prompt version, temperature, and human decision.
- If the same story/video/book appears in multiple forms, keep all of it in one split.

## 8. First seven working days

Day 1: create the repository, data registry, rights policy, and benchmark quarantine.  
Day 2: obtain and inspect IndicGenBench and PahariLI; do not merge them.  
Day 3: define orthography and dialect fields with two native speakers.  
Day 4: prepare 200 Hindi seed sentences across ten domains.  
Day 5: run a 50-sentence translator/reviewer pilot and revise guidelines.  
Day 6: annotate another 200 sentences and run quality analysis.  
Day 7: train a tiny smoke-test model only to validate the pipeline.

The first week optimizes the process, not the score.
