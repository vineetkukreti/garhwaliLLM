#!/usr/bin/env python3
import sys
import re
import json

sys.path.append("scripts")
from b33_c1 import DATA_C1
from b33_c2 import DATA_C2

# Let's inspect each row of C1
print("Inspecting C1 s2 and s3:")
merged_c1 = []
for i in range(10):
    hi, gbm, rom, pron, gloss, ents = DATA_C1[i]
    hi_s = [s.strip() for s in hi.split('।') if s.strip()]
    gbm_s = [s.strip() for s in gbm.split('।') if s.strip()]
    print(f"Row {i}:")
    print(f"  HI:  {hi_s[1]}  -->  {hi_s[2]}")
    print(f"  GBM: {gbm_s[1]}  -->  {gbm_s[2]}")
