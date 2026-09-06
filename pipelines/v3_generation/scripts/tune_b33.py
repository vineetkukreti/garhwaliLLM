#!/usr/bin/env python3
"""
Analyze and optimize vocabulary diversity in B-33 C1 and C2.
"""
import sys, re, json
from collections import Counter
from pathlib import Path

sys.path.append("scripts")
from b33_c1 import DATA_C1
from b33_c2 import DATA_C2

# Let's count current tokens and types across C1 and C2
all_gbm = [r[1] for r in DATA_C1] + [r[1] for r in DATA_C2]
words = []
for s in all_gbm:
    words.extend(re.findall(r'[\u0900-\u0963\u0966-\u096f\u0971-\u097f\w]+', s))

c = Counter(words)
print(f"Current B-33 -> Tokens: {len(words)}, Types: {len(c)}, TTR: {len(c)/len(words):.4f}")
print("Target is TTR >= 0.3500.")
needed_types = int(len(words) * 0.352) - len(c)
print(f"Types needed at current token count: +{needed_types}")
