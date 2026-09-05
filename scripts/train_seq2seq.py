#!/usr/bin/env python3
"""Fine-tune mT5/ByT5-style sequence-to-sequence models."""

from __future__ import annotations

import argparse
import inspect
import json
import math
from pathlib import Path

import numpy as np
import sacrebleu
import torch
import yaml
from datasets import load_dataset
from transformers import __version__ as transformers_version
from transformers import (
    AutoModelForSeq2SeqLM,
    AutoTokenizer,
    DataCollatorForSeq2Seq,
    EarlyStoppingCallback,
    Seq2SeqTrainer,
    Seq2SeqTrainingArguments,
    set_seed,
)

from garhwali_mt.io import sha256_file
from garhwali_mt.normalization import nllb_lang_code, task_prefix

MODEL_TYPES = ("mt5", "nllb")


def select_frozen(param_names, patterns) -> set:
    """Return the subset of ``param_names`` matched by any substring in ``patterns``.

    Pure helper for ``freeze_param_patterns``: a parameter is frozen when its
    fully-qualified name contains any of the given substrings. Empty/None
    ``patterns`` freezes nothing.
    """

    patterns = list(patterns or [])
    return {name for name in param_names if any(p in name for p in patterns)}


def decodable(token_ids, tokenizer):
    """Return ``token_ids`` with every non-decodable id replaced by pad.

    Transformers pads *both* labels and gathered generation output with -100 so
    ragged batches can be stacked. Passing those to ``batch_decode`` raises
    ``OverflowError: out of range integral type conversion`` because the
    tokenizer casts to an unsigned type. Ids at or above the vocabulary size are
    mapped to pad for the same reason.
    """

    token_ids = np.asarray(token_ids)
    valid = (token_ids >= 0) & (token_ids < len(tokenizer))
    return np.where(valid, token_ids, tokenizer.pad_token_id)


def load_config(path: Path) -> dict:
    config = yaml.safe_load(path.read_text(encoding="utf-8"))
    required = ["model_name_or_path", "train_file", "validation_file", "output_dir"]
    missing = [key for key in required if key not in config]
    if missing:
        raise ValueError(f"Missing config keys: {missing}")
    return config


