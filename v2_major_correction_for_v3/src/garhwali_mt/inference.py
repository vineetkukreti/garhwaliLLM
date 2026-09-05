"""Reusable sequence-to-sequence translation runtime."""

from __future__ import annotations

import time
from pathlib import Path

import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

from .normalization import normalize_text, task_prefix
from .quality import grammar_flags, output_warnings


class Translator:
    def __init__(self, model_path: str | Path, *, device: str | None = None) -> None:
        self.model_path = str(model_path)
        self.device = torch.device(device or ("cuda" if torch.cuda.is_available() else "cpu"))
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_path, use_fast=False)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(self.model_path)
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
        prompt = task_prefix(source_lang, target_lang) + normalized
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
                num_beams=num_beams,
                do_sample=False,
                max_new_tokens=max_new_tokens,
                no_repeat_ngram_size=no_repeat_ngram_size,
                repetition_penalty=repetition_penalty,
            )
        prediction = self.tokenizer.decode(output[0], skip_special_tokens=True)
        latency_ms = (time.perf_counter() - started) * 1000
        return {
            "translation": prediction,
            "source_lang": source_lang,
            "target_lang": target_lang,
            "model_version": Path(self.model_path).name,
            "warnings": output_warnings(normalized, prediction, target_lang),
            "grammar_flags": grammar_flags(prediction, target_lang),
            "latency_ms": round(latency_ms, 2),
        }

