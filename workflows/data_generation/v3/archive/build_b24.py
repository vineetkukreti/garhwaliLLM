#!/usr/bin/env python3
"""
Generator script for Batch B-24.
Total: 160 pairs.
Cells:
- C-ABLATIVE-BATI-02: 60 pairs (market_money, respectful_elder, medium_7_14)
  note: Source/origin ONLY; contrast with instrumental.
- C-INSTRUMENTAL-SE-N-01: 50 pairs (government_public, casual_peer, medium_7_14)
  note: Instrument/means; minimal-paired against ablative बटि.
- C-INSTRUMENTAL-SE-N-02: 50 pairs (festivals_religion, formal_written, medium_7_14)
  note: Instrument/means; minimal-paired against ablative बटि.
"""
import json
from pathlib import Path

# 60 pairs for C-ABLATIVE-BATI-02
# domain: market_money, register: respectful_elder, length: medium_7_14
# construction: ablative_bati (Source/origin ONLY)
DATA_C1 = [
    (
        "काका जी ने मुख्य बाज़ार से ताजे काफल और तिमला खरीदे।",
        "काका जी न बाज़ार बटि ताता काफल अर तिमला खरीदीन।",
        "kākā jī na bāzār baṭi tātā kāphal ar timalā kharīdīn.",
        "ka-ka ji na ba-zar ba-ti ta-ta ka-phal ar tim-la kha-ri-din",
        "काका जी न=चाचा जी ने | बाज़ार बटि=बाज़ार से | ताता काफल अर तिमला खरीदीन=ताजे काफल और तिमला खरीदे",
        [{"surface": "बाज़ार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "काकी जी ने हलवाई की दुकान से गरमा-गरम अरसा और स्वाळि खरीदी।",
        "काकी जी न दुकान बटि तातो अरसा अर स्वाळि खरीदी।",
        "kākī jī na dukān baṭi tāto arasā ar svāḷi kharīdī.",
        "ka-ki ji na du-kan ba-ti ta-to ar-sa ar swa-li kha-ri-di",
        "काकी जी न=चाची जी ने | दुकान बटि=दुकान से | तातो अरसा अर स्वाळि खरीदी=गरम अरसा और स्वाळि खरीदी",
        []
    ),
    (
        "रावत जी ने कोटद्वार से अपनी दुकान के लिए नया माल मंगाया।",
        "रावत जी न कोटद्वार बटि दुकान खातिर नौळो माल मंग्वै।",
        "rāvat jī na koṭadvār baṭi dukān khātir nauḷo māl maṃgvai.",
        "ra-wat ji na kot-dwar ba-ti du-kan kha-tir nau-lo mal mang-wai",
        "रावत=रावत | जी न=जी ने | कोटद्वार बटि=कोटद्वार से | दुकान खातिर नौळो माल मंग्वै=दुकान के लिए नया सामान मंगाया",
        [
            {"surface": "रावत", "type": "person", "copied_verbatim": True},
            {"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "बिष्ट जी ने चमोली के थोक व्यापारी से पांच बोरी गेहूं खरीदा।",
        "बिष्ट जी न चमोली बटि पाँच कट्टा ग्यूँ खरीदीन।",
        "biṣṭ jī na chamolī baṭi pā~ch kaṭṭā gyū~ kharīdīn.",
        "bisht ji na cha-mo-li ba-ti panch kat-ta gyun kha-ri-din",
        "बिष्ट=बिष्ट | जी न=जी ने | चमोली बटि=चमोली से | पाँच कट्टा ग्यूँ खरीदीन=पांच बोरी गेहूं खरीदा",
        [
            {"surface": "बिष्ट", "type": "person", "copied_verbatim": True},
            {"surface": "चमोली", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "पंवार जी ने जोशीमठ से शुद्ध देसी घी का पीपा मंगवाया।",
        "पंवार जी न जोशीमठ बटि घ्यू कु पीपो मंग्वै।",
        "paṃvār jī na joshīmaṭh baṭi ghyū ku pīpo maṃgvai.",
        "pan-war ji na jo-shi-math ba-ti ghyu ku pi-po mang-wai",
        "पंवार=पंवार | जी न=जी ने | जोशीमठ बटि=जोशीमठ से | घ्यू कु पीपो मंग्वै=घी का पीपा मंगवाया",
        [
            {"surface": "पंवार", "type": "person", "copied_verbatim": True},
            {"surface": "जोशीमठ", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "दाजु ने दूर के हाट से लाल बुरांश का ताजा शरबत खरीदा।",
        "दाजुन हाट बटि बुरांश कु तातो शरबत खरीदो।",
        "dājun hāṭ baṭi burāṃsh ku tāto sharabat kharīdo.",
        "da-jun hat ba-ti bu-ransh ku ta-to shar-bat kha-ri-do",
        "दाजुन=बड़े भाई ने | हाट बटि=हाट से | बुरांश कु तातो शरबत खरीदो=बुरांश का ताजा शरबत खरीदा",
        []
    ),
    (
        "दिदी ने सुनार की दुकान से सोने की नथ का आभूषण लिया।",
        "दिदीन सुनार की दुकान बटि नथ ल्हीनी।",
        "didīn sunār kī dukān baṭi nath lhīnī.",
        "di-din su-nar ki du-kan ba-ti nath lhi-ni",
        "दिदीन=बड़ी बहन ने | सुनार की दुकान बटि=सुनार की दुकान से | नथ ल्हीनी=नथ ली",
        []
    ),
    (
        "भुली ने कपड़े के शोरूम से रेशमी साड़ी पसंद करके खरीदी।",
        "भुलीन दुकान बटि रेशमी साड़ी खरीदी।",
        "bhulīn dukān baṭi reshamī sāṛī kharīdī.",
        "bhu-lin du-kan ba-ti resh-mi sa-di kha-ri-di",
        "भुलीन=छोटी बहन ने | दुकान बटि=दुकान से | रेशमी साड़ी खरीदी=रेशमी साड़ी खरीदी",
        []
    ),
    (
        "भैणि ने मिठाई वाले से पारंपरिक रोट और पेड़े खरीदे।",
        "भैणिन मिठाई की दुकान बटि रोट अर पेड़ा खरीदीन।",
        "bhaiṇin miṭhāī kī dukān baṭi roṭ ar peṛā kharīdīn.",
        "bhai-nin mi-tha-i ki du-kan ba-ti rot ar pe-da kha-ri-din",
        "भैणिन=बहन ने | मिठाई की दुकान बटि=मिठाई की दुकान से | रोट अर पेड़ा खरीदीन=रोट और पेड़े खरीदे",
        []
    ),
    (
        "दादा जी ने बैंक से अपनी मासिक पेंशन की राशि निकाली।",
        "दादा जी न बैंक बटि पेंशन कु टका निकालिन।",
        "dādā jī na baiṃk baṭi peṃshan ku ṭakā nikālin.",
        "da-da ji na bank ba-ti pen-sion ku ta-ka ni-ka-lin",
        "दादा जी न=दादा जी ने | बैंक बटि=बैंक से | पेंशन कु टका निकालिन=पेंशन के पैसे निकाले",
        [{"surface": "बैंक", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दादी जी ने अपने पुराने संदूक से चांदी के सिक्के निकाले।",
        "दादी न संदूक बटि चाँदी का सिक्का निकालिन।",
        "dādī na saṃdūk baṭi chā~dī kā sikkā nikālin.",
        "da-di na san-duk ba-ti chan-di ka sik-ka ni-ka-lin",
        "दादी न=दादी ने | संदूक बटि=संदूक से | चाँदी का सिक्का निकालिन=चांदी के सिक्के निकाले",
        []
    ),
    (
        "पिता जी ने डाकघर के बचत खाते से दस हजार रुपये निकाले।",
        "बुबा जी न डाकघर बटि टका निकालिन।",
        "bubā jī na ḍākaghar baṭi ṭakā nikālin.",
        "bu-ba ji na dak-ghar ba-ti ta-ka ni-ka-lin",
        "बुबा जी न=पिता जी ने | डाकघर बटि=डाकघर से | टका निकालिन=पैसे निकाले",
        []
    ),
    (
        "माँ ने किराना स्टोर से महीने भर का राशन खरीदा।",
        "ब्वैन दुकान बटि मैना कु राशन खरीदो।",
        "bwain dukān baṭi mainā ku rāshan kharīdo.",
        "bwain du-kan ba-ti mai-na ku ra-shan kha-ri-do",
        "ब्वैन=माँ ने | दुकान बटि=दुकान से | मैना कु राशन खरीदो=महीने का राशन खरीदा",
        []
    ),
    (
        "रावत जी ने कोटद्वार की सब्जी मंडी से ताजी पालक खरीदी।",
        "रावत जी न कोटद्वार की मंडी बटि पालक खरीदी।",
        "rāvat jī na koṭadvār kī maṃḍī baṭi pālak kharīdī.",
        "ra-wat ji na kot-dwar ki man-di ba-ti pa-lak kha-ri-di",
        "रावत=रावत | जी न=जी ने | कोटद्वार की मंडी बटि=कोटद्वार की मंडी से | पालक खरीदी=पालक खरीदी",
        [
            {"surface": "रावत", "type": "person", "copied_verbatim": True},
            {"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "बिष्ट जी ने चमोली के बाज़ार से लोहे की मजबूत कड़ाही ली।",
        "बिष्ट जी न चमोली का बाज़ार बटि कड़ाई ल्हीनी।",
        "biṣṭ jī na chamolī kā bāzār baṭi kaṛāī lhīnī.",
        "bisht ji na cha-mo-li ka ba-zar ba-ti ka-da-i lhi-ni",
        "बिष्ट=बिष्ट | जी न=जी ने | चमोली का बाज़ार बटि=चमोली के बाज़ार से | कड़ाई ल्हीनी=कड़ाही ली",
        [
            {"surface": "बिष्ट", "type": "person", "copied_verbatim": True},
            {"surface": "चमोली", "type": "place", "copied_verbatim": True},
            {"surface": "बाज़ार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "पंवार जी ने जोशीमठ की सहकारी समिति से खाद की बोरी ली।",
        "पंवार जी न जोशीमठ बटि खाद कु कट्टा ल्हीनी।",
        "paṃvār jī na joshīmaṭh baṭi khād ku kaṭṭā lhīnī.",
        "pan-war ji na jo-shi-math ba-ti khad ku kat-ta lhi-ni",
        "पंवार=पंवार | जी न=जी ने | जोशीमठ बटि=जोशीमठ से | खाद कु कट्टा ल्हीनी=खाद की बोरी ली",
        [
            {"surface": "पंवार", "type": "person", "copied_verbatim": True},
            {"surface": "जोशीमठ", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "काका जी ने गांव के पुराने व्यापारी को दूर से ही पहचाना।",
        "काका जी न पुराणा ब्यपारी तैं दूर बटि पछाणिन।",
        "kākā jī na purāṇā byapārī taiṃ dūr baṭi pachhāṇin.",
        "ka-ka ji na pu-ra-na bya-pa-ri tain dur ba-ti pa-chha-nin",
        "काका जी न=चाचा जी ने | पुराणा ब्यपारी तैं=पुराने व्यापारी को | दूर बटि पछाणिन=दूर से पहचाना",
        []
    ),
    (
        "काकी जी ने बाज़ार से लौटकर शीतल जल बड़े प्रेम से पिया।",
        "काकी जी न बाज़ार बटि ऐक ठंडो पाणी पियो।",
        "kākī jī na bāzār baṭi aik ṭhaṃḍo pāṇī piyo.",
        "ka-ki ji na ba-zar ba-ti aik than-do pa-ni pi-yo",
        "काकी जी न=चाची जी ने | बाज़ार बटि ऐक=बाज़ार से आकर | ठंडो पाणी पियो=ठंडा पानी पिया",
        [{"surface": "बाज़ार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दाजु ने होटल से स्वादिष्ट भोजन मंगाकर परिजनों को खिलाया।",
        "दाजुन होटल बटि खाणु मंग्वैक घर वाळों तैं खवै।",
        "dājun hoṭal baṭi khāṇu maṃgvaik ghar vāḷoṃ taiṃ khavai.",
        "da-jun ho-tel ba-ti kha-nu mang-waik ghar va-lon tain kha-wai",
        "दाजुन=बड़े भाई ने | होटल बटि खाणु मंग्वैक=होटल से खाना मंगाकर | घर वाळों तैं खवै=घर वालों को खिलाया",
        []
    ),
    (
        "दिदी ने दुकान से अपने छोटे भाई के लिए कॉपी खरीदी।",
        "दिदीन दुकान बटि नौना भै खातिर कापी खरीदी।",
        "didīn dukān baṭi naunā bhai khātir kāpī kharīdī.",
        "di-din du-kan ba-ti nau-na bhai kha-tir ka-pi kha-ri-di",
        "दिदीन=बड़ी बहन ने | दुकान बटि=दुकान से | नौना भै खातिर=छोटे भाई के लिए | कापी खरीदी=कापी खरीदी",
        []
    ),
    (
        "लड़के ने ठेले से मीठे पके हुए केले खरीदकर खाए।",
        "नौनु न ठेला बटि केला खरीदिक खैन।",
        "naunu na ṭhelā baṭi kelā kharīdik khain.",
        "nau-nu na the-la ba-ti ke-la kha-ri-dik khain",
        "नौनु न=लड़के ने | ठेला बटि=ठेले से | केला खरीदिक खैन=केले खरीदकर खाए",
        []
    ),
    (
        "लड़की ने चूड़ी वाले की दुकान से रंग-बिरंगी कांच की चूड़ियां लीं।",
        "नौनी न दुकान बटि काँच की चूड़ियां लीनी।",
        "naunī na dukān baṭi kā~ch kī chūṛiyāṃ līnī.",
        "nau-ni na du-kan ba-ti kanch ki chu-di-yan li-ni",
        "नौनी न=लड़की ने | दुकान बटि=दुकान से | काँच की चूड़ियां लीनी=कांच की चूड़ियां लीं",
        []
    ),
    (
        "महिला ने सब्जी विक्रेता से ताजी हरी मेथी और धनिया खरीदा।",
        "औरतन दुकान बटि ताजी मेथी अर धनिया खरीदो।",
        "auratan dukān baṭi tājī methī ar dhaniyā kharīdo.",
        "au-rat-an du-kan ba-ti ta-ji me-thi ar dha-ni-ya kha-ri-do",
        "औरतन=महिला ने | दुकान बटि=दुकान से | ताजी मेथी अर धनिया खरीदो=ताजी मेथी और धनिया खरीदा",
        []
    ),
    (
        "पुरुष ने बर्तन की बड़ी दुकान से पीतल की थाली ली।",
        "मनखि न दुकान बटि पीतळ की थाळी ल्हीनी।",
        "manakhi na dukān baṭi pītaḷ kī thāḷī lhīnī.",
        "man-khi na du-kan ba-ti pi-tal ki tha-li lhi-ni",
        "मनखि न=पुरुष ने | दुकान बटि=दुकान से | पीतळ की थाळी ल्हीनी=पीतल की थाली ली",
        []
    ),
    (
        "चाचा जी ने अनाज के आढ़ती से मक्के का बीज खरीदा।",
        "चाचा जी न आढ़त बटि मुंगरी कु बी खरीदो।",
        "chāchā jī na āṛhat baṭi muṃgarī ku bī kharīdo.",
        "cha-cha ji na ad-hat ba-ti mung-ri ku bi kha-ri-do",
        "चाचा जी न=चाचा जी ने | आढ़त बटि=आढ़त से | मुंगरी कु बी खरीदो=मक्के का बीज खरीदा",
        []
    ),
    (
        "चाची जी ने दुग्ध डेयरी से दो लीटर शुद्ध दूध लिया।",
        "चाची जी न डेयरी बटि दूध ल्हीनी।",
        "chāchī jī na ḍeyarī baṭi dūdh lhīnī.",
        "cha-chi ji na dai-ry ba-ti dudh lhi-ni",
        "चाची जी न=चाची जी ने | डेयरी बटि=डेयरी से | दूध ल्हीनी=दूध लिया",
        []
    ),
    (
        "भाई ने इलेक्ट्रॉनिक की दुकान से नई बैटरी और टार्च ली।",
        "भैन दुकान बटि नौळी बैटरी अर टार्च ल्हीनी।",
        "bhain dukān baṭi nauḷī baiṭarī ar ṭārch lhīnī.",
        "bhain du-kan ba-ti nau-li bat-te-ry ar torch lhi-ni",
        "भैन=भाई ने | दुकान बटि=दुकान से | नौळी बैटरी अर टार्च ल्हीनी=नई बैटरी और टार्च ली",
        []
    ),
    (
        "रावत जी ने कोटद्वार के डिपो से लकड़ी की पटरी खरीदी।",
        "रावत जी न कोटद्वार बटि काठ की पटरी खरीदी।",
        "rāvat jī na koṭadvār baṭi kāṭh kī paṭarī kharīdī.",
        "ra-wat ji na kot-dwar ba-ti kath ki pat-ri kha-ri-di",
        "रावत=रावत | जी न=जी ने | कोटद्वार बटि=कोटद्वार से | काठ की पटरी खरीदी=लकड़ी की पटरी खरीदी",
        [
            {"surface": "रावत", "type": "person", "copied_verbatim": True},
            {"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "बिष्ट जी ने चमोली के प्रसिद्ध भंडार से चायपत्ती खरीदी।",
        "बिष्ट जी न चमोली बटि बढ़िया चापत्ती खरीदी।",
        "biṣṭ jī na chamolī baṭi baṛhiyā chāpattī kharīdī.",
        "bisht ji na cha-mo-li ba-ti badh-i-ya cha-pat-ti kha-ri-di",
        "बिष्ट=बिष्ट | जी न=जी ने | चमोली बटि=चमोली से | बढ़िया चापत्ती खरीदी=चायपत्ती खरीदी",
        [
            {"surface": "बिष्ट", "type": "person", "copied_verbatim": True},
            {"surface": "चमोली", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "पंवार जी ने जोशीमठ के सेब उत्पादक से टोकरी भर सेब लिए।",
        "पंवार जी न जोशीमठ बटि स्यो की टोकरी ल्हीनी।",
        "paṃvār jī na joshīmaṭh baṭi syo kī ṭokarī lhīnī.",
        "pan-war ji na jo-shi-math ba-ti syo ki tok-ri lhi-ni",
        "पंवार=पंवार | जी न=जी ने | जोशीमठ बटि=जोशीमठ से | स्यो की टोकरी ल्हीनी=सेब की टोकरी ली",
        [
            {"surface": "पंवार", "type": "person", "copied_verbatim": True},
            {"surface": "जोशीमठ", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "काका जी ने बीज भंडार से सरसों के उन्नत बीज लिए।",
        "काका जी न भंडार बटि सरसो कु बी ल्हीनी।",
        "kākā jī na bhaṃḍār baṭi saraso ku bī lhīnī.",
        "ka-ka ji na bhan-dar ba-ti sar-so ku bi lhi-ni",
        "काका जी न=चाचा जी ने | भंडार बटि=भंडार से | सरसो कु बी ल्हीनी=सरसों का बीज लिया",
        []
    ),
    (
        "काकी जी ने चक्की से ताजा पिसा हुआ मंडुवे का आटा लिया।",
        "काकी जी न चक्की बटि कोदू कु आटो ल्हीनी।",
        "kākī jī na chakkī baṭi kodū ku āṭo lhīnī.",
        "ka-ki ji na chak-ki ba-ti ko-du ku a-to lhi-ni",
        "काकी जी न=चाची जी ने | चक्की बटि=चक्की से | कोदू कु आटो ल्हीनी=मंडुवे का आटा लिया",
        []
    ),
    (
        "दाजु ने पशु हाट से सुंदर सफेद गाय खरीदकर घर लाई।",
        "दाजुन हाट बटि धौळी गौ खरीदिक घौर ल्हायो।",
        "dājun hāṭ baṭi dhauḷī gau kharīdik ghaur lhāyo.",
        "da-jun hat ba-ti dhau-li gau kha-ri-dik ghaur lha-yo",
        "दाजुन=बड़े भाई ने | हाट बटि=हाट से | धौळी गौ खरीदिक घौर ल्हायो=सफेद गाय खरीदकर घर लाया",
        []
    ),
    (
        "दिदी ने टेलर की दुकान से अपनी नई कुर्ती ली।",
        "दिदीन दुकान बटि अपणी नौळी कुर्ती ल्हीनी।",
        "didīn dukān baṭi apaṇī nauḷī kurtī lhīnī.",
        "di-din du-kan ba-ti ap-ni nau-li kur-ti lhi-ni",
        "दिदीन=बड़ी बहन ने | दुकान बटि=दुकान से | अपणी नौळी कुर्ती ल्हीनी=अपनी नई कुर्ती ली",
        []
    ),
    (
        "भुली ने स्टेशनरी की दुकान से रंगीन पेंसिलें और रबर ली।",
        "भुलीन दुकान बटि पेंसिल अर रबर ल्हीनी।",
        "bhulīn dukān baṭi peṃsil ar rabar lhīnī.",
        "bhu-lin du-kan ba-ti pen-cil ar rub-ber lhi-ni",
        "भुलीन=छोटी बहन ने | दुकान बटि=दुकान से | पेंसिल अर रबर ल्हीनी=पेंसिल और रबर ली",
        []
    ),
    (
        "भैणि ने मेले से मिट्टी के सुंदर खिलौने खरीदकर सजाए।",
        "भैणिन मेला बटि माटी का खिलौना खरीदीन।",
        "bhaiṇin melā baṭi māṭī kā khilaunā kharīdīn.",
        "bhai-nin me-la ba-ti ma-ti ka khi-lau-na kha-ri-din",
        "भैणिन=बहन ने | मेला बटि=मेले से | माटी का खिलौना खरीदीन=मिट्टी के खिलौने खरीदे",
        []
    ),
    (
        "दादा जी ने पुराने सुनार से चांदी की पुरानी डिबिया सुधारी।",
        "दादा जी न सुनार बटि डिबिया ठीक करै।",
        "dādā jī na sunār baṭi ḍibiyā ṭhīk karai.",
        "da-da ji na su-nar ba-ti di-bi-ya thik ka-rai",
        "दादा जी न=दादा जी ने | सुनार बटि=सुनार से | डिबिया ठीक करै=डिबिया ठीक कराई",
        []
    ),
    (
        "दादी जी ने ऊन की दुकान से सलाई और लाल ऊन खरीदी।",
        "दादी न दुकान बटि लाल ऊन खरीदी।",
        "dādī na dukān baṭi lāl ūn kharīdī.",
        "da-di na du-kan ba-ti lal un kha-ri-di",
        "दादी न=दादी ने | दुकान बटि=दुकान से | लाल ऊन खरीदी=लाल ऊन खरीदी",
        []
    ),
    (
        "बुबा जी ने लकड़ी की टाल से सूखी देवदार की शहतीर खरीदी।",
        "बुबा जी न टाल बटि सूखी बल्ली खरीदी।",
        "bubā jī na ṭāl baṭi sūkhī ballī kharīdī.",
        "bu-ba ji na tal ba-ti su-khi bal-li kha-ri-di",
        "बुबा जी न=पिता जी ने | टाल बटि=टाल से | सूखी बल्ली खरीदी=सूखी शहतीर खरीदी",
        []
    ),
    (
        "ब्वै जी ने बाज़ार से गर्म चाय की पत्ती और इलायची मंगाई।",
        "ब्वै जी न बाज़ार बटि चापत्ती अर इलायची मंग्वै।",
        "bwai jī na bāzār baṭi chāpattī ar ilāyachī maṃgvai.",
        "bwai ji na ba-zar ba-ti cha-pat-ti ar i-la-i-chi mang-wai",
        "ब्वै जी न=माँ जी ने | बाज़ार बटि=बाज़ार से | चापत्ती अर इलायची मंग्वै=चायपत्ती और इलायची मंगाई",
        [{"surface": "बाज़ार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "चाचा जी ने कोटद्वार की वर्कशॉप से ट्रैक्टर का नया कलपुर्जा लिया।",
        "चाचा जी न कोटद्वार बटि ट्रैक्टर कु पार्ट ल्हीनी।",
        "chāchā jī na koṭadvār baṭi ṭraikṭar ku pārṭ lhīnī.",
        "cha-cha ji na kot-dwar ba-ti trac-tor ku part lhi-ni",
        "चाचा जी न=चाचा जी ने | कोटद्वार बटि=कोटद्वार से | ट्रैक्टर कु पार्ट ल्हीनी=ट्रैक्टर का पुर्जा लिया",
        [{"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "चाची जी ने चमोली के मेले से हाथ से बुनी टोकरी खरीदी।",
        "चाची जी न चमोली बटि बुणी टोकरी खरीदी।",
        "chāchī jī na chamolī baṭi buṇī ṭokarī kharīdī.",
        "cha-chi ji na cha-mo-li ba-ti bu-ni tok-ri kha-ri-di",
        "चाची जी न=चाची जी ने | चमोली बटि=चमोली से | बुणी टोकरी खरीदी=बुनी टोकरी खरीदी",
        [{"surface": "चमोली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "रावत जी ने जोशीमठ के बाग से ताजे खुमानी के फल मंगवाए।",
        "रावत जी न जोशीमठ बटि खुमानी मंग्वै।",
        "rāvat jī na joshīmaṭh baṭi khumānī maṃgvai.",
        "ra-wat ji na jo-shi-math ba-ti khu-ma-ni mang-wai",
        "रावत=रावत | जी न=जी ने | जोशीमठ बटि=जोशीमठ से | खुमानी मंग्वै=खुमानी मंगवाई",
        [
            {"surface": "रावत", "type": "person", "copied_verbatim": True},
            {"surface": "जोशीमठ", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "बिष्ट जी ने बीमा कार्यालय से अपनी परिपक्व पॉलिसी का भुगतान लिया।",
        "बिष्ट जी न दफ्तर बटि बीमा कु टका ल्हीनी।",
        "biṣṭ jī na daphatar baṭi bīmā ku ṭakā lhīnī.",
        "bisht ji na daf-tar ba-ti bi-ma ku ta-ka lhi-ni",
        "बिष्ट=बिष्ट | जी न=जी ने | दफ्तर बटि=दफ्तर से | बीमा कु टका ल्हीनी=बीमा का भुगतान लिया",
        [{"surface": "बिष्ट", "type": "person", "copied_verbatim": True}]
    ),
    (
        "पंवार जी ने कोटद्वार की एजेंसी से नई मोटरसाइकिल खरीदी।",
        "पंवार जी न कोटद्वार बटि मोटरसाइकिल खरीदी।",
        "paṃvār jī na koṭadvār baṭi moṭarasāikil kharīdī.",
        "pan-war ji na kot-dwar ba-ti mo-tor-cy-cle kha-ri-di",
        "पंवार=पंवार | जी न=जी ने | कोटद्वार बटि=कोटद्वार से | मोटरसाइकिल खरीदी=मोटरसाइकिल खरीदी",
        [
            {"surface": "पंवार", "type": "person", "copied_verbatim": True},
            {"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "काका जी ने लोहार की भट्ठी से नई दरांती बनवाकर ली।",
        "काका जी न लोहार बटि नौळी दाथुड़ी ल्हीनी।",
        "kākā jī na lohār baṭi nauḷī dāthuṛī lhīnī.",
        "ka-ka ji na lo-har ba-ti nau-li da-thu-di lhi-ni",
        "काका जी न=चाचा जी ने | लोहार बटि=लोहार से | नौळी दाथुड़ी ल्हीनी=नई दरांती ली",
        []
    ),
    (
        "काकी जी ने कुम्हार के घर से मिट्टी के बड़े मटके खरीदे।",
        "काकी जी न कुम्हार बटि माटी का घड़ा खरीदीन।",
        "kākī jī na kumhār baṭi māṭī kā ghaṛā kharīdīn.",
        "ka-ki ji na kum-har ba-ti ma-ti ka gha-da kha-ri-din",
        "काकी जी न=चाची जी ने | कुम्हार बटि=कुम्हार से | माटी का घड़ा खरीदीन=मिट्टी के घड़े खरीदे",
        []
    ),
    (
        "दाजु ने जनरल स्टोर से नहाने का साबुन और तेल खरीदा।",
        "दाजुन दुकान बटि साबुन अर तेल खरीदो।",
        "dājun dukān baṭi sābun ar tel kharīdo.",
        "da-jun du-kan ba-ti sa-bun ar tel kha-ri-do",
        "दाजुन=बड़े भाई ने | दुकान बटि=दुकान से | साबुन अर तेल खरीदो=साबुन और तेल खरीदा",
        []
    ),
    (
        "दिदी ने बाज़ार से अपने ससुर के लिए गर्म टोपी ली।",
        "दिदीन बाज़ार बटि सुसुरु खातिर टोपी ल्हीनी।",
        "didīn bāzār baṭi susuru khātir ṭopī lhīnī.",
        "di-din ba-zar ba-ti su-su-ru kha-tir to-pi lhi-ni",
        "दिदीन=बड़ी बहन ने | बाज़ार बटि=बाज़ार से | सुसुरु खातिर टोपी ल्हीनी=ससुर के लिए टोपी ली",
        [{"surface": "बाज़ार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "लड़के ने पुस्तक विक्रेता से नए पाठ्यक्रम की पुस्तकें लीं।",
        "नौनु न दुकान बटि पढ़ाई की पोथी ल्हीनी।",
        "naunu na dukān baṭi paṛhāī kī pothī lhīnī.",
        "nau-nu na du-kan ba-ti padh-a-i ki po-thi lhi-ni",
        "नौनु न=लड़के ने | दुकान बटि=दुकान से | पढ़ाई की पोथी ल्हीनी=किताबें लीं",
        []
    ),
    (
        "लड़की ने दर्जी की दुकान से नई पोशाक सिलाई के बाद ली।",
        "नौनी न दर्जी बटि अपणी नौळी कुर्ती ल्हीनी।",
        "naunī na darjī baṭi apaṇī nauḷī kurtī lhīnī.",
        "nau-ni na dar-ji ba-ti ap-ni nau-li kur-ti lhi-ni",
        "नौनी न=लड़की ने | दर्जी बटि=दर्जी से | अपणी नौळी कुर्ती ल्हीनी=अपनी नई कुर्ती ली",
        []
    ),
    (
        "महिला ने चमोली के बाज़ार से गर्म ऊनी लोई खरीदी।",
        "औरतन चमोली का बाज़ार बटि ऊनी लोई खरीदी।",
        "auratan chamolī kā bāzār baṭi ūnī loī kharīdī.",
        "au-rat-an cha-mo-li ka ba-zar ba-ti u-ni lo-i kha-ri-di",
        "औरतन=महिला ने | चमोली का बाज़ार बटि=चमोली के बाज़ार से | ऊनी लोई खरीदी=ऊनी लोई खरीदी",
        [
            {"surface": "चमोली", "type": "place", "copied_verbatim": True},
            {"surface": "बाज़ार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "पुरुष ने कोटद्वार की दुकान से चमड़े की मजबूत पेटी खरीदी।",
        "मनखि न कोटद्वार बटि चमड़ा की पेटी खरीदी।",
        "manakhi na koṭadvār baṭi chamaṛā kī peṭī kharīdī.",
        "man-khi na kot-dwar ba-ti cham-da ki pe-ti kha-ri-di",
        "मनखि न=पुरुष ने | कोटद्वार बटि=कोटद्वार से | चमड़ा की पेटी खरीदी=चमड़े की पेटी खरीदी",
        [{"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "चाचा जी ने जोशीमठ की घाटी से ताजा पहाड़ी शहद खरीदा।",
        "चाचा जी न जोशीमठ बटि म्वार खरीदो।",
        "chāchā jī na joshīmaṭh baṭi mvār kharīdo.",
        "cha-cha ji na jo-shi-math ba-ti mwar kha-ri-do",
        "चाचा जी न=चाचा जी ने | जोशीमठ बटि=जोशीमठ से | म्वार खरीदो=शहद खरीदा",
        [{"surface": "जोशीमठ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "चाची जी ने बाज़ार से पूजा के लिए शुद्ध कपूर मंगवाया।",
        "चाची जी न बाज़ार बटि पूजा कु कपूर मंग्वै।",
        "chāchī jī na bāzār baṭi pūjā ku kapūr maṃgvai.",
        "cha-chi ji na ba-zar ba-ti pu-ja ku ka-pur mang-wai",
        "चाची जी न=चाची जी ने | बाज़ार बटि=बाज़ार से | पूजा कु कपूर मंग्वै=पूजा का कपूर मंगवाया",
        [{"surface": "बाज़ार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भाई ने साइकिल मरम्मत की दुकान से नया टायर लगवाया।",
        "भैन दुकान बटि नौळो टायर लग्वै।",
        "bhain dukān baṭi nauḷo ṭāyar lagvai.",
        "bhain du-kan ba-ti nau-lo ty-re lag-wai",
        "भैन=भाई ने | दुकान बटि=दुकान से | नौळो टायर लग्वै=नया टायर लगवाया",
        []
    ),
    (
        "रावत जी ने चमोली के काष्ठ शिल्पी से सुंदर नक्काशीदार दरवाजा लिया।",
        "रावत जी न चमोली बटि दरवजो ल्हीनी।",
        "rāvat jī na chamolī baṭi daravajo lhīnī.",
        "ra-wat ji na cha-mo-li ba-ti dar-wa-jo lhi-ni",
        "रावत=रावत | जी न=जी ने | चमोली बटि=चमोली से | दरवजो ल्हीनी=दरवाजा लिया",
        [
            {"surface": "रावत", "type": "person", "copied_verbatim": True},
            {"surface": "चमोली", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "बिष्ट जी ने जोशीमठ के औषधि केंद्र से जड़ी-बूटी का तेल लिया।",
        "बिष्ट जी न जोशीमठ बटि जड़ी-बूटी कु तेल ल्हीनी।",
        "biṣṭ jī na joshīmaṭh baṭi jaṛī-būṭī ku tel lhīnī.",
        "bisht ji na jo-shi-math ba-ti ja-di-bu-ti ku tel lhi-ni",
        "बिष्ट=बिष्ट | जी न=जी ने | जोशीमठ बटि=जोशीमठ से | जड़ी-बूटी कु तेल ल्हीनी=जड़ी-बूटी का तेल लिया",
        [
            {"surface": "बिष्ट", "type": "person", "copied_verbatim": True},
            {"surface": "जोशीमठ", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "पंवार जी ने कोटद्वार के फल विक्रेता से मीठे संतरे लिए।",
        "पंवार जी न कोटद्वार बटि संतरा ल्हीनी।",
        "paṃvār jī na koṭadvār baṭi saṃtarā lhīnī.",
        "pan-war ji na kot-dwar ba-ti san-tra lhi-ni",
        "पंवार=पंवार | जी न=जी ने | कोटद्वार बटि=कोटद्वार से | संतरा ल्हीनी=संतरे लिए",
        [
            {"surface": "पंवार", "type": "person", "copied_verbatim": True},
            {"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "काका जी ने बाज़ार से ताजे पके आड़ू खरीदकर सबको खिलाए।",
        "काका जी न बाज़ार बटि आड़ू खरीदिक सब तैं खवै।",
        "kākā jī na bāzār baṭi āṛū kharīdik sab taiṃ khavai.",
        "ka-ka ji na ba-zar ba-ti a-du kha-ri-dik sab tain kha-wai",
        "काका जी न=चाचा जी ने | बाज़ार बटि=बाज़ार से | आड़ू खरीदिक=आड़ू खरीदकर | सब तैं खवै=सबको खिलाया",
        [{"surface": "बाज़ार", "type": "place", "copied_verbatim": True}]
    )
]

# 50 pairs for C-INSTRUMENTAL-SE-N-01
# domain: government_public, register: casual_peer, length: medium_7_14
# construction: instrumental_se_n (Instrument/means)
DATA_C2 = [
    (
        "पटवारी ने लोहे की जंजीर से खेत की जमीन नापी।",
        "पटवारी न सांकळ से सारि नापी।",
        "paṭavārī na sāṃkaḷ se sāri nāpī.",
        "pat-wa-ri na san-kal se sa-ri na-pi",
        "पटवारी न=पटवारी ने | सांकळ से=जंजीर से | सारि नापी=खेत नापा",
        []
    ),
    (
        "ग्राम प्रधान ने लाउडस्पीकर से गांव में बैठक की सूचना दी।",
        "प्रधान न माइक से गौं मा खबर दीनी।",
        "pradhān na māik se gauṃ mā khabar dīnī.",
        "pra-dhan na mike se gaun ma kha-bar di-ni",
        "प्रधान न=प्रधान ने | माइक से=माइक से | गौं मा खबर दीनी=गांव में सूचना दी",
        []
    ),
    (
        "रावत ने फावड़े से नाली का रुका गंदा पानी बहाया।",
        "रावत न बेलचा से पाणी बगै।",
        "rāvat na belachā se pāṇī bagai.",
        "ra-wat na bel-cha se pa-ni ba-gai",
        "रावत=रावत | न=ने | बेलचा से=फावड़े से | पाणी बगै=पानी बहाया",
        [{"surface": "रावत", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बिष्ट ने ढोल बजाकर पंचायत चुनाव की सरकारी मुनादी कराई।",
        "बिष्ट न ढोल बजैक सरकारी खबर दीनी।",
        "biṣṭ na ḍhol bajaik sarakārī khabar dīnī.",
        "bisht na dhol ba-jaik sar-ka-ri kha-bar di-ni",
        "बिष्ट=बिष्ट | न=ने | ढोल बजैक=ढोल बजाकर | सरकारी खबर दीनी=सरकारी घोषणा की",
        [{"surface": "बिष्ट", "type": "person", "copied_verbatim": True}]
    ),
    (
        "पंवार ने चमोली के दफ्तर में नीली कलम से आवेदन लिखा।",
        "पंवार न चमोली का दफ्तर मा कलम से अर्जी लिखी।",
        "paṃvār na chamolī kā daphatar mā kalam se arjī likhī.",
        "pan-war na cha-mo-li ka daf-tar ma ka-lam se ar-ji li-khi",
        "पंवार=पंवार | न=ने | चमोली का दफ्तर मा=चमोली के दफ्तर में | कलम से अर्जी लिखी=कलम से आवेदन लिखा",
        [
            {"surface": "पंवार", "type": "person", "copied_verbatim": True},
            {"surface": "चमोली", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "कर्मचारी ने सरकारी मुहर से प्रमाण पत्र पर छाप लगाई।",
        "कर्मचारी न मुहर से कागज पर छाप लगै।",
        "karamachārī na muhar se kāgaj par chhāp lagai.",
        "kar-ma-cha-ri na mu-har se ka-gaj par chhap la-gai",
        "कर्मचारी न=कर्मचारी ने | मुहर से=मुहर से | कागज पर छाप लगै=कागज पर छाप लगाई",
        []
    ),
    (
        "अधिकारी ने लाल स्याही से विवादित फाइल पर टिप्पणी दर्ज की।",
        "अधिकारी न लाल स्याही से फाइल मा बात लिखी।",
        "adhikārī na lāl syāhī se phāil mā bāt likhī.",
        "a-dhi-ka-ri na lal sya-hi se file ma bat li-khi",
        "अधिकारी न=अधिकारी ने | लाल स्याही से=लाल स्याही से | फाइल मा बात लिखी=फाइल में बात लिखी",
        []
    ),
    (
        "चौकीदार ने लोहे की सीटी से रात में पहरा दिया।",
        "चौकीदार न सीटी से रात मा पहरा दियो।",
        "chaukīdār na sīṭī se rāt mā paharā diyo.",
        "chau-ki-dar na si-ti se rat ma peh-ra di-yo",
        "चौकीदार न=चौकीदार ने | सीटी से=सीटी से | रात मा पहरा दियो=रात में पहरा दिया",
        []
    ),
    (
        "मजदूर ने भारी हथौड़े से सड़क के बड़े पत्थर तोड़े।",
        "मजदूर न हथौड़ा से सड़क का पाथर तोड़िन।",
        "majadūr na hathauṛā se saṛak kā pāthar toṛin.",
        "maj-dur na ha-thau-da se sa-dak ka pa-thar tod-in",
        "मजदूर न=मजदूर ने | हथौड़ा से=हथौड़े से | सड़क का पाथर तोड़िन=सड़क के पत्थर तोड़े",
        []
    ),
    (
        "सफाई कर्मी ने झाड़ू से सार्वजनिक चौक की सफाई की।",
        "सफाई वाळा न बुहारी से चौक साफ करे।",
        "saphāī vāḷā na buhārī se chauk sāph kare.",
        "sa-fa-i va-la na bu-ha-ri se chauk saf ka-re",
        "सफाई वाळा न=सफाई कर्मी ने | बुहारी से=झाड़ू से | चौक साफ करे=चौक साफ किया",
        []
    ),
    (
        "काका ने कोटद्वार के डाकघर से स्पीड पोस्ट से पत्र भेजा।",
        "काका न कोटद्वार बटि डाक से चिट्ठी भेजी।",
        "kākā na koṭadvār baṭi ḍāk se chiṭṭhī bhejī.",
        "ka-ka na kot-dwar ba-ti dak se chit-thi bhej-i",
        "काका न=चाचा ने | कोटद्वार बटि=कोटद्वार से | डाक से चिट्ठी भेजी=डाक से चिट्ठी भेजी",
        [{"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "काकी ने चमोली के जल संस्थान में रसीद से पानी का बिल भरा।",
        "काकी न चमोली मा रसीद से पाणी कु बिल भरो।",
        "kākī na chamolī mā rasīd se pāṇī ku bil bharo.",
        "ka-ki na cha-mo-li ma ra-sid se pa-ni ku bill bha-ro",
        "काकी न=चाची ने | चमोली मा=चमोली में | रसीद से पाणी कु बिल भरो=रसीद से पानी का बिल भरा",
        [{"surface": "चमोली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दाजु ने जोशीमठ के बिजली घर में चेक से बिजली का बिल चुकाया।",
        "दाजुन जोशीमठ मा चेक से बिजली कु बिल दियो।",
        "dājun joshīmaṭh mā chek se bijalī ku bil diyo.",
        "da-jun jo-shi-math ma cheque se bij-li ku bill di-yo",
        "दाजुन=बड़े भाई ने | जोशीमठ मा=जोशीमठ में | चेक से बिजली कु बिल दियो=चेक से बिजली का बिल दिया",
        [{"surface": "जोशीमठ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दिदी ने अपने मोबाइल फोन से सरकारी योजना का फार्म भरा।",
        "दिदीन मोबाइल से सरकारी योजना कु फार्म भरो।",
        "didīn mobāil se sarakārī yojanā ku phārm bharo.",
        "di-din mo-bile se sar-ka-ri yoj-na ku form bha-ro",
        "दिदीन=बड़ी बहन ने | मोबाइल से=मोबाइल से | सरकारी योजना कु फार्म भरो=योजना का फार्म भरा",
        []
    ),
    (
        "भुली ने कंप्यूटर के कीबोर्ड से मतदाता सूची में नाम ढूंढा।",
        "भुलीन कंप्यूटर से वोटर लिस्ट मा नौं खोजो।",
        "bhulīn kaṃpyūṭar se voṭar lisṭ mā nauṃ khojo.",
        "bhu-lin com-pu-ter se vo-ter list ma naun kho-jo",
        "भुलीन=छोटी बहन ने | कंप्यूटर से=कंप्यूटर से | वोटर लिस्ट मा नौं खोजो=मतदाता सूची में नाम ढूंढा",
        []
    ),
    (
        "भैणि ने आवेदन पत्र पर चिपकाने के लिए गोंद से फोटो लगाई।",
        "भैणिन गोंद से कागज पर फोटो लगै।",
        "bhaiṇin goṃd se kāgaj par phoṭo lagai.",
        "bhai-nin gond se ka-gaj par pho-to la-gai",
        "भैणिन=बहन ने | गोंद से=गोंद से | कागज पर फोटो लगै=कागज पर फोटो लगाई",
        []
    ),
    (
        "लड़के ने लोहे के कुदाल से सड़क किनारे गड्ढा खोदा।",
        "नौनु न कुदाल से सड़क छेड़ा गड्ढा खोद्यो।",
        "naunu na kudāl se saṛak chheṛā gaḍḍhā khodyo.",
        "nau-nu na ku-dal se sa-dak chhe-da gad-dha khod-yo",
        "नौनु न=लड़के ने | कुदाल से=कुदाल से | सड़क छेड़ा गड्ढा खोद्यो=सड़क किनारे गड्ढा खोदा",
        []
    ),
    (
        "लड़की ने रंगीन धागे से सरकारी फाइलों का बंडल बांधा।",
        "नौनी न धागा से फाइल बाँधी।",
        "naunī na dhāgā se phāil bā~dhī.",
        "nau-ni na dha-ga se file ban-dhi",
        "नौनी न=लड़की ने | धागा से=धागे से | फाइल बाँधी=फाइल बांधी",
        []
    ),
    (
        "महिला ने लोहे की कैंची से सरकारी रिबन काटकर सड़क खोली।",
        "औरतन कैंची से फीतो काटिक सड़क खोली।",
        "auratan kaiṃchī se phīto kāṭik saṛak kholī.",
        "au-rat-an kain-chi se phi-to ka-tik sa-dak kho-li",
        "औरतन=महिला ने | कैंची से=कैंची से | फीतो काटिक सड़क खोली=फीता काटकर सड़क खोली",
        []
    ),
    (
        "पुरुष ने पक्की रस्सी से सड़क किनारे रुका हुआ खंभा बांधा।",
        "मनखि न जेवड़ी से खम्बा बाँध्यो।",
        "manakhi na jevaṛī se khambā bā~dhyo.",
        "man-khi na jew-di se kham-ba ban-dhyo",
        "मनखि न=पुरुष ने | जेवड़ी से=रस्सी से | खम्बा बाँध्यो=खंभा बांधा",
        []
    ),
    (
        "चाचा ने जीप की मदद से गांव का भारी ट्रांसफार्मर खींचा।",
        "चाचा न जीप से ट्रांसफार्मर खिंच्यो।",
        "chāchā na jīp se ṭrāṃsaphārmar khiṃchyo.",
        "cha-cha na jeep se trans-for-mer khinch-yo",
        "चाचा न=चाचा ने | जीप से=जीप से | ट्रांसफार्मर खिंच्यो=ट्रांसफार्मर खींचा",
        []
    ),
    (
        "चाची ने बिजली के हीटर से ठंड में पंचायत भवन गरम किया।",
        "चाची न हीटर से कमरो तातो करे।",
        "chāchī na hīṭar se kamaro tāto kare.",
        "cha-chi na hea-ter se kam-ro ta-to ka-re",
        "चाची न=चाची ने | हीटर से=हीटर से | कमरो तातो करे=कमरा गरम किया",
        []
    ),
    (
        "रावत ने कोटद्वार के अस्पताल में एंबुलेंस से मरीज पहुंचाया।",
        "रावत न एम्बुलेंस से बिमार तैं अस्पताल पहुँचै।",
        "rāvat na embuleṃs se bimār taiṃ aspatāl pau~chhai.",
        "ra-wat na am-bu-lance se bi-mar tain as-pa-tal paun-chhai",
        "रावत=रावत | न=ने | एम्बुलेंस से=एंबुलेंस से | बिमार तैं अस्पताल पहुँचै=मरीज को अस्पताल पहुंचाया",
        [{"surface": "रावत", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बिष्ट ने चमोली के थाने में वायरलेस सेट से संदेश भेजा।",
        "बिष्ट न चमोली मा वायरलेस से संदेश भेज्यो।",
        "biṣṭ na chamolī mā vāyarlas se saṃdesh bhejyo.",
        "bisht na cha-mo-li ma wire-less se san-desh bhej-yo",
        "बिष्ट=बिष्ट | न=ने | चमोली मा=चमोली में | वायरलेस से संदेश भेज्यो=वायरलेस से संदेश भेजा",
        [
            {"surface": "बिष्ट", "type": "person", "copied_verbatim": True},
            {"surface": "चमोली", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "पंवार ने जोशीमठ में स्नो कटर मशीन से बर्फ साफ की।",
        "पंवार न जोशीमठ मा मशीन से हिउँ साफ करे।",
        "paṃvār na joshīmaṭh mā mashīn se hiu~ sāph kare.",
        "pan-war na jo-shi-math ma ma-chine se hi-un saf ka-re",
        "पंवार=पंवार | न=ने | जोशीमठ मा=जोशीमठ में | मशीन से हिउँ साफ करे=मशीन से बर्फ साफ की",
        [
            {"surface": "पंवार", "type": "person", "copied_verbatim": True},
            {"surface": "जोशीमठ", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "इंजीनियर ने लोहे के मीटर फीते से सड़क की चौड़ाई मापी।",
        "इंजीनियर न फीता से सड़क नापी।",
        "iṃjīniyar na phītā se saṛak nāpī.",
        "en-gi-neer na fita se sa-dak na-pi",
        "इंजीनियर न=इंजीनियर ने | फीता से=फीते से | सड़क नापी=सड़क नापी",
        []
    ),
    (
        "ठेकेदार ने तारकोल से नई पक्की सड़क का डामरीकरण किया।",
        "ठेकेदार न तारकोल से सड़क बणै।",
        "ṭhekedār na tārakol se saṛak baṇai.",
        "the-ke-dar na tar-col se sa-dak ba-nai",
        "ठेकेदार न=ठेकेदार ने | तारकोल से=तारकोल से | सड़क बणै=सड़क बनाई",
        []
    ),
    (
        "फॉरेस्टर ने लोहे के हथौड़े से लकड़ी पर सरकारी निशान लगाया।",
        "फॉरेस्टर न हथौड़ा से काठ पर निशान लगै।",
        "phŏresṭar na hathauṛā se kāṭh par nishān lagai.",
        "fo-res-ter na ha-thau-da se kath par ni-shan la-gai",
        "फॉरेस्टर न=फॉरेस्टर ने | हथौड़ा से=हथौड़े से | काठ पर निशान लगै=लकड़ी पर निशान लगाया",
        []
    ),
    (
        "ग्राम विकास अधिकारी ने लैपटॉप से मनरेगा के आंकड़े दर्ज किए।",
        "अधिकारी न कंप्यूटर से काम कु हिसाब लिख्यो।",
        "adhikārī na kaṃpyūṭar se kām ku hisāb likhyo.",
        "a-dhi-ka-ri na com-pu-ter se kam ku hi-sab likh-yo",
        "अधिकारी न=अधिकारी ने | कंप्यूटर से=कंप्यूटर से | काम कु हिसाब लिख्यो=काम का हिसाब लिखा",
        []
    ),
    (
        "स्वास्थ्य कार्यकर्ता ने थर्मामीटर से रोगी के शरीर का तापमान जांचा।",
        "कार्यकर्ता न थर्मामीटर से बुखार जांची।",
        "kāryakartā na tharmāmīṭar se bukhār jāṃchī.",
        "kar-ya-kar-ta na ther-mo-me-ter se bu-khar jan-chi",
        "कार्यकर्ता न=कार्यकर्ता ने | थर्मामीटर से=थर्मामीटर से | बुखार जांची=बुखार जांचा",
        []
    ),
    (
        "काका ने कोटद्वार के बैंक में एटीएम कार्ड से पैसे निकाले।",
        "काका न कोटद्वार मा कार्ड से टका निकालिन।",
        "kākā na koṭadvār mā kārḍ se ṭakā nikālin.",
        "ka-ka na kot-dwar ma card se ta-ka ni-ka-lin",
        "काका न=चाचा ने | कोटद्वार मा=कोटद्वार में | कार्ड से टका निकालिन=कार्ड से पैसे निकाले",
        [{"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "काकी ने चमोली के अस्पताल में आधार कार्ड से अपना पंजीकरण कराया।",
        "काकी न चमोली मा कार्ड से पर्ची कटै।",
        "kākī na chamolī mā kārḍ se parchī kaṭai.",
        "ka-ki na cha-mo-li ma card se par-chi ka-tai",
        "काकी न=चाची ने | चमोली मा=चमोली में | कार्ड से पर्ची कटै=कार्ड से पर्ची कटवाई",
        [{"surface": "चमोली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दाजु ने जोशीमठ के तहसील कार्यालय में शपथ पत्र से काम पूरा किया।",
        "दाजुन जोशीमठ मा शपथ पत्र से काम पूरो करे।",
        "dājun joshīmaṭh mā shapath patr se kām pūro kare.",
        "da-jun jo-shi-math ma sha-path pat-ra se kam pu-ro ka-re",
        "दाजुन=बड़े भाई ने | जोशीमठ मा=जोशीमठ में | शपथ पत्र से काम पूरो करे=शपथ पत्र से काम पूरा किया",
        [{"surface": "जोशीमठ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दिदी ने राशन कार्ड से सरकारी सस्ते गल्ले की दुकान से चावल लिया।",
        "दिदीन राशन कार्ड से चांवाळ ल्हीनी।",
        "didīn rāshan kārḍ se chāṃvāḷ lhīnī.",
        "di-din ra-shan card se chan-wal lhi-ni",
        "दिदीन=बड़ी बहन ने | राशन कार्ड से=राशन कार्ड से | चांवाळ ल्हीनी=चावल लिए",
        []
    ),
    (
        "लड़के ने साइकिल से सरकारी सूचना पत्र गांव में पहुंचाया।",
        "नौनु न साइकिल से चिट्ठी गौं पहुँचै।",
        "naunu na sāikil se chiṭṭhī gauṃ pau~chhai.",
        "nau-nu na cy-cle se chit-thi gaun paun-chhai",
        "नौनु न=लड़के ने | साइकिल से=साइकिल से | चिट्ठी गौं पहुँचै=चिट्ठी गांव पहुंचाई",
        []
    ),
    (
        "लड़की ने कलम से सरकारी फॉर्म पर अपने हस्ताक्षर किए।",
        "नौनी न कलम से फॉर्म पर दस्तखत करिन।",
        "naunī na kalam se phŏrm par dastakhat karin.",
        "nau-ni na ka-lam se form par das-ta-khat ka-rin",
        "नौनी न=लड़की ने | कलम से=कलम से | फॉर्म पर दस्तखत करिन=फॉर्म पर हस्ताक्षर किए",
        []
    ),
    (
        "महिला ने बैंक पासबुक से अपने खाते का बैलेंस जाँचा।",
        "औरतन पासबुक से खातो जांची।",
        "auratan pāsabuk se khāto jāṃchī.",
        "au-rat-an pass-book se kha-to jan-chi",
        "औरतन=महिला ने | पासबुक से=पासबुक से | खातो जांची=खाता जांचा",
        []
    ),
    (
        "पुरुष ने लोहे के सरिए से भारी पत्थर सड़क से हटाया।",
        "मनखि न सबळ से पाथर हटै।",
        "manakhi na sabaḷ se pāthar haṭai.",
        "man-khi na sa-bal se pa-thar ha-tai",
        "मनखि न=पुरुष ने | सबळ से=सब्बल से | पाथर हटै=पत्थर हटाया",
        []
    ),
    (
        "रावत ने कोटद्वार के डाकघर में रजिस्ट्री से जरूरी कागजात भेजे।",
        "रावत न कोटद्वार मा रजिस्ट्री से कागज भेजिन।",
        "rāvat na koṭadvār mā rajisṭrī se kāgaj bhejin.",
        "ra-wat na kot-dwar ma re-gis-try se ka-gaj bhej-in",
        "रावत=रावत | न=ने | कोटद्वार मा=कोटद्वार में | रजिस्ट्री से कागज भेजिन=रजिस्ट्री से कागजात भेजे",
        [
            {"surface": "रावत", "type": "person", "copied_verbatim": True},
            {"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "बिष्ट ने चमोली के ब्लॉक कार्यालय में आवेदन से शिकायत दर्ज कराई।",
        "बिष्ट न चमोली मा अर्जी से शिकायत करी।",
        "biṣṭ na chamolī mā arjī se shikāyat karī.",
        "bisht na cha-mo-li ma ar-ji se shi-ka-yat ka-ri",
        "बिष्ट=बिष्ट | न=ने | चमोली मा=चमोली में | अर्जी से शिकायत करी=आवेदन से शिकायत दर्ज कराई",
        [
            {"surface": "बिष्ट", "type": "person", "copied_verbatim": True},
            {"surface": "चमोली", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "पंवार ने जोशीमठ के अस्पताल में एंबुलेंस से दवाइयां मंगवाईं।",
        "पंवार न जोशीमठ मा गाड़ी से ओखती मंग्वैं।",
        "paṃvār na joshīmaṭh mā gāṛī se okhatī maṃgvaiṃ.",
        "pan-war na jo-shi-math ma ga-di se okh-ti mang-wain",
        "पंवार=पंवार | न=ने | जोशीमठ मा=जोशीमठ में | गाड़ी से ओखती मंग्वैं=गाड़ी से दवाइयां मंगवाईं",
        [
            {"surface": "पंवार", "type": "person", "copied_verbatim": True},
            {"surface": "जोशीमठ", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "अमीन ने लोहे के तवे से सरकारी जमीन का नक्शा उतारा।",
        "अमीन न तवा से नक्शा उतारो।",
        "amīn na tavā se nakshā utāro.",
        "a-min na ta-wa se nak-sha ut-ro",
        "अमीन न=अमीन ने | तवा से=तवे से | नक्शा उतारो=नक्शा उतारा",
        []
    ),
    (
        "प्रशासन ने लाठी से अनियंत्रित भीड़ को पीछे हटाया।",
        "प्रशासन न लाठी से भीड़ पछाड़ी करी।",
        "prashāsan na lāṭhī se bhīṛ pachhāṛī karī.",
        "pra-sha-san na la-thi se bhid pa-chha-di ka-ri",
        "प्रशासन न=प्रशासन ने | लाठी से=लाठी से | भीड़ पछाड़ी करी=भीड़ पीछे हटाई",
        []
    ),
    (
        "अग्निशामक दल ने पानी की तेज धार से आग बुझाई।",
        "दल न पाणी से आग बुझै।",
        "dal na pāṇī se āg bujhai.",
        "dal na pa-ni se ag buj-hai",
        "दल न=दल ने | पाणी से=पानी से | आग बुझै=आग बुझाई",
        []
    ),
    (
        "नागरिक ने शिकायत पेटी के माध्यम से अपनी समस्या बताई।",
        "मनखि न पेटी से अपणी बात बोली।",
        "manakhi na peṭī se apaṇī bāt bolī.",
        "man-khi na pe-ti se ap-ni bat bo-li",
        "मनखि न=नागरिक ने | पेटी से=पेटी से | अपणी बात बोली=अपनी बात कही",
        []
    ),
    (
        "डाकिए ने साइकिल के पैडल से पहाड़ी रास्ते तय किए।",
        "डाकिया न साइकिल से बाटो काटो।",
        "ḍākiyā na sāikil se bāṭo kāṭo.",
        "da-ki-ya na cy-cle se ba-to ka-to",
        "डाकिया न=डाकिए ने | साइकिल से=साइकिल से | बाटो काटो=रास्ता तय किया",
        []
    ),
    (
        "वकील ने कानूनी किताब से महत्वपूर्ण धारा का हवाला दिया।",
        "वकील न पोथी से कानून की बात बोली।",
        "vakīl na pothī se kānūn kī bāt bolī.",
        "va-kil na po-thi se ka-nun ki bat bo-li",
        "वकील न=वकील ने | पोथी से=किताब से | कानून की बात बोली=कानून की बात कही",
        []
    ),
    (
        "न्यायाधीश ने हथौड़े की चोट से अदालत में शांति बनाई।",
        "जज न हथौड़ी से अदालत मा शांति बणै।",
        "jaj na hathauṛī se adālat mā shāṃti baṇai.",
        "judge na ha-thau-di se a-da-lat ma shan-ti ba-nai",
        "जज न=जज ने | हथौड़ी से=हथौड़ी से | अदालत मा शांति बणै=अदालत में शांति बनाई",
        []
    ),
    (
        "पुलिस ने बैरिकेड से मुख्य चौराहे का यातायात नियंत्रित किया।",
        "पुलिस न बैरिकेड से गाड़ियां रोकीन।",
        "pulis na bairīkeḍ se gāṛiyāṃ rokīn.",
        "po-lice na bar-ri-cade se ga-di-yan ro-kin",
        "पुलिस न=पुलिस ने | बैरिकेड से=बैरिकेड से | गाड़ियां रोकीन=गाड़ियां रोकीं",
        []
    ),
    (
        "जनता ने मतदान के अधिकार से योग्य प्रत्याशी को चुना।",
        "जनता न वोट से बढ़िया नेता चुन्यो।",
        "janatā na voṭ se baṛhiyā netā chunyo.",
        "jan-ta na vote se badh-i-ya ne-ta chun-yo",
        "जनता न=जनता ने | वोट से=वोट से | बढ़िया नेता चुन्यो=अच्छा नेता चुना",
        []
    )
]

# 50 pairs for C-INSTRUMENTAL-SE-N-02
# domain: festivals_religion, register: formal_written, length: medium_7_14
# construction: instrumental_se_n (Instrument/means)
DATA_C3 = [
    (
        "पुजारी ने शुद्ध गंगाजल से भगवान शिव का अभिषेक किया।",
        "पंडित न गंगाजळ से शिव जी कु अभिषेक करे।",
        "paṃḍit na gaṃgājaḷ se shiv jī ku abhisheka kare.",
        "pan-dit na gan-ga-jal se shiv ji ku a-bhi-shek ka-re",
        "पंडित न=पुजारी ने | गंगाजळ से=गंगाजल से | शिव जी कु अभिषेक करे=शिव जी का अभिषेक किया",
        []
    ),
    (
        "महिलाओं ने गेंदे के पीले फूलों से मंदिर का मुख्य द्वार सजाया।",
        "औरतों न फूलां से मंदिर कु फाटक सजै।",
        "auratoṃ na phūlāṃ se maṃdir ku phāṭak sajai.",
        "au-ra-ton na phu-lan se man-dir ku pha-tak sa-gai",
        "औरतों न=महिलाओं ने | फूलां से=फूलों से | मंदिर कु फाटक सजै=मंदिर का द्वार सजाया",
        []
    ),
    (
        "ढोल वादक ने पारंपरिक ताल से देवताओं का आह्वान किया।",
        "ढोल वाळा न ताल से देवता तैं बुलै।",
        "ḍhol vāḷā na tāl se devatā taiṃ bulai.",
        "dhol va-la na tal se dev-ta tain bu-lai",
        "ढोल वाळा न=ढोल वादक ने | ताल से=ताल से | देवता तैं बुलै=देवताओं को बुलाया",
        []
    ),
    (
        "रावत जी ने सुगंधित चंदन से देवी की मूर्ति पर तिलक लगाया।",
        "रावत जी न चंदन से देवी की मूर्ति पर टीको लगै।",
        "rāvat jī na chaṃdan se devī kī mūrti par ṭīko lagai.",
        "ra-wat ji na chan-dan se de-vi ki mur-ti par ti-ko la-gai",
        "रावत=रावत | जी न=जी ने | चंदन से=चंदन से | देवी की मूर्ति पर टीको लगै=मूर्ति पर तिलक लगाया",
        [{"surface": "रावत", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बिष्ट जी ने मिट्टी के दीयों से संपूर्ण मंदिर प्रांगण जगमगाया।",
        "बिष्ट जी न दीया से मंदिर कु चौक जगमग करे।",
        "biṣṭ jī na dīyā se maṃdir ku chauk jagamag kare.",
        "bisht ji na di-ya se man-dir ku chauk jag-mag ka-re",
        "बिष्ट=बिष्ट | जी न=जी ने | दीया से=दीयों से | मंदिर कु चौक जगमग करे=मंदिर का आंगन जगमगाया",
        [{"surface": "बिष्ट", "type": "person", "copied_verbatim": True}]
    ),
    (
        "पंवार जी ने पवित्र मंत्रों से हवन कुंड में आहुति दी।",
        "पंवार जी न मंत्रां से हवन मा आहुति दीनी।",
        "paṃvār jī na maṃtrāṃ se havan mā āhuti dīnī.",
        "pan-war ji na man-tran se ha-wan ma a-hu-ti di-ni",
        "पंवार=पंवार | जी न=जी ने | मंत्रां से=मंत्रों से | हवन मा आहुति दीनी=हवन में आहुति दी",
        [{"surface": "पंवार", "type": "person", "copied_verbatim": True}]
    ),
    (
        "काका जी ने पीतल की बड़ी घंटी से मंदिर में आरती शुरू की।",
        "काका जी न घंटी से मंदिर मा आरती करी।",
        "kākā jī na ghaṃṭī se maṃdir mā āratī karī.",
        "ka-ka ji na ghan-ti se man-dir ma aar-ti ka-ri",
        "काका जी न=चाचा जी ने | घंटी से=घंटी से | मंदिर मा आरती करी=मंदिर में आरती की",
        []
    ),
    (
        "काकी जी ने तांबे के लोटे से सूर्य देव को अर्घ्य देकर जल बहाया।",
        "काकी जी न लोटा से सूरज तैं पाणी बगै।",
        "kākī jī na loṭā se sūraj taiṃ pāṇī bagai.",
        "ka-ki ji na lo-ta se su-raj tain pa-ni ba-gai",
        "काकी जी न=चाची जी ने | लोटा से=लोटे से | सूरज तैं पाणी बगै=सूर्य देव को जल बहाया",
        []
    ),
    (
        "दाजु ने डमरू की तेज ध्वनि से शिवरात्रि का उत्सव मनाया।",
        "दाजुन डमरू से उत्सव मणै।",
        "dājun ḍamarū se utsav maṇai.",
        "da-jun dam-ru se ut-sav ma-nai",
        "दाजुन=बड़े भाई ने | डमरू से=डमरू से | उत्सव मणै=उत्सव मनाया",
        []
    ),
    (
        "दिदी ने लाल कुमकुम से पूजा की थाली सुंदर सजाई।",
        "दिदीन पिठ्यां से पूजा की थाळी सजै।",
        "didīn piṭhyāṃ se pūjā kī thāḷī sajai.",
        "di-din pith-yan se pu-ja ki tha-li sa-gai",
        "दिदीन=बड़ी बहन ने | पिठ्यां से=कुमकुम से | पूजा की थाळी सजै=पूजा की थाली सजाई",
        []
    ),
    (
        "भुली ने लाल बुरांश के फूलों से देवी का सुंदर श्रृंगार किया।",
        "भुलीन बुरांश का फूलां से देवी कु श्रृंगार करे।",
        "bhulīn burāṃsh kā phūlāṃ se devī ku shṛṃgār kare.",
        "bhu-lin bu-ransh ka phu-lan se de-vi ku shring-ar ka-re",
        "भुलीन=छोटी बहन ने | बुरांश का फूलां से=बुरांश के फूलों से | देवी कु श्रृंगार करे=देवी का श्रृंगार किया",
        []
    ),
    (
        "भैणि ने शुद्ध आटे से मीठा रोट और अरसा प्रसाद के लिए बनाया।",
        "भैणिन आटा से रोट अर अरसा बणै।",
        "bhaiṇin āṭā se roṭ ar arasā baṇai.",
        "bhai-nin a-ta se rot ar ar-sa ba-nai",
        "भैणिन=बहन ने | आटा से=आटे से | रोट अर अरसा बणै=रोट और अरसा बनाया",
        []
    ),
    (
        "दादा जी ने सफेद शंख से मंगलाचरण की पवित्र ध्वनि बजाई।",
        "दादा जी न शंख से शंखनाद करे।",
        "dādā jī na shaṃkh se shaṃkhanād kare.",
        "da-da ji na shankh se shankh-nad ka-re",
        "दादा जी न=दादा जी ने | शंख से=शंख से | शंखनाद करे=शंख ध्वनि बजाई",
        []
    ),
    (
        "दादी जी ने शुद्ध सूत की बाती से अखंड ज्योति प्रज्वलित की।",
        "दादी न बाती से अखंड दीयो बाल्यो।",
        "dādī na bātī se akhaṃḍ dīyo bālyo.",
        "da-di na ba-ti se a-khand di-yo bal-yo",
        "दादी न=दादी ने | बाती से=बाती से | अखंड दीयो बाल्यो=अखंड दीया जलाया",
        []
    ),
    (
        "बुबा जी ने धूप-दीप से कुलदेवता की विधिपूर्वक पूजा-अर्चना की।",
        "बुबा जी न धूप से देवता की पूजा करी।",
        "bubā jī na dhūp se devatā kī pūjā karī.",
        "bu-ba ji na dhup se dev-ta ki pu-ja ka-ri",
        "बुबा जी न=पिता जी ने | धूप से=धूप से | देवता की पूजा करी=देवता की पूजा की",
        []
    ),
    (
        "ब्वै जी ने भीगे चावल से पारंपरिक पिठ्यां का सुंदर तिलक बनाया।",
        "ब्वै जी न चांवाळ से पिठ्यां बणै।",
        "bwai jī na chāṃvāḷ se piṭhyāṃ baṇai.",
        "bwai ji na chan-wal se pith-yan ba-nai",
        "ब्वै जी न=माँ जी ने | चांवाळ से=चावल से | पिठ्यां बणै=तिलक बनाया",
        []
    ),
    (
        "लड़के ने बड़े दमाऊं से उत्सव में जोशीली ताल बजाई।",
        "नौनु न दमौं से ताल बजै।",
        "naunu na damauṃ se tāl bajai.",
        "nau-nu na da-maun se tal ba-gai",
        "नौनु न=लड़के ने | दमौं से=दमाऊं से | ताल बजै=ताल बजाई",
        []
    ),
    (
        "लड़की ने रंगोली के चूर्ण से घर के आंगन में सुंदर चौक बनाया।",
        "नौनी न रंग से चौक मा ऐपण बणै।",
        "naunī na raṃg se chauk mā aipaṇ baṇai.",
        "nau-ni na rang se chauk ma ai-pan ba-nai",
        "नौनी न=लड़की ने | रंग से=रंग से | चौक मा ऐपण बणै=आंगन में ऐपण बनाया",
        []
    ),
    (
        "महिला ने केले के पत्तों से भगवान के लिए सुंदर मंडप सजाया।",
        "औरतन पत्तों से मंडप सजै।",
        "auratan pattoṃ se maṃḍap sajai.",
        "au-rat-an pat-ton se man-dap sa-gai",
        "औरतन=महिला ने | पत्तों से=पत्तों से | मंडप सजै=मंडप सजाया",
        []
    ),
    (
        "पुरुष ने बांस की छड़ियों से देवताओं की सुंदर डोली तैयार की।",
        "मनखि न बांस से डोली बणै।",
        "manakhi na bāṃs se ḍolī baṇai.",
        "man-khi na bans se do-li ba-nai",
        "मनखि न=पुरुष ने | बांस से=बांस से | डोली बणै=डोली बनाई",
        []
    ),
    (
        "चाचा ने कोटद्वार के सिद्धबली मंदिर में नारियल से भोग लगाया।",
        "चाचा न कोटद्वार मा नारियल से पूजा करी।",
        "chāchā na koṭadvār mā nāriyal se pūjā karī.",
        "cha-cha na kot-dwar ma na-ri-yal se pu-ja ka-ri",
        "चाचा न=चाचा ने | कोटद्वार मा=कोटद्वार में | नारियल से पूजा करी=नारियल से पूजा की",
        [{"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "चाची ने चमोली के अनुसूया मंदिर में सरसों के तेल से दीया जलाया।",
        "चाची न चमोली मा तेल से दीयो बाल्यो।",
        "chāchī na chamolī mā tel se dīyo bālyo.",
        "cha-chi na cha-mo-li ma tel se di-yo bal-yo",
        "चाची न=चाची ने | चमोली मा=चमोली में | तेल से दीयो बाल्यो=तेल से दीया जलाया",
        [{"surface": "चमोली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "रावत ने जोशीमठ के नृसिंह मंदिर में तुलसी दल से भगवान की अर्चना की।",
        "रावत न जोशीमठ मा तुलसी से पूजा करी।",
        "rāvat na joshīmaṭh mā tulasī se pūjā karī.",
        "ra-wat na jo-shi-math ma tul-si se pu-ja ka-ri",
        "रावत=रावत | न=ने | जोशीमठ मा=जोशीमठ में | तुलसी से पूजा करी=तुलसी से पूजा की",
        [
            {"surface": "रावत", "type": "person", "copied_verbatim": True},
            {"surface": "जोशीमठ", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "बिष्ट ने चमोली के गोपीनाथ मंदिर में धूप की सुगंध से वातावरण पवित्र किया।",
        "बिष्ट न चमोली मा धूप से पूजा करी।",
        "biṣṭ na chamolī mā dhūp se pūjā karī.",
        "bisht na cha-mo-li ma dhup se pu-ja ka-ri",
        "बिष्ट=बिष्ट | न=ने | चमोली मा=चमोली में | धूप से पूजा करी=धूप से पूजा की",
        [
            {"surface": "बिष्ट", "type": "person", "copied_verbatim": True},
            {"surface": "चमोली", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "पंवार ने कोटद्वार के देवी मंदिर में लाल चुनरी से माता का वंदन किया।",
        "पंवार न कोटद्वार मा चुनरी से माता की पूजा करी।",
        "paṃvār na koṭadvār mā chunarī se mātā kī pūjā karī.",
        "pan-war na kot-dwar ma chun-ri se ma-ta ki pu-ja ka-ri",
        "पंवार=पंवार | न=ने | कोटद्वार मा=कोटद्वार में | चुनरी से माता की पूजा करी=चुनरी से माता की पूजा की",
        [
            {"surface": "पंवार", "type": "person", "copied_verbatim": True},
            {"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "भक्तों ने गंगाजल की धार से शिवलिंग का पवित्र स्नान कराया।",
        "भक्तों न पाणी से शिव जी तैं न्हवै।",
        "bhaktoṃ na pāṇī se shiv jī taiṃ nhavai.",
        "bhak-ton na pa-ni se shiv ji tain nha-wai",
        "भक्तों न=भक्तों ने | पाणी से=जल से | शिव जी तैं न्हवै=शिव जी को स्नान कराया",
        []
    ),
    (
        "पुरोहित ने मौली के लाल धागे से यजमान की कलाई पर रक्षा सूत्र बांधा।",
        "पंडित न धागा से रक्षा सूत्र बाँध्यो।",
        "paṃḍit na dhāgā se rakṣā sūtr bā~dhyo.",
        "pan-dit na dha-ga se rak-sha sut-ra ban-dhyo",
        "पंडित न=पुरोहित ने | धागा से=धागे से | रक्षा सूत्र बाँध्यो=रक्षा सूत्र बांधा",
        []
    ),
    (
        "ग्रामवासियों ने ढोल-दमाऊं की गूंज से मेले का भव्य शुभारंभ किया।",
        "मनखियों न ढोल-दमौं से मेलो शुरू करे।",
        "manakhiyoṃ na ḍhol-damauṃ se melo shurū kare.",
        "man-khi-yon na dhol-da-maun se me-lo shu-ru ka-re",
        "मनखियों न=ग्रामीणों ने | ढोल-दमौं से=ढोल-दमाऊं से | मेलो शुरू करे=मेला शुरू किया",
        []
    ),
    (
        "साधु ने भस्म के लेप से अपने शरीर का श्रृंगार किया।",
        "साधु न भभूत से श्रृंगार करे।",
        "sādhu na bhabhūt se shṛṃgār kare.",
        "sa-dhu na bha-bhut se shring-ar ka-re",
        "साधु न=साधु ने | भभूत से=भस्म से | श्रृंगार करे=श्रृंगार किया",
        []
    ),
    (
        "पुजारी ने कपूर की लौ से भगवान की भव्य महाआरती संपन्न की।",
        "पंडित न कपूर से आरती करी।",
        "paṃḍit na kapūr se āratī karī.",
        "pan-dit na ka-pur se aar-ti ka-ri",
        "पंडित न=पुजारी ने | कपूर से=कपूर से | आरती करी=आरती की",
        []
    ),
    (
        "काका ने कोटद्वार के मंदिर में पीतल की थाली से भोग परोसा।",
        "काका न कोटद्वार मा थाळी से भोग लगै।",
        "kākā na koṭadvār mā thāḷī se bhog lagai.",
        "ka-ka na kot-dwar ma tha-li se bhog la-gai",
        "काका न=चाचा ने | कोटद्वार मा=कोटद्वार में | थाळी से भोग लगै=थाली से भोग लगाया",
        [{"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "काकी ने चमोली के शीतला माता मंदिर में हलवे से भोग लगाया।",
        "काकी न चमोली मा हलवा से भोग लगै।",
        "kākī na chamolī mā halavā se bhog lagai.",
        "ka-ki na cha-mo-li ma hal-wa se bhog la-gai",
        "काकी न=चाची ने | चमोली मा=चमोली में | हलवा से भोग लगै=हलवे से भोग लगाया",
        [{"surface": "चमोली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दाजु ने जोशीमठ में पवित्र गदा से बुराई के प्रतीक का दहन किया।",
        "दाजुन जोशीमठ मा गदा से रावण मारो।",
        "dājun joshīmaṭh mā gadā se rāvaṇ māro.",
        "da-jun jo-shi-math ma ga-da se ra-wan ma-ro",
        "दाजुन=बड़े भाई ने | जोशीमठ मा=जोशीमठ में | गदा से रावण मारो=गदा से रावण मारा",
        [{"surface": "जोशीमठ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दिदी ने कुमकुम और अक्षत से देवताओं को नमन किया।",
        "दिदीन पिठ्यां से देवता तैं धोक दीनी।",
        "didīn piṭhyāṃ se devatā taiṃ dhok dīnī.",
        "di-din pith-yan se dev-ta tain dhok di-ni",
        "दिदीन=बड़ी बहन ने | पिठ्यां से=कुमकुम से | देवता तैं धोक दीनी=देवताओं को नमन किया",
        []
    ),
    (
        "भुली ने ताजी दूर्वा घास से गणेश जी की वंदना की।",
        "भुलीन दूब से गणेश जी की पूजा करी।",
        "bhulīn dūb se gaṇesh jī kī pūjā karī.",
        "bhu-lin dub se ga-nesh ji ki pu-ja ka-ri",
        "भुलीन=छोटी बहन ने | दूब से=दूर्वा से | गणेश जी की पूजा करी=गणेश जी की पूजा की",
        []
    ),
    (
        "भैणि ने शुद्ध घी से बने स्वाळि का नैवेद्य अर्पित किया।",
        "भैणिन स्वाळि से भगवान तैं भोग लगै।",
        "bhaiṇin svāḷi se bhagavān taiṃ bhog lagai.",
        "bhai-nin swa-li se bha-ga-wan tain bhog la-gai",
        "भैणिन=बहन ने | स्वाळि से=स्वाळि से | भगवान तैं भोग लगै=भगवान को भोग लगाया",
        []
    ),
    (
        "लड़के ने बांसुरी की मधुर तान से कृष्ण जन्मोत्सव में समां बांधा।",
        "नौनु न बांसुरी से सुंदर धुन बजै।",
        "naunu na bāṃsurī se suṃdar dhun bajai.",
        "nau-nu na ban-su-ri se sun-dar dhun ba-gai",
        "नौनु न=लड़के ने | बांसुरी से=बांसुरी से | सुंदर धुन बजै=सुंदर धुन बजाई",
        []
    ),
    (
        "लड़की ने ताजे गेंदे के फूलों से सुंदर रंगोली सजाई।",
        "नौनी न फूलां से सुंदर रंगोली सजै।",
        "naunī na phūlāṃ se suṃdar raṃgolī sajai.",
        "nau-ni na phu-lan se sun-dar ran-go-li sa-gai",
        "नौनी न=लड़की ने | फूलां से=फूलों से | सुंदर रंगोली सजै=रंगोली सजाई",
        []
    ),
    (
        "महिला ने शुद्ध जौ के बीजों से हरियाली का पात्र तैयार किया।",
        "औरतन जौ से हरियाली बोई।",
        "auratan jau se hariyālī boī.",
        "au-rat-an jau se har-i-ya-li bo-i",
        "औरतन=महिला ने | जौ से=जौ से | हरियाली बोई=हरियाली बोई",
        []
    ),
    (
        "पुरुष ने देवदार की लकड़ी से पवित्र यज्ञवेदी का निर्माण किया।",
        "मनखि न काठ से यज्ञवेदी बणै।",
        "manakhi na kāṭh se yajñavedī baṇai.",
        "man-khi na kath se yag-ya-ve-di ba-nai",
        "मनखि न=पुरुष ने | काठ से=लकड़ी से | यज्ञवेदी बणै=यज्ञवेदी बनाई",
        []
    ),
    (
        "रावत ने कोटद्वार के आश्रम में सेवा भाव से संतों का सत्कार किया।",
        "रावत न कोटद्वार मा आदर से संतों की सेवा करी।",
        "rāvat na koṭadvār mā ādar se saṃtoṃ kī sevā karī.",
        "ra-wat na kot-dwar ma a-dar se san-ton ki se-wa ka-ri",
        "रावत=रावत | न=ने | कोटद्वार मा=कोटद्वार में | आदर से संतों की सेवा करी=आदर से संतों की सेवा की",
        [
            {"surface": "रावत", "type": "person", "copied_verbatim": True},
            {"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "बिष्ट ने चमोली के बद्रीनाथ धाम में भक्ति भाव से शीश नवाया।",
        "बिष्ट न चमोली मा श्रद्धा से धोक दीनी।",
        "biṣṭ na chamolī mā shraddhā se dhok dīnī.",
        "bisht na cha-mo-li ma shrad-dha se dhok di-ni",
        "बिष्ट=बिष्ट | न=ने | चमोली मा=चमोली में | श्रद्धा से धोक दीनी=श्रद्धा से नमन किया",
        [
            {"surface": "बिष्ट", "type": "person", "copied_verbatim": True},
            {"surface": "चमोली", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "पंवार ने जोशीमठ के कल्पवृक्ष के नीचे श्रद्धा से मन्नत मांगी।",
        "पंवार न जोशीमठ मा मन से मन्नत मांगी।",
        "paṃvār na joshīmaṭh mā man se mannat māṃgī.",
        "pan-war na jo-shi-math ma man se man-nat man-gi",
        "पंवार=पंवार | न=ने | जोशीमठ मा=जोशीमठ में | मन से मन्नत मांगी=मन से मन्नत मांगी",
        [
            {"surface": "पंवार", "type": "person", "copied_verbatim": True},
            {"surface": "जोशीमठ", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "पंडित ने काले तिलों से पितरों के निमित्त तर्पण कार्य किया।",
        "पंडित न तिल से तर्पण करे।",
        "paṃḍit na til se tarpaṇ kare.",
        "pan-dit na til se tar-pan ka-re",
        "पंडित न=पंडित ने | तिल से=तिल से | तर्पण करे=तर्पण किया",
        []
    ),
    (
        "यजमान ने शुद्ध गाय के दूध से रुद्राभिषेक संपन्न कराया।",
        "यजमान न दूध से रुद्राभिषेक करै।",
        "yajamān na dūdh se rudrābhiṣek karai.",
        "yaj-man na dudh se rud-ra-bhi-shek ka-rai",
        "यजमान न=यजमान ने | दूध से=दूध से | रुद्राभिषेक करै=रुद्राभिषेक कराया",
        []
    ),
    (
        "भक्त ने पीतल की थाली में कपूर से ज्योति सजाई।",
        "भक्त न थाळी मा कपूर से ज्योति सजै।",
        "bhakt na thāḷī mā kapūr se jyoti sajai.",
        "bhakt na tha-li ma ka-pur se jyo-ti sa-gai",
        "भक्त न=भक्त ने | थाळी मा=थाली में | कपूर से ज्योति सजै=कपूर से ज्योति सजाई",
        []
    ),
    (
        "गायकों ने पारंपरिक जागर गीतों से देवताओं की महिमा गाई।",
        "गायकों न जागर से देवता की महिमा गाई।",
        "gāyakoṃ na jāgar se devatā kī mahimā gāī.",
        "ga-ya-kon na ja-gar se dev-ta ki ma-hi-ma ga-i",
        "गायकों न=गायकों ने | जागर से=जागर से | देवता की महिमा गाई=देवता की महिमा गाई",
        []
    ),
    (
        "नर्तकों ने पारंपरिक वेशभूषा से धार्मिक मेले की शोभा बढ़ाई।",
        "नर्तकों न नौळी पोशाक से शोभा बढ़ै।",
        "nartakoṃ na nauḷī poshāk se shobhā baṛhai.",
        "nar-ta-kon na nau-li po-shak se sho-bha badh-ai",
        "नर्तकों न=नर्तकों ने | नौळी पोशाक से=नई पोशाक से | शोभा बढ़ै=शोभा बढ़ाई",
        []
    ),
    (
        "साध्वी ने रुद्राक्ष की माला से लगातार महामृत्युंजय मंत्र जपा।",
        "साध्वी न माला से मंत्र जप्यो।",
        "sādhvī na mālā se maṃtr japyo.",
        "sadh-vi na ma-la se man-tra jap-yo",
        "साध्वी न=साध्वी ने | माला से=माला से | मंत्र जप्यो=मंत्र जपा",
        []
    ),
    (
        "ग्रामीणों ने सामूहिक प्रार्थना से गांव की सुख-शांति मांगी।",
        "मनखियों न पूजा से सुख-शांति मांगी।",
        "manakhiyoṃ na pūjā se sukh-shāṃti māṃgī.",
        "man-khi-yon na pu-ja se sukh-shan-ti man-gi",
        "मनखियों न=लोगों ने | पूजा से=पूजा से | सुख-शांति मांगी=सुख-शांति मांगी",
        []
    )
]

def main():
    records = []
    seq = 1

    for hi, gbm, rom, pron, gloss, ents in DATA_C1:
        rec = {
            "id": f"V3-B24-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["postposition_ablative_origin", "copula_present"],
            "domain": "market_money",
            "register": "respectful_elder",
            "honorific_tier": "aap",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "medium",
            "source_rule": "postposition_ablative_origin",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-ABLATIVE-BATI-02",
            "batch_id": "B-24",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    for hi, gbm, rom, pron, gloss, ents in DATA_C2:
        rec = {
            "id": f"V3-B24-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["instrumental_marker_se", "copula_present"],
            "domain": "government_public",
            "register": "casual_peer",
            "honorific_tier": "none",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "medium",
            "source_rule": "instrumental_marker_se",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-INSTRUMENTAL-SE-N-01",
            "batch_id": "B-24",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    for hi, gbm, rom, pron, gloss, ents in DATA_C3:
        rec = {
            "id": f"V3-B24-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["instrumental_marker_se", "copula_present"],
            "domain": "festivals_religion",
            "register": "formal_written",
            "honorific_tier": "aap",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "medium",
            "source_rule": "instrumental_marker_se",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-INSTRUMENTAL-SE-N-02",
            "batch_id": "B-24",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    out_path = Path("data/staging/v3_candidates/B-24.raw.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(records)} records to {out_path}")

if __name__ == "__main__":
    main()
