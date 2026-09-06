# 70 pairs for C-NAMED-ENTITY-PASSTHROUGH-04
# domain: modern_tech, register: casual_peer, length: long_15_25

DATA_C2 = [
    # 1-10: Required entities & modern tech + required vocab (काफल, तिमला, बुरांश, दयुराण, नातींण, रोट)
    (
        "कंडवाल जी की नातिन ने गांव में बैठकर लैपटॉप कंप्यूटर पर दिल्ली के कॉलेज की ऑनलाइन कक्षा में भाग लिया।",
        "कंडवाल जी कि नातींण न गौं मा बैठिक लैपटॉप पर दिल्ली का कॉलेज कि ऑनलाइन पढ़ाई मा हिस्सा ली।",
        "kaṃḍavāl jī ki nātīṃṇ na gauṃ mā baiṭhik laipṭôp par dillī kā kôlej ki ônalāin paṛhāī mā hissā lī.",
        "kan-dwal ji ki na-tin na gaun ma bai-thik laip-top par dil-li ka ko-lej ki on-line pad-ha-i ma his-sa li",
        "कंडवाल जी कि नातींण न=कंडवाल जी की नातिन ने | गौं मा बैठिक=गाँव में बैठकर | दिल्ली का कॉलेज कि=दिल्ली के कॉलेज की | ऑनलाइन पढ़ाई मा=ऑनलाइन कक्षा में | हिस्सा ली=भाग लिया",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}, {"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "सुयाल जी के बेटे ने मुंबई में सॉफ्टवेयर कंपनी में काम करते हुए अपने गाँव के लिए सोलर पैनल ऑनलाइन खरीदे।",
        "सुयाल जी का बेटु न मुंबई मा कंप्यूटर कंपनी मा काम करदा हुंया अपणा गौं खातिर सोलर पैनल मँगैन।",
        "suyāl jī kā beṭu na muṃbaī mā kaṃpyūṭar kaṃpanī mā kām kardā huṃyā apṇā gauṃ khātir solar painal maṃgain.",
        "su-yal ji ka be-tu na mum-bai ma kam-pyu-tar kam-pa-ni ma kam kar-da hun-ya ap-na gaun kha-tir so-lar pai-nal man-gain",
        "सुयाल जी का बेटु न=सुयाल जी के बेटे ने | मुंबई मा=मुंबई में | काम करदा हुंया=काम करते हुए | सोलर पैनल मँगैन=सोलर पैनल मंगाए",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}, {"surface": "मुंबई", "type": "place", "copied_verbatim": True}]
    ),
    (
        "गाँव के बच्चों ने जंगल से पके हुए काफल तोड़कर स्मार्टफोन के कैमरे से सुंदर तस्वीरें खींची और मित्रों को भेजीं।",
        "गौं का नौनों न बण बटि ताज्या काफल तोड़िक मोबाइल कैमरा सेति सुघर फोटो खींची अर साथियों तैं भेजीं।",
        "gauṃ kā naunoṃ na baṇ baṭi tājyā kāphal toṛik mobāil kaimarā seti sughar phoṭo khīṃchī ar sāthiyoṃ taiṃ bhejīṃ.",
        "gaun ka nau-non na ban ba-ti taj-ya ka-fal tod-ik mo-bail kai-ma-ra se-ti su-ghar fo-to khin-chi ar sa-thi-yon tain bhe-jin",
        "गौं का नौनों न=गाँव के बच्चों ने | काफल तोड़िक=काफल तोड़कर | मोबाइल कैमरा सेति=मोबाइल कैमरे से | फोटो खींची=तस्वीरें खींची | साथियों तैं भेजीं=मित्रों को भेजीं",
        [{"surface": "काफल", "type": "other", "copied_verbatim": True}]
    ),
    (
        "मेरी देवरानी ने पहाड़ी तिमला के मीठे फल चुनकर सोशल मीडिया ऐप पर पहाड़ी व्यंजनों की नई वीडियो साझा की।",
        "म्यरि दयुराण न पहाड़ी तिमला चुनिक इंटरनेट ऐप पर पहाड़ी पकवानां कि नयि वीडियो साझी करि।",
        "myari dayurāṇ na pahāṛī timalā chunik iṃṭaranaiṭ aip par pahāṛī pakavānāṃ ki nayi vīḍiyo sājhī kari.",
        "mya-ri day-ran na pa-ha-di tim-la chu-nik in-tar-net aip par pa-ha-di pak-va-nan ki na-yi vi-di-yo saj-hi ka-ri",
        "म्यरि दयुराण न=मेरी देवरानी ने | तिमला चुनिक=तिमला चुनकर | ऐप पर=ऐप पर | पकवानां कि वीडियो=व्यंजनों की वीडियो | साझी करि=साझा की",
        [{"surface": "तिमला", "type": "other", "copied_verbatim": True}]
    ),
    (
        "सुयाल जी की नातिन ने बुरांश के ताजे फूलों का रस निकालकर डिजिटल पोर्टल के माध्यम से ऑनलाइन बेचने का प्रयास किया।",
        "सुयाल जी कि नातींण न बुरांश कु नीर निकळिक वेबसाइट पर ऑनलाइन बेचण कि कोशिस करि।",
        "suyāl jī ki nātīṃṇ na burāṃś ku nīr nikaḷik vebasāiṭ par ônalāin bechaṇ ki kośis kari.",
        "su-yal ji ki na-tin na bu-ransh ku nir nik-lik web-sa-it par on-line be-chan ki ko-shis ka-ri",
        "सुयाल जी कि नातींण न=सुयाल जी की नातिन ने | बुरांश कु नीर=बुरांश का रस | वेबसाइट पर=वेबसाइट पर | बेचण कि कोशिस करि=बेचने का प्रयास किया",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}, {"surface": "बुरांश", "type": "other", "copied_verbatim": True}]
    ),
    (
        "दादी जी ने गुड़ से बने पारंपरिक रोट तैयार करके यूट्यूब चैनल पर पहाड़ी खानपान की प्रामाणिक विधि सिखाई।",
        "दादी न गुड़ कु मीठु रोट त्यार करिक मोबाइल चैनल पर पहाड़ी रसोई कि जुगति सिखै।",
        "dādī na guṛ ku mīṭhu roṭ tyār karik mobāil chainal par pahāṛī rasoī ki jugati sikhai.",
        "da-di na gud ku mi-thu rot tyar ka-rik mo-bail chai-nal par pa-ha-di ra-so-i ki jug-ti sik-hai",
        "दादी न=दादी ने | गुड़ कु मीठु रोट=गुड़ का मीठा रोट | त्यार करिक=तैयार करके | मोबाइल चैनल पर=मोबाइल चैनल पर | जुगति सिखै=विधि सिखाई",
        [{"surface": "रोट", "type": "other", "copied_verbatim": True}]
    ),
    (
        "कंडवाल जी ने देहरादून बस अड्डा पर पहुंचकर अपने मोबाइल फोन से डिजिटल टिकट बुक किया और तुरंत आगे बढ़े।",
        "कंडवाल जी देहरादून बस अड्डा पुँछिक अपणा मोबाइल बिटौ ऑनलाइन टिकट बिसै अर झटपट अगने बढ़िन।",
        "kaṃḍavāl jī deharādūn bas aḍḍā puṃchhik apṇā mobāil biṭau ônalāin ṭikaṭ bisai ar jhaṭapaṭ agane baṛhin.",
        "kan-dwal ji deh-ra-dun bas ad-da pun-chhik ap-na mo-bail bi-tau on-line ti-kat bi-sai ar jhat-pat ag-ne bad-hin",
        "कंडवाल जी=कंडवाल जी | देहरादून बस अड्डा पुँछिक=देहरादून बस अड्डे पहुंचकर | मोबाइल बिटौ=मोबाइल से | टिकट बिसै=टिकट खरीदा | अगने बढ़िन=आगे बढ़े",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}, {"surface": "देहरादून बस अड्डा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "पर्यटकों ने चौखंबा पर्वत श्रृंखला की मनोरम सुंदरता को आधुनिक कैमरे से कैद करके इंटरनेट पर प्रसारित किया।",
        "सैलानियों न चौखंबा शिखर कि सुघर छटा तैं डिजिटल कैमरा मा उतारिक दुनिया तैं दिखै।",
        "sailāniyoṃ na chaukhambā śikhar ki sughar chaṭā taiṃ ḍijiṭal kaimarā mā utārik duniyā taiṃ dikhai.",
        "sai-la-ni-yon na chauk-ham-ba shik-har ki su-ghar chha-ta tain di-ji-tal kai-ma-ra ma u-ta-rik du-ni-ya tain dik-hai",
        "सैलानियों न=पर्यटकों ने | चौखंबा शिखर कि छटा तैं=चौखंबा पर्वत की सुंदरता को | कैमरा मा उतारिक=कैमरे में कैद करके | दुनिया तैं दिखै=प्रसारित किया",
        [{"surface": "चौखंबा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "नंदा देवी के आधार शिविर में वैज्ञानिक दल ने उपग्रह संचार प्रणाली के जरिए दिल्ली स्थित मौसम केंद्र को आंकड़े भेजे।",
        "नंदा देवी बेस कैंप मा जानकारां न सेटेलाइट यंत्र सेति दिल्ली मौसम दफ्तर तैं खबर भेजी।",
        "nandā devī bes kaiṃp mā jānakārāṃ na seṭelāiṭ yaṃtra seti dillī mausam daphtar taiṃ khabar bhejī.",
        "nan-da de-vi bes kaimp ma jan-ka-ran na se-te-lait yan-tra se-ti dil-li mau-sam daf-tar tain kha-bar bhe-ji",
        "नंदा देवी कैंप मा=नंदा देवी कैंप में | सेटेलाइट यंत्र सेति=उपग्रह प्रणाली से | दिल्ली दफ्तर तैं=दिल्ली केंद्र को | खबर भेजी=आंकड़े भेजे",
        [{"surface": "नंदा देवी", "type": "place", "copied_verbatim": True}, {"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भागीरथी नदी के किनारे स्थापित नए जलविद्युत संयंत्र में इंजीनियरों ने कंप्यूटर नियंत्रित आधुनिक तकनीक का सफल परीक्षण किया।",
        "भागीरथी तीर बण्या बिजली घर मा इंजीनियरों न कंप्यूटर आधारित नयि तकनीक कु कामयाब तजरबा करि।",
        "bhāgīrathī tīr baṇyā bijalī ghar mā iṃjīniyaroṃ na kaṃpyūṭar ādhārit nayi takanīk ku kāmayāb tajarabā kari.",
        "bha-gi-ra-thi tir ban-ya bij-li ghar ma in-ji-ni-ya-ron na kam-pyu-tar a-dha-rit na-yi tak-nik ku kam-yab taj-ra-ba ka-ri",
        "भागीरथी तीर बिजली घर मा=भागीरथी तट बिजली संयंत्र में | कंप्यूटर तकनीक कु=कंप्यूटर तकनीक का | तजरबा करि=परीक्षण किया",
        [{"surface": "भागीरथी", "type": "place", "copied_verbatim": True}]
    ),
    # 11-20: Modern tech with मंदाकिनी, अस्पताल, मुंबई, etc.
    (
        "मंदाकिनी घाटी के सुदूरवर्ती प्राथमिक स्वास्थ्य केंद्र में चिकित्सक ने वीडियो कॉन्फ्रेंसिंग द्वारा मुंबई के विशेषज्ञ डॉक्टर से परामर्श लिया।",
        "मंदाकिनी घाटी का डिस्पेंसरी मा डाक्टर न वीडियो कॉल सेति मुंबई का ठुला डाक्टर बिटौ सलाह ल्ही।",
        "maṃdākinī ghāṭī kā ḍispeṃsarī mā ḍākṭar na vīḍiyo kôl seti muṃbaī kā ṭhulā ḍākṭar biṭau salāh lhī.",
        "man-da-ki-ni gha-ti ka dis-pen-sa-ri ma dak-tar na vi-di-yo kol se-ti mum-bai ka thu-la dak-tar bi-tau sa-lah lhi",
        "मंदाकिनी घाटी का डिस्पेंसरी मा=मंदाकिनी घाटी स्वास्थ्य केंद्र में | वीडियो कॉल सेति=वीडियो कॉल द्वारा | मुंबई का डाक्टर बिटौ=मुंबई के डॉक्टर से | सलाह ल्ही=परामर्श लिया",
        [{"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}, {"surface": "मुंबई", "type": "place", "copied_verbatim": True}]
    ),
    (
        "सरकारी अस्पताल के मुख्य सूचना अधिकारी ने मरीजों की सुविधा हेतु नया ऑनलाइन ओपीडी पंजीकरण पोर्टल शुरू किया।",
        "सरकारी अस्पताल का हाकिम न बिमारियों कि भलाई खातिर नयु ऑनलाइन पर्ची पोर्टल शुरू करि।",
        "sarakārī aspatāl kā hākim na bimāriyoṃ ki bhalāī khātir nayu ônalāin parchī porṭal śurū kari.",
        "sar-ka-ri as-pa-tal ka ha-kim na bi-mar-yon ki bha-la-i kha-tir na-yu on-line par-chi por-tal shu-ru ka-ri",
        "सरकारी अस्पताल का हाकिम न=सरकारी अस्पताल अधिकारी ने | भलाई खातिर=सुविधा हेतु | ऑनलाइन पोर्टल शुरू करि=ऑनलाइन पोर्टल शुरू किया",
        [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]
    ),
    (
        "कंडवाल जी के पोते ने देहरादून बस अड्डा पर वाई-फाई नेटवर्क का उपयोग करके अपने परीक्षा परिणाम की सूची देखी।",
        "कंडवाल जी का नाति न देहरादून बस अड्डा पर इंटरनेट चलाइक अपणा इम्तिहान कु नतीजा देखि।",
        "kaṃḍavāl jī kā nāti na deharādūn bas aḍḍā par iṃṭaranaiṭ chalāik apṇā imtihān ku natījā dekhi.",
        "kan-dwal ji ka na-ti na deh-ra-dun bas ad-da par in-tar-net cha-la-ik ap-na im-ti-han ku na-ti-ja dek-hi",
        "कंडवाल जी का नाति न=कंडवाल जी के पोते ने | देहरादून बस अड्डा पर=देहरादून बस अड्डे पर | नतीजा देखि=परिणाम देखा",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}, {"surface": "देहरादून बस अड्डा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "सुयाल जी की बेटी ने दिल्ली के प्रसिद्ध विश्वविद्यालय से पर्यावरण विज्ञान में ऑनलाइन डिग्री पाठ्यक्रम सफलतापूर्वक पूरा किया।",
        "सुयाल जी कि नौनि न दिल्ली का ठुला विश्वविद्यालय बिटौ पर्यावरण विषय मा ऑनलाइन पढ़ाई पूरी करि।",
        "suyāl jī ki naunī na dillī kā ṭhulā vishvavidyālay biṭau paryāvaraṇ viṣay mā ônalāin paṛhāī pūrī kari.",
        "su-yal ji ki nau-ni na dil-li ka thu-la vish-va-vid-ya-lay bi-tau par-ya-va-ran vi-shay ma on-line pad-ha-i pu-ri ka-ri",
        "सुयाल जी कि नौनि न=सुयाल जी की बेटी ने | दिल्ली विश्वविद्यालय बिटौ=दिल्ली विश्वविद्यालय से | ऑनलाइन पढ़ाई पूरी करि=ऑनलाइन डिग्री पूरी की",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}, {"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "पर्वतीय किसानों ने अपने स्मार्टफोन में मौसम ऐप डाउनलोड करके वर्षा और पाले के पूर्वानुमान की समय पर जानकारी पाई।",
        "पहाड़ी काश्तकारों न मोबाइल फोन मा मौसम ऐप डारिक बरखा अर पाळा कि अगाड़ी खबर पायि।",
        "pahāṛī kāshtakāroṃ na mobāil phon mā mausam aip ḍārik barakhā ar pāḷā ki agāṛī khabar pāyi.",
        "pa-ha-di kash-ta-ka-ron na mo-bail fon ma mau-sam aip da-rik bar-kha ar pa-la ki a-ga-di kha-bar pa-yi",
        "काश्तकारों न=किसानों ने | मोबाइल मा ऐप डारिक=मोबाइल में ऐप डाउनलोड करके | बरखा कि खबर पायि=वर्षा की जानकारी पाई",
        []
    ),
    (
        "गाँव के स्वयं सहायता समूह की महिलाओं ने जैविक हल्दी को ई-कॉमर्स वेबसाइट पर बेचकर अच्छी आमदनी अर्जित की।",
        "गौं कि महिला मंडळ न अपणि देशी हलदी तैं वेबसाइट पर बेचिक भलु नफा कमै।",
        "gauṃ ki mahilā maṃḍaḷ na apṇī deśī haladī taiṃ vebasāiṭ par bechik bhalu naphā kamai.",
        "gaun ki ma-hi-la man-dal na ap-ni de-shi hal-di tain web-sa-it par be-chik bha-lu na-fa ka-mai",
        "महिला मंडळ न=महिला समूह ने | हलदी तैं वेबसाइट पर बेचिक=हल्दी वेबसाइट पर बेचकर | नफा कमै=आमदनी अर्जित की",
        []
    ),
    (
        "मुंबई में नौकरी करने वाले युवा ने यूपीआई ऐप के जरिए अपने पैतृक गाँव में रहने वाली माँ को पैसे भेजे।",
        "मुंबई मा रौण्या नौनु न मोबाइल ऐप सेति अपणि ब्वै तैं घौर मा रुप्या मँगैन।",
        "muṃbaī mā rauṇyā naunu na mobāil aip seti apṇī bwai taiṃ ghaur mā rupyā maṃgain.",
        "mum-bai ma raun-ya nau-nu na mo-bail aip se-ti ap-ni bwai tain ghaur ma rup-ya man-gain",
        "मुंबई मा रौण्या नौनु न=मुंबई में रहने वाले युवक ने | मोबाइल ऐप सेति=मोबाइल ऐप द्वारा | ब्वै तैं रुप्या मँगैन=माँ को पैसे भेजे",
        [{"surface": "मुंबई", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भागीरथी घाटी के दूरदराज क्षेत्र में सौर ऊर्जा से संचालित डिजिटल कक्षा का शुभारंभ विद्यालय के प्रधानाचार्य ने किया।",
        "भागीरथी घाटी का दूरदराज स्कूल मा घाम ऊर्जा सेति चालण्या स्मार्ट क्लास कु उद्घाटन मास्टर न करि।",
        "bhāgīrathī ghāṭī kā dūradarāj skūl mā ghām ūrjā seti chālanyā smārṭ klās ku udghāṭan māsṭar na kari.",
        "bha-gi-ra-thi gha-ti ka du-ra-da-raj skul ma gham ur-ja se-ti chal-an-ya smart klas ku ud-gha-tan mas-tar na ka-ri",
        "भागीरथी घाटी का स्कूल मा=भागीरथी घाटी विद्यालय में | स्मार्ट क्लास उद्घाटन करि=डिजिटल कक्षा शुरू की",
        [{"surface": "भागीरथी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "मंदाकिनी नदी के प्रवाह क्षेत्र में ड्रोन कैमरे की सहायता से आपदा प्रबंधन अधिकारियों ने संवेदनशील भूस्खलन क्षेत्रों का सर्वेक्षण किया।",
        "मंदाकिनी नदी कनि ड्रोन कैमरा सेति आपदा दल न खतरनाक पहार का टुकड़ा कु सर्वेक्षण करि।",
        "maṃdākinī nadī kani ḍron kaimarā seti āpadā dal na khataranāk pahār kā ṭukaṛā ku sarvekṣaṇ kari.",
        "man-da-ki-ni na-di ka-ni dron kai-ma-ra se-ti ap-da dal na khat-ar-nak pa-har ka tuk-da ku sar-vek-shan ka-ri",
        "मंदाकिनी नदी कनि=मंदाकिनी नदी किनारे | ड्रोन कैमरा सेति=ड्रोन कैमरे से | पहार कु सर्वेक्षण करि=पहाड़ों का सर्वेक्षण किया",
        [{"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "नंदा देवी के निकटवर्ती पर्वतीय ट्रैकिंग मार्ग पर पर्यटकों ने जीपीएस उपकरण की सहायता से सही रास्ता खोजा।",
        "नंदा देवी नजीक जात्रा बाटा पर सैलानियों न जीपीएस यंत्र सेति सांचो रस्तो खोजि।",
        "nandā devī najīk jātrā bāṭā par sailāniyoṃ na jīpīesa yaṃtra seti sāṃcho rasto khoji.",
        "nan-da de-vi na-jik jat-ra ba-ta par sai-la-ni-yon na ji-pi-es yan-tra se-ti san-cho ras-to kho-ji",
        "नंदा देवी नजीक=नंदा देवी निकट | सैलानियों न=सैलानियों ने | जीपीएस यंत्र सेति=जीपीएस उपकरण से | सांचो रस्तो खोजि=सही रास्ता खोजा",
        [{"surface": "नंदा देवी", "type": "place", "copied_verbatim": True}]
    ),
    # 21-30: Tech devices, solar, internet, agriculture tech
    (
        "चौखंबा पर्वत के तलहटी क्षेत्र में सेना के संचार दल ने नवीनतम वायरलेस रेडियो तकनीक का परीक्षण सफलतापूर्वक पूरा किया।",
        "चौखंबा डांडा का फेड़ मा फौजी दल न नयि वायरलेस रेडियो तकनीक कु कामयाब इम्तिहान ली।",
        "chaukhambā ḍāṃḍā kā pheṛ mā phaujī dal na nayi vāyaranesa reḍiyo takanīk ku kāmayāb imtihān lī.",
        "chauk-ham-ba dan-da ka fed ma fau-ji dal na na-yi wayar-les re-di-yo tak-nik ku kam-yab im-ti-han li",
        "चौखंबा डांडा का फेड़ मा=चौखंबा पर्वत तलहटी में | वायरलेस तकनीक कु=वायरलेस तकनीक का | इम्तिहान ली=परीक्षण किया",
        [{"surface": "चौखंबा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "देहरादून बस अड्डा के निकट साइबर कैफे में छात्रों ने प्रतियोगी परीक्षाओं के लिए ऑनलाइन प्रवेश पत्र डाउनलोड किए।",
        "देहरादून बस अड्डा नजीक कंप्यूटर दुकान मा नौनों न नौकरी इम्तिहान खातिर ऑनलाइन प्रवेश पत्र निकळैन।",
        "deharādūn bas aḍḍā najīk kaṃpyūṭar dukān mā naunoṃ na naukarī imtihān khātir ônalāin praveś patra nikaḷain.",
        "deh-ra-dun bas ad-da na-jik kam-pyu-tar du-kan ma nau-non na nauk-ri im-ti-han kha-tir on-line pra-vesh pat-ra nik-lain",
        "देहरादून बस अड्डा नजीक=देहरादून बस अड्डे पास | ऑनलाइन प्रवेश पत्र निकळैन=ऑनलाइन प्रवेश पत्र निकाले",
        [{"surface": "देहरादून बस अड्डा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "कंडवाल जी ने अपने पुराने मकान की छत पर सौर ऊर्जा पैनल लगवाकर बिजली की आत्मनिर्भरता हासिल की।",
        "कंडवाल जी न अपणा पुराणा मकान कि मुंड पर सोलर पैनल लगवैक बिजली कि सुविधा पक्की करि।",
        "kaṃḍavāl jī na apṇā purāṇā makān ki muṃḍ par solar painal lagavaik bijalī ki suvidhā pakkī kari.",
        "kan-dwal ji na ap-na pu-ra-na ma-kan ki mund par so-lar pai-nal lag-waik bij-li ki su-vidh-a pak-ki ka-ri",
        "कंडवाल जी न=कंडवाल जी ने | मकान कि मुंड पर=मकान की छत पर | सोलर पैनल लगवैक=सोलर पैनल लगवाकर | सुविधा पक्की करि=आत्मनिर्भरता पाई",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सुयाल जी के छोटे भाई ने दिल्ली में रहकर आर्टिफिशियल इंटेलिजेंस और मशीन लर्निंग का आधुनिक कोर्स पूरा किया।",
        "सुयाल जी का नाना भै न दिल्ली मा रैकि आधुनिक कंप्यूटर विज्ञान कु ठुलु कोर्स पुरो करि।",
        "suyāl jī kā nānā bhai na dillī mā raiki ādhunik kaṃpyūṭar vijñān ku ṭhulu kors puro kari.",
        "su-yal ji ka na-na bhai na dil-li ma rai-ki a-dhu-nik kam-pyu-tar vij-nan ku thu-lu kors pu-ro ka-ri",
        "सुयाल जी का नाना भै न=सुयाल जी के छोटे भाई ने | दिल्ली मा रैकि=दिल्ली में रहकर | कोर्स पुरो करि=कोर्स पूरा किया",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}, {"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "सरकारी अस्पताल के ब्लड बैंक में चिकित्सकों ने डिजिटल डेटाबेस में सभी रक्तदाताओं का विस्तृत विवरण दर्ज किया।",
        "सरकारी अस्पताल का ब्लड बैंक मा डाक्टरों न कंप्यूटर मा सबि खून दाताओं कु हिसाब दर्ज करि।",
        "sarakārī aspatāl kā blaḍ baiṃk mā ḍākṭaroṃ na kaṃpyūṭar mā sabi khūn dātāoṃ ku hisāb darj kari.",
        "sar-ka-ri as-pa-tal ka blad baink ma dak-ta-ron na kam-pyu-tar ma sa-bi khun da-ta-on ku hi-sab darj ka-ri",
        "सरकारी अस्पताल का बैंक मा=सरकारी अस्पताल के रक्तकोष में | कंप्यूटर मा हिसाब दर्ज करि=डेटाबेस में विवरण दर्ज किया",
        [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]
    ),
    (
        "पर्वतीय गाँव के प्रगतिशील किसान ने पॉलीहाउस के भीतर स्वचालित ड्रिप सिंचाई प्रणाली स्थापित करके अच्छा उत्पादन प्राप्त किया।",
        "पहाड़ी काश्तकार न पॉलीहाउस भीतर ऑटोमेटिक ड्रिप सिंचाई लगवैक भली फसल पैदा करि।",
        "pahāṛī kāshtakār na pôlīhāus bhītar ôṭomeṭik ḍrip siṃchāī lagavaik bhalī phasala paidā kari.",
        "pa-ha-di kash-ta-kar na po-li-haus bhi-tar o-to-me-tik drip sin-cha-i lag-waik bha-li fa-sal pai-da ka-ri",
        "काश्तकार न=किसान ने | पॉलीहाउस भीतर=पॉलीहाउस के भीतर | ड्रिप सिंचाई लगवैक=ड्रिप सिंचाई लगाकर | फसल पैदा करि=उत्पादन प्राप्त किया",
        []
    ),
    (
        "मुंबई से गाँव लौटे युवा उद्यमी ने पहाड़ी उत्पादों की ऑनलाइन बिक्री के लिए एक नया स्टार्टअप उद्यम शुरू किया।",
        "मुंबई बिटौ गौं बौड़्या नौनु न पहाड़ी जींस खातिर नयु ऑनलाइन व्यापार शुरू करि।",
        "muṃbaī biṭau gauṃ bauṛyā naunu na pahāṛī jīṃs khātir nayu ônalāin vyāpār śurū kari.",
        "mum-bai bi-tau gaun baud-ya nau-nu na pa-ha-di jins kha-tir na-yu on-line vya-par shu-ru ka-ri",
        "मुंबई बिटौ आया नौनु न=मुंबई से लौटे युवक ने | नयु ऑनलाइन व्यापार शुरू करि=नया ऑनलाइन उद्यम शुरू किया",
        [{"surface": "मुंबई", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भागीरथी जल विद्युत परियोजना के प्रशासनिक भवन में आधुनिक सीसीटीवी निगरानी प्रणाली स्थापित करके सुरक्षा प्रबंध कड़े किए गए।",
        "भागीरथी बिजली परियोजना का दफ्तर मा सीसीटीवी कैमरा लगवैक सुरक्षा इंतजाम मजबूत करिन।",
        "bhāgīrathī bijalī pariyojanā kā daphtar mā sīsīṭīvī kaimarā lagavaik surakṣā iṃtajām majabūt karin.",
        "bha-gi-ra-thi bij-li par-i-yoj-na ka daf-tar ma si-si-ti-vi kai-ma-ra lag-waik su-rak-sha in-ta-jam maj-but ka-rin",
        "भागीरथी परियोजना का दफ्तर मा=भागीरथी परियोजना कार्यालय में | कैमरा लगवैक=कैमरे लगाकर | सुरक्षा मजबूत करिन=सुरक्षा मजबूत की",
        [{"surface": "भागीरथी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "मंदाकिनी के तटवर्ती क्षेत्रों में भूगर्भीय हलचलों की निरंतर निगरानी हेतु वैज्ञानिकों ने डिजिटल भूकंप संवेदक स्थापित किए।",
        "मंदाकिनी किनारा मा भूकंप कि हलचल देखण खातिर जानकारां न सिस्मोग्राफ यंत्र बैठैन।",
        "maṃdākinī kinārā mā bhūkaṃp ki halachal dekhaṇ khātir jānakārāṃ na sismogrāph yaṃtra baiṭhain.",
        "man-da-ki-ni ki-na-ra ma bhu-kamp ki hal-chal dek-han kha-tir jan-ka-ran na sis-mo-graf yan-tra bai-thain",
        "मंदाकिनी किनारा मा=मंदाकिनी किनारे | भूकंप हलचल देखण खातिर=भूकंप हलचल देखने हेतु | यंत्र बैठैन=उपकरण स्थापित किए",
        [{"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "नंदा देवी राष्ट्रीय उद्यान में पर्यावरणविदों ने वन्यजीवों की गतिविधियों को रिकॉर्ड करने हेतु रात्रि दृष्टि कैमरे लगाए।",
        "नंदा देवी बण मा जानकारां न जंगली जनावरां कि हलचल देखण खातिर रात का कैमरा लगैन।",
        "nandā devī baṇ mā jānakārāṃ na jaṃgalī janāvarāṃ ki halachal dekhaṇ khātir rāt kā kaimarā lagain.",
        "nan-da de-vi ban ma jan-ka-ran na jan-ga-li ja-na-va-ran ki hal-chal dek-han kha-tir rat ka kai-ma-ra la-gain",
        "नंदा देवी बण मा=नंदा देवी वन में | जनावरां कि हलचल देखण खातिर=वन्यजीवों की गतिविधि देखने हेतु | कैमरा लगैन=कैमरे लगाए",
        [{"surface": "नंदा देवी", "type": "place", "copied_verbatim": True}]
    ),
    # 31-40: More tech sentences
    (
        "चौखंबा के बर्फीले ग्लेशियर पर तापमान वृद्धि के प्रभावों को मापने के लिए वैज्ञानिकों ने विशेष सेंसर लगाए।",
        "चौखंबा का तुंग हिमाल पर गर्मी कु असर नापण खातिर जानकारां न तापमान यंत्र लगैन।",
        "chaukhambā kā tuṃg himāl par garmī ku asar nāpaṇ khātir jānakārāṃ na tāpamān yaṃtra lagain.",
        "chauk-ham-ba ka tung hi-mal par gar-mi ku a-sar na-pan kha-tir jan-ka-ran na ta-pa-man yan-tra la-gain",
        "चौखंबा का हिमाल पर=चौखंबा पर्वत पर | गर्मी असर नापण खातिर=तापमान प्रभाव मापने हेतु | यंत्र लगैन=उपकरण लगाए",
        [{"surface": "चौखंबा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "देहरादून बस अड्डा पर स्थापित डिजिटल सूचना पटल से यात्रियों को सभी पर्वतीय बसों के समय की सटीक जानकारी मिली।",
        "देहरादून बस अड्डा पर लग्यां कंप्यूटर बोर्ड बटि जात्रियों तैं सबि सरकारी गाडियों कि खबर मिळि।",
        "deharādūn bas aḍḍā par lagyāṃ kaṃpyūṭar borḍ baṭi jātriyoṃ taiṃ sabi sarakārī gāḍiyoṃ ki khabar miḷi.",
        "deh-ra-dun bas ad-da par lag-yan kam-pyu-tar bord ba-ti jat-ri-yon tain sa-bi sar-ka-ri ga-di-yon ki kha-bar mi-li",
        "देहरादून बस अड्डा पर=देहरादून बस अड्डे पर | बोर्ड बटि=बोर्ड से | जात्रियों तैं खबर मिळि=यात्रियों को जानकारी मिली",
        [{"surface": "देहरादून बस अड्डा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "कंडवाल जी की भतीजी ने स्मार्ट टीवी पर कृषि विशेषज्ञों की लाइव संगोष्ठी देखकर बागवानी के आधुनिक गुर सीखे।",
        "कंडवाल जी कि भतीजी न टीवी पर खेती जानकारां कि सभा देखिक बागवानी का नयि तरकीब सीखीं।",
        "kaṃḍavāl jī ki bhatījī na ṭīvī par khetī jānakārāṃ ki sabhā dekhik bāgavānī kā nayi tarakīb sīkhīṃ.",
        "kan-dwal ji ki bha-ti-ji na ti-vi par khe-ti jan-ka-ran ki sab-ha dek-hik bag-va-ni ka na-yi tar-kib si-khin",
        "कंडवाल जी कि भतीजी न=कंडवाल जी की भतीजी ने | टीवी पर=टीवी पर | सभा देखिक=सभा देखकर | तरकीब सीखीं=गुर सीखे",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सुयाल जी के बड़े भाई ने दिल्ली के अस्पताल में टेलीमेडिसिन के माध्यम से पहाड़ी मरीजों की निशुल्क जांच करवाई।",
        "सुयाल जी का दाजु न दिल्ली का अस्पताल मा वीडियो कॉल सेति पहाड़ी बिमारियों कु इलाज करै।",
        "suyāl jī kā dāju na dillī kā aspatāl mā vīḍiyo kôl seti pahāṛī bimāriyoṃ ku ilāj karai.",
        "su-yal ji ka da-ju na dil-li ka as-pa-tal ma vi-di-yo kol se-ti pa-ha-di bi-mar-yon ku i-laj ka-rai",
        "सुयाल जी का दाजु न=सुयाल जी के बड़े भाई ने | दिल्ली का अस्पताल मा=दिल्ली के अस्पताल में | वीडियो कॉल सेति=टेलीमेडिसिन द्वारा | इलाज करै=इलाज कराया",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}, {"surface": "दिल्ली", "type": "place", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]
    ),
    (
        "ग्रामीण डाक सेवक ने माइक्रो एटीएम मशीन की सहायता से बुजुर्ग ग्रामीणों को घर बैठे ही पेंशन की नकद राशि दी।",
        "डाकबाळ न मोबाइल एटीएम मशीन सेति बुजुर्गां तैं घौर मा ही पेंशन कु रुप्या दी।",
        "ḍākabāḷ na mobāil eṭīema maśīn seti bujurgāṃ taiṃ ghaur mā hī peṃshan ku rupyā dī.",
        "dak-bal na mo-bail e-ti-em ma-shin se-ti bu-jur-gan tain ghaur ma hi pen-shan ku rup-ya di",
        "डाकबाळ न=डाक सेवक ने | एटीएम मशीन सेति=एटीएम मशीन से | बुजुर्गां तैं पेंशन कु रुप्या दी=बुजुर्गों को पेंशन राशि दी",
        []
    ),
    (
        "पर्वतीय युवाओं ने ड्रोन तकनीक का प्रशिक्षण लेकर वनों में लगने वाली दावानल की शीघ्र सूचना देने का कार्य संभाला।",
        "पहाड़ी नौनों न ड्रोन उड़ाण सीकिक जंगल मा आग लागण कि खबर तुरंत देण कु जिम्मा ली।",
        "pahāṛī naunoṃ na ḍron uṛāṇ sīkik jaṃgal mā āg lāgaṇ ki khabar turaṃt deṇ ku jimmā lī.",
        "pa-ha-di nau-non na dron u-dan si-kik jan-gal ma ag la-gan ki kha-bar tu-rant den ku jim-ma li",
        "पहाड़ी नौनों न=पहाड़ी युवाओं ने | ड्रोन उड़ाण सीकिक=ड्रोन प्रशिक्षण लेकर | आग लागण खबर देण जिम्मा ली=आग की सूचना देने का कार्य संभाला",
        []
    ),
    (
        "मुंबई में अध्ययन कर रहे पहाड़ी छात्र ने अपने पैतृक गाँव की लोककथाओं को डिजिटल ऑडियो बुक के रूप में संजोया।",
        "मुंबई मा पढ़न्या पहाड़ी छोरा न अपणा गौं कि पुरोणि कथा तैं मोबाइल पोथी मा तैयार करि।",
        "muṃbaī mā paṛhanyā pahāṛī chhorā na apṇā gauṃ ki puroṇi kathā taiṃ mobāil pothī mā taiyār kari.",
        "mum-bai ma padh-an-ya pa-ha-di chho-ra na ap-na gaun ki pu-ro-ni ka-tha tain mo-bail po-thi ma tai-yar ka-ri",
        "मुंबई मा पढ़न्या छोरा न=मुंबई में पढ़ रहे लड़के ने | गौं कि कथा तैं=गाँव की कथा को | पोथी मा तैयार करि=ऑडियो बुक तैयार की",
        [{"surface": "मुंबई", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भागीरथी के किनारे बने आधुनिक मौसम वेधशाला में वैज्ञानिकों ने वर्षा के सटीक आंकड़ों को डिजिटल सर्वर पर अपलोड किया।",
        "भागीरथी तीर बण्या मौसम दफ्तर मा जानकारां न बरखा कु पुरो हिसाब कंप्यूटर सर्वर पर चढ़ै।",
        "bhāgīrathī tīr baṇyā mausam daphtar mā jānakārāṃ na barakhā ku puro hisāb kaṃpyūṭar sarvar par chaṛhai.",
        "bha-gi-ra-thi tir ban-ya mau-sam daf-tar ma jan-ka-ran na bar-kha ku pu-ro hi-sab kam-pyu-tar sar-var par chad-hai",
        "भागीरथी तीर बण्या मौसम दफ्तर मा=भागीरथी तट मौसम वेधशाला में | बरखा हिसाब सर्वर पर चढ़ै=वर्षा आंकड़े सर्वर पर अपलोड किए",
        [{"surface": "भागीरथी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "मंदाकिनी घाटी के विद्यालयों में बच्चों को डिजिटल साक्षरता अभियान के तहत टैबलेट कंप्यूटर पर कोडिंग का ककहरा सिखाया गया।",
        "मंदाकिनी घाटी का स्कूलों मा नौनों तैं कंप्यूटर कि नयि तकनीक अर कोडिंग सिखै ग्ये।",
        "maṃdākinī ghāṭī kā skūloṃ mā naunoṃ taiṃ kaṃpyūṭar ki nayi takanīk ar koḍiṃg sikhai gye.",
        "man-da-ki-ni gha-ti ka sku-lon ma nau-non tain kam-pyu-tar ki na-yi tak-nik ar ko-ding sik-hai gye",
        "मंदाकिनी घाटी का स्कूलों मा=मंदाकिनी घाटी स्कूलों में | नौनों तैं कोडिंग सिखै ग्ये=बच्चों को कोडिंग सिखाई गई",
        [{"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "नंदा देवी के संरक्षण क्षेत्र में शोधकर्ताओं ने उपग्रह से प्राप्त चित्रों के आधार पर हिम आवरण में आए बदलाव दर्ज किए।",
        "नंदा देवी इलाका मा शोधकर्ताओं न सेटेलाइट फोटो सेति हिंउ कि कमी-बेशी कु हिसाब लिखि।",
        "nandā devī ilākā mā śodhakartāoṃ na seṭelāiṭ phoṭo seti hiṃu ki kamī-beśī ku hisāb likhi.",
        "nan-da de-vi i-la-ka ma shod-ha-kar-ta-on na se-te-lait fo-to se-ti hin-u ki ka-mi-be-shi ku hi-sab lik-hi",
        "नंदा देवी इलाका मा=नंदा देवी इलाके में | सेटेलाइट फोटो सेति=उपग्रह चित्रों से | हिंउ हिसाब लिखि=हिम बदलाव दर्ज किए",
        [{"surface": "नंदा देवी", "type": "place", "copied_verbatim": True}]
    ),
    # 41-50: Tech continued
    (
        "चौखंबा के दुर्गम उच्च शिखरों पर पर्वतारोहियों ने सैटेलाइट फोन की मदद से आपातकालीन राहत दल से सीधा संपर्क साधा।",
        "चौखंबा का विकट डांडा पर चढ़न्या जात्रियों न सेटेलाइट फोन सेति मदद वाळा दल तैं गुहार लगै।",
        "chaukhambā kā vikaṭ ḍāṃḍā par chaṛhanyā jātriyoṃ na seṭelāiṭ phon seti madad vāḷā dal taiṃ guhār lagai.",
        "chauk-ham-ba ka vi-kat dan-da par chad-han-ya jat-ri-yon na se-te-lait fon se-ti ma-dad va-la dal tain gu-har la-gai",
        "चौखंबा का डांडा पर=चौखंबा पहाड़ों पर | सेटेलाइट फोन सेति=सैटेलाइट फोन से | गुहार लगै=संपर्क साधा",
        [{"surface": "चौखंबा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "देहरादून बस अड्डा परिसर में सुरक्षा एजेंसियों ने आधुनिक मेटल डिटेक्टर और स्कैनर मशीनों से सघन चेकिंग अभियान चलाया।",
        "देहरादून बस अड्डा मा सुरक्षा दल न आधुनिक मशीन सेति सबि मनखियों कु सामान जांचि।",
        "deharādūn bas aḍḍā mā surakṣā dal na ādhunik maśīn seti sabi manakhiyoṃ ku sāmān jāṃchhi.",
        "deh-ra-dun bas ad-da ma su-rak-sha dal na a-dhu-nik ma-shin se-ti sa-bi man-khi-yon ku sa-man jan-chhi",
        "देहरादून बस अड्डा मा=देहरादून बस अड्डे में | मशीन सेति=मशीन से | सामान जांचि=सामान जांचा",
        [{"surface": "देहरादून बस अड्डा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "कंडवाल जी के भतीजे ने यूट्यूब पर जैविक खेती की कार्यशाला आयोजित करके पर्वतीय किसानों को आधुनिक तकनीकी सुझाव दिए।",
        "कंडवाल जी का भतीजा न इंटरनेट पर जैविक खेती कि सभा करिक काश्तकारों तैं नयि सलाह दी।",
        "kaṃḍavāl jī kā bhatījā na iṃṭaranaiṭ par jaivik khetī ki sabhā karik kāshtakāroṃ taiṃ nayi salāh dī.",
        "kan-dwal ji ka bha-ti-ja na in-tar-net par jai-vik khe-ti ki sab-ha ka-rik kash-ta-ka-ron tain na-yi sa-lah di",
        "कंडवाल जी का भतीजा न=कंडवाल जी के भतीजे ने | इंटरनेट पर सभा करिक=इंटरनेट पर कार्यशाला करके | नयि सलाह दी=नई सलाह दी",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सुयाल जी की चाची ने मोबाइल बैंकिंग ऐप का उपयोग करके गाँव में बैठकर ही अपनी बिजली का बिल समय पर भरा।",
        "सुयाल जी कि काकी न मोबाइल ऐप चलाइक घौर मा बैठिक ही अपणु बिजली कु बिल भरि।",
        "suyāl jī ki kākī na mobāil aip chalāik ghaur mā baiṭhik hī apṇu bijalī ku bil bhari.",
        "su-yal ji ki ka-ki na mo-bail aip cha-la-ik ghaur ma bai-thik hi ap-nu bij-li ku bil bha-ri",
        "सुयाल जी कि काकी न=सुयाल जी की चाची ने | मोबाइल ऐप चलाइक=मोबाइल ऐप चलाकर | बिजली बिल भरि=बिजली बिल भरा",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सरकारी अस्पताल के चिकित्सकों ने डिजिटल एक्सरे मशीन की सहायता से घायल मरीज की टूटी हड्डी का तुरंत पता लगाया।",
        "सरकारी अस्पताल का डाक्टरों न डिजिटल एक्सरे सेति चोट्या मनखि कि भांजी हाड़ कु पता लगै।",
        "sarakārī aspatāl kā ḍākṭaroṃ na ḍijiṭal ekserē seti choṭyā manakhi ki bhāṃjī hāṛ ku patā lagai.",
        "sar-ka-ri as-pa-tal ka dak-ta-ron na di-ji-tal eks-re se-ti chot-ya man-khi ki bhan-ji had ku pa-ta la-gai",
        "सरकारी अस्पताल का डाक्टरों न=सरकारी अस्पताल के डॉक्टरों ने | एक्सरे सेति=एक्सरे से | भांजी हाड़ कु पता लगै=टूटी हड्डी का पता लगाया",
        [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दिल्ली में कार्यरत पर्वतीय सॉफ्टवेयर इंजीनियरों ने अपनी क्षेत्रीय भाषा गढ़वाली के संवर्धन हेतु एक नया अनुवादक ऐप तैयार किया।",
        "दिल्ली मा काम करण वाळा नौनों न अपणि गढ़वळि भाषा तैं बढ़ौण खातिर नयु अनुवादक ऐप बणै।",
        "dillī mā kām karaṇ vāḷā naunoṃ na apṇī gaṛhavaḷi bhāṣā taiṃ baṛhauṇ khātir nayu anuvādak aip baṇai.",
        "dil-li ma kam ka-ran va-la nau-non na ap-ni gadh-wa-li bha-sha tain bad-haun kha-tir na-yu a-nu-va-dak aip ba-nai",
        "दिल्ली मा काम करण वाळा नौनों न=दिल्ली में काम करने वाले युवाओं ने | गढ़वळि भाषा खातिर=गढ़वाली भाषा हेतु | ऐप बणै=ऐप बनाया",
        [{"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "मुंबई के आईटी पार्क में काम करने वाले पर्वतीय युवाओं ने दिवाली के पावन अवसर पर वीडियो कॉल से गाँव के परिजनों से बात की।",
        "मुंबई का आईटी पार्क मा काम करण वाळा नौनों न दिवाली पर वीडियो कॉल सेति घौर का मनखियों दगड़ि बात करि।",
        "muṃbaī kā āīṭī pārk mā kām karaṇ vāḷā naunoṃ na divālī par vīḍiyo kôl seti ghaur kā manakhiyoṃ dagaṛi bāt kari.",
        "mum-bai ka a-i-ti park ma kam ka-ran va-la nau-non na di-wa-li par vi-di-yo kol se-ti ghaur ka man-khi-yon dag-di bat ka-ri",
        "मुंबई मा काम करण वाळा नौनों न=मुंबई में काम करने वाले युवाओं ने | वीडियो कॉल सेति=वीडियो कॉल द्वारा | बात करि=बात की",
        [{"surface": "मुंबई", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भागीरथी के किनारे बने हाइड्रो पावर प्रोजेक्ट में इंजीनियरों ने टरबाइन के कंपन को मापने हेतु डिजिटल सेंसर स्थापित किए।",
        "भागीरथी तीर बण्या बिजली प्रोजेक्ट मा इंजीनियरों न मशीन कु कंपकंपी नापण खातिर डिजिटल सेंसर लगैन।",
        "bhāgīrathī tīr baṇyā bijalī projeкṭ mā iṃjīniyaroṃ na maśīn ku kaṃpakampī nāpaṇ khātir ḍijiṭal seṃsar lagain.",
        "bha-gi-ra-thi tir ban-ya bij-li pro-jekt ma in-ji-ni-ya-ron na ma-shin ku kam-kam-pi na-pan kha-tir di-ji-tal sen-sar la-gain",
        "भागीरथी तीर बिजली प्रोजेक्ट मा=भागीरथी तट प्रोजेक्ट में | सेंसर लगैन=सेंसर लगाए",
        [{"surface": "भागीरथी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "मंदाकिनी नदी घाटी में स्थित आपदा प्रबंधन केंद्र ने अत्याधुनिक वायरलेस नेटवर्क की सहायता से सभी राहत चौकियों को आपस में जोड़ा।",
        "मंदाकिनी घाटी का आपदा केंद्र न नयि वायरलेस प्रणाली सेति सबि चौकियां तैं आपस मा जोड़ि।",
        "maṃdākinī ghāṭī kā āpadā keṃdra na nayi vāyaranesa praṇālī seti sabi chaukīyāṃ taiṃ āpas mā joṛi.",
        "man-da-ki-ni gha-ti ka ap-da ken-dra na na-yi wayar-les pra-na-li se-ti sa-bi chau-ki-yan tain a-pas ma jod-i",
        "मंदाकिनी घाटी का आपदा केंद्र न=मंदाकिनी घाटी आपदा केंद्र ने | चौकियां तैं आपस मा जोड़ि=चौकियों को आपस में जोड़ा",
        [{"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "नंदा देवी चोटी के परिदृश्य को देखने आए पर्यटकों ने टेलीस्कोप और हाई डेफिनेशन कैमरों से दुर्लभ हिम तेंदुए के चित्र लिए।",
        "नंदा देवी डांडा देखण आया सैलानियों न दूरबीन अर आधुनिक कैमरा सेति बर्फीला बाघ कु फोटो ली।",
        "nandā devī ḍāṃḍā dekhaṇ āyā sailāniyoṃ na dūrabīn ar ādhunik kaimarā seti barphīlā bāgh ku phoṭo lī.",
        "nan-da de-vi dan-da dek-han a-ya sai-la-ni-yon na dur-bin ar a-dhu-nik kai-ma-ra se-ti bar-fi-la bagh ku fo-to li",
        "नंदा देवी डांडा देखण आया सैलानियों न=नंदा देवी पर्वत देखने आए पर्यटकों ने | कैमरा सेति फोटो ली=कैमरे से तस्वीर ली",
        [{"surface": "नंदा देवी", "type": "place", "copied_verbatim": True}]
    ),
    # 51-60: Tech continued
    (
        "चौखंबा के आधार शिविर में सेना की मेडिकल टीम ने पोर्टेबल ऑक्सीजन कंसंट्रेटर मशीन से बीमार पर्वतारोही की जान बचाई।",
        "चौखंबा का कैंप मा फौजी डाक्टरों न ऑक्सीजन मशीन सेति बिमार जात्री कि ज्यान बचै।",
        "chaukhambā kā kaiṃp mā phaujī ḍākṭaroṃ na ôksījan maśīn seti bimār jātrī ki jyān bachai.",
        "chauk-ham-ba ka kaimp ma fau-ji dak-ta-ron na ok-si-jan ma-shin se-ti bi-mar jat-ri ki jyan ba-chai",
        "चौखंबा का कैंप मा=चौखंबा कैंप में | ऑक्सीजन मशीन सेति=ऑक्सीजन मशीन से | ज्यान बचै=जान बचाई",
        [{"surface": "चौखंबा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "देहरादून बस अड्डा पर उत्तराखंड परिवहन निगम ने यात्रियों की सुविधा के लिए स्वचालित टिकट वेंडिंग मशीनें लगाईं।",
        "देहरादून बस अड्डा पर परिवहन विभाग न जात्रियों कि सुविधा खातिर ऑटोमेटिक टिकट मशीन बैठैं।",
        "deharādūn bas aḍḍā par parivahan vibhāg na jātriyoṃ ki suvidhā khātir ôṭomeṭik ṭikaṭ maśīn baiṭhaiṃ.",
        "deh-ra-dun bas ad-da par par-i-va-han vi-bhag na jat-ri-yon ki su-vidh-a kha-tir o-to-me-tik ti-kat ma-shin bai-thain",
        "देहरादून बस अड्डा पर=देहरादून बस अड्डे पर | सुविधा खातिर=सुविधा हेतु | टिकट मशीन बैठैं=टिकट मशीनें लगाईं",
        [{"surface": "देहरादून बस अड्डा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "कंडवाल जी ने सौर ऊर्जा से चलने वाली आटा चक्की लगाकर गाँव के लोगों को नियमित पिसाई की आधुनिक सुविधा दी।",
        "कंडवाल जी न घाम ऊर्जा सेति चालण्या घट्ट लगवैक गौं का मनखियों तैं पिसाई कि भली सुविधा दी।",
        "kaṃḍavāl jī na ghām ūrjā seti chālanyā ghaṭṭa lagavaik gauṃ kā manakhiyoṃ taiṃ pisāī ki bhalī suvidhā dī.",
        "kan-dwal ji na gham ur-ja se-ti chal-an-ya ghat-ta lag-waik gaun ka man-khi-yon tain pi-sa-i ki bha-li su-vidh-a di",
        "कंडवाल जी न=कंडवाल जी ने | घट्ट लगवैक=चक्की लगाकर | सुविधा दी=सुविधा दी",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सुयाल जी के भांजे ने कंप्यूटर लैब में ग्रामीण बच्चों को रोबोटिक्स और कोडिंग के प्रारंभिक पाठ पढ़ाए।",
        "सुयाल जी का भणज्या न कंप्यूटर कमरा मा गौं का नौनों तैं कोडिंग कि नयि विद्या सिखै।",
        "suyāl jī kā bhaṇajyā na kaṃpyūṭar kamarā mā gauṃ kā naunoṃ taiṃ koḍiṃg ki nayi vidyā sikhai.",
        "su-yal ji ka bhanj-ya na kam-pyu-tar kam-ra ma gaun ka nau-non tain ko-ding ki na-yi vid-ya sik-hai",
        "सुयाल जी का भणज्या न=सुयाल जी के भांजे ने | कंप्यूटर कमरा मा=कंप्यूटर लैब में | विद्या सिखै=पाठ पढ़ाए",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सरकारी अस्पताल के पैथोलॉजी लैब में तकनीशियनों ने स्वचालित रक्त विश्लेषक मशीन से रक्त की जांच शीघ्र पूरी की।",
        "सरकारी अस्पताल का लैब मा जांच वाळा मुलाजिमों न ऑटोमेटिक मशीन सेति खून कि जांच झटपट निबटै।",
        "sarakārī aspatāl kā laib mā jāṃch vāḷā mulājimoṃ na ôṭomeṭik maśīn seti khūn ki jāṃch jhaṭapaṭ nibaṭai.",
        "sar-ka-ri as-pa-tal ka laib ma janch va-la mu-la-ji-mon na o-to-me-tik ma-shin se-ti khun ki janch jhat-pat nib-tai",
        "सरकारी अस्पताल का लैब मा=सरकारी अस्पताल लैब में | मशीन सेति=मशीन से | जांच निबटै=जांच पूरी की",
        [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दिल्ली में काम करने वाली पर्वतीय बेटी ने अपने पैतृक गाँव में इंटरनेट सेवा पहुंचाने हेतु जिला प्रशासन को ऑनलाइन पत्र लिखा।",
        "दिल्ली मा काम करण वाळि पहाड़ी नौनि न अपणा गौं मा इंटरनेट खातिर अफसर तैं ऑनलाइन चिट्ठी लिखी।",
        "dillī mā kām karaṇ vāḷi pahāṛī naunī na apṇā gauṃ mā iṃṭaranaiṭ khātir aphsar taiṃ ônalāin chiṭṭhī likhī.",
        "dil-li ma kam ka-ran va-li pa-ha-di nau-ni na ap-na gaun ma in-tar-net kha-tir af-sar tain on-line chit-thi lik-hi",
        "दिल्ली मा काम करण वाळि नौनि न=दिल्ली में काम करने वाली बेटी ने | ऑनलाइन चिट्ठी लिखी=ऑनलाइन पत्र लिखा",
        [{"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "मुंबई के फिल्म निर्माताओं ने उत्तराखंड के सुंदर प्राकृतिक स्थलों की शूटिंग के लिए आधुनिक ड्रोन कैमरों का भरपूर उपयोग किया।",
        "मुंबई का फिल्म वाळों न पहाड़ का सुघर ठौरूं कि शूटिंग खातिर ड्रोन कैमरा कु भौत उपयोग करि।",
        "muṃbaī kā philm vāḷoṃ na pahāṛ kā sughar ṭhaurūṃ ki śūṭiṃg khātir ḍron kaimarā ku bhaut upayog kari.",
        "mum-bai ka film va-lon na pa-had ka su-ghar thau-run ki shu-ting kha-tir dron kai-ma-ra ku bhaut up-yog ka-ri",
        "मुंबई का फिल्म वाळों न=मुंबई के फिल्म निर्माताओं ने | ड्रोन कैमरा उपयोग करि=ड्रोन कैमरे का उपयोग किया",
        [{"surface": "मुंबई", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भागीरथी के किनारे बने जल शोधन संयंत्र में वैज्ञानिकों ने अल्ट्रावायलेट किरणों की सहायता से पेयजल को शुद्ध बनाया।",
        "भागीरथी तीर बण्या पाणी शोधन घर मा जानकारां न आधुनिक मशीन सेति पिण कु पाणी साफ बणै।",
        "bhāgīrathī tīr baṇyā pāṇī śodhana ghar mā jānakārāṃ na ādhunik maśīn seti piṇ ku pāṇī sāph baṇai.",
        "bha-gi-ra-thi tir ban-ya pa-ni shod-han ghar ma jan-ka-ran na a-dhu-nik ma-shin se-ti pin ku pa-ni saf ba-nai",
        "भागीरथी तीर पाणी घर मा=भागीरथी तट संयंत्र में | पिण कु पाणी साफ बणै=पेयजल को शुद्ध बनाया",
        [{"surface": "भागीरथी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "मंदाकिनी नदी पर निर्माणाधीन जलविद्युत सुरंग में अभियंताओं ने लेजर गाइड प्रणाली की सहायता से सटीक खुदाई का कार्य किया।",
        "मंदाकिनी नदी पर बणन्या सुरंग मा इंजीनियरों न लेजर मशीन सेति सीधी खुदाई कु काम करि।",
        "maṃdākinī nadī par baṇanyā suraṃg mā iṃjīniyaroṃ na lejar maśīn seti sīdhī khudāī ku kām kari.",
        "man-da-ki-ni na-di par ba-nan-ya su-rang ma in-ji-ni-ya-ron na le-jar ma-shin se-ti si-dhi khu-da-i ku kam ka-ri",
        "मंदाकिनी नदी पर सुरंग मा=मंदाकिनी नदी सुरंग में | लेजर मशीन सेति काम करि=लेजर प्रणाली से काम किया",
        [{"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "नंदा देवी अभयारण्य में वन रक्षकों ने जीपीएस कॉलर लगे जंगली जानवरों की गतिविधियों को कंप्यूटर स्क्रीन पर लाइव ट्रैक किया।",
        "नंदा देवी बण मा पहरेदारों न जीपीएस यन्त्रां सेति जंगली जनावरां कि डगर कंप्यूटर पर लाइव देखी।",
        "nandā devī baṇ mā paharedāroṃ na jīpīesa yantrāṃ seti jaṃgalī janāvarāṃ ki ḍagar kaṃpyūṭar par lāiv dekhī.",
        "nan-da de-vi ban ma pah-re-da-ron na ji-pi-es yan-tran se-ti jan-ga-li ja-na-va-ran ki da-gar kam-pyu-tar par la-iv dek-hi",
        "नंदा देवी बण मा=नंदा देवी वन में | कंप्यूटर पर लाइव देखी=कंप्यूटर पर लाइव ट्रैक किया",
        [{"surface": "नंदा देवी", "type": "place", "copied_verbatim": True}]
    ),
    # 61-70: Final 10 tech sentences
    (
        "चौखंबा के बर्फीले ढलानों पर स्कीइंग करने आए साहसिक खिलाड़ियों ने डिजिटल फिटनेस बैंड से अपने हृदय की धड़कन नापी।",
        "चौखंबा का बर्फीला ढाल पर फिसलण्या खिलाड़ियों न डिजिटल घड़ी सेति अपणि छाती कि धड़कन नापि।",
        "chaukhambā kā barphīlā ḍhāl par phisalanyā khilāṛiyoṃ na ḍijiṭal ghaṛī seti apṇī chhātī ki dhaṛakan nāpi.",
        "chauk-ham-ba ka bar-fi-la dhal par fi-sal-an-ya khi-la-di-yon na di-ji-tal gha-di se-ti ap-ni chha-ti ki dhad-kan na-pi",
        "चौखंबा का ढाल पर=चौखंबा के ढलानों पर | घड़ी सेति=घड़ी से | धड़कन नापि=धड़कन नापी",
        [{"surface": "चौखंबा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "देहरादून बस अड्डा से रवाना होने वाली सभी वातानुकूलित इलेक्ट्रिक बसों में यात्रियों हेतु मोबाइल चार्जिंग पॉइंट उपलब्ध हैं।",
        "देहरादून बस अड्डा बिटौ हिंडण्या बिजली गाडियों मा जात्रियों खातिर मोबाइल चार्जिंग सुविधा मौजूद च।",
        "deharādūn bas aḍḍā biṭau hiṃḍanyā bijalī gāḍiyoṃ mā jātriyoṃ khātir mobāil chārjiṃg suvidhā maujūd ch.",
        "deh-ra-dun bas ad-da bi-tau hin-dan-ya bij-li ga-di-yon ma jat-ri-yon kha-tir mo-bail char-jing su-vidh-a mau-jud ch",
        "देहरादून बस अड्डा बिटौ=देहरादून बस अड्डे से | चार्जिंग सुविधा मौजूद च=चार्जिंग सुविधा उपलब्ध है",
        [{"surface": "देहरादून बस अड्डा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "कंडवाल जी की बेटी ने गाँव के प्राथमिक विद्यालय में स्मार्ट क्लासरूम परियोजना का उद्घाटन करके डिजिटल शिक्षा को बढ़ावा दिया।",
        "कंडवाल जी कि नौनि न गौं का स्कूल मा स्मार्ट क्लास कु शुभारंभ करिक डिजिटल पढ़ाई तैं आगने बढ़ै।",
        "kaṃḍavāl jī ki naunī na gauṃ kā skūl mā smārṭ klās ku śubhāraṃbh karik ḍijiṭal paṛhāī taiṃ āgane baṛhai.",
        "kan-dwal ji ki nau-ni na gaun ka skul ma smart klas ku shu-bha-rambh ka-rik di-ji-tal pad-ha-i tain ag-ne bad-hai",
        "कंडवाल जी कि नौनि न=कंडवाल जी की बेटी ने | स्मार्ट क्लास शुभारंभ करिक=स्मार्ट क्लास शुरू करके | पढ़ाई तैं आगने बढ़ै=शिक्षा को आगे बढ़ाया",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सुयाल जी ने अपने कृषि फार्म में स्वचालित मौसम स्टेशन लगाकर वायुदाब और आद्रता के दैनिक आंकड़े दर्ज किए।",
        "सुयाल जी न अपणा सेरा मा ऑटोमेटिक मौसम यंत्र लगवैक हवा कु दबाव अर नमी का आंकड़ा लिखिन।",
        "suyāl jī na apṇā serā mā ôṭomeṭik mausam yaṃtra lagavaik havā ku dabāv ar namī kā āṃkaṛā likhin.",
        "su-yal ji na ap-na se-ra ma o-to-me-tik mau-sam yan-tra lag-waik ha-va ku da-bav ar na-mi ka an-kda likh-in",
        "सुयाल जी न=सुयाल जी ने | मौसम यंत्र लगवैक=मौसम उपकरण लगाकर | आंकड़ा लिखिन=आंकड़े दर्ज किए",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सरकारी अस्पताल के नेत्र शल्य चिकित्सक ने कंप्यूटर निर्देशित लेजर तकनीक की सहायता से मोतियाबिंद का सफल ऑपरेशन किया।",
        "सरकारी अस्पताल का आँख का डाक्टर न कंप्यूटर लेजर मशीन सेति मोतियाबिंद कु कामयाब आपरेशन करि।",
        "sarakārī aspatāl kā ām̐kh kā ḍākṭar na kaṃpyūṭar lejar maśīn seti motiyābiṃd ku kāmayāb āpareśan kari.",
        "sar-ka-ri as-pa-tal ka ankh ka dak-tar na kam-pyu-tar le-jar ma-shin se-ti mo-ti-ya-bind ku kam-yab ap-re-shan ka-ri",
        "सरकारी अस्पताल का डाक्टर न=सरकारी अस्पताल के डॉक्टर ने | लेजर मशीन सेति=लेजर मशीन से | आपरेशन करि=ऑपरेशन किया",
        [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दिल्ली में सॉफ्टवेयर कंपनी चलाने वाले प्रवासी उद्यमी ने अपने पैतृक गाँव के युवाओं को कंप्यूटर प्रोग्रामिंग का निशुल्क प्रशिक्षण दिया।",
        "दिल्ली मा सॉफ्टवेयर कंपनी चलाउण्या सेठी न अपणा गौं का नौनों तैं कंप्यूटर कोडिंग कि मुफत तालीम दी।",
        "dillī mā sôpẖṭaveyar kaṃpanī chalāuṇyā seṭhī na apṇā gauṃ kā naunoṃ taiṃ kaṃpyūṭar koḍiṃg ki muphat tālīm dī.",
        "dil-li ma sof-twer kam-pa-ni cha-laun-ya se-thi na ap-na gaun ka nau-non tain kam-pyu-tar ko-ding ki muf-at ta-lim di",
        "दिल्ली मा कंपनी चलाउण्या सेठी न=दिल्ली में कंपनी चलाने वाले उद्यमी ने | कोडिंग कि तालीम दी=कोडिंग की शिक्षा दी",
        [{"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "मुंबई के संगीत स्टूडियो में कार्यरत पहाड़ी संगीतकार ने लोक वाद्यों की धुनों को आधुनिक डिजिटल मिक्सर पर रिकॉर्ड किया।",
        "मुंबई का संगीत स्टूडियो मा काम करण वाळा गायक न पहाड़ी बाजा कि धुन तैं डिजिटल मशीन पर रिकार्ड करि।",
        "muṃbaī kā saṃgīt sṭūḍiyo mā kām karaṇ vāḷā gāyak na pahāṛī bājā ki dhun taiṃ ḍijiṭal maśīn par rikārḍ kari.",
        "mum-bai ka san-git stu-di-yo ma kam ka-ran va-la ga-yak na pa-ha-di ba-ja ki dhun tain di-ji-tal ma-shin par ri-kard ka-ri",
        "मुंबई का स्टूडियो मा=मुंबई के स्टूडियो में | डिजिटल मशीन पर रिकार्ड करि=डिजिटल मिक्सर पर रिकॉर्ड किया",
        [{"surface": "मुंबई", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भागीरथी के कैचमेंट क्षेत्र में भूस्खलन की प्रारंभिक चेतावनी प्रणाली स्थापित करके जिला आपदा नियंत्रण कक्ष को हाई अलर्ट पर रखा गया।",
        "भागीरथी इलाका मा भूस्खलन चेताउनी मशीन लगवैक आपदा कंट्रोल रूम तैं सावधान करिन।",
        "bhāgīrathī ilākā mā bhūskhalan chetāunī maśīn lagavaik āpadā kaṃṭrol rūm taiṃ sāvadhān karin.",
        "bha-gi-ra-thi i-la-ka ma bhu-skha-lan che-ta-u-ni ma-shin lag-waik ap-da kan-trol rum tain sav-dhan ka-rin",
        "भागीरथी इलाका मा=भागीरथी इलाके में | चेताउनी मशीन लगवैक=चेतावनी प्रणाली लगाकर | सावधान करिन=अलर्ट पर रखा",
        [{"surface": "भागीरथी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "मंदाकिनी नदी के संगम स्थल पर श्रद्धालुओं की सुरक्षा हेतु पुलिस प्रशासन ने हाई डेफिनेशन नाइट विजन ड्रोन तैनात किए।",
        "मंदाकिनी संगम पर जात्रियों कि सुरक्षा खातिर पुलिस प्रशासन न रात मा देखण्या आधुनिक ड्रोन उड़ैन।",
        "maṃdākinī saṃgam par jātriyoṃ ki surakṣā khātir pulis praśāsan na rāt mā dekhanyā ādhunik ḍron uṛain.",
        "man-da-ki-ni san-gam par jat-ri-yon ki su-rak-sha kha-tir pu-lis pra-sha-san na rat ma dek-han-ya a-dhu-nik dron ud-ain",
        "मंदाकिनी संगम पर=मंदाकिनी संगम पर | जात्रियों कि सुरक्षा खातिर=श्रद्धालुओं की सुरक्षा हेतु | ड्रोन उड़ैन=ड्रोन तैनात किए",
        [{"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "नंदा देवी अभयारण्य की सीमा पर वन विभाग ने थर्मल इमेजिंग कैमरों की सहायता से जंगली हाथियों के झुंड की दिशा पर नजर रखी।",
        "नंदा देवी बण कि सीमा पर बण विभाग न नाइट कैमरा सेति जंगली हाथियों का झुंड पर नजर राखी।",
        "nandā devī baṇ ki sīmā par baṇ vibhāg na nāiṭ kaimarā seti jaṃgalī hāthiyoṃ kā jhuṃḍ par najar rākhī.",
        "nan-da de-vi ban ki si-ma par ban vi-bhag na nait kai-ma-ra se-ti jan-ga-li hath-i-yon ka jhund par na-jar rak-hi",
        "नंदा देवी बण सीमा पर=नंदा देवी वन सीमा पर | कैमरा सेति=कैमरे से | नजर राखी=नजर रखी",
        [{"surface": "नंदा देवी", "type": "place", "copied_verbatim": True}]
    )
]
