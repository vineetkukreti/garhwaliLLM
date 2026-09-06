"""Tests for the data/curated/v2 defensible-silver CSV -> JSONL converter."""

import csv
import importlib.util
import json
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "workflows" / "data_generation" / "build_v2_corpus.py"
spec = importlib.util.spec_from_file_location("build_v2_corpus", SCRIPT)
build_v2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_v2)

HEADER = [
    "id", "garhwali_devanagari", "hindi_devanagari", "direction_supported",
    "domain", "split", "quality_tier", "human_verified", "template_id",
    "dialect_label", "sentence_type", "difficulty", "source_rules", "quality_score",
    "validator_version", "semantic_gate", "review_status",
]


def make_csv(path: Path, rows: list[dict]) -> Path:
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    return path


def row(idx: int, template: str, split: str = "train") -> dict:
    return {
        "id": f"GH-DEF-{idx:05d}",
        "garhwali_devanagari": f"गढ़वाली वाक्य {idx}।",
        "hindi_devanagari": f"हिंदी वाक्य {idx}।",
        "direction_supported": "both",
        "domain": "everyday",
        "split": split,
        "quality_tier": "silver_defensible_v1",
        "human_verified": "NO",
        "template_id": template,
        "dialect_label": "generic_central_garhwali_candidate",
    }


def run(tmp_path: Path, rows: list[dict], **kwargs) -> dict[str, list[dict]]:
    src = make_csv(tmp_path / "in.csv", rows)
    out = tmp_path / "splits"
    argv = ["--input", str(src), "--output-dir", str(out)]
    for key, value in kwargs.items():
        argv += [f"--{key.replace('_', '-')}", str(value)]
    import sys

    old = sys.argv
    sys.argv = ["build_v2_corpus.py", *argv]
    try:
        assert build_v2.main() == 0
    finally:
        sys.argv = old
    return {
        name: [json.loads(line) for line in (out / f"{name}.jsonl").read_text("utf-8").splitlines()]
        for name in ("train", "validation", "test")
    }


def test_each_pair_expands_to_both_directions(tmp_path):
    splits = run(tmp_path, [row(1, "T1")], split_by="provided")
    directions = sorted(r["direction"] for r in splits["train"])
    assert directions == ["gbm-hi", "hi-gbm"]
    gbm_hi = next(r for r in splits["train"] if r["direction"] == "gbm-hi")
    assert gbm_hi["source_lang"] == "gbm" and gbm_hi["target_lang"] == "hi"
    assert gbm_hi["source_text_norm"] == "गढ़वाली वाक्य 1।"
    assert gbm_hi["target_text_norm"] == "हिंदी वाक्य 1।"


def test_single_direction_rows_are_not_expanded(tmp_path):
    only = row(2, "T1")
    only["direction_supported"] = "gbm-hi"
    splits = run(tmp_path, [only], split_by="provided")
    assert [r["direction"] for r in splits["train"]] == ["gbm-hi"]


def test_no_row_is_ever_marked_gold(tmp_path):
    splits = run(tmp_path, [row(1, "T1")], split_by="provided")
    for record in splits["train"]:
        assert record["quality_status"] == "candidate"
        assert build_v2.NOT_GOLD in record["notes"]
        assert json.loads(record["notes"].split(f" {build_v2.NOT_GOLD}")[0])["human_verified"] == "NO"


def test_metadata_survives_conversion(tmp_path):
    source = row(1, "T1")
    source.update(
        {
            "sentence_type": "question",
            "difficulty": "hard",
            "source_rules": "question_words;copula_present",
            "quality_score": "100",
            "validator_version": "v1",
            "semantic_gate": "checked",
            "review_status": "machine_screened_silver",
        }
    )
    splits = run(tmp_path, [source], split_by="provided")
    record = splits["train"][0]
    assert record["base_pair_id"] == source["id"]
    assert record["template_id"] == "T1"
    assert record["rules_used"] == ["question_words", "copula_present"]
    assert record["sentence_type"] == "question"
    assert record["quality_score"] == 100


def test_provided_mode_honours_the_csv_split_column(tmp_path):
    rows = [row(1, "T1", "train"), row(2, "T1", "test")]
    splits = run(tmp_path, rows, split_by="provided")
    assert len(splits["train"]) == 2 and len(splits["test"]) == 2


def test_template_mode_keeps_a_template_family_in_one_split(tmp_path):
    # 20 templates x 5 rows; the vendor split column deliberately scatters them.
    rows = [
        row(i, f"T{i % 20}", "test" if i % 3 == 0 else "train")
        for i in range(100)
    ]
    splits = run(tmp_path, rows, split_by="template")
    seen: dict[str, str] = {}
    for name, records in splits.items():
        for record in records:
            group = record["split_group"]
            assert seen.setdefault(group, name) == name, f"{group} spans splits"
    assert splits["validation"] and splits["test"], "eval splits must be non-empty"


def test_template_mode_gives_every_domain_eval_coverage(tmp_path):
    rows = []
    for domain_index, domain in enumerate(("everyday", "travel", "health")):
        for template_index in range(5):
            item = row(domain_index * 100 + template_index, f"{domain}-T{template_index}")
            item["domain"] = domain
            rows.append(item)
    splits = run(tmp_path, rows, split_by="template", val_frac=0.2, test_frac=0.2)
    for split in ("validation", "test"):
        assert {record["domain"] for record in splits[split]} == {"everyday", "travel", "health"}


def test_conflicting_directional_sources_are_removed(tmp_path):
    first = row(1, "T1")
    second = row(2, "T1")
    second["garhwali_devanagari"] = first["garhwali_devanagari"]
    second["hindi_devanagari"] = "अलग हिंदी लक्ष्य।"
    splits = run(tmp_path, [first, second], split_by="provided")
    assert not splits["train"], "whole ambiguous base pairs must be removed"


def test_both_directions_of_a_pair_land_in_the_same_split(tmp_path):
    rows = [row(i, f"T{i % 10}") for i in range(60)]
    splits = run(tmp_path, rows, split_by="template")
    where = {}
    for name, records in splits.items():
        for record in records:
            pair = record["pair_id"].rsplit("-", 2)[0]
            assert where.setdefault(pair, name) == name


def test_template_mode_falls_back_when_column_missing(tmp_path, capsys):
    plain = row(1, "T1")
    del plain["template_id"]
    path = tmp_path / "in.csv"
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        fields = [f for f in HEADER if f != "template_id"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerow(plain)
    import sys

    out = tmp_path / "splits"
    sys.argv = ["build_v2_corpus.py", "--input", str(path), "--output-dir", str(out)]
    assert build_v2.main() == 0
    assert "falling back" in capsys.readouterr().err


def test_empty_input_is_rejected(tmp_path):
    src = make_csv(tmp_path / "in.csv", [])
    import sys

    sys.argv = ["build_v2_corpus.py", "--input", str(src), "--output-dir", str(tmp_path / "o")]
    with pytest.raises(SystemExit):
        build_v2.main()
