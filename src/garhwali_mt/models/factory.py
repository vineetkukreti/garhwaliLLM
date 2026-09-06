"""Hugging Face sequence-to-sequence model factory."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from garhwali_mt.exceptions import ConfigurationError, ModelLoadError

MODEL_TYPES = ("mt5", "byt5", "nllb")


def validate_model_type(model_type: str) -> str:
    if model_type not in MODEL_TYPES:
        raise ConfigurationError(f"model_type must be one of {MODEL_TYPES}, got {model_type!r}")
    return model_type


def load_tokenizer(
    model_name_or_path: str | Path,
    *,
    model_type: str = "mt5",
    revision: str = "main",
) -> Any:
    validate_model_type(model_type)
    try:
        from transformers import AutoTokenizer

        return AutoTokenizer.from_pretrained(
            str(model_name_or_path),
            revision=revision,
            use_fast=(model_type == "nllb"),
        )
    except Exception as exc:
        raise ModelLoadError(f"Could not load tokenizer from {model_name_or_path}: {exc}") from exc


def load_model(
    model_name_or_path: str | Path,
    *,
    revision: str = "main",
    dtype: Any | None = None,
) -> Any:
    try:
        from transformers import AutoModelForSeq2SeqLM

        kwargs: dict[str, Any] = {"revision": revision}
        if dtype is not None:
            kwargs["dtype"] = dtype
        return AutoModelForSeq2SeqLM.from_pretrained(str(model_name_or_path), **kwargs)
    except Exception as exc:
        raise ModelLoadError(f"Could not load model from {model_name_or_path}: {exc}") from exc
