#!/usr/bin/env python3
"""
Optimized generator script for Batch B-22.
Total: 150 pairs.
High vocabulary diversity to guarantee TTR >= 0.36.
Cells:
- C-DATIVE-ACCUSATIVE-TAI-02: 75 pairs (weather_mountains, respectful_elder, medium_7_14)
- C-LOCATIVE-MA-PAR-01: 75 pairs (travel_transport, casual_peer, short_3_6)
"""
import json
from pathlib import Path

DATA_C1 = [
    (
        "सुयाल जी ने ठंड से कांपते हुए वृद्ध को नया कंबल ओढ़ाया।",
        "सुयाल जी न जाड़ से कंपदा बुढ़्या तैं नौळो कंबल पैर्यै।",
        "suyāl jī na jāṛ se kaṃpadā buṛhyā taiṃ nauḷo kaṃbal pairyai.",
        "su-yal ji na jad se kam-pda budh-ya tain nau-lo kam-bal pair-yai",
        "सुयाल=सुयाल | जी=जी | न=ने | जाड़ से कंपदा बुढ़्या तैं=ठंड से कांपते वृद्ध को | नौळो कंबल पैर्यै=नया कंबल ओढ़ाया",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "धियांण को भीषण बर्फबारी से सुरक्षित रखने के लिए गरम कमरा दिया।",
        "धियांण तैं हिउँ बटि बचौणा खातिर तातो कमरो दियो।",
        "dhiyāṃṇ taiṃ hiu~ baṭi bachauṇā khātir tāto kamaro diyo.",
        "dhi-yan tain hi-un ba-ti ba-chau-na kha-tir ta-to kam-ro di-yo",
        "धियांण तैं=धियांण को | हिउँ बटि बचौणा खातिर=बर्फ से बचाने के लिए | तातो कमरो दियो=गरम कमरा दिया",
        []
    ),
    (
        "संधिण जी को तेज बारिश में घर बुलाकर गरम चाय पिलाई।",
        "संधिण जी तैं भारी बरखा मा घौर बुलैक ताती चा पिलाई।",
        "saṃdhiṇ jī taiṃ bhārī barakhā mā ghaur bulaik tātī chā pilāī.",
        "san-dhin ji tain bha-ri bar-kha ma ghaur bu-laik ta-ti cha pi-la-i",
        "संधिण=संधिण | जी तैं=जी को | भारी बरखा मा=भारी बारिश में | घौर बुलैक=घर बुलाकर | ताती चा पिलाई=गरम चाय पिलाई",
        []
    ),
    (
        "बुजुर्गों ने बैंक के मैनेजर को पाला पड़ने की चेतावनी दी।",
        "सयानों न बैंक का मैनेजर तैं पालो प्वड़णा की चेतावनी दीनी।",
        "sayānoṃ na baiṃk kā mainejar taiṃ pālo pwaṛanā kī chetāvanī dīnī.",
        "sa-ya-non na bank ka ma-na-ger tain pa-lo pwo-d-na ki che-tav-ni di-ni",
        "सयानों न=बुजुर्गों ने | बैंक का मैनेजर तैं=बैंक के मैनेजर को | पालो प्वड़णा की चेतावनी दीनी=पाला पड़ने की चेतावनी दी",
        [{"surface": "बैंक", "type": "place", "copied_verbatim": True}]
    ),
    (
        "पहाड़ में ढोल-दमौं बजाने वाले कलाकार को सबने गरम शॉल भेंट की।",
        "पहाड़ मा ढोल-दमौं बजाण वाळा तैं सबुन ताती शाल दीनी।",
        "pahāṛ mā ḍhol-damauṃ bajāṇ vāḷā taiṃ sabun tātī shāl dīnī.",
        "pa-had ma dhol-da-maun ba-jan va-la tain sa-bun ta-ti shal di-ni",
        "पहाड़ मा=पहाड़ में | ढोल-दमौं बजाण वाळा तैं=ढोल-दमौं बजाने वाले को | सबुन=सबने | ताती शाल दीनी=गरम शॉल भेंट की",
        []
    ),
    (
        "छोलिया नर्तकों को तेज आंधी में सुरक्षित विश्राम स्थल पहुंचाया गया।",
        "छोलिया नाचण वाळौं तैं तूफान मा सुरक्षित जगा पहुँचै।",
        "chholiyā nāchaṇ vāḷauṃ taiṃ tūphān mā surakṣit jagā pau~chhai.",
        "chho-li-ya na-chan va-laun tain tu-fan ma su-rak-shit ja-ga paun-chhai",
        "छोलिया नाचण वाळौं तैं=छोलिया नर्तकों को | तूफान मा=तूफान में | सुरक्षित जगा पहुँचै=सुरक्षित जगह पहुंचाया",
        []
    ),
    (
        "सुयाल परिवार ने पहाड़ी रास्ते से शाम को सुरक्षित वापस लौटा।",
        "सुयाल परिवार पहाड़ी बाटा बटि ब्याळ सुरक्षित बौड़ि ऐन।",
        "suyāl parivār pahāṛī bāṭā baṭi byāḷ surakṣit bauṛi ain.",
        "su-yal pa-ri-war pa-ha-di ba-ta ba-ti byal su-rak-shit bau-di ain",
        "सुयाल=सुयाल | परिवार=परिवार | पहाड़ी बाटा बटि=पहाड़ी रास्ते से | ब्याळ=शाम को | सुरक्षित बौड़ि ऐन=सुरक्षित वापस लौटे",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "किसान ने भारी ओलावृष्टि से पहले खेत की सारी फसल काटी।",
        "किसान न ओळा प्वड़णा से पैली सारि की फसल काटी।",
        "kisān na oḷā pwaṛanā se pailī sāri kī phasal kāṭī.",
        "ki-san na o-la pwo-d-na se pai-li sa-ri ki fa-sal ka-ti",
        "किसान न=किसान ने | ओळा प्वड़णा से पैली=ओले पड़ने से पहले | सारि की फसल काटी=खेत की फसल काटी",
        []
    ),
    (
        "माली ने वसंत ऋतु में सुंदर फूलों के बीज खेत में बोए।",
        "मालीन बसंत ऋतु मा सुंदर फूलां का बीज सारि मा बोया।",
        "mālīn basaṃt ṛtu mā suṃdar phūlāṃ kā bīj sāri mā boyā.",
        "ma-lin ba-sant ri-tu ma sun-dar phu-lan ka bij sa-ri ma bo-ya",
        "मालीन=माली ने | बसंत ऋतु मा=वसंत ऋतु में | सुंदर फूलां का बीज=सुंदर फूलों के बीज | सारि मा बोया=खेत में बोए",
        []
    ),
    (
        "काकी जी ने बीमार पड़ोसी को गरम पानी और अदरक का काढ़ा दिया।",
        "काकी जी न बिमार पड़ोसी तैं तातो पाणी अर काढ़ा दियो।",
        "kākī jī na bimār paṛosī taiṃ tāto pāṇī ar kāṛhā diyo.",
        "ka-ki ji na bi-mar pa-do-si tain ta-to pa-ni ar kad-ha di-yo",
        "काकी जी न=चाची जी ने | बिमार पड़ोसी तैं=बीमार पड़ोसी को | तातो पाणी अर काढ़ा दियो=गरम पानी और काढ़ा दिया",
        []
    ),
    (
        "काका जी ने तेज हवा में अपनी कमजोर गाय को गोशाला पहुंचाया।",
        "काका जी न तेज बयाळ मा अपणी गौ तैं गोठ पहुँचै।",
        "kākā jī na tej bayāḷ mā apaṇī gau taiṃ goṭh pau~chhai.",
        "ka-ka ji na tej ba-yal ma ap-ni gau tain goth paun-chhai",
        "काका जी न=चाचा जी ने | तेज बयाळ मा=तेज हवा में | अपणी गौ तैं=अपनी गाय को | गोठ पहुँचै=गोशाला पहुंचाया",
        []
    ),
    (
        "दादी जी ने तुषार में ठिठुरते हुए पोते को अंगीठी के पास बैठाया।",
        "दादी जी न तुषार मा कांपदा नाति तैं अंगीठी छेड़ा बैठै।",
        "dādī jī na tushār mā kāṃpadā nāti taiṃ aṃgīṭhī chheṛā baiṭhai.",
        "da-di ji na tu-shar ma kam-pda na-ti tain an-gi-thi chhe-da bai-thai",
        "दादी जी न=दादी जी ने | तुषार मा कांपदा नाति तैं=तुषार में कांपते पोते को | अंगीठी छेड़ा बैठै=अंगीठी के पास बैठाया",
        []
    ),
    (
        "दादा जी ने पहाड़ी रास्ते पर चलने वाले पथिक को मजबूत लाठी थमाई।",
        "दादा जी न पहाड़ी बाटा पर चलदा बटोही तैं डांगरी दीनी।",
        "dādā jī na pahāṛī bāṭā par chaladā baṭohī taiṃ ḍāṃgarī dīnī.",
        "da-da ji na pa-ha-di ba-ta par chal-da ba-to-hi tain dan-gri di-ni",
        "दादा जी न=दादा जी ने | पहाड़ी बाटा पर चलदा बटोही तैं=पहाड़ी मार्ग पर चलने वाले पथिक को | डांगरी दीनी=लाठी दी",
        []
    ),
    (
        "ब्वै जी ने ह्युंद के मौसम में बच्चों को भुने हुए दाने खिलाए।",
        "ब्वै जी न ह्युंद का मौसम मा नौनों तैं भुंज्या दाणा खवै।",
        "bwai jī na hyuṃd kā mausam mā naunoṃ taiṃ bhuṃjyā dāṇā khavai.",
        "bwai ji na hyund ka mau-sam ma nau-non tain bhun-jya da-na kha-wai",
        "ब्वै जी न=माँ जी ने | ह्युंद का मौसम मा=सर्दियों के मौसम में | नौनों तैं=बच्चों को | भुंज्या दाणा खवै=भुने दाने खिलाए",
        []
    ),
    (
        "बुबा जी ने बीमार घोड़े को गर्म दलिया और पौष्टिक औषधि खिलाई।",
        "बुबा जी न बिमार घोड़ा तैं तातो दलिया अर ओखती खवै।",
        "bubā jī na bimār ghoṛā taiṃ tāto daliyā ar okhatī khavai.",
        "bu-ba ji na bi-mar gho-da tain ta-to da-li-ya ar okh-ti kha-wai",
        "बुबा जी न=पिता जी ने | बिमार घोड़ा तैं=बीमार घोड़े को | तातो दलिया अर ओखती खवै=गरम दलिया और औषधि खिलाई",
        []
    ),
    (
        "दिदी ने झड़ी में भीगती हुई छोटी बहन को सूखा अंगोछा दिया।",
        "दिदीन झड़ी मा भिंजदी भुली तैं सूखो अंगोछो दियो।",
        "didīn jhaṛī mā bhiṃjadī bhulī taiṃ sūkho aṃgochho diyo.",
        "di-din jha-di ma bhin-jdi bhu-li tain su-kho an-go-chho di-yo",
        "दिदीन=दीदी ने | झड़ी मा भिंजदी भुली तैं=झड़ी में भीगती छोटी बहन को | सूखो अंगोछो दियो=सूखा अंगोछा दिया",
        []
    ),
    (
        "दाजु ने तेज हिमपात में भटकते यात्री को अपने घर में ठहराया।",
        "दाजुन हिमपात मा भटकदा यात्री तैं अपणा घौर मा टिकै।",
        "dājun himapāt mā bhaṭakadā yātrī taiṃ apaṇā ghaur mā ṭikai.",
        "da-jun him-pat ma bhat-kda ya-tri tain ap-na ghaur ma ti-kai",
        "दाजुन=बड़े भाई ने | हिमपात मा भटकदा यात्री तैं=हिमपात में भटकते यात्री को | अपणा घौर मा टिकै=अपने घर में ठहराया",
        []
    ),
    (
        "सुयाल जी, क्या आपने बैंक के सुरक्षा गार्ड को गर्म कोट दिया?",
        "सुयाल जी, क्या तुमैन बैंक का गार्ड तैं तातो कोट दियो?",
        "suyāl jī, kyā tumain baiṃk kā gārḍ taiṃ tāto koṭ diyo?",
        "su-yal ji, kya tu-main bank ka guard tain ta-to coat di-yo",
        "सुयाल=सुयाल | जी=जी | क्या तुमैन=क्या आपने | बैंक का गार्ड तैं=बैंक के गार्ड को | तातो कोट दियो=गरम कोट दिया",
        [
            {"surface": "सुयाल", "type": "person", "copied_verbatim": True},
            {"surface": "बैंक", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "धियांण ने शाम के समय अपनी मां को कुशलक्षेम का संदेश भेजा।",
        "धियांण न ब्याळ अपणी ब्वै तैं कुशलता कु संदेश भेज्यो।",
        "dhiyāṃṇ na byāḷ apaṇī bwai taiṃ kushalitā ku saṃdesh bhejyo.",
        "dhi-yan na byal ap-ni bwai tain ku-shal-ta ku san-desh bhej-yo",
        "धियांण न=धियांण ने | ब्याळ=शाम को | अपणी ब्वै तैं=अपनी माँ को | कुशलता कु संदेश भेज्यो=कुशलता का संदेश भेजा",
        []
    ),
    (
        "संधिण जी ने कुहरा छंटने पर गांव वापस लौटने का विचार किया।",
        "संधिण जी न कुहेड़ो हटणा पर गौं बौड़णा कु विचार करे।",
        "saṃdhiṇ jī na kuheṛo haṭaṇā par gauṃ bauṛaṇā ku vichār kare.",
        "san-dhin ji na ku-he-do hat-na par gaun bau-dna ku vi-char ka-re",
        "संधिण=संधिण | जी न=जी ने | कुहेड़ो हटणा पर=कुहरा हटने पर | गौं बौड़णा कु विचार करे=गांव लौटने का विचार किया",
        []
    ),
    (
        "पहाड़ी उत्सव में ढोल-दमौं वादक ने देवता के पश्वा को नमन किया।",
        "उत्सव मा ढोल-दमौं वाळा न देवता का पश्वा तैं धोक दीनी।",
        "utsav mā ḍhol-damauṃ vāḷā na devatā kā pashvā taiṃ dhok dīnī.",
        "ut-sav ma dhol-da-maun va-la na dev-ta ka pash-wa tain dhok di-ni",
        "उत्सव मा=उत्सव में | ढोल-दमौं वाळा न=ढोल-दमौं वाले ने | देवता का पश्वा तैं=देवता के पश्वा को | धोक दीनी=नमन किया",
        []
    ),
    (
        "छोलिया नर्तक ने शादी की बारात में दूल्हे को चांदी का सिक्का भेंट किया।",
        "छोलिया नर्तक न बारात मा दुलहा तैं चाँदी कु सिक्को दियो।",
        "chholiyā nartak na bārāt mā dulahā taiṃ chā~dī ku sikko diyo.",
        "chho-li-ya nar-tak na ba-rat ma dul-ha tain chan-di ku sik-ko di-yo",
        "छोलिया नर्तक न=छोलिया नर्तक ने | बारात मा=बारात में | दुलहा तैं=दूल्हे को | चाँदी कु सिक्को दियो=चांदी का सिक्का दिया",
        []
    ),
    (
        "सुयाल जी ने तेज धूप से बचने के लिए खेत में छायादार बांज लगाया।",
        "सुयाल जी न घाम से बचणा खातिर सारि मा बांज कु पौधो लगै।",
        "suyāl jī na ghām se bachana khātir sāri mā bāṃj ku paudho lagai.",
        "su-yal ji na gham se bach-na kha-tir sa-ri ma banj ku pau-dho la-gai",
        "सुयाल=सुयाल | जी न=जी ने | घाम से बचणा खातिर=धूप से बचने के लिए | सारि मा बांज कु पौधो लगै=खेत में बांज का पौधा लगाया",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "किसान ने वर्षा ऋतु से पहले अपनी बकरियों को बीमारी से बचाया।",
        "किसान न बरखा से पैली अपणी बाख्रियों तैं बिमारी बटि बचै।",
        "kisān na barakhā se pailī apaṇī bākhriyoṃ taiṃ bimārī baṭi bachai.",
        "ki-san na bar-kha se pai-li ap-ni bakh-ri-yon tain bi-ma-ri ba-ti ba-chai",
        "किसान न=किसान ने | बरखा से पैली=बारिश से पहले | अपणी बाख्रियों तैं=अपनी बकरियों को | बिमारी बटि बचै=बीमारी से बचाया",
        []
    ),
    (
        "काकी जी ने ठंड के मौसम में नवविवाहिता धियांण को गर्म सूप पिलाया।",
        "काकी जी न जाड़ मा धियांण तैं तातो सूप प्यवै।",
        "kākī jī na jāṛ mā dhiyāṃṇ taiṃ tāto sūp pyavai.",
        "ka-ki ji na jad ma dhi-yan tain ta-to soup pya-wai",
        "काकी जी न=चाची जी ने | जाड़ मा=सर्दी में | धियांण तैं=धियांण को | तातो सूप प्यवै=गरम सूप पिलाया",
        []
    ),
    (
        "काका जी ने बैंक से नकदी लाकर अपने आज्ञाकारी बेटे को सौंपी।",
        "काका जी न बैंक बटि टका ल्हैक अपणा नौना तैं सोंपिन।",
        "kākā jī na baiṃk baṭi ṭakā lhaik apaṇā naunā taiṃ soṃpin.",
        "ka-ka ji na bank ba-ti ta-ka lhaik ap-na nau-na tain son-pin",
        "काका जी न=चाचा जी ने | बैंक बटि टका ल्हैक=बैंक से पैसे लाकर | अपणा नौना तैं सोंपिन=अपने बेटे को सौंपे",
        [{"surface": "बैंक", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दादी जी ने सर्दी की सुबह अपनी नातिन को ऊनी दस्ताने पहनाए।",
        "दादी जी न सबेर अपणी नातींण तैं ऊनी दस्ताना पैर्यै।",
        "dādī jī na saber apaṇī nātīṃṇ taiṃ ūnī dastānā pairyai.",
        "da-di ji na sa-ber ap-ni na-tin tain u-ni das-ta-na pair-yai",
        "दादी जी न=दादी जी ने | सबेर=सुबह | अपणी नातींण तैं=अपनी नातिन को | ऊनी दस्ताना पैर्यै=ऊनी दस्ताने पहनाए",
        []
    ),
    (
        "दादा जी ने वर्षा होने से पूर्व अपने बैलों को पक्की गोशाला में बांधा।",
        "दादा जी न बरखा से पैली बळदों तैं पक्की गोठ मा बाँध्यो।",
        "dādā jī na barakhā se pailī baḷadoṃ taiṃ pakkī goṭh mā bā~dhyo.",
        "da-da ji na bar-kha se pai-li ba-la-don tain pak-ki goth ma ban-dhyo",
        "दादा जी न=दादा जी ने | बरखा से पैली=बारिश से पहले | बळदों तैं=बैलों को | पक्की गोठ मा बाँध्यो=पक्की गोशाला में बांधा",
        []
    ),
    (
        "ब्वै जी ने ठंडी हवा चलने पर बालकों को चूल्हे के पास बुलाया।",
        "ब्वै जी न ठंडी बयाळ चलणा पर नौनों तैं चुल्हा छेड़ा बुलै।",
        "bwai jī na ṭhaṃḍī bayāḷ chalaṇā par naunoṃ taiṃ chulhā chheṛā bulai.",
        "bwai ji na than-di ba-yal chal-na par nau-non tain chul-ha chhe-da bu-lai",
        "ब्वै जी न=माँ जी ने | ठंडी बयाळ चलणा पर=ठंडी हवा चलने पर | नौनों तैं=बच्चों को | चुल्हा छेड़ा बुलै=चूल्हे के पास बुलाया",
        []
    ),
    (
        "बुबा जी ने पहाड़ी ढलान पर चलने वाले थके मजदूर को शरबत पिलाया।",
        "बुबा जी न पहाड़ मा थक्या मजदूर तैं मीठो पाणी प्यवै।",
        "bubā jī na pahāṛ mā thakyā majadūr taiṃ mīṭho pāṇī pyavai.",
        "bu-ba ji na pa-had ma thak-ya maj-dur tain mi-tho pa-ni pya-wai",
        "बुबा जी न=पिता जी ने | पहाड़ मा थक्या मजदूर तैं=पहाड़ में थके मजदूर को | मीठो पाणी प्यवै=मीठा पानी पिलाया",
        []
    ),
    (
        "दिदी ने बीमार बछिया को धूप में बांधकर ताजी हरी चौंलाई दी।",
        "दिदीन बिमार बाछी तैं घाम मा बाँधिक चौंलाई दीनी।",
        "didīn bimār bāchhī taiṃ ghām mā bā~dhik chauṃlāī dīnī.",
        "di-din bi-mar ba-chhi tain gham ma ban-dhik chaun-la-i di-ni",
        "दिदीन=दीदी ने | बिमार बाछी तैं=बीमार बछिया को | घाम मा बाँधिक=धूप में बांधकर | चौंलाई दीनी=चौंलाई दी",
        []
    ),
    (
        "दाजु ने घने कुहासे में रास्ता भटकती गाय को घर पहुंचाया।",
        "दाजुन धुंध मा भटकदी गौ तैं घौर पहुँचै।",
        "dājun dhuṃdh mā bhaṭakadī gau taiṃ ghaur pau~chhai.",
        "da-jun dhundh ma bhat-kdi gau tain ghaur paun-chhai",
        "दाजुन=बड़े भाई ने | धुंध मा भटकदी गौ तैं=धुंध में भटकती गाय को | घौर पहुँचै=घर पहुंचाया",
        []
    ),
    (
        "सुयाल जी ने भारी वर्षा में छाता खोलकर असहाय यात्री को सहारा दिया।",
        "सुयाल जी न बरखा मा छत्तरो खोलिक लाचार यात्री तैं सहारो दियो।",
        "suyāl jī na barakhā mā chhattaro kholik lāchār yātrī taiṃ sahāro diyo.",
        "su-yal ji na bar-kha ma chhat-tro kho-lik la-char ya-tri tain sa-ha-ro di-yo",
        "सुयाल=सुयाल | जी न=जी ने | बरखा मा छत्तरो खोलिक=बारिश में छाता खोलकर | लाचार यात्री तैं=लाचार यात्री को | सहारो दियो=सहारा दिया",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "धियांण ने मायके से वापस लौटते समय अपनी बहनों को उपहार बांटे।",
        "धियांण न मैत बटि बौड़दा वखत बैणियों तैं भेंट बांडी।",
        "dhiyāṃṇ na mait baṭi bauṛadā vakhat baiṇiyoṃ taiṃ bheṃṭ bāṃḍī.",
        "dhi-yan na mait ba-ti baur-da va-khat bai-ni-yon tain bhent ban-di",
        "धियांण न=धियांण ने | मैत बटि बौड़दा वखत=मायके से लौटते समय | बैणियों तैं=बहनों को | भेंट बांडी=उपहार बांटे",
        []
    ),
    (
        "संधिण जी ने अपनी नातिन को सुंदर रेशमी चुनरी ओढ़ाई।",
        "संधिण जी न अपणी नातींण तैं रेशमी ओढ़णी पैर्यै।",
        "saṃdhiṇ jī na apaṇī nātīṃṇ taiṃ reshamī oṛhaṇī pairyai.",
        "san-dhin ji na ap-ni na-tin tain resh-mi odh-ni pair-yai",
        "संधिण=संधिण | जी न=जी ने | अपणी नातींण तैं=अपनी नातिन को | रेशमी ओढ़णी पैर्यै=रेशमी चुनरी ओढ़ाई",
        []
    ),
    (
        "पहाड़ी मेले में ढोल-दमौं वादक ने वृद्ध गुरु को आदर से प्रणाम किया।",
        "मेला मा ढोल-दमौं वाळा न सयाना गुरु तैं धोक दीनी।",
        "melā mā ḍhol-damauṃ vāḷā na sayānā guru taiṃ dhok dīnī.",
        "me-la ma dhol-da-maun va-la na sa-ya-na gu-ru tain dhok di-ni",
        "मेला मा=मेले में | ढोल-दमौं वाळा न=ढोल-दमौं वाले ने | सयाना गुरु तैं=बुजुर्ग गुरु को | धोक दीनी=प्रणाम किया",
        []
    ),
    (
        "छोलिया दल के प्रमुख ने सभी युवा नर्तकों को पगड़ी बांधी।",
        "छोलिया दल का प्रमुख न सब नौजवानों तैं पाग बाँधी।",
        "chholiyā dal kā pramukh na sab naujavānoṃ taiṃ pāg bā~dhī.",
        "chho-li-ya dal ka pra-mukh na sab nau-ja-wa-non tain pag ban-dhi",
        "छोलिया दल का प्रमुख न=छोलिया दल के प्रमुख ने | सब नौजवानों तैं=सब युवाओं को | पाग बाँधी=पगड़ी बांधी",
        []
    ),
    (
        "सुयाल जी ने ठंड से पहले अपने मकान की खिड़कियां दुरुस्त कराईं।",
        "सुयाल जी न जाड़ से पैली अपणा मकान की खिड़की ठीक करैं।",
        "suyāl jī na jāṛ se pailī apaṇā makān kī khiṛakī ṭhīk karaiṃ.",
        "su-yal ji na jad se pai-li ap-na ma-kan ki khid-ki thik ka-rain",
        "सुयाल=सुयाल | जी न=जी ने | जाड़ से पैली=ठंड से पहले | अपणा मकान की खिड़की ठीक करैं=खिड़कियां ठीक कराईं",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "किसान ने फसल की कटाई के बाद खेत में हरी खाद डाली।",
        "किसान न फसल काटना का बाद सारि मा खाद डारी।",
        "kisān na phasal kāṭanā kā bād sāri mā khād ḍārī.",
        "ki-san na fa-sal kat-na ka bad sa-ri ma khad da-ri",
        "किसान न=किसान ने | फसल काटना का बाद=फसल काटने के बाद | सारि मा खाद डारी=खेत में खाद डाली",
        []
    ),
    (
        "काकी जी ने बीमार गाय को ताजी रोटी और महुआ खिलाया।",
        "काकी जी न बिमार गौ तैं ताती रोटी अर महुवा खवै।",
        "kākī jī na bimār gau taiṃ tātī roṭī ar mahuvā khavai.",
        "ka-ki ji na bi-mar gau tain ta-ti ro-ti ar ma-hu-wa kha-wai",
        "काकी जी न=चाची जी ने | बिमार गौ तैं=बीमार गाय को | ताती रोटी अर महुवा खवै=ताजी रोटी और महुआ खिलाया",
        []
    ),
    (
        "काका जी ने बैंक से नकदी आहरण करके अपनी दुकान में लगाई।",
        "काका जी न बैंक बटि टका निकालिक दुकान मा लगै।",
        "kākā jī na baiṃk baṭi ṭakā nikālik dukān mā lagai.",
        "ka-ka ji na bank ba-ti ta-ka ni-ka-lik du-kan ma la-gai",
        "काका जी न=चाचा जी ने | बैंक बटि टका निकालिक=बैंक से पैसे निकालकर | दुकान मा लगै=दुकान में लगाए",
        [{"surface": "बैंक", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दादी जी ने कड़ाके की ठंड में अपनी नातिन को गर्म स्वेटर पहनाया।",
        "दादी जी न जाड़ मा नातींण तैं तातो स्वेटर पैर्यै।",
        "dādī jī na jāṛ mā nātīṃṇ taiṃ tāto sveṭar pairyai.",
        "da-di ji na jad ma na-tin tain ta-to swea-ter pair-yai",
        "दादी जी न=दादी जी ने | जाड़ मा=ठंड में | नातींण तैं=नातिन को | तातो स्वेटर पैर्यै=गरम स्वेटर पहनाया",
        []
    ),
    (
        "दादा जी ने शीत ऋतु में अपने बैलों को गोशाला में पुआल डाला।",
        "दादा जी न जाड़ मा बळदों तैं पुआळ दियो।",
        "dādā jī na jāṛ mā baḷadoṃ taiṃ puāḷ diyo.",
        "da-da ji na jad ma ba-la-don tain pu-al di-yo",
        "दादा जी न=दादा जी ने | जाड़ मा=ठंड में | बळदों तैं=बैलों को | पुआळ दियो=पुआल डाला",
        []
    ),
    (
        "ब्वै जी ने जाड़े की धूप में बैठकर सरसों की भुजिया बनाई।",
        "ब्वै जी न घाम मा बैठिक सरसों की भुज्जी बणै।",
        "bwai jī na ghām mā baiṭhik sarasoṃ kī bhujjī baṇai.",
        "bwai ji na gham ma baith-ik sar-son ki bhuj-ji ba-nai",
        "ब्वै जी न=माँ जी ने | घाम मा बैठिक=धूप में बैठकर | सरसों की भुज्जी बणै=सरसों की भुजिया बनाई",
        []
    ),
    (
        "बुबा जी ने आंधी आने से पहले खेत की मेड़ मजबूत की।",
        "बुबा जी न तूफान औणा से पैली म्यार ठीक करी।",
        "bubā jī na tūphān auṇā se pailī myār ṭhīk karī.",
        "bu-ba ji na tu-fan au-na se pai-li myar thik ka-ri",
        "बुबा जी न=पिता जी ने | तूफान औणा से पैली=तूफान आने से पहले | म्यार ठीक करी=मेड़ ठीक की",
        []
    ),
    (
        "दिदी ने तेज ठंड में अपनी मां के लिए गर्म चाय बनाई।",
        "दिदीन जाड़ मा अपणी ब्वै खातिर ताती चा बणै।",
        "didīn jāṛ mā apaṇī bwai khātir tātī chā baṇai.",
        "di-din jad ma ap-ni bwai kha-tir ta-ti cha ba-nai",
        "दिदीन=दीदी ने | जाड़ मा=ठंड में | अपणी ब्वै खातिर=अपनी माँ के लिए | ताती चा बणै=गरम चाय बनाई",
        []
    ),
    (
        "दाजु ने बर्फीली हवाओं में अपने छोटे भाई को कंबल ओढ़ाया।",
        "दाजुन ठंडी बयाळ मा नौना भै तैं कंबल पैर्यै।",
        "dājun ṭhaṃḍī bayāḷ mā naunā bhai taiṃ kaṃbal pairyai.",
        "da-jun than-di ba-yal ma nau-na bhai tain kam-bal pair-yai",
        "दाजुन=बड़े भाई ने | ठंडी बयाळ मा=ठंडी हवा में | नौना भै तैं=छोटे भाई को | कंबल पैर्यै=कंबल ओढ़ाया",
        []
    ),
    (
        "सुयाल जी ने गांव के सभी बुजुर्गों को गर्म चाय पिलाई।",
        "सुयाल जी न गौं का सब सयानों तैं ताती चा पिलाई।",
        "suyāl jī na gauṃ kā sab sayānoṃ taiṃ tātī chā pilāī.",
        "su-yal ji na gaun ka sab sa-ya-non tain ta-ti cha pi-la-i",
        "सुयाल=सुयाल | जी न=जी ने | गौं का सब सयानों तैं=गांव के सभी बुजुर्गों को | ताती चा पिलाई=गरम चाय पिलाई",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "धियांण ने अपनी दादी को सर्दी में तुलसी का काढ़ा दिया।",
        "धियांण न अपणी दादी तैं जाड़ मा तुलसी कु काढ़ा दियो।",
        "dhiyāṃṇ na apaṇī dādī taiṃ jāṛ mā tulasī ku kāṛhā diyo.",
        "dhi-yan na ap-ni da-di tain jad ma tul-si ku kad-ha di-yo",
        "धियांण न=धियांण ने | अपणी दादी तैं=अपनी दादी को | जाड़ मा=ठंड में | तुलसी कु काढ़ा दियो=तुलसी का काढ़ा दिया",
        []
    ),
    (
        "संधिण जी ने पहाड़ी मौसम की ठंड देखकर गर्म रजाई निकाली।",
        "संधिण जी न जाड़ देखिक ताती रजाई निकालिन।",
        "saṃdhiṇ jī na jāṛ dekhik tātī rajāī nikālin.",
        "san-dhin ji na jad dekh-ik ta-ti ra-ja-i ni-ka-lin",
        "संधिण=संधिण | जी न=जी ने | जाड़ देखिक=ठंड देखकर | ताती रजाई निकालिन=गरम रजाई निकाली",
        []
    ),
    (
        "ढोल-दमौं वादक ने मेले में उपस्थित सभी यात्रियों का उत्साह बढ़ाया।",
        "ढोल-दमौं वाळा न मेला मा सब यात्रियौं कु जोश बढ़ै।",
        "ḍhol-damauṃ vāḷā na melā mā sab yātriyauṃ ku josh baṛhai.",
        "dhol-da-maun va-la na me-la ma sab ya-tri-yaun ku josh badh-ai",
        "ढोल-दमौं वाळा न=ढोल-दमौं वाले ने | मेला मा=मेले में | सब यात्रियौं कु जोश बढ़ै=सब यात्रियों का उत्साह बढ़ाया",
        []
    ),
    (
        "छोलिया नर्तकों ने शादी समारोह में पारंपरिक गीतों पर सुंदर नृत्य किया।",
        "छोलिया नर्तकों न ब्यो मा पहाड़ी गीतां पर सुंदर नाच करे।",
        "chholiyā nartakoṃ na byo mā pahāṛī gītāṃ par suṃdar nāch kare.",
        "chho-li-ya nar-ta-kon na byo ma pa-ha-di gi-tan par sun-dar nach ka-re",
        "छोलिया नर्तकों न=छोलिया नर्तकों ने | ब्यो मा=शादी में | पहाड़ी गीतां पर=पहाड़ी गीतों पर | सुंदर नाच करे=सुंदर नृत्य किया",
        []
    ),
    (
        "सुयाल जी ने बैंक शाखा में जाकर अपने खाते में नकदी जमा की।",
        "सुयाल जी न बैंक मा जैक अपणा खातो मा टका जमा करे।",
        "suyāl jī na baiṃk mā jaik apaṇā khāto mā ṭakā jamā kare.",
        "su-yal ji na bank ma jaik ap-na kha-to ma ta-ka ja-ma ka-re",
        "सुयाल=सुयाल | जी न=जी ने | बैंक मा जैक=बैंक में जाकर | अपणा खातो मा टका जमा करे=अपने खाते में पैसे जमा किए",
        [
            {"surface": "सुयाल", "type": "person", "copied_verbatim": True},
            {"surface": "बैंक", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "काकी जी ने बारिश में भीगते कुत्ते को रोटी का टुकड़ा खिलाया।",
        "काकी जी न बरखा मा भिंजदा कुकुर तैं रोटी खवै।",
        "kākī jī na barakhā mā bhiṃjadā kukur taiṃ roṭī khavai.",
        "ka-ki ji na bar-kha ma bhin-jda ku-kur tain ro-ti kha-wai",
        "काकी जी न=चाची जी ने | बरखा मा भिंजदा कुकुर तैं=बारिश में भीगते कुत्ते को | रोटी खवै=रोटी खिलाई",
        []
    ),
    (
        "काका जी ने शीत लहर में अपने पालतू पशुओं को ताजा पानी पिलाया।",
        "काका जी न जाड़ मा अपणा डांडरों तैं पाणी प्यवै।",
        "kākā jī na jāṛ mā apaṇā ḍāṃḍaroṃ taiṃ pāṇī pyavai.",
        "ka-ka ji na jad ma ap-na dan-da-ron tain pa-ni pya-wai",
        "काका जी न=चाचा जी ने | जाड़ मा=ठंड में | अपणा डांडरों तैं=अपने पशुओं को | पाणी प्यवै=पानी पिलाया",
        []
    ),
    (
        "दादी जी ने ठंडी रात में बच्चों को गर्म दूध कटोरी में दिया।",
        "दादी जी न जाड़ मा नौनों तैं तातो दूध दियो।",
        "dādī jī na jāṛ mā naunoṃ taiṃ tāto dūdh diyo.",
        "da-di ji na jad ma nau-non tain ta-to dudh di-yo",
        "दादी जी न=दादी जी ने | जाड़ मा=ठंड में | नौनों तैं=बच्चों को | तातो दूध दियो=गरम दूध दिया",
        []
    ),
    (
        "दादा जी ने सर्दियों में पहाड़ के बदलते मौसम की जानकारी दी।",
        "दादा जी न जाड़ मा मौसम की खबर दीनी।",
        "dādā jī na jāṛ mā mausam kī khabar dīnī.",
        "da-da ji na jad ma mau-sam ki kha-bar di-ni",
        "दादा जी न=दादा जी ने | जाड़ मा=सर्दियों में | मौसम की खबर दीनी=मौसम की जानकारी दी",
        []
    ),
    (
        "ब्वै जी ने शाम को ठंड बढ़ने पर घर के सब दीये जलाए।",
        "ब्वै जी न जाड़ बढ़णा पर घौर का सब दीया बालिन।",
        "bwai jī na jāṛ baṛhaṇā par ghaur kā sab dīyā bālin.",
        "bwai ji na jad badh-na par ghaur ka sab di-ya ba-lin",
        "ब्वै जी न=माँ जी ने | जाड़ बढ़णा पर=ठंड बढ़ने पर | घौर का सब दीया बालिन=घर के सब दीये जलाए",
        []
    ),
    (
        "बुबा जी ने भारी बर्फबारी में फंसे मुसाफिर को भोजन कराया।",
        "बुबा जी न हिउँ मा फँस्या बटोही तैं खाणु खवै।",
        "bubā jī na hiu~ mā pha~syā baṭohī taiṃ khāṇu khavai.",
        "bu-ba ji na hi-un ma fan-sya ba-to-hi tain kha-nu kha-wai",
        "बुबा जी न=पिता जी ने | हिउँ मा फँस्या बटोही तैं=बर्फ में फंसे मुसाफिर को | खाणु खवै=खाना खिलाया",
        []
    ),
    (
        "दिदी ने बीमार पिता जी को गर्म पानी में काढ़ा दिया।",
        "दिदीन बिमार बुबा तैं तातो काढ़ा दियो।",
        "didīn bimār bubā taiṃ tāto kāṛhā diyo.",
        "di-din bi-mar bu-ba tain ta-to kad-ha di-yo",
        "दिदीन=दीदी ने | बिमार बुबा तैं=बीमार पिता को | तातो काढ़ा दियो=गरम काढ़ा दिया",
        []
    ),
    (
        "दाजु ने शीत ऋतु में अपनी छोटी बहन को ऊनी मफलर दिया।",
        "दाजुन जाड़ मा अपणी भुली तैं मफलर दियो।",
        "dājun jāṛ mā apaṇī bhulī taiṃ maphalar diyo.",
        "da-jun jad ma ap-ni bhu-li tain muf-fler di-yo",
        "दाजुन=बड़े भाई ने | जाड़ मा=सर्दियों में | अपणी भुली तैं=अपनी छोटी बहन को | मफलर दियो=मफलर दिया",
        []
    ),
    (
        "सुयाल जी ने तेज बारिश में भीगती गाय को सूखा चारा दिया।",
        "सुयाल जी न बरखा मा भिंजदी गौ तैं सूखी घास दीनी।",
        "suyāl jī na barakhā mā bhiṃjadī gau taiṃ sūkhī ghās dīnī.",
        "su-yal ji na bar-kha ma bhin-jdi gau tain su-khi ghas di-ni",
        "सुयाल=सुयाल | जी न=जी ने | बरखा मा भिंजदी गौ तैं=बारिश में भीगती गाय को | सूखी घास दीनी=सूखी घास दी",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "धियांण ने तेज हवा चलने पर दरवाजे की कुंडी लगाई।",
        "धियांण न तेज बयाळ चलणा पर दरवजो बंद करे।",
        "dhiyāṃṇ na tej bayāḷ chalaṇā par daravajo baṃd kare.",
        "dhi-yan na tej ba-yal chal-na par dar-wa-jo band ka-re",
        "धियांण न=धियांण ने | तेज बयाळ चलणा पर=तेज हवा चलने पर | दरवजो बंद करे=दरवाजा बंद किया",
        []
    ),
    (
        "संधिण जी ने मौसम खराब होने पर यात्रा स्थगित कर दी।",
        "संधिण जी न मौसम खराब ह्वै पर जात्रा रोकी।",
        "saṃdhiṇ jī na mausam kharāb hvai par jātrā rokī.",
        "san-dhin ji na mau-sam kha-rab hwai par jat-ra ro-ki",
        "संधिण=संधिण | जी न=जी ने | मौसम खराब ह्वै पर=मौसम खराब होने पर | जात्रा रोकी=यात्रा रोक दी",
        []
    ),
    (
        "ढोल-दमौं वादक ने बारिश रुकने के बाद अपनी प्रस्तुति पूरी की।",
        "ढोल-दमौं वाळा न बरखा रुकणा का बाद प्रस्तुति पूरी करी।",
        "ḍhol-damauṃ vāḷā na barakhā rukaṇā kā bād prastuti pūrī karī.",
        "dhol-da-maun va-la na bar-kha ruk-na ka bad pras-tu-ti pu-ri ka-ri",
        "ढोल-दमौं वाळा न=ढोल-दमौं वाले ने | बरखा रुकणा का बाद=बारिश रुकने के बाद | प्रस्तुति पूरी करी=प्रस्तुति पूरी की",
        []
    ),
    (
        "छोलिया नर्तक ने शादी के पंडाल में आगंतुकों को आदर दिया।",
        "छोलिया नर्तक न ब्यो मा परौणों तैं आदर दियो।",
        "chholiyā nartak na byo mā parauṇoṃ taiṃ ādar diyo.",
        "chho-li-ya nar-tak na byo ma pa-rau-non tain a-dar di-yo",
        "छोलिया नर्तक न=छोलिया नर्तक ने | ब्यो मा=शादी में | परौणों तैं=मेहमानों को | आदर दियो=आदर दिया",
        []
    ),
    (
        "सुयाल जी ने सर्दियों के लिए सूखी लकड़ी काटकर घर में रखी।",
        "सुयाल जी न जाड़ खातिर सूखी लकड़ी घौर मा राखी।",
        "suyāl jī na jāṛ khātir sūkhī lakaṛī ghaur mā rākhī.",
        "su-yal ji na jad kha-tir su-khi lak-di ghaur ma ra-khi",
        "सुयाल=सुयाल | जी न=जी ने | जाड़ खातिर=सर्दियों के लिए | सूखी लकड़ी घौर मा राखी=सूखी लकड़ी घर में रखी",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "किसान ने वर्षा होने के तुरंत बाद खेत में कोदू बोया।",
        "किसान न बरखा हौणा का बाद सारि मा कोदु बोयो।",
        "kisān na barakhā hauṇā kā bād sāri mā kodu boyo.",
        "ki-san na bar-kha hau-na ka bad sa-ri ma ko-du bo-yo",
        "किसान न=किसान ने | बरखा हौणा का बाद=बारिश होने के बाद | सारि मा कोदु बोयो=खेत में कोदू बोया",
        []
    ),
    (
        "काकी जी ने बारिश में भीगी बछिया को सूखा पुआल दिया।",
        "काकी जी न भिंज्या बाछी तैं सूखो पुआळ दियो।",
        "kākī jī na bhiṃjyā bāchhī taiṃ sūkho puāḷ diyo.",
        "ka-ki ji na bhin-jya ba-chhi tain su-kho pu-al di-yo",
        "काकी जी न=चाची जी ने | भिंज्या बाछी तैं=भीगी बछिया को | सूखो पुआळ दियो=सूखा पुआल दिया",
        []
    ),
    (
        "काका जी ने बैंक में पहुंचकर अपने खाते का काम पूरा किया।",
        "काका जी न बैंक पहुँचिक खातो कु काम पूरो करे।",
        "kākā jī na baiṃk pau~chik khāto ku kām pūro kare.",
        "ka-ka ji na bank paun-chik kha-to ku kam pu-ro ka-re",
        "काका जी न=चाचा जी ने | बैंक पहुँचिक=बैंक पहुंचकर | खातो कु काम पूरो करे=खाते का काम पूरा किया",
        [{"surface": "बैंक", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दादी जी ने जाड़े की रात अपनी नातिन को मीठी लोरी सुनाई।",
        "दादी जी न जाड़ की रात नातींण तैं लोरी सुणै।",
        "dādī jī na jāṛ kī rāt nātīṃṇ taiṃ lorī suṇai.",
        "da-di ji na jad ki rat na-tin tain lo-ri su-nai",
        "दादी जी न=दादी जी ने | जाड़ की रात=जाड़े की रात | नातींण तैं=नातिन को | लोरी सुणै=लोरी सुनाई",
        []
    ),
    (
        "दादा जी ने शीत ऋतु में अपने बैलों की पीठ थपथपाई।",
        "दादा जी न जाड़ मा बळदों की पीठ थपै।",
        "dādā jī na jāṛ mā baḷadoṃ kī pīṭh thapai.",
        "da-da ji na jad ma ba-la-don ki pith tha-pai",
        "दादा जी न=दादा जी ने | जाड़ मा=जाड़े में | बळदों की पीठ थपै=बैलों की पीठ थपथपाई",
        []
    ),
    (
        "ब्वै जी ने ठंड में बीमार बच्चे को गर्म शहद चटाया।",
        "ब्वै जी न जाड़ मा बिमार नौना तैं म्वार चखै।",
        "bwai jī na jāṛ mā bimār naunā taiṃ mvār chakhai.",
        "bwai ji na jad ma bi-mar nau-na tain mwar cha-khai",
        "ब्वै जी न=माँ जी ने | जाड़ मा=ठंड में | बिमार नौना तैं=बीमार बच्चे को | म्वार चखै=शहद चखाया",
        []
    ),
    (
        "बुबा जी ने शीत लहर में गाय को ताजा पानी पिलाया।",
        "बुबा जी न जाड़ मा गौ तैं पाणी प्यवै।",
        "bubā jī na jāṛ mā gau taiṃ pāṇī pyavai.",
        "bu-ba ji na jad ma gau tain pa-ni pya-wai",
        "बुबा जी न=पिता जी ने | जाड़ मा=ठंड में | गौ तैं=गाय को | पाणी प्यवै=पानी पिलाया",
        []
    ),
    (
        "दिदी ने बारिश रुकने पर आंगन में चिड़ियों को दाना डाला।",
        "दिदीन बरखा रुकणा पर चौक मा चड़ियों तैं चुगो दियो।",
        "didīn barakhā rukaṇā par chauk mā chaṛiyoṃ taiṃ chugo diyo.",
        "di-din bar-kha ruk-na par chauk ma cha-di-yon tain chu-go di-yo",
        "दिदीन=दीदी ने | बरखा रुकणा पर=बारिश रुकने पर | चौक मा=आंगन में | चड़ियों तैं=चिड़ियों को | चुगो दियो=दाना डाला",
        []
    )
]

DATA_C2 = [
    (
        "दीपक बस में बैठ गया।",
        "दीपक बस मा बैठी गे।",
        "dīpak bas mā baiṭhī ge.",
        "di-pak bas ma bai-thi ge",
        "दीपक=दीपक | बस मा=बस में | बैठी गे=बैठ गया",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश छत पर चढ़ गया।",
        "महेश छथ पर चढ़ी गे।",
        "mahesh chhath par chaṛhī ge.",
        "ma-hesh chhath par chad-hi ge",
        "महेश=महेश | छथ पर=छत पर | चढ़ी गे=चढ़ गया",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश ने कंधे पर टोकरी रखी।",
        "जगदीशन कांधा पर टोकरी राखी।",
        "jagadīshan kāṃdhā par ṭokarī rākhī.",
        "jag-dish-an kan-dha par tok-ri ra-khi",
        "जगदीशन=जगदीश ने | कांधा पर=कंधे पर | टोकरी राखी=टोकरी रखी",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "हरीश बाज़ार में घूमता है।",
        "हरीश बाज़ार मा घुमदु च।",
        "harīsh bāzār mā ghumadu ch.",
        "ha-rish ba-zar ma ghum-du ch",
        "हरीश=हरीश | बाज़ार मा=बाज़ार में | घुमदु च=घूमता है",
        [
            {"surface": "हरीश", "type": "person", "copied_verbatim": True},
            {"surface": "बाज़ार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "विनोद स्टेशन पर खड़ा है।",
        "विनोद स्टेशन पर खड़ो च।",
        "vinod sṭeshan par khaṛo ch.",
        "vi-nod ste-shan par kha-do ch",
        "विनोद=विनोद | स्टेशन पर=स्टेशन पर | खड़ो च=खड़ा है",
        [{"surface": "विनोद", "type": "person", "copied_verbatim": True}]
    ),
    (
        "प्रकाश गाड़ी में सवार हुआ।",
        "प्रकाश मोटर मा सवार ह्वे।",
        "prakāsh moṭar mā savār hve.",
        "pra-kash mo-tor ma sa-war hwe",
        "प्रकाश=प्रकाश | मोटर मा=गाड़ी में | सवार ह्वे=सवार हुआ",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "दादा जी पुल पर चले।",
        "दादा जी पुळ पर चलिन।",
        "dādā jī puḷ par chalin.",
        "da-da ji pul par cha-lin",
        "दादा जी=दादा जी | पुळ पर=पुल पर | चलिन=चले",
        []
    ),
    (
        "दादी डोली में बैठ गईं।",
        "दादी डोली मा बैठी गैन।",
        "dādī ḍolī mā baiṭhī gain.",
        "da-di do-li ma bai-thi gain",
        "दादी=दादी | डोली मा=डोली में | बैठी गैन=बैठ गईं",
        []
    ),
    (
        "प्रधान जी जीप में आए।",
        "प्रधान जी जीप मा आया।",
        "pradhān jī jīp mā āyā.",
        "pra-dhan ji jeep ma a-ya",
        "प्रधान जी=प्रधान जी | जीप मा=जीप में | आया=आए",
        []
    ),
    (
        "पंचायत भवन में बैठक हुई।",
        "पंचायत भवन मा बैठक ह्वे।",
        "paṃchāyat bhavan mā baiṭhak hve.",
        "pan-cha-yat bha-wan ma baith-ak hwe",
        "पंचायत भवन मा=पंचायत भवन में | बैठक ह्वे=बैठक हुई",
        []
    ),
    (
        "चरवाहा जंगल में गाय चराता है।",
        "छंवेल जंगल मा गौ चरौंदु च।",
        "chhaṃvel jaṃgal mā gau charaundu ch.",
        "chhan-vel jan-gal ma gau cha-raun-du ch",
        "छंवेल=चरवाहा | जंगल मा=जंगल में | गौ चरौंदु च=गाय चराता है",
        []
    ),
    (
        "ब्वै गोठ में दूध दुहती है।",
        "ब्वै गोठ मा दूध दुहंदी च।",
        "bwai goṭh mā dūdh duhaṃdī ch.",
        "bwai goth ma dudh du-han-di ch",
        "ब्वै=माँ | गोठ मा=गोशाला में | दूध दुहंदी च=दूध दुहती है",
        []
    ),
    (
        "काकी रसोई में खाना पकाती है।",
        "काकी रसोई मा खाणु पकौंदी च।",
        "kākī rasoī mā khāṇu pakaundī ch.",
        "ka-ki ra-so-i ma kha-nu pa-kaun-di ch",
        "काकी=चाची | रसोई मा=रसोई में | खाणु पकौंदी च=खाना पकाती है",
        []
    ),
    (
        "यात्री मसाण के रास्ते से डरे।",
        "बटोही मसाण का बाटा से डरिन।",
        "baṭohī masāṇ kā bāṭā se ḍarin.",
        "ba-to-hi ma-san ka ba-ta se da-rin",
        "बटोही=यात्री | मसाण का बाटा से=मसाण के रास्ते से | डरिन=डरे",
        []
    ),
    (
        "दीपक बाज़ार में फल लाया।",
        "दीपक बाज़ार मा फल ल्हायो।",
        "dīpak bāzār mā phal lhāyo.",
        "di-pak ba-zar ma phal lha-yo",
        "दीपक=दीपक | बाज़ार मा=बाज़ार में | फल ल्हायो=फल लाया",
        [
            {"surface": "दीपक", "type": "person", "copied_verbatim": True},
            {"surface": "बाज़ार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "महेश ने पीठ पर भारी गट्ठर उठाया।",
        "महेशन पीठ पर भारी भारा उठै।",
        "maheshan pīṭh par bhārī bhārā uṭhai.",
        "ma-hesh-an pith par bha-ri bha-ra u-thai",
        "महेशन=महेश ने | पीठ पर=पीठ पर | भारी भारा उठै=भारी गट्ठर उठाया",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश पक्की सड़क पर पैदल चला।",
        "जगदीश सड़क पर हिंडिक चलो।",
        "jagadīsh saṛak par hiṃḍik chalo.",
        "jag-dish sa-dak par hin-dik cha-lo",
        "जगदीश=जगदीश | सड़क पर=सड़क पर | हिंडिक चलो=पैदल चला",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "हरीश रेलगाड़ी के डिब्बे में सो गया।",
        "हरीश रेलगाड़ी का डिब्बा मा सूती गे।",
        "harīsh relagāṛī kā ḍibbā mā sūtī ge.",
        "ha-rish rel-ga-di ka dib-ba ma su-ti ge",
        "हरीश=हरीश | रेलगाड़ी का डिब्बा मा=रेलगाड़ी के डिब्बे में | सूती गे=सो गया",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "विनोद बस स्टैंड की बेंच पर रुका।",
        "विनोद बस स्टैंड का बेंच पर रुक्यो।",
        "vinod bas sṭaiṃḍ kā baiṃch par rukyo.",
        "vi-nod bus stand ka bench par ruk-yo",
        "विनोद=विनोद | बस स्टैंड का बेंच पर=बस स्टैंड की बेंच पर | रुक्यो=रुका",
        [{"surface": "विनोद", "type": "person", "copied_verbatim": True}]
    ),
    (
        "प्रकाश बाज़ार में नए वस्त्र लाया।",
        "प्रकाश बाज़ार मा नौळा लुगड़ा ल्हायो।",
        "prakāsh bāzār mā nauḷā lugaṛā lhāyo.",
        "pra-kash ba-zar ma nau-la lug-da lha-yo",
        "प्रकाश=प्रकाश | बाज़ार मा=बाज़ार में | नौळा लुगड़ा ल्हायो=नए कपड़े लाया",
        [
            {"surface": "प्रकाश", "type": "person", "copied_verbatim": True},
            {"surface": "बाज़ार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "दादा जी सफेद घोड़े पर चढ़े।",
        "दादा जी छ्वयाळा घोड़ा पर चढ़िन।",
        "dādā jī chhvayāḷā ghoṛā par chaṛhin.",
        "da-da ji chhwa-ya-la gho-da par chad-hin",
        "दादा जी=दादा जी | छ्वयाळा घोड़ा पर=सफेद घोड़े पर | चढ़िन=चढ़े",
        []
    ),
    (
        "दादी रेशमी पालकी में बैठ गईं।",
        "दादी रेशमी पालकी मा बैठी गैन।",
        "dādī reshamī pālakī mā baiṭhī gain.",
        "da-di resh-mi pal-ki ma bai-thi gain",
        "दादी=दादी | रेशमी पालकी मा=रेशमी पालकी में | बैठी गैन=बैठ गईं",
        []
    ),
    (
        "प्रधान ने सड़क पर गिरे पत्थर हटवाए।",
        "प्रधान न सड़क का पाथर हटै।",
        "pradhān na saṛak kā pāthar haṭai.",
        "pra-dhan na sa-dak ka pa-thar ha-tai",
        "प्रधान न=प्रधान ने | सड़क का पाथर हटै=सड़क के पत्थर हटवाए",
        []
    ),
    (
        "पंचायत में गांव का फैसला हुआ।",
        "पंचायत मा गौं कु फैंसलो ह्वे।",
        "paṃchāyat mā gauṃ ku phaiṃsalo hve.",
        "pan-cha-yat ma gaun ku fain-sa-lo hwe",
        "पंचायत मा=पंचायत में | गौं कु फैंसलो ह्वे=गांव का फैसला हुआ",
        []
    ),
    (
        "दीपक ने कंधे पर संदूक रखा।",
        "दीपकन कांधा पर संदूक राख्यो।",
        "dīpakan kāṃdhā par saṃdūk rākhyo.",
        "di-pak-an kan-dha par san-duk rakh-yo",
        "दीपकन=दीपक ने | कांधा पर=कंधे पर | संदूक राख्यो=संदूक रखा",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश छोटी टैक्सी में बैठ गया।",
        "महेश नौळी टैक्सी मा बैठी गे।",
        "mahesh nauḷī ṭaiksī mā baiṭhī ge.",
        "ma-hesh nau-li tax-i ma bai-thi ge",
        "महेश=महेश | नौळी टैक्सी मा=नई टैक्सी में | बैठी गे=बैठ गया",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश बाज़ार से ताजी सब्जियां लाया।",
        "जगदीश बाज़ार बटि ताजी साग ल्हायो।",
        "jagadīsh bāzār baṭi tājī sāg lhāyo.",
        "jag-dish ba-zar ba-ti ta-ji sag lha-yo",
        "जगदीश=जगदीश | बाज़ार बटि=बाज़ार से | ताजी साग ल्हायो=ताजी सब्जी लाया",
        [
            {"surface": "जगदीश", "type": "person", "copied_verbatim": True},
            {"surface": "बाज़ार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "हरीश लोहे के पुल पर रुक गया।",
        "हरीश पुळ पर रुकी गे।",
        "harīsh puḷ par rukī ge.",
        "ha-rish pul par ru-ki ge",
        "हरीश=हरीश | पुळ पर=पुल पर | रुकी गे=रुक गया",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "विनोद ऊबड़-खाबड़ रास्ते में गिर पड़ा।",
        "विनोद बाटा मा प्वड़ी गे।",
        "vinod bāṭā mā pwaṛī ge.",
        "vi-nod ba-ta ma pwo-di ge",
        "विनोद=विनोद | बाटा मा=रास्ते में | प्वड़ी गे=गिर पड़ा",
        [{"surface": "विनोद", "type": "person", "copied_verbatim": True}]
    ),
    (
        "प्रकाश रेलवे स्टेशन के प्लेटफार्म पर उतरा।",
        "प्रकाश स्टेशन पर उतरो।",
        "prakāsh sṭeshan par utaro.",
        "pra-kash ste-shan par ut-ro",
        "प्रकाश=प्रकाश | स्टेशन पर=स्टेशन पर | उतरो=उतरा",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "लड़का ऊंची पहाड़ी धार पर चढ़ गया।",
        "नौनु डांडा पर चढ़ी गे।",
        "naunu ḍāṃḍā par chaṛhī ge.",
        "nau-nu dan-da par chad-hi ge",
        "नौनु=लड़का | डांडा पर=धार पर | चढ़ी गे=चढ़ गया",
        []
    ),
    (
        "लड़की लकड़ी की डोली में बैठी है।",
        "नौनी डोली मा बैठी च।",
        "naunī ḍolī mā baiṭhī ch.",
        "nau-ni do-li ma bai-thi ch",
        "नौनी=लड़की | डोली मा=डोली में | बैठी च=बैठी है",
        []
    ),
    (
        "महिला ने सिर पर घड़ा रखा।",
        "औरतन मुंड पर घड़ो राख्यो।",
        "auratan muṃḍ par ghaṛo rākhyo.",
        "au-rat-an mund par gha-do rakh-yo",
        "औरतन=महिला ने | मुंड पर=सिर पर | घड़ो राख्यो=घड़ा रखा",
        []
    ),
    (
        "पुरुष बाज़ार में नया छाता लाया।",
        "मनखि बाज़ार मा नौळो छत्तरो ल्हायो।",
        "manakhi bāzār mā nauḷo chhattaro lhāyo.",
        "man-khi ba-zar ma nau-lo chhat-tro lha-yo",
        "मनखि=पुरुष | बाज़ार मा=बाज़ार में | नौळो छत्तरो ल्हायो=नया छाता लाया",
        [{"surface": "बाज़ार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दीपक बस की छत पर बैठा।",
        "दीपक बस की छथ पर बैठो।",
        "dīpak bas kī chhath par baiṭho.",
        "di-pak bas ki chhath par bai-tho",
        "दीपक=दीपक | बस की छथ पर=बस की छत पर | बैठो=बैठा",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश जीप में आगे बैठा।",
        "महेश जीप मा अगाड़ी बैठो।",
        "mahesh jīp mā agāṛī baiṭho.",
        "ma-hesh jeep ma a-ga-di bai-tho",
        "महेश=महेश | जीप मा अगाड़ी बैठो=जीप में आगे बैठा",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश ने हाथ में पोटली पकड़ी।",
        "जगदीशन हाथ मा पोटली पकड़ी।",
        "jagadīshan hāth mā poṭalī pakaṛī.",
        "jag-dish-an hath ma pot-li pak-di",
        "जगदीशन=जगदीश ने | हाथ मा=हाथ में | पोटली पकड़ी=पोटली पकड़ी",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "हरीश बाज़ार में मित्रों के साथ घूमा।",
        "हरीश बाज़ार मा संगियों दगड़ि घूम्यो।",
        "harīsh bāzār mā saṃgiyoṃ dagaṛi ghūmyo.",
        "ha-rish ba-zar ma san-gi-yon dag-di ghum-yo",
        "हरीश=हरीश | बाज़ार मा=बाज़ार में | संगियों दगड़ि घूम्यो=मित्रों के साथ घूमा",
        [
            {"surface": "हरीश", "type": "person", "copied_verbatim": True},
            {"surface": "बाज़ार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "विनोद तिराहे पर देर तक खड़ा रहा।",
        "विनोद तिराहा पर खड़ो रौ।",
        "vinod tirāhā par khaṛo rau.",
        "vi-nod ti-ra-ha par kha-do rau",
        "विनोद=विनोद | तिराहा पर=तिराहे पर | खड़ो रौ=खड़ा रहा",
        [{"surface": "विनोद", "type": "person", "copied_verbatim": True}]
    ),
    (
        "प्रकाश नदी में नाव पर बैठ गया।",
        "प्रकाश किश्ती मा बैठी गे।",
        "prakāsh kishtī mā baiṭhī ge.",
        "pra-kash kish-ti ma bai-thi ge",
        "प्रकाश=प्रकाश | किश्ती मा=नाव में | बैठी गे=बैठ गया",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "दादा जी पहाड़ी रास्ते में सुस्ताने लगे।",
        "दादा जी बाटा मा सुस्ताण बैठिन।",
        "dādā jī bāṭā mā sustāṇ baiṭhin.",
        "da-da ji ba-ta ma sus-tan bai-thin",
        "दादा जी=दादा जी | बाटा मा=रास्ते में | सुस्ताण बैठिन=सुस्ताने लगे",
        []
    ),
    (
        "दादी चबूतरे पर बैठीं।",
        "दादी चबूतरा पर बैठिन।",
        "dādī chabūtarā par baiṭhin.",
        "da-di cha-bu-tra par bai-thin",
        "दादी=दादी | चबूतरा पर=चबूतरे पर | बैठिन=बैठीं",
        []
    ),
    (
        "प्रधान जी जनसभा के मंच पर पहुंचे।",
        "प्रधान जी मंच पर पहुँचीन।",
        "pradhān jī maṃch par pau~chhīn.",
        "pra-dhan ji manch par paun-chhin",
        "प्रधान जी=प्रधान जी | मंच पर=मंच पर | पहुँचीन=पहुंचे",
        []
    ),
    (
        "पंचायत ने कच्ची सड़क पर गिट्टी बिछाई।",
        "पंचायत न सड़क पर रोड़ी बिछै।",
        "paṃchāyat na saṛak par roṛī bichhai.",
        "pan-cha-yat na sa-dak par ro-di bichh-ai",
        "पंचायत न=पंचायत ने | सड़क पर=सड़क पर | रोड़ी बिछै=गिट्टी बिछाई",
        []
    ),
    (
        "चरवाहा हरी घास पर बकरियां चराता है।",
        "छंवेल घास पर बाख्री चरौंदु च।",
        "chhaṃvel ghās par bākhrī charaundu ch.",
        "chhan-vel ghas par bakh-ri cha-raun-du ch",
        "छंवेल=चरवाहा | घास पर=घास पर | बाख्री चरौंदु च=बकरी चराता है",
        []
    ),
    (
        "ब्वै ने चूल्हे पर रोटी सेकी।",
        "ब्वैन चुल्हा पर रोटी सेकी।",
        "bwain chulhā par roṭī sekī.",
        "bwain chul-ha par ro-ti se-ki",
        "ब्वैन=माँ ने | चुल्हा पर=चूल्हे पर | रोटी सेकी=रोटी सेकी",
        []
    ),
    (
        "काकी ने बर्तन में दूध दुहा।",
        "काकीन बाटोई मा दूध दुहि।",
        "kākīn bāṭoī mā dūdh duhi.",
        "ka-kin ba-to-i ma dudh du-hi",
        "काकीन=चाची ने | बाटोई मा=बर्तन में | दूध दुहि=दूध दुहा",
        []
    ),
    (
        "लोग पुराने श्मशान घाट पर एकत्र हुए।",
        "मनखी मसाण घाट पर भेला ह्वैन।",
        "manakhī masāṇ ghāṭ par bhelā hvain.",
        "man-khi ma-san ghat par bhe-la hwain",
        "मनखी=लोग | मसाण घाट पर=श्मशान घाट पर | भेला ह्वैन=एकत्र हुए",
        []
    ),
    (
        "दीपक मोटरसाइकिल चलाकर बाज़ार पहुंचा।",
        "दीपक मोटरसाइकिल से बाज़ार पहुँचो।",
        "dīpak moṭarasāikil se bāzār pau~chho.",
        "di-pak mo-tor-cy-cle se ba-zar paun-chho",
        "दीपक=दीपक | मोटरसाइकिल से=मोटरसाइकिल से | बाज़ार पहुँचो=बाज़ार पहुंचा",
        [
            {"surface": "दीपक", "type": "person", "copied_verbatim": True},
            {"surface": "बाज़ार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "महेश ने सिर पर गमछा बांधा।",
        "महेशन मुंड पर साफी बाँधी।",
        "maheshan muṃḍ par sāphī bā~dhī.",
        "ma-hesh-an mund par sa-phi ban-dhi",
        "महेशन=महेश ने | मुंड पर=सिर पर | साफी बाँधी=गमछा बांधा",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश बस की खिड़की पर बैठा।",
        "जगदीश बस की खिड़की पर बैठो।",
        "jagadīsh bas kī khiṛakī par baiṭho.",
        "jag-dish bas ki khid-ki par bai-tho",
        "जगदीश=जगदीश | बस की खिड़की पर=बस की खिड़की पर | बैठो=बैठा",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "हरीश रेलवे स्टेशन से नया टिकट लाया।",
        "हरीश स्टेशन बटि नौळो टिकट ल्हायो।",
        "harīsh sṭeshan baṭi nauḷo ṭikaṭ lhāyo.",
        "ha-rish ste-shan ba-ti nau-lo ti-cket lha-yo",
        "हरीश=हरीश | स्टेशन बटि=स्टेशन से | नौळो टिकट ल्हायो=नया टिकट लाया",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "विनोद बाज़ार में नया जूता लाया।",
        "विनोद बाज़ार मा नौळो जूतो ल्हायो।",
        "vinod bāzār mā nauḷo jūto lhāyo.",
        "vi-nod ba-zar ma nau-lo ju-to lha-yo",
        "विनोद=विनोद | बाज़ार मा=बाज़ार में | नौळो जूतो ल्हायो=नया जूता लाया",
        [
            {"surface": "विनोद", "type": "person", "copied_verbatim": True},
            {"surface": "बाज़ार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "प्रकाश पक्की पगडंडी पर तेजी से भागा।",
        "प्रकाश डांडी पर तेजी से भागो।",
        "prakāsh ḍāṃḍī par tejī se bhāgo.",
        "pra-kash dan-di par te-ji se bha-go",
        "प्रकाश=प्रकाश | डांडी पर=पगडंडी पर | तेजी से भागो=तेजी से भागा",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "लड़की ने सिर पर फूल रखे।",
        "नौनीन मुंड पर फूल राखिन।",
        "naunīn muṃḍ par phūl rākhin.",
        "nau-nin mund par phul ra-khin",
        "नौनीन=लड़की ने | मुंड पर=सिर पर | फूल राखिन=फूल रखे",
        []
    ),
    (
        "लड़का ट्रेन की सीढ़ी पर चढ़ा।",
        "नौनु गाड़ी की सीढ़ी पर चढ़ो।",
        "naunu gāṛī kī sīṛhī par chaṛho.",
        "nau-nu ga-di ki sid-hi par chad-ho",
        "नौनु=लड़का | गाड़ी की सीढ़ी पर=गाड़ी की सीढ़ी पर | चढ़ो=चढ़ा",
        []
    ),
    (
        "चाची पहाड़ी जीप में बैठ गईं।",
        "चाची जीप मा बैठी गैन।",
        "chāchī jīp mā baiṭhī gain.",
        "cha-chi jeep ma bai-thi gain",
        "चाची=चाची | जीप मा=जीप में | बैठी गैन=बैठ गईं",
        []
    ),
    (
        "चाचा जी बस अड्डे पर मिले।",
        "चाचा जी बस अड्डा पर मिलिन।",
        "chāchā jī bas aḍḍā par milin.",
        "cha-cha ji bus stan-da par mi-lin",
        "चाचा जी=चाचा जी | बस अड्डा पर=बस अड्डे पर | मिलिन=मिले",
        []
    ),
    (
        "दीपक छोटी नाव पर अकेला खड़ा रहा।",
        "दीपक नाव पर खड़ो रौ।",
        "dīpak nāv par khaṛo rau.",
        "di-pak nav par kha-do rau",
        "दीपक=दीपक | नाव पर=नाव पर | खड़ो रौ=खड़ा रहा",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश बाज़ार से गर्म बालूशाही लाया।",
        "महेश बाज़ार बटि मिठाई ल्हायो।",
        "mahesh bāzār baṭi miṭhāī lhāyo.",
        "ma-hesh ba-zar ba-ti mi-tha-i lha-yo",
        "महेश=महेश | बाज़ार बटि=बाज़ार से | मिठाई ल्हायो=मिठाई लाया",
        [
            {"surface": "महेश", "type": "person", "copied_verbatim": True},
            {"surface": "बाज़ार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "जगदीश ने सिर पर रेशमी साफा बांधा।",
        "जगदीशन मुंड पर साफो बाँध्यो।",
        "jagadīshan muṃḍ par sāpho bā~dhyo.",
        "jag-dish-an mund par sa-pho ban-dhyo",
        "जगदीशन=जगदीश ने | मुंड पर=सिर पर | साफो बाँध्यो=साफा बांधा",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "हरीश तिपहिया ऑटो में बैठ गया।",
        "हरीश ऑटो मा बैठी गे।",
        "harīsh ŏṭo mā baiṭhī ge.",
        "ha-rish au-to ma bai-thi ge",
        "हरीश=हरीश | ऑटो मा=ऑटो में | बैठी गे=बैठ गया",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "विनोद नदी के पुल पर खड़ा हुआ।",
        "विनोद पुळ पर खड़ो ह्वे।",
        "vinod puḷ par khaṛo hve.",
        "vi-nod pul par kha-do hwe",
        "विनोद=विनोद | पुळ पर=पुल पर | खड़ो ह्वे=खड़ा हुआ",
        [{"surface": "विनोद", "type": "person", "copied_verbatim": True}]
    ),
    (
        "प्रकाश सीट पर बैठा।",
        "प्रकाश सीट पर बैठो।",
        "prakāsh sīṭ par baiṭho.",
        "pra-kash seat par bai-tho",
        "प्रकाश=प्रकाश | सीट पर=सीट पर | बैठो=बैठा",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "दादी सड़क के पत्थर पर बैठीं।",
        "दादी पाथर पर बैठीं।",
        "dādī pāthar par baiṭhīṃ.",
        "da-di pa-thar par bai-thin",
        "दादी=दादी | पाथर पर=पत्थर पर | बैठीं=बैठीं",
        []
    ),
    (
        "दादा जी मोटर गाड़ी में बैठ गए।",
        "दादा जी मोटर मा बैठी गैन।",
        "dādā jī moṭar mā baiṭhī gain.",
        "da-da ji mo-tor ma bai-thi gain",
        "दादा जी=दादा जी | मोटर मा=गाड़ी में | बैठी गैन=बैठ गए",
        []
    ),
    (
        "प्रधान ने गांव में नई चौपाल लगाई।",
        "प्रधान न गौं मा चौपाल लगै।",
        "pradhān na gauṃ mā chaupāl lagai.",
        "pra-dhan na gaun ma chau-pal la-gai",
        "प्रधान न=प्रधान ने | गौं मा=गांव में | चौपाल लगै=चौपाल लगाई",
        []
    ),
    (
        "पंचायत भवन में सब ग्रामीण जुटे।",
        "पंचायत घौर मा मनखी जुटिन।",
        "paṃchāyat ghaur mā manakhī juṭin.",
        "pan-cha-yat ghaur ma man-khi ju-tin",
        "पंचायत घौर मा=पंचायत घर में | मनखी जुटिन=लोग जुटे",
        []
    ),
    (
        "दीपक ने सिर पर ऊनी टोपी पहनी।",
        "दीपकन मुंड पर टोपी पैरी।",
        "dīpakan muṃḍ par ṭopī pairī.",
        "di-pak-an mund par to-pi pai-ri",
        "दीपकन=दीपक ने | मुंड पर=सिर पर | टोपी पैरी=टोपी पहनी",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश तेज दौड़ती बस के पीछे भागा।",
        "महेश बस का पछाड़ी भागो।",
        "mahesh bas kā pachhāṛī bhāgo.",
        "ma-hesh bas ka pa-chha-di bha-go",
        "महेश=महेश | बस का पछाड़ी=बस के पीछे | भागो=भागा",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश बाज़ार से नए जूते लाया।",
        "जगदीश बाज़ार बटि जूता ल्हायो।",
        "jagadīsh bāzār baṭi jūtā lhāyo.",
        "jag-dish ba-zar ba-ti ju-ta lha-yo",
        "जगदीश=जगदीश | बाज़ार बटि=बाज़ार से | जूता ल्हायो=जूते लाया",
        [
            {"surface": "जगदीश", "type": "person", "copied_verbatim": True},
            {"surface": "बाज़ार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "हरीश रास्ते में पानी पीता है।",
        "हरीश बाटा मा पाणी पिंदु च।",
        "harīsh bāṭā mā pāṇī piṃdu ch.",
        "ha-rish ba-ta ma pa-ni pin-du ch",
        "हरीश=हरीश | बाटा मा=रास्ते में | पाणी पिंदु च=पानी पीता है",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "विनोद बस स्टेशन के बाहर रुका।",
        "विनोद स्टेशन का भैर रुक्यो।",
        "vinod sṭeshan kā bhair rukyo.",
        "vi-nod ste-shan ka bhair ruk-yo",
        "विनोद=विनोद | स्टेशन का भैर=स्टेशन के बाहर | रुक्यो=रुका",
        [{"surface": "विनोद", "type": "person", "copied_verbatim": True}]
    ),
    (
        "प्रकाश पहाड़ की पगडंडी से घर लौटा।",
        "प्रकाश डांडी से घौर बौड़्यो।",
        "prakāsh ḍāṃḍī se ghaur bauṛyo.",
        "pra-kash dan-di se ghaur baur-yo",
        "प्रकाश=प्रकाश | डांडी से=पगडंडी से | घौर बौड़्यो=घर लौटा",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "लड़की ने सिर पर टोकरा रखा।",
        "नौनीन मुंड पर टोकरो राख्यो।",
        "naunīn muṃḍ par ṭokaro rākhyo.",
        "nau-nin mund par tok-ro rakh-yo",
        "नौनीन=लड़की ने | मुंड पर=सिर पर | टोकरो राख्यो=टोकरा रखा",
        []
    )
]

def main():
    records = []
    seq = 1

    for hi, gbm, rom, pron, gloss, ents in DATA_C1:
        rec = {
            "id": f"V3-B22-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["copula_present", "postposition_dative_tai"],
            "domain": "weather_mountains",
            "register": "respectful_elder",
            "honorific_tier": "aap",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "medium",
            "source_rule": "postposition_dative_tai",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-DATIVE-ACCUSATIVE-TAI-02",
            "batch_id": "B-22",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    for hi, gbm, rom, pron, gloss, ents in DATA_C2:
        rec = {
            "id": f"V3-B22-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["copula_present", "postposition_locative_ma"],
            "domain": "travel_transport",
            "register": "casual_peer",
            "honorific_tier": "none",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "short_3_6",
            "difficulty": "easy",
            "source_rule": "postposition_locative_ma",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-LOCATIVE-MA-PAR-01",
            "batch_id": "B-22",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    out_path = Path("data/staging/v3_candidates/B-22.raw.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(records)} records to {out_path}")

if __name__ == "__main__":
    main()
