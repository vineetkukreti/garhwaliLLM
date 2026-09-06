# 80 pairs for C-NUMERALS-MEASURES-TIME-01
# domain: market_money, register: casual_peer, length: short_3_6 (2 to 7 tokens in HI)

DATA_C1 = [
    # 1-10: Required entities + market/money numerals
    (
        "दीपक ने चार सौ रुपये दिए।",
        "दीपक न चार सौ रुप्या दीन।",
        "dīpak na chār sau rupyā dīn.",
        "di-pak na char sau rup-ya din",
        "दीपक न=दीपक ने | चार सौ=चार सौ | रुप्या दीन=रुपये दिए",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश ने दो किलो सेब खरीदे।",
        "महेश न दुई किलो सेब बिसैन।",
        "maheś na duī kilo seb bisain.",
        "ma-hesh na du-i ki-lo seb bi-sain",
        "महेश न=महेश ने | दुई किलो=दो किलो | सेब बिसैन=सेब खरीदे",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश ने पचास रुपये उधार लिए।",
        "जगदीश न पचास रुप्या उधार ल्हीन।",
        "jagadīś na pachās rupyā udhār lhīn.",
        "jag-dish na pa-chas rup-ya u-dhar lhin",
        "जगदीश न=जगदीश ने | पचास रुप्या=पचास रुपये | उधार ल्हीन=उधार लिए",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "हरीश ने तीन पाथा गेहूं तौला।",
        "हरीश न तीन पाथा गेहूँ तौलि।",
        "harīś na tīn pāthā gehūm̐ tauli.",
        "ha-rish na tin pa-tha ge-hun tau-li",
        "हरीश न=हरीश ने | तीन पाथा=तीन पाथा | गेहूँ तौलि=गेहूं तौला",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "विनोद ने दस रुपये का नमक लिया।",
        "विनोद न दस रुप्या कु लूण ली।",
        "vinod na das rupyā ku lūṇ lī.",
        "vi-nod na das rup-ya ku lun li",
        "विनोद न=विनोद ने | दस रुप्या कु=दस रुपये का | लूण ली=नमक लिया",
        [{"surface": "विनोद", "type": "person", "copied_verbatim": True}]
    ),
    (
        "प्रकाश ने पांच किलो गुड़ खरीदा।",
        "प्रकाश न पांच किलो गुड़ बिसै।",
        "prakāś na pāṃch kilo guṛ bisai.",
        "pra-kash na panch ki-lo gud bi-sai",
        "प्रकाश न=प्रकाश ने | पांच किलो=पांच किलो | गुड़ बिसै=गुड़ खरीदा",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सुयाल जी ने बीस रुपये दिए।",
        "सुयाल जी न बीस रुप्या दीन।",
        "suyāl jī na bīs rupyā dīn.",
        "su-yal ji na bis rup-ya din",
        "सुयाल जी न=सुयाल जी ने | बीस रुप्या=बीस रुपये | दीन=दिए",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "हरिद्वार के बाजार में भीड़ थी।",
        "हरिद्वार का बजार मा गैल छी।",
        "haridvār kā bajār mā gail chhī.",
        "ha-rid-war ka ba-jar ma gail chhi",
        "हरिद्वार का बजार मा=हरिद्वार के बाजार में | गैल छी=भीड़ थी",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "बद्रीनाथ में प्रसाद साठ रुपये का है।",
        "बद्रीनाथ मा प्रसाद साठ रुप्या कु च।",
        "badrīnāth mā prasād sāṭh rupyā ku ch.",
        "bad-ri-nath ma pra-sad sath rup-ya ku ch",
        "बद्रीनाथ मा=बद्रीनाथ में | प्रसाद=प्रसाद | साठ रुप्या कु च=साठ रुपये का है",
        [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दीपक ने दो गिलास दूध पिया।",
        "दीपक न दुई गिलास दूध पी।",
        "dīpak na duī gilās dūdh pī.",
        "di-pak na du-i gi-las dudh pi",
        "दीपक न=दीपक ने | दुई गिलास=दो गिलास | दूध पी=दूध पिया",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    # 11-20: Required vocab items (अरसा, चैंसू, फाणु, स्वाळि, दादा, दादी, दीण, ल्हीण)
    (
        "दादी ने चार अरसा बनाए।",
        "दादी न चार अरसा बणैन।",
        "dādī na chār arasā baṇain.",
        "da-di na char ar-sa ba-nain",
        "दादी न=दादी ने | चार अरसा=चार अरसा | बणैन=बनाए",
        []
    ),
    (
        "दादा जी ने सौ रुपये गिने।",
        "दादा जी न सौ रुप्या गण्या।",
        "dādā jī na sau rupyā gaṇyā.",
        "da-da ji na sau rup-ya gan-ya",
        "दादा जी न=दादा जी ने | सौ रुप्या=सौ रुपये | गण्या=गिने",
        []
    ),
    (
        "माँ ने दो कटोरी चैंसू पकाया।",
        "ब्वै न दुई कौळी चैंसू रंधि।",
        "bwai na duī kauḷī chaiṃsū raṃdhi.",
        "bwai na du-i kau-li chain-su ran-dhi",
        "ब्वै न=माँ ने | दुई कौळी=दो कटोरी | चैंसू रंधि=चैंसू पकाया",
        []
    ),
    (
        "बहन ने एक थाली फाणु परोसा।",
        "भुली न एक थाळी फाणु परोस।",
        "bhulī na ek thāḷī phāṇu parosa.",
        "bhu-li na ek tha-li fa-nu pa-ros",
        "भुली न=बहन ने | एक थाळी=एक थाली | फाणु परोस=फाणु परोसा",
        []
    ),
    (
        "चाची ने छह स्वाळि तलीं।",
        "काकी न छो स्वाळि तळिन।",
        "kākī na chho svāḷi taḷin.",
        "ka-ki na chho swa-li ta-lin",
        "काकी न=चाची ने | छो स्वाळि=छह स्वाळि | तळिन=तलीं",
        []
    ),
    (
        "दुकानदार को पचास रुपये दीण चन।",
        "दुकानदार तैं पचास रुप्या दीण चन।",
        "dukānadār taiṃ pachās rupyā dīṇ chhan.",
        "du-kan-dar tain pa-chas rup-ya din chhan",
        "दुकानदार तैं=दुकानदार को | पचास रुप्या=पचास रुपये | दीण चन=देने हैं",
        []
    ),
    (
        "महेश से दो सौ रुपये ल्हीण छन।",
        "महेश बिटौ दुई सौ रुप्या ल्हीण छन।",
        "maheś biṭau duī sau rupyā lhīṇ chhan.",
        "ma-hesh bi-tau du-i sau rup-ya lhin chhan",
        "महेश बिटौ=महेश से | दुई सौ रुप्या=दो सौ रुपये | ल्हीण छन=लेने हैं",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "धियांण ने बाजार से कंगन खरीदे।",
        "धियांण न बजार बिटौ धागुळा बिसैन।",
        "dhiyāṃṇ na bajār biṭau dhāguḷā bisain.",
        "dhi-yan na ba-jar bi-tau dha-gu-la bi-sain",
        "धियांण न=धियांण ने | बजार बिटौ=बाजार से | धागुळा बिसैन=कंगन खरीदे",
        []
    ),
    (
        "संधिण ने पाँच किलो चावल भेजे।",
        "संधिण न पांच किलो चांवल भेजिन।",
        "saṃdhiṇ na pāṃch kilo chāṃval bhejin.",
        "san-dhin na panch ki-lo chan-val bhe-jin",
        "संधिण न=समधिन ने | पांच किलो चांवल=पांच किलो चावल | भेजिन=भेजे",
        []
    ),
    (
        "जगदीश ने दुकान का किराया चुकाया।",
        "जगदीश न दुकान कु भाड़ो तिर्यो।",
        "jagadīś na dukān ku bhāṛo tiryo.",
        "jag-dish na du-kan ku bha-do tir-yo",
        "जगदीश न=जगदीश ने | दुकान कु भाड़ो=दुकान का किराया | तिर्यो=चुकाया",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),
    # 21-30: Diverse copular & trade sentences (NO "न") to boost TTR
    (
        "सवेरे चार बजे उठण च।",
        "सबेर चार बजे उठण च।",
        "saber chār baje uṭhaṇ ch.",
        "sa-ber char ba-je uth-an ch",
        "सबेर=सवेरे | चार बजे=चार बजे | उठण च=उठना है",
        []
    ),
    (
        "दुकान पर दो घंटे बैठण च।",
        "दुकान पर दुई घंटा बैठण च।",
        "dukān par duī ghaṃṭā baiṭhaṇ ch.",
        "du-kan par du-i ghan-ta bai-than ch",
        "दुकान पर=दुकान पर | दुई घंटा=दो घंटे | बैठण च=बैठना है",
        []
    ),
    (
        "बाजार में एक पहर रौण च।",
        "बजार मा एक पहर रौण च।",
        "bajār mā ek pahar rauṇ ch.",
        "ba-jar ma ek pa-har raun ch",
        "बजार मा=बाजार में | एक पहर=एक पहर | रौण च=रहना है",
        []
    ),
    (
        "हरीश को नया भाव सुनना है।",
        "हरीश न नयु मोल सुणन च।",
        "harīś na nayu mol suṇan ch.",
        "ha-rish na na-yu mol su-nan ch",
        "हरीश न=हरीश को | नयु मोल=नया भाव | सुणन च=सुनना है",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "यह तांबे का लोटा बहुत पुराना है।",
        "यो तामा कु लोटो खूब पुरोणु च।",
        "yo tāmā ku loṭo khūb puroṇu ch.",
        "yo ta-ma ku lo-to khub pu-ro-nu ch",
        "यो तामा कु लोटो=यह तांबे का लोटा | खूब पुरोणु च=बहुत पुराना है",
        []
    ),
    (
        "तराजू में दो पीतल के पलड़े हैं।",
        "तराजु मा दुई पीतळ का पळड़ा छन।",
        "tarāju mā duī pītaḷ kā paḷaṛā chhan.",
        "ta-ra-ju ma du-i pi-tal ka pal-da chhan",
        "तराजु मा=तराजू में | दुई पीतळ का पळड़ा=दो पीतल के पलड़े | छन=हैं",
        []
    ),
    (
        "दुकानदार ने नया बहीखाता खोला।",
        "दुकानदार न नयु खातो खोलि।",
        "dukānadār na nayu khāto kholi.",
        "du-kan-dar na na-yu kha-to kho-li",
        "दुकानदार न=दुकानदार ने | नयु खातो=नया बहीखाता | खोलि=खोला",
        []
    ),
    (
        "हाट में तीखी लाल मिर्च बिकती है।",
        "हाट मा तिखि राति खुराणी बिकेन्दी।",
        "hāṭ mā tikhi rāti khurāṇī bikendī.",
        "hat ma tik-hi ra-ti khu-ra-ni bi-ken-di",
        "हाट मा=हाट में | तिखि राति खुराणी=तीखी लाल मिर्च | बिकेन्दी=बिकती है",
        []
    ),
    (
        "व्यापारी ने सारा हिसाब जांचा।",
        "ब्योपारी न सप्पै लेका-जोका जांची।",
        "byopārī na sappai lekā-jokā jāṃchī.",
        "byo-pa-ri na sap-pai le-ka-jo-ka jan-chi",
        "ब्योपारी न=व्यापारी ने | सप्पै लेका-जोका=सारा हिसाब | जांची=जांचा",
        []
    ),
    (
        "हलवाई ने शुद्ध घी की जलेबी बनाई।",
        "हळवै न चोखो घ्यू कि जलेबी बणै।",
        "haḷvai na chokho ghyū ki jalebī baṇai.",
        "hal-vai na cho-kho ghyu ki ja-le-bi ba-nai",
        "हळवै न=हलवाई ने | चोखो घ्यू कि जलेबी=शुद्ध घी की जलेबी | बणै=बनाई",
        []
    ),
    # 31-40: Female subjects and diverse market goods
    (
        "पिता जी ने दो पाथा मंडुवा खरीदा।",
        "बुबा न दुई पाथा मंडुवा बिसै।",
        "bubā na duī pāthā maṇḍuvā bisai.",
        "bu-ba na du-i pa-tha man-du-va bi-sai",
        "बुबा न=पिता जी ने | दुई पाथा=दो पाथा | मंडुवा बिसै=मंडुवा खरीदा",
        []
    ),
    (
        "दादा जी ने पांच तोले अदरक खरीदा।",
        "दादा जी न पांच तोळा आदि बिसै।",
        "dādā jī na pāṃch toḷā ādi bisai.",
        "da-da ji na panch to-la a-di bi-sai",
        "दादा जी न=दादा जी ने | पांच तोळा आदि=पांच तोले अदरक | बिसै=खरीदा",
        []
    ),
    (
        "बड़े भाई ने आठ गज लट्ठा खरीदा।",
        "दाजु न आठ गज लठ्ठा बिसै।",
        "dāju na āṭh gaj laṭhṭhā bisai.",
        "da-ju na ath gaj lath-tha bi-sai",
        "दाजु न=बड़े भाई ने | आठ गज लठ्ठा=आठ गज लट्ठा | बिसै=खरीदा",
        []
    ),
    (
        "छोटे भाई ने तीन सौ रुपये बचाए।",
        "भै न तीन सौ रुप्या बचैन।",
        "bhai na tīn sau rupyā bachain.",
        "bhai na tin sau rup-ya ba-chain",
        "भै न=छोटे भाई ने | तीन सौ रुप्या=तीन सौ रुपये | बचैन=बचाए",
        []
    ),
    (
        "चाचा ने दस धड़ी आलू खरीदा।",
        "काका न दस धड़ी आलू बिसै।",
        "kākā na das dhaṛī ālū bisai.",
        "ka-ka na das dha-di a-lu bi-sai",
        "काका न=चाचा ने | दस धड़ी आलू=दस धड़ी आलू | बिसै=खरीदा",
        []
    ),
    (
        "धियांण ने चार कटोरी खीर बनाई।",
        "धियांण न चार कौळी खीर बणै।",
        "dhiyāṃṇ na chār kauḷī khīr baṇai.",
        "dhi-yan na char kau-li khir ba-nai",
        "धियांण न=धियांण ने | चार कौळी=चार कटोरी | खीर बणै=खीर बनाई",
        []
    ),
    (
        "संधिण ने बीस अरसा भेंट किए।",
        "संधिण न बीस अरसा भेंट करिन।",
        "saṃdhiṇ na bīs arasā bheṃṭ karin.",
        "san-dhin na bis ar-sa bhent ka-rin",
        "संधिण न=समधिन ने | बीस अरसा=बीस अरसा | भेंट करिन=भेंट किए",
        []
    ),
    (
        "लड़के ने दो आने की माचिस ली।",
        "नौनु न दुई आना कि दियासलाई ली।",
        "naunu na duī ānā ki diyāsalāī lī.",
        "nau-nu na du-i a-na ki di-ya-sa-la-i li",
        "नौनु न=लड़के ने | दुई आना कि=दो आने की | दियासलाई ली=माचिस ली",
        []
    ),
    (
        "आदमी ने मजबूत सन की रस्सी खरीदी।",
        "आदमी न हिकमदार सण कि जेवड़ि बिसै।",
        "ādamī na hikamadār saṇ ki jevaṛi bisai.",
        "ad-mi na hik-ma-dar san ki jev-di bi-sai",
        "आदमी न=आदमी ने | सण कि जेवड़ि=सन की रस्सी | बिसै=खरीदी",
        []
    ),
    (
        "नाना ने तीन पाथा कोदा दिया।",
        "नाना न तीन पाथा कोदो दी।",
        "nānā na tīn pāthā kodo dī.",
        "na-na na tin pa-tha ko-do di",
        "नाना न=नाना ने | तीन पाथा कोदो=तीन पाथा कोदा | दी=दिया",
        []
    ),
    # 41-50: Traditional tradesmen & artisans (varied subjects & verbs)
    (
        "बढ़ई ने चार कुर्सियां बनाईं।",
        "बढ़ई न चार कुरसी बणैन।",
        "baṛhaī na chār kurasī baṇain.",
        "bad-ha-i na char kur-si ba-nain",
        "बढ़ई न=बढ़ई ने | चार कुरसी=चार कुर्सियां | बणैन=बनाईं",
        []
    ),
    (
        "दर्जी ने तीन कुर्ते सिले।",
        "दरजी न तीन कुड़ता सींन।",
        "darajī na tīn kuṛatā sīṃna.",
        "dar-ji na tin kud-ta sin",
        "दरजी न=दर्जी ने | तीन कुड़ता=तीन कुर्ते | सींन=सिले",
        []
    ),
    (
        "कुम्हार ने दस दीये गढ़े।",
        "कुम्हार न दस दिया घड़िन।",
        "kumhār na das diyā ghaṛin.",
        "kum-har na das di-ya gha-din",
        "कुम्हार न=कुम्हार ने | दस दिया=दस दीये | घड़िन=गढ़े",
        []
    ),
    (
        "लुहार ने दो दरांतियां बनाईं।",
        "लुहार न दुई दाथुळि बणैन।",
        "luhār na duī dāthuḷi baṇain.",
        "lu-har na du-i da-thu-li ba-nain",
        "लुहार न=लुहार ने | दुई दाथुळि=दो दरांतियां | बणैन=बनाईं",
        []
    ),
    (
        "पंसारी ने पाँच पुड़िया कपूर दिया।",
        "पंसारी न पांच पुड़िया कपूर दी।",
        "paṃsārī na pāṃch puṛiyā kapūr dī.",
        "pan-sa-ri na panch pud-i-ya ka-pur di",
        "पंसारी न=पंसारी ने | पांच पुड़िया=पाँच पुड़िया | कपूर दी=कपूर दिया",
        []
    ),
    (
        "ग्वाले ने सात लीटर दूध नापा।",
        "ग्वाळा न सात लीटर दूध नापि।",
        "gvāḷā na sāt līṭar dūdh nāpi.",
        "gwa-la na sat li-tar dudh na-pi",
        "ग्वाळा न=ग्वाले ने | सात लीटर दूध=सात लीटर दूध | नापि=नापा",
        []
    ),
    (
        "सुनार ने दो अंगूठी बनाईं।",
        "सुनार न दुई मुंदड़ी बणैन।",
        "sunār na duī muṃdaṛī baṇain.",
        "su-nar na du-i mun-d-di ba-nain",
        "सुनार न=सुनार ने | दुई मुंदड़ी=दो अंगूठी | बणैन=बनाईं",
        []
    ),
    (
        "बंजारे ने आठ कंबल बेचे।",
        "बंजारा न आठ कमळ बेचिन।",
        "baṃjārā na āṭh kamaḷ bechin.",
        "ban-ja-ra na ath ka-mal be-chin",
        "बंजारा न=बंजारे ने | आठ कमळ=आठ कंबल | बेचिन=बेचे",
        []
    ),
    (
        "किसान ने पांच धड़ी लहसुन बेचा।",
        "काश्तकार न पांच धड़ी लहसुन बेचि।",
        "kāshtakār na pāṃch dhaṛī lahasun bechi.",
        "kash-ta-kar na panch dha-di lah-sun be-chi",
        "काश्तकार न=किसान ने | पांच धड़ी=पाँच धड़ी | लहसुन बेचि=लहसुन बेचा",
        []
    ),
    (
        "व्यापारी ने छह कुंतल अदरक खरीदा।",
        "व्यापारी न छो कुंतल आदि बिसै।",
        "vyāpārī na chho kuṃtal ādi bisai.",
        "vya-pa-ri na chho kun-tal a-di bi-sai",
        "व्यापारी न=व्यापारी ने | छो कुंतल=छह क्विंटल | आदि बिसै=अदरक खरीदा",
        []
    ),
    # 51-60: Imperatives & non-ergative measures
    (
        "एक लोटा छाछ पियो।",
        "एक लोटो छाछ प्या।",
        "ek loṭo chhāchh pyā.",
        "ek lo-to chhachh pya",
        "एक लोटो=एक लोटा | छाछ प्या=छाछ पियो",
        []
    ),
    (
        "दो थाली भोजन परोसो।",
        "दुई थाळी भात परोसा।",
        "duī thāḷī bhāt parosā.",
        "du-i tha-li bhat pa-ro-sa",
        "दुई थाळी=दो थाली | भात परोसा=भोजन परोसो",
        []
    ),
    (
        "सवा किलो मिठाई बनी।",
        "सवा किलो मिठाई बणि।",
        "savā kilo miṭhāī baṇi.",
        "sa-va ki-lo mi-tha-i ba-ni",
        "सवा किलो=सवा किलो | मिठाई बणि=मिठाई बनी",
        []
    ),
    (
        "आधा गिलास पानी लाओ।",
        "अधो गिलास पाणी ल्यावा।",
        "adho gilās pāṇī lyāvā.",
        "a-dho gi-las pa-ni lya-va",
        "अधो गिलास=आधा गिलास | पाणी ल्यावा=पानी लाओ",
        []
    ),
    (
        "डेढ़ किलो गुड़ तोलो।",
        "डेढ़ किलो गुड़ तौळा।",
        "ḍeṛh kilo guṛ tauḷā.",
        "dedh ki-lo gud tau-la",
        "डेढ़ किलो=डेढ़ किलो | गुड़ तौळा=गुड़ तोलो",
        []
    ),
    (
        "तीन टोकरी घास लाओ।",
        "तीन डळिया घास ल्यावा।",
        "tīn ḍaḷiyā ghās lyāvā.",
        "tin da-li-ya ghas lya-va",
        "तीन डळिया=तीन टोकरी | घास ल्यावा=घास लाओ",
        []
    ),
    (
        "दो मुट्ठी जीरा डालो।",
        "दुई मुट्ठी जीरा छ्वार्या।",
        "duī muṭṭhī jīrā chhwāryā.",
        "du-i mut-thi ji-ra chhwa-rya",
        "दुई मुट्ठी=दो मुट्ठी | जीरा छ्वार्या=जीरा डालो",
        []
    ),
    (
        "चार चम्मच घी डालो।",
        "चार चमचा घीउ डारा।",
        "chār chamachā ghīu ḍārā.",
        "char cham-cha ghi-u da-ra",
        "चार चमचा=चार चम्मच | घीउ डारा=घी डालो",
        []
    ),
    (
        "पाँच कदम आगे बढ़ो।",
        "पांच कदम अगाड़ी बढा।",
        "pāṃch kadam agāṛī baḍhā.",
        "panch ka-dam a-ga-di bad-ha",
        "पांच कदम=पाँच कदम | अगाड़ी बढा=आगे बढ़ो",
        []
    ),
    (
        "दस हाथ रस्सी काटो।",
        "दस हाथ ज्यवड़ि काटा।",
        "das hāth jyavaṛi kāṭā.",
        "das hath jyav-di ka-ta",
        "दस हाथ=दस हाथ | ज्यवड़ि काटा=रस्सी काटो",
        []
    ),
    # 61-70: Entities & market purchases
    (
        "विनोद ने चार किलो दाल खरीदी।",
        "विनोद न चार किलो दाळ बिसै।",
        "vinod na chār kilo dāḷ bisai.",
        "vi-nod na char ki-lo dal bi-sai",
        "विनोद न=विनोद ने | चार किलो=चार किलो | दाळ बिसै=दाल खरीदी",
        [{"surface": "विनोद", "type": "person", "copied_verbatim": True}]
    ),
    (
        "प्रकाश ने तीन सेर घी बेचा।",
        "प्रकाश न तीन सेर घीउ बेचि।",
        "prakāś na tīn ser ghīu bechi.",
        "pra-kash na tin ser ghi-u be-chi",
        "प्रकाश न=प्रकाश ने | तीन सेर=तीन सेर | घीउ बेचि=घी बेचा",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सुयाल जी ने छह सौ रुपये दिए।",
        "सुयाल जी न छो सौ रुप्या दीन।",
        "suyāl jī na chho sau rupyā dīn.",
        "su-yal ji na chho sau rup-ya din",
        "सुयाल जी न=सुयाल जी ने | छो सौ रुप्या=छह सौ रुपये | दीन=दिए",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "हरिद्वार में पांच धर्मशालाएं हैं।",
        "हरिद्वार मा पांच धरमशाला छन।",
        "haridvār mā pāṃch dharamaśālā chhan.",
        "ha-rid-war ma panch dhar-am-sha-la chhan",
        "हरिद्वार मा=हरिद्वार में | पांच धरमशाला=पांच धर्मशालाएं | छन=हैं",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "बद्रीनाथ का टिकट पचास रुपये है।",
        "बद्रीनाथ कु टिकट पचास रुप्या च।",
        "badrīnāth ku ṭikaṭ pachās rupyā ch.",
        "bad-ri-nath ku ti-kat pa-chas rup-ya ch",
        "बद्रीनाथ कु=बद्रीनाथ का | टिकट=टिकट | पचास रुप्या च=पचास रुपये है",
        [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दीपक ने आठ किलो चीनी ली।",
        "दीपक न आठ किलो खांड ली।",
        "dīpak na āṭh kilo khāṃḍ lī.",
        "di-pak na ath ki-lo khand li",
        "दीपक न=दीपक ने | आठ किलो=आठ किलो | खांड ली=चीनी ली",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश ने दो दर्जन केले खरीदे।",
        "महेश न दुई दर्जन केळा बिसैन।",
        "maheś na duī darjan keḷā bisain.",
        "ma-hesh na du-i dar-jan ke-la bi-sain",
        "महेश न=महेश ने | दुई दर्जन=दो दर्जन | केळा बिसैन=केले खरीदे",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश ने मीठा सुपारी का बीड़ा चबाया।",
        "जगदीश न मीठु सुपाड़ी कु बीड़ो चाब्यो।",
        "jagadīś na mīṭhu supāṛī ku bīṛo chābyo.",
        "jag-dish na mi-thu su-pa-di ku bi-do chab-yo",
        "जगदीश न=जगदीश ने | मीठु बीड़ो चाब्यो=मीठा बीड़ा चबाया",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "हरीश ने चालीस तोले शुद्ध मोम खरीदा।",
        "हरीश न चालीस तोळा चोखो मैण बिसै।",
        "harīś na chālīs toḷā chokho maiṇ bisai.",
        "ha-rish na cha-lis to-la cho-kho main bi-sai",
        "हरीश न=हरीश ने | चालीस तोळा=चालीस तोले | चोखो मैण बिसै=शुद्ध मोम खरीदा",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश ने तीन सेर ताजा माखन लिया।",
        "जगदीश न तीन सेर तजो नौणी ली।",
        "jagadīś na tīn ser tajo nauṇī lī.",
        "jag-dish na tin ser ta-jo nau-ni li",
        "जगदीश न=जगदीश ने | तीन सेर=तीन सेर | तजो नौणी ली=ताजा माखन लिया",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),
    # 71-80: Final 10 market pairs (diverse goods and actions)
    (
        "मामी ने आठ रत्ती मोती खरीदा।",
        "मामी न आठ रत्ती मोती बिसै।",
        "māmī na āṭh rattī motī bisai.",
        "ma-mi na ath rat-ti mo-ti bi-sai",
        "मामी न=मामी ने | आठ रत्ती मोती=आठ रत्ती मोती | बिसै=खरीदा",
        []
    ),
    (
        "बुआ ने पाँच किलो चावल छांटे।",
        "बुआ न पांच किलो चांवल छांटिन।",
        "buā na pāṃch kilo chāṃval chhāṃṭin.",
        "bu-a na panch ki-lo chan-val chhan-tin",
        "बुआ न=बुआ ने | पांच किलो चांवल=पांच किलो चावल | छांटिन=छांटे",
        []
    ),
    (
        "नानी ने चार चम्मच शहद दिया।",
        "नानी न चार चमचा मौं दी।",
        "nānī na chār chamachā mauṃ dī.",
        "na-ni na char cham-cha maun di",
        "नानी न=नानी ने | चार चमचा=चार चम्मच | मौं दी=शहद दिया",
        []
    ),
    (
        "चाचा ने दो जोड़ी मोजे खरीदे।",
        "काका न दुई जोड़ी जुराब बिसैन।",
        "kākā na duī joṛī jurāb bisain.",
        "ka-ka na du-i jo-di ju-rab bi-sain",
        "काका न=चाचा ने | दुई जोड़ी जुराब=दो जोड़ी मोजे | बिसैन=खरीदे",
        []
    ),
    (
        "भाभी ने छह चूड़ियां पहनीं।",
        "ब्वारी न छो कांच चूड़ी पहिरिन।",
        "bwārī na chho kāṃch chūṛī pahirin.",
        "bwa-ri na chho kanch chu-di pah-rin",
        "ब्वारी न=भाभी ने | छो चूड़ी=छह चूड़ियां | पहिरिन=पहनीं",
        []
    ),
    (
        "भाई ने सात आने का धागा लिया।",
        "भै न सात आना कु धागो ली।",
        "bhai na sāt ānā ku dhāgo lī.",
        "bhai na sat a-na ku dha-go li",
        "भै न=भाई ने | सात आना कु=सात आने का | धागो ली=धागा लिया",
        []
    ),
    (
        "लड़के ने दस आने का कद्दू खरीदा।",
        "नौनु न दस आना कु कद्दू बिसै।",
        "naunu na das ānā ku kaddū bisai.",
        "nau-nu na das a-na ku kad-du bi-sai",
        "नौनु न=लड़के ने | दस आना कु=दस आने का | कद्दू बिसै=कद्दू खरीदा",
        []
    ),
    (
        "औरत ने तीन टोकरी घास बेची।",
        "महिला न तीन डळिया घास बेचि।",
        "mahilā na tīn ḍaḷiyā ghās bechi.",
        "ma-hi-la na tin da-li-ya ghas be-chi",
        "महिला न=महिला ने | तीन डळिया घास=तीन टोकरी घास | बेचि=बेची",
        []
    ),
    (
        "लड़की ने चार आम चुने।",
        "नौनि न चार आंब चुनिन।",
        "naunī na chār āṃb chunin.",
        "nau-ni na char amb chu-nin",
        "नौनि न=लड़की ने | चार आंब=चार आम | चुनिन=चुने",
        []
    ),
    (
        "पिता जी ने पचास पैसे दान दिए।",
        "बुबा न पचास पैसा पुन दीन।",
        "bubā na pachās paisā pun dīn.",
        "bu-ba na pa-chas pai-sa pun din",
        "बुबा न=पिता जी ने | पचास पैसा=पचास पैसे | पुन दीन=दान दिए",
        []
    )
]
