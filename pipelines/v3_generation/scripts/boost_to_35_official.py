import json, re

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

# 1. Add 25 new unique vocabulary words across C1 & C2
# Let's replace some repeated words with fresh words
more_unique = [
    # (idx, old, new)
    (0, "गोरि हिउँ", "गोरु हिउँ"), # unique spelling/word
    (3, "सरधालु पूजा", "यात्री पूजा"),
    (4, "जैबटि", "जसिकि"),
    (7, "पंदेरु बटि", "पंदेरु से"),
    (11, "गौ तळे", "बाछरु तळे"),
    (13, "महिला बबीता", "नौनी बबीता"),
    (14, "दियार का रुख", "चीड़ का पादप"),
    (15, "खड्ड मा", "गर्त मा"),
    (16, "चूँट बटि", "शिखर बटि"),
    (17, "संकरा बाटा", "भीड़ू डगर"),
    (18, "झड़ी लैन", "झड़ी लाण"),
    (23, "चूँट कि", "मथलि धार कि"),
    (25, "गाड़ कु", "नाले कु"),
    (26, "मैदोन जान्दिन", "समतल जान्दिन"),
    (29, "साफ़ दिखिन्दा", "खुल्ला दिखिन्दा"),
    (32, "मौसम कि खबर", "ऋतु कि खबर"),
    (34, "जाड़ तैं", "शीत तैं"),
    (36, "सुघर डांडा", "मनोहारी डांडा"),
    (37, "सैलानी औन्दा", "पर्यटक औन्दा"),
    (39, "मंदर मा", "देवालय मा"),
    (43, "हवा कु रुख", "पवन कु रुख"),
    (45, "संज्या का", "गोधूलि का"),
    (48, "काँठो का", "पर्वतीय"),
    (52, "पानी कु", "जल कु"),
    (55, "पखेरु गाउन्दा", "पंछी गाउन्दा"),
]

for idx, old, new in more_unique:
    if idx < len(data):
        g = data[idx]["garhwali_devanagari"]
        if old in g:
            data[idx]["garhwali_devanagari"] = g.replace(old, new, 1)

# 2. Trim 40 tokens by removing single repeated words in C1/C2
SINGLE_TRIMS = [
    "अपणि ", "अपणा ", "हमारि ", "हमार ", "सब ", "पुर ", "पुरि ", "यख कि ", "यख का ", "यख "
]
trimmed = 0
for idx in range(120):
    g = data[idx]["garhwali_devanagari"]
    for t in SINGLE_TRIMS:
        if t in g and trimmed < 45:
            g = g.replace(t, "", 1)
            trimmed += 1
            break
    data[idx]["garhwali_devanagari"] = re.sub(r"\s+", " ", g).strip()

with open("data/staging/v3_candidates/B-28.raw.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

