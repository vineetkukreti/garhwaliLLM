#!/usr/bin/env python3
import sys
import re
import json

sys.path.append("scripts")
from b33_c1 import DATA_C1
from b33_c2 import DATA_C2

# Let's inspect how many total words would result if we drop sentence 3 or merge
words = []
for r in DATA_C1:
    hi_s = [s.strip() for s in r[0].split('।') if s.strip()]
    gbm_s = [s.strip() for s in r[1].split('।') if s.strip()]
    # s1 + s2
    w1 = re.findall(r'[\u0900-\u0963\u0966-\u096f\u0971-\u097f\w]+', gbm_s[0])
    w2 = re.findall(r'[\u0900-\u0963\u0966-\u096f\u0971-\u097f\w]+', gbm_s[1])
    words.extend(w1 + w2)

for r in DATA_C2:
    hi_s = [s.strip() for s in r[0].split('।') if s.strip()]
    gbm_s = [s.strip() for s in r[1].split('।') if s.strip()]
    w1 = re.findall(r'[\u0900-\u0963\u0966-\u096f\u0971-\u097f\w]+', gbm_s[0])
    w2 = re.findall(r'[\u0900-\u0963\u0966-\u096f\u0971-\u097f\w]+', gbm_s[1])
    words.extend(w1 + w2)

types = set(words)
print(f"2 sentences only -> Total tokens: {len(words)}, Types: {len(types)}, TTR: {len(types)/len(words):.4f}")
