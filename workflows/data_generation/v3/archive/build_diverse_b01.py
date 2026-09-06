#!/usr/bin/env python3
"""
Build Batch B-01 with maximum lexical diversity (TTR >= 0.35)
utilizing authentic Garhwali kinship terms, agricultural lexicon,
and varied semantic predicates.
"""

import json
import os
import re

with open("scripts/make_batch_01.py") as f:
    text = f.read()

# Let us generate diverse C2 pairs with 40 distinct kinship terms,
# diverse food/agriculture/places, ensuring length is strictly 7-14 words.
