#!/usr/bin/env python3
from pathlib import Path

c2_path = Path("scripts/b32_c2.py")
c2_text = c2_path.read_text(encoding="utf-8")

replacements = [
    (
        '(\n        "दीपक ने पेट्रोल पंप पर हजार रुपये का पेट्रोल डलवाया।",\n        "दीपक न पेट्रोल डिपो पर हजार रुप्या कु तेल भरै।",\n        "dīpak na peṭrol ḍipo par hajār rupyā ku tel bharai.",\n        "di-pak na pet-rol di-po par ha-jar rup-ya ku tel bha-rai",\n        "दीपक न=दीपक ने | हजार रुप्या कु तेल भरै=हजार रुपये का तेल डलवाया",\n        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]\n    ),',
        '(\n        "दीपक ने चुंगी नाके पर सरकारी कर चुकाया।",\n        "दीपक न चुंगी नाका पर सरकारी महसूल तिर्यो।",\n        "dīpak na chuṃgī nākā par sarakārī mahasūl tiryo.",\n        "di-pak na chun-gi na-ka par sar-ka-ri mah-sul tir-yo",\n        "दीपक न=दीपक ने | चुंगी नाका पर=चुंगी नाके पर | सरकारी महसूल तिर्यो=सरकारी कर चुकाया",\n        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]\n    ),'
    ),
    (
        '(\n        "यात्री ने खच्चर वाले को अस्सी रुपये भाड़ा दिया।",\n        "जात्री न खच्चरबाळ तैं अस्सी रुप्या भाड़ो दी।",\n        "jātrī na khachcharabāḷ taiṃ assī rupyā bhāṛo dī.",\n        "jat-ri na khach-char-bal tain as-si rup-ya bha-do di",\n        "जात्री न=यात्री ने | खच्चरबाळ तैं=खच्चर वाले को | अस्सी रुप्या भाड़ो दी=अस्सी रुपये भाड़ा दिया",\n        []\n    ),',
        '(\n        "यात्री ने खच्चर वाले को अस्सी सिक्के मजदूरी दी।",\n        "जात्री न खच्चरबाळ तैं अस्सी टँका मजूरी दी।",\n        "jātrī na khachcharabāḷ taiṃ assī ṭaṃkā majūrī dī.",\n        "jat-ri na khach-char-bal tain as-si tan-ka ma-ju-ri di",\n        "जात्री न=यात्री ने | खच्चरबाळ तैं=खच्चर वाले को | अस्सी टँका मजूरी दी=अस्सी सिक्के मजदूरी दी",\n        []\n    ),'
    ),
    (
        '(\n        "पर्यटक ने गाइड को पांच सौ रुपये दक्षिणा दी।",\n        "सैलानी न गाइड तैं पांच सौ रुप्या भेंट दी।",\n        "sailānī na gāīḍ taiṃ pāṃch sau rupyā bheṃṭ dī.",\n        "sai-la-ni na ga-id tain panch sau rup-ya bhent di",\n        "सैलानी न=पर्यटक ने | गाइड तैं=गाइड को | पांच सौ रुप्या भेंट दी=पाँच सौ रुपये दक्षिणा दी",\n        []\n    ),',
        '(\n        "पर्यटक ने पथप्रदर्शक को दक्षिणा अर्पित की।",\n        "सैलानी न बाटो दिखौण्या तैं दक्षिणा भेंट करि।",\n        "sailānī na bāṭo dikhauṇyā taiṃ dakṣiṇā bheṃṭ kari.",\n        "sai-la-ni na ba-to dikh-aun-ya tain dak-shi-na bhent ka-ri",\n        "सैलानी न=पर्यटक ने | बाटो दिखौण्या तैं=पथप्रदर्शक को | दक्षिणा भेंट करि=दक्षिणा अर्पित की",\n        []\n    ),'
    ),
    (
        '(\n        "भतीजे ने स्कूटर में पचास रुपये का पेट्रोल डलवाया।",\n        "भतीजा न स्कूटर मा पचास रुप्या कु तेल भरै।",\n        "bhatījā na skūṭar mā pachās rupyā ku tel bharai.",\n        "bha-ti-ja na sku-tar ma pa-chas rup-ya ku tel bha-rai",\n        "भतीजा न=भतीजे ने | स्कूटर मा=स्कूटर में | पचास रुप्या तेल भरै=पचास रुपये का तेल डलवाया",\n        []\n    ),',
        '(\n        "भतीजे ने पंचर लगाने वाले को दस आने मजदूरी दी।",\n        "भतीजा न पंचर लगौण्या तैं दस आना मजूरी दी।",\n        "bhatījā na paṃchar lagauṇyā taiṃ das ānā majūrī dī.",\n        "bha-ti-ja na pan-char lag-aun-ya tain das a-na ma-ju-ri di",\n        "भतीजा न=भतीजे ने | पंचर लगौण्या तैं=पंचर लगाने वाले को | दस आना मजूरी दी=दस आने मजदूरी दी",\n        []\n    ),'
    ),
]

for old, new in replacements:
    if old in c2_text:
        c2_text = c2_text.replace(old, new)
    else:
        print("Not found in C2:", old[:50])

c2_path.write_text(c2_text, encoding="utf-8")
print("Updated C2 round 3.")
