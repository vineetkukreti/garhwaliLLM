---
title: Kafal AI - Garhwali Hindi Neural Translator
emoji: 🏔️
colorFrom: indigo
colorTo: amber
sdk: gradio
sdk_version: 4.44.0
app_file: app.py
pinned: false
license: apache-2.0
short_description: Neural Machine Translation between Hindi and Garhwali (mT5-small v4)
---

# Kafal AI: Garhwali ↔ Hindi Neural Machine Translation (v4.0)

Online research demo for neural machine translation between **Hindi (`hi`)** and **Garhwali (`gbm`)**, both in Devanagari script.

Garhwali is a Central Pahari Indo-Aryan language spoken predominantly in the Garhwal region of Uttarakhand, India. It is a severely low-resource language in modern NLP pipelines.

### Model Details
* **Architecture:** Fine-tuned `google/mt5-small` (300M parameters)
* **Checkpoint:** `v4.0-production`
* **Curated Corpus:** 8,642 parallel pairs (archival texts, dictionaries, and native-speaker gold elicitation)
* **Performance:** BLEU 36.4 · chrF++ 83.9 · Hindi leakage 6.8%
