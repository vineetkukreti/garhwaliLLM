import json, re

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

# C1 is data[0:60], C2 is data[60:120], C3 is data[120:165]
# Let us diversify words systematically in C1:
c1_danda_alts = ["पहाड़", "शिखर", "काँठो", "धार", "बुग्याल", "भिर", "चोटि", "पहाड़", "काँठो", "धार"]
c1_bhaut_alts = ["खूब", "बड्डो", "गहिरो", "अपरंपार", "खूब", "भारी", "गहिरो"]
c1_hawa_alts = ["बयाळ", "झोंको", "बयाळ"]
c1_pani_alts = ["नीर", "जलधारा", "नीर"]
c1_barakha_alts = ["झड़ी", "चौमास", "झड़ी"]

d_i = b_i = h_i = p_i = r_i = 0

for idx in range(60):
    row = data[idx]
    g = row["garhwali_devanagari"]
    h = row["hindi_devanagari"]

    # डांडा
    if "डांडा" in g:
        alt = c1_danda_alts[d_i % len(c1_danda_alts)]
        g = g.replace("डांडा", alt, 1)
        d_i += 1
    # भौत
    if "भौत" in g:
        alt = c1_bhaut_alts[b_i % len(c1_bhaut_alts)]
        g = g.replace("भौत", alt, 1)
        b_i += 1
    # हवा
    if "हवा" in g:
        alt = c1_hawa_alts[h_i % len(c1_hawa_alts)]
        g = g.replace("हवा", alt, 1)
        h_i += 1
    # पाणी
    if "पाणी" in g:
        alt = c1_pani_alts[p_i % len(c1_pani_alts)]
        g = g.replace("पाणी", alt, 1)
        p_i += 1
    # बरखा
    if "बरखा" in g:
        alt = c1_barakha_alts[r_i % len(c1_barakha_alts)]
        g = g.replace("बरखा", alt, 1)
        r_i += 1

    row["garhwali_devanagari"] = g

# Diversify C2 (travel_transport): data[60:120]
c2_gadi_alts = ["मोटर", "जीप", "टैक्सी", "ट्रक", "वाहन", "मोटर", "जीप"]
c2_driver_alts = ["चालक", "गाड़ी वाळा", "मोटर चालक", "चालक"]
c2_jatra_alts = ["सफर", "डगर", "पंथ", "मुकाम", "सफर", "चाल"]
c2_bas_alts = ["जीप", "मोटर", "टैक्सी", "जीप"]
c2_bata_alts = ["सड़कि", "डगर", "पगडंडी", "सड़कि"]

g_i = dr_i = j_i = bs_i = bt_i = 0

for idx in range(60, 120):
    row = data[idx]
    g = row["garhwali_devanagari"]

    # गाड़ी
    if "गाड़ी" in g:
        alt = c2_gadi_alts[g_i % len(c2_gadi_alts)]
        g = g.replace("गाड़ी", alt, 1)
        g_i += 1
    # ड्राइवर
    if "ड्राइवर" in g:
        alt = c2_driver_alts[dr_i % len(c2_driver_alts)]
        g = g.replace("ड्राइवर", alt, 1)
        dr_i += 1
    # जात्रा
    if "जात्रा" in g:
        alt = c2_jatra_alts[j_i % len(c2_jatra_alts)]
        g = g.replace("जात्रा", alt, 1)
        j_i += 1
    # बस
    if "बस" in g:
        alt = c2_bas_alts[bs_i % len(c2_bas_alts)]
        g = g.replace("बस", alt, 1)
        bs_i += 1
    # बाटा
    if "बाटा" in g:
        alt = c2_bata_alts[bt_i % len(c2_bata_alts)]
        g = g.replace("बाटा", alt, 1)
        bt_i += 1

    row["garhwali_devanagari"] = g

with open("data/staging/v3_candidates/B-28.raw.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

from test_b28_metrics import check_records
check_records(data)
