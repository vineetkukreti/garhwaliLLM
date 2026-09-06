#!/usr/bin/env python3
import json
import re

with open("scripts/make_b33_c2.py", "r", encoding="utf-8") as f:
    code = f.read()

loc = {}
exec(code[:code.find("assert len(DATA_C2)")], {}, loc)
data = loc["DATA_C2"]

def make_clean_pron(roman: str) -> str:
    # simple syllable-ish transcription
    text = roman.lower()
    text = text.replace("ṃ", "n").replace("m̐", "n")
    text = text.replace("ī", "i").replace("ū", "u").replace("ā", "a")
    text = text.replace("ṛ", "d").replace("ḷ", "l").replace("ś", "sh").replace("ṣ", "sh")
    text = text.replace("ṭh", "th").replace("ḍh", "dh").replace("ṭ", "t").replace("ḍ", "d")
    text = text.replace("ñ", "n").replace("ṇ", "n")
    # replace spaces with hyphens within words or keep words
    words = text.split()
    pron_words = []
    for w in words:
        if w.endswith("."):
            w_core = w[:-1]
            pron_words.append(w_core + ".")
        else:
            pron_words.append(w)
    return " ".join(pron_words)

fixed_data = []
for i, r in enumerate(data):
    hi = r[0]
    gbm = r[1]
    roman = r[2]
    
    if len(r) == 6:
        pron = r[3]
        gloss = r[4]
        entities = r[5]
    else:
        # len is 5: r[3] is pron + snippet, r[4] is entities
        raw_pron = r[3]
        entities = r[4]
        # if '=' in raw_pron, clean it up
        if '=' in raw_pron:
            # extract pron portion before the last dot/gloss
            idx_eq = raw_pron.rfind('=')
            idx_dot = raw_pron.rfind('.', 0, idx_eq)
            if idx_dot != -1:
                pron = raw_pron[:idx_dot].strip() + "."
            else:
                pron = raw_pron[:raw_pron.rfind(' ')].strip()
            gloss_snippet = raw_pron[idx_dot+1:].strip() if idx_dot != -1 else raw_pron
        else:
            pron = raw_pron
            gloss_snippet = ""
            
        if not pron:
            pron = make_clean_pron(roman)
            
        # create a clear gloss aligned across sentences
        hi_sents = [s.strip() for s in hi.split('।') if s.strip()]
        gbm_sents = [s.strip() for s in gbm.split('।') if s.strip()]
        gloss_parts = []
        for g_s, h_s in zip(gbm_sents, hi_sents):
            gloss_parts.append(f"{g_s}={h_s}")
        gloss = " | ".join(gloss_parts)
    
    fixed_data.append((hi, gbm, roman, pron, gloss, entities))

assert len(fixed_data) == 80
for i, r in enumerate(fixed_data):
    assert len(r) == 6, f"Row {i} len {len(r)}"

print("All 80 rows in fixed_data are 6-tuples!")

# Write scripts/b33_c2.py
with open("scripts/b33_c2.py", "w", encoding="utf-8") as f:
    f.write("# 80 pairs for C-DISCOURSE-MULTI-SENTENCE-02\n")
    f.write("# domain: agriculture_livestock, register: casual_peer, length: discourse_multi\n\n")
    f.write("DATA_C2 = [\n")
    for row in fixed_data:
        f.write("    (\n")
        f.write(f'        "{row[0]}",\n')
        f.write(f'        "{row[1]}",\n')
        f.write(f'        "{row[2]}",\n')
        f.write(f'        "{row[3]}",\n')
        f.write(f'        "{row[4]}",\n')
        f.write(f'        {json.dumps(row[5], ensure_ascii=False).replace(": true", ": True").replace(": false", ": False")}\n')
        f.write("    ),\n")
    f.write("]\n")
print("Wrote scripts/b33_c2.py successfully.")
