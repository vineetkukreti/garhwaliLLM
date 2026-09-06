#!/usr/bin/env python3
import sys, re, json
from pathlib import Path

sys.path.append("scripts")
from b33_c1 import DATA_C1

c1_enrichments = {
    4: (
        "रेखा ने ऊन की सुंदर स्वेटर बुनी। उसने छोटी बहन को गले में गुलूबंद और स्वेटर पहनाया।",
        "रेखा न ऊन कु बांकु स्वेटर बुनिन। वैन भुली का गळा मा गळोबंध अर स्वेटर पहरै।",
        "rekhā na ūn ku bāṃku sveṭar bunin. vain bhulī kā gaḷā mā gaḷobandh ar sveṭar paharai.",
        "re-kha na swe-tar bu-nin. ga-lo-bandh ar swe-tar pah-rai=पहनाया",
        "रेखा न=रेखा ने | स्वेटर बुनिन=स्वेटर बुना | गळोबंध=गुलूबंद | पहरै=पहनाया",
        [{"surface": "रेखा", "type": "person", "copied_verbatim": True}]
    ),
    6: (
        "सुनीता और बबीता नदी किनारे गईं। उन्होंने पीतल की बटलोई मांजकर घर का रुख किया।",
        "सुनीता अर बबीता गधेरा का कांठा गैन। उन पीतळ कि बटलोई माँजिक घौर कु रुख करि।",
        "sunītā ar babītā gadherā kā kāṃṭhā gain. un pītaḷ ki baṭaloī māṃjik ghaur ku rukh kari.",
        "su-ni-ta ar ba-bi-ta bat-lo-i man-jik rukh ka-ri=रुख किया",
        "सुनीता अर बबीता=सुनीता और बबीता | बटलोई माँजिक=बटलोई मांजकर | रुख करि=रुख किया",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}, {"surface": "बबीता", "type": "person", "copied_verbatim": True}]
    ),
    8: (
        "गीता ने शाम को धूप-दीप जलाया। उसने नथ और मांगटीका सजाकर मंगल आरती गाई।",
        "गीता न संज्या बखत धूप-दीप बाळि। वैन नथ अर टिकुळि सजैक मंगळ आरती गै।",
        "gītā na saṃjyā bakhat dhūp-dīp bāḷi. vain nath ar ṭikuḷi sajaik maṃgaḷ āratī gai.",
        "gi-ta na dhup-dip ba-li. nath ar ti-ku-li sa-jaik ar-ti gai=आरती गाई",
        "गीता न=गीता ने | धूप-दीप बाळि=धूप-दीप जलाया | नथ अर टिकुळि=नथ और मांगटीका | आरती गै=आरती गाई",
        [{"surface": "गीता", "type": "person", "copied_verbatim": True}]
    ),
    11: (
        "नाति आंगन में कौड़ियां फेंककर खेल रहा था। वह तितली देखकर खुशी से पीछे भागा।",
        "नाति चौंतरा मा कौड़ी फिकिक खेलणु छौ। उ पुतळि देखिक खुशी सेती पिछाड़ी भागि।",
        "nāti chauṃtarā mā kauṛī phikik khelaṇu chhau. u putaḷi dekhik khuśī setī pichhāṛī bhāgi.",
        "na-ti kau-di fhi-kik khel-nu chhau. put-li dekh-ik bha-gi=पीछे भागा",
        "नाति=नाती | कौड़ी फिकिक=कौड़ियां फेंककर | खेलणु छौ=खेल रहा था | भागि=भागा",
        []
    ),
    12: (
        "छोटा बालक दिन भर खेलता रहा। वह गुंदरी पर लेटते ही गहरी नींद सो गया।",
        "छोटु नौनु दिन भर खेलदो रै। उ गुंदरी पर पौड़दा ही गाड़ि नींद सोइ गे।",
        "chhoṭu naunu din bhar khelado rai. u guṃdarī par pauṛadā hī gāṛi nīṃd soi ge.",
        "chho-tu nau-nu gun-d-ri par paud-da hi ga-di nind so-i ge=सो गया",
        "छोटु नौनु=छोटा बालक | खेलदो रै=खेलता रहा | गुंदरी पर=गुंदरी पर | सोइ गे=सो गया",
        []
    ),
    22: (
        "भै ने नदी में छलांग लगाई। उसने तैरकर रेत के बगड़ पर कदम रखते ही जीत का नारा लगाया।",
        "भै न गधेरा मा फांद मारी। वैन पौड़ीक बगड़ पर डांग धरदा ही जीत कु जैकारो लगै।",
        "bhai na gadherā mā phāṃd mārī. vain pauṛīk bagaṛ par ḍāṃg dhardā hī jīt ku jaikāro lagai.",
        "bhai na fand ma-ri. ba-gad par dang dhar-da hi jai-ka-ro la-gai=नारा लगाया",
        "भै न=भाई ने | फांद मारी=छलांग लगाई | बगड़ पर=रेत पर | जैकारो लगै=नारा लगाया",
        []
    ),
    23: (
        "भुली ने गुड़िया का सुंदर घाघरा सिया। उसने उसे हिंडोले में झुलाकर लोरी गाई।",
        "भुली न कठपुतळि कु बांकु घाघरो सीं। वैन वैतैं हिंडोळा मा झुळैक लोरी गै।",
        "bhulī na kaṭhaputaḷi ku bāṃku ghāgharo sīṃ. vain vaitaiṃ hiṃḍoḷā mā jhuḷaik lorī gai.",
        "bhu-li na ghagh-ro sin. hin-do-la ma jhu-laik lo-ri gai=लोरी गाई",
        "भुली न=बहन ने | घाघरो सीं=घाघरा सिया | झुळैक=झुलाकर | लोरी गै=लोरी गाई",
        []
    ),
    24: (
        "काका ने पुरानी रिंगाल की टोकरी सुधारी। उन्होंने नुकीली सींकें छीलकर सुंदर पिटारी बनाई।",
        "काका न पुराणि रिंगाळ कि डळिया सधै। उन तीखि सींक छीलिक बांकि झांपी बणै।",
        "kākā na purāṇi riṃgāḷ ki ḍaḷiyā sadhai. un tīkhi sīṃk chhīlik bāṃki jhāṃpī baṇai.",
        "ka-ka na rin-gal da-li-ya sa-dhai. jhan-pi ba-nai=पिटारी बनाई",
        "काका न=चाचा ने | डळिया सधै=टोकरी सुधारी | झांपी बणै=पिटारी बनाई",
        []
    ),
    30: (
        "लड़की ने जंगल से बुरांश की पंखुड़ियां चुनीं। उसने सिल पर घिसकर मीठा शर्बत तैयार किया।",
        "नौनि न बण बटि बुरांस कि पांखुड़ी चुनिन। वैन सिळ पर घसिक मीठु पाणी त्यार करि।",
        "naunī na baṇ baṭi burāṃs ki pāṃkhuṛī chunin. vain siḷ par ghasik mīṭhu pāṇī tyār kari.",
        "nau-ni na pan-khu-di chu-nin. gha-sik mi-thu pa-ni tyar ka-ri=शर्बत तैयार किया",
        "नौनि न=लड़की ने | पांखुड़ी चुनिन=पंखुड़ियां चुनीं | घसिक=घिसकर | त्यार करि=तैयार किया",
        []
    ),
    31: (
        "दामाद जी ने ससुर हेतु पशमीना शाल खरीदी। उन्होंने प्रेम से भेंट करके उनकी लंबी उम्र की कामना की।",
        "ज्वाँई जी न ससुर खातिर पसमीना शाळ बिसै। वैन मया सेती भेंट करिक उनकि दीरघ उमरी मँगि।",
        "jwāṃī jī na sasur khātir pasamīnā śāḷ bisai. vain mayā setī bheṃṭ karik unaki dīragh umarī ma~gi.",
        "jwain ji na sha-li bi-sai. bhent ka-rik di-ragh um-ri man-gi=लंबी उम्र मांगी",
        "ज्वाँई जी न=दामाद ने | पसमीना शाळ=पशमीना शाल | भेंट करिक=भेंट करके | दीरघ उमरी मँगि=लंबी उम्र मांगी",
        []
    ),
    36: (
        "चाची ने काठ के कटोरे में ताजा छाछ भरी। उसने प्यासे बटोही को पिलाकर तृप्त किया।",
        "काकी न काठ कि कौळी मा तजी छाछ भरि। वैन तियास्या बटोही तैं प्याइक अघास करि।",
        "kākī na kāṭh ki kauḷī mā tajī chhāchh bhari. vain tiyāsyā baṭohī taiṃ pyāik aghās kari.",
        "ka-ki na kau-li ma chhachh bha-ri. pya-ik a-ghas ka-ri=तृप्त किया",
        "काकी न=चाची ने | कौळी मा=कटोरे में | तियास्या बटोही तैं=प्यासे पथिक को | अघास करि=तृप्त किया",
        []
    ),
    37: (
        "दाजु ने अखरोट की लकड़ी की तिपाई बनाई। उन्होंने नक्काशी तराशकर बैठक में सजाई।",
        "दाजु न अखरोट कि काठ कि तिपाई बणै। उन नक्कासी कोरैक तिबारी मा सजै।",
        "dāju na akharoṭ ki kāṭh ki tipāī baṇai. un nakkāsī koraik tibārī mā sajai.",
        "da-ju na ti-pa-i ba-nai. ko-raik ti-ba-ri ma sa-jai=बैठक में सजाई",
        "दाजु न=बड़े भाई ने | तिपाई बणै=तिपाई बनाई | कोरैक=तराशकर | सजै=सजाई",
        []
    ),
    41: (
        "भै ने बांसुरी पर पहाड़ी मंगल धुन बजाई। उसने सुर छेड़कर शाम की बेला को रसीला बनाया।",
        "भै न मुरळि पर पहाड़ी मंगळ धुन फूंकी। वैन सुर छेड़िक संज्या कि बेळा तैं रसीली बणै।",
        "bhai na muraḷi par pahāṛī maṃgaḷ dhun phūṃkī. vain sur chheṛik saṃjyā ki beḷā taiṃ rasīlī baṇai.",
        "bhai na mur-li fhun-ki. sur chhe-dik be-la ra-si-li ba-nai=रसीला बनाया",
        "भै न=भाई ने | धुन फूंकी=धुन बजाई | बेळा तैं=बेला को | रसीली बणै=रसीला बनाया",
        []
    ),
    44: (
        "कुत्ते ने अजनबी शिकारी को देखा। उसने गुर्राकर भौंकते हुए उसे सीमा से खदेड़ दिया।",
        "कुकुर न अणजाण सिकारी देखि। वैन गुर्रैक भुकि-क वैतैं सीमा बटि खदेड़ि दी।",
        "kukura na aṇajāṇ sikārī dekhi. vain gurraik bhuki-ka vaitaiṃ sīmā baṭi khadeṛi dī.",
        "ku-kur na si-ka-ri dek-hi. gur-raik kha-de-di di=खदेड़ दिया",
        "कुकुर न=कुत्ते ने | सिकारी देखि=शिकारी देखा | गुर्रैक=गुर्राकर | खदेड़ि दी=खदेड़ दिया",
        []
    ),
    45: (
        "बिल्ली छज्जे की मुंडेर पर चढ़ी। उसने कबूतर पर झपट्टा मारकर पंखों को फड़फड़ा दिया।",
        "ब्याळि छज्या कि मुंडेरी पर चढ़ि। वैन परेवा पर लपका मारिक पांख फुर्र करै दीन।",
        "byāḷi chhajyā ki muṃḍerī par chaṛhi. vain parevā par lapakā mārik pāṃkh phurr karai dīn.",
        "bya-li mun-de-ri par chad-hi. lap-ka ma-rik pa-re-va u-dai=उड़ा दिया",
        "ब्याळि=बिल्ली | मुंडेरी पर चढ़ि=मुंडेर पर चढ़ी | लपका मारिक=झपट्टा मारकर | फुर्र करै दीन=उड़ा दिया",
        []
    ),
    50: (
        "दीदी ने पीतल की गागरी मांजकर चमकाई। वह नौले से शीतल जल भरकर ओसारे में लाई।",
        "दिदी न पीतळ कि गागरी माँजिक चमके। उ नौळा बटि सीतळ पाणी भरिक उसारा मा ल्है।",
        "didī na pītaḷ ki gāgarī māṃjik chamake. u nauḷā baṭi sītaḷ pāṇī bharik usārā mā lhai.",
        "di-di na ga-g-ri man-jik cham-ke. u-sa-ra ma lhai=ओसारे में लाई",
        "दिदी न=दीदी ने | गागरी माँजिक=गागर मांजकर | सीतळ पाणी=शीतल जल | उसारा मा ल्है=ओसारे में लाई",
        []
    ),
    51: (
        "छोटे भाई ने छत पर रंगीन पतंग उड़ाई। उसने चरखी घुमाकर मांझे की डोर आकाश में तान दी।",
        "भै न छज्या पर रंगीळि कनकौआ उड़ै। वैन चरखी घुमैक मांझा कि डोर आगास मा ताणि दी।",
        "bhai na chhajyā par raṃgīḷi kanakauā uṛai. vain charakhī ghumaik māṃjhā ki ḍor āgās mā tāṇi dī.",
        "bhai na char-khi ghu-maik dor ta-ni di=डोर तान दी",
        "भै न=भाई ने | कनकौआ उड़ै=पतंग उड़ाई | घुमैक=घुमाकर | ताणि दी=तान दी",
        []
    ),
    55: (
        "नाना जी ने धूप में बैठकर हुक्के की नली थामी। उन्होंने नाति को पास बैठाकर रोचक आख्यान सुनाया।",
        "नाना जी न घाम मा बैठिक हुड़की कि नळी थमी। उन नाति तैं नेड़े बिठैक रोचक आख्यान सुणै।",
        "nānā jī na ghām mā baiṭhik huṛakī ki naḷī thamī. un nāti taiṃ neṛe biṭhaik rochak ākhyān suṇai.",
        "na-na ji na na-li tha-mi. a-khyan sun-ai=आख्यान सुनाया",
        "नाना जी न=नाना जी ने | नळी थमी=नली थामी | बिठैक=बैठाकर | आख्यान सुणै=आख्यान सुनाया",
        []
    ),
    60: (
        "औरत ने गाय का ताजा गोबर लीपा। उसने देहरी पर पिठाईं और मांडने सजाकर द्वार पावन किया।",
        "महिला न गौ कु तजो गोबर लिप्यो। वैन द्यली पर पिठाईं अर ऐपण सजैक द्वार पबित्तर करि।",
        "mahilā na gau ku tajo gobar lipyo. vain dyalī par piṭhāīṃ ar aipaṇ sajaik dvār pabittar kari.",
        "ma-hi-la na go-bar lip-yo. pi-tha-in ar ai-pan sa-jaik pa-bit-tar ka-ri=पावन किया",
        "महिला न=औरत ने | गोबर लिप्यो=गोबर लीपा | पिठाईं अर ऐपण=तिलक और मांडने | पबित्तर करि=पावन किया",
        []
    ),
    66: (
        "ममता ने पुरानी पेटी खोली। उसने नानी की सोने की हंसुली देखकर गुजरे जमाने को याद किया।",
        "ममता न पुराणी पेटी खोलि। वैन नानी कि सुणैळि हंसुळि देखिक बीत्यां जुग तैं चेत करि।",
        "mamatā na purāṇī peṭī kholi. vain nānī ki suṇaiḷi haṃsuḷi dekhik bītyāṃ jug taiṃ chet kari.",
        "mam-ta na han-su-li dekh-ik chet ka-ri=याद किया",
        "ममता न=ममता ने | पेटी खोलि=पेटी खोली | हंसुळि देखिक=हंसुली देखकर | चेत करि=याद किया",
        [{"surface": "ममता", "type": "person", "copied_verbatim": True}]
    ),
    67: (
        "गीता ने फूलदेई के त्योहार पर चौखट सजाई। उसने बुरांश के ताजे फूल बिखेरकर मंगल आशीष बांटी।",
        "गीता न फूलदेई का कौथिक पर द्यली सजै। वैन बुरांस का तजा फूल बिछैक मंगळ असीस बाँटि।",
        "gītā na phūladeī kā kauthik par dyalī sajai. vain burāṃs kā tajā phūl bichhaik maṃgaḷ asīs bāṃṭi.",
        "gi-ta na fhul-de-i dya-li sa-jai. a-sis ban-ti=आशीष बांटी",
        "गीता न=गीता ने | फूलदेई का कौथिक=फूलदेई के त्योहार | द्यली सजै=चौखट सजाई | असीस बाँटि=आशीष बांटी",
        [{"surface": "गीता", "type": "person", "copied_verbatim": True}]
    ),
}

new_c1 = list(DATA_C1)
for idx, val in c1_enrichments.items():
    new_c1[idx] = val

with open("scripts/b33_c1.py", "w", encoding="utf-8") as f:
    f.write("# 80 pairs for C-DISCOURSE-MULTI-SENTENCE-01 (enriched)\n")
    f.write("# domain: family, register: casual_peer, length: discourse_multi\n\n")
    f.write("DATA_C1 = [\n")
    for row in new_c1:
        f.write("    (\n")
        f.write(f'        "{row[0]}",\n')
        f.write(f'        "{row[1]}",\n')
        f.write(f'        "{row[2]}",\n')
        f.write(f'        "{row[3]}",\n')
        f.write(f'        "{row[4]}",\n')
        f.write(f'        {json.dumps(row[5], ensure_ascii=False).replace(": true", ": True").replace(": false", ": False")}\n')
        f.write("    ),\n")
    f.write("]\n")

print(f"Updated C1 with {len(c1_enrichments)} enrichments.")
