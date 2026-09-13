"""Kafal AI: Garhwali ↔ Hindi Neural Machine Translation Demo.

Hosted on Hugging Face Spaces using Gradio and mT5-small (v4 Production).
"""

import os
import re
import time
import unicodedata
import torch
import gradio as gr
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
LOCAL_CHECKPOINT = PROJECT_ROOT / "artifacts" / "outputs" / "mt5-small-v4-production" / "best"
MODEL_REPO = "vineetkukreti/garhwali-hindi-mt-v4"
TOKEN = os.environ.get("HF_TOKEN")

model_source = str(LOCAL_CHECKPOINT) if (LOCAL_CHECKPOINT / "config.json").exists() else MODEL_REPO
print(f"[Init] Loading tokenizer and model from: {model_source}...")
device = "cuda" if torch.cuda.is_available() else "cpu"

tokenizer = AutoTokenizer.from_pretrained(model_source, token=TOKEN)
model = AutoModelForSeq2SeqLM.from_pretrained(model_source, token=TOKEN)
model.to(device).eval()
print(f"[Init] Model loaded successfully on {device}.")

_SPACE_RE = re.compile(r"[ \t\f\v]+")
_HINDI_LEAKAGE_TOKENS = {"है", "हैं", "था", "थी", "थे", "रहा है", "रही है", "रहे हैं", "नहीं"}

def normalize_input(text: str) -> str:
    if not text:
        return ""
    val = unicodedata.normalize("NFC", text)
    val = _SPACE_RE.sub(" ", val).strip()
    return val

def check_leakage_note(target_text: str, target_lang: str) -> str:
    if target_lang != "gbm":
        return "N/A (Target is Hindi)"
    
    words = set(target_text.split())
    leaked = words.intersection(_HINDI_LEAKAGE_TOKENS)
    if leaked:
        return f"⚠️ Potential Hindi leakage detected: {', '.join(leaked)}"
    return "✅ Passed linguistic check (Garhwali morphology active)"

def translate_text(
    input_text: str,
    direction: str,
    num_beams: int = 4,
    repetition_penalty: float = 1.3,
):
    clean_text = normalize_input(input_text)
    if not clean_text:
        return "", "0 ms", "Please enter text to translate."

    if "Hindi to Garhwali" in direction:
        source_lang, target_lang = "hi", "gbm"
        prefix = "translate Hindi to Garhwali: "
    else:
        source_lang, target_lang = "gbm", "hi"
        prefix = "translate Garhwali to Hindi: "

    prompt = prefix + clean_text
    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=256,
    ).to(device)

    start_time = time.perf_counter()
    with torch.inference_mode():
        output = model.generate(
            **inputs,
            max_new_tokens=256,
            num_beams=int(num_beams),
            no_repeat_ngram_size=3,
            repetition_penalty=float(repetition_penalty),
            early_stopping=True,
        )
    elapsed_ms = (time.perf_counter() - start_time) * 1000

    translation = tokenizer.decode(output[0], skip_special_tokens=True).strip()
    quality_note = check_leakage_note(translation, target_lang)

    return translation, f"{elapsed_ms:.1f} ms", quality_note

# Pre-set examples for the audience to test immediately
EXAMPLES = [
    ["किताब मेज़ पर रखी है।", "Hindi to Garhwali (हिन्दी ➔ गढ़वाली)", 4, 1.3],
    ["वह रोज़ स्कूल जाता है।", "Hindi to Garhwali (हिन्दी ➔ गढ़वाली)", 4, 1.3],
    ["वहाँ मत जाओ।", "Hindi to Garhwali (हिन्दी ➔ गढ़वाली)", 4, 1.3],
    ["मैंने खाना खा लिया है।", "Hindi to Garhwali (हिन्दी ➔ गढ़वाली)", 4, 1.3],
    ["आप कैसे हैं?", "Hindi to Garhwali (हिन्दी ➔ गढ़वाली)", 4, 1.3],
    ["किताब मेज पर धर्युं च।", "Garhwali to Hindi (गढ़वाली ➔ हिन्दी)", 4, 1.3],
    ["बख नी जावा।", "Garhwali to Hindi (गढ़वाली ➔ हिन्दी)", 4, 1.3],
]

