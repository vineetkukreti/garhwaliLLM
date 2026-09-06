#!/usr/bin/env python3
"""
Extract parallel Hindi-Garhwali sentences and vocabulary entries from Dhyani's quad-lingual corpus (Pages 1-4).
Saves to v4_preparation/linguistic_source_books/dhyani_gold_parallel_sentences.jsonl
"""

from bs4 import BeautifulSoup
import re
import json
import glob

def clean_txt(s):
    return re.sub(r'\s+', ' ', s).strip()

def process_file(html_path):
    with open(html_path, 'r', encoding='utf-8') as f:
        html = f.read()
    soup = BeautifulSoup(html, 'html.parser')
    strings = [clean_txt(s) for s in soup.stripped_strings if len(clean_txt(s)) > 0]
    
    extracted = []
    i = 0
    while i < len(strings):
        s = strings[i]
        # Look for bilingual blocks with English translation
        if re.search(r'^[A-Z][a-zA-Z\s,.\'\"0-9-?]+[.!?]$', s) and len(s.split()) >= 3:
            # We found an English sentence, let's look at the preceding 4-5 strings for Hindi and Garhwali
            window = strings[max(0, i-6):i]
            hi_cand = None
            gbm_cand = None
            for w in window:
                if any(tag in w for tag in ['Search this site', 'Skip to', 'बालकृष्ण', 'आखर', 'ENG']):
                    continue
                # Garhwali indicators
                if re.search(r'\b(नौना|यख|वख|कख|बटी|बटि|रैन्दी|रौंद|छै|छन|छौं|च|मिन|वैन|वेकु|ह्वै|गे|जाला)\b', w):
                    gbm_cand = w.replace('गढ़वाली-', '').replace('गढ़वाली', '').strip()
                elif re.search(r'[\u0900-\u097F]', w) and len(w.split()) >= 2:
                    if not re.search(r'^(हिंदी|कुमाउंनी|गढ़वाली|English|ENGLIS)', w):
                        hi_cand = w.replace('हिंदी -', '').replace('हिंदी', '').strip()
            
            if hi_cand and gbm_cand and hi_cand != gbm_cand:
                extracted.append({
                    "hindi": hi_cand,
                    "garhwali": gbm_cand,
                    "english": s,
                    "provenance": "balkrishna_dhyani_quadlingual_kosh"
                })
        i += 1
    return extracted

def main():
    all_pairs = []
    seen = set()
    
    # Process cached page 1
    p1_path = "/home/vineet/.gemini/antigravity-cli/brain/7775a0f7-4e60-4e8f-8e02-47423ad475c0/.system_generated/steps/2884/content.md"
    all_pairs.extend(process_file(p1_path))
    
    # Process pages 2, 3, 4
    for p in sorted(glob.glob("v4_preparation/linguistic_source_books/dhyani_page_*.html")):
        all_pairs.extend(process_file(p))
        
    unique_pairs = []
    for p in all_pairs:
        key = (p["hindi"], p["garhwali"])
        if key not in seen:
            seen.add(key)
            unique_pairs.append(p)
            
    out_path = "v4_preparation/linguistic_source_books/dhyani_gold_parallel_sentences.jsonl"
    with open(out_path, "w", encoding="utf-8") as f:
        for p in unique_pairs:
            f.write(json.dumps(p, ensure_ascii=False) + "\n")
            
    print(f"Extracted {len(unique_pairs)} unique gold parallel sentences from Dhyani site!")
    print(f"Saved to {out_path}")
    print("\nSamples:")
    for p in unique_pairs[:5]:
        print("  HI: ", p["hindi"])
        print("  GBM:", p["garhwali"])
        print("  EN: ", p["english"])
        print()

if __name__ == "__main__":
    main()
