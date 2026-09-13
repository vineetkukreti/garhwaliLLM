# Command Reference

## 1. Environment

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

## 2. Inspect GPU

```bash
nvidia-smi
python -c "import torch; print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU')"
```

## 3. Validate and prepare data

```bash
python scripts/validate_corpus.py \
  --input data/gold/corpus.jsonl \
  --schema configs/corpus.schema.json

python scripts/build_splits.py \
  --input data/gold/corpus.jsonl \
  --output-dir data/gold/splits \
  --train-ratio 0.90 \
  --validation-ratio 0.05 \
  --seed 42
```

For a schema-shaped candidate JSONL, the reusable normalize + split + metadata
pipeline is:

```bash
python scripts/prepare_data.py \
  --input data/staging/candidates.jsonl \
  --output-dir data/staging/example_v1_splits \
  --dataset-version example-v1 \
  --data-tier candidate
```

## 4. Run tests

```bash
PYTHONPATH=src:. pytest -q
```

## 5. Train mT5

Canonical configuration-driven path:

```bash
python scripts/train.py --config configs/experiments/exp_v2_mt5.yaml
```

`train_seq2seq.py` was merged into `train.py`; use `--set` for any override
instead of a second script. Hosted notebooks should call the same reusable
package where the runtime bundle permits it.

For a smoke test, override via `--set`:

```bash
python scripts/train.py --config configs/mt5_small.yaml \
  --set max_train_samples=100 --set max_eval_samples=50 \
  --set max_steps=20 --set save_steps=10 --set eval_steps=10
```

## 6. Evaluate

```bash
python scripts/evaluate.py --config configs/evaluate.yaml \
  --set model_dir=artifacts/experiments/exp-v2-mt5-defensible/best \
  --set test_file=data/staging/v2_splits/test.jsonl \
  --set output_dir=artifacts/reports/exp-v2-mt5-defensible-test \
  --set batch_size=8
```

## 7. Translate

```bash
python scripts/predict.py --config configs/predict.yaml \
  --set model_dir=mt5_garhwali_fine_tuned \
  --set source_lang=hi \
  --set target_lang=gbm \
  --set text="मैं ठीक हूँ।"
```

Reverse direction:

```bash
python scripts/predict.py --config configs/predict.yaml \
  --set model_dir=mt5_garhwali_fine_tuned \
  --set source_lang=gbm \
  --set target_lang=hi \
  --set text="मैं ठीक छौं।"
```

## 8. Generate synthetic Hindi -> Garhwali candidates

The agent reads `GARHWALI_SONG_API` from `.env` or the environment and writes
draft records to `data/staging/synthetic_hi_gbm.jsonl`.

```bash
PYTHONPATH=src python workflows/data_generation/generate_synthetic_hi_gbm.py --limit 10
```

Dry-run without calling the API:

```bash
PYTHONPATH=src python workflows/data_generation/generate_synthetic_hi_gbm.py --limit 3 --dry-run
```

If `GARHWALI_SONG_API` is an API key instead of a URL, also set:

```bash
export GARHWALI_SONG_API_URL="https://YOUR_TRANSLATION_ENDPOINT"
```

Synthetic output is **not gold data**. Keep it in staging until a native speaker
reviews/corrects it and promotes it through the review workflow.

## 9. Run API

```bash
export GARHWALI_MODEL_PATH="mt5_garhwali_fine_tuned"
PYTHONPATH=src:. .venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Windows PowerShell:

```powershell
$env:GARHWALI_MODEL_PATH="mt5_garhwali_fine_tuned"
$env:PYTHONPATH="src;."
.\.venv\Scripts\python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

VS Code launcher:

```text
Ctrl+Shift+B
```

Manual launcher equivalent:

```bash
.venv/bin/python scripts/dev_up.py
```

The launcher starts the translator UI/API and annotation server, auto-detects the local model, and moves to free ports if `8000` or `8001` are busy.

Request:

```bash
curl -X POST http://localhost:8000/v1/translate \
  -H "Content-Type: application/json" \
  -d '{"text":"मैं ठीक हूँ।","source_lang":"hi","target_lang":"gbm","num_beams":4}'
```

Text-to-speech:

```bash
curl -X POST http://localhost:8000/v1/tts \
  -H "Content-Type: application/json" \
  -d '{"text":"मैं ठीक छौं।","language":"gbm","speaker":"shubh"}'
```

Sarvam speech setup:

```bash
cat > .env <<'EOF'
SARVAM_API_KEY=your_key_here
EOF
```

## 10. Package versions

```bash
python -m pip freeze > reports/environment.txt
git rev-parse HEAD > reports/code_commit.txt
```

## 11. Cloud Deployment & CI/CD

Automatic deployment via local Git pre-push hook:

```bash
# Push to main automatically builds, tests, and deploys to Azure
git push origin main

# Bypass deployment on push (for docs/wip)
git push --no-verify
```

Manual deployment without Git push:

```bash
./deploy/deploy.sh
```

Live cloud verification:

```bash
# Check production health
curl -sSL https://kafal-ai-platform.yellowplant-4005cc80.southeastasia.azurecontainerapps.io/health

# Test neural translation
curl -sSL -X POST https://kafal-ai-platform.yellowplant-4005cc80.southeastasia.azurecontainerapps.io/v1/translate \
  -H "Content-Type: application/json" \
  -d '{"text":"किताब मेज़ पर रखी है","source_lang":"hi","target_lang":"gbm"}'
```

Rebuilding the 2.1GB frozen base container (only when updating model weights or system dependencies):

```bash
az acr login --name acrkafalai069557
docker build -f Dockerfile.base -t acrkafalai069557.azurecr.io/kafal-base:v4 .
docker push acrkafalai069557.azurecr.io/kafal-base:v4
```

## 12. Never do this

- Never commit `frontend/node_modules/` or `frontend/dist/` into Git.
- Never commit `.env` or plain-text secrets into Git.
- Never copy the benchmark file into `data/gold`.
- Never disable license validation just to start training.
- Never call a model result “accuracy” without defining a translation metric.
- Never publish model weights before checking every upstream data/model license.
