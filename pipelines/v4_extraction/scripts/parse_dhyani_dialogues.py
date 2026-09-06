#!/usr/bin/env python3
"""
Targeted parser for colloquial dialogue pairs in Dhyani pages (Pages 2, 3, 4).
Extracts English, Hindi, and Garhwali colloquial pairs.
"""

from bs4 import BeautifulSoup
import re
import json
import glob

def parse_dialogues():
    results = []
    seen = set()

    for html_file in sorted(glob.glob("v4_preparation/linguistic_source_books/dhyani_page_*.html")):
        with open(html_file, "r", encoding="utf-8") as f:
            soup = BeautifulSoup(f.read(), "html.parser")
        strings = list(soup.stripped_strings)

        i = 0
        while i < len(strings):
            s = strings[i]
            # Detect lesson header 'गढ़वळि कक्षा'
            if s == "गढ़वळि कक्षा" and i + 4 < len(strings):
                en_line = strings[i+1]
                hi_line = strings[i+2]
                gbm_line = strings[i+3]

                # Check if it fits the pattern: "word: sentence"
                if ":" in en_line and ":" in hi_line and ":" in gbm_line:
                    en_sent = en_line.split(":", 1)[1].strip()
                    hi_sent = hi_line.split(":", 1)[1].strip()
                    gbm_sent = gbm_line.split(":", 1)[1].strip()

                    # Clean bracketed annotations like [मीते नी पता]
                    clean_gbm = re.sub(r'\[.*?\]', '', gbm_sent).strip()
                    clean_hi = re.sub(r'\[.*?\]', '', hi_sent).strip()

                    key = (clean_hi, clean_gbm)
                    if key not in seen and len(clean_hi) > 2 and len(clean_gbm) > 2:
                        seen.add(key)
                        results.append({
                            "hindi": clean_hi,
                            "garhwali": clean_gbm,
                            "english": en_sent,
                            "source": "dhyani_colloquial_dialogues"
                        })
            i += 1

    out_file = "v4_preparation/linguistic_source_books/dhyani_colloquial_dialogues.jsonl"
    with open(out_file, "w", encoding="utf-8") as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"Extracted {len(results)} colloquial dialogue pairs!")
    print(f"Saved to: {out_file}")
    for r in results[:10]:
        print("  HI :", r["hindi"])
        print("  GBM:", r["garhwali"])
        print("  EN :", r["english"])
        print("-" * 40)

if __name__ == "__main__":
    parse_dialogues()
