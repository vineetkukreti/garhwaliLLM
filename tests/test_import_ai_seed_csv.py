from __future__ import annotations

import importlib.util
from pathlib import Path


_ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "import_ai_seed_csv", _ROOT / "workflows" / "extraction" / "import_ai_seed_csv.py"
)
importer = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(importer)


def test_directions_for_both_non_identical_pair():
    row = {
        "direction_supported": "both",
        "hindi_devanagari": "तुम कैसे हो?",
        "garhwali_devanagari": "तू कै छै?",
    }
    assert importer.directions_for(row) == ["hi-gbm", "gbm-hi"]


def test_directions_for_identical_pair_keeps_one_direction():
    row = {
        "direction_supported": "both",
        "hindi_devanagari": "नमस्कार।",
        "garhwali_devanagari": "नमस्कार।",
    }
    assert importer.directions_for(row) == ["hi-gbm"]


def test_make_record_marks_ai_generated_candidate():
    row = {
        "id": "GH-99999",
        "garhwali_devanagari": "तू कै छै?",
        "hindi_devanagari": "तुम कैसे हो?",
        "direction_supported": "both",
        "domain": "greeting",
        "sentence_type": "question",
        "difficulty": "easy",
        "dialect_label": "generic_central_garhwali_candidate",
        "source_type": "synthetic_seed",
        "human_verified": "NO",
        "review_status": "needs_native_review",
        "split": "train",
        "notes": "Candidate pair.",
    }
    record = importer.make_record(
        row,
        direction="hi-gbm",
        source_id="ai-generated-garhwali-hindi-seed-csv",
        source_document_id="garhwali_hindi_seed_dataset.csv",
        license_id="synthetic-ai-review-required",
        synthetic_model="unknown_ai_generator",
    )

    assert record["direction"] == "hi-gbm"
    assert record["source_lang"] == "hi"
    assert record["target_lang"] == "gbm"
    assert record["source_script"] == "Deva"
    assert record["target_script"] == "Deva"
    assert record["quality_status"] == "candidate"
    assert record["source_id"] == "ai-generated-garhwali-hindi-seed-csv"
    assert "do_not_train_until_human_corrected" in record["notes"]