CUSTOM_CSS = """
.gradio-container {
    max-width: 960px !important;
    margin: auto !important;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
}
.header-box {
    text-align: center;
    padding: 24px 10px 10px;
}
.badge {
    display: inline-block;
    padding: 4px 10px;
    font-size: 12px;
    font-weight: 600;
    border-radius: 9999px;
    background: #eef2ff;
    color: #4338ca;
    margin-bottom: 8px;
}
"""

with gr.Blocks(css=CUSTOM_CSS, title="Kafal AI — Garhwali Neural MT") as demo:
    with gr.Column(elem_classes=["header-box"]):
        gr.HTML("""
            <div>
                <span class="badge">Kafal AI · Model v4.0 Production</span>
                <h1 style="font-size: 28px; margin: 4px 0 8px;">🏔️ Garhwali ↔ Hindi Neural Machine Translation</h1>
                <p style="color: #64748b; font-size: 15px; max-width: 680px; margin: 0 auto;">
                    Neural translation between <b>Hindi</b> and <b>Garhwali (गढ़वाली)</b>, Central Pahari language of Uttarakhand.
                    Trained on 8,642 curated pairs across archival literature, lexicons, and native gold review.
                </p>
            </div>
        """)

    with gr.Row():
        with gr.Column(scale=1):
            direction = gr.Radio(
                choices=[
                    "Hindi to Garhwali (हिन्दी ➔ गढ़वाली)",
                    "Garhwali to Hindi (गढ़वाली ➔ हिन्दी)",
                ],
                value="Hindi to Garhwali (हिन्दी ➔ गढ़वाली)",
                label="Translation Direction",
            )
            input_text = gr.Textbox(
                label="Input Sentence (Devanagari)",
                placeholder="यहाँ वाक्य दर्ज करें (उदा. किताब मेज़ पर रखी है)...",
                lines=3,
            )
            translate_btn = gr.Button("Translate (अनुवाद करें)", variant="primary")

            with gr.Accordion("Advanced Decoding Parameters", open=False):
                num_beams = gr.Slider(
                    minimum=1,
                    maximum=8,
                    value=4,
                    step=1,
                    label="Beam Width (num_beams)",
                )
                repetition_penalty = gr.Slider(
                    minimum=1.0,
                    maximum=2.0,
                    value=1.3,
                    step=0.1,
                    label="Repetition Penalty",
                )

        with gr.Column(scale=1):
            output_text = gr.Textbox(
                label="Translation Output (अनुवादित वाक्य)",
                lines=3,
                interactive=False,
            )
            with gr.Row():
                latency_box = gr.Textbox(
                    label="Inference Latency",
                    interactive=False,
                    scale=1,
                )
                quality_box = gr.Textbox(
                    label="Linguistic Quality Note",
                    interactive=False,
                    scale=2,
                )

    translate_btn.click(
        fn=translate_text,
        inputs=[input_text, direction, num_beams, repetition_penalty],
        outputs=[output_text, latency_box, quality_box],
    )

    gr.Examples(
        examples=EXAMPLES,
        inputs=[input_text, direction, num_beams, repetition_penalty],
        outputs=[output_text, latency_box, quality_box],
        fn=translate_text,
        cache_examples=False,
    )

    with gr.Accordion("About Model v4 & Benchmark Performance", open=False):
        gr.Markdown("""
        ### Benchmarks & Architecture
        * **Base Architecture:** `google/mt5-small` (300M parameters seq2seq)
        * **Curated Corpus Size:** 8,642 parallel sentences (Govind Chatak, Grierson LSI, Benjwal/Dhyani lexicons, University archival records, Native Gold review)
        * **Evaluation Scores:**
          * **BLEU:** `36.4`
          * **chrF++:** `83.9`
          * **Hindi Leakage Rate:** `6.8%` (down from 38.5% in v1 baseline)
          * **Edge-case Diagnostic Suite:** 80% pass rate across 60 hand-crafted linguistic tests
        * **Research Affiliation:** Kafal AI Platform · Developed by Vineet Kukreti
        """)

if __name__ == "__main__":
    demo.launch(share=True, server_name="0.0.0.0", server_port=7860)
