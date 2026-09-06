"""Fast schema checks used before tokenization or evaluation."""

from __future__ import annotations

from collections.abc import Iterable

from garhwali_mt.exceptions import DatasetValidationError

TRANSLATION_COLUMNS = {
    "source_lang",
    "target_lang",
    "source_text_norm",
    "target_text_norm",
}


def validate_translation_columns(columns: Iterable[str], *, split: str) -> None:
    missing = sorted(TRANSLATION_COLUMNS - set(columns))
    if missing:
        raise DatasetValidationError(f"Split {split!r} is missing required columns: {missing}")
