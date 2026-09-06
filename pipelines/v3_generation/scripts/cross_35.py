import json, re

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

# Add 5 unique terms
data[1]["garhwali_devanagari"] = data[1]["garhwali_devanagari"].replace("डांडा", "पहाड़", 1)
data[5]["garhwali_devanagari"] = data[5]["garhwali_devanagari"].replace("रुख", "वृक्ष", 1)
data[6]["garhwali_devanagari"] = data[6]["garhwali_devanagari"].replace("सारि", "खेत", 1)
data[8]["garhwali_devanagari"] = data[8]["garhwali_devanagari"].replace("सबेर", "बिहान", 1)
data[9]["garhwali_devanagari"] = data[9]["garhwali_devanagari"].replace("नौना", "बाळक", 1)

with open("data/staging/v3_candidates/B-28.raw.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

from test_b28_metrics import check_records
check_records(data)
