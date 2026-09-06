"""Dataset loading with explicit split contracts."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from garhwali_mt.exceptions import DatasetValidationError


def load_translation_dataset(data_files: dict[str, str | Path]) -> Any:
    """Load JSONL translation splits through Hugging Face Datasets."""

    missing = [str(path) for path in data_files.values() if not Path(path).is_file()]
    if missing:
        raise DatasetValidationError(f"Dataset files do not exist: {missing}")
    try:
        from datasets import load_dataset

        return load_dataset(
            "json", data_files={key: str(value) for key, value in data_files.items()}
        )
    except Exception as exc:
        raise DatasetValidationError(f"Could not load translation dataset: {exc}") from exc
