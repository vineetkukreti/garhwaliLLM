#!/usr/bin/env python3
"""Generate predictions and calculate reproducible translation metrics."""

from __future__ import annotations

import argparse
import json
import random
import time
from collections import defaultdict
from pathlib import Path

import sacrebleu
import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

from garhwali_mt.io import read_jsonl, write_jsonl
from garhwali_mt.normalization import task_prefix
from garhwali_mt.quality import output_warnings

# NLLB-200 has no Garhwali code; Hindi (hin_Deva) is used as the closest proxy.
NLLB_LANG_CODES = {"gbm": "hin_Deva", "hi": "hin_Deva", "en": "eng_Latn"}


def score(predictions: list[str], references: list[str]) -> dict:
    exact = sum(
        prediction.strip() == reference.strip()
        for prediction, reference in zip(predictions, references)
    )
    return {
        "sacrebleu": sacrebleu.corpus_bleu(predictions, [references]).score,
        "chrf++": sacrebleu.corpus_chrf(predictions, [references], word_order=2).score,
        "exact_match_pct": 100.0 * exact / max(len(references), 1),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", required=True, type=str)
    parser.add_argument("--test-file", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--model-type", choices=("mt5", "nllb"), default="mt5")
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--num-beams", type=int, default=4)
    parser.add_argument("--max-source-length", type=int, default=256)
    parser.add_argument("--max-new-tokens", type=int, default=256)
    parser.add_argument("--sample-size", type=int, default=0)
    parser.add_argument("--seed", type=int, default=13)
    parser.add_argument("--device", choices=("auto", "cuda", "cpu"), default="auto")
    parser.add_argument("--fp16", action="store_true")
    parser.add_argument("--revision", type=str, default="main")
    args = parser.parse_args()

    records = list(read_jsonl(args.test_file))
    if args.sample_size and args.sample_size < len(records):
        rng = random.Random(args.seed)
        records = sorted(
            rng.sample(records, args.sample_size), key=lambda r: r["pair_id"]
        )

    use_fast = args.model_type == "nllb"
    tokenizer = AutoTokenizer.from_pretrained(
        args.model_dir, use_fast=use_fast, revision=args.revision
    )
    if args.device == "auto":
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    else:
        device = torch.device(args.device)
    dtype = torch.float16 if (args.fp16 and device.type == "cuda") else torch.float32
    model = AutoModelForSeq2SeqLM.from_pretrained(
        args.model_dir, revision=args.revision, dtype=dtype
    )
    model.to(device).eval()

    output_records: list[dict] = []
    latencies: list[float] = []

    for offset in range(0, len(records), args.batch_size):
        batch = records[offset : offset + args.batch_size]
        if args.model_type == "nllb":
            tokenizer.src_lang = NLLB_LANG_CODES[batch[0]["source_lang"]]
            texts = [row["source_text_norm"] for row in batch]
        else:
            texts = [
                task_prefix(row["source_lang"], row["target_lang"])
                + row["source_text_norm"]
                for row in batch
            ]
        inputs = tokenizer(
            texts,
            return_tensors="pt",
            padding=True,
            truncation=True,
            max_length=args.max_source_length,
        ).to(device)
        gen_kwargs: dict = {
            "num_beams": args.num_beams,
            "do_sample": False,
            "max_new_tokens": args.max_new_tokens,
        }
        if args.model_type == "nllb":
            tgt_code = NLLB_LANG_CODES[batch[0]["target_lang"]]
            gen_kwargs["forced_bos_token_id"] = tokenizer.convert_tokens_to_ids(tgt_code)
        started = time.perf_counter()
        with torch.inference_mode():
            generated = model.generate(**inputs, **gen_kwargs)
        elapsed = (time.perf_counter() - started) * 1000
        latencies.extend([elapsed / len(batch)] * len(batch))
        decoded = tokenizer.batch_decode(generated, skip_special_tokens=True)
        for row, prediction, latency in zip(batch, decoded, latencies[-len(batch) :]):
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
                    "warnings": output_warnings(
                        row["source_text_norm"], prediction, row["target_lang"]
                    ),
                    "latency_ms": round(latency, 2),
                }
            )

    overall = score(
        [row["prediction"] for row in output_records],
        [row["reference"] for row in output_records],
    )
    subgroup: dict[str, dict] = {}
    by_direction: dict[str, list[dict]] = defaultdict(list)
    for row in output_records:
        by_direction[row["direction"]].append(row)
    for direction, rows in by_direction.items():
        subgroup[direction] = score(
            [row["prediction"] for row in rows], [row["reference"] for row in rows]
        )
    by_rule_rows: dict[str, list[dict]] = defaultdict(list)
    for row in output_records:
        for rule in row.get("rules_used", []):
            by_rule_rows[rule].append(row)
    by_rule = {
        rule: {
            "count": len(rows),
            **score(
                [row["prediction"] for row in rows],
                [row["reference"] for row in rows],
            ),
        }
        for rule, rows in sorted(by_rule_rows.items())
    }
    metrics = {
        "count": len(output_records),
        "sample_size": args.sample_size or len(output_records),
        "seed": args.seed,
        "model_dir": args.model_dir,
        "model_type": args.model_type,
        "revision": args.revision,
        "device": device.type,
        "fp16": bool(args.fp16 and device.type == "cuda"),
        "num_beams": args.num_beams,
        "overall": overall,
        "by_direction": subgroup,
        "by_rule": by_rule,
        "mean_latency_ms": sum(latencies) / max(len(latencies), 1),
        "warning_counts": {
            warning: sum(warning in row["warnings"] for row in output_records)
            for warning in sorted({w for row in output_records for w in row["warnings"]})
        },
        "sacrebleu_version": sacrebleu.__version__,
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    write_jsonl(args.output_dir / "predictions.jsonl", output_records)
    (args.output_dir / "metrics.json").write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(metrics, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
