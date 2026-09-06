#!/usr/bin/env python3
import sys, re, json
from collections import Counter
sys.path.append("scripts")
from b33_c1 import DATA_C1
from b33_c2 import DATA_C2

# Let's define enrichments for C2 and C1
enrich_c2 = {
    10: (
        "दाजु ने सीढ़ीनुमा खेत की मेड़ सुधारी। उन्होंने स्लेट पत्थर चुनकर मजबूत दीवार उठाई।",
        "दाजु न कानीदार सारि कि मेड़ सधै। उन पाथर ढुंगा चुनिक हिकमदार पुश्तो उठै।",
        "dāju na kānīdār sāri ki meṛ sadhai. un pāthar ḍhuṃgā chunik hikamadār pushto uṭhai.",
        "da-ju na sa-ri ki med sa-dhai. pa-thar dhun-ga chu-nik push-to uth-ai=दीवार उठाई",
        "दाजु न=बड़े भाई ने | मेड़ सधै=मेड़ सुधारी | पाथर ढुंगा चुनिक=स्लेट पत्थर चुनकर | पुश्तो उठै=दीवार उठाई",
        []
    ),
    13: (
        "भै ने भेड़ों के झुंड को बुग्याल में हांका। उसने शाम को सब मेमनों को बाड़े में लौटाया।",
        "भै न भेड़-बाख्रियों तैं बुग्याळ मा हाँकि। वैन संज्या तैं छांगरियों तैं खोड़ मा बौड़ै।",
        "bhai na bheṛ-bākhriyoṃ taiṃ bugyāḷ mā hāṃki. vain saṃjyā taiṃ chhāṃgariyoṃ taiṃ khoṛ mā bauṛai.",
        "bhai na bu-gyal ma han-ki. chhan-g-ri-yon tain khod ma baud-ai=बाड़े में लौटाया",
        "भै न=भाई ने | बुग्याळ मा हाँकि=बुग्याल में हांका | छांगरियों तैं=मेमनों को | खोड़ मा बौड़ै=बाड़े में लौटाया",
        []
    ),
    14: (
        "नाना जी ने हल्दी और अदरक की गांठें छांटीं। उन्होंने सूखी जड़ें काटकर बीज हेतु टोकरी में रखीं।",
        "नाना जी न हळदी अर आदि कि गांठी छांटिन। उन सुखि जड़ काटिक बीउ खातिर कंडियाळ मा राखिन।",
        "nānā jī na haḷadī ar ādi ki gāṃṭhī chhāṃṭin. un sukhi jaṛ kāṭik bīu khātir kaṃḍiyāḷ mā rākhin.",
        "na-na ji na hal-di ar a-di chhan-tin. bi-u kha-tir kan-di-yal ma rak-hin=टोकरी में रखीं",
        "नाना जी न=नाना जी ने | हळदी अर आदि=हल्दी और अदरक | गांठी छांटिन=गांठें छांटीं | बीउ खातिर=बीज हेतु | कंडियाळ मा राखिन=टोकरी में रखीं",
        []
    ),
    17: (
        "लड़की ने बछिया के सींगों पर तेल मला। वह उसे झरने पर ले जाकर शीतल जल पिला लाई।",
        "नौनि न बाछी का सींगों पर तेल मळि। उ वैतैं छाल नेड़े ल्है-जैक सीतळ जल प्याई ऐ।",
        "naunī na bāchhī kā sīṃgoṃ par tel maḷi. u vaitaiṃ chhāl neṛe lhai-jaik sītaḷ jal pyāī ai.",
        "nau-ni na sin-gon par tel ma-li. chhal ne-de lhai-jaik si-tal jal pya-i ai=जल पिला लाई",
        "नौनि न=लड़की ने | सींगों पर तेल मळि=सींगों पर तेल मला | छाल नेड़े=झरने पास | सीतळ जल प्याई ऐ=शीतल जल पिला लाई",
        []
    ),
    18: (
        "आदमी ने गैंती से पथरीली क्यारी खोदी। उसने रोड़े-पत्थर बीनकर उपजाऊ जमीन तैयार की।",
        "मनखि न गैंती सेती ढुंग्याळि क्यारी खणि। वैन रोड़-ढुंगा बीनैक मलदार भुंई त्यार करि।",
        "manakhi na gaiṃtī setī ḍhuṃgyāḷi kyārī khaṇi. vain roṛ-ḍhuṃgā bīnaik maladār bhuṃī tyār kari.",
        "man-khi na gain-ti se-ti kya-ri kha-ni. rod dhun-ga bi-naik mal-dar bhun-i tyar ka-ri=जमीन तैयार की",
        "मनखि न=आदमी ने | गैंती सेती=गैंती से | क्यारी खणि=क्यारी खोदी | रोड़-ढुंगा बीनैक=रोड़े-पत्थर बीनकर | मलदार भुंई त्यार करि=उपजाऊ जमीन तैयार की",
        []
    ),
    20: (
        "बुबा ने राजमा और गहत की फलियां तोड़ीं। उन्होंने आंगन में दरी फैलाकर दाने निकाले।",
        "बुबा न रयांस अर गौथ कि छिमी तोड़िन। उन चौंतरा मा दरी पसारिक दाणा कढ़ैन।",
        "bubā na rayāṃs ar gauth ki chhimī toṛin. un chauṃtarā mā darī pasārik dāṇā kaṛhain.",
        "bu-ba na ray-ans ar gauth chhi-mi tod-in. da-ri pa-sa-rik da-na kadh-ain=दाने निकाले",
        "बुबा न=पिता जी ने | रयांस अर गौथ=राजमा और गहत | छिमी तोड़िन=फलियां तोड़ीं | दरी पसारिक=दरी फैलाकर | दाणा कढ़ैन=दाने निकाले",
        []
    ),
    21: (
        "ब्वै ने कुट्टू और फाफर की बालियां छानीं। उसने ओखली में कूटकर पौष्टिक हलवा बनाया।",
        "ब्वै न फाफर अर चौंलाई कि बाली छानि। वैन ओखळी मा कूटिक पोष्टिक सीरो बणै।",
        "bwai na phāphar ar chauṃlāī ki bālī chhāni. vain okhaḷī mā kūṭik poṣṭik sīro baṇai.",
        "bwai na fa-far ar chaun-la-i chha-ni. okh-li ma ku-tik si-ro ba-nai=हलवा बनाया",
        "ब्वै न=माँ ने | फाफर अर चौंलाई=कुट्टू और चौलाई | बाली छानि=बालियां छानीं | कूटिक=कूटकर | सीरो बणै=हलवा बनाया",
        []
    ),
    24: (
        "काकी ने देवदार की लकड़ी की मथानी बनाई। उसने काठ के बर्तन में मट्ठा मथकर मक्खन निकाला।",
        "काकी न देबदार कि मथणी बणै। वैन ठेकी मा छाछ मथिक नौणी कढ़ि।",
        "kākī na debadār ki mathaṇī baṇai. vain ṭhekī mā chhāchh mathik nauṇī kaṛhi.",
        "ka-ki na deb-dar ki ma-th-ni ba-nai. the-ki ma chhachh ma-thik nau-ni kadh-i=मक्खन निकाला",
        "काकी न=चाची ने | देबदार कि मथणी=देवदार की मथानी | ठेकी मा=काठ के बर्तन में | मथिक=मथकर | नौणी कढ़ि=मक्खन निकाला",
        []
    ),
    26: (
        "भै ने बछड़े के खुरों की सफाई की। उसने उसे गुड़ और नमक खिलाकर दुलारा।",
        "भै न बाछा का खुर साफ करिन। वैन वैतैं गुड़ अर लूण ख्वालैक पुचकारि।",
        "bhai na bāchhā kā khur sāph karin. vain vaitaiṃ guṛ ar lūṇ khwālaik puchakāri.",
        "bhai na ba-chha ka khur saf ka-rin. gud ar lun khwa-laik puch-ka-ri=दुलारा",
        "भै न=भाई ने | खुर साफ करिन=खुर साफ किए | ख्वालैक=खिलाकर | पुचकारि=दुलारा",
        []
    ),
    27: (
        "नाना जी ने पिनालू और अरबी की क्यारियां संवारीं। उन्होंने भुरभुरी मिट्टी चढ़ाकर मेड़ बनाई।",
        "नाना जी न पिनालू कि क्यारी संवारिन। उन पोळि माटि चढ़ैक डौळ बणै।",
        "nānā jī na pinālū ki kyārī saṃvārin. un poḷi māṭi chaṛhaik ḍauḷ baṇai.",
        "na-na ji na pi-na-lu kya-ri san-va-rin. ma-ti chad-haik daul ba-nai=मेड़ बनाई",
        "नाना जी न=नाना जी ने | पिनालू कि क्यारी=पिनालू की क्यारी | संवारिन=संवारीं | चढ़ैक=चढ़ाकर | डौळ बणै=मेड़ बनाई",
        []
    ),
    33: (
        "लड़की ने वन से काफल और हिसालू के पके फल चुने। उसने कंडियाल भरकर घर की राह ली।",
        "नौनि न बण बटि काफळ अर हिसर का पाका फळ चुनिन। वैन कंडियाळ भरिक घौर कि बाट ल्ही।",
        "naunī na baṇ baṭi kāphaḷ ar hisar kā pākā phaḷ chunin. vain kaṃḍiyāḷ bharik ghaur ki bāṭ lhī.",
        "nau-ni na ka-fal ar hi-sar fa-la chu-nin. kan-di-yal bha-rik bat lhi=राह ली",
        "नौनि न=लड़की ने | काफळ अर हिसर=काफल और हिसालू | पाका फळ चुनिन=पके फल चुने | कंडियाळ भरिक=कंडियाल भरकर | बाट ल्ही=राह ली",
        []
    ),
    38: (
        "दाजु ने माल्टा और खुबानी के फल पेटियों में भरे। उन्होंने सूखी घास से ढककर गाड़ी में लदवाए।",
        "दाजु न माळ्टा अर चूळा का फळ पेटियों मा भरिन। उन सुखि घास सेती ढांकिक मोटर मा लदवैन।",
        "dāju na māḷṭā ar chūḷā kā phaḷ peṭiyoṃ mā bharin. un sukhi ghās setī ḍhāṃkik moṭar mā ladavain.",
        "da-ju na mal-ta ar chu-la fal bha-rin. ghas se-ti dhan-kik lad-vain=लदवाए",
        "दाजु न=बड़े भाई ने | माळ्टा अर चूळा=माल्टा और खुबानी | पेटियों मा भरिन=पेटियों में भरे | ढांकिक=ढककर | लदवैन=लदवाए",
        []
    ),
    39: (
        "काका ने दीवार में मधुमक्खी का नया खोखा बनाया। उन्होंने धुआं झोंककर शुद्ध शहद निकाला।",
        "काका न भींत मा मौं कु जलो बणै। उन धूवाँ झोंकिक चोखो मौं कढ़ि।",
        "kākā na bhīt mā mauṃ ku jalo baṇai. un dhūm̐vāṃ jhoṃkik chokho mauṃ kaṛhi.",
        "ka-ka na ja-lo ba-nai. dhu-van jhon-kik cho-kho maun kadh-i=शहद निकाला",
        "काका न=चाचा ने | जलो बणै=खोखा बनाया | झोंकिक=झोंककर | चोखो मौं कढ़ि=शुद्ध शहद निकाला",
        []
    ),
}

new_c2 = list(DATA_C2)
for idx, val in enrich_c2.items():
    new_c2[idx] = val

all_gbm = [r[1] for r in DATA_C1] + [r[1] for r in new_c2]
words = []
for s in all_gbm:
    words.extend(re.findall(r'[\u0900-\u0963\u0966-\u096f\u0971-\u097f\w]+', s))

c = Counter(words)
print(f"After 13 C2 enrichments: tokens={len(words)}, types={len(c)}, TTR={len(c)/len(words):.4f}")
