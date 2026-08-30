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

## 4. Run tests

```bash
pytest -q
```

## 5. Train mT5

```bash
python scripts/train_seq2seq.py --config configs/mt5_small.yaml
```

For a smoke test, edit/override:

```text
max_train_samples=100
max_eval_samples=50
max_steps=20
save_steps=10
eval_steps=10
```

## 6. Evaluate

```bash
python scripts/evaluate_model.py \
  --model-dir outputs/mt5-small/best \
  --test-file data/benchmark/test.jsonl \
  --output-dir reports/mt5-small \
  --batch-size 8
```

## 7. Translate

```bash
python scripts/translate.py \
  --model-dir outputs/mt5-small/best \
  --source-lang gbm \
  --target-lang hi \
  --text "YOUR GARHWALI TEXT"
```

## 8. Generate synthetic Hindi -> Garhwali candidates

The agent reads `GARHWALI_SONG_API` from `.env` or the environment and writes
draft records to `data/staging/synthetic_hi_gbm.jsonl`.

```bash
PYTHONPATH=src python scripts/generate_synthetic_hi_gbm.py --limit 10
```

Dry-run without calling the API:

```bash
PYTHONPATH=src python scripts/generate_synthetic_hi_gbm.py --limit 3 --dry-run
```

If `GARHWALI_SONG_API` is an API key instead of a URL, also set:

```bash
export GARHWALI_SONG_API_URL="https://YOUR_TRANSLATION_ENDPOINT"
```

Synthetic output is **not gold data**. Keep it in staging until a native speaker
reviews/corrects it and promotes it through the review workflow.

## 9. Run API

```bash
export GARHWALI_MODEL_PATH="outputs/mt5-small/best"
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Windows PowerShell:

```powershell
$env:GARHWALI_MODEL_PATH="outputs/mt5-small/best"
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Request:

```bash
curl -X POST http://localhost:8000/v1/translate \
  -H "Content-Type: application/json" \
  -d '{"text":"YOUR TEXT","source_lang":"gbm","target_lang":"hi"}'
```

## 10. Package versions

```bash
python -m pip freeze > reports/environment.txt
git rev-parse HEAD > reports/code_commit.txt
```

## 11. Never do this

- Never copy the benchmark file into `data/gold`.
- Never disable license validation just to start training.
- Never save API tokens in Git or notebooks.
- Never call a model result “accuracy” without defining a translation metric.
- Never publish model weights before checking every upstream data/model license.
