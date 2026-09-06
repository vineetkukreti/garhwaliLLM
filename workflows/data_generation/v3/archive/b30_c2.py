# 70 pairs for C-NAMED-ENTITY-PASSTHROUGH-02
# domain: migration_city, register: formal_written, length: long_15_25
# required entities: बद्रीनाथ, गंगोत्री, यमुनोत्री, अलकनंदा, भंडारी
# required vocab: बगौणु, पछाणन, जाण, बेटु, सस्या, बण, घास/लकड़ी

DATA_C2 = [
    # 1-10: Required entities & core vocabulary in migration/city context
    (
        "भंडारी जी का बड़ा बेटा दिल्ली शहर में नौकरी छोड़कर बद्रीनाथ धाम में नया आश्रम बनाना चाहता है।",
        "भंडारी जी कु ठुलु बेटु दिल्ली बटि नौकिरी छोड़िक बद्रीनाथ धाम मा नयु आश्रम बणौण चहन्दु।",
        "bhaṃḍārī jī ku ṭhulu beṭu dillī baṭi naukirī choṛik badrīnāth dhām mā nayu āshram baṇauṇ chahandu.",
        "bhan-da-ri ji ku thu-lu be-tu dil-li ba-ti nauk-ri chod-ik bad-ri-nath dham ma na-yu ash-ram ba-naun cha-han-du",
        "भंडारी जी कु=भंडारी जी का | ठुलु बेटु=बड़ा बेटा | दिल्ली बटि=दिल्ली से | बद्रीनाथ धाम मा=बद्रीनाथ धाम में | आश्रम बणौण चहन्दु=आश्रम बनाना चाहता है",
        [
            {"surface": "भंडारी", "type": "person", "copied_verbatim": True},
            {"surface": "दिल्ली", "type": "place", "copied_verbatim": True},
            {"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "पवित्र अलकनंदा नदी का निर्मल जल गंगोत्री और यमुनोत्री के ऊंचे पहाड़ों से नीचे की ओर निरंतर बहता है।",
        "अलकनंदा नदी कु नीर गंगोत्री अर यमुनोत्री का डांडा बटि तळे बगदु रौन्दु च।",
        "alakanandā nadī ku nīr gaṃgotrī ar yamunotrī kā ḍāṃḍā baṭi taḷe bagadu raundu ch.",
        "al-ak-nan-da na-di ku nir gan-go-tri ar ya-mu-no-tri ka dan-da ba-ti ta-le bag-du raun-du ch",
        "अलकनंदा नदी कु=अलकनंदा नदी का | गंगोत्री अर यमुनोत्री का=गंगोत्री और यमुनोत्री के | डांडा बटि=पहाड़ों से | बगदु रौन्दु च=बहता रहता है",
        [
            {"surface": "अलकनंदा", "type": "place", "copied_verbatim": True},
            {"surface": "गंगोत्री", "type": "place", "copied_verbatim": True},
            {"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "गाँव की वृद्ध सास अपनी बहू के साथ घने जंगल से रोज घास और लकड़ी लाती है।",
        "गौं कि सस्या अपणि ब्वारी दगड़ि बण बटि रोज घास अर लकड़ी ल्यान्दि।",
        "gauṃ ki sasyā apaṇi bvārī dagaṛi baṇ baṭi roj ghās ar lakaṛī lyāndi.",
        "gaun ki sas-ya ap-ni bwa-ri da-gdi ban ba-ti roj ghas ar lak-di lyan-di",
        "गौं कि सस्या=गाँव की सास | ब्वारी दगड़ि=बहू के साथ | बण बटि=जंगल से | घास अर लकड़ी ल्यान्दि=घास और लकड़ी लाती है",
        []
    ),
    (
        "शहर में रहने वाला बेटा अपने पुराने पहाड़ी गाँव के सीधे-सादे लोगों को बड़ी आसानी से पहचान लेता है।",
        "शहर मा रौण्या बेटु अपणा गौं का सीधा मनखियों तैं सौळु पछाणि लेन्दु।",
        "shahar mā rauṇyā beṭu apaṇā gauṃ kā sīdhā manakhiyoṃ taiṃ sauḷu pachhāṇi lendu.",
        "sha-har ma raun-ya be-tu ap-na gaun ka si-dha man-khi-yon tain sau-lu pa-chha-ni len-du",
        "शहर मा रौण्या बेटु=शहर में रहने वाला बेटा | गौं का मनखियों तैं=गाँव के लोगों को | पछाणि लेन्दु=पहचान लेता है",
        []
    ),
    (
        "भंडारी जी का परिवार मुंबई में पच्चीस साल बिताने के बाद अपने पैतृक गाँव वापस जाना चाहता है।",
        "भंडारी जी कु घौर मुंबई मा पच्चीस साल बितैक अपणा गौं जाण चहन्दु।",
        "bhaṃḍārī jī ku ghaur muṃbaī mā pachchīs sāl bitaik apaṇā gauṃ jāṇ chahandu.",
        "bhan-da-ri ji ku ghaur mum-bai ma pach-chis sal bi-taik ap-na gaun jan cha-han-du",
        "भंडारी जी कु घौर=भंडारी जी का परिवार | मुंबई मा=मुंबई में | गौं जाण चहन्दु=गाँव जाना चाहता है",
        [
            {"surface": "भंडारी", "type": "person", "copied_verbatim": True},
            {"surface": "मुंबई", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "पहाड़ी नदियों का शीतल जल अलकनंदा में मिलकर संपूर्ण घाटी को हरा-भरा और सुंदर बनाता है।",
        "डांडा कि गाडियों कु पाणी अलकनंदा मा मिलिक पुरि घाटी तैं सुघर बणौन्दु।",
        "ḍāṃḍā ki gāḍiyoṃ ku pāṇī alakanandā mā milik puri ghāṭī taiṃ sughar baṇaundu.",
        "dan-da ki ga-di-yon ku pa-ni al-ak-nan-da ma mi-lik pu-ri gha-ti tain su-ghar ba-naun-du",
        "गाडियों कु पाणी=नदियों का पानी | अलकनंदा मा मिलिक=अलकनंदा में मिलकर | सुघर बणौन्दु=सुंदर बनाता है",
        [{"surface": "अलकनंदा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "गंगोत्री धाम के पावन कपाट खुलने पर देश भर के श्रद्धालु दर्शन के लिए भारी संख्या में आते हैं।",
        "गंगोत्री धाम का द्वार खुलण पर देस भरि का जात्री दर्शन खातिर औन्दा।",
        "gaṃgotrī dhām kā dvār khulaṇ par des bhari kā jātrī darshan khātir aundā.",
        "gan-go-tri dham ka dwar khu-lan par des bha-ri ka jat-ri dar-shan kha-tir aun-da",
        "गंगोत्री धाम का द्वार=गंगोत्री धाम के कपाट | खुलण पर=खुलने पर | जात्री औन्दा=यात्री आते हैं",
        [{"surface": "गंगोत्री", "type": "place", "copied_verbatim": True}]
    ),
    (
        "यमुनोत्री की कठिन चढ़ाई पर घोड़े और खच्चर तीर्थयात्रियों को उनके अंतिम गंतव्य तक पहुँचाते हैं।",
        "यमुनोत्री कि खरि चढ़ाई पर घोड़ा अर खच्चर जात्रियों तैं मथैं पुँचौन्दा।",
        "yamunotrī ki khari chaṛhāī par ghoṛā ar khachchar jātriyoṃ taiṃ mathaiṃ pu~chaundā.",
        "ya-mu-no-tri ki kha-ri chad-ha-i par gho-da ar khach-char jat-ri-yon tain ma-thain pun-chaun-da",
        "यमुनोत्री कि चढ़ाई पर=यमुनोत्री की चढ़ाई पर | जात्रियों तैं पुँचौन्दा=यात्रियों को पहुँचाते हैं",
        [{"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}]
    ),
    (
        "प्रवासी युवा शहरों की आपाधापी से तंग आकर बद्रीनाथ की शांत वादियों में शांति खोजने आते हैं।",
        "परदेशी नौना शहर कि भीड़ से थकि बद्रीनाथ कि घाटी मा शांति खोज्दा।",
        "paradeshī naunā shahar ki bhīṛ se thaki badrīnāth ki ghāṭī mā shāṃti khojdā.",
        "par-de-shi nau-na sha-har ki bhid se tha-ki bad-ri-nath ki gha-ti ma shan-ti khoj-da",
        "परदेशी नौना=प्रवासी युवा | शहर कि भीड़ से=शहर की भीड़ से | बद्रीनाथ मा खोज्दा=बद्रीनाथ में खोजते हैं",
        [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "बरसात के मौसम में जब पहाड़ी नाले उफान पर आते हैं, तो पानी मिट्टी को तेजी से बहाता है।",
        "चौमास मा जद गाड़ उफाण पर औन्दि, त पाणी माटि तैं बगौन्दु।",
        "chaumās mā jad gāṛ uphāṇ par aundi, ta pāṇī māṭi taiṃ bagaundu.",
        "chau-mas ma jad gad u-phan par aun-di ta pa-ni ma-ti tain ba-gaun-du",
        "चौमास मा=बरसात में | गाड़ उफाण पर औन्दि=नाला उफान पर आता है | पाणी माटि तैं बगौन्दु=पानी मिट्टी को बहाता है",
        []
    ),

    # 11-20: City life vs village roots
    (
        "दिल्ली में नौकरी करने वाला युवा अपने गाँव के खेतों और जंगलों को हमेशा याद करता है।",
        "दिल्ली मा नौकिरी करण वाळो नौनु अपणा गौं का बण तैं याद करन्दु।",
        "dillī mā naukirī karaṇ vāḷo naunu apaṇā gauṃ kā baṇ taiṃ yād karandu.",
        "dil-li ma nauk-ri ka-ran wa-lo nau-nu ap-na gaun ka ban tain yad ka-ran-du",
        "दिल्ली मा=दिल्ली में | नौकिरी करण वाळो=नौकरी करने वाला | बण तैं याद करन्दु=जंगल याद करता है",
        [{"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "मुंबई की तेज रफ्तार जिंदगी में लोग अपने परिवार के सुख-दुख को भूलने लगते हैं।",
        "मुंबई कि तेज जिंदगी मा मनखि अपणा घौर का सुख-दुख तैं बिसरदा।",
        "muṃbaī ki tej jiṃdagī mā manakhi apaṇā ghaur kā sukh-dukh taiṃ bisaradā.",
        "mum-bai ki tej jin-da-gi ma man-khi ap-na ghaur ka sukh dukh tain bis-ra-da",
        "मुंबई कि तेज जिंदगी मा=मुंबई की तेज जिंदगी में | मनखि बिसरदा=लोग भूलते हैं",
        [{"surface": "मुंबई", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भंडारी जी ने देहरादून में नया घर बनाया, लेकिन उनका मन हमेशा पैतृक गाँव में ही रहता है।",
        "भंडारी जी न देहरादून मा नयु घौर बणै, पर मन गौं मा रौन्दु।",
        "bhaṃḍārī jī na deharādūn mā nayu ghaur baṇai, par man gauṃ mā raundu.",
        "bhan-da-ri ji na deh-ra-dun ma na-yu ghaur ba-nai par man gaun ma raun-du",
        "भंडारी जी न=भंडारी जी ने | देहरादून मा=देहरादून में | मन गौं मा रौन्दु=मन गाँव में रहता है",
        [
            {"surface": "भंडारी", "type": "person", "copied_verbatim": True},
            {"surface": "देहरादून", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "बद्रीनाथ के दर्शन करके श्रद्धालु अपने जीवन को धन्य मानते हैं और पुण्य अर्जित करते हैं।",
        "बद्रीनाथ का दर्शन करिक सरधालु अपणा जीण तैं धन्य मान्दा छन।",
        "badrīnāth kā darshan karik saradhālu apaṇā jīṇ taiṃ dhanya māndā chhan.",
        "bad-ri-nath ka dar-shan ka-rik sar-dha-lu ap-na jin tain dhan-ya man-da chhan",
        "बद्रीनाथ का दर्शन करिक=बद्रीनाथ के दर्शन करके | जीण तैं धन्य मान्दा=जीवन धन्य मानते हैं",
        [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "गंगोत्री से निकलने वाली भागीरथी नदी देवप्रयाग में अलकनंदा से मिलकर गंगा कहलाती है।",
        "गंगोत्री बटि निकळणि नदी देवप्रयाग मा अलकनंदा दगड़ि मिलिक गंगा बणदि।",
        "gaṃgotrī baṭi nikaḷaṇi nadī devaprayāg mā alakanandā dagaṛi milik gaṃgā baṇadi.",
        "gan-go-tri ba-ti ni-kal-ni na-di de-va-pra-yag ma al-ak-nan-da da-gdi mi-lik gan-ga ban-di",
        "गंगोत्री बटि निकळणि=गंगोत्री से निकलने वाली | अलकनंदा दगड़ि मिलिक=अलकनंदा से मिलकर | गंगा बणदि=गंगा बनती है",
        [
            {"surface": "गंगोत्री", "type": "place", "copied_verbatim": True},
            {"surface": "देवप्रयाग", "type": "place", "copied_verbatim": True},
            {"surface": "अलकनंदा", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "यमुनोत्री के पवित्र तप्त कुंड में श्रद्धालु स्नान करके अपनी शारीरिक थकान दूर करते हैं।",
        "यमुनोत्री का ताता कुंड मा सरधालु न्हैक अपणि थकान मिटौन्दा छन।",
        "yamunotrī kā tātā kuṃḍ mā saradhālu nhaik apaṇi thakān miṭaundā chhan.",
        "ya-mu-no-tri ka ta-ta kund ma sar-dha-lu nhaik ap-ni tha-kan mi-taun-da chhan",
        "यमुनोत्री का कुंड मा=यमुनोत्री के कुंड में | न्हैक=नहाकर | थकान मिटौन्दा=थकान मिटाते हैं",
        [{"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}]
    ),
    (
        "गाँव की वृद्ध सास ने अपनी बहू को पारंपरिक रीति-रिवाजों का पूरा ज्ञान दिया।",
        "गौं कि सस्या न ब्वारी तैं पुरानि रीति-नीति सिखै।",
        "gauṃ ki sasyā na bvārī taiṃ purāni rīti-nīti sikhai.",
        "gaun ki sas-ya na bwa-ri tain pu-ra-ni ri-ti ni-ti sik-hai",
        "सस्या न=सास ने | ब्वारी तैं=बहू को | नीति सिखै=ज्ञान दिया",
        []
    ),
    (
        "शहर से गाँव लौटा बेटा अपने माता-पिता के कृषि कार्यों में हाथ बंटाने लगा।",
        "शहर बटि बौड़्युँ बेटु अपणा मा-बुबा का काम मा हाथ लगौण बैठि।",
        "shahar baṭi bauṛyu~ beṭu apaṇā mā-bubā kā kām mā hāth lagauṇ baiṭhi.",
        "sha-har ba-ti bau-dyun be-tu ap-na ma bu-ba ka kam ma hath la-gaun bai-thi",
        "शहर बटि बौड़्युँ बेटु=शहर से लौटा बेटा | काम मा हाथ लगौण बैठि=काम में हाथ बंटाने लगा",
        []
    ),
    (
        "पहाड़ी महिलाएं घने जंगलों से रोज सिर पर भारी घास और लकड़ी ढोती हैं।",
        "पहाड़ी महिला बण बटि रोज सिर पर घास अर लकड़ी ल्योन्दिन।",
        "pahāṛī mahilā baṇ baṭi roj sir par ghās ar lakaṛī lyondin.",
        "pa-ha-di ma-hi-la ban ba-ti roj sir par ghas ar lak-di lyon-din",
        "महिला बण बटि=महिलाएं जंगल से | सिर पर घास अर लकड़ी=सिर पर घास और लकड़ी | ल्योन्दिन=लाती हैं",
        []
    ),
    (
        "प्रवासी व्यक्ति शहर की भीड़भाड़ में भी अपने पहाड़ी भाइयों को आसानी से पहचान लेते हैं।",
        "परदेशी मनखि शहर कि भीड़ मा भी अपणा पहाड़ी भै तैं पछाणदा।",
        "paradeshī manakhi shahar ki bhīṛ mā bhī apaṇā pahāṛī bhai taiṃ pachhāṇdā.",
        "par-de-shi man-khi sha-har ki bhid ma bhi ap-na pa-ha-di bhai tain pa-chhan-da",
        "परदेशी मनखि=प्रवासी लोग | पहाड़ी भै तैं=पहाड़ी भाइयों को | पछाणदा=पहचानते हैं",
        []
    ),

    # 21-30: Urban migration realities
    (
        "नोएडा के बहुमंजिला भवनों में रहने वाले उत्तराखंडी परिवार होली और दीवाली पर गाँव आते हैं।",
        "नोएडा का ठुला घौरूं मा रौण्या मनखि त्यौहार पर गौं औन्दा।",
        "noeḍā kā ṭhulā ghaurūṃ mā rauṇyā manakhi tyauhār par gauṃ aundā.",
        "noe-da ka thu-la ghaun-run ma raun-ya man-khi tyau-har par gaun aun-da",
        "नोएडा मा रौण्या=नोएडा में रहने वाले | त्यौहार पर=त्योहार पर | गौं औन्दा=गाँव आते हैं",
        [{"surface": "नोएडा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "गुरुग्राम की बड़ी कंपनियों में काम करने वाले युवा अपने भविष्य को सुरक्षित बनाना चाहते हैं।",
        "गुरुग्राम कि कंपनी मा काम करण वाळा नौना अपणु भविष्य ठीक चहन्दा।",
        "gurugrām ki kaṃpanī mā kām karaṇ vāḷā naunā apaṇu bhaviṣya ṭhīk chahandā.",
        "gu-ru-gram ki com-pa-ny ma kam ka-ran wa-la nau-na ap-nu bha-vish-ya thik cha-han-da",
        "गुरुग्राम कि कंपनी मा=गुरुग्राम की कंपनी में | नौना=युवा | ठीक चहन्दा=सुरक्षित चाहते हैं",
        [{"surface": "गुरुग्राम", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भंडारी जी का परिवार बद्रीनाथ के दर्शन के उपरांत हरिद्वार में गंगा आरती में शामिल हुआ।",
        "भंडारी जी कु घौर बद्रीनाथ बाद हरिद्वार आरती मा सामिल ह्वे।",
        "bhaṃḍārī jī ku ghaur badrīnāth bād haridvār āratī mā sāmil hve.",
        "bhan-da-ri ji ku ghaur bad-ri-nath bad ha-rid-war ar-ti ma sa-mil hwe",
        "भंडारी जी कु घौर=भंडारी जी का परिवार | बद्रीनाथ बाद=बद्रीनाथ के बाद | आरती मा सामिल ह्वे=आरती में शामिल हुआ",
        [
            {"surface": "भंडारी", "type": "person", "copied_verbatim": True},
            {"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True},
            {"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "गंगोत्री से बहने वाली भागीरथी नदी के किनारे अनेक ऋषि-मुनियों ने कठोर तपस्या की।",
        "गंगोत्री बटि बगणि नदी का कनि ऋषि-मुनियों न तपस्या करि।",
        "gaṃgotrī baṭi bagaṇi nadī kā kani ṛṣi-muniyoṃ na tapasyā kari.",
        "gan-go-tri ba-ti bag-ni na-di ka ka-ni ri-shi mu-ni-yon na ta-pas-ya ka-ri",
        "गंगोत्री बटि बगणि=गंगोत्री से बहने वाली | नदी का कनि=नदी के किनारे | तपस्या करि=तपस्या की",
        [{"surface": "गंगोत्री", "type": "place", "copied_verbatim": True}]
    ),
    (
        "यमुनोत्री धाम के दर्शन के लिए तीर्थयात्री कठिन संकरी पगडंडियों पर संभलकर कदम बढ़ाते हैं।",
        "यमुनोत्री धाम खातिर जात्री खरि डगर पर संभळिक हिंडदा।",
        "yamunotrī dhām khātir jātrī khari ḍagar par saṃbhaḷik hiṃḍadā.",
        "ya-mu-no-tri dham kha-tir jat-ri kha-ri da-gar par sam-bha-lik hin-da-da",
        "यमुनोत्री धाम खातिर=यमुनोत्री धाम के लिए | खरि डगर पर=कठिन रास्ते पर | संभळिक हिंडदा=संभलकर चलते हैं",
        [{"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}]
    ),
    (
        "अलकनंदा के तेज बहाव को देखकर किनारे खड़े श्रद्धालु प्रकृति के रौद्र रूप से डरते हैं।",
        "अलकनंदा कु तेजु बहाव देखिक कनि खड़ा सरधालु डरदा छन।",
        "alakanandā ku teju bahāv dekhik kani khaṛā saradhālu ḍaradā chhan.",
        "al-ak-nan-da ku te-ju ba-hav de-khik ka-ni kha-da sar-dha-lu dar-da chhan",
        "अलकनंदा कु बहाव=अलकनंदा का बहाव | देखिक=देखकर | सरधालु डरदा=श्रद्धालु डरते हैं",
        [{"surface": "अलकनंदा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "गाँव की सास अपनी बहू के साथ मिलकर शाम को पशुओं के लिए घास लाती है।",
        "गौं कि सस्या ब्वारी दगड़ि संज्या गोरूं खातिर घास ल्यान्दि।",
        "gauṃ ki sasyā bvārī dagaṛi saṃjyā gorūṃ khātir ghās lyāndi.",
        "gaun ki sas-ya bwa-ri da-gdi san-jya go-run kha-tir ghas lyan-di",
        "सस्या=सास | ब्वारी दगड़ि=बहू के साथ | घास ल्यान्दि=घास लाती है",
        []
    ),
    (
        "शहर से वापस लौटा बेटा अपने गाँव के प्राथमिक स्कूल में बच्चों को पढ़ाना चाहता है।",
        "शहर बटि बौड़्युँ बेटु अपणा स्कूल मा नौनों तैं पढ़ौण चहन्दु।",
        "shahar baṭi bauṛyu~ beṭu apaṇā skūl mā naunoṃ taiṃ paṛhauṇ chahandu.",
        "sha-har ba-ti bau-dyun be-tu ap-na skul ma nau-non tain pad-haun cha-han-du",
        "बौड़्युँ बेटु=लौटा बेटा | स्कूल मा नौनों तैं=स्कूल में बच्चों को | पढ़ौण चहन्दु=पढ़ाना चाहता है",
        []
    ),
    (
        "जंगल के किनारे रहने वाले ग्रामीण वर्षा ऋतु में सूखे पेड़ों की लकड़ी एकत्र करते हैं।",
        "बण का कनि रौण्या मनखि चौमास मा सुक्कि लकड़ी जमु करदा।",
        "baṇ kā kani rauṇyā manakhi chaumās mā sukkī lakaṛī jamu karadā.",
        "ban ka ka-ni raun-ya man-khi chau-mas ma suk-ki lak-di ja-mu kar-da",
        "बण का कनि=जंगल किनारे | सुक्कि लकड़ी=सूखी लकड़ी | जमु करदा=एकत्र करते हैं",
        []
    ),
    (
        "पहाड़ी समाज के लोग मेले में दूर-दराज के अपने रिश्तेदारों को तुरंत पहचान लेते हैं।",
        "पहाड़ का मनखि कौथिग मा अपणा रिस्तेदारों तैं तुरंत पछाणि लेन्दा।",
        "pahāṛ kā manakhi kauthig mā apaṇā risthedāroṃ taiṃ turaṃt pachhāṇi lendā.",
        "pa-had ka man-khi kau-thig ma ap-na ris-te-da-ron tain tu-rant pa-chha-ni len-da",
        "पहाड़ का मनखि=पहाड़ के लोग | कौथिग मा=मेले में | पछाणि लेन्दा=पहचान लेते हैं",
        []
    ),

    # 31-40: City work, education, returning home
    (
        "बंगलौर में सॉफ्टवेयर इंजीनियर का काम करने वाले युवक अपनी मातृभूमि से गहरा जुड़ाव रखते हैं।",
        "बंगलौर मा काम करण वाळा नौना अपणि मातृभूमि से मया रखदा।",
        "baṃgalaur mā kām karaṇ vāḷā naunā apaṇi mātṛbhūmi se mayā rakhadā.",
        "ban-ga-lore ma kam ka-ran wa-la nau-na ap-ni mat-ri-bhu-mi se ma-ya rakh-da",
        "बंगलौर मा=बंगलौर में | काम करण वाळा नौना=काम करने वाले युवक | मया रखदा=जुड़ाव रखते हैं",
        [{"surface": "बंगलौर", "type": "place", "copied_verbatim": True}]
    ),
    (
        "हैदराबाद के बड़े अस्पताल में कार्यरत डॉक्टर ने अपने पहाड़ी गाँव में स्वास्थ्य शिविर लगाया।",
        "हैदराबाद का अस्पताल मा काम करण वाळा डाक्टर न गौं मा कैंप लगै।",
        "haidarābād kā aspātāl mā kām karaṇ vāḷā ḍākṭar na gauṃ mā kaiṃp lagai.",
        "hai-dra-bad ka as-pa-tal ma kam ka-ran wa-la dak-tar na gaun ma camp la-gai",
        "हैदराबाद का अस्पताल मा=हैदराबाद के अस्पताल में | डाक्टर न=डॉक्टर ने | कैंप लगै=शिविर लगाया",
        [{"surface": "हैदराबाद", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भंडारी जी ने बद्रीनाथ की यात्रा के दौरान जरूरतमंद तीर्थयात्रियों को भोजन और कंबल बांटे।",
        "भंडारी जी न बद्रीनाथ कि जात्रा मा जात्रियों तैं खाण अर गातू बांटिन।",
        "bhaṃḍārī jī na badrīnāth ki jātrā mā jātriyoṃ taiṃ khāṇ ar gātū bāṃṭin.",
        "bhan-da-ri ji na bad-ri-nath ki jat-ra ma jat-ri-yon tain khan ar ga-tu ban-tin",
        "भंडारी जी न=भंडारी जी ने | बद्रीनाथ कि जात्रा मा=बद्रीनाथ यात्रा में | खाण अर गातू बांटिन=भोजन और कंबल बांटे",
        [
            {"surface": "भंडारी", "type": "person", "copied_verbatim": True},
            {"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "गंगोत्री से लाए गए पवित्र जल को श्रद्धालु अपने घरों के पूजा स्थल में श्रद्धापूर्वक रखते हैं।",
        "गंगोत्री बटि ल्यायूँ गंगाजल तैं सरधालु घौर का मंदर मा रखदा।",
        "gaṃgotrī baṭi lyāyū~ gaṃgājal taiṃ saradhālu ghaur kā maṃdar mā rakhadā.",
        "gan-go-tri ba-ti lya-yun gan-ga-jal tain sar-dha-lu ghaur ka man-dar ma rakh-da",
        "गंगोत्री बटि ल्यायूँ=गंगोत्री से लाया | गंगाजल तैं=गंगाजल को | मंदर मा रखदा=मंदिर में रखते हैं",
        [{"surface": "गंगोत्री", "type": "place", "copied_verbatim": True}]
    ),
    (
        "यमुनोत्री के दर्शन के बाद श्रद्धालुओं ने यमुना नदी की निर्मल धारा को नमन किया।",
        "यमुनोत्री का दर्शन बाद जात्रियों न जमुना नदी तैं धोक दी।",
        "yamunotrī kā darshan bād jātriyoṃ na jamunā nadī taiṃ dhok dī.",
        "ya-mu-no-tri ka dar-shan bad jat-ri-yon na ja-mu-na na-di tain dhok di",
        "यमुनोत्री का दर्शन बाद=यमुनोत्री के दर्शन बाद | नदी तैं धोक दी=नदी को नमन किया",
        [{"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}]
    ),
    (
        "अलकनंदा के किनारे बसे श्रीनगर शहर में विश्वविद्यालय के छात्र अध्ययन करते हैं।",
        "अलकनंदा का कनि बण्या श्रीनगर मा कालेज का नौना पढ़दा छन।",
        "alakanandā kā kani baṇyā shrīnagar mā kālej kā naunā paṛhadā chhan.",
        "al-ak-nan-da ka ka-ni ban-ya shri-na-gar ma col-lege ka nau-na padh-da chhan",
        "अलकनंदा का कनि=अलकनंदा किनारे | श्रीनगर मा=श्रीनगर में | नौना पढ़दा=छात्र पढ़ते हैं",
        [
            {"surface": "अलकनंदा", "type": "place", "copied_verbatim": True},
            {"surface": "श्रीनगर", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "गाँव की सास अपनी बहू के साथ मिलकर पारंपरिक चूल्हे पर मंडुवे की रोटी बनाती है।",
        "गौं कि सस्या ब्वारी दगड़ि मिलिक चूल्हा पर कोदा कि रोटि बणौन्दि।",
        "gauṃ ki sasyā bvārī dagaṛi milik chūlhā par kodā ki roṭi baṇaundi.",
        "gaun ki sas-ya bwa-ri da-gdi mi-lik chul-ha par ko-da ki ro-ti ba-naun-di",
        "सस्या=सास | ब्वारी दगड़ि=बहू के साथ | कोदा कि रोटि बणौन्दि=मंडुवे की रोटी बनाती है",
        []
    ),
    (
        "शहर में नौकरी करने वाला बेटा अपनी बूढ़ी माँ के लिए हर महीने पैसे भेजता है।",
        "शहर मा नौकिरी करण वाळो बेटु बुढ़ी ब्वै खातिर पईसा भेज्दु।",
        "shahar mā naukirī karaṇ vāḷo beṭu buṛhī bwai khātir paīsā bhejdu.",
        "sha-har ma nauk-ri ka-ran wa-lo be-tu bud-hi bwai kha-tir pai-sa bhej-du",
        "नौकिरी करण वाळो बेटु=नौकरी करने वाला बेटा | ब्वै खातिर=माँ के लिए | पईसा भेज्दु=पैसे भेजता है",
        []
    ),
    (
        "घने जंगलों के बीच से बहने वाले छोटे नाले बरसात के मौसम में उफनने लगते हैं।",
        "बण का बीच बटि बगणि नानि गाड़ चौमास मा उफळण बैठदि।",
        "baṇ kā bīch baṭi bagaṇi nāni gāṛ chaumās mā uphaḷaṇ baiṭhadi.",
        "ban ka bich ba-ti bag-ni na-ni gad chau-mas ma u-pha-lan bai-thdi",
        "बण का बीच बटि=जंगल के बीच से | गाड़ चौमास मा=नाला बरसात में | उफळण बैठदि=उफनने लगता है",
        []
    ),
    (
        "पुराने लोग अपनी संस्कृति और लोक गीतों को सुनकर अपने अतीत को भली-भांति पहचानते हैं।",
        "पुरोणा मनखि अपणि संस्कृति अर लोकगीत सुणिक पुरोणा दिन पछाणदा।",
        "puroṇā manakhi apaṇi saṃskṛti ar lokagīt suṇik puroṇā din pachhāṇdā.",
        "pu-ro-na man-khi ap-ni san-skri-ti ar lok-git su-nik pu-ro-na din pa-chhan-da",
        "पुरोणा मनखि=पुराने लोग | गीत सुणिक=गीत सुनकर | दिन पछाणदा=दिन पहचानते हैं",
        []
    ),

    # 41-50: More migration and pilgrimage intersections
    (
        "कोलकाता में व्यापार करने वाले प्रवासी उत्तरायणी कौथिक के मेले पर अपने पैतृक गाँव लौटते हैं।",
        "कोलकाता मा व्यापार करण वाळा मनखि उत्तरायणी कौथिग मा घौर बौड़दा।",
        "kolakātā mā vyāpār karaṇ vāḷā manakhi uttarāyaṇī kauthig mā ghaur bauṛadā.",
        "kol-ka-ta ma vya-par ka-ran wa-la man-khi ut-ta-ray-ni kau-thig ma ghaur bau-da-da",
        "कोलकाता मा व्यापार करण वाळा=कोलकाता में व्यापार करने वाले | घौर बौड़दा=घर लौटते हैं",
        [{"surface": "कोलकाता", "type": "place", "copied_verbatim": True}]
    ),
    (
        "पुणे के तकनीकी संस्थान में अध्ययनरत छात्र छुट्टियों में पहाड़ों की प्राकृतिक सुंदरता देखने आते हैं।",
        "पुणे बटि पढ़ाई करण वाळा नौना छुट्टी मा डांडा कि सुघरता देखण औन्दा।",
        "puṇe baṭi paṛhāī karaṇ vāḷā naunā chuṭṭī mā ḍāṃḍā ki sugharatā dekhaṇ aundā.",
        "pu-ne ba-ti padh-a-i ka-ran wa-la nau-na chut-ti ma dan-da ki su-ghar-ta de-khan aun-da",
        "पुणे बटि नौना=पुणे से छात्र | छुट्टी मा=छुट्टी में | सुघरता देखण औन्दा=सुंदरता देखने आते हैं",
        [{"surface": "पुणे", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भंडारी जी ने गंगोत्री और यमुनोत्री की यात्रा सफलतापूर्वक संपन्न करके भगवान का आभार माना।",
        "भंडारी जी न गंगोत्री अर यमुनोत्री कि जात्रा पुरि करिक भगवान तैं धोक दी।",
        "bhaṃḍārī jī na gaṃgotrī ar yamunotrī ki jātrā puri karik bhagavān taiṃ dhok dī.",
        "bhan-da-ri ji na gan-go-tri ar ya-mu-no-tri ki jat-ra pu-ri ka-rik bhag-wan tain dhok di",
        "भंडारी जी न=भंडारी जी ने | गंगोत्री अर यमुनोत्री=गंगोत्री और यमुनोत्री | जात्रा पुरि करिक=यात्रा पूरी करके | धोक दी=प्रणाम किया",
        [
            {"surface": "भंडारी", "type": "person", "copied_verbatim": True},
            {"surface": "गंगोत्री", "type": "place", "copied_verbatim": True},
            {"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "बद्रीनाथ के विशाल मंदिर के प्रांगण में श्रद्धालुओं ने अखंड ज्योति के दर्शन किए।",
        "बद्रीनाथ का मंदर का चौक मा सरधालुओं न अखंड ज्योति का दर्शन करिन।",
        "badrīnāth kā maṃdar kā chauk mā saradhāluoṃ na akhaṃḍ jyoti kā darshan karin.",
        "bad-ri-nath ka man-dar ka chauk ma sar-dha-lu-on na a-khand jyo-ti ka dar-shan ka-rin",
        "बद्रीनाथ का मंदर मा=बद्रीनाथ के मंदिर में | ज्योति का दर्शन करिन=ज्योति के दर्शन किए",
        [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "अलकनंदा नदी के दोनों किनारों पर बने सीढ़ीदार घाट श्रद्धालुओं से भरे रहते हैं।",
        "अलकनंदा का दुयूँ कनि बण्या घाट सरधालुओं से भरयाँ रौन्दा छन।",
        "alakanandā kā duyū~ kani baṇyā ghāṭ saradhāluoṃ se bharyā~ raundā chhan.",
        "al-ak-nan-da ka du-yun ka-ni ban-ya ghat sar-dha-lu-on se bhar-yan raun-da chhan",
        "अलकनंदा का दुयूँ कनि=अलकनंदा के दोनों तरफ | घाट भरयाँ रौन्दा=घाट भरे रहते हैं",
        [{"surface": "अलकनंदा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "गाँव की सास अपनी बहू को लेकर पास के शिव मंदिर में जलाभिषेक करने गई।",
        "गौं कि सस्या ब्वारी तैं लैक शिव मंदर मा पाणी चढ़ौण गे।",
        "gauṃ ki sasyā bvārī taiṃ laik shiv maṃdar mā pāṇī chaṛhauṇ ge.",
        "gaun ki sas-ya bwa-ri tain laik shiv man-dar ma pa-ni chad-haun ge",
        "सस्या ब्वारी तैं लैक=सास बहू को लेकर | मंदर मा गे=मंदिर में गई",
        []
    ),
    (
        "शहर में रहने वाला बेटा अपने पिता के साथ खेत में नए फलदार पौधे लगाना चाहता है।",
        "शहर मा रौण्या बेटु बुबा दगड़ि सारि मा नया रुख लगौण चहन्दु।",
        "shahar mā rauṇyā beṭu bubā dagaṛi sāri mā nayā rukh lagauṇ chahandu.",
        "sha-har ma raun-ya be-tu bu-ba da-gdi sa-ri ma na-ya rukh la-gaun cha-han-du",
        "शहर मा रौण्या बेटु=शहर में रहने वाला बेटा | बुबा दगड़ि=पिता के साथ | रुख लगौण चहन्दु=पेड़ लगाना चाहता है",
        []
    ),
    (
        "घने जंगल में चरने वाली गायें शाम होते ही अपने बाड़े की ओर लौट आती हैं।",
        "बण मा चर्णि गौ संज्या हुन्दै अपणा गौठ मा बौड़िक औन्दि।",
        "baṇ mā charṇi gau saṃjyā hundai apaṇā gauṭh mā bauṛik aundi.",
        "ban ma char-ni gau san-jya hun-dai ap-na gauth ma bau-dik aun-di",
        "बण मा चर्णि गौ=जंगल में चरने वाली गाय | गौठ मा बौड़िक औन्दि=बाड़े में लौट आती है",
        []
    ),
    (
        "अनुभवी किसान आसमान में घने बादलों को देखकर बारिश की संभावना को तुरंत पहचान लेते हैं।",
        "किसान बादळ तैं देखिक बरखा कु अंदाज पछाणि लेन्दा।",
        "kisān bādaḷ taiṃ dekhik barakhā ku aṃdāj pachhāṇi lendā.",
        "ki-san ba-dal tain de-khik bar-kha ku an-daj pa-chha-ni len-da",
        "किसान बादळ देखिक=किसान बादलों को देखकर | बरखा कु अंदाज पछाणि लेन्दा=बारिश का अनुमान पहचान लेते हैं",
        []
    ),
    (
        "बरसात के समय पानी का तेज बहाव पहाड़ी पगडंडियों की मिट्टी को तेजी से बहाता है।",
        "चौमास मा तेजु पाणी डगर कि माटि तैं बगौन्दु।",
        "chaumās mā teju pāṇī ḍagar ki māṭi taiṃ bagaundu.",
        "chau-mas ma te-ju pa-ni da-gar ki ma-ti tain ba-gaun-du",
        "चौमास मा तेजु पाणी=बरसात में तेज पानी | डगर कि माटि तैं बगौन्दु=रास्ते की मिट्टी को बहाता है",
        []
    ),

    # 51-60: Cultural heritage and community resilience
    (
        "जयपुर में हस्तशिल्प का काम करने वाले कारीगर पहाड़ी काष्ठकला की बहुत प्रशंसा करते हैं।",
        "जयपुर मा काम करण वाळा कारीगर डांडा कि काष्ठकला कि बड़ाई करदा।",
        "jayapur mā kām karaṇ vāḷā kārīgar ḍāṃḍā ki kāṣṭhakalā ki baṛāī karadā.",
        "jai-pur ma kam ka-ran wa-la ka-ri-gar dan-da ki kashth-ka-la ki ba-da-i kar-da",
        "जयपुर मा कारीगर=जयपुर में कारीगर | काष्ठकला कि बड़ाई करदा=काष्ठकला की प्रशंसा करते हैं",
        [{"surface": "जयपुर", "type": "place", "copied_verbatim": True}]
    ),
    (
        "लखनऊ में सिविल सेवा की तैयारी करने वाले युवा अपने राज्य का नाम रोशन करना चाहते हैं।",
        "लखनऊ मा पढ़ाई करण वाळा नौना अपणा राज्य कु नौं ऊँचो करण चहन्दा।",
        "lakhanau mā paṛhāī karaṇ vāḷā naunā apaṇā rājya ku nauṃ ū~cho karaṇ chahandā.",
        "lakh-nau ma padh-a-i ka-ran wa-la nau-na ap-na raj-ya ku naun un-cho ka-ran cha-han-da",
        "लखनऊ मा नौना=लखनऊ में युवा | नौं ऊँचो करण चहन्दा=नाम रोशन करना चाहते हैं",
        [{"surface": "लखनऊ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भंडारी जी ने यमुनोत्री की यात्रा में श्रद्धालुओं के लिए निशुल्क भोजन और जल की व्यवस्था की।",
        "भंडारी जी न यमुनोत्री मा जात्रियों खातिर खाण अर पाणी कु इंतजाम करि।",
        "bhaṃḍārī jī na yamunotrī mā jātriyoṃ khātir khāṇ ar pāṇī ku iṃtajām kari.",
        "bhan-da-ri ji na ya-mu-no-tri ma jat-ri-yon kha-tir khan ar pa-ni ku in-ta-jam ka-ri",
        "भंडारी जी न=भंडारी जी ने | यमुनोत्री मा=यमुनोत्री में | खाण अर पाणी कु इंतजाम करि=भोजन और पानी की व्यवस्था की",
        [
            {"surface": "भंडारी", "type": "person", "copied_verbatim": True},
            {"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "बद्रीनाथ धाम के मुख्य पुजारी ने प्रातःकाल वैदिक मंत्रोच्चार के साथ भगवान की आरती की।",
        "बद्रीनाथ का पुजारी न सबेरै मंतर दगड़ि भगवान कि आरती करि।",
        "badrīnāth kā pujārī na saberai maṃtar dagaṛi bhagavān ki āratī kari.",
        "bad-ri-nath ka pu-ja-ri na sa-be-rai man-tar da-gdi bhag-wan ki ar-ti ka-ri",
        "बद्रीनाथ का पुजारी न=बद्रीनाथ के पुजारी ने | भगवान कि आरती करि=भगवान की आरती की",
        [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "गंगोत्री की ऊंची बर्फीली चोटियों से बहने वाली ठंडी हवाएं श्रद्धालुओं को नई ऊर्जा देती हैं।",
        "गंगोत्री कि चोटि बटि औणि सिरी बयाळ जात्रियों तैं नयि ऊर्जा दिन्दी।",
        "gaṃgotrī ki choṭi baṭi auṇi sirī bayāḷ jātriyoṃ taiṃ nayi ūrjā dindī.",
        "gan-go-tri ki cho-ti ba-ti au-ni si-ri ba-yal jat-ri-yon tain na-yi ur-ja din-di",
        "गंगोत्री कि चोटि बटि=गंगोत्री की चोटी से | सिरी बयाळ=ठंडी हवा | ऊर्जा दिन्दी=ऊर्जा देती है",
        [{"surface": "गंगोत्री", "type": "place", "copied_verbatim": True}]
    ),
    (
        "अलकनंदा के किनारे शाम के समय जलते हुए दीयों का दृश्य अत्यंत मनमोहक प्रतीत होता है।",
        "अलकनंदा का कनि संज्या बळदा दिया भौत सुघर दिखिन्दा छन।",
        "alakanandā kā kani saṃjyā baḷadā diyā bhaut sughar dikhindā chhan.",
        "al-ak-nan-da ka ka-ni san-jya bal-da di-ya bhaut su-ghar di-khin-da chhan",
        "अलकनंदा का कनि=अलकनंदा किनारे | दिया सुघर दिखिन्दा=दीपक सुंदर दिखते हैं",
        [{"surface": "अलकनंदा", "type": "place", "copied_verbatim": True}]
    ),
    (
        "गाँव की सास अपनी बहू के साथ मिलकर पारंपरिक उत्सव के लिए नए पकवान तैयार करती है।",
        "गौं कि सस्या ब्वारी दगड़ि त्यौहार खातिर नया पकवान बणौन्दि।",
        "gauṃ ki sasyā bvārī dagaṛi tyauhār khātir nayā pakavān baṇaundi.",
        "gaun ki sas-ya bwa-ri da-gdi tyau-har kha-tir na-ya pak-wan ba-naun-di",
        "सस्या ब्वारी दगड़ि=सास बहू के साथ | पकवान बणौन्दि=पकवान बनाती है",
        []
    ),
    (
        "शहर में अध्ययन करने वाला बेटा छुट्टियों में अपने गाँव आकर माता-पिता की सेवा करता है।",
        "शहर मा पढ़ण वाळो बेटु छुट्टी मा गौं ऐक मा-बुबा कि सेवा करन्दु।",
        "shahar mā paṛhaṇ vāḷo beṭu chuṭṭī mā gauṃ aik mā-bubā ki sevā karandu.",
        "sha-har ma padh-an wa-lo be-tu chut-ti ma gaun aik ma bu-ba ki se-wa ka-ran-du",
        "पढ़ण वाळो बेटु=पढ़ने वाला बेटा | मा-बुबा कि सेवा करन्दु=माता-पिता की सेवा करता है",
        []
    ),
    (
        "जंगल से सूखी लकड़ी चुनते समय महिलाओं को जंगली जानवरों के खतरे का आभास रहता है।",
        "बण मा सुक्कि लकड़ी चुनदा महिलाओं तैं जंगली जानवरूं कु डर रौन्दु।",
        "baṇ mā sukkī lakaṛī chunadā mahilāoṃ taiṃ jaṃgalī jānavarūṃ ku ḍar raundu.",
        "ban ma suk-ki lak-di chun-da ma-hi-la-on tain jan-ga-li jan-wa-run ku dar raun-du",
        "बण मा लकड़ी चुनदा=जंगल में लकड़ी चुनते समय | डर रौन्दु=डर रहता है",
        []
    ),
    (
        "पहाड़ी समाज के बुजुर्ग लोग पुरानी परंपराओं और लोककथाओं को नई पीढ़ी को भली-भांति समझाते हैं।",
        "डांडा का बुजुर्गा पुरानि परंपरा नौनों तैं भलि समझौन्दा छन।",
        "ḍāṃḍā kā bujurgā purāni paraṃparā naunoṃ taiṃ bhali samajhaundā chhan.",
        "dan-da ka bu-jur-ga pu-ra-ni pa-ram-pa-ra nau-non tain bha-li sa-maj-haun-da chhan",
        "बुजुर्गा परंपरा समझौन्दा=बुजुर्ग परंपरा समझाते हैं",
        []
    ),

    # 61-70: Final set for C2
    (
        "कानपुर में चमड़े का काम करने वाले कारीगर अपने पैतृक गाँव में नई कार्यशाला खोलना चाहते हैं।",
        "कानपुर मा काम करण वाळा कारीगर अपणा गौं मा नयि दुकान खोलण चहन्दा।",
        "kānapur mā kām karaṇ vāḷā kārīgar apaṇā gauṃ mā nayi dukān kholaṇ chahandā.",
        "kan-pur ma kam ka-ran wa-la ka-ri-gar ap-na gaun ma na-yi du-kan kho-lan cha-han-da",
        "कानपुर मा कारीगर=कानपुर में कारीगर | दुकान खोलण चहन्दा=दुकान खोलना चाहते हैं",
        [{"surface": "कानपुर", "type": "place", "copied_verbatim": True}]
    ),
    (
        "चंडीगढ़ में पढ़ रहे विद्यार्थी गर्मियों की छुट्टियों में पहाड़ों की ठंडी जलवायु में समय बिताते हैं।",
        "चंडीगढ़ मा पढ़न्या नौना गर्मी कि छुट्टी मा डांडा कि हवा मा रौन्दा।",
        "chaṃḍīgaṛh mā paṛhanyā naunā garmī ki chuṭṭī mā ḍāṃḍā ki havā mā raundā.",
        "chan-di-garh ma padh-nya nau-na gar-mi ki chut-ti ma dan-da ki ha-wa ma raun-da",
        "चंडीगढ़ मा पढ़न्या नौना=चंडीगढ़ में पढ़ने वाले छात्र | डांडा कि हवा मा रौन्दा=पहाड़ों की हवा में रहते हैं",
        [{"surface": "चंडीगढ़", "type": "place", "copied_verbatim": True}]
    ),
    (
        "भंडारी जी ने गंगोत्री धाम में धर्मशाला के निर्माण के लिए अपनी भूमि दान की।",
        "भंडारी जी न गंगोत्री मा धर्मशाला खातिर अपणि जमीन दान करि।",
        "bhaṃḍārī jī na gaṃgotrī mā dharamashālā khātir apaṇi jamīn dān kari.",
        "bhan-da-ri ji na gan-go-tri ma dhar-ma-sha-la kha-tir ap-ni ja-min dan ka-ri",
        "भंडारी जी न=भंडारी जी ने | गंगोत्री मा=गंगोत्री में | जमीन दान करि=भूमि दान की",
        [
            {"surface": "भंडारी", "type": "person", "copied_verbatim": True},
            {"surface": "गंगोत्री", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "बद्रीनाथ के रास्ते में यात्रियों ने स्थानीय लोक वाद्य यंत्रों की मधुर ध्वनि सुनी।",
        "बद्रीनाथ का बाटा मा जात्रियों न बाजा कि मीठि धुन सुणि।",
        "badrīnāth kā bāṭā mā jātriyoṃ na bājā ki mīṭhi dhun suṇi.",
        "bad-ri-nath ka ba-ta ma jat-ri-yon na ba-ja ki mi-thi dhun su-ni",
        "बद्रीनाथ का बाटा मा=बद्रीनाथ के रास्ते में | बाजा कि धुन सुणि=वाद्य यंत्रों की धुन सुनी",
        [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "यमुनोत्री के तप्त कुंड में श्रद्धालु चावल की पोटली डालकर प्रसाद के रूप में पकाते हैं।",
        "यमुनोत्री का ताता कुंड मा सरधालु चावल पखौन्दा छन।",
        "yamunotrī kā tātā kuṃḍ mā saradhālu chāval pakhaundā chhan.",
        "ya-mu-no-tri ka ta-ta kund ma sar-dha-lu cha-wal pak-haun-da chhan",
        "यमुनोत्री का कुंड मा=यमुनोत्री के कुंड में | चावल पखौन्दा=चावल पकाते हैं",
        [{"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}]
    ),
    (
        "अलकनंदा और मंदाकिनी का संगम रुद्रप्रयाग के पावन स्थल पर बहुत भव्य दिखाई देता है।",
        "अलकनंदा अर मंदाकिनी कु संगम रुद्रप्रयाग मा भौत सुघर दिखिन्दु च।",
        "alakanandā ar maṃdākinī ku saṃgam rudraprayāg mā bhaut sughar dikhindu ch.",
        "al-ak-nan-da ar man-da-ki-ni ku san-gam rud-ra-pra-yag ma bhaut su-ghar di-khin-du ch",
        "अलकनंदा अर मंदाकिनी=अलकनंदा और मंदाकिनी | रुद्रप्रयाग मा दिखिन्दु=रुद्रप्रयाग में दिखता है",
        [
            {"surface": "अलकनंदा", "type": "place", "copied_verbatim": True},
            {"surface": "रुद्रप्रयाग", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "गाँव की सास अपनी बहू के साथ सुबह गाय का दूध दुहकर चाय बनाती है।",
        "गौं कि सस्या ब्वारी दगड़ि सबेर गौ दुहिक चाय बणौन्दि।",
        "gauṃ ki sasyā bvārī dagaṛi saber gau duhik chāy baṇaundi.",
        "gaun ki sas-ya bwa-ri da-gdi sa-ber gau du-hik chay ba-naun-di",
        "सस्या ब्वारी दगड़ि=सास बहू के साथ | गौ दुहिक=गाय दुहकर | चाय बणौन्दि=चाय बनाती है",
        []
    ),
    (
        "शहर से गाँव लौटा बेटा अपने पैतृक बगीचे में सेब के नए पौधे लगाता है।",
        "शहर बटि बौड़्युँ बेटु अपणा बगीचा मा सेब का नया रुख लगौन्दु।",
        "shahar baṭi bauṛyu~ beṭu apaṇā bagīchā mā seb kā nayā rukh lagaundu.",
        "sha-har ba-ti bau-dyun be-tu ap-na ba-gi-cha ma seb ka na-ya rukh la-gaun-du",
        "बौड़्युँ बेटु=लौटा बेटा | बगीचा मा=बगीचे में | नया रुख लगौन्दु=नए पेड़ लगाता है",
        []
    ),
    (
        "महिलाएं घने जंगल से सूखी घास और पत्तियां इकट्ठा करके अपनी छाणि में लाती हैं।",
        "महिला बण बटि सुक्कि घास लैक अपणि छाणि मा ल्योन्दिन।",
        "mahilā baṇ baṭi sukkī ghās laik apaṇi chāṇi mā lyondin.",
        "ma-hi-la ban ba-ti suk-ki ghas laik ap-ni cha-ni ma lyon-din",
        "महिला बण बटि=महिलाएं जंगल से | घास लैक=घास लेकर | छाणि मा ल्योन्दिन=छाणि में लाती हैं",
        []
    ),
    (
        "अनुभवी बुजुर्ग नई पीढ़ी के युवाओं के चेहरों को देखकर उनके मन की बात पहचान लेते हैं।",
        "बुजुर्गा नौनों का मुख तैं देखिक उनुकि बात पछाणि लेन्दा।",
        "bujurgā naunoṃ kā mukh taiṃ dekhik unuki bāt pachhāṇi lendā.",
        "bu-jur-ga nau-non ka mukh tain de-khik u-nu-ki bat pa-chha-ni len-da",
        "बुजुर्गा मुख देखिक=बुजुर्ग चेहरा देखकर | बात पछाणि लेन्दा=बात पहचान लेते हैं",
        []
    )
]
print("Loaded DATA_C2:", len(DATA_C2))
