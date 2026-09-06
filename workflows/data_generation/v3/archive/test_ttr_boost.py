#!/usr/bin/env python3
import sys, re, json
from collections import Counter
sys.path.append("scripts")
from b33_c1 import DATA_C1
from b33_c2 import DATA_C2

# Let's inspect which words appear > 5 times in C1 and C2
all_gbm = [r[1] for r in DATA_C1] + [r[1] for r in DATA_C2]
words = []
for s in all_gbm:
    words.extend(re.findall(r'[\u0900-\u0963\u0966-\u096f\u0971-\u097f\w]+', s))

c = Counter(words)
print("Words appearing > 10 times:")
for w, cnt in c.most_common():
    if cnt > 10:
        print(f"  {w}: {cnt}")
