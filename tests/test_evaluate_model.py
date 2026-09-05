"""Focused tests for translation metric reporting."""

import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "evaluate_model.py"
spec = importlib.util.spec_from_file_location("evaluate_model", SCRIPT)
evaluate_model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(evaluate_model)
score = evaluate_model.score


def test_score_reports_exact_match_percentage():
    metrics = score(["एक", "गलत"], ["एक", "दो"])
    assert metrics["exact_match_pct"] == 50.0
    assert "sacrebleu" in metrics
    assert "chrf++" in metrics
