"""Deterministic corpus and inference quality checks."""

from __future__ import annotations

import re

from .normalization import devanagari_fraction

_NUMBER_RE = re.compile(r"[0-9०-९]+(?:[.,][0-9०-९]+)?")


def extract_numbers(text: str) -> list[str]:
    return _NUMBER_RE.findall(text)


def pair_warnings(record: dict) -> list[str]:
    source = record.get("source_text_norm", "")
    target = record.get("target_text_norm", "")
    warnings: list[str] = []

    if not source.strip() or not target.strip():
        warnings.append("empty_text")
        return warnings
    if source == target:
        warnings.append("identical_source_target")
    ratio = len(target) / max(len(source), 1)
    if ratio < 0.35 or ratio > 3.0:
        warnings.append("length_ratio")
    if extract_numbers(source) != extract_numbers(target):
        warnings.append("number_mismatch")
    if record.get("target_lang") in {"gbm", "hi"} and devanagari_fraction(target) < 0.5:
        warnings.append("low_devanagari_fraction")
    if record.get("source_lang") == record.get("target_lang"):
        warnings.append("same_language_direction")
    return warnings


def output_warnings(source: str, prediction: str, target_lang: str) -> list[str]:
    warnings: list[str] = []
    if not prediction.strip():
        warnings.append("empty_output")
    if prediction.strip() == source.strip():
        warnings.append("source_copy")
    if extract_numbers(source) != extract_numbers(prediction):
        warnings.append("numbers_changed")
    if target_lang in {"gbm", "hi"} and devanagari_fraction(prediction) < 0.5:
        warnings.append("unexpected_script")
    return warnings

