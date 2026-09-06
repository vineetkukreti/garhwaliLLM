import json, re

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

_DEV_CHAR = r"[\u0900-\u0963\u0966-\u096f\u0971-\u097f\w]"
_L = rf"(?<!{_DEV_CHAR})"
_R = rf"(?!{_DEV_CHAR})"

# Trim 5 more tokens
trimmed = 0
for i in range(50, 120):
    g = data[i]["garhwali_devanagari"]
    tokens = re.findall(rf"{_DEV_CHAR}+", g)
    if len(tokens) >= 16 and trimmed < 5:
        pat = rf"{_L}भी{_R}\s*"
        if re.search(pat, g):
            g = re.sub(pat, "", g, count=1)
            trimmed += 1
            data[i]["garhwali_devanagari"] = re.sub(r"\s+", " ", g).strip()

print(f"Trimmed {trimmed} extra tokens")

with open("data/staging/v3_candidates/B-28.raw.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

