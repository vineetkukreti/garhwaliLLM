import json, re

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

# Selective trims in C1 and C2 (indices 0 to 119)
TRIMS = [
    (" अपणि ", " "),
    (" अपणा ", " "),
    (" पुरि तरै ", " "),
    (" पुरै ", " "),
    (" चारु तरफ ", " "),
    (" लगातार ", " "),
    (" भौत ", " "),
    (" खूब ", " "),
    (" कभि नि ", " नि "),
    (" मनौन्दा छन।", " मनौन्दा।"),
    (" रौन्दा छन।", " रौन्दा।"),
    (" खिलदा छन।", " खिलदा।"),
    (" चलदा छन।", " चलदा।"),
    (" सींचदा छन।", " सींचदा।"),
    (" घेरदा छन।", " घेरदा।"),
    (" बचौन्दा छन।", " बचौन्दा।"),
]

for idx in range(120):
    row = data[idx]
    g = " " + row["garhwali_devanagari"] + " "
    for old, new in TRIMS:
        if old in g:
            g = g.replace(old, new, 1)
    row["garhwali_devanagari"] = re.sub(r"\s+", " ", g).strip()

with open("data/staging/v3_candidates/B-28.raw.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

from test_b28_metrics import check_records
check_records(data)
