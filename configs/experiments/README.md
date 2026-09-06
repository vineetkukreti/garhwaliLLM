# Experiments

Experiment definitions live in `configs/experiments/`; outputs live under
`artifacts/experiments/` (or the explicit `output_dir`). Do not copy training
source code to create a new run. Copy an experiment YAML, assign a new
`experiment_id`, change configuration values, and run `scripts/train.py`.
