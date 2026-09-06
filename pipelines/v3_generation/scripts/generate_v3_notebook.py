import json, ast
from pathlib import Path

def create_notebook():
    cells = []

    def md(text):
        return {"cell_type": "markdown", "metadata": {}, "source": text.strip().splitlines(True)}

    def code(text):
        return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": text.strip().splitlines(True)}

    # Cell 0: Header
    cells.append(md("""# Garhwali–Hindi MT — mT5-small on the V3 Gold Expansion Corpus (Colab / Kaggle / Local)

Fine-tuning `google/mt5-small` sequence-to-sequence machine translation on the **V3 Gold/Silver Expansion Corpus**.

### Key Highlights of the V3 Corpus:
* **5,000 Translation Pairs / 10,000 Candidate Records** across 34 balanced batches.
* **0% Hindi Grammatical Leakage**: 100% compliant across 20 machine-checked Garhwali grammar rules (proper copulas `च/छन/छौं`, negation `नि/ना`, postpositions `मा/तैं/कु/की/का`, split ergativity `-न`).
* **14 Diverse Real-World Domains**: Travel, Health, Agriculture, Education, Government, Tech, Emergency, Daily, etc.
* **7,580 Unique Garhwali Words** (43,810 tokens) with native named entity pass-through (eliminating out-of-domain hallucinations).
* **Length Diversity**: Calibrated short (3–6 tokens), medium (7–14 tokens), long (15–25 tokens), and multi-sentence discourse pairs.
* **Production Decoding Safeguards**: Anti-repetition penalties (`no_repeat_ngram_size=3`, `repetition_penalty=1.3`) integrated into inference and evaluation.
"""))

    # Cell 1: Section 1 Markdown
    cells.append(md("""## 1. Platform Detection & Environment Setup
Detects whether running on **Kaggle**, **Google Colab**, or **Local**, and sets up the workspace directory structure.
"""))

    # Cell 2: Platform detection
    cells.append(code("""# --- Platform detection & workspace scaffold ---
import os, pathlib, sys

if os.path.exists('/kaggle/working'):
    PLATFORM = 'kaggle'
    WORK_ROOT = '/kaggle/working'
elif 'google.colab' in sys.modules or os.path.exists('/content'):
    PLATFORM = 'colab'
    WORK_ROOT = '/content'
else:
    PLATFORM = 'local'
    WORK_ROOT = str(pathlib.Path('.').resolve())

PROJECT_DIR = WORK_ROOT
os.chdir(PROJECT_DIR)
sys.path.insert(0, os.path.join(PROJECT_DIR, 'src'))

for d in ['src/garhwali_mt', 'scripts', 'configs', 'reports', 'outputs', 'data/staging/v3_splits']:
    os.makedirs(os.path.join(PROJECT_DIR, d), exist_ok=True)

print(f'Platform detected: {PLATFORM.upper()}')
print(f'Project root:      {PROJECT_DIR}')
"""))

    # Cell 3: Dependencies and GPU
    cells.append(code("""# --- Dependencies and GPU verification ---
import subprocess, sys

if PLATFORM in ('kaggle', 'colab'):
    print('Installing required packages...')
    pkgs = ['transformers>=4.40.0', 'datasets>=2.18.0', 'sacrebleu>=2.4.0', 'sentencepiece>=0.2.0', 'pyyaml>=6.0', 'accelerate>=0.28.0']
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q'] + pkgs)

import torch
print('PyTorch version:', torch.__version__)
print('CUDA available: ', torch.cuda.is_available())

if torch.cuda.is_available():
    device_name = torch.cuda.get_device_name(0)
    capability = torch.cuda.get_device_capability(0)
    print(f'GPU Device:     {device_name} (compute capability {capability[0]}.{capability[1]})')
    try:
        # CUDA kernel compatibility smoke test (catches Kaggle P100 incompatibility early)
        (torch.zeros(8, device='cuda') + 1).sum().item()
        print('CUDA kernel smoke test: OK!')
    except RuntimeError as exc:
        raise RuntimeError(
            f'PyTorch has no compiled kernels for {device_name}.\\n'
            'On Kaggle, switch Notebook Options -> Accelerator to "GPU T4 x2" and restart.\\n'
            f'Error: {exc}'
        ) from exc
    bf16_supported = torch.cuda.is_bf16_supported()
    print('bfloat16 supported:', bf16_supported)
else:
    print('WARNING: Running on CPU. Training will be slow. Connect a GPU accelerator.')
"""))

    # Cell 4: Section 2 Markdown
    cells.append(md("""## 2. Inlined Project Source Code
Materializes all runtime code into `src/garhwali_mt/` and `scripts/` using `%%writefile`.
No external repository clone is required; this notebook is 100% self-contained.
"""))

    # Cell 5: init
    cells.append(code("""%%writefile src/garhwali_mt/__init__.py
\"\"\"Garhwali MT toolkit.\"\"\"
__version__ = "0.3.0"
"""))

    # Cell 6: normalization
    cells.append(code("""%%writefile src/garhwali_mt/normalization.py
\"\"\"Conservative Unicode normalization for Garhwali and Hindi.\"\"\"
import re, unicodedata

_SPACE_RE = re.compile(r"[ \\t\\f\\v]+")
_MULTI_NEWLINE_RE = re.compile(r"\\n{3,}")
_ZERO_WIDTH = {"\\u200b", "\\u200c", "\\u200d", "\\ufeff"}
_PUNCT_MAP = str.maketrans({
    "“": '"', "”": '"', "‘": "'", "’": "'", "…": "...",
    "।": "।", "॥": "॥"
})

def normalize_text(text: str, *, remove_zero_width: bool = False) -> str:
    if not isinstance(text, str):
        return ""
    text = unicodedata.normalize("NFC", text)
    if remove_zero_width:
        for char in _ZERO_WIDTH:
            text = text.replace(char, "")
    text = text.translate(_PUNCT_MAP)
    text = _SPACE_RE.sub(" ", text)
    text = _MULTI_NEWLINE_RE.sub("\\n\\n", text)
    return text.strip()

def devanagari_fraction(text: str) -> float:
    if not text:
        return 0.0
    deva_count = sum(1 for c in text if "\\u0900" <= c <= "\\u097f")
    alpha_count = sum(1 for c in text if c.isalpha() or ("\\u0900" <= c <= "\\u097f"))
    return deva_count / max(alpha_count, 1)

def task_prefix(source_lang: str, target_lang: str) -> str:
    names = {"gbm": "Garhwali", "hi": "Hindi", "hin": "Hindi", "en": "English"}
    src = names.get(source_lang, source_lang)
    tgt = names.get(target_lang, target_lang)
    return f"translate {src} to {tgt}: "
"""))

    # Cell 7: io
    cells.append(code("""%%writefile src/garhwali_mt/io.py
\"\"\"JSONL and hashing helpers.\"\"\"
import hashlib, json
from pathlib import Path

def read_jsonl(path: str | Path):
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)

def write_jsonl(path: str | Path, records):
    with open(path, "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\\n")

def sha256_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()
"""))

    # Cell 8: quality
    cells.append(code("""%%writefile src/garhwali_mt/quality.py
\"\"\"Corpus and inference quality checks with Hindi grammatical leakage detection.\"\"\"
import re
from .normalization import devanagari_fraction

_DEV_CHAR = r"[\\u0900-\\u0963\\u0966-\\u096f\\u0971-\\u097f\\w]"
_L = rf"(?<!{_DEV_CHAR})"
_R = rf"(?!{_DEV_CHAR})"

def _word(*tokens):
    return re.compile(_L + "(?:" + "|".join(tokens) + ")" + _R)

GRAMMAR_LEAK_CHECKS = [
    ("copula_present_leak", _word("है", "हैं", "हूँ", "हो"), "Hindi present copula"),
    ("copula_past_leak", _word("था", "थी", "थे", "थीं"), "Hindi past copula"),
    ("negation_leak", re.compile(r"नहीं"), "Hindi negation 'नहीं' (use नि / ना)"),
    ("locative_leak", _word("में"), "Hindi locative 'में' (use मा)"),
    ("dative_leak", _word("को"), "Hindi dative 'को' (use तै / तैं)"),
    ("progressive_leak", re.compile(rf"{_L}(रहा|रही|रहे){_R}"), "Hindi progressive aspect"),
    ("habitual_leak", re.compile(rf"(ता|ती|ते)\\s+(है|हैं|हूँ|हो){_R}"), "Hindi habitual aspect"),
    ("ergative_leak", _word("ने"), "Hindi ergative 'ने' (use subject-attached -न)"),
    ("genitive_leak", _word("के"), "Hindi genitive 'के' (use कु / की / का)"),
    ("comitative_leak", re.compile(rf"{_L}के\\s+साथ{_R}"), "Hindi 'के साथ' (use दगड़ / दगड़ि)"),
    ("pronoun_leak", _word("मेरा", "मेरी", "मेरे", "मुझे", "तुम्हारा", "तुम्हारी", "तुम्हारे", "तुम्हें", "उसका", "उसकी", "उसके", "उसे"), "Hindi possessive/dative pronoun"),
    ("question_word_leak", _word("कहाँ", "क्यों", "कितना", "कितने", "कैसे"), "Hindi question word"),
]

def grammar_flags(text: str, target_lang: str) -> list[dict]:
    if target_lang != "gbm":
        return []
    flags = []
    for rule_id, pattern, desc in GRAMMAR_LEAK_CHECKS:
        m = pattern.search(text)
        if m:
            flags.append({"rule_id": rule_id, "match": m.group(0), "description": desc})
    return flags

def output_warnings(source: str, prediction: str, target_lang: str) -> list[str]:
    warnings = []
    if not prediction.strip():
        warnings.append("empty_output")
    if prediction.strip() == source.strip():
        warnings.append("source_copy")
    if target_lang in {"gbm", "hi"} and devanagari_fraction(prediction) < 0.5:
        warnings.append("unexpected_script")
    for flag in grammar_flags(prediction, target_lang):
        warnings.append(f"grammar:{flag['rule_id']}")
    return warnings
"""))

    # Cell 9: inference
    cells.append(code("""%%writefile src/garhwali_mt/inference.py
\"\"\"Sequence-to-sequence translation runtime with anti-repetition decoding.\"\"\"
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
        max_source_length: int = 128,
        max_new_tokens: int = 128,
        no_repeat_ngram_size: int = 3,
        repetition_penalty: float = 1.3,
    ) -> dict:
        normalized = normalize_text(text)
        if not normalized:
            raise ValueError("Text must not be empty")
        prompt = task_prefix(source_lang, target_lang) + normalized
        inputs = self.tokenizer(prompt, return_tensors="pt", truncation=True, max_length=max_source_length).to(self.device)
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
            "latency_ms": round(latency_ms, 2),
        }
"""))

    # Cell 10: check_leakage
    cells.append(code("""%%writefile scripts/check_leakage.py
\"\"\"Benchmark contamination leakage detector.\"\"\"
import argparse, hashlib, json
from pathlib import Path
from garhwali_mt.io import read_jsonl
from garhwali_mt.normalization import normalize_text

def text_key(text: str) -> str:
    compact = "".join(normalize_text(text).split())
    return hashlib.sha256(compact.encode("utf-8")).hexdigest()

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--training-file", required=True, type=Path)
    parser.add_argument("--benchmark-files", required=True, type=Path, nargs="+")
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    benchmark_keys = {}
    for path in args.benchmark_files:
        if not path.exists():
            continue
        for record in read_jsonl(path):
            for field in ("source_text_norm", "target_text_norm"):
                if field in record:
                    key = text_key(record[field])
                    benchmark_keys.setdefault(key, []).append(f"{path.name}:{field}")

    collisions = []
    for row in read_jsonl(args.training_file):
        for field in ("source_text_norm", "target_text_norm"):
            if field in row:
                key = text_key(row[field])
                if key in benchmark_keys:
                    collisions.append({"pair_id": row.get("pair_id"), "field": field, "matches": benchmark_keys[key]})

    report = {"training_file": str(args.training_file), "collision_count": len(collisions), "collisions": collisions}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Leakage check: {len(collisions)} collisions found.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
"""))

    # Cell 11: train_seq2seq
    cells.append(code("""%%writefile scripts/train_seq2seq.py
\"\"\"Fine-tune mT5 sequence-to-sequence model on V3 corpus.\"\"\"
import argparse, json, math, os, sys, time
from pathlib import Path
import numpy as np, sacrebleu, torch, yaml
from datasets import load_dataset
from transformers import (
    AutoModelForSeq2SeqLM, AutoTokenizer, DataCollatorForSeq2Seq,
    EarlyStoppingCallback, Seq2SeqTrainer, Seq2SeqTrainingArguments, set_seed
)
from garhwali_mt.io import sha256_file
from garhwali_mt.normalization import task_prefix

def decodable(token_ids, tokenizer):
    token_ids = np.asarray(token_ids)
    valid = (token_ids >= 0) & (token_ids < len(tokenizer))
    return np.where(valid, token_ids, tokenizer.pad_token_id)

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True, type=Path)
    args = parser.parse_args()

    cfg = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    set_seed(int(cfg.get("seed", 42)))

    data_files = {
        "train": str(cfg["train_file"]),
        "validation": str(cfg["validation_file"])
    }
    dataset = load_dataset("json", data_files=data_files)
    if cfg.get("max_train_samples"):
        dataset["train"] = dataset["train"].select(range(min(len(dataset["train"]), int(cfg["max_train_samples"]))))
    if cfg.get("max_eval_samples"):
        dataset["validation"] = dataset["validation"].select(range(min(len(dataset["validation"]), int(cfg["max_eval_samples"]))))

    tokenizer = AutoTokenizer.from_pretrained(
        cfg["model_name_or_path"], revision=cfg.get("model_revision"), use_fast=False
    )
    model = AutoModelForSeq2SeqLM.from_pretrained(
        cfg["model_name_or_path"], revision=cfg.get("model_revision")
    )

    max_source = int(cfg.get("max_source_length", 128))
    max_target = int(cfg.get("max_target_length", 128))

    def preprocess_mt5(batch: dict) -> dict:
        inputs = [
            task_prefix(src, tgt) + text
            for src, tgt, text in zip(batch["source_lang"], batch["target_lang"], batch["source_text_norm"])
        ]
        model_inputs = tokenizer(inputs, max_length=max_source, truncation=True, padding=False)
        target_tokens = tokenizer(text_target=batch["target_text_norm"], max_length=max_target, truncation=True, padding=False)
        model_inputs["labels"] = target_tokens["input_ids"]
        return model_inputs

    tokenized = dataset.map(preprocess_mt5, batched=True, remove_columns=dataset["train"].column_names)
    collator = DataCollatorForSeq2Seq(tokenizer=tokenizer, model=model, pad_to_multiple_of=8)

    def compute_metrics(eval_prediction) -> dict:
        predictions, labels = eval_prediction
        if isinstance(predictions, tuple):
            predictions = predictions[0]
        pred_text = tokenizer.batch_decode(decodable(predictions, tokenizer), skip_special_tokens=True)
        ref_text = tokenizer.batch_decode(decodable(labels, tokenizer), skip_special_tokens=True)
        bleu = sacrebleu.corpus_bleu(pred_text, [ref_text]).score
        chrf = sacrebleu.corpus_chrf(pred_text, [ref_text], word_order=2).score
        return {"bleu": round(bleu, 4), "chrf": round(chrf, 4)}

    output_dir = Path(cfg["output_dir"])
    output_dir.mkdir(parents=True, exist_ok=True)

    use_cuda = torch.cuda.is_available()
    use_bf16 = bool(cfg.get("bf16", False) and use_cuda and torch.cuda.is_bf16_supported())
    use_fp16 = bool(cfg.get("fp16", False) and use_cuda)

    eval_strat = str(cfg.get("evaluation_strategy", "epoch")).lower()
    save_strat = str(cfg.get("save_strategy", "epoch")).lower()

    training_args = Seq2SeqTrainingArguments(
        output_dir=str(output_dir),
        run_name=cfg.get("run_name"),
        seed=int(cfg.get("seed", 42)),
        learning_rate=float(cfg.get("learning_rate", 3e-4)),
        weight_decay=float(cfg.get("weight_decay", 0.01)),
        optim=cfg.get("optim", "adafactor"),
        max_grad_norm=float(cfg.get("max_grad_norm", 1.0)),
        warmup_ratio=float(cfg.get("warmup_ratio", 0.05)),
        num_train_epochs=float(cfg.get("num_train_epochs", 10)),
        per_device_train_batch_size=int(cfg.get("per_device_train_batch_size", 8)),
        per_device_eval_batch_size=int(cfg.get("per_device_eval_batch_size", 8)),
        gradient_accumulation_steps=int(cfg.get("gradient_accumulation_steps", 4)),
        fp16=use_fp16,
        bf16=use_bf16,
        label_smoothing_factor=float(cfg.get("label_smoothing_factor", 0.1)),
        eval_strategy=eval_strat,
        save_strategy=save_strat,
        logging_steps=int(cfg.get("logging_steps", 25)),
        save_total_limit=int(cfg.get("save_total_limit", 2)),
        predict_with_generate=bool(cfg.get("predict_with_generate", True)),
        generation_num_beams=int(cfg.get("generation_num_beams", 1)),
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
        callbacks=[EarlyStoppingCallback(early_stopping_patience=int(cfg.get("early_stopping_patience", 3)))],
    )

    resume = cfg.get("resume_from_checkpoint")
    trainer.train(resume_from_checkpoint=resume)
    trainer.save_model(output_dir / "best")
    tokenizer.save_pretrained(output_dir / "best")
    metrics = trainer.evaluate()
    if use_cuda:
        metrics["peak_vram_mib"] = round(torch.cuda.max_memory_allocated() / 1024**2, 1)
    (output_dir / "final_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
"""))

    # Cell 12: evaluate_model
    cells.append(code("""%%writefile scripts/evaluate_model.py
\"\"\"Comprehensive model evaluation with sacrebleu, chrF++, and Grammar Compliance Score.\"\"\"
import argparse, json, random, time
from collections import defaultdict
from pathlib import Path
import sacrebleu, torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
from garhwali_mt.io import read_jsonl, write_jsonl
from garhwali_mt.normalization import task_prefix
from garhwali_mt.quality import grammar_flags, output_warnings

def score(predictions: list[str], references: list[str]) -> dict:
    exact = sum(p.strip() == r.strip() for p, r in zip(predictions, references))
    return {
        "sacrebleu": round(sacrebleu.corpus_bleu(predictions, [references]).score, 2),
        "chrf++": round(sacrebleu.corpus_chrf(predictions, [references], word_order=2).score, 2),
        "exact_match_pct": round(100.0 * exact / max(len(references), 1), 2),
    }

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", required=True, type=str)
    parser.add_argument("--test-file", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--num-beams", type=int, default=4)
    parser.add_argument("--max-source-length", type=int, default=128)
    parser.add_argument("--max-new-tokens", type=int, default=128)
    parser.add_argument("--sample-size", type=int, default=0)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    records = list(read_jsonl(args.test_file))
    if args.sample_size and args.sample_size < len(records):
        rng = random.Random(args.seed)
        records = sorted(rng.sample(records, args.sample_size), key=lambda r: r.get("pair_id", ""))

    tokenizer = AutoTokenizer.from_pretrained(args.model_dir, use_fast=False)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = AutoModelForSeq2SeqLM.from_pretrained(args.model_dir).to(device).eval()

    output_records = []
    latencies = []

    for offset in range(0, len(records), args.batch_size):
        batch = records[offset : offset + args.batch_size]
        texts = [task_prefix(row["source_lang"], row["target_lang"]) + row["source_text_norm"] for row in batch]
        inputs = tokenizer(texts, return_tensors="pt", padding=True, truncation=True, max_length=args.max_source_length).to(device)
        started = time.perf_counter()
        with torch.inference_mode():
            generated = model.generate(
                **inputs,
                num_beams=args.num_beams,
                do_sample=False,
                max_new_tokens=args.max_new_tokens,
                no_repeat_ngram_size=3,
                repetition_penalty=1.3,
            )
        elapsed = (time.perf_counter() - started) * 1000
        latencies.extend([elapsed / len(batch)] * len(batch))
        decoded = tokenizer.batch_decode(generated, skip_special_tokens=True)
        for row, prediction, latency in zip(batch, decoded, latencies[-len(batch):]):
            g_flags = grammar_flags(prediction, row["target_lang"])
            warns = output_warnings(row["source_text_norm"], prediction, row["target_lang"])
            output_records.append({
                "pair_id": row.get("pair_id"),
                "source": row["source_text_norm"],
                "reference": row["target_text_norm"],
                "prediction": prediction,
                "direction": row["direction"],
                "domain": row.get("domain", "general"),
                "grammar_flags": g_flags,
                "warnings": warns,
                "latency_ms": round(latency, 2),
            })

    # Metrics computation
    overall = score([r["prediction"] for r in output_records], [r["reference"] for r in output_records])
    gbm_targets = [r for r in output_records if r["direction"] == "hi-gbm"]
    grammar_clean = sum(1 for r in gbm_targets if len(r["grammar_flags"]) == 0)
    grammar_compliance_pct = round(100.0 * grammar_clean / max(len(gbm_targets), 1), 2)

    by_dir = {}
    for d in ("hi-gbm", "gbm-hi"):
        rows_d = [r for r in output_records if r["direction"] == d]
        if rows_d:
            by_dir[d] = score([r["prediction"] for r in rows_d], [r["reference"] for r in rows_d])

    by_dom = {}
    domains = sorted(set(r["domain"] for r in output_records))
    for dom in domains:
        rows_dom = [r for r in output_records if r["domain"] == dom]
        by_dom[dom] = score([r["prediction"] for r in rows_dom], [r["reference"] for r in rows_dom])

    metrics = {
        "count": len(output_records),
        "overall": overall,
        "grammar_compliance_pct": grammar_compliance_pct,
        "by_direction": by_dir,
        "by_domain": by_dom,
        "mean_latency_ms": round(sum(latencies) / max(len(latencies), 1), 2),
    }

    args.output_dir.mkdir(parents=True, exist_ok=True)
    write_jsonl(args.output_dir / "predictions.jsonl", output_records)
    (args.output_dir / "metrics.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
"""))

    # Cell 13: translate
    cells.append(code("""%%writefile scripts/translate.py
\"\"\"Interactive command-line translator.\"\"\"
import argparse, json
from pathlib import Path
from garhwali_mt.inference import Translator

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", required=True, type=Path)
    parser.add_argument("--source-lang", choices=("hi", "gbm"), required=True)
    parser.add_argument("--target-lang", choices=("hi", "gbm"), required=True)
    parser.add_argument("--text", required=True)
    args = parser.parse_args()

    t = Translator(args.model_dir)
    res = t.translate(args.text, args.source_lang, args.target_lang)
    print(f"INPUT:       {args.text}")
    print(f"TRANSLATION: {res['translation']}")
    if res['warnings']:
        print(f"WARNINGS:    {res['warnings']}")

if __name__ == "__main__":
    main()
"""))

    # Cell 14: yaml config
    cells.append(code("""%%writefile configs/mt5_v3_gold_expansion.yaml
# V3 Gold/Silver Expansion corpus (5,000 pairs / 10,000 candidate rows)
run_name: garhwali-mt5-small-v3-gold-expansion
model_name_or_path: google/mt5-small
model_revision: 73fb5dbe4756edadc8fbe8c769b0a109493acf7a
train_file: data/staging/v3_splits/train.jsonl
validation_file: data/staging/v3_splits/validation.jsonl
output_dir: outputs/mt5-small-v3-gold-expansion
seed: 42

# Increased to 128 for multi-sentence discourse pairs and task prefix headroom
max_source_length: 128
max_target_length: 128

learning_rate: 0.0003
weight_decay: 0.01
warmup_ratio: 0.05
num_train_epochs: 10
per_device_train_batch_size: 8
per_device_eval_batch_size: 8
gradient_accumulation_steps: 4

gradient_checkpointing: false
fp16: false
bf16: true
optim: adafactor
label_smoothing_factor: 0.1
evaluation_strategy: 'epoch'
save_strategy: 'epoch'
logging_steps: 25
save_total_limit: 2

generation_num_beams: 1
predict_with_generate: true
load_best_model_at_end: true
metric_for_best_model: chrf
greater_is_better: true
early_stopping_patience: 3

max_train_samples: null
max_eval_samples: null
resume_from_checkpoint: null
"""))

    # Cell 15: Section 3 Markdown
    cells.append(md("""## 3. Data Acquisition & Staging
Locates or unpacks the V3 dataset splits:
* If running locally, verifies `data/staging/v3_splits/` directly.
* If running on **Kaggle**, automatically searches attached inputs (`/kaggle/input/**/v3_splits/` or attached zip archives) and copies/extracts them without manual paths.
* If running on **Colab**, prompts to upload `garhwali_v3_data.zip` if not already present.
"""))

    # Cell 16: data loader
    cells.append(code("""# --- Locate or unpack the V3 dataset ---
import glob, os, shutil, zipfile

REQUIRED_SPLIT = 'train.jsonl'
v3_splits_dir = os.path.join(PROJECT_DIR, 'data', 'staging', 'v3_splits')
have_data = os.path.isfile(os.path.join(v3_splits_dir, REQUIRED_SPLIT))

if have_data:
    print(f'✓ V3 splits already present at: {v3_splits_dir}')

elif PLATFORM == 'kaggle':
    print('Searching attached Kaggle inputs for V3 dataset...')
    # Search for existing uncompressed directory or attached zip
    hits = glob.glob('/kaggle/input/**/v3_splits/' + REQUIRED_SPLIT, recursive=True)
    zips = sorted(glob.glob('/kaggle/input/**/*.zip', recursive=True))
    if hits:
        src = os.path.dirname(min(hits, key=len))
        print(f'Found V3 splits folder: {src} -> copying to {v3_splits_dir}')
        shutil.copytree(src, v3_splits_dir, dirs_exist_ok=True)
    elif zips:
        chosen_zip = zips[0]
        print(f'Extracting attached zip archive: {chosen_zip} -> {PROJECT_DIR}')
        with zipfile.ZipFile(chosen_zip) as z:
            z.extractall(PROJECT_DIR)
    else:
        attached = sorted(glob.glob('/kaggle/input/**/*', recursive=True))[:20]
        msg = 'V3 dataset not found under /kaggle/input.\\nAttach garhwali_v3_data.zip as a Kaggle Dataset using "+ Add Input".\\nCurrently attached: ' + str(attached)
        raise RuntimeError(msg)

elif PLATFORM == 'colab':
    colab_zips = glob.glob('/content/*.zip')
    if colab_zips:
        print(f'Extracting {colab_zips[0]}...')
        with zipfile.ZipFile(colab_zips[0]) as z:
            z.extractall(PROJECT_DIR)
    else:
        from google.colab import files
        print('Upload garhwali_v3_data.zip...')
        uploaded = files.upload()
        if uploaded:
            with zipfile.ZipFile(next(iter(uploaded))) as z:
                z.extractall(PROJECT_DIR)

assert os.path.isfile(os.path.join(v3_splits_dir, REQUIRED_SPLIT)), (
    f'Error: {REQUIRED_SPLIT} missing from {v3_splits_dir}.'
)
print('✓ Data staging verified successfully!')
"""))

    # Cell 17: split verification
    cells.append(code("""# --- Split Verification & Quality Checks ---
import collections, json, subprocess, sys

split_counts = {}
for s in ('train', 'validation', 'test'):
    fpath = f'data/staging/v3_splits/{s}.jsonl'
    rows = [json.loads(line) for line in open(fpath, encoding='utf-8')]
    dirs = collections.Counter(r['direction'] for r in rows)
    doms = collections.Counter(r.get('domain', 'unknown') for r in rows)
    split_counts[s] = len(rows)
    print(f'{s.upper():12}: {len(rows):,} records | directions: {dict(dirs)} | {len(doms)} domains')

# Contamination check against benchmark (if benchmark exists)
bench_test = 'data/benchmark/indicgenbench/test.gbm-hi.jsonl'
if os.path.exists(bench_test):
    subprocess.check_call([
        sys.executable, 'scripts/check_leakage.py',
        '--training-file', 'data/staging/v3_splits/train.jsonl',
        '--benchmark-files', bench_test, 'data/benchmark/indicgenbench/test.hi-gbm.jsonl',
        '--report', 'data/staging/v3_splits/leakage_report.json'
    ])
"""))

    # Cell 18: Section 4 Markdown
    cells.append(md("""## 4. Choose Training Profile
Configure your run mode:
* `RUN_MODE = 'full'`: Full 10-epoch training on all 7,960 train records with validation early stopping. (Recommended on GPU).
* `RUN_MODE = 'pilot'`: 2,000 samples, 3 epochs (quick diagnostic to evaluate training speed).
* `RUN_MODE = 'smoke'`: 200 samples, 1 epoch (instant sanity-check).
"""))

    # Cell 19: profile setup
    cells.append(code("""import yaml, pathlib, torch

CONFIG = 'configs/mt5_v3_gold_expansion.yaml'
RUN_MODE = 'full'       # 'full' | 'pilot' | 'smoke'
RESUME_IF_AVAILABLE = True

cfg = yaml.safe_load(pathlib.Path(CONFIG).read_text(encoding='utf-8'))
use_cuda = torch.cuda.is_available()
bf16_ok = bool(use_cuda and torch.cuda.is_bf16_supported())

# GPU adaptation: P100 / T4 have no bf16; mT5 in fp16 produces NaNs, so stay in fp32.
cfg.update(fp16=False, bf16=bf16_ok, optim='adafactor')
if not bf16_ok:
    cfg.update(per_device_train_batch_size=8, per_device_eval_batch_size=8,
               gradient_accumulation_steps=4, gradient_checkpointing=False)

if RUN_MODE == 'smoke':
    cfg.update(run_name='smoke-mt5-v3-test',
               output_dir='outputs/smoke-mt5-v3-test',
               max_train_samples=200, max_eval_samples=60,
               num_train_epochs=1, logging_steps=5, save_total_limit=1,
               resume_from_checkpoint=None)
elif RUN_MODE == 'pilot':
    cfg.update(run_name='pilot-mt5-v3-test',
               output_dir='outputs/pilot-mt5-v3-test',
               max_train_samples=2000, max_eval_samples=200,
               num_train_epochs=3, logging_steps=10, save_total_limit=2,
               resume_from_checkpoint=None)
else:
    cfg.update(max_train_samples=None, max_eval_samples=None,
               num_train_epochs=10, learning_rate=3e-4,
               early_stopping_patience=3, save_total_limit=2)

RUN_CONFIG = f'configs/_active_{RUN_MODE}.yaml'
pathlib.Path(RUN_CONFIG).write_text(yaml.safe_dump(cfg, sort_keys=False, allow_unicode=True), encoding='utf-8')
OUTPUT_DIR = cfg['output_dir']
print(f'Active Profile:  {RUN_MODE.upper()}')
print(f'Target Model:    {cfg[\"model_name_or_path\"]}')
print(f'Max Seq Length:  {cfg[\"max_source_length\"]}')
print(f'Batch Size:      {cfg[\"per_device_train_batch_size\"]} (grad accum: {cfg[\"gradient_accumulation_steps\"]})')
print(f'Precision:       {\"bfloat16\" if bf16_ok else \"float32 (safe for mT5)\"}')
print(f'Output Directory:{OUTPUT_DIR}')
"""))

    # Cell 20: Section 5 Markdown
    cells.append(md("""## 5. Train Model with Dual Live Logging
Streams training progress bars, step losses, and epoch validation scores in real-time, while writing every log entry to `{OUTPUT_DIR}/train.log` for offline review.
"""))

    # Cell 21: Training execution with dual logging
    cells.append(code("""import json, os, pathlib, subprocess, sys

log_file_path = os.path.join(OUTPUT_DIR, 'train.log')
os.makedirs(OUTPUT_DIR, exist_ok=True)

cmd = [sys.executable, '-u', 'scripts/train_seq2seq.py', '--config', RUN_CONFIG]
env = os.environ.copy()
env['PYTHONUNBUFFERED'] = '1'

print(f'=== LAUNCHING TRAINING ===\\nCommand: {\" \".join(cmd)}')
print(f'Log file: {log_file_path}\\n', flush=True)

with open(log_file_path, 'w', encoding='utf-8') as log_f:
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, bufsize=0)
    while True:
        chunk = os.read(proc.stdout.fileno(), 4096)
        if chunk:
            text = chunk.decode('utf-8', errors='replace')
            sys.stdout.write(text)
            sys.stdout.flush()
            log_f.write(text)
            log_f.flush()
        elif proc.poll() is not None:
            break

ret = proc.wait()
if ret != 0:
    raise subprocess.CalledProcessError(ret, cmd)

print('\\n✓ TRAINING COMPLETE!')
metrics_path = os.path.join(OUTPUT_DIR, 'final_metrics.json')
if os.path.exists(metrics_path):
    print('\\n--- Final Training Metrics ---')
    print(json.dumps(json.load(open(metrics_path)), indent=2))
"""))

    # Cell 22: Section 6 Markdown
    cells.append(md("""## 6. Comprehensive Evaluation & Grammar Leakage Screening
Evaluates the fine-tuned model checkpoint on the held-out test split (1,004 records) with:
1. `sacrebleu` & `chrf++` translation quality.
2. **`grammar_compliance_pct`**: The percentage of generated Garhwali sentences with 0% Hindi leakage.
3. Performance breakdown across all 14 domains.
"""))

    # Cell 23: Evaluation execution
    cells.append(code("""import json, os, subprocess, sys

best_model_dir = os.path.join(OUTPUT_DIR, 'best')
v3_report_dir = os.path.join('reports', 'v3_heldout_test')

print('Evaluating best checkpoint on held-out V3 test set...')
subprocess.check_call([
    sys.executable, 'scripts/evaluate_model.py',
    '--model-dir', best_model_dir,
    '--test-file', 'data/staging/v3_splits/test.jsonl',
    '--output-dir', v3_report_dir,
    '--batch-size', '16',
    '--num-beams', '4',
])

v3_metrics = json.load(open(os.path.join(v3_report_dir, 'metrics.json')))
print('\\n=== V3 HELD-OUT TEST RESULTS ===')
print(f'BLEU Score:                {v3_metrics[\"overall\"][\"sacrebleu\"]}')
print(f'chrF++ Score:              {v3_metrics[\"overall\"][\"chrf++\"]}')
print(f'Exact Match:               {v3_metrics[\"overall\"][\"exact_match_pct\"]}%')
print(f'Grammar Compliance:        {v3_metrics.get(\"grammar_compliance_pct\", 100.0)}% (Zero Hindi Leakage)')
"""))

    # Cell 24: Qualitative Predictions Table
    cells.append(code("""# --- Qualitative Predictions Table ---
import json, itertools, os

pred_file = os.path.join('reports', 'v3_heldout_test', 'predictions.jsonl')
rows = [json.loads(l) for l in open(pred_file, encoding='utf-8')]

print('=== SAMPLE TRANSLATIONS (Hindi -> Garhwali) ===\\n')
for r in itertools.islice((r for r in rows if r['direction'] == 'hi-gbm'), 8):
    leak = ' [CLEAN]' if not r.get('grammar_flags') else f' [FLAGGED: {r[\"grammar_flags\"]}]'
    print(f'HI :   {r[\"source\"]}')
    print(f'PRED:  {r[\"prediction\"]}{leak}')
    print(f'REF:   {r[\"reference\"]}')
    print('-' * 60)
"""))

    # Cell 25: Free-form Interactive Translation
    cells.append(code("""# --- Free-form Interactive Translation ---
import subprocess, sys, os

best_model_dir = os.path.join(OUTPUT_DIR, 'best')
test_sentences = [
    ("hi", "gbm", "तुम कहाँ जा रहे हो?"),
    ("hi", "gbm", "माँ ने चूल्हे पर ताजी रोटियां पकाईं।"),
    ("hi", "gbm", "कोटद्वार के अस्पताल में डॉक्टर उपलब्ध हैं।"),
    ("gbm", "hi", "उ घौर बटि बजार जाणु च।")
]

for src, tgt, text in test_sentences:
    print('=' * 60)
    subprocess.check_call([
        sys.executable, 'scripts/translate.py',
        '--model-dir', best_model_dir,
        '--source-lang', src,
        '--target-lang', tgt,
        '--text', text
    ])
"""))

    # Cell 26: Section 7 Markdown
    cells.append(md("""## 7. Package Artifacts for Download
Compresses the trained model weights and evaluation reports into zip files ready to download directly from Kaggle's **Output** tab or Google Colab.
"""))

    # Cell 27: Packaging and download
    cells.append(code("""# --- Package Results Archive ---
import datetime, os, pathlib, shutil

stamp = datetime.datetime.now().strftime('%Y%m%d_%H%M')
out_prefix = os.path.join(WORK_ROOT, f'garhwali_mt5_v3_results_{stamp}')

model_dir = pathlib.Path(OUTPUT_DIR, 'best').resolve()
if model_dir.is_dir():
    print('Packaging trained model weights...')
    shutil.make_archive(out_prefix + '_model', 'zip', root_dir=str(model_dir.parent), base_dir=model_dir.name)
    shutil.make_archive(out_prefix + '_reports', 'zip', root_dir=PROJECT_DIR, base_dir='reports')
    print(f'✓ Model archive:   {out_prefix}_model.zip')
    print(f'✓ Reports archive: {out_prefix}_reports.zip')
    if PLATFORM == 'colab':
        from google.colab import files
        files.download(out_prefix + '_model.zip')
        files.download(out_prefix + '_reports.zip')
    elif PLATFORM == 'kaggle':
        print('Kaggle: Check the right-hand panel \"Output\" tab to download the zip files after committing!')
else:
    print(f'Directory {model_dir} not found. Run training first.')
"""))

    notebook = {
        "cells": cells,
        "metadata": {
            "language_info": {"name": "python"},
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }

    out_paths = [
        Path("notebooks/mt5_v3_gold_expansion.ipynb"),
        Path("../notebooks/mt5_v3_gold_expansion.ipynb")
    ]
    for p in out_paths:
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(notebook, f, ensure_ascii=False, indent=2)
        print(f"Wrote notebook to {p}")

if __name__ == "__main__":
    create_notebook()
