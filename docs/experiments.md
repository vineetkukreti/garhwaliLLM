# Experiment workflow

## Create an experiment

1. Verify the intended dataset tier, provenance, rights, duplicates, conflicts,
   identical pairs, and cross-split leakage.
2. Add or reuse a dataset component in `configs/data/`.
3. Add or reuse a pinned model component in `configs/model/`.
4. Copy `configs/experiments/exp_v2_mt5.yaml` to a new descriptive ID.
5. Set a unique `experiment_id`, `model_version`, `run_name`, and `output_dir`.
6. Change hyperparameters only in YAML.
7. Train, evaluate on a separate held-out split, and retain the manifests.

Example:

```yaml
extends:
  - ../base.yaml
  - ../data/v2_silver.yaml
  - ../model/mt5_small.yaml

experiment_id: exp-v2-mt5-lr1e4
model_version: mt5-small-v2-lr1e4
run_name: garhwali-mt5-small-v2-lr1e4
output_dir: artifacts/experiments/exp-v2-mt5-lr1e4
learning_rate: 0.0001
num_train_epochs: 12
per_device_train_batch_size: 8
per_device_eval_batch_size: 8
```

Run it:

```bash
python scripts/train.py --config configs/experiments/exp_v2_mt5_lr1e4.yaml
```

Override any single value with `--set key=value` instead of editing the config,
e.g. `--set learning_rate=0.0002` for a quick sweep point.

## Reproduce a run

Use `run_manifest.json` to recover the exact composed values, config hashes,
dataset hashes, model revision, seed, Git commit, and library versions. Checkout
the recorded commit, restore matching data files, verify hashes, install a
compatible environment, then run the recorded configuration. Hardware and CUDA
kernels can still introduce small numerical differences.

Training refuses to use a non-empty output directory unless a valid
`resume_from_checkpoint` is supplied or `overwrite_output_dir: true` is set
explicitly. Prefer a new experiment ID over overwriting historical evidence.

## Evaluate and compare

Always evaluate each model against the same immutable file with the same decode
arguments. Keep `predictions.jsonl`, `metrics.json`, corpus tier, and dataset
hash together. Do not compare a smoke metric, an interrupted run, and a complete
held-out evaluation as if they were equivalent.

## Tracking policy

The repository does not add MLflow, W&B, or DVC yet. Configuration + Git +
content hashes are sufficient at the current scale and avoid another service.
Adopt DVC or an artifact store when datasets/models require remote versioned
storage; adopt a tracker when concurrent experiment volume makes the CSV ledger
and manifests insufficient.
