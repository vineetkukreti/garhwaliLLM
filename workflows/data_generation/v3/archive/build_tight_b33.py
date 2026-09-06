#!/usr/bin/env python3
"""
Systematic condenser for B-33 C1 & C2:
Merges sentence 2 and sentence 3 into a single compound sentence with conjunctive participle (-ik),
creating natural 2-sentence mini-narratives with explicit coreference.
"""
import sys
import re
import json
from pathlib import Path

sys.path.append("scripts")
from b33_c1 import DATA_C1
from b33_c2 import DATA_C2

def process_c1_rows():
    new_c1 = []
    for row in DATA_C1:
        hi, gbm, rom, pron, gloss, ents = row
        hi_s = [s.strip() for s in hi.split('।') if s.strip()]
        gbm_s = [s.strip() for s in gbm.split('।') if s.strip()]
        
        if len(hi_s) == 3 and len(gbm_s) == 3:
            # S1 stays as is
            # S2 and S3 merge
            # Let's inspect S2 and S3:
            # We can create: S1. S2_merged_with_S3.
            pass
    return None

print("Testing imports and ready to build.")
