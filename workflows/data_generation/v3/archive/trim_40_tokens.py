import json, re

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

# In C1 & C2 (rows 0 to 119), let's trim exactly 1 word from sentences with >= 16 tokens
words_trimmed = 0
candidates = ["अपणि", "अपणा", "हमारि", "हमार", "भौत", "खूब", "पुरि", "पुरो", "भी", "सदा", "हमेस"]

for i in range(120):
    tokens = data[i]["garhwali_devanagari"].split()
    if len(tokens) >= 16 and words_trimmed < 45:
        # try to remove one candidate word
        for c in candidates:
            pattern = rf"\b{c}\b"
            if re.search(pattern, data[i]["garhwali_devanagari"]):
                data[i]["garhwali_devanagari"] = re.sub(pattern, "", data[i]["garhwali_devanagari"], count=1)
                data[i]["garhwali_devanagari"] = re.sub(r"\s+", " ", data[i]["garhwali_devanagari"]).strip()
                words_trimmed += 1
                break

print(f"Trimmed {words_trimmed} tokens from C1+C2")

with open("data/staging/v3_candidates/B-28.raw.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

