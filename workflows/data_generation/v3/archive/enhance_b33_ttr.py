#!/usr/bin/env python3
"""
Enhance vocabulary and structures in DATA_C1 and DATA_C2 to achieve TTR >= 0.355
"""
import sys, re, json
from collections import Counter
from pathlib import Path

sys.path.append("scripts")
from b33_c1 import DATA_C1
from b33_c2 import DATA_C2

# Let's inspect some of the repetitive patterns in C1 and replace them with fresh ones
print("Inspecting C1 & C2 enhancements...")
