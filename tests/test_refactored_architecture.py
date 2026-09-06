"""Fast contract tests for the reusable refactoring boundaries."""

from __future__ import annotations

from pathlib import Path

import pytest

from garhwali_mt.config import load_config
from garhwali_mt.data.preprocessing import format_source_text, preprocess_batch
from garhwali_mt.data.splitting import split_records
from garhwali_mt.evaluation.metrics import translation_scores
from garhwali_mt.exceptions import ConfigurationError
from garhwali_mt.models.training import train
from garhwali_mt.services.feedback import build_feedback_record
from garhwali_mt.utils.paths import project_root, resolve_project_path


class FakeTokenizer:
    src_lang = None
    tgt_lang = None

    def __call__(self, text=None, *, text_target=None, **_kwargs):
        values = text_target if text_target is not None else text
        if isinstance(values, list):
            return {
                "input_ids": [[len(value)] for value in values],
                "attention_mask": [[1] for _ in values],
            }
        return {"input_ids": [len(values)], "attention_mask": [1]}


def test_composed_experiment_resolves_from_any_working_directory(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    config = load_config(project_root() / "configs/experiments/exp_v2_mt5.yaml")
    assert config["dataset_version"] == "v2-defensible-silver"
    assert config["model_type"] == "mt5"
    assert Path(config["train_file"]).is_absolute()
    assert len(config["_config_sources"]) == 4


def test_missing_configuration_keys_are_contextual(tmp_path):
    config = tmp_path / "bad.yaml"
    config.write_text("seed: 42\n", encoding="utf-8")
    with pytest.raises(ConfigurationError, match="Missing config keys"):
        load_config(config)


def test_project_path_does_not_depend_on_cwd(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    assert resolve_project_path("data").parent == project_root()


def test_training_and_inference_share_source_formatting():
    batch = {
        "source_lang": ["hi"],
        "target_lang": ["gbm"],
        "source_text_norm": ["  मैं ठीक हूँ।  "],
        "target_text_norm": ["मि ठीक छौं।"],
    }
    tokenizer = FakeTokenizer()
    encoded = preprocess_batch(
        batch,
        tokenizer,
        model_type="mt5",
        max_source_length=64,
        max_target_length=64,
    )
    formatted = format_source_text("  मैं ठीक हूँ।  ", "hi", "gbm")
    assert encoded["input_ids"] == [[len(formatted)]]


def test_group_split_never_separates_bidirectional_rows():
    rows = [
        {"pair_id": "a-hi", "split_group": "a"},
        {"pair_id": "a-gbm", "split_group": "a"},
        {"pair_id": "b-hi", "split_group": "b"},
    ]
    splits, report = split_records(rows, seed=42, train_ratio=0.8, validation_ratio=0.1)
    locations = {row["pair_id"]: split for split, values in splits.items() for row in values}
    assert locations["a-hi"] == locations["a-gbm"]
    assert report["records"][locations["a-hi"]] >= 2


def test_metric_lengths_must_match():
    with pytest.raises(ValueError, match="equal length"):
        translation_scores(["one"], [])


def test_feedback_service_keeps_user_correction_as_candidate():
    record, warnings = build_feedback_record(
        source_text=" मैं ठीक हूँ। ",
        source_lang="hi",
        target_lang="gbm",
        model_translation="गलत",
        corrected_translation="मि ठीक छौं।",
        submitted_at="2026-09-06T00:00:00+00:00",
    )
    assert record["source_text_norm"] == "मैं ठीक हूँ।"
    assert record["quality_status"] == "candidate"
    assert record["provenance_type"] == "human_corrected_synthetic"
    assert warnings == []


def test_training_protects_nonempty_experiment_directory(tmp_path):
    output = tmp_path / "existing-run"
    output.mkdir()
    (output / "run_manifest.json").write_text("{}", encoding="utf-8")
    with pytest.raises(ConfigurationError, match="Output directory is not empty"):
        train(
            {
                "model_name_or_path": "unused",
                "train_file": "unused",
                "validation_file": "unused",
                "output_dir": str(output),
            }
        )
