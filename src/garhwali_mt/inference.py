"""Reusable sequence-to-sequence translation runtime."""

from __future__ import annotations

import os
import re
import time
from pathlib import Path

import torch

from .data.preprocessing import format_source_text
from .models.factory import load_model, load_tokenizer
from .models.generation import generation_kwargs
from .normalization import normalize_text
from .quality import grammar_flags, output_warnings


def model_version(model_path: str | Path) -> str:
    """Human-readable corpus/model version tag for the loaded checkpoint.

    Explicit ``GARHWALI_MODEL_VERSION`` wins; otherwise the tag is read off the
    checkpoint directory name (``.../mt5-small-v4-production/best`` -> ``v4``).
    """
    override = os.getenv("GARHWALI_MODEL_VERSION")
    if override:
        return override
    match = re.search(r"[-/](v\d+(?:\.\d+)?)\b", str(model_path))
    return match.group(1) if match else "unversioned"


class Translator:
    def __init__(self, model_path: str | Path, *, device: str | None = None) -> None:
        self.model_path = str(model_path)
        self.model_version = model_version(model_path)
        self.device = torch.device(device or ("cuda" if torch.cuda.is_available() else "cpu"))
        self.tokenizer = load_tokenizer(self.model_path, model_type="mt5")
        self.model = load_model(self.model_path)
        self.model.to(self.device).eval()

    def translate(
        self,
        text: str,
        source_lang: str,
        target_lang: str,
        *,
        num_beams: int = 4,
        max_source_length: int = 256,
        max_new_tokens: int = 256,
        no_repeat_ngram_size: int = 3,
        repetition_penalty: float = 1.3,
    ) -> dict:
        normalized = normalize_text(text)
        if not normalized:
            raise ValueError("Text must not be empty")
        prompt = format_source_text(normalized, source_lang, target_lang, model_type="mt5")
        inputs = self.tokenizer(
            prompt,
            return_tensors="pt",
            truncation=True,
            max_length=max_source_length,
        ).to(self.device)
        started = time.perf_counter()
        with torch.inference_mode():
            output = self.model.generate(
                **inputs,
                **generation_kwargs(
                    num_beams=num_beams,
                    max_new_tokens=max_new_tokens,
                    no_repeat_ngram_size=no_repeat_ngram_size,
                    repetition_penalty=repetition_penalty,
                ),
            )
        prediction = self.tokenizer.decode(output[0], skip_special_tokens=True)
        latency_ms = (time.perf_counter() - started) * 1000
        return {
            "translation": prediction,
            "source_lang": source_lang,
            "target_lang": target_lang,
            "model_version": self.model_version,
            "warnings": output_warnings(normalized, prediction, target_lang),
            "grammar_flags": grammar_flags(prediction, target_lang),
            "latency_ms": round(latency_ms, 2),
        }


class GarhwaliTranslator(Translator):
    """Backwards-compatible alias for Kaggle notebooks and evaluation scripts."""

    @classmethod
    def from_checkpoint(cls, checkpoint_path: str | Path, **kwargs) -> GarhwaliTranslator:
        return cls(checkpoint_path, **kwargs)

    def translate_text(
        self, text: str, source_lang: str = "hi", target_lang: str = "gbm", **kwargs
    ) -> str:
        res = self.translate(text, source_lang, target_lang, **kwargs)
        return res.get("translation", "")
