"""Unified CLI Pipeline Runner for Data Preparation, Training, and Evaluation."""

from __future__ import annotations
import argparse
import sys
from pathlib import Path

# Support running directly via `python pipelines/pipeline_runner.py` or as a module
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

try:
    from .registry import MODEL_VERSIONS_REGISTRY, get_version_info
    from .data_preparation.pipeline import run_data_preparation
    from .training.pipeline import run_training_pipeline
    from .evaluation.pipeline import run_evaluation_pipeline
except ImportError:
    from pipelines.registry import MODEL_VERSIONS_REGISTRY, get_version_info
    from pipelines.data_preparation.pipeline import run_data_preparation
    from pipelines.training.pipeline import run_training_pipeline
    from pipelines.evaluation.pipeline import run_evaluation_pipeline

def main():
    parser = argparse.ArgumentParser(description="Garhwali MT ML Engineering Pipeline Runner")
    parser.add_argument("--stage", choices=["prepare", "train", "eval", "registry", "all"], default="registry")
    parser.add_argument("--version", default="v4", help="Model/Dataset version (v1, v2, v3, v4)")
    parser.add_argument("--config", default="configs/mt5_small.yaml", help="Path to YAML training configuration")
    args = parser.parse_args()

    print("=" * 70)
    print("  GARHWALI MT · UNIFIED ML ENGINEERING PIPELINES")
    print("=" * 70)

    if args.stage == "registry":
        print(f"\n📋 Model & Dataset Iteration Registry:")
        for k, v in MODEL_VERSIONS_REGISTRY.items():
            print(f"  • [{v.version}] {v.name}")
            print(f"    Arch: {v.architecture} | Dataset: {v.dataset_size:,} pairs")
            print(f"    chrF++: {v.chrf_score} | BLEU: {v.bleu_score} | Leakage: {v.hindi_leakage_rate}% | Status: {v.status}")
            print()
    elif args.stage == "prepare":
        run_data_preparation("data/curated/v4/corpus.jsonl", "data/curated/v4/prepared")
    elif args.stage == "train":
        run_training_pipeline(args.config)
    elif args.stage == "eval":
        run_evaluation_pipeline("outputs/mt5-small/best", "data/benchmark/indicgenbench/test.jsonl")
    elif args.stage == "all":
        print("Running complete end-to-end pipeline (Data Prep -> Train -> Eval)...")
        run_data_preparation("data/curated/v4/corpus.jsonl", "data/curated/v4/prepared")
        run_training_pipeline(args.config)
        run_evaluation_pipeline("outputs/mt5-small/best", "data/benchmark/indicgenbench/test.jsonl")

if __name__ == "__main__":
    main()
