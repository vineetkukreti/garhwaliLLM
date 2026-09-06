#!/usr/bin/env python3
import sys, re, json
from collections import Counter
from pathlib import Path

sys.path.append("scripts")
from b33_c1 import DATA_C1
from b33_c2 import DATA_C2

print(f"C1 count: {len(DATA_C1)}, C2 count: {len(DATA_C2)}")
