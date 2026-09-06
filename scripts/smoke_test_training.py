#!/usr/bin/env python3
"""End-to-end plumbing test for the fine-tuning pipeline.

Generates a tiny THROWAWAY synthetic corpus (nonsense text is fine — this tests
wiring, not translation quality), runs ``scripts/train.py`` for a couple
of epochs on a few dozen samples, checks that the expected artifacts appear, then
runs ``scripts/evaluate.py`` against the resulting checkpoint to prove the
train -> evaluate handoff works.

NEVER touches data/benchmark, data/curated/gold, or data/staging. Everything is written
to a scratch directory that is removed on success unless ``--keep`` is passed.

Usage:
    PYTHONPATH=src .venv/bin/python scripts/smoke_test_training.py
    PYTHONPATH=src .venv/bin/python scripts/smoke_test_training.py --model-type nllb
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = REPO_ROOT / "configs" / "corpus.schema.json"

_SRC_WORDS = ["यो", "वाक्य", "नंबर", "च", "अर", "बात", "घौर", "पाणी", "डाळी", "बण"]
_TGT_WORDS = ["यह", "वाक्य", "संख्या", "है", "और", "बात", "घर", "पानी", "पेड़", "जंगल"]


def _sentence(words: list[str], i: int, n: int) -> str:
    picked = [words[(i + k) % len(words)] for k in range(3 + (i % 3))]
    return f"{' '.join(picked)} {i % n}"


def make_record(i: int, split: str) -> dict:
    src = _sentence(_SRC_WORDS, i, 7)
    tgt = _sentence(_TGT_WORDS, i, 7)
    return {
        "pair_id": f"smoke-{split}-{i:05d}",
        "source_text_raw": src,
        "source_text_norm": src,
        "target_text_raw": tgt,
        "target_text_norm": tgt,
        "source_lang": "gbm",
        "target_lang": "hi",
        "source_script": "Deva",
        "target_script": "Deva",
        "direction": "gbm-hi",
        "dialect": "unspecified",
        "region": None,
        "domain": "smoke",
        "register": "informal",
        "source_id": "smoke-not-for-training",
        "source_document_id": "smoke-session",
        "source_segment_id": str(i),
        "license_id": "smoke",
        "provenance_type": "unknown",
        "synthetic_model": None,
        "translator_id": None,
        "reviewer_id": None,
        "adjudicator_id": None,
        "quality_status": "candidate",
        "adequacy": None,
        "fluency": None,
        "orthography_status": "review_required",
        "pii_status": "none",
        "split_group": f"smoke-{split}-{i:05d}",
        "content_hash": None,
        "notes": "Throwaway smoke-test data. Never use for training.",
    }


def validate_against_schema(records: list[dict]) -> None:
    from jsonschema import Draft202012Validator

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    for record in records:
        errors = sorted(validator.iter_errors(record), key=lambda e: e.path)
        if errors:
            raise AssertionError(
                f"{record['pair_id']} fails corpus.schema.json: "
                + "; ".join(e.message for e in errors)
            )


def write_jsonl(path: Path, records: list[dict]) -> None:
    path.write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n",
        encoding="utf-8",
    )


def build_config(scratch: Path, model_type: str, train_file: Path, val_file: Path) -> Path:
    output_dir = scratch / "run"
    if model_type == "nllb":
        cfg = {
            "run_name": "smoke-nllb",
            "model_type": "nllb",
            "model_name_or_path": "facebook/nllb-200-distilled-600M",
            "max_source_length": 96,
            "max_target_length": 96,
            "per_device_train_batch_size": 1,
            "per_device_eval_batch_size": 1,
            "gradient_accumulation_steps": 8,
            "gradient_checkpointing": True,
            "optim": "adafactor",
            "num_train_epochs": 1,
            "learning_rate": 0.0002,
            "warmup_steps": 2,
            "dtype": "bfloat16",
            "bf16": True,
            "fp16": False,
            "freeze_param_patterns": ["shared", "embed_tokens", "lm_head"],
        }
    else:
        cfg = {
            "run_name": "smoke-mt5",
            "model_type": "mt5",
            "model_name_or_path": "google/mt5-small",
            "max_source_length": 96,
            "max_target_length": 96,
            "per_device_train_batch_size": 2,
            "per_device_eval_batch_size": 2,
            "gradient_accumulation_steps": 2,
            "gradient_checkpointing": True,
            "num_train_epochs": 2,
            "learning_rate": 0.0005,
            "warmup_steps": 2,
            # bf16, not fp16: mT5 overflows in fp16 and yields eval_loss: nan with
            # train_loss: 0, so an fp16 smoke run reports PASS while the model is
            # not actually learning. See configs/mt5_small.yaml.
            "fp16": False,
            "bf16": True,
            # AdamW needs ~8 bytes/param of state plus fp32 master weights, which
            # does not fit mT5-small's 300M params on a 6 GB card. Adafactor is the
            # original T5 recipe and keeps factored second moments instead.
            "optim": "adafactor",
        }
    cfg.update(
        {
            "model_revision": "main",
            "train_file": str(train_file),
            "validation_file": str(val_file),
            "output_dir": str(output_dir),
            "seed": 42,
            "weight_decay": 0.0,
            "label_smoothing_factor": 0.0,
            "evaluation_strategy": "epoch",
            "save_strategy": "epoch",
            "logging_steps": 5,
            "save_total_limit": 1,
            "generation_num_beams": 1,
            "predict_with_generate": True,
            "load_best_model_at_end": True,
            "metric_for_best_model": "chrf",
            "greater_is_better": True,
            "max_train_samples": 40,
            "max_eval_samples": 12,
        }
    )
    config_path = scratch / f"smoke_{model_type}.yaml"
    config_path.write_text(yaml.safe_dump(cfg, sort_keys=True), encoding="utf-8")
    return config_path


def run(cmd: list[str], env_extra: dict | None = None) -> int:
    import os

    env = os.environ.copy()
    env["PYTHONPATH"] = "src"
    env.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")
    if env_extra:
        env.update(env_extra)
    print("\n$ " + " ".join(cmd), flush=True)
    return subprocess.run(cmd, cwd=REPO_ROOT, env=env).returncode


def peak_vram_mib() -> float | None:
    try:
        import torch

        if torch.cuda.is_available():
            return torch.cuda.max_memory_allocated() / 1024**2
    except Exception:
        pass
    return None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-type", choices=("mt5", "nllb"), default="mt5")
    parser.add_argument("--keep", action="store_true", help="keep the scratch dir")
    args = parser.parse_args()

    python = sys.executable
    checks: list[tuple[str, bool]] = []

    scratch = Path(tempfile.mkdtemp(prefix=f"smoke_{args.model_type}_"))
    print(f"scratch dir: {scratch}")
    try:
        train_records = [make_record(i, "train") for i in range(60)]
        val_records = [make_record(1000 + i, "val") for i in range(20)]

        try:
            validate_against_schema(train_records + val_records)
            checks.append(("synthetic corpus validates against corpus.schema.json", True))
        except AssertionError as exc:
            print(exc)
            checks.append(("synthetic corpus validates against corpus.schema.json", False))

        train_file = scratch / "train.jsonl"
        val_file = scratch / "validation.jsonl"
        write_jsonl(train_file, train_records)
        write_jsonl(val_file, val_records)

        config_path = build_config(scratch, args.model_type, train_file, val_file)
        output_dir = scratch / "run"

        train_rc = run([python, "scripts/train.py", "--config", str(config_path)])
        checks.append(("train.py exits 0", train_rc == 0))

        best_dir = output_dir / "best"
        has_model = (best_dir / "config.json").exists() and any(
            (best_dir / name).exists()
            for name in ("model.safetensors", "pytorch_model.bin")
        )
        checks.append((f"saved model under {best_dir.name}/", has_model))
        checks.append(("run_manifest.json present", (output_dir / "run_manifest.json").exists()))
        checks.append(("final_metrics.json present", (output_dir / "final_metrics.json").exists()))

        if (output_dir / "run_manifest.json").exists():
            manifest = json.loads((output_dir / "run_manifest.json").read_text())
            checks.append(
                (
                    "manifest records model_type",
                    manifest.get("config", {}).get("model_type") == args.model_type,
                )
            )

        eval_ok = False
        if has_model:
            eval_out = scratch / "eval"
            eval_rc = run(
                [
                    python,
                    "scripts/evaluate.py",
                    "--config",
                    "configs/evaluate.yaml",
                    "--set",
                    f"model_dir={best_dir}",
                    "--set",
                    f"model_type={args.model_type}",
                    "--set",
                    f"test_file={val_file}",
                    "--set",
                    f"output_dir={eval_out}",
                    "--set",
                    "batch_size=4",
                    "--set",
                    "num_beams=1",
                    "--set",
                    "max_new_tokens=64",
                    "--set",
                    "fp16=true",
                ]
            )
            eval_ok = eval_rc == 0 and (eval_out / "metrics.json").exists()
        checks.append(("evaluate.py train->eval handoff works", eval_ok))

        vram = peak_vram_mib()
        if vram is not None:
            print(f"\nPeak VRAM (this process): {vram:.0f} MiB")

        print("\n" + "=" * 60)
        all_pass = all(ok for _, ok in checks)
        for name, ok in checks:
            print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
        print("=" * 60)
        print(f"SMOKE TEST ({args.model_type}): {'PASS' if all_pass else 'FAIL'}")
        return 0 if all_pass else 1
    finally:
        if args.keep:
            print(f"kept scratch dir: {scratch}")
        else:
            import shutil

            shutil.rmtree(scratch, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
