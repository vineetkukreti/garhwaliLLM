# Inference, API, and Product Guide

## 1. Product boundary

The first product should translate one sentence or short paragraph at a time. Do not market it as a general Garhwali assistant until it is separately trained and evaluated for dialogue, factual answering, and safety.

Request:

```json
{
  "text": "...",
  "source_lang": "gbm",
  "target_lang": "hi",
  "dialect": "unknown",
  "num_beams": 4
}
```

Response:

```json
{
  "translation": "...",
  "source_lang": "gbm",
  "target_lang": "hi",
  "model_version": "garhwali-mt5-small-0.3.0",
  "warnings": [],
  "latency_ms": 186
}
```

## 2. Supported interfaces

- Python function for batch work.
- Command-line interface for testing.
- FastAPI HTTP endpoint for applications.
- Browser translator UI served by FastAPI at `/`.
- Sarvam speech-to-text dictation through `/v1/transcribe`.
- Sarvam text-to-speech output playback through `/v1/tts`.
- Optional Gradio/Streamlit demo later.
- Batch CSV/JSONL endpoint only after request-size and job controls exist.

## 3. Inference pipeline

1. Validate language pair and length.
2. Normalize input with the same version used for training.
3. Add the exact training task prefix.
4. Tokenize with truncation disabled by default or emit a warning if needed.
5. Generate with recorded decoding settings.
6. Decode without silently deleting meaningful characters.
7. Run output checks for emptiness, repetition, script, source copying, and number preservation.
8. Return translation, warnings, and model version.

## 4. Decoding defaults

For translation:

- `num_beams=4` as an initial quality default.
- `do_sample=False` for deterministic production translation.
- `length_penalty=1.0` initially.
- `max_new_tokens` based on validated input length and product cap.
- No temperature/top-p when sampling is off.

Evaluate beam sizes 1, 2, 4, and 6 for quality/latency. Do not assume more beams are always better.

## 5. Local deployment

For mT5-small:

- CPU deployment is possible but benchmark latency.
- FP16 GPU inference should fit the laptop.
- Dynamic INT8 CPU quantization or ONNX can be evaluated after quality is frozen.

For a 4B model:

- Merge or load the LoRA adapter according to the model license/tooling.
- Quantize to 4/8 bit for local inference.
- Measure cold-start memory and generation speed on the RTX 4050.
- If local service is too slow, host it on a GPU endpoint and keep mT5 as an offline/fallback model.

## 6. FastAPI production controls

- Load one model during application startup.
- Protect loading with clear failure messages.
- Limit input characters/tokens.
- Limit concurrent GPU generations.
- Add request timeout and cancellation.
- Return HTTP 422 for invalid requests and 503 when model unavailable.
- Do not log raw text by default; log hashes/lengths and opt-in feedback identifiers.
- Add health (`/health`) and readiness (`/ready`) endpoints.
- Record model version in every response.
- Use an API gateway/reverse proxy for TLS, rate limiting, and authentication.

Current local endpoints:

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/` | Browser translator UI |
| `GET` | `/health` | Process health |
| `GET` | `/ready` | Model readiness |
| `POST` | `/v1/translate` | Text translation |
| `GET` | `/v1/speech/status` | UI check for Sarvam key and model readiness |
| `POST` | `/v1/transcribe` | Raw browser audio to text through Sarvam STT |
| `POST` | `/v1/tts` | Text to WAV audio through Sarvam TTS |

Local run command:

```bash
export GARHWALI_MODEL_PATH=mt5_garhwali_fine_tuned
PYTHONPATH=src:. .venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

VS Code users can press `Ctrl+Shift+B`; `scripts/dev_up.py` starts the translator UI/API and annotation server, picks free ports, and opens the browser.

## 7. Feedback design

Allow users to:

- Mark translation helpful/not helpful.
- Submit a corrected translation.
- Select dialect/region.
- Mark offensive/incorrect/culturally unnatural output.
- Consent separately before corrections enter training review.

Never automatically train on production feedback. Send it to a rights/privacy check and bilingual review queue.

## 8. Monitoring

Operational metrics:

- Requests by direction.
- p50/p95 latency.
- Error/timeout/OOM rate.
- Input/output token lengths.
- Empty/repetition/source-copy warning rate.
- Model version distribution.

Quality monitoring:

- Weekly reviewed sample.
- Correction acceptance rate.
- Error category trends.
- Dialect/domain coverage.
- Regression suite on every model change.

## 9. Version and rollback

Maintain:

- Immutable base model revision.
- Adapter/full-model version.
- Dataset version.
- Normalizer version.
- Generation configuration version.
- API version.

Deployment points to a model alias such as `production`, which can be rolled back to the previous immutable version without rebuilding the service.

## 10. Security and privacy

- Treat user text as potentially sensitive.
- Avoid storing raw requests unless explicitly necessary and consented.
- Encrypt data in transit and at rest.
- Separate contributor identity from corpus records.
- Scan uploaded batch files and enforce size/type limits.
- Do not expose Hugging Face or cloud tokens to clients.
- Document retention/deletion policy.

## 11. Product roadmap

### Alpha

- Web text box.
- Direction selector.
- mT5 model.
- Warning display.
- Opt-in correction form.

### Beta

- Dialect preference.
- Batch translation.
- Confidence/quality-warning heuristics.
- Admin review dashboard.
- A/B model comparison.

### Later

- Romanized input transliteration.
- Document translation preserving layout.
- Better native Garhwali speech support when an ASR/TTS provider supports `gbm` directly.
- Mobile/offline model.
- General Garhwali assistant built as a separate evaluated capability.

## 12. Speech behavior

Sarvam currently uses Hindi (`hi-IN`) as the proxy language for Garhwali speech features in this project.

Speech-to-text flow:

```text
browser microphone -> WebM/Opus -> backend ffmpeg conversion to WAV -> Sarvam STT -> editable source textarea
```

Text-to-speech flow:

```text
translated output -> Sarvam TTS with language_code=hi-IN -> base64 WAV -> browser playback
```

The UI labels this behavior so users do not assume there is native Garhwali ASR/TTS support.