def resolve_warmup(cfg: dict, *, n_train: int) -> dict:
    """Return warmup kwargs valid for the installed Transformers version.

    Transformers 5 removed ``warmup_ratio`` from the training arguments and
    keeps only ``warmup_steps``. Configs in this repo are written in terms of a
    ratio because it stays meaningful as the corpus grows, so convert it here
    when the installed version cannot accept it directly.
    """

    supported = inspect.signature(Seq2SeqTrainingArguments.__init__).parameters
    if "warmup_steps" in cfg:
        return {"warmup_steps": int(cfg["warmup_steps"])}

    ratio = float(cfg.get("warmup_ratio", 0.05))
    if "warmup_ratio" in supported:
        return {"warmup_ratio": ratio}

    per_device = int(cfg.get("per_device_train_batch_size", 4))
    accumulation = int(cfg.get("gradient_accumulation_steps", 8))
    epochs = float(cfg.get("num_train_epochs", 5))
    steps_per_epoch = max(1, math.ceil(n_train / (per_device * accumulation)))
    total_steps = max(1, math.ceil(steps_per_epoch * epochs))
    warmup_steps = int(round(total_steps * ratio))
    print(
        f"warmup_ratio={ratio} unsupported by transformers "
        f"{transformers_version}; using warmup_steps={warmup_steps} "
        f"of ~{total_steps} total steps"
    )
    return {"warmup_steps": warmup_steps}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True, type=Path)
    args = parser.parse_args()
    cfg = load_config(args.config)
    model_type = cfg.get("model_type", "mt5")
    if model_type not in MODEL_TYPES:
        raise ValueError(f"model_type must be one of {MODEL_TYPES}, got {model_type!r}")
    set_seed(int(cfg.get("seed", 42)))

    print("GPU:", torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU")
    data_files = {"train": cfg["train_file"], "validation": cfg["validation_file"]}
    dataset = load_dataset("json", data_files=data_files)
    # Pilot/smoke limits must be representative. Selecting the first N rows is
    # biased because corpus rows are grouped by template/domain upstream.
    sample_seed = int(cfg.get("seed", 42))
    if cfg.get("max_train_samples"):
        dataset["train"] = dataset["train"].shuffle(seed=sample_seed).select(
            range(min(cfg["max_train_samples"], len(dataset["train"])))
        )
    if cfg.get("max_eval_samples"):
        dataset["validation"] = dataset["validation"].shuffle(seed=sample_seed + 1).select(
            range(min(cfg["max_eval_samples"], len(dataset["validation"])))
        )

    # NLLB ships only a fast tokenizer; mT5/ByT5 use the slow SentencePiece one.
    tokenizer = AutoTokenizer.from_pretrained(
        cfg["model_name_or_path"],
        revision=cfg.get("model_revision", "main"),
        use_fast=(model_type == "nllb"),
    )
    load_kwargs: dict = {"revision": cfg.get("model_revision", "main")}
    if cfg.get("dtype"):
        # Load weights directly in a low-precision dtype to halve the resident
        # model + gradient footprint (needed to fit NLLB-600M on 6 GB). Use with
        # bf16: true so training math stays in bf16 without a GradScaler.
        load_kwargs["dtype"] = getattr(torch, cfg["dtype"])
    model = AutoModelForSeq2SeqLM.from_pretrained(
        cfg["model_name_or_path"], **load_kwargs
    )
    if cfg.get("gradient_checkpointing"):
        model.gradient_checkpointing_enable()
        model.config.use_cache = False

    frozen = select_frozen(
        (n for n, _ in model.named_parameters()), cfg.get("freeze_param_patterns")
    )
    if frozen:
        n_frozen = 0
        for name, param in model.named_parameters():
            if name in frozen:
                param.requires_grad = False
                n_frozen += param.numel()
        trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
        print(
            f"froze {len(frozen)} tensors ({n_frozen:,} params); "
            f"{trainable:,} params remain trainable"
        )
        if cfg.get("gradient_checkpointing"):
            # Checkpointing needs at least one input-side grad to flow.
            model.enable_input_require_grads()

    if model_type == "nllb":
        # The Hindi-proxy convention maps both gbm and hi to hin_Deva, so every
        # training direction here shares a single target code. Force it at
        # generation time (used by predict_with_generate during eval).
        target_codes = {
            nllb_lang_code(t) for t in dataset["train"].unique("target_lang")
        }
        if len(target_codes) != 1:
            raise ValueError(
                "NLLB path expects a single target language code across the "
                f"corpus (Hindi-proxy convention); found {sorted(target_codes)}"
            )
        forced_bos = tokenizer.convert_tokens_to_ids(next(iter(target_codes)))
        # transformers v5 rejects generation control via model.config; the
        # generation_config is the supported place.
        model.generation_config.forced_bos_token_id = forced_bos

    max_source = int(cfg.get("max_source_length", 192))
    max_target = int(cfg.get("max_target_length", 192))

    def preprocess_mt5(batch: dict) -> dict:
        inputs = [
            task_prefix(src, tgt) + text
            for src, tgt, text in zip(
                batch["source_lang"], batch["target_lang"], batch["source_text_norm"]
            )
        ]
        model_inputs = tokenizer(
            inputs, max_length=max_source, truncation=True, padding=False
        )
        target_tokens = tokenizer(
            text_target=batch["target_text_norm"],
            max_length=max_target,
            truncation=True,
            padding=False,
        )
        model_inputs["labels"] = target_tokens["input_ids"]
        return model_inputs

    def preprocess_nllb(batch: dict) -> dict:
        # NLLB has no task-prefix string; it needs tokenizer.src_lang / tgt_lang
        # set per example. Rows are tokenized individually so mixed-direction
        # batches stay correct.
        input_ids: list = []
        attention_mask: list = []
        labels: list = []
        for src, tgt, stext, ttext in zip(
            batch["source_lang"],
            batch["target_lang"],
            batch["source_text_norm"],
            batch["target_text_norm"],
        ):
            tokenizer.src_lang = nllb_lang_code(src)
            tokenizer.tgt_lang = nllb_lang_code(tgt)
            enc = tokenizer(stext, max_length=max_source, truncation=True, padding=False)
            lab = tokenizer(
                text_target=ttext, max_length=max_target, truncation=True, padding=False
            )
            input_ids.append(enc["input_ids"])
            attention_mask.append(enc["attention_mask"])
            labels.append(lab["input_ids"])
        return {
            "input_ids": input_ids,
            "attention_mask": attention_mask,
            "labels": labels,
        }

    preprocess = preprocess_nllb if model_type == "nllb" else preprocess_mt5

    remove_columns = dataset["train"].column_names
    tokenized = dataset.map(preprocess, batched=True, remove_columns=remove_columns)
    collator = DataCollatorForSeq2Seq(tokenizer=tokenizer, model=model, pad_to_multiple_of=8)

    def compute_metrics(eval_prediction) -> dict:
        predictions, labels = eval_prediction
        if isinstance(predictions, tuple):
            predictions = predictions[0]
        pred_text = tokenizer.batch_decode(
            decodable(predictions, tokenizer), skip_special_tokens=True
        )
        ref_text = tokenizer.batch_decode(
            decodable(labels, tokenizer), skip_special_tokens=True
        )
        bleu = sacrebleu.corpus_bleu(pred_text, [ref_text]).score
        chrf = sacrebleu.corpus_chrf(pred_text, [ref_text], word_order=2).score
        return {"bleu": round(bleu, 4), "chrf": round(chrf, 4)}

    output_dir = Path(cfg["output_dir"])
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "config": cfg,
        "config_sha256": sha256_file(args.config),
        "train_sha256": sha256_file(cfg["train_file"]),
        "validation_sha256": sha256_file(cfg["validation_file"]),
    }
    (output_dir / "run_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    warmup_kwargs = resolve_warmup(cfg, n_train=len(tokenized["train"]))

    use_cuda = torch.cuda.is_available()
    use_bf16 = bool(
        cfg.get("bf16", False)
        and use_cuda
        and torch.cuda.is_bf16_supported()
    )
    use_fp16 = bool(cfg.get("fp16", False) and use_cuda)
    if cfg.get("bf16", False) and use_cuda and not use_bf16:
        print(
            "bf16 requested but unsupported by this GPU; using fp32 "
            "(mT5 fp16 is intentionally not enabled automatically)"
        )

    training_args = Seq2SeqTrainingArguments(
        output_dir=str(output_dir),
        run_name=cfg.get("run_name"),
        seed=int(cfg.get("seed", 42)),
        learning_rate=float(cfg.get("learning_rate", 3e-4)),
        weight_decay=float(cfg.get("weight_decay", 0.01)),
        optim=cfg.get("optim", "adamw_torch"),
        max_grad_norm=float(cfg.get("max_grad_norm", 1.0)),
        **warmup_kwargs,
        num_train_epochs=float(cfg.get("num_train_epochs", 5)),
        per_device_train_batch_size=int(cfg.get("per_device_train_batch_size", 4)),
        per_device_eval_batch_size=int(cfg.get("per_device_eval_batch_size", 4)),
        gradient_accumulation_steps=int(cfg.get("gradient_accumulation_steps", 8)),
        fp16=use_fp16,
        bf16=use_bf16,
        label_smoothing_factor=float(cfg.get("label_smoothing_factor", 0.0)),
        eval_strategy=cfg.get("evaluation_strategy", "epoch"),
        save_strategy=cfg.get("save_strategy", "epoch"),
        logging_steps=int(cfg.get("logging_steps", 20)),
        save_total_limit=int(cfg.get("save_total_limit", 2)),
        predict_with_generate=bool(cfg.get("predict_with_generate", True)),
        generation_num_beams=int(cfg.get("generation_num_beams", 4)),
        generation_max_length=max_target,
        load_best_model_at_end=bool(cfg.get("load_best_model_at_end", True)),
        metric_for_best_model=cfg.get("metric_for_best_model", "chrf"),
        greater_is_better=bool(cfg.get("greater_is_better", True)),
        report_to=[],
    )

    trainer = Seq2SeqTrainer(
        model=model,
        args=training_args,
        train_dataset=tokenized["train"],
        eval_dataset=tokenized["validation"],
        processing_class=tokenizer,
        data_collator=collator,
        compute_metrics=compute_metrics,
        callbacks=[
            EarlyStoppingCallback(
                early_stopping_patience=int(cfg.get("early_stopping_patience", 3))
            )
        ],
    )
    resume = cfg.get("resume_from_checkpoint") or None
    if isinstance(resume, str) and not Path(resume).exists():
        raise FileNotFoundError(f"resume_from_checkpoint does not exist: {resume}")
    trainer.train(resume_from_checkpoint=resume)
    trainer.save_model(output_dir / "best")
    tokenizer.save_pretrained(output_dir / "best")
    metrics = trainer.evaluate()
    if torch.cuda.is_available():
        peak_mib = torch.cuda.max_memory_allocated() / 1024**2
        metrics["peak_vram_mib"] = round(peak_mib, 1)
        print(f"peak VRAM (torch.cuda.max_memory_allocated): {peak_mib:.0f} MiB")
    (output_dir / "final_metrics.json").write_text(
        json.dumps(metrics, indent=2, sort_keys=True), encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
