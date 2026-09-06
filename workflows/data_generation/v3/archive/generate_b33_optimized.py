#!/usr/bin/env python3
"""
Optimized generator for B-33 C1 and C2.
2-sentence mini-narratives with pronoun coreference and conjunctive participles.
Targets: TTR >= 0.35, gender ratio 0.40 - 0.60, zero leakages.
"""
import json
import re
from pathlib import Path

# Let's inspect DATA_C1 from scripts/b33_c1.py and see how to tighten it
from scripts.b33_c1 import DATA_C1
from scripts.b33_c2 import DATA_C2

print(f"Loaded C1: {len(DATA_C1)}, C2: {len(DATA_C2)}")
