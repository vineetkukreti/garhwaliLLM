# Current Status

Last updated: 2026-09-13

## Summary

The Kafal AI platform is now a full-stack, production-grade Garhwali (`gbm`) ↔ Hindi (`hi`) neural translation ecosystem. It is actively hosted on Microsoft Azure Container Apps with an mT5-small v4 neural model, unified FastAPI backend, full-featured React + Vite SPA, MongoDB Atlas persistence, and client-side 16kHz WAV speech recording.

Repository deployments are automated locally via a Git pre-push hook (`.githooks/pre-push`), pushing directly to Azure Container Registry and rolling out zero-downtime revisions to Azure Container Apps.

## Working Components

| Component | Status | Details |
|---|---|---|
| **Neural MT Engine (v4)** | Production Live | Fine-tuned mT5-small, task prefix normalized, ~1.2s CPU latency |
| **Cloud Hosting** | Production Live | Azure Container Apps (`rg-kafal-ai / kafal-ai-platform`) |
| **Model Registry** | Live | Hugging Face Hub (v2/v3 public, v4 private) & ACR `kafal-base:v4` |
| **Frontend UI (React+Vite)** | Production Live | 40+ screens, Dark mode, Workspace navigation, WorkflowMap |
| **Backend API (FastAPI)** | Production Live | Translation `/v1/translate`, health, data catalog, review queue |
| **Database & Persistence** | Production Live | MongoDB Atlas cluster (`garhwali_mt_platform`) |
| **Speech Processing** | Production Live | Client-side 16kHz WAV recorder, Sarvam STT dictation & TTS |
| **CI/CD Pipeline** | Automated Local | Pre-push Git hook auto-builds, tests, and deploys to Azure |
| **Repository Hygiene** | Clean & Enforced | Zero model bloat, node_modules and dist ignored |
| **Automated Test Suite** | Passing | Pytest suite covering normalization, quality, routing, schemas |

## Current Corpus Package

Local artifact:

```text
garhwali_mt_colab_train_data_2026-08-31.zip
```

This file is included in the repository snapshot for sharing. Review data rights before redistribution or public release.

Current split counts:

| Split | Rows |
|---|---:|
| train | 6,462 |
| validation | 405 |
| test | 373 |
| total | 7,240 |

Current data audit:

| Check | Result |
|---|---:|
| exact directed duplicate groups | 0 |
| identical source-target rows | 0 |
| same-source conflicting target groups | 0 |
| validation/train pair overlap | 0 |
| test/train pair overlap | 0 |
| validation/test pair overlap | 0 |

## Current Model Artifact

Local artifact:

```text
mt5_garhwali_fine_tuned/
```

This folder contains large model weights and is not intended to be committed directly to normal Git history. It should be shared as a GitHub Release asset, through Hugging Face Hub, Google Drive, or another artifact store.

Current GitHub Release:

```text
https://github.com/vineetkukreti/garhwaliLLM/releases/tag/v0.1.0-model
```

Release assets:

```text
mt5_garhwali_fine_tuned.tar
mt5_garhwali_fine_tuned.tar.sha256
```

Example local inference checks:

```text
Hindi:    खिड़की खोल दो।
Garhwali: खिड़की खोल दे।

Hindi:    मैं ठीक हूँ।
Garhwali: मैं ठीक छौं।
```

## Local Demo

Start the app:

```bash
export GARHWALI_MODEL_PATH=mt5_garhwali_fine_tuned
PYTHONPATH=src:. .venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Open:

```text
http://127.0.0.1:8000/
```

Or press `Ctrl+Shift+B` in VS Code. The launcher starts the translator UI/API and the annotation server, moves to free ports if needed, and opens the browser.

## Speech Features

Set a Sarvam key in `.env`:

```bash
SARVAM_API_KEY=your_key_here
```

Speech-to-text:

- browser records microphone audio
- backend converts browser WebM/Opus to WAV with `ffmpeg`
- backend sends WAV to Sarvam STT
- transcript is inserted into the editable source box

Text-to-speech:

- translated output can be played with the `सुनें · Listen` button
- Garhwali text is sent to Sarvam as `hi-IN` because Sarvam does not expose a Garhwali TTS code
- the UI labels this as a Hindi TTS proxy

## Known Limitations

- Current data is heavily synthetic/experimental.
- There is no large native-speaker-adjudicated gold corpus yet.
- Reverse direction quality can be weaker for some sentences.
- Sarvam speech support uses Hindi as a proxy for Garhwali.
- Long, formal, or out-of-domain inputs may translate poorly because the current corpus is mostly short everyday sentences.
- Model and data artifact sharing still needs rights review.

## Next Recommended Work

1. Collect and review more native Garhwali-Hindi pairs.
2. Build a small hidden human-reviewed test set separate from the experimental split.
3. Add model/data cards before public model release.
4. Publish large artifacts through a proper artifact store, not raw Git.
5. Add correction feedback collection to the UI so native speakers can improve the corpus.

See also: `docs/13_V2_PLAN.md`, especially section "4A. V2 target data plan" for data-size targets, timeline estimates, dictionary design, and review workflow.
