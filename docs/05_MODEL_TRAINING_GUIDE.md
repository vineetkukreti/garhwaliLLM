# Model Selection and Training Guide

## 1. Why not train from scratch?

A useful foundation model requires far more text and GPU compute than are available here. Your scarce resource is parallel Garhwali data. Fine-tune pretrained multilingual models so that compute is spent learning translation mappings rather than relearning Unicode, Devanagari, Hindi, and general semantics.

## 2. Model ladder

| Model | Role | Strength | Limitation | Hardware approach |
|---|---|---|---|---|
| `google/mt5-small` | Primary baseline | Multilingual text-to-text; Hindi in pretraining | Garhwali not explicitly listed in mC4 languages | Full/partial fine-tune on 15-16 GB; reduced settings locally |
| `google/byt5-small` | Robustness baseline | Byte-level; handles any script/spelling and noise | Longer sequences, slower | Cloud full/partial fine-tune |
| Compact T5Gemma | New encoder-decoder comparison | Modern architecture, compact variants | Validate exact checkpoint/license/tool compatibility | Colab/Kaggle |
| `google/translategemma-4b-it` | Advanced model | Translation-specialized 4B model | Garhwali not assumed supported; heavier | 4-bit QLoRA on ~16 GB GPU, subject to runtime |
| IndicTrans2 | Teacher/pivot baseline | Strong Hindi/English/22 scheduled languages | Official list does not include Garhwali | Use Hindi-English/pivot, not as native Garhwali support |

Garhwali's absence from a model's supported-language list does not prevent fine-tuning, but it removes any guarantee of zero-shot performance.

## 3. Experiment sequence

### E0 - Data sanity baseline

- 500-2,000 reviewed pairs.
- mT5-small.
- 1 epoch or a small maximum-step run.
- Goal: prove tokenization, labels, loss, generation, checkpoint, and evaluation.

### E1 - First meaningful baseline

- 5,000+ gold pairs.
- Bidirectional training.
- mT5-small.
- 3-8 epochs with early stopping.
- Run at least two learning rates.

### E2 - Byte-level comparison

- Same data/splits as E1.
- ByT5-small.
- Longer max token length because byte sequences expand.
- Compare noise robustness and latency.

### E3 - Data ablations

- Gold only.
- Gold + human-corrected synthetic.
- Gold + monolingual adaptation.
- Gold with/without Hindi-English auxiliary transfer.

### E4 - Advanced QLoRA

- 30,000+ reviewed pairs preferred.
- TranslateGemma 4B, 4-bit NF4.
- LoRA rank 16/32, all linear layers where supported.
- Cloud GPU only.

## 4. Training representation

For mT5/ByT5, use explicit task prefixes:

```text
translate Garhwali to Hindi: <source text>
translate Hindi to Garhwali: <source text>
translate Garhwali to English: <source text>
translate English to Garhwali: <source text>
```

Use one record per direction. If a human pair is trustworthy both ways, generate a reversed training row with a distinct derived ID, while keeping both in the same split group.

For chat/causal models, use a stable prompt and train loss only on the assistant target when the trainer supports completion-only loss.

## 5. Tokenizer audit

Before training each model, calculate by language/dialect:

- Mean and p95 tokens per sentence.
- Characters per token.
- Percentage of byte fallback/unknown tokens.
- Truncation rate at proposed max length.
- Top 100 overly fragmented words.

Do not train a new tokenizer immediately. First compare mT5 and ByT5. A new tokenizer can damage pretrained embedding alignment and requires careful embedding initialization/continued pretraining.

## 6. Baseline hyperparameters

### mT5-small starting point

```yaml
learning_rate: 0.0003
num_train_epochs: 10
per_device_train_batch_size: 4
per_device_eval_batch_size: 8
gradient_accumulation_steps: 8
max_source_length: 192
max_target_length: 192
weight_decay: 0.01
warmup_ratio: 0.05
optim: adafactor
gradient_checkpointing: false
fp16: false
bf16: true when the assigned GPU supports it
generation_num_beams: 1 during training, 4 for final/manual evaluation
metric_for_best_model: chrf
save_total_limit: 1
output_dir: /content/drive/MyDrive/mt5_garhwali_ckpt
```

Do not use FP16 for the current mT5-small run. The previous FP16 setup produced unstable/dead training. Use BF16 only on GPUs that support it; otherwise train in FP32.

The standalone notebook `garhwali_llm.ipynb` is the current recommended Colab training path. It includes the fixes that matter most:

