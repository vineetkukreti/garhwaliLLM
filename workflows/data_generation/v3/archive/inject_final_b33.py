#!/usr/bin/env python3
import sys, re, json
from pathlib import Path

sys.path.append("scripts")
from b33_c1 import DATA_C1
from b33_c2 import DATA_C2

# C1 final enrichments
c1_final = {
    71: (
        "दाजु ने लोहार की दुकान से नया दरांता खरीदा। उन्होंने पत्थर पर धार चमकाकर जंगल का रुख किया।",
        "दाजु न लुहार कि भट्टी बटि नयु दाथुळो बिसै। उन ढुंगा पर पाटो चमकैक बण कु रुख करि।",
        "dāju na luhār ki bhaṭṭī baṭi nayu dāthuḷo bisai. un ḍhuṃgā par pāṭo chamakaik baṇ ku rukh kari.",
        "da-ju na lu-har bha-ti da-thu-lo bi-sai. cha-ma-kaik rukh ka-ri=रुख किया",
        "दाजु न=बड़े भाई ने | लुहार कि भट्टी=लोहार की भट्टी | दाथुळो बिसै=दरांता खरीदा | चमकैक=चमकाकर | रुख करि=रुख किया",
        []
    ),
    74: (
        "काकी ने क्यारी से अरबी के ताजे पत्ते तोड़े। उसने बेसन लपेटकर स्वादिष्ट पतौड़ तले।",
        "काकी न क्यारी बटि पिनालू का तजा गाबा तोड़िन। वैन बेसन लपेटिक स्वादु पतोड़ तळिन।",
        "kākī na kyārī baṭi pinālū kā tajā gābā toṛin. vain besan lapeṭik svādu patoṛ taḷin.",
        "ka-ki na pi-na-lu ga-ba tod-in. be-san la-pe-tik pa-tod ta-lin=पतौड़ तले",
        "काकी न=चाची ने | गाबा तोड़िन=पत्ते तोड़े | लपेटिक=लपेटकर | पतोड़ तळिन=पतौड़ तले",
        []
    ),
    78: (
        "नाति ने शाम को माचिस की तीली सुलगाई। उसने कांच की चिमनी पोंछकर तिबारी रोशन की।",
        "नाति न संज्या बखत सलाई सुलगै। वैन कांच कि चिमनी पुंछिक तिबारी उज्याळि करि।",
        "nāti na saṃjyā bakhat salāī sulagai. vain kāṃch ki chimanī puṃchhik tibārī ujyāḷi kari.",
        "na-ti na sa-la-i sul-gai. chi-ma-ni pun-chhik uj-ya-li ka-ri=रोशन की",
        "नाति न=नाती ने | सलाई सुलगै=तीली सुलगाई | चिमनी पुंछिक=चिमनी पोंछकर | उज्याळि करि=रोशन की",
        []
    ),
}

