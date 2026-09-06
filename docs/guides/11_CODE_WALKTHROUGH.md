# Code Walkthrough and Extension Guide

## 1. Execution order

```text
source registry
    -> staging JSONL
    -> normalize_records.py
    -> translator/reviewer workflow
    -> validate_corpus.py
    -> build/check benchmark leakage
    -> build_splits.py
    -> config + training pipeline (`scripts/train.py`)
    -> evaluation pipeline (`scripts/evaluate.py`)
    -> shared Translator (`scripts/predict.py` / FastAPI)
```

## 2. Core package

### `normalization.py`

`normalize_text()` applies conservative NFC normalization, whitespace cleanup, and a small punctuation map. It deliberately preserves Garhwali characters and avoids NFKC.

When the language lead approves a new rule:

1. Add one narrowly defined transformation.
2. Add a unit test with raw and expected values.
3. Confirm idempotence.
4. Increment the normalizer version in the dataset release.
5. Rebuild normalized fields rather than editing raw text.

`task_prefix()` is the contract between data preparation, training, and inference. Any change must be applied everywhere and creates a new experiment configuration.

### `io.py`

Contains streaming JSONL reads/writes and SHA-256 helpers. JSONL is used because it is diffable, streamable, and preserves structured metadata. Parquet can be added for large releases, but JSONL remains the canonical exchange format.

### `quality.py`

Contains deterministic warnings, not final automatic rejection. Add checks for:

- Named entities.
- Repeated n-grams.
- Unbalanced punctuation.
- language-ID confidence.
- benchmark near duplicates.

Keep warnings explainable and testable.

### `inference.py`

Loads the tokenizer/model once and exposes a stable `Translator.translate()` method. Both the CLI and API call this implementation so production and manual tests cannot drift.

## 3. Data scripts

### `normalize_records.py`

Input records need `source_text_raw` and `target_text_raw`. The script produces normalized text and a content hash.

```bash
python scripts/normalize_records.py \
  --input data/staging/candidates.jsonl \
  --output data/staging/candidates.normalized.jsonl
```

Do not enable zero-width removal until a sample audit confirms those characters are accidental.

### `validate_corpus.py`

Validates:

- JSON Schema.
- Unique IDs and normalized pairs.
- Reproducible normalization.
- Gold score thresholds.
- Source approval against `source_registry.csv`.
- Basic quality warnings.

For a new community collection, first add an approved registry row representing the signed consent/license. Do not use `--allow-unapproved` for real training; it exists for schema-only staging tests.

### `build_splits.py`

Uses a deterministic hash of `seed + split_group`. Every row sharing a source/session group goes to the same split. Re-running with the same inputs and seed gives the same assignment.

Because small numbers of large groups can make ratios imperfect, inspect `split_report.json` and the subgroup distribution. For strict stratification, extend the script to assign whole groups using a balancing optimizer while preserving group isolation.

### `build_experimental_corpus.py`

Merges current staging candidates into the experimental Hindi-Garhwali corpus.

Current safeguards:

- keeps only Devanagari `hi-gbm` and `gbm-hi` rows with non-empty normalized text
- deduplicates exact directed pairs
- assigns `split_group` from the unordered normalized text pair, so both directions stay in the same split
- removes rows where source and target text are identical
- removes rows where the same source/direction has multiple different targets

This script is for the experimental training package, not for declaring candidate data as gold.

### `build_indicgenbench_benchmark.py`

Downloads the official benchmark, filters English-to-language records, and aligns Garhwali and Hindi by exact normalized common English source. It writes four directions only under a path containing `benchmark` and creates a checksum manifest.

After running:

1. Inspect counts.
2. Manually inspect 20 aligned rows.
3. Confirm upstream revision.
4. Freeze and protect the output.
5. Run leakage checks against every training release.

If the upstream dataset schema changes, stop and adapt explicitly; do not silently guess field mappings.

### `check_leakage.py`

Checks exact text after compact normalization. It intentionally returns a nonzero exit code if collisions exist, making it suitable for CI.

This is the minimum gate. Add MinHash character n-gram detection and semantic-neighbor review for release candidates.

## 4. Training pipeline

`garhwali_mt.models.training` and `garhwali_mt.pipelines.training`:

1. Reads a YAML config.
2. Loads train/validation JSONL through Hugging Face Datasets.
3. Builds a direction prefix for every source.
4. Tokenizes source and target separately with their configured limits.
5. Fine-tunes an encoder-decoder model through `Seq2SeqTrainer`.
6. Calculates SacreBLEU and chrF++ during evaluation.
7. Selects the best checkpoint by chrF++.
8. Writes dataset/config hashes and final metrics.

