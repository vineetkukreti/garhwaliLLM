"""Evaluation orchestration boundary."""

from __future__ import annotations

from typing import Any

from garhwali_mt.evaluation.evaluator import evaluate
from garhwali_mt.utils.paths import resolve_project_path


def run_evaluation(config: dict[str, Any]) -> dict[str, Any]:
    resolved = dict(config)
    for key in ("model_dir", "test_file", "output_dir"):
        resolved[key] = str(resolve_project_path(resolved[key]))
    return evaluate(resolved)
