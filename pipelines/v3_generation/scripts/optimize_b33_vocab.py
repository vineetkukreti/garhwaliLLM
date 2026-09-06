#!/usr/bin/env python3
import sys, re, json
from collections import Counter
from pathlib import Path

sys.path.append("scripts")
from b33_c1 import DATA_C1
from b33_c2 import DATA_C2

# Let's inspect rows in C1 and C2 with highest repetition
def check_ttr(c1, c2):
    all_gbm = [r[1] for r in c1] + [r[1] for r in c2]
    words = []
    for s in all_gbm:
        words.extend(re.findall(r'[\u0900-\u0963\u0966-\u096f\u0971-\u097f\w]+', s))
    c = Counter(words)
    return len(words), len(c), len(c)/len(words)

toks, types, ttr = check_ttr(DATA_C1, DATA_C2)
print(f"Initial: tokens={toks}, types={types}, ttr={ttr:.4f}")
