# garhwaliLLM

A research and demo package for Garhwali <-> Hindi machine translation.

This repository contains the data pipeline, training notebook, evaluation tools, FastAPI service, and a local browser UI for translating between Hindi (`hi`) and Garhwali (`gbm`) in Devanagari. It is not a general chatbot or a foundation model trained from scratch; it fine-tunes multilingual sequence-to-sequence models for a focused low-resource translation task.

## Current Status

The project currently has a working mT5-small translator demo and a cleaned experimental corpus.

| Item | Status |
|---|---|
| Direction support | Hindi -> Garhwali and Garhwali -> Hindi |
| Training model | `google/mt5-small` fine-tuned in Colab |
| Model artifact | GitHub Release `v0.1.0-model` |
| Clean training zip | `garhwali_mt_colab_train_data_2026-08-31.zip` |
| Training rows | 7,240 experimental rows |
| Splits | train 6,462 / validation 405 / test 373 |
| Duplicate audit | exact duplicates 0, identical source-target 0, conflicting targets 0 |
| Leakage audit | cross-split pair overlap 0 |
| App | FastAPI + browser translator UI |
| Speech | Sarvam STT for dictation, Sarvam TTS for listening to output |
| Tests | `60 passed` in the latest local run |

Important limitation: most of the current training corpus is synthetic/experimental, not a native-speaker-adjudicated gold corpus. Treat the demo as a prototype and research baseline, not a production-quality translator.

## What You Can Share

Share this GitHub repo for the code, docs, and reproducible workflow.

The current raw/staging dataset snapshots and cleaned training zip are included in this repository snapshot for sharing. Review data rights before redistribution or public release.

Do not commit these large/local/private artifacts directly to GitHub:

- `mt5_garhwali_fine_tuned/` - trained model weights, about 1.2 GB
- `.env` - contains private keys such as `SARVAM_API_KEY`

The trained model is distributed as a GitHub Release asset, not as normal Git files, because the weight file is larger than GitHub's ordinary file-size limits.

Model release:

```text
https://github.com/vineetkukreti/garhwaliLLM/releases/tag/v0.1.0-model
```

Download and extract:

```bash
tar -xf mt5_garhwali_fine_tuned.tar
sha256sum -c mt5_garhwali_fine_tuned.tar.sha256
```

## Quick Start

```bash
git clone git@github.com:vineetkukreti/garhwaliLLM.git
cd garhwaliLLM

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

Run tests:

```bash
PYTHONPATH=src:. pytest -q
```

Run the translator UI/API with a local model:

```bash
export GARHWALI_MODEL_PATH=mt5_garhwali_fine_tuned
PYTHONPATH=src:. .venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Open:

```text
http://127.0.0.1:8000/
```

API docs:

```text
http://127.0.0.1:8000/docs
```

## VS Code Launcher

Press `Ctrl+Shift+B` in VS Code to start the local dev stack.

The launcher:

- starts the translator UI/API
- starts the annotation server
- auto-detects `mt5_garhwali_fine_tuned/`
- moves to the next free ports if `8000` or `8001` are already occupied
- opens the frontend and API docs in the browser

Manual equivalent:

```bash
.venv/bin/python scripts/dev_up.py
```

If ports are busy, it moves automatically, for example:

```text
translator: http://127.0.0.1:8002/
backend docs: http://127.0.0.1:8002/docs
annotate: http://127.0.0.1:8003/
```

## Speech Setup

The UI supports:

- microphone dictation through Sarvam speech-to-text
- speaker playback through Sarvam text-to-speech

Create a local `.env` file:

```bash
SARVAM_API_KEY=your_sarvam_key_here
```

Garhwali speech support is proxied through Hindi (`hi-IN`) because Sarvam does not currently expose a Garhwali language code. The UI shows this honestly when needed.

Browser note: Chrome/Firefox record microphone audio as WebM/Opus. The backend converts it to WAV with `ffmpeg` before sending it to Sarvam.

Install `ffmpeg` if dictation fails:

```bash
sudo apt install ffmpeg
```

## API Examples

Translate:

```bash
curl -X POST http://127.0.0.1:8000/v1/translate \
  -H "Content-Type: application/json" \
  -d '{"text":"मैं ठीक हूँ।","source_lang":"hi","target_lang":"gbm","num_beams":4}'
```

Text to speech:

```bash
curl -X POST http://127.0.0.1:8000/v1/tts \
  -H "Content-Type: application/json" \
  -d '{"text":"मैं ठीक छौं।","language":"gbm","speaker":"shubh"}'
```

Same-language requests are rejected:

```text
source_lang and target_lang must differ
```

## Training

Use the standalone notebook:

```text
garhwali_llm.ipynb
```

Use the cleaned training zip if you have it locally:

```text
garhwali_mt_colab_train_data_2026-08-31.zip
```

The notebook includes all important training logic inline:

- data loading and audit
- duplicate/conflict cleaning
- cross-split leakage detection
- in-memory re-splitting if needed
- per-row direction prefixes
- normalized text fields
- dynamic label padding with `-100`
- mT5-small training
- Drive checkpoint saving
- validation decoding
- final model packaging

The most important previous training bugs fixed in the notebook are:

- no hardcoded one-way prefix
- no label padding scored as real target tokens
- no train/validation leakage through direction-specific `pair_id`
- no duplicate/conflicting training rows

## Repository Layout

```text
.
├── app/                      # FastAPI app, browser UI, Sarvam speech helpers
├── configs/                  # Model and corpus schemas/configs
├── data/                     # Raw/staging/gold/benchmark structure
├── docs/                     # Project docs and runbooks
├── notebooks/                # Older notebook/runbook material
├── scripts/                  # Data, training, eval, launcher, translation CLIs
├── src/garhwali_mt/          # Reusable Python package
├── tests/                    # Unit and integration tests
├── garhwali_llm.ipynb        # Standalone Colab training notebook
└── README.md
```

## Documentation Map

- [Current project status](docs/12_CURRENT_STATUS.md)
- [V2 improvement plan](docs/13_V2_PLAN.md)
- [Master roadmap](docs/00_MASTER_ROADMAP.md)
- [Data sources and rights](docs/01_DATA_SOURCES_AND_RIGHTS.md)
- [Corpus specification](docs/02_CORPUS_SPECIFICATION.md)
- [Annotation handbook](docs/03_ANNOTATION_HANDBOOK.md)
- [Benchmark and evaluation](docs/04_BENCHMARK_AND_EVALUATION.md)
- [Training guide](docs/05_MODEL_TRAINING_GUIDE.md)
- [Colab/Kaggle runbook](docs/06_COLAB_KAGGLE_RUNBOOK.md)
- [Inference API and product guide](docs/07_INFERENCE_API_AND_PRODUCT.md)
- [Audio phase 2 notes](docs/08_AUDIO_YOUTUBE_PHASE2.md)
- [Release and research plan](docs/09_RELEASE_AND_RESEARCH_PLAN.md)
- [Command reference](docs/10_COMMAND_REFERENCE.md)
- [Code walkthrough](docs/11_CODE_WALKTHROUGH.md)
- [Source register](docs/SOURCES.md)

## Project Rules

- Never train on benchmark data.
- Never commit private keys or `.env`.
- Never commit large model weights directly to Git.
- Keep raw and normalized text fields.
- Keep both translation directions in the same split group.
- Prefer native-speaker-reviewed data over synthetic data for serious releases.
- Report chrF++, BLEU, examples, and human review results together.

## License and Data Rights

Code licensing and data/model release rights still need final review before public release. Online availability is not permission. Each data source should have an explicit source registry entry, license/consent status, and training eligibility decision.
