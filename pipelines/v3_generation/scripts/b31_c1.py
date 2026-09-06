# 70 pairs for C-NAMED-ENTITY-PASSTHROUGH-03
# domain: government_public, register: question, length: medium_7_14
DATA_C1 = [
    (
        "क्या कंडवाल जी आज तहसील कार्यालय में अपना नया प्रमाण पत्र लेने गए?",
        "कंडवाल जी आज तहसील दफ्तर अपणु नयु प्रमाण पत्र लेण गैन?",
        "kaṃḍavāl jī āj tahasīl daphtar apṇu nayu pramāṇ patra leṇ gain?",
        "kan-dwal ji aj tah-sil daf-tar ap-nu na-yu pra-man pat-ra len gain",
        "कंडवाल जी=कंडवाल जी | आज=आज | तहसील दफ्तर=तहसील कार्यालय | अपणु नयु=अपना नया | प्रमाण पत्र=प्रमाण पत्र | लेण गैन=लेने गए",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}, {"surface": "तहसील", "type": "org", "copied_verbatim": True}]
    ),
    (
        "क्या सुयाल जी ने खंड विकास अधिकारी से नई सड़क के बारे में पूछा?",
        "सुयाल जी न ब्लॉक अधिकारी बिटौ नयि सड़क बाबत पुछि?",
        "suyāl jī na blôk adhikārī biṭau nayi saṛak bābat puchhi?",
        "su-yal ji na blok adh-i-ka-ri bi-tau na-yi sa-dak ba-bat pu-chhi",
        "सुयाल जी न=सुयाल जी ने | ब्लॉक अधिकारी बिटौ=ब्लॉक अधिकारी से | नयि सड़क बाबत=नई सड़क बाबत | पुछि=पूछा",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या भागीरथी नदी के किनारे स्थित सरकारी अस्पताल में नए चिकित्सक आए?",
        "भागीरथी नदी तीर बण्या सरकारी अस्पताल मा नया डाक्टर ऐन?",
        "bhāgīrathī nadī tīr baṇyā sarakārī aspatāl mā nayā ḍākṭar ain?",
        "bha-gi-ra-thi na-di tir ban-ya sar-ka-ri as-pa-tal ma na-ya dak-tar ain",
        "भागीरथी नदी तीर=भागीरथी नदी किनारे | सरकारी अस्पताल मा=सरकारी अस्पताल में | नया डाक्टर=नए चिकित्सक | ऐन=आए",
        [{"surface": "भागीरथी", "type": "place", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या मंदाकिनी घाटी के बाढ़ पीड़ितों को सरकारी सहायता मिली?",
        "मंदाकिनी घाटी का आपदा पीड़ितां तैं सरकारी मदद मिळी?",
        "maṃdākinī ghāṭī kā āpadā pīṛitāṃ taiṃ sarakārī madad miḷī?",
        "man-da-ki-ni gha-ti ka ap-da pi-di-tan tain sar-ka-ri ma-dad mi-li",
        "मंदाकिनी घाटी का=मंदाकिनी घाटी के | आपदा पीड़ितां तैं=आपदा पीड़ितों को | सरकारी मदद मिळी=सरकारी सहायता मिली",
        [{"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या नंदा देवी राष्ट्रीय पार्क के वन दरोगा आज गश्त पर निकले?",
        "नंदा देवी पार्क का बण दरोगा आज चौकसी पर निकळिन?",
        "nandā devī pārk kā baṇ darogā āj chaukasī par nikaḷin?",
        "nan-da de-vi park ka ban da-ro-ga aj chauk-si par nik-lin",
        "नंदा देवी पार्क का=नंदा देवी पार्क के | बण दरोगा=वन दरोगा | आज=आज | चौकसी पर निकळिन=गश्त पर निकले",
        [{"surface": "नंदा देवी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या चौखंबा शिखर के पास स्थित सुरक्षा चौकी पर जवान तैनात हैं?",
        "चौखंबा शिखर कनि सुरक्षा चौकी पर सिपाही तैनात छन?",
        "chaukhambā śikhar kani surakṣā chaukī par sipāhī taināt chhan?",
        "chauk-ham-ba shik-har ka-ni su-rak-sha chau-ki par si-pa-hi tai-nat chhan",
        "चौखंबा शिखर कनि=चौखंबा शिखर पास | सुरक्षा चौकी पर=सुरक्षा चौकी पर | सिपाही तैनात छन=जवान तैनात हैं",
        [{"surface": "चौखंबा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या देहरादून बस अड्डा से सरकारी बस समय पर रवाना हुई?",
        "देहरादून बस अड्डा बिटौ सरकारी बस बगत पर हिंडि?",
        "deharādūn bas aḍḍā biṭau sarakārī bas bagat par hiṃḍi?",
        "deh-ra-dun bas ad-da bi-tau sar-ka-ri bas ba-gat par hin-di",
        "देहरादून बस अड्डा बिटौ=देहरादून बस अड्डे से | सरकारी बस=सरकारी बस | बगत पर हिंडि=समय पर रवाना हुई",
        [{"surface": "देहरादून बस अड्डा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या दिल्ली सचिवालय से पर्वतीय क्षेत्र के विकास हेतु नया आदेश आया?",
        "दिल्ली सचिवालय बिटौ पहाड़ी क्षेत्र खातिर नयु फरमान ऐ?",
        "dillī sachivālay biṭau pahāṛī kṣetra khātir nayu pharamān ai?",
        "dil-li sa-chi-va-lay bi-tau pa-ha-di kshe-tra kha-tir na-yu far-man ai",
        "दिल्ली सचिवालय बिटौ=दिल्ली सचिवालय से | पहाड़ी क्षेत्र खातिर=पहाड़ी क्षेत्र हेतु | नयु फरमान ऐ=नया आदेश आया",
        [{"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या मुंबई नगर निगम के अधिकारी उत्तराखंड भवन का निरीक्षण करने पहुंचे?",
        "मुंबई नगर निगम का अफसर उत्तराखंड भवन कु जाइजा लेण पुँछिन?",
        "muṃbaī nagar nigam kā aphsar uttarākhaṃḍ bhavan ku jāijā leṇ puṃchhin?",
        "mum-bai na-gar ni-gam ka af-sar ut-ta-ra-khand bha-van ku jai-ja len pun-chhin",
        "मुंबई नगर निगम का अफसर=मुंबई नगर निगम के अधिकारी | उत्तराखंड भवन कु जाइजा लेण=उत्तराखंड भवन का जायजा लेने | पुँछिन=पहुंचे",
        [{"surface": "मुंबई", "type": "place", "copied_verbatim": True}, {"surface": "उत्तराखंड भवन", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या सरकारी अस्पताल के मुख्य चिकित्सक ने सभी मरीजों की जांच की?",
        "सरकारी अस्पताल का मुख्य डाक्टर न सबि बिमारियों तैं जांचि?",
        "sarakārī aspatāl kā mukhya ḍākṭar na sabi bimāriyoṃ taiṃ jāṃchhi?",
        "sar-ka-ri as-pa-tal ka mukh-ya dak-tar na sa-bi bi-mar-yon tain jan-chhi",
        "सरकारी अस्पताल का=सरकारी अस्पताल के | डाक्टर न=चिकित्सक ने | सबि बिमारियों तैं जांचि=सभी मरीजों को जांचा",
        [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या जेठानी जी पंचायत भवन में सरकारी राशन योजना का विवरण देखने आईं?",
        "जिठान जी पंचायत भवन मा सरकारी राशन विवरण देखण ऐन?",
        "jiṭhān jī paṃchāyat bhavan mā sarakārī rāshan vivaraṇ dekhaṇ ain?",
        "ji-than ji pan-cha-yat bha-van ma sar-ka-ri ra-shan vi-va-ran dek-han ain",
        "जिठान जी=जेठानी जी | पंचायत भवन मा=पंचायत भवन में | सरकारी राशन विवरण=सरकारी राशन विवरण | देखण ऐन=देखने आईं",
        [{"surface": "पंचायत भवन", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या ससुर जी ने बैंक प्रबंधक से किसान ऋण माफी का प्रार्थना पत्र भरा?",
        "सुसुरु जी न बैंक प्रबंधक बिटौ किसान कर्ज माफी अर्जी भरी?",
        "susuru jī na baiṃk prabaṃdhak biṭau kisān karj māphī arjī bharī?",
        "su-su-ru ji na baink pra-bandh-ak bi-tau ki-san karj ma-fi ar-ji bha-ri",
        "सुसुरु जी न=ससुर जी ने | बैंक प्रबंधक बिटौ=बैंक प्रबंधक से | किसान कर्ज माफी अर्जी=किसान ऋण माफी पत्र | भरी=भरा",
        [{"surface": "बैंक", "type": "org", "copied_verbatim": True}]
    ),
    (
        "क्या कंडवाल जी की माता जी को वृद्धावस्था पेंशन की राशि मिली?",
        "कंडवाल जी कि ब्वै तैं बिरद्ध पेंशन कु रुप्या मिळि?",
        "kaṃḍavāl jī ki bwai taiṃ biraddha peṃshan ku rupyā miḷi?",
        "kan-dwal ji ki bwai tain bi-rad-dha pen-shan ku rup-ya mi-li",
        "कंडवाल जी कि ब्वै तैं=कंडवाल जी की माता को | बिरद्ध पेंशन कु रुप्या=वृद्धावस्था पेंशन राशि | मिळि=मिली",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या सुयाल जी के परिवार ने ग्राम सभा की खुली बैठक में भाग लिया?",
        "सुयाल जी का कुटुंब न ग्राम सभा कि खुली बैठक मा हिस्सा ली?",
        "suyāl jī kā kuṭuṃb na grām sabhā ki khulī baiṭhak mā hissā lī?",
        "su-yal ji ka ku-tumb na gram sa-bha ki khu-li bai-thak ma his-sa li",
        "सुयाल जी का कुटुंब न=सुयाल जी के परिवार ने | ग्राम सभा कि=ग्राम सभा की | बैठक मा=बैठक में | हिस्सा ली=भाग लिया",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}, {"surface": "ग्राम सभा", "type": "org", "copied_verbatim": True}]
    ),
    (
        "क्या डाकघर में उपस्थित अधिकारी ने जनता को शीतल जल पीने को दिया?",
        "डाकघर का कारिंदा न मनखियों तैं ठंडु पाणी पिण तैं दी?",
        "ḍākaghar kā kāriṃdā na manakhiyoṃ taiṃ ṭhaṃḍu pāṇī piṇ taiṃ dī?",
        "dak-ghar ka ka-rin-da na man-khi-yon tain than-du pa-ni pin tain di",
        "डाकघर का कारिंदा न=डाकघर के अधिकारी ने | मनखियों तैं=लोगों को | ठंडु पाणी पिण तैं दी=ठंडा पानी पीने को दिया",
        [{"surface": "डाकघर", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या दिल्ली सरकार ने पर्वतीय प्रवासियों के कल्याण हेतु नई योजना घोषित की?",
        "दिल्ली सरकार न पहाड़ी प्रवासियों बरख नयि योजना जाहिर करि?",
        "dillī sarakār na pahāṛī pravāsiyoṃ barakh nayi yojanā jāhir kari?",
        "dil-li sar-kar na pa-ha-di pra-va-si-yon ba-rakh na-yi yoj-na ja-hir ka-ri",
        "दिल्ली सरकार न=दिल्ली सरकार ने | पहाड़ी प्रवासियों बरख=पहाड़ी प्रवासियों हेतु | नयि योजना जाहिर करि=नई योजना घोषित की",
        [{"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या मुंबई से आए वरिष्ठ अधिकारी ने सरकारी विद्यालय का मुआयना किया?",
        "मुंबई बिटौ आया ठुला अफसर न सरकारी स्कूल कु निरीक्षण करि?",
        "muṃbaī biṭau āyā ṭhulā aphsar na sarakārī skūl ku nirīkṣaṇ kari?",
        "mum-bai bi-tau a-ya thu-la af-sar na sar-ka-ri skul ku ni-rik-shan ka-ri",
        "मुंबई बिटौ आया=मुंबई से आए | अफसर न=अधिकारी ने | सरकारी स्कूल कु निरीक्षण करि=सरकारी विद्यालय का निरीक्षण किया",
        [{"surface": "मुंबई", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या भागीरथी परियोजना के मुख्य अभियंता ने बांध की मजबूती पर विचार किया?",
        "भागीरथी परियोजना का मुख्य इंजीनियर न बांध कि मजबूती पर सोचि?",
        "bhāgīrathī pariyojanā kā mukhya iṃjīniyar na bāṃdh ki majabūtī par sochi?",
        "bha-gi-ra-thi par-i-yoj-na ka mukh-ya in-ji-ni-yar na bandh ki maj-bu-ti par so-chi",
        "भागीरथी परियोजना का इंजीनियर न=भागीरथी परियोजना के अभियंता ने | बांध कि मजबूती पर سوچि=बांध की मजबूती पर विचार किया",
        [{"surface": "भागीरथी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या मंदाकिनी नदी पर प्रस्तावित नए पुल का निर्माण कार्य शीघ्र शुरू होगा?",
        "मंदाकिनी नदी पर बणन्या नयु पुळ कु काम झटपट शुरू होळु?",
        "maṃdākinī nadī par baṇanyā nayu puḷ ku kām jhaṭapaṭ śurū hoḷu?",
        "man-da-ki-ni na-di par ba-nan-ya na-yu pul ku kam jhat-pat shu-ru ho-lu",
        "मंदाकिनी नदी पर=मंदाकिनी नदी पर | बणन्या नयु पुळ कु काम=बनने वाले नए पुल का काम | झटपट शुरू होळु=शीघ्र शुरू होगा",
        [{"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या नंदा देवी महोत्सव के लिए जिला प्रशासन ने विशेष धनराशि स्वीकृत की?",
        "नंदा देवी कौथिग खातिर जिला प्रशासन न खास रकम मंजूर करि?",
        "nandā devī kauthig khātir jilā praśāsan na khās rakam maṃjūr kari?",
        "nan-da de-vi kau-thig kha-tir ji-la pra-sha-san na khas ra-kam man-jur ka-ri",
        "नंदा देवी कौथिग खातिर=नंदा देवी मेले हेतु | जिला प्रशासन न=जिला प्रशासन ने | रकम मंजूर करि=धनराशि स्वीकृत की",
        [{"surface": "नंदा देवी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या चौखंबा क्षेत्र में तैनात आईटीबीपी के जवानों को ताजी रसद मिली?",
        "चौखंबा इलाका मा तैनात फौजियों तैं ताज्या राशन मिळि?",
        "chaukhambā ilākā mā taināt phaujiyoṃ taiṃ tājyā rāshan miḷi?",
        "chauk-ham-ba i-la-ka ma tai-nat fau-ji-yon tain taj-ya ra-shan mi-li",
        "चौखंबा इलाका मा=चौखंबा इलाके में | तैनात फौजियों तैं=तैनात जवानों को | ताज्या राशन मिळि=ताजा राशन मिला",
        [{"surface": "चौखंबा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या देहरादून बस अड्डा पर यात्रियों के बैठने के लिए उचित प्रबंध है?",
        "देहरादून बस अड्डा पर जात्रियों का बैठण खातिर भली व्यवस्था च?",
        "deharādūn bas aḍḍā par jātriyoṃ kā baiṭhaṇ khātir bhalī vyavasthā ch?",
        "deh-ra-dun bas ad-da par jat-ri-yon ka bai-than kha-tir bha-li vya-vas-tha ch",
        "देहरादून बस अड्डा पर=देहरादून बस अड्डे पर | बैठण खातिर=बैठने हेतु | भली व्यवस्था च=उचित प्रबंध है",
        [{"surface": "देहरादून बस अड्डा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या कंडवाल जी ने सार्वजनिक वितरण प्रणाली की दुकान से गेहूं खरीदा?",
        "कंडवाल जी न सरकारी कोटे कि दुकान बटि गेहूँ बिसै?",
        "kaṃḍavāl jī na sarakārī koṭe ki dukān baṭi gehūm̐ bisai?",
        "kan-dwal ji na sar-ka-ri ko-te ki du-kan ba-ti ge-hun bi-sai",
        "कंडवाल जी न=कंडवाल जी ने | सरकारी कोटे दुकान बटि=सरकारी कोटे की दुकान से | गेहूँ बिसै=गेहूं खरीदा",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या सुयाल जी ने बिजली विभाग के दफ्तर में नया कनेक्शन मांगा?",
        "सुयाल जी न बिजली दफ्तर मा नयु कनेक्शन मँगि?",
        "suyāl jī na bijalī daphtar mā nayu kanakṣan maṃgi?",
        "su-yal ji na bij-li daf-tar ma na-yu ka-nek-shan man-gi",
        "सुयाल जी न=सुयाल जी ने | बिजली दफ्तर मा=बिजली कार्यालय में | नयु कनेक्शन मँगि=नया कनेक्शन मांगा",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या प्राथमिक स्वास्थ्य केंद्र के कर्मचारियों ने बच्चों को पोलियो खुराक पिलाई?",
        "डिस्पेंसरी का मुलाजिमों न नौनों तैं पोलियो दवाई पिळै?",
        "ḍispeṃsarī kā mulājimoṃ na naunoṃ taiṃ poliyo davāī piḷai?",
        "dis-pen-sa-ri ka mu-la-ji-mon na nau-non tain po-li-yo da-va-i pi-lai",
        "डिस्पेंसरी का मुलाजिमों न=डिस्पेंसरी के कर्मचारियों ने | नौनों तैं=बच्चों को | दवाई पिळै=दवा पिलाई",
        []
    ),
    (
        "क्या सरकारी अस्पताल में आवश्यक जीवन रक्षक दवाइयां उपलब्ध हैं?",
        "सरकारी अस्पताल मा जरूरी जीवन रक्षक दवाई मौजूद छन?",
        "sarakārī aspatāl mā jarūrī jīvan rakṣak davāī maujūd chhan?",
        "sar-ka-ri as-pa-tal ma ja-ru-ri ji-van rak-shak da-va-i mau-jud chhan",
        "सरकारी अस्पताल मा=सरकारी अस्पताल में | जरूरी दवाई=आवश्यक दवाइयां | मौजूद छन=उपलब्ध हैं",
        [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या पटवारी जी ने सीमा विवाद सुलझाने हेतु भूमि की पैमाइश की?",
        "पटवारी जी न सीमा झगड़ा सुलझौण खातिर जमीन नापि?",
        "paṭavārī jī na sīmā jhagaṛā sulajhauṇ khātir jamīn nāpi?",
        "pat-wa-ri ji na si-ma jhag-da sul-jhaun kha-tir ja-min na-pi",
        "पटवारी जी न=पटवारी जी ने | झगड़ा सुलझौण खातिर=विवाद सुलझाने हेतु | जमीन नापि=भूमि नापी",
        [{"surface": "पटवारी", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या ग्राम प्रधान ने महिला स्वयं सहायता समूह को नया काम सौंपा?",
        "प्रधान जी न महिला समूह तैं नयु काम सौंपि?",
        "pradhān jī na mahilā samūh taiṃ nayu kām sauṃpi?",
        "pra-dhan ji na ma-hi-la sa-muh tain na-yu kam saun-pi",
        "प्रधान जी न=प्रधान जी ने | महिला समूह तैं=महिला समूह को | नयु काम सौंपि=नया काम सौंपा",
        [{"surface": "प्रधान", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या कलेक्ट्रेट परिसर में आम जनता की जनसुनवाई शांतिपूर्वक संपन्न हुई?",
        "कलेक्ट्रेट मा जनता कि जनसुनवाई अमन दगड़ि ह्वे?",
        "kalekṭreṭ mā janatā ki janasunavāī aman dagaṛi hwe?",
        "ka-lek-tret ma jan-ta ki jan-sun-wa-i a-man dag-di hwe",
        "कलेक्ट्रेट मा=कलेक्ट्रेट में | जनसुनवाई=जनसुनवाई | अमन दगड़ि ह्वे=शांतिपूर्वक संपन्न हुई",
        [{"surface": "कलेक्ट्रेट", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या विकास भवन में कृषि योजनाओं से संबंधित नई पुस्तिकाएं वितरित की गईं?",
        "विकास भवन मा खेती कि नयि किताबें बाँटीं गैन?",
        "vikās bhavan mā khetī ki nayi kitābeṃ bām̐ṭīṃ gain?",
        "vi-kas bha-van ma khe-ti ki na-yi ki-ta-ben ban-tin gain",
        "विकास भवन मा=विकास भवन में | खेती कि नयि किताबें=कृषि की नई पुस्तकें | बाँटीं गैन=बांटी गईं",
        [{"surface": "विकास भवन", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या कंडवाल जी ने जल संस्थान को पाइप लाइन टूटने की सूचना दी?",
        "कंडवाल जी न जल संस्थान तैं पाइप फूटण कि खबर दी?",
        "kaṃḍavāl jī na jal saṃsthān taiṃ pāip phūṭaṇ ki khabar dī?",
        "kan-dwal ji na jal sans-than tain pa-ip phu-tan ki kha-bar di",
        "कंडवाल जी न=कंडवाल जी ने | जल संस्थान तैं=जल संस्थान को | खबर दी=सूचना दी",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}, {"surface": "जल संस्थान", "type": "org", "copied_verbatim": True}]
    ),
    (
        "क्या सुयाल जी की चाची ने सरकारी बैंक में नया बचत खाता खुलवाया?",
        "सुयाल जी कि काकी न सरकारी बैंक मा नयु खातो खोलै?",
        "suyāl jī ki kākī na sarakārī baiṃk mā nayu khāto kholai?",
        "su-yal ji ki ka-ki na sar-ka-ri baink ma na-yu kha-to kho-lai",
        "सुयाल जी कि काकी न=सुयाल जी की चाची ने | सरकारी बैंक मा=सरकारी बैंक में | नयु खातो खोलै=नया खाता खुलवाया",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}, {"surface": "बैंक", "type": "org", "copied_verbatim": True}]
    ),
    (
        "क्या वन विभाग के चौकीदार ने जंगल में अवैध कटान को रोका?",
        "बण विभाग का पहरेदार न जंगल मा रुख काटण रोक्या?",
        "baṇ vibhāg kā paharedār na jaṃgal mā rukh kāṭaṇ rokyā?",
        "ban vi-bhag ka pah-re-dar na jan-gal ma rukh ka-tan rok-ya",
        "बण विभाग का पहरेदार न=वन विभाग के चौकीदार ने | रुख काटण रोक्या=पेड़ काटना रोका",
        []
    ),
    (
        "क्या लोक निर्माण विभाग के ठेकेदार ने मुख्य मार्ग की मरम्मत शुरू की?",
        "सड़क विभाग का ठेकेदार न पैंथी रस्ता कि मरम्मत छैड़ी?",
        "saṛak vibhāg kā ṭhekedār na paiṃthī rastā ki marammat chhaiṛī?",
        "sa-dak vi-bhag ka the-ke-dar na pain-thi ras-ta ki ma-ram-mat khai-di",
        "सड़क विभाग का ठेकेदार न=सड़क विभाग के ठेकेदार ने | रस्ता कि मरम्मत छैड़ी=मार्ग की मरम्मत शुरू की",
        []
    ),
    (
        "क्या नगर पालिका परिषद ने स्वच्छता अभियान के तहत नालियों की सफाई करवाई?",
        "नगर पालिका न सुघराई खातिर नालियों कि सफाई करै?",
        "nagar pālikā na sugharāī khātir nāliyoṃ ki saphāī karai?",
        "na-gar pa-li-ka na sugh-ra-i kha-tir na-li-yon ki sa-fa-i ka-rai",
        "नगर पालिका न=नगर पालिका ने | नालियों कि सफाई करै=नालियों की सफाई कराई",
        [{"surface": "नगर पालिका", "type": "org", "copied_verbatim": True}]
    ),
    (
        "क्या आपदा प्रबंधन दल ने संवेदनशील पहाड़ी मार्गों पर चेतावनी बोर्ड लगाए?",
        "आपदा दल न खतरनाक डांडा बाटा पर चेताउनी तख्ती लगाईं?",
        "āpadā dal na khataranāk ḍāṃḍā bāṭā par chetāunī takhtī lagāīṃ?",
        "ap-da dal na khat-ar-nak dan-da ba-ta par che-ta-u-ni takh-ti la-ga-in",
        "आपदा दल न=आपदा दल ने | बाटा पर=मार्गों पर | चेताउनी तख्ती लगाईं=चेतावनी बोर्ड लगाए",
        []
    ),
    (
        "क्या दिल्ली से आए चुनाव पर्यवेक्षक ने मतदान केंद्रों का जायजा लिया?",
        "दिल्ली बिटौ आया चुनाव अफसर न पोलिंग बूथ कु जाइजा ली?",
        "dillī biṭau āyā chunāv aphsar na poliṃg būth ku jāijā lī?",
        "dil-li bi-tau a-ya chu-nav af-sar na po-ling buth ku jai-ja li",
        "दिल्ली बिटौ आया अफसर न=दिल्ली से आए अधिकारी ने | बूथ कु जाइजा ली=बूथ का जायजा लिया",
        [{"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या मुंबई के प्रवासी सामाजिक संगठन ने पर्वतीय विद्यालयों को पुस्तकें दान दीं?",
        "मुंबई का प्रवासी संगठन न पहाड़ी स्कूलों तैं पोथियां भेंट करीं?",
        "muṃbaī kā pravāsī saṃgaṭhan na pahāṛī skūloṃ taiṃ pothiyāṃ bheṃṭ karīṃ?",
        "mum-bai ka pra-va-si san-gath-an na pa-ha-di sku-lon tain po-thi-yan bhent ka-rin",
        "मुंबई का संगठन न=मुंबई के संगठन ने | स्कूलों तैं=विद्यालयों को | पोथियां भेंट करीं=पुस्तकें भेंट कीं",
        [{"surface": "मुंबई", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या भागीरथी नदी के जलस्तर में अत्यधिक वर्षा के बाद तेजी से वृद्धि हुई?",
        "भागीरथी नदी कु पाणी तेजु बरखा बाद झटपट बढ़ि?",
        "bhāgīrathī nadī ku pāṇī teju barakhā bād jhaṭapaṭ baṛhi?",
        "bha-gi-ra-thi na-di ku pa-ni te-ju bar-kha bad jhat-pat bad-hi",
        "भागीरथी नदी कु पाणी=भागीरथी नदी का जल | बरखा बाद=वर्षा के बाद | झटपट बढ़ि=तेजी से बढ़ा",
        [{"surface": "भागीरथी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या मंदाकिनी घाटी में स्थित पुलिया को सुरक्षा के लिहाज से बंद किया?",
        "मंदाकिनी घाटी कि साकळी पुलिया सुरक्षा खातिर बंद करी?",
        "maṃdākinī ghāṭī ki sākaḷī puliyā surakṣā khātir baṃd karī?",
        "man-da-ki-ni gha-ti ki sa-ka-li pu-li-ya su-rak-sha kha-tir band ka-ri",
        "मंदाकिनी घाटी कि पुलिया=मंदाकिनी घाटी की पुलिया | सुरक्षा खातिर=सुरक्षा हेतु | बंद करी=बंद की",
        [{"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या उपजिलाधिकारी महोदय ने पीड़ित जनता के कष्टों को ध्यानपूर्वक देखा?",
        "एसडीएम साहब न दुखी मनखियों का दुख तैं भलीभांति देखि?",
        "esaḍīema sāhab na dukhī manakhiyoṃ kā dukh taiṃ bhalībhāṃti dekhi?",
        "es-di-em sa-hab na duk-hi man-khi-yon ka dukh tain bha-li-bhan-ti dek-hi",
        "साहब न=महोदय ने | दुखी मनखियों का दुख तैं=दुखी लोगों के दुख को | देखि=देखा",
        []
    ),
    (
        "क्या तहसीलदार ने कंडवाल जी से अपनी पैतृक जमीन के कागजात दिखाने को कहा?",
        "तहसीलदार न कंडवाल जी तैं अपणि जमीन का कागद देखौण तैं बोलि?",
        "tahasīladār na kaṃḍavāl jī taiṃ apṇī jamīn kā kāgad dekhauṇ taiṃ boli?",
        "tah-sil-dar na kan-dwal ji tain ap-ni ja-min ka ka-gad dek-haun tain bo-li",
        "तहसीलदार न=तहसीलदार ने | कंडवाल जी तैं=कंडवाल जी से | जमीन का कागद=जमीन के कागजात | बोलि=कहा",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}, {"surface": "तहसीलदार", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या सुयाल जी की बहू ने आंगनबाड़ी केंद्र में पौष्टिक भोजन खाया?",
        "सुयाल जी कि ब्वारी न आंगनबाड़ी केंद्र मा पोसक खाण खै?",
        "suyāl jī ki bwārī na āṃganabāṛī keṃdra mā posak khāṇ khai?",
        "su-yal ji ki bwa-ri na an-gan-ba-di ken-dra ma po-sak khan khai",
        "सुयाल जी कि ब्वारी न=सुयाल जी की बहू ने | आंगनबाड़ी केंद्र मा=आंगनबाड़ी केंद्र में | खाण खै=भोजन खाया",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या कृषि वैज्ञानिक ने किसानों को नई जैविक खाद का प्रयोग करने को कहा?",
        "खेती वैज्ञानिक न काश्तकारों तैं जैविक खाद बरतण तैं बोलि?",
        "khetī vaijñānik na kāshtakāroṃ taiṃ jaivik khād barataṇ taiṃ boli?",
        "khe-ti vaij-na-nik na kash-ta-ka-ron tain jai-vik khad bar-tan tain bo-li",
        "वैज्ञानिक न=वैज्ञानिक ने | काश्तकारों तैं=किसानों को | खाद बरतण तैं बोलि=खाद प्रयोग करने को कहा",
        []
    ),
    (
        "क्या नंदा देवी बायोस्फीयर रिजर्व में दुर्लभ वन्यजीवों की गणना पूर्ण हुई?",
        "नंदा देवी रिजर्व मा दुर्लभ जनावरां कि गिनती पूरी ह्वे?",
        "nandā devī rijarva mā durlabh janāvarāṃ ki ginatī pūrī hwe?",
        "nan-da de-vi ri-jarv ma dur-labh ja-na-va-ran ki gin-ti pu-ri hwe",
        "नंदा देवी रिजर्व मा=नंदा देवी रिजर्व में | जनावरां कि गिनती=वन्यजीवों की गणना | पूरी ह्वे=पूर्ण हुई",
        [{"surface": "नंदा देवी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या चौखंबा पर्वत के छायाचित्र पर्यटन विकास विभाग की प्रदर्शनी में लगे?",
        "चौखंबा डांडा का फोटो पर्यटन प्रदर्शनी मा सज्या?",
        "chaukhambā ḍāṃḍā kā phoṭo paryaṭan pradarśanī mā sajyā?",
        "chauk-ham-ba dan-da ka fo-to par-ya-tan pra-dar-sha-ni ma saj-ya",
        "चौखंबा डांडा का फोटो=चौखंबा पर्वत के चित्र | प्रदर्शनी मा सज्या=प्रदर्शनी में सजे",
        [{"surface": "चौखंबा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या देहरादून बस अड्डा के पूछताछ काउंटर पर कर्मचारियों ने सही जानकारी दी?",
        "देहरादून बस अड्डा का पूछताछ पटल पर मुलाजिमों न खरी खबर दी?",
        "deharādūn bas aḍḍā kā pūchhatāchh paṭal par mulājimoṃ na kharī khabar dī?",
        "deh-ra-dun bas ad-da ka puchh-tachh pa-tal par mu-la-ji-mon na kha-ri kha-bar di",
        "देहरादून बस अड्डा का पटल पर=देहरादून बस अड्डे के काउंटर पर | खरी खबर दी=सही जानकारी दी",
        [{"surface": "देहरादून बस अड्डा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या जिला न्यायालय ने भूमि बंदोबस्त के विवादित मामले पर अंतिम फैसला सुनाया?",
        "जिला कचहरी न जमीन झगड़ा पर आखिर फैसला सुणै?",
        "jilā kachaharī na jamīn jhagaṛā par ākhir phaisalā suṇai?",
        "ji-la ka-chah-ri na ja-min jhag-da par a-khir fai-sla su-nai",
        "जिला कचहरी न=जिला न्यायालय ने | जमीन झगड़ा पर=भूमि विवाद पर | फैसला सुणै=फैसला सुनाया",
        []
    ),
    (
        "क्या सरकारी अस्पताल के अधीक्षक ने एंबुलेंस सेवा को चौबीस घंटे सक्रिय रखा?",
        "सरकारी अस्पताल का हाकिम न एंबुलेंस सुविधा हर बखत चालू राखी?",
        "sarakārī aspatāl kā hākim na eṃbuleṃs suvidhā har bakhat chālū rākhī?",
        "sar-ka-ri as-pa-tal ka ha-kim na em-bu-lens su-vidh-a har bak-hat cha-lu rak-hi",
        "सरकारी अस्पताल का हाकिम न=सरकारी अस्पताल के अधीक्षक ने | सुविधा चालू राखी=सेवा सक्रिय रखी",
        [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}, {"surface": "एंबुलेंस", "type": "org", "copied_verbatim": True}]
    ),
    (
        "क्या ग्रामीण बैंक के खजांची ने वृद्ध महिला को पासबुक में प्रविष्टि कर के दी?",
        "देहाती बैंक का कैशियर न बुढ़िया तैं पासबुक मा हिसाब लिखिक दी?",
        "dehātī baiṃk kā kaishiyar na buṛhiyā taiṃ pāsabuk mā hisāb likhik dī?",
        "de-ha-ti baink ka kai-shi-yar na bud-hi-ya tain pas-buk ma hi-sab likh-ik di",
        "देहाती बैंक का कैशियर न=ग्रामीण बैंक के खजांची ने | बुढ़िया तैं=वृद्ध महिला को | हिसाब लिखिक दी=प्रविष्टि कर दी",
        [{"surface": "बैंक", "type": "org", "copied_verbatim": True}]
    ),
    (
        "क्या कंडवाल जी ने बिजली बिल में गड़बड़ी सुधारने का आवेदन दिया?",
        "कंडवाल जी न बिजली बिल कि खोट सुधरण अर्जी दी?",
        "kaṃḍavāl jī na bijalī bil ki khoṭ sudharaṇ arjī dī?",
        "kan-dwal ji na bij-li bil ki khot sudh-ran ar-ji di",
        "कंडवाल जी न=कंडवाल जी ने | बिल कि खोट सुधरण=बिल की गड़बड़ी सुधारने | अर्जी दी=आवेदन दिया",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या सुयाल जी की बेटी को उच्च शिक्षा हेतु सरकारी छात्रवृत्ति प्राप्त हुई?",
        "सुयाल जी कि नौनि तैं ठुलि पढ़ाई खातिर वजीफा मिळि?",
        "suyāl jī ki naunī taiṃ ṭhulī paṛhāī khātir vajīphā miḷi?",
        "su-yal ji ki nau-ni tain thu-li pad-ha-i kha-tir va-ji-fa mi-li",
        "सुयाल जी कि नौनि तैं=सुयाल जी की बेटी को | ठुलि पढ़ाई खातिर=उच्च शिक्षा हेतु | वजीफा मिळि=छात्रवृत्ति मिली",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या दिल्ली से आए पर्यावरण विशेषज्ञों ने हिमालय के ग्लेशियरों का अध्ययन किया?",
        "दिल्ली बिटौ आया पर्यावरण जानकारां न हिमाल का बाम कु अध्ययन करि?",
        "dillī biṭau āyā paryāvaraṇ jānakārāṃ na himāl kā bām ku adhyayan kari?",
        "dil-li bi-tau a-ya par-ya-va-ran jan-ka-ran na hi-mal ka bam ku adh-ya-yan ka-ri",
        "दिल्ली बिटौ आया जानकारां न=दिल्ली से आए विशेषज्ञों ने | हिमाल का बाम कु अध्ययन करि=ग्लेशियरों का अध्ययन किया",
        [{"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या मुंबई की दवा कंपनी ने पर्वतीय स्वास्थ्य शिविर में निशुल्क औषधियां बांटीं?",
        "मुंबई कि दवाई कंपनी न पहाड़ी कैंप मा मुफत दवाई बाँटीं?",
        "muṃbaī ki davāī kaṃpanī na pahāṛī kaiṃp mā muphat davāī bām̐ṭīṃ?",
        "mum-bai ki da-va-i kam-pa-ni na pa-ha-di kaimp ma muf-at da-va-i ban-tin",
        "मुंबई कि कंपनी न=मुंबई की कंपनी ने | कैंप मा=शिविर में | मुफत दवाई बाँटीं=निशुल्क दवाइयां बांटीं",
        [{"surface": "मुंबई", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या भागीरथी के प्रवाह क्षेत्र में प्लास्टिक कचरा फेंकने पर जुर्माना लगेगा?",
        "भागीरथी का किनारा प्लास्टिक कूड़ा फ्यंकण पर डंड लगळु?",
        "bhāgīrathī kā kinārā plāsṭik kūṛā phyaṃkaṇ par ḍaṃḍ lagaḷu?",
        "bha-gi-ra-thi ka ki-na-ra plas-tik ku-da fyan-kan par dand lag-lu",
        "भागीरथी का किनारा=भागीरथी के किनारे | कूड़ा फ्यंकण पर=कचरा फेंकने पर | डंड लगळु=जुर्माना लगेगा",
        [{"surface": "भागीरथी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या मंदाकिनी किनारे स्थित पुराने धर्मशाला का जीर्णोद्धार पर्यटन विभाग करेगा?",
        "मंदाकिनी कनि पुराणि धरमशाला कु सुधार पर्यटन विभाग करळु?",
        "maṃdākinī kani purāṇi dharamaśālā ku sudhār paryaṭan vibhāg karaḷu?",
        "man-da-ki-ni ka-ni pu-ra-ni dhar-am-sha-la ku sudh-ar par-ya-tan vi-bhag kar-lu",
        "मंदाकिनी कनि=मंदाकिनी किनारे | धरमशाला कु सुधार=धर्मशाला का सुधार | पर्यटन विभाग करळु=पर्यटन विभाग करेगा",
        [{"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}, {"surface": "पर्यटन विभाग", "type": "org", "copied_verbatim": True}]
    ),
    (
        "क्या नंदा देवी चोटी के पास पर्वतारोहण अभियान दल को सुरक्षित आश्रय मिला?",
        "नंदा देवी चोटी नजीक चढ़ाई वाळा दल तैं राजी शरण मिळि?",
        "nandā devī choṭī najīk chaṛhāī vāḷā dal taiṃ rājī śaraṇ miḷi?",
        "nan-da de-vi cho-ti na-jik cha-dha-i va-la dal tain ra-ji sha-ran mi-li",
        "नंदा देवी चोटी नजीक=नंदा देवी चोटी पास | चढ़ाई वाळा दल तैं=अभियान दल को | शरण मिळि=आश्रय मिला",
        [{"surface": "नंदा देवी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या चौखंबा घाटी में मौसम विज्ञान केंद्र ने भारी हिमपात की चेतावनी जारी की?",
        "चौखंबा घाटी मा मौसम दफ्तर न भौत हिंउ पड़ण कि चेताउनी दी?",
        "chaukhambā ghāṭī mā mausam daphtar na bhaut hiṃu paṛaṇ ki chetāunī dī?",
        "chauk-ham-ba gha-ti ma mau-sam daf-tar na bhaut hin-u pad-an ki che-ta-u-ni di",
        "चौखंबा घाटी मा=चौखंबा घाटी में | मौसम दफ्तर न=मौसम विज्ञान केंद्र ने | चेताउनी दी=चेतावनी जारी की",
        [{"surface": "चौखंबा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या देहरादून बस अड्डा से मसूरी के लिए नियमित रोडवेज बसें चलती हैं?",
        "देहरादून बस अड्डा बिटौ मसूरी खातिर रोज सरकारी बस हिंडदिन?",
        "deharādūn bas aḍḍā biṭau masūrī khātir roj sarakārī bas hiṃḍadin?",
        "deh-ra-dun bas ad-da bi-tau ma-su-ri kha-tir roj sar-ka-ri bas hin-da-din",
        "देहरादून बस अड्डा बिटौ=देहरादून बस अड्डे से | मसूरी खातिर=मसूरी हेतु | बस हिंडदिन=बसें चलती हैं",
        [{"surface": "देहरादून बस अड्डा", "type": "place", "copied_verbatim": True}, {"surface": "मसूरी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या कंडवाल जी ने गांव के प्राथमिक विद्यालय में शिक्षक की कमी का मुद्दा उठाया?",
        "कंडवाल जी न गौं का स्कूल मा मास्टर कि कमी बात उठै?",
        "kaṃḍavāl jī na gauṃ kā skūl mā māsṭar ki kamī bāt uṭhai?",
        "kan-dwal ji na gaun ka skul ma mas-tar ki ka-mi bat uth-ai",
        "कंडवाल जी न=कंडवाल जी ने | स्कूल मा मास्टर कमी=विद्यालय में शिक्षक की कमी | बात उठै=मुद्दा उठाया",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या सुयाल जी ने तहसील दिवस में पेयजल संकट के समाधान की मांग रखी?",
        "सुयाल जी न तहसील दिवस मा पाणी कि किल्लत दूर करण मांग राखी?",
        "suyāl jī na tahasīl divas mā pāṇī ki killat dūr karaṇ māṃg rākhī?",
        "su-yal ji na tah-sil di-vas ma pa-ni ki kil-lat dur ka-ran mang rak-hi",
        "सुयाल जी न=सुयाल जी ने | तहसील दिवस मा=तहसील दिवस में | मांग राखी=मांग रखी",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}, {"surface": "तहसील दिवस", "type": "org", "copied_verbatim": True}]
    ),
    (
        "क्या सरकारी अस्पताल के रक्तकोष में आपातकाल हेतु पर्याप्त रक्त संचित है?",
        "सरकारी अस्पताल का ब्लड बैंक मा आपात बखत खातिर खून च?",
        "sarakārī aspatāl kā blaḍ baiṃk mā āpāt bakhat khātir khūn ch?",
        "sar-ka-ri as-pa-tal ka blad baink ma a-pat bak-hat kha-tir khun ch",
        "सरकारी अस्पताल का बैंक मा=सरकारी अस्पताल के रक्तकोष में | खून च=रक्त उपलब्ध है",
        [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या पुलिस उपाधीक्षक ने पर्वतीय मार्गों पर यातायात नियमों का कड़ाई से पालन कराया?",
        "पुलिस अफसर न पहाड़ी बाटा पर गाड़ी नियम सख्ती से मनबैन?",
        "pulis aphsar na pahāṛī bāṭā par gāṛī niyam sakhtī se manabain?",
        "pu-lis af-sar na pa-ha-di ba-ta par ga-di ni-yam sakh-ti se man-bain",
        "पुलिस अफसर न=पुलिस अधिकारी ने | नियम सख्ती से मनबैन=नियमों का कड़ाई से पालन कराया",
        [{"surface": "पुलिस", "type": "org", "copied_verbatim": True}]
    ),
    (
        "क्या वन दरोगा ने कंडवाल जी को पौधरोपण हेतु निशुल्क देवदार के पौधे दिए?",
        "बण दरोगा न कंडवाल जी तैं रुख लगौण खातिर मुफ्त दियार का बिरवा दीन?",
        "baṇ darogā na kaṃḍavāl jī taiṃ rukh lagauṇ khātir mupht diyār kā biravā dīn?",
        "ban da-ro-ga na kan-dwal ji tain rukh la-gaun kha-tir muf-at di-yar ka bir-va din",
        "बण दरोगा न=वन दरोगा ने | कंडवाल जी तैं=कंडवाल जी को | बिरवा दीन=पौधे दिए",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या सुयाल जी की जेठानी ने महिला सशक्तिकरण कार्यशाला में अपने विचार व्यक्त किए?",
        "सुयाल जी कि जिठान न महिला बैठक मा अपणा विचार राखिन?",
        "suyāl jī ki jiṭhān na mahilā baiṭhak mā apṇā vichār rākhin?",
        "su-yal ji ki ji-than na ma-hi-la bai-thak ma ap-na vi-char rak-hin",
        "सुयाल जी कि जिठान न=सुयाल जी की जेठानी ने | बैठक मा=कार्यशाला में | विचार राखिन=विचार व्यक्त किए",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या दिल्ली से आए दल ने पर्वतीय क्षेत्रों में निष्पक्ष मतदान कराया?",
        "दिल्ली बिटौ आया दल न पहाड़ मा निष्पक्ष वोटिंग करै?",
        "dillī biṭau āyā dal na pahāṛ mā niṣpakṣ voṭiṃg karai?",
        "dil-li bi-tau a-ya dal na pa-had ma nish-paksh vo-ting ka-rai",
        "दिल्ली बिटौ आया दल न=दिल्ली से आए दल ने | पहाड़ मा=पहाड़ में | वोटिंग करै=मतदान कराया",
        [{"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या मुंबई के उद्योगपति ने पर्वतीय हस्तशिल्प को बढ़ावा देने हेतु प्रदर्शनी लगाई?",
        "मुंबई का सेठी न पहाड़ी दस्तकारी बढ़ौण खातिर नुमाइश लगै?",
        "muṃbaī kā seṭhī na pahāṛī dastakārī baṛhauṇ khātir numāiś lagai?",
        "mum-bai ka se-thi na pa-ha-di das-ta-ka-ri bad-haun kha-tir nu-ma-ish la-gai",
        "मुंबई का सेठी न=मुंबई के उद्योगपति ने | दस्तकारी खातिर नुमाइश लगै=हस्तशिल्प हेतु प्रदर्शनी लगाई",
        [{"surface": "मुंबई", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या भागीरथी तट पर आयोजित स्वच्छता अभियान में स्थानीय युवाओं ने उत्साहपूर्वक श्रमदान किया?",
        "भागीरथी तीर सफाई अभियान मा नौनों न मन लगाइक हाथ बंटै?",
        "bhāgīrathī tīr saphāī abhiyān mā naunoṃ na man lagāik hāth baṃṭai?",
        "bha-gi-ra-thi tir sa-fa-i ab-hi-yan ma nau-non na man la-ga-ik hath ban-tai",
        "भागीरथी तीर=भागीरथी किनारे | नौनों न=युवाओं ने | हाथ बंटै=श्रमदान किया",
        [{"surface": "भागीरथी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या मंदाकिनी नदी के तटबंध निर्माण का ठेका किसी स्थानीय निर्माण एजेंसी को मिला?",
        "मंदाकिनी किनारा बंध बणौण कु ठेको कखि का एजेंसी तैं मिळि?",
        "maṃdākinī kinārā baṃdh baṇauṇ ku ṭheko kakhi kā ejeṃsī taiṃ miḷi?",
        "man-da-ki-ni ki-na-ra bandh ba-naun ku the-ko kak-hi ka e-jen-si tain mi-li",
        "मंदाकिनी किनारा बंध बणौण कु=मंदाकिनी तटबंध निर्माण का | ठेको मिळि=ठेका मिला",
        [{"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या नंदा देवी अभयारण्य में अवैध शिकारियों के विरुद्ध वन विभाग ने सख्त कार्रवाई की?",
        "नंदा देवी बण मा सिकारियों का खिलाफ बण विभाग न कड़ा कदम उठैन?",
        "nandā devī baṇ mā sikāriyoṃ kā khilāph baṇ vibhāg na kaṛā kadam uṭhain?",
        "nan-da de-vi ban ma si-ka-ri-yon ka khi-laf ban vi-bhag na ka-da ka-dam uth-ain",
        "नंदा देवी बण मा=नंदा देवी वन में | बण विभाग न=वन विभाग ने | कड़ा कदम उठैन=सख्त कार्रवाई की",
        [{"surface": "नंदा देवी", "type": "place", "copied_verbatim": True}]
    ),
]
