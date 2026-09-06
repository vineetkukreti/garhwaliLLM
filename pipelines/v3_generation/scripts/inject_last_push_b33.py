#!/usr/bin/env python3
import sys, re, json
from pathlib import Path

sys.path.append("scripts")
from b33_c1 import DATA_C1
from b33_c2 import DATA_C2

c1_last = {
    15: (
        "दादी ने फुलवारी में चमेली की बेल लगाई। उसने सुराही से जल सींचकर नए फूल खिलाए।",
        "दादी न फुलवारी मा चमेळी कि बेळ लगै। वैन सुराही बटि पाणी सिंचिक नया फूल ख्वालीन।",
        "dādī na phulavārī mā chameḷī ki beḷ lagai. vain surāhī baṭi pāṇī siṃchik nayā phūl khwālīn.",
        "da-di na fhu-la-va-ri ma cha-me-li bel la-gai. su-ra-hi pa-ni sin-chik fhul khwa-lin=फूल खिलाए",
        "दादी न=दादी ने | फुलवारी मा=फुलवारी में | चमेळी कि बेळ=चमेली की बेल | सुराही बटि=सुराही से | फूल ख्वालीन=फूल खिलाए",
        []
    ),
    25: (
        "काकी ने छत पर मड़ुवे के पापड़ सुखाए। उसने लंगूरों को गुलेल से भगाकर टोकरी समेटी।",
        "काकी न छात पर कोदा का पापड़ सुकैन। वैन लंगूरों तैं गुलेळ सेती भिजैक डळिया बटोरी।",
        "kākī na chhāt par kodā kā pāpaṛ sukain. vain laṃgūroṃ taiṃ guleḷ setī bhijaik ḍaḷiyā baṭorī.",
        "ka-ki na pa-pad su-kain. lan-gu-ron tain gu-lel bhi-jaik ba-to-ri=समेटी",
        "काकी न=चाची ने | पापड़ सुकैन=पापड़ सुखाए | लंगूरों तैं=लंगूरों को | गुलेळ सेती=गुलेल से | डळिया बटोरी=टोकरी समेटी",
        []
    ),
    28: (
        "दादी ने पुराने संदूक से रेशमी दोशाला निकाला। उसने धूप दिखाकर पेटी में सजाया।",
        "दादी न पुराणा संदूक बटि रेसमी दुशाळा निकाळि। वैन घाम दिखैक पेटी मा सजै।",
        "dādī na purāṇā saṃdūk baṭi resamī duśāḷā nikāḷi. vain ghām dikhaik peṭī mā sajai.",
        "da-di na res-mi du-sha-la ni-ka-li. gham di-khaik pe-ti ma sa-jai=सजाया",
        "दादी न=दादी ने | रेसमी दुशाळा=रेशमी दोशाला | घाम दिखैक=धूप दिखाकर | पेटी मा सजै=पेटी में सजाया",
        []
    ),
    32: (
        "नाति ने बस्ते से स्लेट और खड़िया निकाली। उसने सुंदर पहिया उकेरकर दादी को दिखाया।",
        "नाति न थैला बटि पट्टी अर खड़िया निकाळि। वैन बांकु चक्र कोरैक दादी तैं दिखै।",
        "nāti na thailā baṭi paṭṭī ar khaṛiyā nikāḷi. vain bāṃku chakra koraik dādī taiṃ dikhai.",
        "na-ti na pat-ti ar kha-di-ya ni-ka-li. chak-ra ko-raik di-khai=दिखाया",
        "नाति न=नाती ने | पट्टी अर खड़िया=स्लेट और खड़िया | चक्र कोरैक=पहिया उकेरकर | दिखै=दिखाया",
        []
    ),
    34: (
        "औरत ने बछड़े को मक्के का दलिया खिलाया। उसने पूंछ सहलाकर बगीचे का रुख किया।",
        "महिला न बाछा तैं मुंगरी कु दळिया ख्वालै। वैन पूछड़ी पुचकारिक बगैचा कु रुख करि।",
        "mahilā na bāchhā taiṃ muṃgarī ku daḷiyā khwālai. vain pūchhṛī puchakārik bagaichā ku rukh kari.",
        "ma-hi-la na da-li-ya khwa-lai. puchh-di pu-chka-rik rukh ka-ri=रुख किया",
        "महिला न=औरत ने | दळिया ख्वालै=दलिया खिलाया | पूछड़ी पुचकारिक=पूंछ सहलाकर | रुख करि=रुख किया",
        []
    ),
}

