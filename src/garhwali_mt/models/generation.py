"""One source of truth for deterministic decoding defaults."""

from __future__ import annotations

from typing import Any

from garhwali_mt.normalization import nllb_lang_code


def generation_kwargs(
    *,
    num_beams: int = 4,
    max_new_tokens: int = 256,
    no_repeat_ngram_size: int = 3,
    repetition_penalty: float = 1.3,
    model_type: str = "mt5",
    tokenizer: Any | None = None,
    target_lang: str | None = None,
) -> dict[str, Any]:
    kwargs: dict[str, Any] = {
        "num_beams": num_beams,
        "do_sample": False,
        "max_new_tokens": max_new_tokens,
        "no_repeat_ngram_size": no_repeat_ngram_size,
        "repetition_penalty": repetition_penalty,
    }
    if model_type == "nllb":
        if tokenizer is None or target_lang is None:
            raise ValueError("NLLB generation requires tokenizer and target_lang")
        code = nllb_lang_code(target_lang)
        kwargs["forced_bos_token_id"] = tokenizer.convert_tokens_to_ids(code)
    return kwargs
