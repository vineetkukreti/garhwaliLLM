# Model and linguistic dataset plan (2026-09-02)

## Decision

Use **mT5-small as the reproducible local baseline** and make
**MADLAD-400 3B MT + 4-bit QLoRA** the first stronger-model experiment.
Do not make NLLB-600M the headline model: NLLB has no Garhwali language code,
and the current repo proxy maps both Hindi and Garhwali to `hin_Deva`.

## Model ranking for this project

1. **MADLAD-400 3B MT + QLoRA** — strongest serious candidate. The official
   paper's audited-language inventory includes Garhwali (`gbm`) in Devanagari,
   although its reported Garhwali exposure is small. Apache-2.0.
2. **mT5-small** — mandatory baseline. It fits the laptop and the existing
   encoder-decoder pipeline already supports it. Hindi is represented in
   pretraining; Garhwali is not explicitly listed.
3. **ByT5-small** — robustness comparison for spelling and dialect variation.
   Byte-level inputs avoid a language-tokenizer dependency, but sequences and
   inference are slower.
4. **NLLB-200 distilled 600M** — ablation only. No Garhwali code, same Hindi
   proxy for both languages, non-commercial license, and not positioned for
   production by its model card.
5. **TranslateGemma 4B** — later cloud challenger. It has Hindi and nearby
   regional languages but not Garhwali in the documented list.

Primary sources:

- MADLAD paper: <https://adityakusupati.github.io/pubs/kudugunta23.pdf>
- MADLAD model card: <https://huggingface.co/google/madlad400-3b-mt>
- mT5 model card: <https://huggingface.co/google/mt5-small>
- mT5 paper: <https://aclanthology.org/2021.naacl-main.41.pdf>
- ByT5 model card: <https://huggingface.co/google/byt5-small>
- ByT5 paper: <https://arxiv.org/abs/2105.13626>
- NLLB model card: <https://huggingface.co/facebook/nllb-200-distilled-600M>
- TranslateGemma model card: <https://huggingface.co/google/translategemma-4b-it>

## Hardware fit

Verified system: RTX 4050 Laptop GPU with 6,141 MiB VRAM, Intel i7-12650H,
38 GiB RAM, and 19 GiB swap.

| Model | Local use |
|---|---|
| mT5-small | Full fine-tune; recommended baseline |
| ByT5-small | Full fine-tune with small batches |
| NLLB-600M | LoRA or the existing partial-freeze path; no full AdamW |
| MADLAD-3B | 4-bit QLoRA smoke/100-pair overfit only; 16–24 GB cloud GPU preferred for the real run |
| TranslateGemma-4B | Cloud QLoRA |

The existing `train_seq2seq.py` is not a QLoRA trainer. MADLAD work needs a
separate PEFT/bitsandbytes training path and must not reuse the 20k
instruction-SFT CSV blindly.

## Data state after repair

The V2 builder now:

- removes whole bilingual base pairs involved in one-to-many translation
  conflicts;
- keeps both directions together;
- groups splits by template;
- stratifies template selection per domain so every domain is represented in
  validation and test;
- preserves rule, template, sentence type, difficulty, score, validator, and
  review metadata;
- emits `split_report.json`; and
- produces schema-valid candidate records only, never gold.

Current output is 9,991 accepted Silver base pairs: 8,961 train, 540
validation, and 490 test. Expanded directionally, that is 17,922 train, 1,080
validation, and 980 test records. Nine ambiguous base pairs were rejected.

## Linguistic extraction decision

`data/garhwali_linguistic_extraction_v1` is evidence and a review workspace,
not clean gold. It contains zero native-verified training pairs. Source book
files/checksums/rights are incomplete, rule tags contain semantic-role errors,
and the grammar package explicitly leaves critical gender, number, case, verb,
future, adjective-agreement, and dialect paradigms unresolved.

The generated `derived_diagnostic_v1/` is therefore a **provisional diagnostic
candidate**, not a benchmark. It screens exact compact-normalized contamination
against V1 training and V2, applies source and manual audit flags, and includes
a native review sheet. Its scores may guide debugging but must not be reported
as final model quality.

## Experiment order

1. Freeze the repaired V2 split files and their hashes.
2. Train/retrain mT5-small on the repaired V2 train split.
3. Run the 100-pair overfit check before a full run.
4. Evaluate mT5 separately by direction, domain, and linguistic rule.
5. Add a MADLAD zero-shot evaluation with `<2gbm>` and `<2hi>`.
6. Implement MADLAD 4-bit QLoRA, overfit 100 reviewed pairs, then run 1k, 5k,
   and full-data experiments on a 16–24 GB GPU.
7. Train ByT5-small on the identical frozen splits.
8. Keep NLLB as an ablation only.
9. Select a model using a native-reviewed validation set, then evaluate once on
   a separately authored, adjudicated, contamination-free hidden benchmark.

## Route to genuinely clean data

1. Archive exact source documents with stable IDs, page references, hashes,
   extraction method, and training/redistribution rights.
2. Review the 120 reference pairs using `derived_diagnostic_v1/native_review_sheet.csv`.
3. Correct Hindi and Garhwali once at the base-pair level; do not review the two
   directions independently.
4. Require two reviews or reviewer plus adjudicator before gold promotion.
5. Transcribe and approve the missing morphology paradigms before controlled
   generation.
6. Use approved templates and approved lexeme senses only; generated rows stay
   candidate until sentence-level native review.
7. Create a separate hidden benchmark of 300–500 newly authored/adjudicated
   pairs that were never used in prompts, rules, generation, or model selection.