- direction prefix is built per row from `source_lang` and `target_lang`
- labels are tokenized with `padding=False` so the collator pads labels as `-100`
- training uses `source_text_norm` and `target_text_norm`
- split grouping uses the unordered normalized text pair, not direction-bearing `pair_id`
- duplicate/conflicting rows are removed before training
- checkpoints are written to Google Drive

On a 6 GB GPU, begin with batch size 1, accumulation 16-32, max length 128, gradient checkpointing, and optionally LoRA. Do not use the laptop as the main full-finetuning machine.

### TranslateGemma 4B QLoRA starting point

```yaml
quantization: nf4_4bit
double_quantization: true
compute_dtype: float16
lora_rank: 16
lora_alpha: 32
lora_dropout: 0.05
target_modules: all-linear
learning_rate: 0.0001
per_device_train_batch_size: 1
gradient_accumulation_steps: 16
max_length: 256
epochs: 2
gradient_checkpointing: true
```

Run a 100-example memory smoke test first. GPU/kernel compatibility and actual free-tier hardware vary.

## 7. Training loop requirements

- Set and record seeds.
- Log dataset version and hashes.
- Evaluate at fixed step/epoch intervals.
- Save best and last checkpoints.
- Save every 200-500 steps on ephemeral cloud runtimes.
- Keep at most 2-3 local checkpoints and push important ones to durable storage.
- Use early stopping after several non-improving evaluations.
- Clip gradients, typically at 1.0.
- Log training/evaluation loss, chrF++, BLEU, learning rate, GPU memory, and elapsed time.

## 8. Multi-task and data mixing

When adding Hindi-English auxiliary data, prevent it from overwhelming Garhwali:

- Use temperature-based or explicit sampling weights.
- Oversample Garhwali directions.
- Report results with and without the auxiliary corpus.
- Keep license-restricted auxiliary data out of commercial builds.

Example batch mix after 10k Garhwali-Hindi pairs:

- 40% Garhwali -> Hindi.
- 40% Hindi -> Garhwali.
- 10% Garhwali <-> English gold/corrected records.
- 10% Hindi <-> English auxiliary.

Adjust from measured performance, not intuition alone.

## 9. Continued pretraining

Optional language-adaptive pretraining can use approved monolingual Garhwali text with a denoising objective before supervised translation fine-tuning.

Run this only as an ablation:

1. Start from the same base checkpoint.
2. Denoise on Garhwali monolingual text.
3. Fine-tune on the exact same parallel corpus.
4. Compare with direct fine-tuning.

Small or noisy monolingual corpora can cause overfitting or forgetting.

## 10. Synthetic-data workflow

1. Select approved monolingual source sentences.
2. Generate 2-4 translation candidates.
3. Rank with heuristic/semantic checks.
4. Native reviewer accepts, edits, or rejects.
5. Only accepted/edited rows enter gold; record their provenance.
6. Train gold-only and gold+synthetic models.
7. Retain synthetic data only if hidden-test and human evaluation improve.

## 11. Common failure diagnosis

| Symptom | Likely cause | Response |
|---|---|---|
| Model copies input | Direction imbalance, insufficient pairs, prompt mismatch | Check prefixes, balance directions, inspect labels |
| Hindi output for Garhwali target | Pretraining dominance, weak target data | Add high-quality Garhwali targets; weight target direction |
| Good BLEU, poor dialect naturalness | Reference/source bias | Dialect-stratified human review and data |
| Empty/repeated output | LR too high, bad labels, decoding problem | Inspect tokenized labels, reduce LR, check EOS/pad |
| Low eval loss but bad generation | Label padding scored as target tokens | Ensure target labels use dynamic padding and padded labels are `-100` |
| High validation score too early | Train/validation leakage | Audit split groups and keep direction twins in the same split |
| Numbers change | Weak representation/decoding | Add challenge data and constrained post-checks |
| Training loss falls, validation worsens | Overfitting/duplicates | Early stop, deduplicate, expand gold data |
| OOM | Length/batch/model too large | Reduce batch/length, checkpointing, LoRA/QLoRA |
| Cloud session lost | Ephemeral storage | Frequent checkpoints and durable uploads |

## 12. Model selection

Rank models on:

- Human adequacy and critical errors.
- chrF++ and SacreBLEU.
- Dialect/domain minimum performance.
- Numeric/entity preservation.
- p50/p95 latency.
- Peak RAM/VRAM.
- Model/download size.
- License compatibility.

The “best” research score is not automatically the best laptop/API model.
