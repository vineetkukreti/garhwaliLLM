#!/usr/bin/env python3
"""
Ingest, clean, and deduplicate 15,000 human-authored Garhwali sentences from PahariLI.
Saves to v4_preparation/linguistic_source_books/paharili_clean_garhwali_sentences.jsonl
"""

import json
import os
import re
import unicodedata

TRAIN_PATH = "v4_preparation/linguistic_source_books/PahariLI/data/train.txt"
TEST_PATH = "v4_preparation/linguistic_source_books/PahariLI/data/test.txt"
OUTPUT_PATH = "v4_preparation/linguistic_source_books/paharili_clean_garhwali_sentences.jsonl"

def clean_sentence(text: str) -> str:
    # NFC Unicode normalization
    text = unicodedata.normalize('NFC', text.strip())
    # Remove control characters
    text = re.sub(r'[\r\t\v\f]', ' ', text)
    # Collapse multiple spaces
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def main():
    seen = set()
    records = []
    
    for split_name, fpath in [("train", TRAIN_PATH), ("test", TEST_PATH)]:
        if not os.path.exists(fpath):
            print(f"Warning: {fpath} not found")
            continue
            
        with open(fpath, "r", encoding="utf-8") as f:
            for line_idx, line in enumerate(f):
                line = line.strip()
                if not line or "\t" not in line:
                    continue
                parts = line.split("\t")
                if len(parts) != 2:
                    continue
                sent, lang = parts[0], parts[1].strip()
                if lang != "gbm":
                    continue
                    
                cleaned = clean_sentence(sent)
                # Filter out too short (< 2 words) or purely punctuation lines
                words = cleaned.split()
                if len(words) < 2:
                    continue
                if not re.search(r'[\u0900-\u097F]', cleaned):
                    continue
                    
                if cleaned in seen:
                    continue
                seen.add(cleaned)
                
                records.append({
                    "id": f"PAHARI_LI_{len(records)+1:06d}",
                    "split_origin": split_name,
                    "garhwali_text": cleaned,
                    "word_count": len(words),
                    "char_count": len(cleaned),
                    "provenance": "rachanagusain/PahariLI_human_corpus"
                })
                
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out_f:
        for r in records:
            out_f.write(json.dumps(r, ensure_ascii=False) + "\n")
            
    print(f"Successfully processed PahariLI corpus!")
    print(f"Total clean, unique human Garhwali sentences: {len(records)}")
    print(f"Output saved to: {OUTPUT_PATH}")
    
    # Print length distribution
    short = sum(1 for r in records if r["word_count"] <= 5)
    med = sum(1 for r in records if 6 <= r["word_count"] <= 12)
    long_cnt = sum(1 for r in records if r["word_count"] >= 13)
    print(f"Length Breakdown:")
    print(f"  Short (<=5 words):   {short} ({short/len(records)*100:.1f}%)")
    print(f"  Med   (6-12 words):  {med} ({med/len(records)*100:.1f}%)")
    print(f"  Long  (>=13 words):  {long_cnt} ({long_cnt/len(records)*100:.1f}%)")

if __name__ == "__main__":
    main()
