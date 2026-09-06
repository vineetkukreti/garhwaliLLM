# 80 pairs for C-NUMERALS-MEASURES-TIME-02
# domain: travel_transport, register: casual_peer, length: medium_7_14 (6 to 15 tokens in HI)

DATA_C2 = [
    # 1-10: Required entities & travel/transport numerals
    (
        "दीपक ने हरिद्वार से ऋषिकेश के लिए पचास रुपये का टिकट खरीदा।",
        "दीपक न हरिद्वार बटि ऋषिकेश खातिर पचास रुप्या कु टिकट बिसै।",
        "dīpak na haridvār baṭi ṛṣikesh khātir pachās rupyā ku ṭikaṭ bisai.",
        "di-pak na ha-rid-war ba-ti ri-shi-kesh kha-tir pa-chas rup-ya ku ti-kat bi-sai",
        "दीपक न=दीपक ने | हरिद्वार बटि=हरिद्वार से | पचास रुप्या कु=पचास रुपये का | टिकट बिसै=टिकट खरीदा",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}, {"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "महेश को बद्रीनाथ पहुँचने में लगभग सात घंटे का समय लगा।",
        "महेश तैं बद्रीनाथ पुँछण मा सात घंटा कु बगत लगि।",
        "maheś taiṃ badrīnāth puṃchhaṇ mā sāt ghaṃṭā ku bagat lagi.",
        "ma-hesh tain bad-ri-nath pun-chhan ma sat ghan-ta ku ba-gat la-gi",
        "महेश तैं=महेश को | बद्रीनाथ पुँछण मा=बद्रीनाथ पहुँचने में | सात घंटा कु बगत=सात घंटे का समय | लगि=लगा",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}, {"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "जगदीश ने टैक्सी चालक को तीन सौ रुपये का किराया चुकाया।",
        "जगदीश न टैक्सी ड्राइवर तैं तीन सौ रुप्या भाड़ो तिर्यो।",
        "jagadīś na ṭaiksī ḍrāīvar taiṃ tīn sau rupyā bhāṛo tiryo.",
        "jag-dish na taik-si drai-var tain tin sau rup-ya bha-do tir-yo",
        "जगदीश न=जगदीश ने | ड्राइवर तैं=चालक को | तीन सौ रुप्या भाड़ो=तीन सौ रुपये किराया | तिर्यो=चुकाया",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "हरीश सुबह छह बजे पहली सरकारी बस पकड़कर कोटद्वार गया।",
        "हरीश सबेर छो बजे पैली सरकारी बस पकड़ीक कोटद्वार गे।",
        "harīś saber chho baje pailī sarakārī bas pakaṛīk koṭadvār ge.",
        "ha-rish sa-ber chho ba-je pai-li sar-ka-ri bas pak-dik kot-dwar ge",
        "हरीश=हरीश | सबेर छो बजे=सुबह छह बजे | पैली बस पकड़ीक=पहली बस पकड़कर | कोटद्वार गे=कोटद्वार गया",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}, {"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "विनोद ने चार यात्रियों के लिए अग्रिम सीट आरक्षित करवाई।",
        "विनोद न चार जात्रियों खातिर पैली ही सीट बुक करै।",
        "vinod na chār jātriyoṃ khātir pailī hī sīṭ buk karai.",
        "vi-nod na char jat-ri-yon kha-tir pai-li hi sit buk ka-rai",
        "विनोद न=विनोद ने | चार जात्रियों खातिर=चार यात्रियों हेतु | सीट बुक करै=सीट आरक्षित करवाई",
        [{"surface": "विनोद", "type": "person", "copied_verbatim": True}]
    ),
    (
        "प्रकाश को स्टेशन तक पहुँचने में बीस मिनट का समय लगा।",
        "प्रकाश तैं स्टेशन पुँछण मा बीस मिनट कु बगत लगि।",
        "prakāś taiṃ sṭeśan puṃchhaṇ mā bīs minaṭ ku bagat lagi.",
        "pra-kash tain ste-shan pun-chhan ma bis mi-nat ku ba-gat la-gi",
        "प्रकाश तैं=प्रकाश को | स्टेशन पुँछण मा=स्टेशन पहुँचने में | बीस मिनट कु बगत=बीस मिनट का समय | लगि=लगा",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सुयाल जी ने हरिद्वार से नई मोटर गाड़ी खरीदी।",
        "सुयाल जी न हरिद्वार बटि नयि मोटर गाड़ी बिसै।",
        "suyāl jī na haridvār baṭi nayi moṭar gāṛī bisai.",
        "su-yal ji na ha-rid-war ba-ti na-yi mo-tar ga-di bi-sai",
        "सुयाल जी न=सुयाल जी ने | हरिद्वार बटि=हरिद्वार से | नयि मोटर गाड़ी बिसै=नई मोटर गाड़ी खरीदी",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}, {"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दीपक और महेश ने दस कोस की कठिन चढ़ाई नापी।",
        "दीपक अर महेश न दस कोस कि खरि चढ़ाई नापि।",
        "dīpak ar maheś na das kos ki khari chaṛhāī nāpi.",
        "di-pak ar ma-hesh na das kos ki kha-ri chad-ha-i na-pi",
        "दीपक अर महेश न=दीपक और महेश ने | दस कोस=दस कोस | खरि चढ़ाई नापि=कठिन चढ़ाई नापी",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}, {"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बद्रीनाथ मार्ग पर पंद्रह किलोमीटर आगे भारी भूस्खलन हुआ।",
        "बद्रीनाथ बाटा पर पंद्रह किलोमीटर अगाड़ी ठुलु पहार ढळि।",
        "badrīnāth bāṭā par paṃdrah kilomīṭar agāṛī ṭhulu pahār ḍhaḷi.",
        "bad-ri-nath ba-ta par pan-drah ki-lo-mi-tar a-ga-di thu-lu pa-har dha-li",
        "बद्रीनाथ बाटा पर=बद्रीनाथ मार्ग पर | पंद्रह किलोमीटर अगाड़ी=पंद्रह किलोमीटर आगे | पहार ढळि=भूस्खलन हुआ",
        [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "हरिद्वार रेलवे स्टेशन पर गाड़ी दो घंटे देरी से आई।",
        "हरिद्वार रेल स्टेशन पर गाड़ी दुई घंटा अबेर ऐ।",
        "haridvār rel sṭeśan par gāṛī duī ghaṃṭā aber ai.",
        "ha-rid-war rel ste-shan par ga-di du-i ghan-ta a-ber ai",
        "हरिद्वार स्टेशन पर=हरिद्वार स्टेशन पर | गाड़ी दुई घंटा अबेर ऐ=गाड़ी दो घंटे देरी से आई",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    # 11-20: Family & travel numerals + required vocab
    (
        "दादी ने यात्रा के रास्ते के लिए बीस अरसा बांधे।",
        "दादी न जात्रा का बाटा खातिर बीस अरसा बाँधिन।",
        "dādī na jātrā kā bāṭā khātir bīs arasā bām̐dhin.",
        "da-di na jat-ra ka ba-ta kha-tir bis ar-sa ban-dhin",
        "दादी न=दादी ने | बाटा खातिर=रास्ते हेतु | बीस अरसा बाँधिन=बीस अरसा बांधे",
        []
    ),
    (
        "दादा जी ने हरिद्वार के लिए तीन टिकट खरीदे।",
        "दादा जी न हरिद्वार खातिर तीन टिकट बिसैन।",
        "dādā jī na haridvār khātir tīn ṭikaṭ bisain.",
        "da-da ji na ha-rid-war kha-tir tin ti-kat bi-sain",
        "दादा जी न=दादा जी ने | हरिद्वार खातिर=हरिद्वार हेतु | तीन टिकट बिसैन=तीन टिकट खरीदे",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "माँ ने सफर के लिए टिफिन में स्वादिष्ट चैंसू रखा।",
        "ब्वै न सफर खातिर डिब्बा मा स्वादु चैंसू राखि।",
        "bwai na saphar khātir ḍibbā mā svādu chaiṃsū rākhi.",
        "bwai na sa-far kha-tir dib-ba ma swa-du chain-su rak-hi",
        "ब्वै न=माँ ने | सफर खातिर=सफर हेतु | डिब्बा मा चैंसू राखि=डिब्बे में चैंसू रखा",
        []
    ),
    (
        "चाची ने यात्रा के दौरान दोपहर में गाढ़ा फाणु खाया।",
        "काकी न जात्रा मा दुपहरी बखत गाड़ु फाणु खै।",
        "kākī na jātrā mā dupaharī bakhat gāṛu phāṇu khai.",
        "ka-ki na jat-ra ma du-pah-ri bak-hat ga-du fa-nu khai",
        "काकी न=चाची ने | जात्रा मा=यात्रा में | दुपहरी बखत=दोपहर के समय | फाणु खै=फाणु खाया",
        []
    ),
    (
        "बहन ने रास्ते में खाने के लिए आठ स्वाळि तलीं।",
        "भुली न बाटा मा खाण खातिर आठ स्वाळि तळिन।",
        "bhulī na bāṭā mā khāṇ khātir āṭh svāḷi taḷin.",
        "bhu-li na ba-ta ma khan kha-tir ath swa-li ta-lin",
        "भुली न=बहन ने | बाटा मा खाण खातिर=रास्ते में खाने हेतु | आठ स्वाळि तळिन=आठ स्वाळि तलीं",
        []
    ),
    (
        "दीदी को बस का किराया चालीस रुपये दीण च।",
        "दिदी तैं बस कु भाड़ो चालीस रुप्या दीण च।",
        "didī taiṃ bas ku bhāṛo chālīs rupyā dīṇ ch.",
        "di-di tain bas ku bha-do cha-lis rup-ya din ch",
        "दिदी तैं=दीदी को | बस कु भाड़ो=बस का किराया | चालीस रुप्या दीण च=चालीस रुपये देने हैं",
        []
    ),
    (
        "धियांण ने बस अड्डे से तीन सौ रुपये ल्हीण छन।",
        "धियांण न बस अड्डा बिटौ तीन सौ रुप्या ल्हीण छन।",
        "dhiyāṃṇ na bas aḍḍā biṭau tīn sau rupyā lhīṇ chhan.",
        "dhi-yan na bas ad-da bi-tau tin sau rup-ya lhin chhan",
        "धियांण न=धियांण ने | बस अड्डा बिटौ=बस अड्डे से | तीन सौ रुप्या ल्हीण छन=तीन सौ रुपये लेने हैं",
        []
    ),
    (
        "संधिण ने बद्रीनाथ यात्रा के लिए पचास अरसा दिए।",
        "संधिण न बद्रीनाथ जात्रा खातिर पचास अरसा दीन।",
        "saṃdhiṇ na badrīnāth jātrā khātir pachās arasā dīn.",
        "san-dhin na bad-ri-nath jat-ra kha-tir pa-chas ar-sa din",
        "संधिण न=समधिन ने | बद्रीनाथ जात्रा खातिर=बद्रीनाथ यात्रा हेतु | पचास अरसा दीन=पचास अरसा दिए",
        [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "यात्रियों को सुबह पांच बजे समय पर उठण च।",
        "जात्रियों तैं सबेर पांच बजे बगत पर उठण च।",
        "jātriyoṃ taiṃ saber pāṃch baje bagat par uṭhaṇ ch.",
        "jat-ri-yon tain sa-ber panch ba-je ba-gat par uth-an ch",
        "जात्रियों तैं=यात्रियों को | सबेर पांच बजे=सुबह पांच बजे | बगत पर उठण च=समय पर उठना है",
        []
    ),
    (
        "चालक को गाड़ी में तीन घंटे लगातार बैठण च।",
        "ड्राइवर तैं गाड़ी मा तीन घंटा लगातार बैठण च।",
        "ḍrāīvar taiṃ gāṛī mā tīn ghaṃṭā lagātār baiṭhaṇ ch.",
        "drai-var tain ga-di ma tin ghan-ta la-ga-tar bai-than ch",
        "ड्राइवर तैं=चालक को | गाड़ी मा=गाड़ी में | तीन घंटा बैठण च=तीन घंटे बैठना है",
        []
    ),
    # 21-30: Masculine subjects (पिता, काका, चाचा, मामा, भाई, लड़का) to balance gender
    (
        "पिता जी ने ऋषिकेश के लिए दो सीटें आरक्षित करवाईं।",
        "बुबा न ऋषिकेश खातिर दुई सीट बुक करैन।",
        "bubā na ṛṣikesh khātir duī sīṭ buk karain.",
        "bu-ba na ri-shi-kesh kha-tir du-i sit buk ka-rain",
        "बुबा न=पिता जी ने | ऋषिकेश खातिर=ऋषिकेश हेतु | दुई सीट बुक करैन=दो सीटें आरक्षित करवाईं",
        [{"surface": "ऋषिकेश", "type": "place", "copied_verbatim": True}]
    ),
    (
        "काका ने खच्चर वाले को अस्सी सिक्के थमाए।",
        "काका न खच्चर वाळा तैं अस्सी टँका थमैन।",
        "kākā na khachchar vāḷā taiṃ assī ṭaṃkā thamain.",
        "ka-ka na khach-char va-la tain as-si tan-ka tha-main",
        "काका न=काका ने | खच्चर वाळा तैं=खच्चर वाले को | अस्सी टँका थमैन=अस्सी सिक्के थमाए",
        []
    ),
    (
        "चाचा ने पालकी ढोने वालों को बीस पैसे इनाम दिया।",
        "काका न डंडी वाळों तैं बीस पैसा इनाम दीन।",
        "kākā na ḍaṃḍī vāḷoṃ taiṃ bīs paisā inām dīn.",
        "ka-ka na dan-di va-lon tain bis pai-sa i-nam din",
        "काका न=चाचा ने | डंडी वाळों तैं=पालकी वालों को | बीस पैसा इनाम दीन=बीस पैसे इनाम दिया",
        []
    ),
    (
        "मामा जी ने श्रीनगर से नई साइकिल खरीदी।",
        "मामा जी न श्रीनगर बटि नयि साइकिल बिसै।",
        "māmā jī na śrīnagar baṭi nayi sāikil bisai.",
        "ma-ma ji na shri-na-gar ba-ti na-yi sa-i-kil bi-sai",
        "मामा जी न=मामा जी ने | श्रीनगर बटि=श्रीनगर से | नयि साइकिल बिसै=नई साइकिल खरीदी",
        [{"surface": "श्रीनगर", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भाई ने मोटरसाइकिल में तीन सौ का पेट्रोल भरवाया।",
        "भै न मोटर मा तीन सौ कु तेल भरै।",
        "bhai na moṭar mā tīn sau ku tel bharai.",
        "bhai na mo-tar ma tin sau ku tel bha-rai",
        "भै न=भाई ने | मोटर मा=मोटर में | तीन सौ कु तेल भरै=तीन सौ का पेट्रोल भरवाया",
        []
    ),
    (
        "बड़े भाई ने चार साथियों के साथ जीप किराए पर ली।",
        "दाजु न चार साथियों दगड़ि जीप भाड़ै ल्ही।",
        "dāju na chār sāthiyoṃ dagaṛi jīp bhāṛai lhī.",
        "da-ju na char sa-thi-yon dag-di jip bha-dai lhi",
        "दाजु न=बड़े भाई ने | चार साथियों दगड़ि=चार साथियों के साथ | जीप भाड़ै ल्ही=जीप किराए पर ली",
        []
    ),
    (
        "लड़के ने बस के पायदान पर दस मिनट बिताए।",
        "नौनु न बस कि पैड़ी पर दस मिनट कटैन।",
        "naunu na bas ki paiṛī par das minaṭ kaṭain.",
        "nau-nu na bas ki pai-di par das mi-nat ka-tain",
        "नौनु न=लड़के ने | बस कि पैड़ी पर=बस के पायदान पर | दस मिनट कटैन=दस मिनट बिताए",
        []
    ),
    (
        "बेटा हरिद्वार से शाम सात बजे गाँव लौटा।",
        "बेटु हरिद्वार बटि संज्या सात बजे घौर बौड़ि।",
        "beṭu haridvār baṭi saṃjyā sāt baje ghaur bauṛi.",
        "be-tu ha-rid-war ba-ti sanj-ya sat ba-je ghaur baud-i",
        "बेटु=बेटा | हरिद्वार बटि=हरिद्वार से | संज्या सात बजे=शाम सात बजे | घौर बौड़ि=गाँव लौटा",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "आदमी ने घोड़े वाले को पचास रुपये मजदूरी दी।",
        "मनखि न घोड़ा वाळा तैं पचास रुप्या मजूरी दी।",
        "manakhi na ghoṛā vāḷā taiṃ pachās rupyā majūrī dī.",
        "man-khi na gho-da va-la tain pa-chas rup-ya ma-ju-ri di",
        "मनखि न=आदमी ने | घोड़ा वाळा तैं=घोड़े वाले को | पचास रुप्या मजूरी दी=पचास रुपये मजदूरी दी",
        []
    ),
    (
        "पुरुष वर्ग ने बद्रीनाथ की कठिन चढ़ाई पार की।",
        "मददों न बद्रीनाथ कि खरि चढ़ाई पार करि।",
        "madadoṃ na badrīnāth ki khari chaṛhāī pār kari.",
        "mad-don na bad-ri-nath ki kha-ri chad-ha-i par ka-ri",
        "मददों न=पुरुषों ने | बद्रीनाथ कि चढ़ाई=बद्रीनाथ की चढ़ाई | पार करि=पार की",
        [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    # 31-40: Female subjects & travel schedules
    (
        "माँ ने सुबह छह बजे गर्म चाय पी।",
        "ब्वै न सबेर छो बजे ताति चाय पी।",
        "bwai na saber chho baje tāti chāy pī.",
        "bwai na sa-ber chho ba-je ta-ti chay pi",
        "ब्वै न=माँ ने | सबेर छो बजे=सुबह छह बजे | ताति चाय पी=गर्म चाय पी",
        []
    ),
    (
        "दादी ने चार तीर्थस्थलों के दर्शन किए।",
        "दादी न चार तीर्थ ठौरूं का दर्शन करिन।",
        "dādī na chār tīrtha ṭhaurūṃ kā darśan karin.",
        "da-di na char tir-tha thau-run ka dar-shan ka-rin",
        "दादी न=दादी ने | चार तीर्थ ठौरूं का=चार तीर्थस्थलों के | दर्शन करिन=दर्शन किए",
        []
    ),
    (
        "दीदी ने कर्णप्रयाग की धर्मशाला में दो पहर विश्राम किया।",
        "दिदी न कर्णप्रयाग कि धरमशाळा मा दुई पहर बिसराम करि।",
        "didī na karṇaprayāg ki dharamśāḷā mā duī pahar bisarām kari.",
        "di-di na kar-na-pra-yag ki dha-ram-sha-la ma du-i pa-har bis-ram ka-ri",
        "दिदी न=दीदी ने | कर्णप्रयाग कि धरमशाळा मा=कर्णप्रयाग की धर्मशाला में | दुई पहर बिसराम करि=दो पहर विश्राम किया",
        [{"surface": "कर्णप्रयाग", "type": "place", "copied_verbatim": True}]
    ),
    (
        "बहन ने खिड़की वाली सीट पर बैठकर सफर किया।",
        "भुली न मोरी कि सीट पर बैठिक सफर करि।",
        "bhulī na morī ki sīṭ par baiṭhik saphar kari.",
        "bhu-li na mo-ri ki sit par bai-thik sa-far ka-ri",
        "भुली न=बहन ने | मोरी कि सीट पर=खिड़की वाली सीट पर | सफर करि=सफर किया",
        []
    ),
    (
        "चाची ने बस स्टैंड पर आधा घंटा इंतजार किया।",
        "काकी न बस अड्डा पर अधो घंटा बाट हेरि।",
        "kākī na bas aḍḍā par adho ghaṃṭā bāṭ heri.",
        "ka-ki na bas ad-da par a-dho ghan-ta bat he-ri",
        "काकी न=चाची ने | अड्डा पर=अड्डे पर | अधो घंटा बाट हेरि=आधा घंटा इंतजार किया",
        []
    ),
    (
        "धियांण ने ससुराल जाने के लिए नया बैग खरीदा।",
        "धियांण न सौरास जाण खातिर नयु थैलो बिसै।",
        "dhiyāṃṇ na saurās jāṇ khātir nayu thailo bisai.",
        "dhi-yan na sau-ras jan kha-tir na-yu thai-lo bi-sai",
        "धियांण न=धियांण ने | सौरास जाण खातिर=ससुराल जाने हेतु | नयु थैलो बिसै=नया बैग खरीदा",
        []
    ),
    (
        "संधिण ने बद्रीनाथ जाने वाले यात्रियों को भोजन कराया।",
        "संधिण न बद्रीनाथ जाण वाळा जात्रियों तैं भात ख्वालै।",
        "saṃdhiṇ na badrīnāth jāṇ vāḷā jātriyoṃ taiṃ bhāt khwālai.",
        "san-dhin na bad-ri-nath jan va-la jat-ri-yon tain bhat khwa-lai",
        "संधिण न=समधिन ने | बद्रीनाथ जाण वाळा जात्रियों तैं=बद्रीनाथ जाने वाले यात्रियों को | भात ख्वालै=भोजन कराया",
        [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "लड़की ने गोपेश्वर के मेले में दो घड़ी सैर की।",
        "नौनि न गोपेश्वर का कौथिक मा दुई घड़ी सैर करि।",
        "naunī na gopeśvar kā kauthik mā duī ghaṛī sair kari.",
        "nau-ni na go-pesh-war ka kau-thik ma du-i gha-di sair ka-ri",
        "नौनि न=लड़की ने | गोपेश्वर का कौथिक मा=गोपेश्वर के मेले में | दुई घड़ी सैर करि=दो घड़ी सैर की",
        [{"surface": "गोपेश्वर", "type": "place", "copied_verbatim": True}]
    ),
    (
        "महिला ने नाव खेने वाले को चालीस तांबे के पैसे दिए।",
        "महिला न मल्लाह तैं चालीस तामा का पैसा दीन।",
        "mahilā na mallāh taiṃ chālīs tāmā kā paisā dīn.",
        "ma-hi-la na mal-lah tain cha-lis ta-ma ka pai-sa din",
        "महिला न=महिला ने | मल्लाह तैं=नाव खेने वाले को | तामा का पैसा दीन=तांबे के पैसे दिए",
        []
    ),
    (
        "नानी ने हरिद्वार यात्रा में तीन सौ रुपये खर्च किए।",
        "नानी न हरिद्वार जात्रा मा तीन सौ रुप्या खरच करिन।",
        "nānī na haridvār jātrā mā tīn sau rupyā kharach karin.",
        "na-ni na ha-rid-war jat-ra ma tin sau rup-ya kha-rach ka-rin",
        "नानी न=नानी ने | हरिद्वार जात्रा मा=हरिद्वार यात्रा में | रुप्या खरच करिन=रुपये खर्च किए",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    # 41-50: Travel distances, tickets & times
    (
        "दीपक ने बद्रीनाथ के मंदिर में पचास रुपये चढ़ाए।",
        "दीपक न बद्रीनाथ का मंदर मा पचास रुप्या चढ़ैन।",
        "dīpak na badrīnāth kā maṃdar mā pachās rupyā chaṛhain.",
        "di-pak na bad-ri-nath ka man-dar ma pa-chas rup-ya chad-hain",
        "दीपक न=दीपक ने | बद्रीनाथ का मंदर मा=बद्रीनाथ के मंदिर में | पचास रुप्या चढ़ैन=पचास रुपये चढ़ाए",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}, {"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "महेश ने हरिद्वार बस अड्डे पर दो घंटे बिताए।",
        "महेश न हरिद्वार बस अड्डा पर दुई घंटा कटैन।",
        "maheś na haridvār bas aḍḍā par duī ghaṃṭā kaṭain.",
        "ma-hesh na ha-rid-war bas ad-da par du-i ghan-ta ka-tain",
        "महेश न=महेश ने | हरिद्वार बस अड्डा पर=हरिद्वार बस अड्डे पर | दुई घंटा कटैन=दो घंटे बिताए",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}, {"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "जगदीश को पैदल चढ़ाई में चार घंटे का समय लगा।",
        "जगदीश तैं पैंदल चढ़ाई मा चार घंटा कु बगत लगि।",
        "jagadīś taiṃ paiṃdal chaṛhāī mā chār ghaṃṭā ku bagat lagi.",
        "jag-dish tain pain-dal chad-ha-i ma char ghan-ta ku ba-gat la-gi",
        "जगदीश तैं=जगदीश को | चढ़ाई मा=चढ़ाई में | चार घंटा कु बगत लगि=चार घंटे का समय लगा",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "हरीश ने बद्रीनाथ जाने वाली गाड़ी का नंबर नोट किया।",
        "हरीश न बद्रीनाथ जाण वाळि गाड़ी कु नंबर लिखि।",
        "harīś na badrīnāth jāṇ vāḷi gāṛī ku naṃbar likhi.",
        "ha-rish na bad-ri-nath jan va-li ga-di ku nam-bar lik-hi",
        "हरीश न=हरीश ने | बद्रीनाथ जाण वाळि गाड़ी कु=बद्रीनाथ जाने वाली गाड़ी का | नंबर लिखि=नंबर लिखा",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}, {"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "विनोद ने साठ किलोमीटर की यात्रा दो घंटे में पूरी की।",
        "विनोद न साठ किलोमीटर कि जात्रा दुई घंटा मा पूरी करि।",
        "vinod na sāṭh kilomīṭar ki jātrā duī ghaṃṭā mā pūrī kari.",
        "vi-nod na sath ki-lo-mi-tar ki jat-ra du-i ghan-ta ma pu-ri ka-ri",
        "विनोद न=विनोद ने | साठ किलोमीटर जात्रा=साठ किमी यात्रा | पूरी करि=पूरी की",
        [{"surface": "विनोद", "type": "person", "copied_verbatim": True}]
    ),
    (
        "प्रकाश सुबह सात बजे हरिद्वार से अपनी यात्रा शुरू करेगा।",
        "प्रकाश सबेर सात बजे हरिद्वार बटि अपणि जात्रा शुरू करळु।",
        "prakāś saber sāt baje haridvār baṭi apṇī jātrā śurū karaḷu.",
        "pra-kash sa-ber sat ba-je ha-rid-war ba-ti ap-ni jat-ra shu-ru kar-lu",
        "प्रकाश=प्रकाश | सबेर सात बजे=सुबह सात बजे | हरिद्वार बटि=हरिद्वार से | जात्रा शुरू करळु=यात्रा शुरू करेगा",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}, {"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "सुयाल जी ने बस की छत पर चार बोरियां रखीं।",
        "सुयाल जी न बस कि मुंड पर चार बोरी राखिन।",
        "suyāl jī na bas ki muṃḍ par chār borī rākhin.",
        "su-yal ji na bas ki mund par char bo-ri rak-hin",
        "सुयाल जी न=सुयाल जी ने | बस कि मुंड पर=बस की छत पर | चार बोरी राखिन=चार बोरियां रखीं",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "दीपक ने चुंगी नाके पर सरकारी महसूल चुकाया।",
        "दीपक न चुंगी नाका पर सरकारी महसूल तिर्यो।",
        "dīpak na chuṃgī nākā par sarakārī mahasūl tiryo.",
        "di-pak na chun-gi na-ka par sar-ka-ri mah-sul tir-yo",
        "दीपक न=दीपक ने | चुंगी नाका पर=चुंगी नाके पर | सरकारी महसूल तिर्यो=सरकारी कर चुकाया",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश ने रेलवे काउंटर से तीन आरक्षित टिकट प्राप्त किए।",
        "महेश न रेल खिड़की बिटौ तीन रिजर्व टिकट ल्हीन।",
        "maheś na rel khiṛakī biṭau tīn rijarva ṭikaṭ lhīn.",
        "ma-hesh na rel khid-ki bi-tau tin ri-jarv ti-kat lhin",
        "महेश न=महेश ने | रेल खिड़की बिटौ=रेल काउंटर से | तीन टिकट ल्हीन=तीन टिकट लिए",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश को हरिद्वार पहुँचने में चालीस मिनट और लगेंगे।",
        "जगदीश तैं हरिद्वार पुँछण मा चालीस मिनट और लगळा।",
        "jagadīś taiṃ haridvār puṃchhaṇ mā chālīs minaṭ aur lagaḷā.",
        "jag-dish tain ha-rid-war pun-chhan ma cha-lis mi-nat aur lag-la",
        "जगदीश तैं=जगदीश को | हरिद्वार पुँछण मा=हरिद्वार पहुँचने में | चालीस मिनट लगळा=चालीस मिनट लगेंगे",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}, {"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    # 51-60: Further diverse transport pairs with varied vehicles & nouns
    (
        "चालक ने जीप में दस सवारियां बिठाईं।",
        "ड्राइवर न जीप मा दस सवारी बैठैन।",
        "ḍrāīvar na jīp mā das savārī baiṭhain.",
        "drai-var na jip ma das sa-va-ri bai-thain",
        "ड्राइवर न=चालक ने | जीप मा=जीप में | दस सवारी बैठैन=दस सवारियां बिठाईं",
        []
    ),
    (
        "यात्री ने खच्चर वाले को अस्सी सिक्के मजदूरी दी।",
        "जात्री न खच्चरबाळ तैं अस्सी टँका मजूरी दी।",
        "jātrī na khachcharabāḷ taiṃ assī ṭaṃkā majūrī dī.",
        "jat-ri na khach-char-bal tain as-si tan-ka ma-ju-ri di",
        "जात्री न=यात्री ने | खच्चरबाळ तैं=खच्चर वाले को | अस्सी टँका मजूरी दी=अस्सी सिक्के मजदूरी दी",
        []
    ),
    (
        "पथिक ने धर्मशाला में दो घंटे आराम किया।",
        "बटोही न चट्टी मा दुई घंटा आराम करि।",
        "baṭohī na chaṭṭī mā duī ghaṃṭā ārām kari.",
        "ba-to-hi na chat-ti ma du-i ghan-ta a-ram ka-ri",
        "बटोही न=पथिक ने | चट्टी मा=धर्मशाला में | दुई घंटा आराम करि=दो घंटे आराम किया",
        []
    ),
    (
        "सवारी ने बस की खिड़की से तीन नदियां देखीं।",
        "सवारी न बस कि मोरी बटि तीन नदियां देखिन।",
        "savārī na bas ki morī baṭi tīn nadiyāṃ dekhin.",
        "sa-va-ri na bas ki mo-ri ba-ti tin na-di-yan dek-hin",
        "सवारी न=सवारी ने | मोरी बटि=खिड़की से | तीन नदियां देखिन=तीन नदियां देखीं",
        []
    ),
    (
        "कुली ने दो भारी संदूक गाड़ी पर लादे।",
        "मजदूर न दुई भारी संदूक गाड़ी पर लादिन।",
        "majadūr na duī bhārī saṃdūk gāṛī par lādin.",
        "maj-dur na du-i bha-ri san-duk ga-di par la-din",
        "मजदूर न=मजदूर ने | दुई भारी संदूक=दो भारी संदूक | गाड़ी पर लादिन=गाड़ी पर लादे",
        []
    ),
    (
        "पर्यटक ने गाइड को पांच सौ रुपये दक्षिणा दी।",
        "सैलानी न गाइड तैं पांच सौ रुप्या भेंट दी।",
        "sailānī na gāiḍ taiṃ pāṃch sau rupyā bheṃṭ dī.",
        "sai-la-ni na ga-id tain panch sau rup-ya bhent di",
        "सैलानी न=पर्यटक ने | गाइड तैं=गाइड को | पांच सौ रुप्या भेंट दी=पाँच सौ रुपये दक्षिणा दी",
        []
    ),
    (
        "सिपाही ने चेक पोस्ट पर पांच गाड़ियां रोकीं।",
        "सिपाही न चौकी पर पांच गाड़ियां रोकिन।",
        "sipāhī na chaukī par pāṃch gāṛiyāṃ rokin.",
        "si-pa-hi na chau-ki par panch ga-di-yan rok-in",
        "सिपाही न=सिपाही ने | चौकी पर=चेक पोस्ट पर | पांच गाड़ियां रोकिन=पाँच गाड़ियां रोकीं",
        []
    ),
    (
        "पहरेदार ने रात बारह बजे फाटक बंद किया।",
        "चौकीदार न रात बारह बजे फाटक बंद करि।",
        "chaukīdār na rāt bārah baje phāṭak baṃd kari.",
        "chau-ki-dar na rat ba-rah ba-je fa-tak band ka-ri",
        "चौकीदार न=पहरेदार ने | रात बारह बजे=रात बारह बजे | फाटक बंद करि=फाटक बंद किया",
        []
    ),
    (
        "डॉक्टर ने एंबुलेंस में घायल को प्राथमिक उपचार दिया।",
        "डाक्टर न एंबुलेंस मा चोट्या तैं दवाई दी।",
        "ḍākṭar na eṃbuleṃs mā choṭyā taiṃ davāī dī.",
        "dak-tar na em-bu-lens ma chot-ya tain da-va-i di",
        "डाक्टर न=डॉक्टर ने | एंबुलेंस मा=एंबुलेंस में | दवाई दी=उपचार दिया",
        []
    ),
    (
        "अध्यापक ने छात्रों को पांच घंटे तक घुमाया।",
        "मास्टर न नौनों तैं पांच घंटा तकि हिंडै।",
        "māsṭar na naunoṃ taiṃ pāṃch ghaṃṭā taki hiṃḍai.",
        "mas-tar na nau-non tain panch ghan-ta ta-ki hin-dai",
        "मास्टर न=शिक्षक ने | नौनों तैं=छात्रों को | पांच घंटा हिंडै=पाँच घंटे घुमाया",
        []
    ),
    # 61-70: Further transport details
    (
        "पिता जी ने हरिद्वार से कोटद्वार तक टैक्सी की।",
        "बुबा न हरिद्वार बटि कोटद्वार तकि टैक्सी करि।",
        "bubā na haridvār baṭi koṭadvār taki ṭaiksī kari.",
        "bu-ba na ha-rid-war ba-ti kot-dwar ta-ki taik-si ka-ri",
        "बुबा न=पिता जी ने | हरिद्वार बटि=हरिद्वार से | टैक्सी करि=टैक्सी की",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}, {"surface": "कोटद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "काका ने बद्रीनाथ जाने वाली गाड़ी में दो सीटें लीं।",
        "काका न बद्रीनाथ जाण वाळि गाड़ी मा दुई सीट ल्हीन।",
        "kākā na badrīnāth jāṇ vāḷi gāṛī mā duī sīṭ lhīn.",
        "ka-ka na bad-ri-nath jan va-li ga-di ma du-i sit lhin",
        "काका न=काका ने | बद्रीनाथ जाण वाळि गाड़ी मा=बद्रीनाथ जाने वाली गाड़ी में | दुई सीट ल्हीन=दो सीटें लीं",
        [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "चाचा ने टैक्सी वाले को छह सौ रुपये दिए।",
        "चाचा न टैक्सी वाळा तैं छो सौ रुप्या दीन।",
        "chāchā na ṭaiksī vāḷā taiṃ chho sau rupyā dīn.",
        "cha-cha na taik-si va-la tain chho sau rup-ya din",
        "चाचा न=चाचा ने | टैक्सी वाळा तैं=टैक्सी वाले को | छो सौ रुप्या दीन=छह सौ रुपये दिए",
        []
    ),
    (
        "मामा ने बस कंडक्टर से दो टिकट मांगे।",
        "मामा न बस कंडक्टर बिटौ दुई टिकट मँगैन।",
        "māmā na bas kaṃḍakṭar biṭau duī ṭikaṭ maṃgain.",
        "ma-ma na bas kan-dak-tar bi-tau du-i ti-kat man-gain",
        "मामा न=मामा ने | कंडक्टर बिटौ=कंडक्टर से | दुई टिकट मँगैन=दो टिकट मांगे",
        []
    ),
    (
        "दादा जी ने हरिद्वार तक पहुंचने में पांच घंटे लगाए।",
        "दादा जी न हरिद्वार पुँछण मा पांच घंटा लगैन।",
        "dādā jī na haridvār puṃchhaṇ mā pāṃch ghaṃṭā lagain.",
        "da-da ji na ha-rid-war pun-chhan ma panch ghan-ta la-gain",
        "दादा जी न=दादा जी ने | हरिद्वार पुँछण मा=हरिद्वार पहुँचने में | पांच घंटा लगैन=पांच घंटे लगाए",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भतीजे ने पंचर लगाने वाले को दस आने मजदूरी दी।",
        "भतीजा न पंचर लगौण्या तैं दस आना मजूरी दी।",
        "bhatījā na paṃchar lagauṇyā taiṃ das ānā majūrī dī.",
        "bha-ti-ja na pan-char lag-aun-ya tain das a-na ma-ju-ri di",
        "भतीजा न=भतीजे ने | पंचर लगौण्या तैं=पंचर लगाने वाले को | दस आना मजूरी दी=दस आने मजदूरी दी",
        []
    ),
    (
        "भांजे ने बस स्टैंड से तीन बोतल पानी लिया।",
        "भणज्या न बस अड्डा बिटौ तीन बोतल पाणी ली।",
        "bhaṇajyā na bas aḍḍā biṭau tīn botal pāṇī lī.",
        "bhanj-ya na bas ad-da bi-tau tin bo-tal pa-ni li",
        "भणज्या न=भांजे ने | अड्डा बिटौ=अड्डे से | तीन बोतल पाणी ली=तीन बोतल पानी लिया",
        []
    ),
    (
        "देवर ने रेलवे टिकट पर साठ रुपये खर्च किए।",
        "द्यौर न रेल टिकट पर साठ रुप्या खरच करिन।",
        "dyaur na rel ṭikaṭ par sāṭh rupyā kharach karin.",
        "dyaur na rel ti-kat par sath rup-ya kha-rach ka-rin",
        "द्यौर न=देवर ने | टिकट पर=टिकट पर | साठ रुप्या खरच करिन=साठ रुपये खर्च किए",
        []
    ),
    (
        "जेठ ने हरिद्वार जाने हेतु नई पगड़ी बांधी।",
        "जिठ न हरिद्वार जाण खातिर नयि पाग बाँधि।",
        "jiṭh na haridvār jāṇ khātir nayi pāg bām̐dhi.",
        "jith na ha-rid-war jan kha-tir na-yi pag ban-dhi",
        "जिठ न=जेठ ने | हरिद्वार जाण खातिर=हरिद्वार जाने हेतु | नयि पाग बाँधि=नई पगड़ी बांधी",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "ससुर ने दामाद को विदाई में हजार रुपये दिए।",
        "ससुर न ज्वै तैं बिदाई मा हजार रुप्या दीन।",
        "sasur na jwai taiṃ bidāī mā hajār rupyā dīn.",
        "sa-sur na jwai tain bi-da-i ma ha-jar rup-ya din",
        "ससुर न=ससुर ने | ज्वै तैं=दामाद को | हजार रुप्या दीन=हजार रुपये दिए",
        []
    ),
    # 71-80: Final 10 transport pairs
    (
        "हरीश ने बद्रीनाथ की यात्रा तीन दिन में पूरी की।",
        "हरीश न बद्रीनाथ कि जात्रा तीन दिन मा पूरी करि।",
        "harīś na badrīnāth ki jātrā tīn din mā pūrī kari.",
        "ha-rish na bad-ri-nath ki jat-ra tin din ma pu-ri ka-ri",
        "हरीश न=हरीश ने | बद्रीनाथ जात्रा=बद्रीनाथ यात्रा | पूरी करि=पूरी की",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}, {"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दादा ने हरिद्वार जाने के लिए सुबह चार बजे स्नान किया।",
        "दादा न हरिद्वार जाण खातिर सबेर चार बजे न्है।",
        "dādā na haridvār jāṇ khātir saber chār baje nhai.",
        "da-da na ha-rid-war jan kha-tir sa-ber char ba-je nhai",
        "दादा न=दादा ने | हरिद्वार जाण खातिर=हरिद्वार जाने हेतु | सबेर चार बजे न्है=सुबह चार बजे स्नान किया",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "माँ ने रास्ते के लिए बीस रोटियां तैयार कीं।",
        "ब्वै न बाटा खातिर बीस रोटियां त्यार करिन।",
        "bwai na bāṭā khātir bīs roṭiyāṃ tyār karin.",
        "bwai na ba-ta kha-tir bis rot-i-yan tyar ka-rin",
        "ब्वै न=माँ ने | बाटा खातिर=रास्ते हेतु | रोटियां त्यार करिन=रोटियां तैयार कीं",
        []
    ),
    (
        "भाई ने पचास रुपये की पानी की बोतल खरीदी।",
        "भै न पचास रुप्या कि पाणी कि बोतल बिसै।",
        "bhai na pachās rupyā ki pāṇī ki botal bisai.",
        "bhai na pa-chas rup-ya ki pa-ni ki bo-tal bi-sai",
        "भै न=भाई ने | पचास रुप्या कि=पचास रुपये की | बोतल बिसै=बोतल खरीदी",
        []
    ),
    (
        "चाचा ने बस में तीन घंटे तक भजन गाए।",
        "काका न बस मा तीन घंटा तकि भजन गैन।",
        "kākā na bas mā tīn ghaṃṭā taki bhajan gain.",
        "ka-ka na bas ma tin ghan-ta ta-ki bha-jan gain",
        "काका न=चाचा ने | बस मा=बस में | तीन घंटा भजन गैन=तीन घंटे भजन गाए",
        []
    ),
    (
        "धियांण ने हरिद्वार से नई चूड़ियां खरीदीं।",
        "धियांण न हरिद्वार बटि नयि चूड़ियां बिसैन।",
        "dhiyāṃṇ na haridvār baṭi nayi chūṛiyāṃ bisain.",
        "dhi-yan na ha-rid-war ba-ti na-yi chu-di-yan bi-sain",
        "धियांण न=धियांण ने | हरिद्वार बटि=हरिद्वार से | चूड़ियां बिसैन=चूड़ियां खरीदीं",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "संधिण ने बद्रीनाथ जाने के लिए सौ रुपये का प्रसाद लिया।",
        "संधिण न बद्रीनाथ जाण खातिर सौ रुप्या कु प्रसाद ली।",
        "saṃdhiṇ na badrīnāth jāṇ khātir sau rupyā ku prasād lī.",
        "san-dhin na bad-ri-nath jan kha-tir sau rup-ya ku pra-sad li",
        "संधिण न=समधिन ने | बद्रीनाथ जाण खातिर=बद्रीनाथ जाने हेतु | प्रसाद ली=प्रसाद लिया",
        [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "सुयाल जी ने बद्रीनाथ जाने के लिए गर्म कपड़े खरीदे।",
        "सुयाल जी न बद्रीनाथ जाण खातिर ताता कपड़ा बिसैन।",
        "suyāl jī na badrīnāth jāṇ khātir tātā kapaṛā bisain.",
        "su-yal ji na bad-ri-nath jan kha-tir ta-ta kap-da bi-sain",
        "सुयाल जी न=सुयाल जी ने | बद्रीनाथ जाण खातिर=बद्रीनाथ जाने हेतु | ताता कपड़ा बिसैन=गर्म कपड़े खरीदे",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}, {"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दीपक ने वाहन की टंकी में आठ लीटर तेल भरवाया।",
        "दीपक न गाड़ी कि टंकी मा आठ लीटर तेल भरै।",
        "dīpak na gāṛī ki ṭaṃkī mā āṭh līṭar tel bharai.",
        "di-pak na ga-di ki tan-ki ma ath li-tar tel bha-rai",
        "दीपक न=दीपक ने | टंकी मा=टंकी में | आठ लीटर तेल भरै=आठ लीटर तेल भरवाया",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "भाई ने बद्रीनाथ के मंदिर में पचास रुपये दान किए।",
        "भै न बद्रीनाथ का मंदर मा पचास रुप्या पुन दीन।",
        "bhai na badrīnāth kā maṃdar mā pachās rupyā pun dīn.",
        "bhai na bad-ri-nath ka man-dar ma pa-chas rup-ya pun din",
        "भै न=भाई ने | बद्रीनाथ का मंदर मा=बद्रीनाथ के मंदिर में | पुन दीन=दान किए",
        [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    )
]
