import json

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

data[50]["garhwali_devanagari"] = data[50]["garhwali_devanagari"].replace("जमदि च,", "जमदि,")
data[52]["garhwali_devanagari"] = data[52]["garhwali_devanagari"].replace("बैठदा छन,", "बैठदा,")
data[53]["garhwali_devanagari"] = data[53]["garhwali_devanagari"].replace("जरूरी च।", "जरूरी।")
data[54]["garhwali_devanagari"] = data[54]["garhwali_devanagari"].replace("भलि तरै", "भलि")
data[4]["garhwali_devanagari"] = data[4]["garhwali_devanagari"].replace("मंड्रौन्दा रौन्दा छन।", "मंड्रौन्दा।")
data[16]["garhwali_devanagari"] = data[16]["garhwali_devanagari"].replace("इतगु मीठु", "मीठु")

with open("data/staging/v3_candidates/B-28.raw.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