Before a full run:

- Set a specific immutable model revision instead of `main`.
- Run 100 examples and 20 steps.
- Decode several validation predictions.
- Confirm labels contain target text, not pad tokens/source text.
- Verify saved checkpoints can reload.

To add experiment tracking, configure MLflow or Weights & Biases through environment variables and change `report_to=[]`; never put API keys in YAML.

`scripts/train.py` is the canonical thin CLI (argparse + `--set` overrides +
one call into `garhwali_mt.models.training.train`). The historical
`train_seq2seq.py` compatibility script was merged into it in Phase 3.

### Historical standalone notebooks

Standalone Colab notebook for the current mT5-small training run. It includes the important functions inline so it can be shared and run without importing local scripts:

- zip discovery/extraction
- JSONL loading
- duplicate/conflict cleaning
- split leakage audit and optional in-memory re-splitting
- per-row translation prefix
- tokenization with dynamic label padding
- mT5-small training
- saved-model verification
- explicit-direction translation helper
- model packaging for download

These remain useful as frozen hosted-runtime records, but new reusable behavior
belongs in `src/` and should be imported by new notebooks.

## 5. Evaluation pipeline

`garhwali_mt.evaluation.evaluator` uses deterministic beam search and writes
predictions plus metrics. `scripts/evaluate.py` is the thin CLI (the historical
`evaluate_model.py` compatibility script was merged into it in Phase 3).
Extend the package with:

- Batched named-entity extraction.
- Dialect/domain subgroup tables.
- SacreBLEU paired significance CLI.
- Human-evaluation sample export with blinded model IDs.

Never tune training based on the hidden test. Use validation data for iteration.

## 6. CLI and API

`predict.py` is the canonical test interface (the historical `translate.py`
compatibility script was merged into it in Phase 3).

`app/main.py`:

- Loads from `GARHWALI_MODEL_PATH` at startup.
- Provides `/`, `/health`, `/ready`, `/v1/translate`, `/v1/transcribe`, and `/v1/tts`.
- Validates language codes, input length, and beam limits.
- Serializes GPU generation through a lock.
- Applies a 60-second timeout.
- Serves `app/templates/speak.html` as the local translator UI.

`app/speech.py`:

- Loads the Sarvam API key from `SARVAM_API_KEY`, `sarvam_api`, or `SARVAM_API`.
- Sends microphone audio to Sarvam speech-to-text.
- Converts browser WebM/Opus audio to WAV with `ffmpeg` before upload.
- Sends translated text to Sarvam text-to-speech and returns base64 WAV audio.
- Uses Hindi (`hi-IN`) as the Garhwali speech proxy because Sarvam has no Garhwali code.

`scripts/dev_up.py`:

- Starts the translator UI/API and annotation server together.
- Picks the next free ports if the preferred ports are busy.
- Auto-detects `mt5_garhwali_fine_tuned/` as the model path.
- Opens the translator UI and API docs in the browser.
- Is bound to `Ctrl+Shift+B` through `.vscode/tasks.json`.

For production, place the app behind Nginx/API Gateway, add authentication and rate limiting, run one worker per GPU-loaded model, and use a job queue for large batches.

## 7. Adding LoRA/QLoRA

Do not modify the baseline script until it works. Create a separate `train_qlora.py` based on the chosen model's official current guide because causal, encoder-decoder, and multimodal translation models require different processors and target modules.

The minimum QLoRA structure is:

```python
quantization_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_use_double_quant=True,
    bnb_4bit_compute_dtype=torch.float16,
)

lora_config = LoraConfig(
    r=16,
    lora_alpha=32,
    lora_dropout=0.05,
    target_modules="all-linear",
)
```

Then follow the exact processor/chat template and license of the chosen checkpoint. Add a 100-example memory smoke test and saved-adapter reload test.

## 8. CI checks to add

```text
compile Python
validate JSON/YAML/XML
run unit tests
validate corpus schema
fail on benchmark collision
verify source rights registry
verify benchmark checksums
train 10-step smoke model on non-benchmark fixture
reload checkpoint and translate one fixture
```

Do not put genuine benchmark sentences into public CI fixtures.

## 9. Development rules

- One behavior change per pull request when possible.
- Every data transformation gets a test and version.
- Never commit private corpus or credentials.
- Store model/data revisions and hashes with every run.
- Keep raw, gold, and benchmark directories logically and access-wise separate.
- Preserve backward compatibility for the API or bump its version.
