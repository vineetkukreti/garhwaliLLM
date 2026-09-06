"""Shared source formatting and tokenizer transformations."""

from __future__ import annotations

from typing import Any, Mapping, Sequence

from garhwali_mt.normalization import nllb_lang_code, normalize_text, task_prefix


def format_source_text(
    text: str, source_lang: str, target_lang: str, *, model_type: str = "mt5"
) -> str:
    """Normalize and format one source exactly as training and inference expect."""

    normalized = normalize_text(text)
    if model_type == "nllb":
        return normalized
    if model_type in {"mt5", "byt5"}:
        return task_prefix(source_lang, target_lang) + normalized
    raise ValueError(f"Unsupported model_type: {model_type}")


def preprocess_batch(
    batch: Mapping[str, Sequence[str]],
    tokenizer: Any,
    *,
    model_type: str,
    max_source_length: int,
    max_target_length: int,
) -> dict[str, Any]:
    """Tokenize one batched corpus mapping for mT5/ByT5 or NLLB."""

    if model_type == "nllb":
        input_ids: list[Any] = []
        attention_mask: list[Any] = []
        labels: list[Any] = []
        for source_lang, target_lang, source, target in zip(
            batch["source_lang"],
            batch["target_lang"],
            batch["source_text_norm"],
            batch["target_text_norm"],
        ):
            tokenizer.src_lang = nllb_lang_code(source_lang)
            tokenizer.tgt_lang = nllb_lang_code(target_lang)
            encoded = tokenizer(
                normalize_text(source),
                max_length=max_source_length,
                truncation=True,
                padding=False,
            )
            target_tokens = tokenizer(
                text_target=normalize_text(target),
                max_length=max_target_length,
                truncation=True,
                padding=False,
            )
            input_ids.append(encoded["input_ids"])
            attention_mask.append(encoded["attention_mask"])
            labels.append(target_tokens["input_ids"])
        return {"input_ids": input_ids, "attention_mask": attention_mask, "labels": labels}

    inputs = [
        format_source_text(text, source_lang, target_lang, model_type=model_type)
        for source_lang, target_lang, text in zip(
            batch["source_lang"], batch["target_lang"], batch["source_text_norm"]
        )
    ]
    model_inputs = tokenizer(inputs, max_length=max_source_length, truncation=True, padding=False)
    targets = [normalize_text(text) for text in batch["target_text_norm"]]
    target_tokens = tokenizer(
        text_target=targets,
        max_length=max_target_length,
        truncation=True,
        padding=False,
    )
    model_inputs["labels"] = target_tokens["input_ids"]
    return model_inputs
