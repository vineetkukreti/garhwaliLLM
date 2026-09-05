# Laptop, Google Colab, and Kaggle Runbook

## 1. Work allocation

### Laptop - RTX 4050 6 GB, 40 GB RAM

Use for:

- Git and project development.
- Corpus ingestion, OCR cleanup, normalization, deduplication, and QA.
- Unit tests and 50-200-record smoke runs.
- Quantized inference.
- FastAPI/UI development.
- Evaluation that fits memory.

Avoid full fine-tuning of 4B models locally. Preserve SSD space by keeping only current checkpoints and using external/durable storage for archives.

### Kaggle free tier

Use as the primary repeatable training environment. Kaggle documents free P100 GPU access with a weekly GPU quota; the actual quota/availability shown in your account is authoritative.

Best uses:

- mT5/ByT5 training.
- Reproducible committed notebooks.
- Scheduled weekly experimental budget.
- Kaggle Dataset versions for private training data.

### Colab free tier

Use for interactive debugging and additional experiments. Colab states that free resources, GPU type, limits, and availability vary; free notebooks can run for at most about 12 hours depending on availability and usage.

Best uses:

- QLoRA smoke tests when a suitable GPU is assigned.
- Debugging dependencies.
- Secondary run when Kaggle quota is unavailable.

Do not plan a project around receiving a particular Colab GPU.

## 2. Runtime preflight

Run before installing or loading a model:

```python
import os, platform, torch

print(platform.platform())
print("PyTorch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
if torch.cuda.is_available():
    p = torch.cuda.get_device_properties(0)
    print("GPU:", torch.cuda.get_device_name(0))
    print("VRAM GiB:", round(p.total_memory / 1024**3, 2))
```

Also run `nvidia-smi`. Choose configuration from actual VRAM, not platform name.

## 3. Durable storage

Cloud notebook disks are temporary.

### Colab

- Keep source and compact checkpoints in Google Drive or Hugging Face Hub.
- Copy zipped datasets to runtime local disk before training; repeated small reads from mounted Drive are slow and quota-prone.
- Save important checkpoints back every 200-500 steps.

### Kaggle

- Store input as a versioned private Kaggle Dataset or download from a private Hugging Face dataset.
- Write outputs to `/kaggle/working`.
- Save/commit notebook outputs before session termination.
- Push adapters and final reports to durable storage.

Never place tokens directly in notebook cells. Use Colab secrets/Kaggle secrets.

## 4. Recommended weekly compute budget

Assuming approximately 30 hours displayed in Kaggle:

- 2 hours: environment and smoke tests.
- 8 hours: primary mT5 run.
- 6 hours: second seed/hyperparameter.
- 8 hours: ByT5 or data ablation.
- 4 hours: generation/evaluation.
- 2 hours: failure buffer.

Disable the accelerator during CPU-only preprocessing.

## 5. Cloud run procedure

1. Record GPU and package versions.
2. Authenticate to private dataset/model storage via secrets.
3. Download a specific dataset revision.
4. Verify dataset and benchmark checksums.
5. Run schema/leakage validation.
6. Execute a 100-record train/eval smoke test.
7. Inspect five decoded predictions.
8. Launch full training.
9. Confirm checkpoints appear in durable storage.
10. Run final evaluation on the frozen benchmark.
11. Save configuration, metrics, logs, predictions, and best adapter/model.
12. Turn off/disconnect GPU.

## 5A. Current Colab notebook procedure

For the current prototype, use the standalone notebook:

```text
garhwali_llm.ipynb
```

Upload the cleaned training zip:

```text
garhwali_mt_colab_train_data_2026-08-31.zip
```

The notebook is standalone: it does not import local project scripts. It includes data loading, cleaning, leakage checks, tokenization, training, verification, inference helpers, and packaging in the notebook itself.

Expected package counts:

| Split | Rows |
|---|---:|
| train | 6,462 |
| validation | 405 |
| test | 373 |

Before starting training, the notebook should print checks confirming:

- both direction prefixes are present
- `direction == source_lang-target_lang` for every row
- cross-split pair overlap is 0
- label padding has 0 scored `<pad>` positions

If the notebook reports leakage or ambiguous rows, let it clean/re-split before training. Do not resume a run that used stale or leaked data; start from fresh `google/mt5-small` weights.

Use Google Drive for checkpoints:

```text
/content/drive/MyDrive/mt5_garhwali_ckpt
```

Use this final model path:

```text
/content/drive/MyDrive/mt5_garhwali_fine_tuned
```

Free Colab runtimes can disconnect. Keeping checkpoints and the final model in Drive prevents losing the run.

## 6. Memory profiles

| VRAM | Safe starting experiment |
|---:|---|
| 6 GB | mT5-small inference; LoRA/small smoke training, batch 1, length 128 |
| 12 GB | mT5-small fine-tune with careful batch/length; small LoRA |
| 15-16 GB | Comfortable mT5/ByT5 baseline; possible 4B QLoRA smoke/full run with strict settings |
| 24 GB+ | More comfortable 4B QLoRA, longer sequence/batch, faster experiments |

These are starting estimates; optimizer, kernel, model architecture, sequence length, and library version change memory usage.

## 7. Resume strategy

Store a `run_manifest.json` containing:

```json
{
  "run_id": "2026-08-30-mt5-small-001",
  "dataset_version": "0.2.0",
  "dataset_sha256": "...",
  "base_model": "google/mt5-small",
  "base_revision": "...",
  "config_sha256": "...",
  "seed": 42,
  "last_checkpoint": "checkpoint-1200"
}
```

Resume only if base model, dataset, and configuration match. Otherwise start a new run ID.

## 8. Colab/Kaggle QLoRA caveats

- P100-class GPUs do not provide native BF16; use FP16.
- Some flash-attention or quantization kernels may not support older compute capabilities.
- Do not require FlashAttention for correctness; treat it as an optional optimization.
- If bitsandbytes fails, test compatible versions or fall back to LoRA on a smaller model.
- Avoid 4B training until the mT5 pipeline and benchmark are already reliable.

## 9. Cost escalation rule

Use paid GPU hours only when:

- The data/version is frozen.
- A cloud-free smoke run succeeded.
- Expected runtime and checkpoint behavior are known.
- The experiment answers a specific decision.

One controlled 24 GB GPU run can be cheaper than repeatedly losing free sessions, but free tiers are sufficient for the baseline stage.
