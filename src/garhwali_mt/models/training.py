"""Reusable sequence-to-sequence training implementation."""

from __future__ import annotations

import inspect
import logging
import math
from pathlib import Path
from typing import Any, Iterable

import numpy as np
import sacrebleu
import torch
from transformers import __version__ as transformers_version
from transformers import (
    DataCollatorForSeq2Seq,
    EarlyStoppingCallback,
    Seq2SeqTrainer,
    Seq2SeqTrainingArguments,
)

from garhwali_mt.data.loader import load_translation_dataset
from garhwali_mt.data.preprocessing import preprocess_batch
from garhwali_mt.data.validation import validate_translation_columns
from garhwali_mt.exceptions import ConfigurationError
from garhwali_mt.io import write_json
from garhwali_mt.models.factory import load_model, load_tokenizer, validate_model_type
from garhwali_mt.normalization import nllb_lang_code
from garhwali_mt.utils.metadata import build_run_manifest
from garhwali_mt.utils.paths import project_root
from garhwali_mt.utils.reproducibility import set_reproducible_seed

LOGGER = logging.getLogger(__name__)


def select_frozen(param_names: Iterable[str], patterns: Iterable[str] | None) -> set[str]:
    """Return parameter names containing at least one configured substring."""

    selected = list(patterns or [])
    return {name for name in param_names if any(pattern in name for pattern in selected)}


def decodable(token_ids: Any, tokenizer: Any) -> np.ndarray:
    """Replace label padding and invalid IDs before tokenizer decoding."""

    values = np.asarray(token_ids)
    valid = (values >= 0) & (values < len(tokenizer))
    return np.where(valid, values, tokenizer.pad_token_id)


def resolve_warmup(config: dict[str, Any], *, n_train: int) -> dict[str, int | float]:
    """Translate ratio-based warmup to the installed Transformers API."""

    supported = inspect.signature(Seq2SeqTrainingArguments.__init__).parameters
    if "warmup_steps" in config:
        return {"warmup_steps": int(config["warmup_steps"])}
    ratio = float(config.get("warmup_ratio", 0.05))
    if "warmup_ratio" in supported:
        return {"warmup_ratio": ratio}

    per_device = int(config.get("per_device_train_batch_size", 4))
    accumulation = int(config.get("gradient_accumulation_steps", 8))
    epochs = float(config.get("num_train_epochs", 5))
    steps_per_epoch = max(1, math.ceil(n_train / (per_device * accumulation)))
    total_steps = max(1, math.ceil(steps_per_epoch * epochs))
    warmup_steps = int(round(total_steps * ratio))
    LOGGER.info(
        "warmup_ratio=%s is unsupported by Transformers %s; using %s/%s warmup steps",
        ratio,
        transformers_version,
        warmup_steps,
        total_steps,
    )
    return {"warmup_steps": warmup_steps}


def _sample_dataset(dataset: Any, config: dict[str, Any]) -> Any:
    seed = int(config.get("seed", 42))
    limits = {
        "train": config.get("max_train_samples"),
        "validation": config.get("max_eval_samples"),
    }
    for offset, (split, limit) in enumerate(limits.items()):
        if limit:
            dataset[split] = (
                dataset[split]
                .shuffle(seed=seed + offset)
                .select(range(min(int(limit), len(dataset[split]))))
            )
    return dataset


def _freeze_parameters(model: Any, patterns: Iterable[str] | None) -> None:
    frozen = select_frozen((name for name, _ in model.named_parameters()), patterns)
    if not frozen:
        return
    count = 0
    for name, parameter in model.named_parameters():
        if name in frozen:
            parameter.requires_grad = False
            count += parameter.numel()
    trainable = sum(
        parameter.numel() for parameter in model.parameters() if parameter.requires_grad
    )
    LOGGER.info(
        "froze %s tensors (%s parameters); %s remain trainable",
        len(frozen),
        f"{count:,}",
        f"{trainable:,}",
    )


def _metric_function(tokenizer: Any):
    def compute_metrics(eval_prediction: Any) -> dict[str, float]:
        predictions, labels = eval_prediction
        if isinstance(predictions, tuple):
            predictions = predictions[0]
        predicted_text = tokenizer.batch_decode(
            decodable(predictions, tokenizer), skip_special_tokens=True
        )
        reference_text = tokenizer.batch_decode(
            decodable(labels, tokenizer), skip_special_tokens=True
        )
        return {
            "bleu": round(sacrebleu.corpus_bleu(predicted_text, [reference_text]).score, 4),
            "chrf": round(
                sacrebleu.corpus_chrf(predicted_text, [reference_text], word_order=2).score,
                4,
            ),
        }

    return compute_metrics


