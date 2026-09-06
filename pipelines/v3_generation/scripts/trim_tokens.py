import json, re

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

GBM_TRIMS = [
    ("चलदि रौन्दि।", "चलदि च।"),
    ("मंड्रौन्दा रौन्दा छन।", "मंड्रौन्दा छन।"),
    ("रौन्दा रौन्दा छन।", "रौन्दा छन।"),
    ("करदा रौन्दा छन।", "करदा छन।"),
    ("लगातार ", ""),
    ("पुरि तरै ", ""),
    ("पुरै ", ""),
    ("हमेस ", ""),
    ("सदा ", ""),
    ("कभि नि ", "नि "),
    ("चारु तरफ ", ""),
    ("का मैना मा ", "मा "),
    ("का दिनूं मा ", "मा "),
    ("अपणि ", ""),
    ("अपणा ", ""),
    ("भौत ", ""),
    ("खूब ", ""),
    ("बड्डि ", ""),
    ("बड्डो ", ""),
]

for idx in range(120): # Only C1 and C2
    row = data[idx]
    g = row["garhwali_devanagari"]
    for old, new in GBM_TRIMS:
        if old in g:
            g = g.replace(old, new, 1)
    g = re.sub(r"\s+", " ", g).strip()
    row["garhwali_devanagari"] = g

with open("data/staging/v3_candidates/B-28.raw.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

from test_b28_metrics import check_records
check_records(data)
