from __future__ import annotations

import importlib.util
from pathlib import Path


_ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "generate_synthetic_hi_gbm", _ROOT / "workflows" / "data_generation" / "generate_synthetic_hi_gbm.py"
)
agent = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(agent)


def test_parse_translation_accepts_openai_chat_shape():
    payload = {"choices": [{"message": {"content": "यू ठीक च।"}}]}
    assert agent.parse_translation(payload) == "यू ठीक च।"


def test_parse_translation_accepts_custom_translation_shape():
    payload = {"translation": "मैं घर जांदू छु।"}
    assert agent.parse_translation(payload) == "मैं घर जांदू छु।"


def test_make_record_marks_synthetic_candidate():
    seed = {
        "seed_id": "seed-1234",
        "text_hi": "मैं आज घर जा रहा हूँ।",
        "domain": "daily_conversation",
    }
    record = agent.make_record(seed, "मैं आज घर जांदू छु।", "GARHWALI_SONG_API")

    assert record["pair_id"] == "synthetic-hi-gbm-seed-1234"
    assert record["direction"] == "hi-gbm"
    assert record["source_lang"] == "hi"
    assert record["target_lang"] == "gbm"
    assert record["quality_status"] == "candidate"
    assert record["synthetic_model"] == "GARHWALI_SONG_API"
    assert record["license_id"] == "synthetic-review-required"
    assert "do_not_train_until_human_corrected" in record["notes"]
