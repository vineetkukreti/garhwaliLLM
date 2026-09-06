import json

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

# Row 131: restore दिदी and बौड़िन
data[131]["hindi_devanagari"] = "दीदी कल घर वापस लौटीं।"
data[131]["garhwali_devanagari"] = "दिदी ब्याली घौर बौड़िन।"
data[131]["garhwali_roman"] = "didī byālī ghaur bauṛin."
data[131]["pronunciation"] = "di-di bya-li ghaur bau-din"
data[131]["gloss"] = "दिदी=दीदी | ब्याली=कल | घौर=घर | बौड़िन=लौटीं"

with open("data/staging/v3_candidates/B-28.raw.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

