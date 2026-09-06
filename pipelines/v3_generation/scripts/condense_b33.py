#!/usr/bin/env python3
import sys
import re
import json

sys.path.append("scripts")
from b33_c1 import DATA_C1
from b33_c2 import DATA_C2

def condense_pair(hi: str, gbm: str, rom: str, pron: str, gloss: str, ents: list):
    hi_sents = [s.strip() for s in hi.split('।') if s.strip()]
    gbm_sents = [s.strip() for s in gbm.split('।') if s.strip()]
    
    if len(hi_sents) == 3 and len(gbm_sents) == 3:
        # e.g. s1, s2, s3 -> s1. s2 + s3
        # In Garhwali, replace verb in s2 with -ik / -क
        # But to be safe and linguistically accurate, let's look at patterns
        pass
    return None

print("Checking lengths of current sentences:")
c1_hi_lens = [len(r[0].split('।')) - 1 for r in DATA_C1]
c2_hi_lens = [len(r[0].split('।')) - 1 for r in DATA_C2]
print(f"C1 sentence counts per narrative: {set(c1_hi_lens)}")
print(f"C2 sentence counts per narrative: {set(c2_hi_lens)}")