c2_last = {
    69: (
        "भै ने भैंस के सींगों पर सिंदूर लगाया। उसने गले में घुंघरू बांधकर चरने भेजा।",
        "भै न भैंसी का सींगों पर सिंदूर लगै। वैन गळा मा घुंघरू बाँधिक चरौण भेजिन।",
        "bhai na bhaiṃsī kā sīṃgoṃ par siṃdūr lagai. vain gaḷā mā ghuṃgharū bāṃdhik charauṇ bhejin.",
        "bhai na sin-dur la-gai. ghun-gh-ru ban-dhik cha-raun bhe-jin=चरने भेजा",
        "भै न=भाई ने | भैंसी का सींगों पर=भैंस के सींगों पर | सिंदूर लगै=सिंदूर लगाया | घुंघरू बाँधिक=घुंघरू बांधकर | चरौण भेजिन=चरने भेजा",
        []
    ),
    63: (
        "महिला ने मिट्टी की सुराही धोई। उसने ताजा धारोष्ण दूध छानकर बच्चों को पिलाया।",
        "महिला न माटि कि सुराही धोइ। वैन तजो धारोष्ण दूध छानिक नौनि-नौनों तैं प्याई।",
        "mahilā na māṭi ki surāhī dhoi. vain tajo dhāroṣṇa dūdh chhānik nauni-naunoṃ taiṃ pyāī.",
        "ma-hi-la na su-ra-hi dho-i. dha-rosh-na dudh chha-nik pya-i=पिलाया",
        "महिला न=औरत ने | सुराही धोइ=सुराही धोई | धारोष्ण दूध=ताजा दूध | छानिक=छानकर | प्याई=पिलाई",
        []
    ),
}

new_c1 = list(DATA_C1)
for idx, val in c1_last.items():
    new_c1[idx] = val

new_c2 = list(DATA_C2)
for idx, val in c2_last.items():
    new_c2[idx] = val

with open("scripts/b33_c1.py", "w", encoding="utf-8") as f:
    f.write("# 80 pairs for C-DISCOURSE-MULTI-SENTENCE-01\nDATA_C1 = [\n")
    for row in new_c1:
        f.write(f'    ({json.dumps(row[0], ensure_ascii=False)}, {json.dumps(row[1], ensure_ascii=False)}, {json.dumps(row[2], ensure_ascii=False)}, {json.dumps(row[3], ensure_ascii=False)}, {json.dumps(row[4], ensure_ascii=False)}, {json.dumps(row[5], ensure_ascii=False).replace(": true", ": True").replace(": false", ": False")}),\n')
    f.write("]\n")

with open("scripts/b33_c2.py", "w", encoding="utf-8") as f:
    f.write("# 80 pairs for C-DISCOURSE-MULTI-SENTENCE-02\nDATA_C2 = [\n")
    for row in new_c2:
        f.write(f'    ({json.dumps(row[0], ensure_ascii=False)}, {json.dumps(row[1], ensure_ascii=False)}, {json.dumps(row[2], ensure_ascii=False)}, {json.dumps(row[3], ensure_ascii=False)}, {json.dumps(row[4], ensure_ascii=False)}, {json.dumps(row[5], ensure_ascii=False).replace(": true", ": True").replace(": false", ": False")}),\n')
    f.write("]\n")

print("Saved last push for B-33.")
