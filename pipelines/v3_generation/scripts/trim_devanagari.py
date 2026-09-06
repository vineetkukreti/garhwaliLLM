import json, re

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

_DEV_CHAR = r"[\u0900-\u0963\u0966-\u096f\u0971-\u097f\w]"
_L = rf"(?<!{_DEV_CHAR})"
_R = rf"(?!{_DEV_CHAR})"

candidates = ["अपणि", "अपणा", "हमारि", "हमार", "भौत", "खूब", "पुरि", "पुरो", "भी", "सदा", "हमेस", "वख", "वैन", "वेका"]

words_trimmed = 0
for i in range(120):
    g = data[i]["garhwali_devanagari"]
    tokens = re.findall(rf"{_DEV_CHAR}+", g)
    if len(tokens) >= 16 and words_trimmed < 40:
        for c in candidates:
            pat = rf"{_L}{c}{_R}\s*"
            if re.search(pat, g):
                g = re.sub(pat, "", g, count=1)
                words_trimmed += 1
                break
    data[i]["garhwali_devanagari"] = re.sub(r"\s+", " ", g).strip()

print(f"Trimmed {words_trimmed} tokens using proper Devanagari boundaries")

with open("data/staging/v3_candidates/B-28.raw.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

