"""Reusable batched model evaluation."""

from __future__ import annotations

import logging
import random
import time
from collections import defaultdict
from pathlib import Path
from typing import Any

import sacrebleu
import torch

from garhwali_mt.data.preprocessing import format_source_text
from garhwali_mt.data.validation import validate_translation_columns
from garhwali_mt.evaluation.metrics import translation_scores
from garhwali_mt.io import read_jsonl, write_json, write_jsonl
from garhwali_mt.models.factory import load_model, load_tokenizer, validate_model_type
from garhwali_mt.models.generation import generation_kwargs
from garhwali_mt.normalization import nllb_lang_code
from garhwali_mt.quality import grammar_flags, output_warnings
from garhwali_mt.utils.reproducibility import set_reproducible_seed

LOGGER = logging.getLogger(__name__)


def _device(name: str) -> torch.device:
    return torch.device(
        "cuda"
        if name == "auto" and torch.cuda.is_available()
        else ("cpu" if name == "auto" else name)
    )


def evaluate(config: dict[str, Any]) -> dict[str, Any]:
    """Generate predictions, calculate metrics, and persist an evaluation report."""

    model_type = validate_model_type(config.get("model_type", "mt5"))
    seed = int(config.get("seed", 13))
    set_reproducible_seed(seed)
    test_file = Path(config["test_file"])
    if not test_file.is_file():
        raise FileNotFoundError(f"Test file does not exist: {test_file}")
    records = list(read_jsonl(test_file))
    if records:
        validate_translation_columns(records[0], split="test")
    sample_size = int(config.get("sample_size", 0))
    if sample_size and sample_size < len(records):
        records = sorted(
            random.Random(seed).sample(records, sample_size), key=lambda row: row["pair_id"]
        )

    revision = config.get("revision", "main")
    model_dir = config["model_dir"]
    tokenizer = load_tokenizer(model_dir, model_type=model_type, revision=revision)
    device = _device(config.get("device", "auto"))
    use_fp16 = bool(config.get("fp16", False) and device.type == "cuda")
    dtype = torch.float16 if use_fp16 else torch.float32
    model = load_model(model_dir, revision=revision, dtype=dtype)
    model.to(device).eval()
    LOGGER.info(
        "evaluation start | model=%s test=%s rows=%s device=%s",
        model_dir,
        test_file,
        len(records),
        device.type,
    )

    output_records: list[dict[str, Any]] = []
    latencies: list[float] = []
    batch_size = int(config.get("batch_size", 8))
    max_source_length = int(config.get("max_source_length", 256))
    for offset in range(0, len(records), batch_size):
        batch = records[offset : offset + batch_size]
        texts = [
            format_source_text(
                row["source_text_norm"],
                row["source_lang"],
                row["target_lang"],
                model_type=model_type,
            )
            for row in batch
        ]
        if model_type == "nllb":
            tokenizer.src_lang = nllb_lang_code(batch[0]["source_lang"])
        inputs = tokenizer(
            texts,
            return_tensors="pt",
            padding=True,
            truncation=True,
            max_length=max_source_length,
        ).to(device)
        kwargs = generation_kwargs(
            num_beams=int(config.get("num_beams", 4)),
            max_new_tokens=int(config.get("max_new_tokens", 256)),
            no_repeat_ngram_size=int(config.get("no_repeat_ngram_size", 3)),
            repetition_penalty=float(config.get("repetition_penalty", 1.3)),
            model_type=model_type,
            tokenizer=tokenizer,
            target_lang=batch[0]["target_lang"] if model_type == "nllb" else None,
        )
        started = time.perf_counter()
        with torch.inference_mode():
            generated = model.generate(**inputs, **kwargs)
        elapsed = (time.perf_counter() - started) * 1000
        batch_latencies = [elapsed / len(batch)] * len(batch)
        latencies.extend(batch_latencies)
        for row, prediction, latency in zip(
            batch, tokenizer.batch_decode(generated, skip_special_tokens=True), batch_latencies
        ):
            flags = grammar_flags(prediction, row["target_lang"])
            output_records.append(
                {
                    "pair_id": row["pair_id"],
                    "source": row["source_text_norm"],
                    "reference": row["target_text_norm"],
                    "prediction": prediction,
                    "direction": row["direction"],
                    "domain": row.get("domain"),
                    "dialect": row.get("dialect"),
                    "rules_used": row.get("rules_used", []),
                    "evaluation_role": row.get("evaluation_role"),
                    "grammar_flags": flags,
                    "warnings": output_warnings(
                        row["source_text_norm"], prediction, row["target_lang"]
                    ),
                    "latency_ms": round(latency, 2),
                }
            )

    def scores(rows: list[dict[str, Any]]) -> dict[str, float]:
        return translation_scores(
            [row["prediction"] for row in rows], [row["reference"] for row in rows]
        )

    by_direction_rows: dict[str, list[dict[str, Any]]] = defaultdict(list)
    by_rule_rows: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in output_records:
        by_direction_rows[row["direction"]].append(row)
        for rule in row.get("rules_used", []):
            by_rule_rows[rule].append(row)
    target_gbm = [row for row in output_records if row.get("direction") == "hi-gbm"]
    metrics = {
        "count": len(output_records),
        "sample_size": sample_size or len(output_records),
        "seed": seed,
        "model_dir": str(model_dir),
        "model_type": model_type,
        "revision": revision,
        "device": device.type,
        "fp16": use_fp16,
        "num_beams": int(config.get("num_beams", 4)),
        "overall": scores(output_records),
        "by_direction": {name: scores(rows) for name, rows in by_direction_rows.items()},
        "by_rule": {
            rule: {"count": len(rows), **scores(rows)}
            for rule, rows in sorted(by_rule_rows.items())
        },
        "grammar_compliance_pct": (
            round(100.0 * sum(not row["grammar_flags"] for row in target_gbm) / len(target_gbm), 2)
            if target_gbm
            else 100.0
        ),
        "mean_latency_ms": sum(latencies) / max(len(latencies), 1),
        "warning_counts": {
            warning: sum(warning in row["warnings"] for row in output_records)
            for warning in sorted({item for row in output_records for item in row["warnings"]})
        },
        "sacrebleu_version": sacrebleu.__version__,
    }
    output_dir = Path(config["output_dir"])
    output_dir.mkdir(parents=True, exist_ok=True)
    write_jsonl(output_dir / "predictions.jsonl", output_records)
    write_json(output_dir / "metrics.json", metrics)
    LOGGER.info("evaluation complete | output=%s overall=%s", output_dir, metrics["overall"])
    return metrics
