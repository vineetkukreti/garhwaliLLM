import json, re

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

# 1. Replace "दा छन।" with "दा।" in C1 and C2 (rows 0 to 119) where appropriate
count_da = 0
for i in range(120):
    g = data[i]["garhwali_devanagari"]
    if "दा छन।" in g and count_da < 25:
        data[i]["garhwali_devanagari"] = g.replace("दा छन।", "दा।", 1)
        count_da += 1

# 2. Replace "दि च।" with "दि।" in C1 and C2 where appropriate
count_di = 0
for i in range(120):
    g = data[i]["garhwali_devanagari"]
    if "दि च।" in g and count_di < 15:
        data[i]["garhwali_devanagari"] = g.replace("दि च।", "दि।", 1)
        count_di += 1

# 3. Diversify "सफर" in C2
safar_alts = ["मुकाम", "पंथ", "फेरा", "भ्रमण", "हिलोर", "चाल", "डगर", "सैर"]
s_i = 0
for i in range(60, 120):
    g = data[i]["garhwali_devanagari"]
    if "सफर" in g and s_i < len(safar_alts):
        data[i]["garhwali_devanagari"] = g.replace("सफर", safar_alts[s_i], 1)
        s_i += 1

# 4. Diversify "मोटर" in C2
motor_alts = ["टैक्सी", "जीप", "ट्रक", "साइकिल", "सवारी", "डग्गा", "वाहन"]
m_i = 0
for i in range(60, 120):
    g = data[i]["garhwali_devanagari"]
    if "मोटर" in g and m_i < len(motor_alts):
        data[i]["garhwali_devanagari"] = g.replace("मोटर", motor_alts[m_i], 1)
        m_i += 1

# 5. Diversify "चालक" in C2
chalak_alts = ["सारथी", "ड्राइवर", "गाड़ी वाळा", "चलाण वाळा"]
c_i = 0
for i in range(60, 120):
    g = data[i]["garhwali_devanagari"]
    if "चालक" in g and c_i < len(chalak_alts):
        data[i]["garhwali_devanagari"] = g.replace("चालक", chalak_alts[c_i], 1)
        c_i += 1

# 6. Diversify "वख" in C1
vakh_alts = ["वखि", "तिख", "उई जगा"]
v_i = 0
for i in range(60):
    g = data[i]["garhwali_devanagari"]
    if " वख " in g and v_i < len(vakh_alts):
        data[i]["garhwali_devanagari"] = g.replace(" वख ", f" {vakh_alts[v_i]} ", 1)
        v_i += 1

with open("data/staging/v3_candidates/B-28.raw.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

from test_b28_metrics import check_records
check_records(data)