# C2 final enrichments
c2_final = {
    41: (
        "भै ने खच्चर की काठी पर गहत की बोरियां कसीं। उसने पगडंडी नापकर बाजार का रुख किया।",
        "भै न खच्चर कि काठी पर गौथ का बोरा कसिन। वैन पैंडी नापिक बजार कु रुख करि।",
        "bhai na khachchar ki kāṭhī par gauth kā borā kasin. vain paiṃḍī nāpik bajār ku rukh kari.",
        "bhai na ka-thi par bo-ra ka-sin. na-pik rukh ka-ri=रुख किया",
        "भै न=भाई ने | काठी पर=काठी पर | बोरा कसिन=बोरियां कसीं | नापिक=नापकर | रुख करि=रुख किया",
        []
    ),
    42: (
        "नाना जी ने हजारे के पीले फूल तोड़े। उन्होंने घर के मुख्य द्वार पर तोरण बांधा।",
        "नाना जी न हजारा का प्यूळा फूल तोड़िन। उन घौर का मूल द्वार पर तोरण बाँधि।",
        "nānā jī na hajārā kā pyūḷā phūl toṛin. un ghaur kā mūl dvār par toraṇ bām̐dhi.",
        "na-na ji na ha-ja-ra fhul tod-in. to-ran ban-dhi=तोरण बांधा",
        "नाना जी न=नाना जी ने | हजारा का फूल=हजारे के फूल | तोरण बाँधि=तोरण बांधा",
        []
    ),
    43: (
        "दादी ने कद्दू के गूदे में उड़द की पीठी मिलाई। उसने धूप में स्वादिष्ट बड़ियां सुखाईं।",
        "दादी न कद्दू का गूदा मा उरद कि पीठी मिलै। वैन घाम मा स्वादु बड़ी सुकैन।",
        "dādī na kaddū kā gūdā mā urad ki pīṭhī milai. vain ghām mā svādu baṛī sukain.",
        "da-di na gu-da ma pi-thi mi-lai. ba-di su-kain=बड़ियां सुखाईं",
        "दादी न=दादी ने | गूदा मा=गूदे में | पीठी मिलै=पीठी मिलाई | बड़ी सुकैन=बड़ियां सुखाईं",
        []
    ),
    62: (
        "आदमी ने पहाड़ी ढलान पर दावानल देखा। उसने हरी झाड़ियों से पीटकर आग बुझाई।",
        "मनखि न डांडा कि ढळवा पर दावानळ देखि। वैन हरयी झाड़ी सेती पीटिक आग बुझै।",
        "manakhi na ḍāṃḍā ki ḍhaḷavā par dāvānaḷ dekhi. vain harayī jhāṛī setī pīṭik āg bujhai.",
        "man-khi na da-va-nal dek-hi. pi-tik ag bujh-ai=आग बुझाई",
        "मनखि न=आदमी ने | दावानळ देखि=दावानल देखा | पीटिक=पीटकर | आग बुझै=आग बुझाई",
        []
    ),
    68: (
        "काकी ने गधेरे से जंगली लिंगुड़ा तोड़ा। उसने सरसों के तेल में छौंककर दोपहर का भोजन तैयार किया।",
        "काकी न गधेरा बटि जंगली लिंगुड़ो तोड़ी। वैन सरस्यूं का तेल मा छौंकिक दुपहरी कु कलेवा त्यार करि।",
        "kākī na gadherā baṭi jaṃgalī liṃguṛo toṛī. vain sarasyūṃ kā tel mā chhauṃkik dupaharī ku kalevā tyār kari.",
        "ka-ki na lin-gu-do tod-i. chhaun-kik ka-le-va tyar ka-ri=भोजन तैयार किया",
        "काकी न=चाची ने | लिंगुड़ो तोड़ी=लिंगुड़ा तोड़ा | छौंकिक=छौंककर | कलेवा त्यार करि=भोजन तैयार किया",
        []
    ),
    70: (
        "नाना जी ने लोहे की खुरपी उठाई। उन्होंने क्यारी से बथुआ और मोथा उखाड़कर खेत संवारा।",
        "नाना जी न लोहा कि खुरपी उठै। उन क्यारी बटि बथुआ अर मोथो उखाड़िक सारि संवारि।",
        "nānā jī na lohā ki khurapī uṭhai. un kyārī baṭi bathuā ar motho ukhāṛik sāri saṃvāri.",
        "na-na ji na khur-pi uth-ai. bath-u-a ar mo-tho ukh-dik san-va-ri=खेत संवारा",
        "नाना जी न=नाना जी ने | खुरपी उठै=खुरपी उठाई | बथुआ अर मोथो=बथुआ और मोथा | सारि संवारि=खेत संवारा",
        []
    ),
    75: (
        "लड़के ने पहाड़ से तीखी सीटी बजाई। बकरियों के झुंड ने पुकार सुनकर खलिहान का रुख किया।",
        "नौनु न डांडा बटि तीखि सीटी बजै। बाख्रियों का रेवड़ न पुकार सुणिक खळा कु रुख करि।",
        "naunu na ḍāṃḍā baṭi tīkhi sīṭī bajai. bākhriyoṃ kā revaṛ na pukār suṇik khaḷā ku rukh kari.",
        "nau-nu na si-ti ba-jai. re-vad na pu-kar su-nik rukh ka-ri=रुख किया",
        "नौनु न=लड़के ने | सीटी बजै=सीटी बजाई | रेवड़ न=झुंड ने | रुख करि=रुख किया",
        []
    ),
}

new_c1 = list(DATA_C1)
for idx, val in c1_final.items():
    new_c1[idx] = val

new_c2 = list(DATA_C2)
for idx, val in c2_final.items():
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

print("Saved updated C1 and C2.")
