"""Conservative JSONL normalization and deterministic split preparation."""

from __future__ import annotations

from pathlib import Path

from garhwali_mt.data.splitting import split_records
from garhwali_mt.io import read_jsonl, sha256_file, sha256_text, write_json, write_jsonl
from garhwali_mt.normalization import normalize_text


def normalize_record(record: dict, *, remove_zero_width: bool = False) -> dict:
    output = dict(record)
    output["source_text_norm"] = normalize_text(
        output["source_text_raw"], remove_zero_width=remove_zero_width
    )
    output["target_text_norm"] = normalize_text(
        output["target_text_raw"], remove_zero_width=remove_zero_width
    )
    output["content_hash"] = sha256_text(
        output["source_text_norm"] + "\u241f" + output["target_text_norm"]
    )
    return output


def prepare_data(
    input_path: str | Path,
    output_dir: str | Path,
    *,
    dataset_version: str,
    data_tier: str,
    preprocessing_version: str = "nfc-v1",
    seed: int = 42,
    train_ratio: float = 0.90,
    validation_ratio: float = 0.05,
    remove_zero_width: bool = False,
) -> dict:
    """Normalize one corpus, split by group, and write lineage metadata."""

    source = Path(input_path).resolve()
    destination = Path(output_dir).resolve()
    records = [
        normalize_record(record, remove_zero_width=remove_zero_width)
        for record in read_jsonl(source)
    ]
    splits, report = split_records(
        records,
        seed=seed,
        train_ratio=train_ratio,
        validation_ratio=validation_ratio,
    )
    destination.mkdir(parents=True, exist_ok=True)
    for name, rows in splits.items():
        write_jsonl(destination / f"{name}.jsonl", rows)
    write_json(destination / "split_report.json", report)
    metadata = {
        "schema_version": 1,
        "dataset_version": dataset_version,
        "data_tier": data_tier,
        "preprocessing_version": preprocessing_version,
        "parent_file": str(source),
        "parent_sha256": sha256_file(source),
        "rows": len(records),
        "seed": seed,
        "split_report": report,
    }
    write_json(destination / "metadata.json", metadata)
    return metadata
