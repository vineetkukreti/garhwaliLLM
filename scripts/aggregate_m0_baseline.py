#!/usr/bin/env python3
"""Aggregate M0 zero-shot baseline runs into reports/m0_baseline/results.json."""

from __future__ import annotations

import json
import platform
from pathlib import Path

import sacrebleu
import torch
import transformers

from garhwali_mt.io import read_jsonl

REPORT_DIR = Path("reports/m0_baseline")
MODELS = {
    "google/mt5-small": "mt5-small",
    "facebook/nllb-200-distilled-600M": "nllb-200-distilled-600M",
}
DIRECTIONS = ("gbm-hi", "hi-gbm")


def main() -> int:
    results: dict = {
        "milestone": "M0",
        "purpose": "confirm task difficulty; zero-shot floor on the FROZEN benchmark",
        "split": "dev",
        "benchmark": "data/benchmark/indicgenbench (evaluation-only, canary-protected)",
        "environment": {
            "python": platform.python_version(),
            "torch": torch.__version__,
            "transformers": transformers.__version__,
            "sacrebleu": sacrebleu.__version__,
            "gpu": torch.cuda.get_device_name(0)
            if torch.cuda.is_available()
            else "cpu",
        },
        "decoding": {"num_beams": 4, "do_sample": False, "max_new_tokens": 256},
        "models": {},
    }
    for model_id, slug in MODELS.items():
        entry: dict = {"model_id": model_id, "directions": {}}
        for direction in DIRECTIONS:
            run_dir = REPORT_DIR / slug / direction
            metrics = json.loads((run_dir / "metrics.json").read_text())
            preds = list(read_jsonl(run_dir / "predictions.jsonl"))
            n = len(preds)
            entry["revision"] = metrics["revision"]
            entry["device"] = metrics["device"]
            entry["fp16"] = metrics["fp16"]
            entry["sample_size"] = metrics["sample_size"]
            entry["seed"] = metrics["seed"]
            entry["directions"][direction] = {
                "sacrebleu": round(metrics["by_direction"][direction]["sacrebleu"], 4),
                "chrf++": round(metrics["by_direction"][direction]["chrf++"], 4),
                "mean_latency_ms": round(metrics["mean_latency_ms"], 2),
                "warning_rates": {
                    w: round(c / n, 4) for w, c in metrics["warning_counts"].items()
                },
                "number_preservation_rate": round(
                    1 - metrics["warning_counts"].get("numbers_changed", 0) / n, 4
                ),
                "empty_output_rate": round(
                    metrics["warning_counts"].get("empty_output", 0) / n, 4
                ),
                "source_copy_rate": round(
                    metrics["warning_counts"].get("source_copy", 0) / n, 4
                ),
                "wrong_script_rate": round(
                    metrics["warning_counts"].get("unexpected_script", 0) / n, 4
                ),
                "examples": [
                    {
                        "pair_id": p["pair_id"],
                        "source": p["source"],
                        "reference": p["reference"],
                        "prediction": p["prediction"],
                        "warnings": p["warnings"],
                    }
                    for p in preds[:10]
                ],
            }
        results["models"][slug] = entry

    results["models"]["nllb-200-distilled-600M"]["limitation"] = (
        "NLLB-200 has NO Garhwali (gbm) language code. Hindi (hin_Deva) was "
        "substituted as the closest proxy for BOTH the Garhwali side and the "
        "Hindi side. For gbm-hi and hi-gbm this makes the request an approximate "
        "Hindi->Hindi identity transform, so scores mostly reflect Garhwali's "
        "lexical/morphological distance from Hindi, NOT NLLB's Garhwali ability."
    )
    results["models"]["mt5-small"]["limitation"] = (
        "google/mt5-small is a pretraining-only checkpoint with no supervised "
        "translation training. Near-zero BLEU and non-Devanagari / degenerate "
        "output is the expected M0 result, not a bug."
    )
    (REPORT_DIR / "results.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(results["models"], ensure_ascii=False, indent=2)[:2000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