def train(config: dict[str, Any]) -> dict[str, Any]:
    """Run a configured training experiment and return final evaluation metrics."""

    model_type = validate_model_type(config.get("model_type", "mt5"))
    seed = int(config.get("seed", 42))
    output_dir = Path(config["output_dir"])
    resume = config.get("resume_from_checkpoint") or None
    if (
        output_dir.is_dir()
        and any(output_dir.iterdir())
        and not resume
        and not config.get("overwrite_output_dir", False)
    ):
        raise ConfigurationError(
            f"Output directory is not empty: {output_dir}. Use a new experiment/output_dir, "
            "set resume_from_checkpoint, or explicitly set overwrite_output_dir: true."
        )
    set_reproducible_seed(seed)
    device_name = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU"
    LOGGER.info(
        "training start | experiment=%s dataset=%s model=%s device=%s seed=%s",
        config.get("experiment_id") or config.get("run_name"),
        config.get("dataset_version", "unspecified"),
        config["model_name_or_path"],
        device_name,
        seed,
    )

    dataset = _sample_dataset(
        load_translation_dataset(
            {"train": config["train_file"], "validation": config["validation_file"]}
        ),
        config,
    )
    for split in ("train", "validation"):
        validate_translation_columns(dataset[split].column_names, split=split)
    LOGGER.info(
        "loaded dataset | train=%s validation=%s", len(dataset["train"]), len(dataset["validation"])
    )

    revision = config.get("model_revision", "main")
    tokenizer = load_tokenizer(
        config["model_name_or_path"], model_type=model_type, revision=revision
    )
    dtype = getattr(torch, config["dtype"]) if config.get("dtype") else None
    model = load_model(config["model_name_or_path"], revision=revision, dtype=dtype)
    if config.get("gradient_checkpointing"):
        model.gradient_checkpointing_enable()
        model.config.use_cache = False
    _freeze_parameters(model, config.get("freeze_param_patterns"))
    if config.get("freeze_param_patterns") and config.get("gradient_checkpointing"):
        model.enable_input_require_grads()

    if model_type == "nllb":
        target_codes = {nllb_lang_code(lang) for lang in dataset["train"].unique("target_lang")}
        if len(target_codes) != 1:
            raise ValueError(
                "NLLB path expects a single target language code across the corpus "
                f"(Hindi-proxy convention); found {sorted(target_codes)}"
            )
        model.generation_config.forced_bos_token_id = tokenizer.convert_tokens_to_ids(
            next(iter(target_codes))
        )

    max_source = int(config.get("max_source_length", 192))
    max_target = int(config.get("max_target_length", 192))

    def tokenize(batch: dict[str, Any]) -> dict[str, Any]:
        return preprocess_batch(
            batch,
            tokenizer,
            model_type=model_type,
            max_source_length=max_source,
            max_target_length=max_target,
        )

    tokenized = dataset.map(tokenize, batched=True, remove_columns=dataset["train"].column_names)
    collator = DataCollatorForSeq2Seq(tokenizer=tokenizer, model=model, pad_to_multiple_of=8)
    output_dir.mkdir(parents=True, exist_ok=True)
    write_json(output_dir / "run_manifest.json", build_run_manifest(config, root=project_root()))

    use_cuda = torch.cuda.is_available()
    use_bf16 = bool(config.get("bf16", False) and use_cuda and torch.cuda.is_bf16_supported())
    use_fp16 = bool(config.get("fp16", False) and use_cuda)
    if config.get("bf16", False) and use_cuda and not use_bf16:
        LOGGER.warning("bf16 requested but unsupported by this GPU; using fp32")

    args = Seq2SeqTrainingArguments(
        output_dir=str(output_dir),
        run_name=config.get("run_name"),
        seed=seed,
        learning_rate=float(config.get("learning_rate", 3e-4)),
        weight_decay=float(config.get("weight_decay", 0.01)),
        optim=config.get("optim", "adamw_torch"),
        max_grad_norm=float(config.get("max_grad_norm", 1.0)),
        **resolve_warmup(config, n_train=len(tokenized["train"])),
        num_train_epochs=float(config.get("num_train_epochs", 5)),
        per_device_train_batch_size=int(config.get("per_device_train_batch_size", 4)),
        per_device_eval_batch_size=int(config.get("per_device_eval_batch_size", 4)),
        gradient_accumulation_steps=int(config.get("gradient_accumulation_steps", 8)),
        fp16=use_fp16,
        bf16=use_bf16,
        label_smoothing_factor=float(config.get("label_smoothing_factor", 0.0)),
        eval_strategy=config.get("evaluation_strategy", "epoch"),
        save_strategy=config.get("save_strategy", "epoch"),
        logging_steps=int(config.get("logging_steps", 20)),
        save_total_limit=int(config.get("save_total_limit", 2)),
        predict_with_generate=bool(config.get("predict_with_generate", True)),
        generation_num_beams=int(config.get("generation_num_beams", 4)),
        generation_max_length=max_target,
        load_best_model_at_end=bool(config.get("load_best_model_at_end", True)),
        metric_for_best_model=config.get("metric_for_best_model", "chrf"),
        greater_is_better=bool(config.get("greater_is_better", True)),
        report_to=[],
    )
    trainer_kwargs: dict[str, Any] = {
        "model": model,
        "args": args,
        "train_dataset": tokenized["train"],
        "eval_dataset": tokenized["validation"],
        "data_collator": collator,
        "compute_metrics": _metric_function(tokenizer),
        "callbacks": [
            EarlyStoppingCallback(
                early_stopping_patience=int(config.get("early_stopping_patience", 3))
            )
        ],
    }
    tokenizer_arg = (
        "processing_class"
        if "processing_class" in inspect.signature(Seq2SeqTrainer.__init__).parameters
        else "tokenizer"
    )
    trainer_kwargs[tokenizer_arg] = tokenizer
    trainer = Seq2SeqTrainer(**trainer_kwargs)
    if isinstance(resume, str) and not Path(resume).exists():
        raise FileNotFoundError(f"resume_from_checkpoint does not exist: {resume}")
    trainer.train(resume_from_checkpoint=resume)
    trainer.save_model(output_dir / "best")
    tokenizer.save_pretrained(output_dir / "best")
    metrics = trainer.evaluate()
    if use_cuda:
        metrics["peak_vram_mib"] = round(torch.cuda.max_memory_allocated() / 1024**2, 1)
    write_json(output_dir / "final_metrics.json", metrics)
    LOGGER.info("training complete | output=%s metrics=%s", output_dir, metrics)
    return metrics
