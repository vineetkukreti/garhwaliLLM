#!/usr/bin/env python3
import sys
import re
import json

sys.path.append("scripts")
from b33_c1 import DATA_C1
from b33_c2 import DATA_C2

# Let's inspect the verbs in sentence 2 of C1 and C2
c1_pairs = []
for i, r in enumerate(DATA_C1):
    hi = r[0]
    gbm = r[1]
    hi_s = [s.strip() for s in hi.split('।') if s.strip()]
    gbm_s = [s.strip() for s in gbm.split('।') if s.strip()]
    c1_pairs.append((hi_s, gbm_s))

print(f"Total C1: {len(c1_pairs)}")
