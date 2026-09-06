#!/usr/bin/env python3
"""
Extract structured vocabulary pairs from Scribd Part 03 (Grains) and Part 04 (Time/Calendar).
Saves to v4_preparation/linguistic_source_books/scribd_topical_vocab.jsonl
"""

import json

TOPICAL_VOCAB = [
    # Grains & Produce (भाग-03)
    {"hindi": "अनाज", "garhwali": "अन्न / नाज", "domain": "agriculture_grains"},
    {"hindi": "गेहूं", "garhwali": "ग्वौं / ग्वूं", "domain": "agriculture_grains"},
    {"hindi": "धान", "garhwali": "नाज / साट्ठि", "domain": "agriculture_grains"},
    {"hindi": "चावल", "garhwali": "चौंल", "domain": "agriculture_grains"},
    {"hindi": "कोदो", "garhwali": "कोदु / मंडुवा", "domain": "agriculture_grains"},
    {"hindi": "उड़द", "garhwali": "कालि दाल / उड़द", "domain": "agriculture_grains"},
    {"hindi": "गन्ना", "garhwali": "गन्ना / रिखु", "domain": "agriculture_grains"},
    {"hindi": "सोयाबीन", "garhwali": "सफेद भट", "domain": "agriculture_grains"},
    {"hindi": "मक्का", "garhwali": "मुंगरि", "domain": "agriculture_grains"},
    {"hindi": "आटा", "garhwali": "आटु / पिस्वान", "domain": "agriculture_grains"},
    {"hindi": "भांग", "garhwali": "भांग्लु", "domain": "agriculture_grains"},
    {"hindi": "राजमा", "garhwali": "छेमि", "domain": "agriculture_grains"},
    {"hindi": "कुट्टू", "garhwali": "उगव / ओगल", "domain": "agriculture_grains"},
    {"hindi": "लोबिया", "garhwali": "सुंठा", "domain": "agriculture_grains"},
    
    # Months & Calendar (भाग-04)
    {"hindi": "महीना", "garhwali": "मैण / मास", "domain": "calendar_time"},
    {"hindi": "सप्ताह", "garhwali": "हफ्ता / सप्ता", "domain": "calendar_time"},
    {"hindi": "दिन", "garhwali": "घटि / दिन", "domain": "calendar_time"},
    {"hindi": "चैत्र", "garhwali": "चैत", "domain": "calendar_time"},
    {"hindi": "वैशाख", "garhwali": "बैशाख", "domain": "calendar_time"},
    {"hindi": "ज्येष्ठ", "garhwali": "जेट", "domain": "calendar_time"},
    {"hindi": "आषाढ़", "garhwali": "असाड़", "domain": "calendar_time"},
    {"hindi": "सावन", "garhwali": "सौण", "domain": "calendar_time"},
    {"hindi": "भाद्रपद", "garhwali": "भादौ", "domain": "calendar_time"},
    {"hindi": "आश्विन", "garhwali": "असूज", "domain": "calendar_time"},
    {"hindi": "कार्तिक", "garhwali": "कार्तेक", "domain": "calendar_time"},
    {"hindi": "मार्गशीर्ष", "garhwali": "मंगसीर / मंगशीर", "domain": "calendar_time"},
    {"hindi": "पौष", "garhwali": "पूस", "domain": "calendar_time"},
    {"hindi": "माघ", "garhwali": "मौ", "domain": "calendar_time"},
    {"hindi": "फाल्गुन", "garhwali": "फागुण", "domain": "calendar_time"},
    
    # Days of the Week
    {"hindi": "सोमवार", "garhwali": "सोम्बार", "domain": "calendar_weekdays"},
    {"hindi": "मंगलवार", "garhwali": "मंगलबार", "domain": "calendar_weekdays"},
    {"hindi": "बुधवार", "garhwali": "बुधबार", "domain": "calendar_weekdays"},
    {"hindi": "बृहस्पतिवार", "garhwali": "बिप्यार", "domain": "calendar_weekdays"},
    {"hindi": "शुक्रवार", "garhwali": "शुक्वार", "domain": "calendar_weekdays"},
    {"hindi": "शनिवार", "garhwali": "छं चर / शनिचर", "domain": "calendar_weekdays"},
    {"hindi": "रविवार", "garhwali": "एत्वार", "domain": "calendar_weekdays"},
    {"hindi": "कल (बीता)", "garhwali": "ब्याळ", "domain": "calendar_time"},
    {"hindi": "कल (आने वाला)", "garhwali": "भोल", "domain": "calendar_time"},
    {"hindi": "आज", "garhwali": "आजि", "domain": "calendar_time"},
    {"hindi": "परसों", "garhwali": "पर्सों", "domain": "calendar_time"},
    {"hindi": "नरसों", "garhwali": "नर्सों", "domain": "calendar_time"}
]

out_path = "v4_preparation/linguistic_source_books/scribd_topical_vocab.jsonl"
with open(out_path, "w", encoding="utf-8") as f:
    for item in TOPICAL_VOCAB:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")

print(f"Wrote {len(TOPICAL_VOCAB)} topical vocabulary items to {out_path}")
