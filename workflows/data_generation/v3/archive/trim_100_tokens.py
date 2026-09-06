import json, re

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

PAD_TRIMS = [
    ("का कारण ", "कारण "),
    ("का वखत ", "वखत "),
    ("कि जात्रा ", "जात्रा "),
    ("कि सड़कि ", "सड़कि "),
    ("घौर का भीतर ", "घौर भीतर "),
    ("बाटा का उकाल ", "बाटा उकाल "),
    ("गौं का घौरूं ", "गौं घौरूं "),
    ("डांडा कि भिर ", "डांडा भिर "),
    ("सड़कि कि कनि ", "सड़कि कनि "),
    ("नदी कु नीर ", "नदी नीर "),
    ("गाड़ कु नीर ", "गाड़ नीर "),
    ("सारि कि मैड़ ", "सारि मैड़ "),
    ("फूलूं कि घाटी ", "फूलूं घाटी "),
]

for idx in range(120):
    row = data[idx]
    g = row["garhwali_devanagari"]
    for old, new in PAD_TRIMS:
        if old in g:
            g = g.replace(old, new, 1)
    row["garhwali_devanagari"] = re.sub(r"\s+", " ", g).strip()

with open("data/staging/v3_candidates/B-28.raw.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

from test_b28_metrics import check_records
check_records(data)
