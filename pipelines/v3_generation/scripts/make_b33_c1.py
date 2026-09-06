#!/usr/bin/env python3
"""
Generate 80 pairs for C-DISCOURSE-MULTI-SENTENCE-01 (B-33 Cell 1)
Domain: family, Register: casual_peer, Length: discourse_multi
"""
import json
from pathlib import Path

DATA_C1 = [
    # 1-10: Required entities (सुनीता, बबीता, ममता, गीता, रेखा, कमला, यमुनोत्री)
    (
        "सुनीता सुबह जल्दी उठी। उसने चूल्हा जलाया। फिर उसने सबको गर्म चाय पिलाई।",
        "सुनीता सबेर छिटु उठी। वैन चुल्हो सुलगै। फिर वैन सब्यों तैं ताति चाय प्याई।",
        "sunītā saber chhiṭu uṭhī. vain chulho sulagai. phir vain sabyoṃ taiṃ tāti chāy pyāī.",
        "su-ni-ta sa-ber chhi-tu u-thi. vain chul-ho sul-gai. phir vain sab-yon tain ta-ti chay pya-i",
        "सुनीता=सुनीता | सबेर छिटु उठी=सुबह जल्दी उठी | वैन चुल्हो सुलगै=उसने चूल्हा जलाया | फिर=फिर | सब्यों तैं=सबको | ताति चाय प्याई=गर्म चाय पिलाई",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बबीता यमुनोत्री की यात्रा से लौटी। उसने सबको मीठा प्रसाद बांटा। सब बहुत खुश हुए।",
        "बबीता यमुनोत्री कि जात्रा बटि बौड़ि। वैन सब्यों तैं मीठु प्रसाद बाँटि। सब खूब खुश ह्वेन।",
        "babītā yamunotrī ki jātrā baṭi bauṛi. vain sabyoṃ taiṃ mīṭhu prasād bāṃṭi. sab khūb khuś hwena.",
        "ba-bi-ta ya-mu-no-tri ki jat-ra ba-ti baud-i. vain sab-yon tain mi-thu pra-sad ban-ti. sab khub khush hwen",
        "बबीता=बबीता | यमुनोत्री कि जात्रा बटि=यमुनोत्री की यात्रा से | बौड़ि=लौटी | वैन प्रसाद बाँटि=उसने प्रसाद बांटा | सब खूब खुश ह्वेन=सब बहुत खुश हुए",
        [{"surface": "बबीता", "type": "person", "copied_verbatim": True}, {"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}]
    ),
    (
        "ममता ने आंगन में झाड़ू लगाया। उसने गमलों में ताजा पानी डाला। फिर वह आराम करने बैठी।",
        "ममता न चौंतरा मा झाड़ू लगै। वैन गमळा मा तजो पाणी हाळि। फिर उ सुस्ताण बैठी।",
        "mamatā na chauṃtarā mā jhāṛū lagai. vain gamaḷā mā tajo pāṇī hāḷi. phir u sustāṇ baiṭhī.",
        "mam-ta na chaun-t-ra ma jha-du la-gai. vain gam-la ma ta-jo pa-ni ha-li. phir u sus-tan bai-thi",
        "ममता न=ममता ने | चौंतरा मा झाड़ू लगै=आंगन में झाड़ू लगाया | वैन पाणी हाळि=उसने पानी डाला | फिर उ सुस्ताण बैठी=फिर वह आराम करने बैठी",
        [{"surface": "ममता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "गीता ने बाड़ी से ताजी पालक तोड़ी। उसने पहाड़ी लूण मिलाकर साग पकाया। भोजन बहुत स्वादिष्ट बना।",
        "गीता न बाड़ी बटि तजी पाळक तोड़ी। वैन पहाड़ी लूण मिळैक साग रंधि। खाणु खूब स्वादु बणि।",
        "gītā na bāṛī baṭi tajī pāḷak toṛī. vain pahāṛī lūṇ miḷaik sāg raṃdhi. khāṇu khūb svādu baṇi.",
        "gi-ta na ba-di ba-ti ta-ji pa-lak tod-i. vain pa-ha-di lun mi-laik sag ran-dhi. kha-nu khub swa-du ba-ni",
        "गीता न=गीता ने | बाड़ी बटि=बाड़ी से | तजी पाळक तोड़ी=ताजी पालक तोड़ी | पहाड़ी लूण मिळैक=पहाड़ी नमक मिलाकर | साग रंधि=साग पकाया | खाणु खूब स्वादु बणि=खाना बहुत स्वादिष्ट बना",
        [{"surface": "गीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "रेखा ने ऊन का सुंदर स्वेटर बुना। उसने वह अपनी छोटी बहन को दिया। वह खुशी से उछल पड़ी।",
        "रेखा न ऊन कु बांकु स्वेटर बुनिन। वैन उ अपणि भुली तैं दी। उ खुशी सेती उछळि पै।",
        "rekhā na ūn ku bāṃku sveṭar bunin. vain u apaṇi bhulī taiṃ dī. u khuśī setī uchhaḷi pai.",
        "re-kha na un ku ban-ku swe-tar bu-nin. vain u ap-ni bhu-li tain di. u khu-shi se-ti uchh-li pai",
        "रेखा न=रेखा ने | बांकु स्वेटर बुनिन=सुंदर स्वेटर बुना | वैन भुली तैं दी=उसने बहन को दिया | उ खुशी सेती उछळि पै=वह खुशी से उछल पड़ी",
        [{"surface": "रेखा", "type": "person", "copied_verbatim": True}]
    ),
    (
        "कमला ने गाय का दूध दुहा। उसने बछड़े को हरा चारा खिलाया। फिर उसने दूध उबाला।",
        "कमला न गौ कु दूध दुहि। वैन बाछा तैं हरयु घासो ख्वालै। फिर वैन दूध औटै।",
        "kamalā na gau ku dūdh duhi. vain bāchhā taiṃ harayu ghāso khwālai. phir vain dūdh auṭai.",
        "kam-la na gau ku dudh du-hi. vain ba-chha tain har-yu gha-so khwa-lai. phir vain dudh au-tai",
        "कमला न=कमला ने | गौ कु दूध दुहि=गाय का दूध दुहा | बाछा तैं घासो ख्वालै=बछड़े को चारा खिलाया | दूध औटै=दूध उबाला",
        [{"surface": "कमला", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सुनीता और बबीता नदी किनारे गईं। उन्होंने ठंडे पानी में बर्तन धोए। फिर वे बातें करते हुए लौटीं।",
        "सुनीता अर बबीता गधेरा का कांठा गैन। उन ठाण्डा पाणी मा बासण धोइन। फिर वे बात करदा-करदा बौड़िन।",
        "sunītā ar babītā gadherā kā kāṃṭhā gain. un ṭhāṇḍā pāṇī mā bāsaṇ dhoin. phir ve bāt karadā-karadā bauṛin.",
        "su-ni-ta ar ba-bi-ta gad-he-ra ka kan-tha gain. un than-da pa-ni ma bas-an dho-in. phir ve bat kar-da-kar-da baud-in",
        "सुनीता अर बबीता=सुनीता और बबीता | गधेरा का कांठा गैन=नदी किनारे गईं | बासण धोइन=बर्तन धोए | बात करदा बौड़िन=बातें करते हुए लौटीं",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}, {"surface": "बबीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "ममता ने माँ की रसोई में मदद की। उसने मंडुवे की रोटियां सेकीं। सबने मिलकर भोजन किया।",
        "ममता न ब्वै कि रंसोई मा मदद करि। वैन कोदा कि रोटियां सेकिन। सब्यों न मिलिक भात खै।",
        "mamatā na bwai ki raṃsoī mā madad kari. vain kodā ki roṭiyāṃ sekin. sabyoṃ na milik bhāt khai.",
        "mam-ta na bwai ki ran-so-i ma ma-dad ka-ri. vain ko-da ki rot-i-yan se-kin. sab-yon na mi-lik bhat khai",
        "ममता न=ममता ने | ब्वै कि मदद करि=माँ की मदद की | कोदा कि रोटियां सेकिन=मंडुवे की रोटियां सेकीं | मिलिक भात खै=मिलकर भोजन किया",
        [{"surface": "ममता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "गीता ने शाम को दीया जलाया। उसने मंदिर में प्रार्थना की। फिर उसने भजन गाया।",
        "गीता न संज्या बखत दीयो बाळि। वैन मंदर मा विनती करि। फिर वैन मंगल गीत गै।",
        "gītā na saṃjyā bakhat dīyo bāḷi. vain maṃdar mā vinatī kari. phir vain maṃgal gīt gai.",
        "gi-ta na sanj-ya bak-hat di-yo ba-li. vain man-dar ma vin-ti ka-ri. phir vain man-gal git gai",
        "गीता न=गीता ने | दीयो बाळि=दीया जलाया | विनती करि=प्रार्थना की | मंगल गीत गै=भजन गाया",
        [{"surface": "गीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "रेखा और कमला बाड़ी में काम कर रही थीं। उन्होंने ताजी मूली उखाड़ी। फिर वे घर आ गईं।",
        "रेखा अर कमला बाड़ी मा काम करणी छिन। उन तजि मूळि उखाड़िन। फिर वे घौर ऐ गैन।",
        "rekhā ar kamalā bāṛī mā kām karṇī chhin. un taji mūḷi ukhāṛin. phir ve ghaur ai gain.",
        "re-kha ar kam-la ba-di ma kam kar-ni chhin. un ta-ji mu-li ukh-din. phir ve ghaur ai gain",
        "रेखा अर कमला=रेखा और कमला | बाड़ी मा काम करणी छिन=बाड़ी में काम कर रही थीं | मूळि उखाड़िन=मूली उखाड़ी | घौर ऐ गैन=घर आ गईं",
        [{"surface": "रेखा", "type": "person", "copied_verbatim": True}, {"surface": "कमला", "type": "person", "copied_verbatim": True}]
    ),

    # 11-20: Required vocabulary (ज्वाँई, नाति, सोण, चलण, भागुणु, बाड़ी, पहाड़ी लूण)
    (
        "ज्वाँई जी पहली बार गांव आए। बुबा ने उनका स्वागत किया। घर में बहुत रौनक रही।",
        "ज्वाँई जी पैली बार गाँव ऐन। बुबा न उनकु आदर-सत्कार करि। घौर मा खूब रौनिक रै।",
        "jwāṃī jī pailī bār gāṃv ain. bubā na unaku ādar-satkār kari. ghaur mā khūb raunik rai.",
        "jwain ji pai-li bar ganv ain. bu-ba na un-ku a-dar sat-kar ka-ri. ghaur ma khub rau-nik rai",
        "ज्वाँई जी=दामाद जी | गाँव ऐन=गांव आए | बुबा न आदर करि=पिता जी ने स्वागत किया | खूब रौनिक रै=खूब रौनक रही",
        []
    ),
    (
        "नाति आंगन में गेंद से खेल रहा था। वह तितली देखकर पीछे भागा। दादा जी ने उसे पकड़ा।",
        "नाति चौंतरा मा गेंद सेती खेलणु छौ। उ पुतळि देखिक पिछाड़ी भागि। दादा जी न वैतैं धरि।",
        "nāti chauṃtarā mā geṃd setī khelaṇu chhau. u putaḷi dekhik pichhāṛī bhāgi. dādā jī na vaitaiṃ dhari.",
        "na-ti chaun-t-ra ma gend se-ti khel-nu chhau. u put-li dekh-ik pi-chha-di bha-gi. da-da ji na vai-tain dha-ri",
        "नाति=नाती | गेंद सेती खेलणु छौ=गेंद से खेल रहा था | पुतळि देखिक भागि=तितली देखकर भागा | दादा जी न धरि=दादा जी ने पकड़ा",
        []
    ),
    (
        "छोटा बालक खेलते-खेलते थक गया। वह चारपाई पर लेटकर सो गया। माँ ने उस पर चादर डाल दी।",
        "छोटु नौनु खेलदा-खेलदा थकि गे। उ खट्वा पर लेटिक सोइ गे। ब्वै न वैपर चद्दर हाळि।",
        "chhoṭu naunu kheladā-kheladā thaki ge. u khaṭvā par leṭik soi ge. bwai na vaipar chaddar hāḷi.",
        "chho-tu nau-nu khel-da khel-da tha-ki ge. u khat-va par le-tik so-i ge. bwai na vai-par chad-dar ha-li",
        "छोटु नौनु=छोटा बालक | थकि गे=थक गया | खट्वा पर सोइ गे=चारपाई पर सो गया | ब्वै न चद्दर हाळि=माँ ने चादर डाली",
        []
    ),
    (
        "बुबा सुबह की धूप में पैदल चले। नाति भी उनके साथ तेजी से चला। दोनों मंदिर तक पहुंचे।",
        "बुबा सबेर कि घाम मा पैंदल चलिन। नाति भि उनका दगड़ि छिटु चलि। दुब्यों मंदर तकि पुँछिन।",
        "bubā saber ki ghām mā paiṃdal chalin. nāti bhi unakā dagaṛi chhiṭu chali. dubyoṃ maṃdar taki puṃchhin.",
        "bu-ba sa-ber ki gham ma pain-dal cha-lin. na-ti bhi un-ka dag-di chhi-tu cha-li. dub-yon man-dar ta-ki pun-chhin",
        "बुबा चलिन=पिता जी चले | नाति दगड़ि चलि=नाती साथ चला | मंदर तकि पुँछिन=मंदिर तक पहुंचे",
        []
    ),
    (
        "बिल्ली को देखकर चूहा तेजी से भागा। वह दीवार के छेद में घुस गया। बिल्ली बाहर ही देखती रह गई।",
        "ब्याळि तैं देखिक मूसो तेज भागि। उ भीत का दुमड़ा मा पैठि गे। ब्याळि बैरा ही हेरणी रै गे।",
        "byāḷi taiṃ dekhik mūso tej bhāgi. u bhīt kā dumaṛā mā paiṭhi ge. byāḷi bairā hī heraṇī rai ge.",
        "bya-li tain dekh-ik mu-so tej bha-gi. u bhit ka dum-da ma pai-thi ge. bya-li bai-ra hi her-ni rai ge",
        "ब्याळि तैं देखिक=बिल्ली को देखकर | मूसो भागि=चूहा भागा | भीत मा पैठि गे=दीवार में घुस गया | हेरणी रै गे=देखती रह गई",
        []
    ),
    (
        "दादी ने बाड़ी में ककड़ी की बेल लगाई। उन्होंने उसमें पानी दिया। अब उसमें पीले फूल खिले हैं।",
        "दादी न बाड़ी मा कांकड़ि कि बेळ लगै। उन वामा पाणी हाळि। अब वामा प्यूळा फूल खिल्यां छन।",
        "dādī na bāṛī mā kāṃkaṛi ki beḷ lagai. un vāmā pāṇī hāḷi. aba vāmā pyūḷā phūl khilyāṃ chhan.",
        "da-di na ba-di ma kan-kdi ki bel la-gai. un va-ma pa-ni ha-li. ab va-ma pyu-la fhul khil-yan chhan",
        "दादी न बाड़ी मा=दादी ने बाड़ी में | बेळ लगै=बेल लगाई | पाणी हाळि=पानी डाला | प्यूळा फूल खिल्यां छन=पीले फूल खिले हैं",
        []
    ),
    (
        "नानी ने सिलबट्टे पर पहाड़ी लूण पीसा। उसमें जीरा और लहसुन मिलाया। उसकी महक से भूख बढ़ गई।",
        "नानी न सिळ पर पहाड़ी लूण पीसि। वामा जीरु अर लसण मिलै। वैकि बास बटि भूख बढ़ि गे।",
        "nānī na siḷ par pahāṛī lūṇ pīsi. vāmā jīru ar lasaṇ milai. vaiki bās baṭi bhūkh baṛhi ge.",
        "na-ni na sil par pa-ha-di lun pi-si. va-ma ji-ru ar la-san mi-lai. vai-ki bas ba-ti bhukh bad-hi ge",
        "नानी न लूण पीसि=नानी ने नमक पीसा | जीरु अर लसण मिलै=जीरा और लहसुन मिलाया | भूख बढ़ि गे=भूख बढ़ गई",
        []
    ),
    (
        "दाजु बाजार से नई किताब लाए। उन्होंने मेज पर दीया रखा। फिर वे देर रात तक पढ़ते रहे।",
        "दाजु बजार बटि नयि पोथी ल्हैन। उन मेज पर दीयो राखि। फिर वे देर रात तकि पढ़दा रैन।",
        "dāju bajār baṭi nayi pothī lhain. un mej par dīyo rākhi. phir ve der rāt taki paṛhadā rain.",
        "da-ju ba-jar ba-ti na-yi po-thi lhain. un mej par di-yo rak-hi. phir ve der rat ta-ki padh-da rain",
        "दाजु पोथी ल्हैन=बड़े भाई किताब लाए | दीयो राखि=दीया रखा | पढ़दा रैन=पढ़ते रहे",
        []
    ),
    (
        "काका जंगल से सूखी लकड़ियां लाए। उन्होंने आंगन में गट्ठर रखा। फिर उन्होंने कुल्हाड़ी से फाड़े किए।",
        "काका बण बटि सुखि लकुड़ि ल्हैन। उन चौंतरा मा भारी गठड़ी राखी। फिर उन कुल्हाड़ी सेती चीरा करिन।",
        "kākā baṇ baṭi sukhi lakuṛi lhain. un chauṃtarā mā bhārī gaṭhṛī rākhī. phir un kulhāṛī setī chīrā karin.",
        "ka-ka ban ba-ti suk-hi la-kud-i lhain. un chaun-t-ra ma bha-ri gath-di rak-hi. phir un kul-ha-di se-ti chi-ra ka-rin",
        "काका लकुड़ि ल्हैन=चाचा लकड़ियां लाए | गठड़ी राखी=गट्ठर रखा | चीरा करिन=फाड़े किए",
        []
    ),
    (
        "ज्वाँई जी के लिए खीर बनी। सास ने चांदी के कटोरे में परोसी। सबने बड़े चाव से खाई।",
        "ज्वाँई जी खातिर खीर बणि। सासु न चांदी कि कौळी मा परोस। सब्यों न खूब स्वाद सेती खै।",
        "jwāṃī jī khātir khīr baṇi. sāsu na chāṃdī ki kauḷī mā parosa. sabyoṃ na khūb svād setī khai.",
        "jwain ji kha-tir khir ba-ni. sa-su na chan-di ki kau-li ma pa-ros. sab-yon na khub swad se-ti khai",
        "ज्वाँई जी खातिर=दामाद हेतु | खीर बणि=खीर बनी | कौळी मा परोस=कटोरे में परोसी | स्वाद सेती खै=चाव से खाई",
        []
    ),

    # 21-35: Family interactions, male & female subjects (बुबा, ब्वै, दाजु, भुली, काकी, भै)
    (
        "बुबा ने सुबह गाय को पानी पिलाया। फिर वे बाड़ी की ओर चले। वहां उन्होंने क्यारियां ठीक कीं।",
        "बुबा न सबेर गौ तैं पाणी प्याई। फिर वे बाड़ी तरफ चलिन। वख उन क्यारी ठीक करिन।",
        "bubā na saber gau taiṃ pāṇī pyāī. phir ve bāṛī taraph chalin. vakha un kyārī ṭhīk karin.",
        "bu-ba na sa-ber gau tain pa-ni pya-i. phir ve ba-di ta-raf cha-lin. vakh un kya-ri thik ka-rin",
        "बुबा न पाणी प्याई=पिता जी ने पानी पिलाया | बाड़ी तरफ चलिन=बाड़ी की ओर चले | क्यारी ठीक करिन=क्यारियां ठीक कीं",
        []
    ),
    (
        "ब्वै ने चूल्हे पर दाल पकाई। उसने गर्म रोटियां बनाईं। सबने बैठकर आनंद से खाना खाया।",
        "ब्वै न चुल्हा पर दाळ रंधि। वैन ताति रोटियां बणैन। सब्यों न बैठिक आराम सेती खाणु खै।",
        "bwai na chulhā par dāḷ raṃdhi. vain tāti roṭiyāṃ baṇain. sabyoṃ na baiṭhik ārām setī khāṇu khai.",
        "bwai na chul-ha par dal ran-dhi. vain ta-ti rot-i-yan ba-nain. sab-yon na bai-thik a-ram se-ti kha-nu khai",
        "ब्वै न दाळ रंधि=माँ ने दाल पकाई | ताति रोटियां बणैन=गर्म रोटियां बनाईं | खाणु खै=खाना खाया",
        []
    ),
    (
        "भै ने नदी में छलांग लगाई। उसने तैरकर दूसरा किनारा छुआ। सब साथी ताली बजाने लगे।",
        "भै न गधेरा मा फांद मारी। वैन पौड़ीक दूसरु कांठो छुए। सप्पै संगी ताळी बजौण बैठिन।",
        "bhai na gadherā mā phāṃd mārī. vain pauṛīk dūsuru kāṃṭho chhue. sappai saṃgī tāḷī bajauṇ baiṭhin.",
        "bhai na gad-he-ra ma fand ma-ri. vain pau-dik du-su-ru kan-tho chhu-e. sap-pai san-gi ta-li ba-jaun bai-thin",
        "भै न फांद मारी=भाई ने छलांग लगाई | पौड़ीक कांठो छुए=तैरकर किनारा छुआ | ताळी बजौण बैठिन=ताली बजाने लगे",
        []
    ),
    (
        "भुली ने गुड़िया के नए कपड़े सिले। उसने उसे पालने में सुलाया। वह खुद भी बगल में लेट गई।",
        "भुली न कठपुतळि का नया कपड़ा सींन। वैन वैतैं हिंडोळा मा सुतै। उ खुद भि दगड़ि लेटी गे।",
        "bhulī na kaṭhaputaḷi kā nayā kapaṛā sīṃna. vain vaitaiṃ hiṃḍoḷā mā sutai. u khud bhi dagaṛi leṭī ge.",
        "bhu-li na kath-put-li ka na-ya kap-da sin. vain vai-tain hin-do-la ma su-tai. u khud bhi dag-di le-ti ge",
        "भुली न कपड़ा सींन=बहन ने कपड़े सिले | हिंडोळा मा सुतै=पालने में सुलाया | दगड़ि लेटी गे=बगल में लेट गई",
        []
    ),
    (
        "काका ने पुरानी टोकरी की मरम्मत की। उन्होंने बांस की तीलियां छांटीं। टोकरी बिल्कुल नई जैसी बन गई।",
        "काका न पुराणि डळिया कि मरम्मत करि। उन रिंगाळ कि सींक छांटिन। डळिया सुबे नयि जनि बणि गे।",
        "kākā na purāṇi ḍaḷiyā ki marammat kari. un riṃgāḷ ki sīṃk chhāṃṭin. ḍaḷiyā sube nayi jani baṇi ge.",
        "ka-ka na pu-ra-ni da-li-ya ki ma-ram-mat ka-ri. un rin-gal ki sink chhan-tin. da-li-ya su-be na-yi ja-ni ba-ni ge",
        "काका न मरम्मत करि=चाचा ने मरम्मत की | सींक छांटिन=तीलियां छांटीं | नयि जनि बणि गे=नई जैसी बन गई",
        []
    ),
    (
        "काकी ने छत पर उड़द की दाल सुखाई। बंदरों को भगाने के लिए डंडा रखा। शाम को दाल अंदर समेटी।",
        "काकी न छात पर उरद कि दाळ सुकै। बानरों तैं धमौण खातिर डण्डो राखि। संज्या तैं दाळ भितर बटोरी।",
        "kākī na chhāt par urad ki dāḷ sukai. bānaroṃ taiṃ dhamauṇ khātir ḍaṇḍo rākhi. saṃjyā taiṃ dāḷ bhitar baṭorī.",
        "ka-ki na chhat par u-rad ki dal su-kai. ban-ron tain dha-maun kha-tir dan-do rak-hi. sanj-ya tain dal bhi-tar ba-to-ri",
        "काकी न दाळ सुकै=चाची ने दाल सुखाई | डण्डो राखि=डंडा रखा | दाळ भितर बटोरी=दाल अंदर समेटी",
        []
    ),
    (
        "दाजु ने खेत में हल चलाया। बैल धूप में थक गए। तब उन्होंने बैलों को छांव में बांधा।",
        "दाजु न सारि मा हळ जोत्यो। बळद घाम मा थकि गैन। तब उन बळदों तैं छौं मा बाँधि।",
        "dāju na sāri mā haḷ jotyo. baḷad ghām mā thaki gain. taba un baḷadoṃ taiṃ chhauṃ mā bām̐dhi.",
        "da-ju na sa-ri ma hal jot-yo. bal-ad gham ma tha-ki gain. tab un bal-don tain chhaun ma ban-dhi",
        "दाजु न हळ जोत्यो=बड़े भाई ने हल चलाया | बळद थकि गैन=बैल थक गए | छौं मा बाँधि=छांव में बांधा",
        []
    ),
    (
        "नाना जी ने बाग से मीठे सेब तोड़े। उन्होंने नाति को दो बड़े सेब दिए। नाति खुशी से दौड़ा।",
        "नाना जी न बगैचा बटि मीठा सेब तोड़िन। उन नाति तैं दुई ठुला सेब दीन। नाति खुशी सेती भागि।",
        "nānā jī na bagaichā baṭi mīṭhā seb toṛin. un nāti taiṃ duī ṭhulā seb dīn. nāti khuśī setī bhāgi.",
        "na-na ji na ba-gai-cha ba-ti mi-tha seb tod-in. un na-ti tain du-i thu-la seb din. na-ti khu-shi se-ti bha-gi",
        "नाना जी न सेब तोड़िन=नाना जी ने सेब तोड़े | नाति तैं सेब दीन=नाती को सेब दिए | नाति भागि=नाती दौड़ा",
        []
    ),
    (
        "दादी ने पुराने संदूक से ऊनी चादर निकाली। उन्होंने धूप में डाली। फिर शाम को झाड़कर मोड़ी।",
        "दादी न पुराणा संदूक बटि ऊनी चद्दर निकाळि। उन घाम मा पसरी। फिर संज्या तैं झटकि समेटी।",
        "dādī na purāṇā saṃdūk baṭi ūnī chaddar nikāḷi. un ghām mā pasarī. phir saṃjyā taiṃ jhaṭaki sameṭī.",
        "da-di na pu-ra-na san-duk ba-ti u-ni chad-dar ni-ka-li. un gham ma pas-ri. phir sanj-ya tain jhat-ki sa-me-ti",
        "दादी न चद्दर निकाळि=दादी ने चादर निकाली | घाम मा पसरी=धूप में फैलाई | झटकि समेटी=झाड़कर समेटी",
        []
    ),
    (
        "लड़के ने पहाड़ की पगडंडी पकड़ी। वह तेजी से ऊपर चढ़ा। शिखर पर पहुंचकर उसने जोर से सीटी बजाई।",
        "नौनु न डांडा कि पैंडी पकड़ी। उ छिटु मथि चढ़ि गे। धार पर पुँछिक वैन जोर सेती सीटी बजै।",
        "naunu na ḍāṃḍā ki paiṃḍī pakaṛī. u chhiṭu mathi chaṛhi ge. dhār par puṃchhik vain jor setī sīṭī bajai.",
        "nau-nu na dan-da ki pain-di pak-di. u chhi-tu ma-thi chad-hi ge. dhar par pun-chhik vain jor se-ti si-ti ba-jai",
        "नौनु न पैंडी पकड़ी=लड़के ने पगडंडी पकड़ी | मथि चढ़ि गे=ऊपर चढ़ गया | सीटी बजै=सीटी बजाई",
        []
    ),
    (
        "लड़की ने जंगल से बुरांश के फूल चुने। उसने घर आकर शरबत बनाया। सबने वह मीठा शरबत पिया।",
        "नौनि न बण बटि बुरांस का फूल चुनिन। वैन घौर ऐक शरबत बणै। सब्यों न उ मीठु पाणी पी।",
        "naunī na baṇ baṭi burāṃs kā phūl chunin. vain ghaur aik śarabat baṇai. sabyoṃ na u mīṭhu pāṇī pī.",
        "nau-ni na ban ba-ti bu-rans ka fhul chu-nin. vain ghaur aik shar-bat ba-nai. sab-yon na u mi-thu pa-ni pi",
        "नौनि न फूल चुनिन=लड़की ने फूल चुने | शरबत बणै=शरबत बनाया | मीठु पाणी पी=मीठा शरबत पिया",
        []
    ),
    (
        "दामाद जी ने ससुर के लिए गर्म शाल खरीदी। उन्होंने प्रेम से उन्हें भेंट की। ससुर बहुत प्रसन्न हुए।",
        "ज्वाँई जी न ससुर खातिर ताति शाळ बिसै। उन मया सेती उनतैं भेंट करि। ससुर खूब राजी ह्वेन।",
        "jwāṃī jī na sasur khātir tāti śāḷ bisai. un mayā setī unataiṃ bheṃṭ kari. sasur khūb rājī hwena.",
        "jwain ji na sa-sur kha-tir ta-ti shal bi-sai. un ma-ya se-ti un-tain bhent ka-ri. sa-sur khub ra-ji hwen",
        "ज्वाँई जी न शाळ बिसै=दामाद ने शाल खरीदी | भेंट करि=भेंट की | ससुर खूब राजी ह्वेन=ससुर बहुत प्रसन्न हुए",
        []
    ),
    (
        "नाति ने स्कूल का बस्ता खोला। उसने सुंदर चित्र बनाया। दादी ने देखकर उसका माथा चूमा।",
        "नाति न इस्कूल कु थैलो खोलि। वैन बांकु नकसो बणै। दादी न देखिक वैकु मुंड चूम्यो।",
        "nāti na iskūl ku thailo kholi. vain bāṃku nakaso baṇai. dādī na dekhik vaiku muṃḍ chūmyo.",
        "na-ti na is-kul ku thai-lo kho-li. vain ban-ku nak-so ba-nai. da-di na dekh-ik vai-ku mund chum-yo",
        "नाति न थैलो खोलि=नाती ने बस्ता खोला | नकसो बणै=चित्र बनाया | मुंड चूम्यो=माथा चूमा",
        []
    ),
    (
        "आदमी दिन भर मजदूरी करके लौटा। उसने हाथ-मुंह धोया। फिर वह खाट पर गिरते ही सो गया।",
        "मनखि दिन भर मजूरी करिक बौड़ि। वैन हाथ-मुख धोइन। फिर उ खाट पर पौड़दा ही सोइ गे।",
        "manakhi din bhar majūrī karik bauṛi. vain hāth-mukh dhoin. phir u khāṭ par pauṛadā hī soi ge.",
        "man-khi din bhar ma-ju-ri ka-rik baud-i. vain hath mukh dho-in. phir u khat par paud-da hi so-i ge",
        "मनखि बौड़ि=आदमी लौटा | हाथ-मुख धोइन=हाथ-मुंह धोया | खाट पर सोइ गे=खाट पर सो गया",
        []
    ),
    (
        "औरत ने गाय को सानी खिलाई। उसने बछड़े को प्यार से सहलाया। फिर वह बाड़ी में निराई करने चली।",
        "महिला न गौ तैं सानी ख्वालै। वैन बाछा तैं मया सेती पुचकारि। फिर उ बाड़ी मा गोड़ाई करण चलि।",
        "mahilā na gau taiṃ sānī khwālai. vain bāchhā taiṃ mayā setī puchakāri. phir u bāṛī mā goṛāī karaṇ chali.",
        "ma-hi-la na gau tain sa-ni khwa-lai. vain ba-chha tain ma-ya se-ti puch-ka-ri. phir u ba-di ma god-a-i ka-ran cha-li",
        "महिला न गौ तैं ख्वालै=औरत ने गाय को खिलाया | पुचकारि=सहलाया | बाड़ी मा चलि=बाड़ी में चली",
        []
    ),

    # 36-50: More diverse family routines (3-sentence mini-narratives)
    (
        "चाचा ने आंगन में नया तख्त रखा। शाम को सब वहां बैठे। सबने पुरानी बातें याद कीं।",
        "काका न चौंतरा मा नयु तखत बिछै। संज्या बखत सब वख बैठिन। सब्यों न पुराणि बाथुं चेत करिन।",
        "kākā na chauṃtarā mā nayu takhat bichhai. saṃjyā bakhat sab vakha baiṭhin. sabyoṃ na purāṇi bāthuṃ chet karin.",
        "ka-ka na chaun-t-ra ma na-yu takh-at bichh-ai. sanj-ya bak-hat sab vakh bai-thin. sab-yon na pu-ra-ni ba-thun chet ka-rin",
        "काका न तखत बिछै=चाचा ने तख्त रखा | सब बैठिन=सब बैठे | पुराणि बाथुं चेत करिन=पुरानी बातें याद कीं",
        []
    ),
    (
        "चाची ने मटके में ठंडा पानी भरा। उसने पथिक को पानी का लोटा दिया। पथिक ने उसे दुआ दी।",
        "काकी न घड़ा मा ठाण्डु पाणी भरि। वैन बटोही तैं लोटो पाणी दी। बटोही न वैतैं असीस दीन।",
        "kākī na ghaṛā mā ṭhāṇḍu pāṇī bhari. vain baṭohī taiṃ loṭo pāṇī dī. baṭohī na vaitaiṃ asīs dīn.",
        "ka-ki na gha-da ma than-du pa-ni bha-ri. vain ba-to-hi tain lo-to pa-ni di. ba-to-hi na vai-tain a-sis din",
        "काकी न पाणी भरि=चाची ने पानी भरा | बटोही तैं दी=यात्री को दिया | असीस दीन=दुआ दी",
        []
    ),
    (
        "दाजु ने लकड़ी की सुंदर कुर्सी बनाई। उन्होंने उस पर पॉलिश लगाई। कुर्सी चमकने लगी।",
        "दाजु न काठ कि बांकि कुरसी बणै। उन वैपर बारनिश लगै। कुरसी लचकाण बैठि गे।",
        "dāju na kāṭh ki bāṃki kurasī baṇai. un vaipar bāraniś lagai. kurasī lachakāṇ baiṭhi ge.",
        "da-ju na kath ki ban-ki kur-si ba-nai. un vai-par bar-nish la-gai. kur-si lach-kan bai-thi ge",
        "दाजु न कुरसी बणै=बड़े भाई ने कुर्सी बनाई | बारनिश लगै=पॉलिश लगाई | लचकाण बैठि गे=चमकने लगी",
        []
    ),
    (
        "भुली ने सवेरे बालों में तेल लगाया। उसने दो चोटियां गूंथीं। फिर वह बस्ता उठाकर स्कूल चली।",
        "भुली न सबेर सैंणा मा तेल लगै। वैन दुई चोटि गुंथिन। फिर उ थैलो ल्हिक इस्कूल चलि।",
        "bhulī na saber saiṃṇā mā tel lagai. vain duī choṭi guṃthin. phir u thailo lhik iskūl chali.",
        "bhu-li na sa-ber sain-na ma tel la-gai. vain du-i cho-ti gun-thin. phir u thai-lo lhik is-kul cha-li",
        "भुली न तेल लगै=बहन ने तेल लगाया | चोटि गुंथिन=चोटियां गूंथीं | इस्कूल चलि=स्कूल चली",
        []
    ),
    (
        "बुबा ने अखरोट के पेड़ की छंटाई की। उन्होंने सूखी टहनियां काटीं। अब पेड़ पर नए पत्ते आएंगे।",
        "बुबा न अखरोट का रूख कि छांट-कांट करि। उन सुखि डाळियां काटिन। अब रूख पर नया पाथ ऐंला।",
        "bubā na akharoṭ kā rūkh ki chhāṃṭ-kāṃṭ kari. un sukhi ḍāḷiyāṃ kāṭin. aba rūkh par nayā pāth aiṃlā.",
        "bu-ba na akh-rot ka rukh ki chhant-kant ka-ri. un suk-hi da-li-yan ka-tin. ab rukh par na-ya path ain-la",
        "बुबा न छांट-कांट करि=पिता जी ने छंटाई की | सुखि डाळियां काटिन=सूखी टहनियां काटीं | नया पाथ ऐंला=नए पत्ते आएंगे",
        []
    ),
    (
        "ब्वै ने मक्की के दाने भूने। उसने बच्चों को कटोरी में दिए। सबने चबाकर खाए।",
        "ब्वै न मुंगरी का दाणा भुंजिन। वैन नौनि-नौनों तैं कौळी मा दीन। सब्यों न चबाईक खैन।",
        "bwai na muṃgarī kā dāṇā bhuṃjin. vain nauni-naunoṃ taiṃ kauḷī mā dīn. sabyoṃ na chabāīk khain.",
        "bwai na mun-g-ri ka da-na bhun-jin. vain nau-ni-nau-non tain kau-li ma din. sab-yon na cha-ba-ik khain",
        "ब्वै न मुंगरी भुंजिन=माँ ने मक्का भूनी | कौळी मा दीन=कटोरी में दिए | चबाईक खैन=चबाकर खाए",
        []
    ),
    (
        "भै ने बांसुरी बजाई। सुर सुनकर गायें पास आ गईं। शाम का मौसम सुहावना हो गया।",
        "भै न मुरळि फूंकी। सुर सुणिक गाईं नेड़े ऐ गैन। संज्या कु मौसम रसीलो ह्वे गे।",
        "bhai na muraḷi phūṃkī. sur suṇik gāīṃ neṛe ai gain. saṃjyā ku mausam rasīlo hwe ge.",
        "bhai na mur-li fhun-ki. sur sun-ik ga-in ne-de ai gain. sanj-ya ku mau-sam ra-si-lo hwe ge",
        "भै न मुरळि फूंकी=भाई ने बांसुरी बजाई | गाईं नेड़े ऐ गैन=गायें पास आ गईं | मौसम रसीलो ह्वे गे=मौसम सुहावना हो गया",
        []
    ),
    (
        "नाना जी ने पुराना छाता निकाला। उन्होंने उसकी तीलियां सुधारीं। बारिश में वह बहुत काम आया।",
        "नाना जी न पुराणी छतरी निकाळि। उन वैकि तीळियां ठीक करिन। बरखा मा उ खूब काम ऐ।",
        "nānā jī na purāṇī chhatarī nikāḷi. un vaiki tīḷiyāṃ ṭhīk karin. barakhā mā u khūb kām ai.",
        "na-na ji na pu-ra-ni chhat-ri ni-ka-li. un vai-ki ti-li-yan thik ka-rin. bar-kha ma u khub kam ai",
        "नाना जी न छतरी निकाळि=नाना जी ने छाता निकाला | तीळियां ठीक करिन=तीलियां सुधारीं | बरखा मा काम ऐ=बारिश में काम आया",
        []
    ),
    (
        "दादी ने मिट्टी के दीये धोए। उन्होंने उनमें सरसों का तेल डाला। फिर बत्तियां सजाईं।",
        "दादी न माटि का दिया धोइन। उन वों मा सरसों कु तेल हाळि। फिर बाति सजैन।",
        "dādī na māṭi kā diyā dhoin. un voṃ mā sarasoṃ ku tel hāḷi. phir bāti sajain.",
        "da-di na ma-ti ka di-ya dho-in. un von ma sar-son ku tel ha-li. phir ba-ti sa-jain",
        "दादी न दिया धोइन=दादी ने दीये धोए | तेल हाळि=तेल डाला | बाति सजैन=बत्तियां सजाईं",
        []
    ),
    (
        "कुत्ते ने अजनबी को देखा। वह जोर से भौंका। अजनबी डरकर पीछे हटा।",
        "कुकुर न अणजाण मनखि देखि। उ जोर सेती भुक्यो। अणजाण डरिक पिछाड़ी हटि गे।",
        "kukura na aṇajāṇ manakhi dekhi. u jor setī bhukyo. aṇajāṇ ḍarik pichhāṛī haṭi ge.",
        "ku-kur na an-jan man-khi dek-hi. u jor se-ti bhuk-yo. an-jan da-rik pi-chha-di ha-ti ge",
        "कुकुर न देखि=कुत्ते ने देखा | जोर सेती भुक्यो=जोर से भौंका | पिछाड़ी हटि गे=पीछे हट गया",
        []
    ),
    (
        "बिल्ली छत पर चढ़ी। उसने कबूतर को पकड़ना चाहा। कबूतर फड़फड़ा कर उड़ गया।",
        "ब्याळि छज्या पर चढ़ि। वैन परेवा तैं पकड़ण चह्वै। परेवा फुर्र करिक उड़ि गे।",
        "byāḷi chhajyā par chaṛhi. vain parevā taiṃ pakaṛaṇ chahwai. parevā phurr karik uṛi ge.",
        "bya-li chhaj-ya par chad-hi. vain pa-re-va tain pak-dan chah-wai. pa-re-va furr ka-rik ud-i ge",
        "ब्याळि चढ़ि=बिल्ली चढ़ी | परेवा तैं पकड़ण चह्वै=कबूतर पकड़ना चाहा | उड़ि गे=उड़ गया",
        []
    ),
    (
        "ज्वाँई जी ने ससुराल में नया कमरा देखा। उन्होंने खिड़की से पहाड़ निहारे। दृश्य बहुत मनमोहक लगा।",
        "ज्वाँई जी न सौरास मा नयु कमरो देखि। उन मोरी बटि डांडा हेरिन। नजारो खूब मनभावण लागि।",
        "jwāṃī jī na saurās mā nayu kamaro dekhi. un morī baṭi ḍāṃḍā herin. najāro khūb manabhāvaṇ lāgi.",
        "jwain ji na sau-ras ma na-yu kam-ro dek-hi. un mo-ri ba-ti dan-da he-rin. na-ja-ro khub man-bha-van la-gi",
        "ज्वाँई जी न कमरो देखि=दामाद ने कमरा देखा | डांडा हेरिन=पहाड़ देखे | मनभावण लागि=मनमोहक लगा",
        []
    ),
    (
        "नाति ने दादा जी की लाठी पकड़ी। वह धीरे-धीरे आगे चला। दादा जी पीछे-पीछे मुस्कुराए।",
        "नाति न दादा जी कि सोंटी थमी। उ हळु-हळु अगाड़ी चलि। दादा जी पिछाड़ी मुस्केन।",
        "nāti na dādā jī ki soṃṭī thamī. u haḷu-haḷu agāṛī chali. dādā jī pichhāṛī muskain.",
        "na-ti na da-da ji ki son-ti tha-mi. u ha-lu-ha-lu a-ga-di cha-li. da-da ji pi-chha-di mus-kain",
        "नाति न सोंटी थमी=नाती ने लाठी पकड़ी | हळु चलि=धीरे चला | दादा जी मुस्केन=दादा जी मुस्कुराए",
        []
    ),
    (
        "माँ ने बाड़ी में पहाड़ी लूण और धनिया बोया। उसने हर सुबह पानी सींचा। हरी पत्तियां निकल आईं।",
        "ब्वै न बाड़ी मा पहाड़ी लूण अर धनियाँ बोइ। वैन हर सबेर पाणी सिंचि। हरयी पात निकळि ऐन।",
        "bwai na bāṛī mā pahāṛī lūṇ ar dhaniyām̐ boi. vain har saber pāṇī siṃchi. harayī pāt nikaḷi ain.",
        "bwai na ba-di ma pa-ha-di lun ar dha-ni-yan bo-i. vain har sa-ber pa-ni sin-chi. har-yi pat ni-kli ain",
        "ब्वै न धनियाँ बोइ=माँ ने धनिया बोया | पाणी सिंचि=पानी सींचा | पात निकळि ऐन=पत्तियां निकल आईं",
        []
    ),
    (
        "पिता जी ने बाजार से नमक और गुड़ खरीदा। उन्होंने झोले में सामान भरा। फिर वे घर की ओर चले।",
        "बुबा न बजार बटि लूण अर गुड़ बिसै। उन थैला मा सप्पै सामान भरिन। फिर वे घौर तरफ चलिन।",
        "bubā na bajār baṭi lūṇ ar guṛ bisai. un thailā mā sappai sāmān bharin. phir ve ghaur taraph chalin.",
        "bu-ba na ba-jar ba-ti lun ar gud bi-sai. un thai-la ma sap-pai sa-man bha-rin. phir ve ghaur ta-raf cha-lin",
        "बुबा न सामान बिसै=पिता जी ने सामान खरीदा | थैला मा भरिन=झोले में भरा | घौर तरफ चलिन=घर की ओर चले",
        []
    ),

    # 51-65: Rich family narratives with activities, tools, nature
    (
        "बड़ी बहन ने तांबे की गागर मांजकर चमकाई। वह नौले से ताजा पानी भर लाई। पानी बहुत ठंडा था।",
        "दिदी न तामा कि गागरी माँजिक चमके। उ नौळा बटि तजो पाणी भरिक ल्है। पाणी खूब ठाण्डु छौ।",
        "didī na tāmā ki gāgarī māṃjik chamake. u nauḷā baṭi tajo pāṇī bharik lhai. pāṇī khūb ṭhāṇḍu chhau.",
        "di-di na ta-ma ki ga-g-ri man-jik cham-ke. u nau-la ba-ti ta-jo pa-ni bha-rik lhai. pa-ni khub than-du chhau",
        "दिदी न गागरी माँजि=दीदी ने गागर मांजी | नौळा बटि पाणी ल्है=नौले से पानी लाई | पाणी ठाण्डु छौ=पानी ठंडा था",
        []
    ),
    (
        "छोटे भाई ने छत पर पतंग उड़ाई। हवा तेज चली। पतंग बादलों की ओर उड़ गई।",
        "भै न छज्या पर कनकौआ उड़ै। हवा बगत तेज चलि। पतंग बादुळों तरफ उड़ि गे।",
        "bhai na chhajyā par kanakauā uṛai. havā bagat tej chali. pataṃg bāduḷoṃ taraph uṛi ge.",
        "bhai na chhaj-ya par kan-kau-a u-dai. ha-va ba-gat tej cha-li. pa-tang ba-du-lon ta-raf ud-i ge",
        "भै न कनकौआ उड़ै=भाई ने पतंग उड़ाई | हवा तेज चलि=हवा तेज चली | उड़ि गे=उड़ गई",
        []
    ),
    (
        "चाचा ने बाड़ी में ककड़ी की नई पौध लगाई। उन्होंने बांस की खपच्चियां गाड़ीं। पौधों को सहारा मिला।",
        "काका न बाड़ी मा कांकड़ि कि नयि पौध लगै। उन रिंगाळ कि सींक रोड़िन। बिरवों तैं आसरो मिलि।",
        "kākā na bāṛī mā kāṃkaṛi ki nayi paudh lagai. un riṃgāḷ ki sīṃk roṛin. biravoṃ taiṃ āsaro mili.",
        "ka-ka na ba-di ma kan-kdi ki na-yi pau-dh la-gai. un rin-gal ki sink rod-in. bir-von tain as-ro mi-li",
        "काका न पौध लगै=चाचा ने पौध लगाई | सींक रोड़िन=खपच्चियां गाड़ीं | आसरो मिलि=सहारा मिला",
        []
    ),
    (
        "चाची ने मट्ठा बिलोया। मथानी से मक्खन ऊपर आ गया। उन्होंने मक्खन कटोरी में निकाला।",
        "काकी न छाछ रीड़ि। मथण्या सेती नौणी मथि ऐ गे। उन नौणी कौळी मा निकाळि।",
        "kākī na chhāchh rīṛi. mathaṇyā setī nauṇī mathi ai ge. un nauṇī kauḷī mā nikāḷi.",
        "ka-ki na chhachh rid-i. ma-than-ya se-ti nau-ni ma-thi ai ge. un nau-ni kau-li ma ni-ka-li",
        "काकी न छाछ रीड़ि=चाची ने मट्ठा बिलोया | नौणी मथि ऐ गे=मक्खन ऊपर आया | नौणी निकाळि=मक्खन निकाला",
        []
    ),
    (
        "दाजु ने लकड़ी की सीढ़ी बनाई। उन्होंने दीवार से सटाकर लगाई। फिर वे छत पर चढ़ गए।",
        "दाजु न काठ कि पैड़ी बणै। उन भीत दगड़ि सटाक लगै। फिर वे छात पर चढ़ि गैन।",
        "dāju na kāṭh ki paiṛī baṇai. un bhīt dagaṛi saṭāk lagai. phir ve chhāt par chaṛhi gain.",
        "da-ju na kath ki pai-di ba-nai. un bhit dag-di sa-tak la-gai. phir ve chhat par chad-hi gain",
        "दाजु न पैड़ी बणै=बड़े भाई ने सीढ़ी बनाई | भीत दगड़ि लगै=दीवार से लगाई | छात पर चढ़ि गैन=छत पर चढ़ गए",
        []
    ),
    (
        "नाना जी ने धूप में बैठकर तंबाकू की हुक्की पी। उन्होंने नाति को पास बुलाया। फिर उसे एक पहेली सुनाई।",
        "नाना जी न घाम मा बैठिक तमाखु कि हुड़की पी। उन नाति तैं नेड़े बुलै। फिर वैतैं एक आंण सुणै।",
        "nānā jī na ghām mā baiṭhik tamākhu ki huṛakī pī. un nāti taiṃ neṛe bulai. phir vaitaiṃ ek āṃṇ suṇai.",
        "na-na ji na gham ma bai-thik ta-ma-khu ki hud-ki pi. un na-ti tain ne-de bu-lai. phir vai-tain ek an sun-ai",
        "नाना जी न हुड़की पी=नाना जी ने हुक्का पिया | नाति तैं बुलै=नाती को बुलाया | आंण सुणै=पहेली सुनाई",
        []
    ),
    (
        "दादी ने पुराने कपड़े की सुंदर रजाई बनाई। उसमें रुई भरी। ठंड के दिनों में वह बहुत गर्म रही।",
        "दादी न पुराणा कपड़ा कि बांकि सौड़ बणै। वामा कपास भरि। जाड़ा का दिन मा उ खूब ताति रै।",
        "dādī na purāṇā kapaṛā ki bāṃki sauṛ baṇai. vāmā kapās bhari. jāṛā kā dina mā u khūb tāti rai.",
        "da-di na pu-ra-na kap-da ki ban-ki saud ba-nai. va-ma ka-pas bha-ri. ja-da ka din ma u khub ta-ti rai",
        "दादी न सौड़ बणै=दादी ने रजाई बनाई | कपास भरि=रुई भरी | खूब ताति रै=खूब गर्म रही",
        []
    ),
    (
        "लड़के ने जंगल से चीड़ का लीसा इकट्ठा किया। उसने आग जलाने के लिए छिल्ले बनाए। शाम को चूल्हा आसानी से जला।",
        "नौनु न बण बटि कुळौं कु लीसो बटोरि। वैन आग सुलगौण खातिर छिल्ला बणैन। संज्या तैं चुल्हो सजिलै बळि।",
        "naunu na baṇ baṭi kuḷauṃ ku līso baṭori. vain āg sulagauṇ khātir chhillā baṇain. saṃjyā taiṃ chulho sajilai baḷi.",
        "nau-nu na ban ba-ti ku-laun ku li-so ba-to-ri. vain ag sul-gaun kha-tir chhil-la ba-nain. sanj-ya tain chul-ho sa-ji-lai ba-li",
        "नौनु न लीसो बटोरि=लड़के ने लीसा बटोरा | छिल्ला बणैन=छिल्ले बनाए | चुल्हो सजिलै बळि=चूल्हा आसानी से जला",
        []
    ),
    (
        "लड़की ने बाड़ी से ताजी राई तोड़ी। उसने सिल पर पहाड़ी लूण पीसा। फिर उसने स्वादिष्ट रायता बनाया।",
        "नौनि न बाड़ी बटि तजि राई तोड़ी। वैन सिळ पर पहाड़ी लूण पीसि। फिर वैन स्वादु झोइ बणै।",
        "naunī na bāṛī baṭi taji rāī toṛī. vain siḷ par pahāṛī lūṇ pīsi. phir vain svādu jhoi baṇai.",
        "nau-ni na ba-di ba-ti ta-ji ra-i tod-i. vain sil par pa-ha-di lun pi-si. phir vain swa-du jho-i ba-nai",
        "नौनि न राई तोड़ी=लड़की ने राई तोड़ी | लूण पीसि=नमक पीसा | झोइ बणै=रायता बनाया",
        []
    ),
    (
        "आदमी ने पहाड़ी रास्ते से भारी बोझ उठाया। वह धीरे-धीरे चढ़ाई चढ़ा। गांव पहुंचकर उसने चैन की सांस ली।",
        "मनखि न डांडा का बाटा बटि भारी बोझा उठै। उ हळु-हळु चढ़ाई चढ़ि। गाँव पुँछिक वैन सुख कि सांस ल्ही।",
        "manakhi na ḍāṃḍā kā bāṭā baṭi bhārī bojhā uṭhai. u haḷu-haḷu chaṛhāī chaṛhi. gāṃv puṃchhik vain sukh ki sāṃs lhī.",
        "man-khi na dan-da ka ba-ta ba-ti bha-ri boj-ha uth-ai. u ha-lu-ha-lu chad-ha-i chad-hi. ganv pun-chhik vain sukh ki sans lhi",
        "मनखि न बोझा उठै=आदमी ने बोझ उठाया | चढ़ाई चढ़ि=चढ़ाई चढ़ा | सांस ल्ही=सांस ली",
        []
    ),
    (
        "औरत ने गाय का गोबर लिपा। उसने दहलीज पर सुंदर मांडने बनाए। घर का मुख्य द्वार बहुत सुंदर दिखा।",
        "महिला न गौ कु गोबर लिप्यो। वैन द्यली पर बांका ऐपण बणैन। घौर कु मूल द्वार खूब बांकु दिखि।",
        "mahilā na gau ku gobar lipyo. vain dyalī par bāṃkā aipaṇ baṇain. ghaur ku mūl dvār khūb bāṃku dikhi.",
        "ma-hi-la na gau ku go-bar lip-yo. vain dya-li par ban-ka ai-pan ba-nain. ghaur ku mul dwar khub ban-ku dik-hi",
        "महिला न गोबर लिप्यो=औरत ने गोबर लीपा | ऐपण बणैन=मांडने बनाए | बांकु दिखि=सुंदर दिखा",
        []
    ),
    (
        "ज्वाँई जी के साथ पूरा परिवार यमुनोत्री गया। सबने मंदिर में दर्शन किए। यात्रा बहुत मंगलमय रही।",
        "ज्वाँई जी दगड़ि सप्पै कुटुंब यमुनोत्री गे। सब्यों न मंदर मा दर्शन करिन। जात्रा खूब मंगलमय रै।",
        "jwāṃī jī dagaṛi sappai kuṭuṃb yamunotrī ge. sabyoṃ na maṃdar mā darśan karin. jātrā khūb maṃgalamay rai.",
        "jwain ji dag-di sap-pai ku-tumb ya-mu-no-tri ge. sab-yon na man-dar ma dar-shan ka-rin. jat-ra khub man-gal-may rai",
        "ज्वाँई जी दगड़ि=दामाद के साथ | यमुनोत्री गे=यमुनोत्री गए | दर्शन करिन=दर्शन किए | जात्रा मंगलमय रै=यात्रा मंगलमय रही",
        [{"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}]
    ),
    (
        "नाति ने बिल्ली का बच्चा पाला। वह उसे कटोरी में दूध पिलाता था। बिल्ली का बच्चा उसके पीछे दौड़ता था।",
        "नाति न ब्याळि कु छांगरु पाल्यो। उ वैतैं कौळी मा दूध प्यांदो छौ। छांगरु वैका पिछाड़ी भागदो छौ।",
        "nāti na byāḷi ku chhāṃgaru pālyo. u vaitaiṃ kauḷī mā dūdh pyāṃdo chhau. chhāṃgaru vaikā pichhāṛī bhāgado chhau.",
        "na-ti na bya-li ku chhan-g-ru pal-yo. u vai-tain kau-li ma dudh pyan-do chhau. chhan-g-ru vai-ka pi-chha-di bhag-do chhau",
        "नाति न छांगरु पाल्यो=नाती ने बिल्ली का बच्चा पाला | दूध प्यांदो छौ=दूध पिलाता था | पिछाड़ी भागदो छौ=पीछे दौड़ता था",
        []
    ),
    (
        "सुनीता ने आंगन में मक्के के भुट्टे सुखाए। उसने चिड़ियों को भगाया। शाम को उसने भुट्टे बोरी में भरे।",
        "सुनीता न चौंतरा मा मुंगरी का घूघरी सुकैन। वैन चखों तैं धमै। संज्या तैं वैन मुंगरी कट्टा मा भरिन।",
        "sunītā na chauṃtarā mā muṃgarī kā ghūgharī sukain. vain chakhoṃ taiṃ dhamai. saṃjyā taiṃ vain muṃgarī kaṭṭā mā bharin.",
        "su-ni-ta na chaun-t-ra ma mun-g-ri ka ghugh-ri su-kain. vain cha-khon tain dha-mai. sanj-ya tain vain mun-g-ri kat-ta ma bha-rin",
        "सुनीता न सुकैन=सुनीता ने सुखाए | चखों तैं धमै=चिड़ियों को भगाया | कट्टा मा भरिन=बोरी में भरे",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बबीता ने बाड़ी में पहाड़ी लूण और हरी मिर्च छिड़की। उसने खरगोश को भगाया। फिर उसने जाली लगाई।",
        "बबीता न बाड़ी मा पहाड़ी लूण अर हरयी खुराणी छिड़कि। वैन खरा तैं भिजै। फिर वैन जाळी लगै।",
        "babītā na bāṛī mā pahāṛī lūṇ ar harayī khurāṇī chhiṛaki. vain kharā taiṃ bhijai. phir vain jāḷī lagai.",
        "ba-bi-ta na ba-di ma pa-ha-di lun ar har-yi khu-ra-ni chhid-ki. vain kha-ra tain bhi-jai. phir vain ja-li la-gai",
        "बबीता न लूण छिड़कि=बबीता ने नमक छिड़का | खरा तैं भिजै=खरगोश को भगाया | जाळी लगै=जाली लगाई",
        [{"surface": "बबीता", "type": "person", "copied_verbatim": True}]
    ),

    # 66-80: Remaining 15 family multi-sentence pairs
    (
        "ममता ने पुरानी संदूक खोली। उसने नानी की पुरानी माला निकाली। माला देखकर उसकी आंखें भर आईं।",
        "ममता न पुराणी पेटी खोलि। वैन नानी कि पुराणि कंठी निकाळि। कंठी देखिक वैकि आँखि भरि ऐन।",
        "mamatā na purāṇī peṭī kholi. vain nānī ki purāṇi kaṃṭhī nikāḷi. kaṃṭhī dekhik vaiki ā~khi bhari ain.",
        "mam-ta na pu-ra-ni pe-ti kho-li. vain na-ni ki pu-ra-ni kan-thi ni-ka-li. kan-thi dekh-ik vai-ki an-khi bha-ri ain",
        "ममता न पेटी खोलि=ममता ने संदूक खोली | कंठी निकाळि=माला निकाली | आँखि भरि ऐन=आंखें भर आईं",
        [{"surface": "ममता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "गीता ने दीवाली पर घर को सजाया। उसने गेरू से दीवारें रंगीं। घर बहुत उजला दिखने लगा।",
        "गीता न बग्वाळ पर घौर सजै। वैन मटीळ सेती भीतुं रंगिन। घौर खूब उज्याळु दिखण बैठि गे।",
        "gītā na bagvāl par ghaur sajai. vain maṭīḷ setī bhītuṃ raṃgin. ghaur khūb ujyāḷu dikhaṇ baiṭhi ge.",
        "gi-ta na bag-wal par ghaur sa-jai. vain ma-ti-la se-ti bhi-tun ran-gin. ghaur khub uj-ya-lu dikh-an bai-thi ge",
        "गीता न घौर सजै=गीता ने घर सजाया | मटीळ सेती रंगिन=गेरू से रंगीं | उज्याळु दिखण बैठि गे=उजला दिखने लगा",
        [{"surface": "गीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "रेखा ने चूल्हे की राख साफ की। उसने नया उपला सुलगाया। फिर उसने पानी की केतली रखी।",
        "रेखा न चुल्हा कि छार निखेड़ि। वैन नयु छाणो सुलगै। फिर वैन पाणी कि केतली राखी।",
        "rekhā na chulhā ki chhār nikheṛi. vain nayu chhāṇo sulagai. phir vain pāṇī ki ketalī rākhī.",
        "re-kha na chul-ha ki chhar nikh-e-di. vain na-yu chha-no sul-gai. phir vain pa-ni ki ket-li rak-hi",
        "रेखा न छार निखेड़ि=रेखा ने राख साफ की | छाणो सुलगै=उपला सुलगाया | केतली राखी=केतली रखी",
        [{"surface": "रेखा", "type": "person", "copied_verbatim": True}]
    ),
    (
        "कमला ने जंगल से बिच्छू घास तोड़ी। उसने उसे उबालकर स्वादिष्ट कफली बनाई। परिवार के सब लोगों ने तारीफ की।",
        "कमला न बण बटि कंडाळि तोड़ी। वैन उ औटैक स्वादु कफळी बणै। घौर का सब्यों न बड़ाई करि।",
        "kamalā na baṇ baṭi kaṃḍāḷi toṛī. vain u auṭaik svādu kaphaḷī baṇai. ghaur kā sabyoṃ na baṛāī kari.",
        "kam-la na ban ba-ti kan-da-li tod-i. vain u au-taik swa-du kaf-li ba-nai. ghaur ka sab-yon na bad-a-i ka-ri",
        "कमला न कंडाळि तोड़ी=कमला ने बिच्छू घास तोड़ी | कफळी बणै=कफली बनाई | बड़ाई करि=तारीफ की",
        [{"surface": "कमला", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बुबा ने नाति को कंधे पर बिठाया। वे गांव के मेले में घूमे। नाति ने रंग-बिरंगी फिरकी खरीदी।",
        "बुबा न नाति तैं कान्ह पर बिठै। वे गाँव का कौथिक मा हिंडिन। नाति न रंगीळि फिरकी बिसै।",
        "bubā na nāti taiṃ kānha par biṭhai. ve gāṃv kā kauthik mā hiṃḍin. nāti na raṃgīḷi phirakī bisai.",
        "bu-ba na na-ti tain kanh par bi-thai. ve ganv ka kau-thik ma hin-din. na-ti na ran-gi-li phir-ki bi-sai",
        "बुबा न कान्ह पर बिठै=पिता जी ने कंधे पर बिठाया | कौथिक मा हिंडिन=मेले में घूमे | फिरकी बिसै=फिरकी खरीदी",
        []
    ),
    (
        "ब्वै ने सवेरे गाय को गुड़ की भेली खिलाई। उसने बछड़े के गले में घंटी बांधी। घंटी की आवाज बहुत मीठी लगी।",
        "ब्वै न सबेर गौ तैं गुड़ कि भेळी ख्वालै। वैन बाछा का गळा मा घंण्टी बाँधि। घंण्टी कि रुनझुन खूब मीठि लागि।",
        "bwai na saber gau taiṃ guṛ ki bheḷī khwālai. vain bāchhā kā gaḷā mā ghaṃṇṭī bām̐dhi. ghaṃṇṭī ki runajhuna khūb mīṭhi lāgi.",
        "bwai na sa-ber gau tain gud ki bhe-li khwa-lai. vain ba-chha ka ga-la ma ghan-ti ban-dhi. ghan-ti ki run-jhun khub mi-thi la-gi",
        "ब्वै न=माँ ने | गुड़ कि भेळी ख्वालै=गुड़ की भेली खिलाई | घंण्टी बाँधि=घंटी बांधी | रुनझुन मीठि लागि=आवाज मीठी लगी",
        []
    ),
    (
        "दाजु ने नई कुल्हाड़ी में बेंत लगाया। उन्होंने पत्थर पर धार तेज की। फिर वे जंगल की ओर चले।",
        "दाजु न नया कुल्हाड़ा मा बेत ठोक्यो। उन ढुंगा पर धार पैनी करि। फिर वे बण तरफ चलिन।",
        "dāju na nayā kulhāṛā mā bet ṭhokyo. un ḍhuṃgā par dhār painī kari. phir ve baṇ taraph chalin.",
        "da-ju na na-ya kul-ha-da ma bet thok-yo. un dhun-ga par dhar pai-ni ka-ri. phir ve ban ta-raf cha-lin",
        "दाजु न बेत ठोक्यो=बड़े भाई ने बेंत लगाया | धार पैनी करि=धार तेज की | बण तरफ चलिन=जंगल की ओर चले",
        []
    ),
    (
        "भुली ने तितली को पकड़ना चाहा। तितली उड़कर गुलाब के फूल पर बैठ गई। भुली चुपचाप देखती रही।",
        "भुली न पुतळि तैं पकड़ण चह्वै। पुतळि उड़िक गुळाब का फूल पर बैठी गे। भुली चुपचाप हेरणी रै।",
        "bhulī na putaḷi taiṃ pakaṛaṇ chahwai. putaḷi uṛik guḷāb kā phūl par baiṭhī ge. bhulī chupachāp heraṇī rai.",
        "bhu-li na put-li tain pak-dan chah-wai. put-li ud-ik gu-lab ka fhul par bai-thi ge. bhu-li chup-chap her-ni rai",
        "भुली न पकड़ण चह्वै=बहन ने पकड़ना चाहा | फूल पर बैठी गे=फूल पर बैठ गई | हेरणी रै=देखती रही",
        []
    ),
    (
        "काका ने मक्की के खेत में मचान बनाया। वे रात को वहां पहरा देने गए। जंगली जानवरों से फसल बच गई।",
        "काका न मुंगरी का खेत मा मचान बणै। वे रात तैं वख रख्वाळी करण गैन। जंगली जनावरों बटि खेती बची गे।",
        "kākā na muṃgarī kā kheta mā machān baṇai. ve rāt taiṃ vakha rakhwāḷī karaṇ gain. jaṃgalī janāvaroṃ baṭi khetī bachī ge.",
        "ka-ka na mun-g-ri ka khet ma ma-chan ba-nai. ve rat tain vakh rakh-wa-li ka-ran gain. khe-ti ba-chi ge",
        "काका न मचान बणै=चाचा ने मचान बनाया | रख्वाळी करण गैन=पहरा देने गए | खेती बची गे=फसल बच गई",
        []
    ),
    (
        "काकी ने बाड़ी से कद्दू तोड़ा। उसने छिलका उतारकर सब्जी पकाई। सबने दोपहर को चावल के साथ खाई।",
        "काकी न बाड़ी बटि कद्दू तोड़ी। वैन छोयों निकाळिक तरकारी रंधि। सब्यों न दुपहरी बखत चांवल दगड़ि खै।",
        "kākī na bāṛī baṭi kaddū toṛī. vain chhoyoṃ nikāḷik tarakārī raṃdhi. sabyoṃ na dupaharī bakhat chāṃval dagaṛi khai.",
        "ka-ki na ba-di ba-ti kad-du tod-i. vain chhoy-on ni-ka-lik tar-ka-ri ran-dhi. chan-val dag-di khai",
        "काकी न कद्दू तोड़ी=चाची ने कद्दू तोड़ा | तरकारी रंधि=सब्जी पकाई | चांवल दगड़ि खै=चावल के साथ खाई",
        []
    ),
    (
        "नाना जी ने पुराना रेडियो चालू किया। उसमें गढ़वाली लोकगीत बज रहे थे। पूरा घर संगीत से गूंज उठा।",
        "नाना जी न पुराणु रेडियो खोळि। वामा गढ़वाळि मंगळ बजणा छा। पूरा घौर गीत सेती गूंजि गे।",
        "nānā jī na purāṇu reḍiyo khoḷi. vāmā gaṛhavāḷi maṃgaḷ bajaṇā chhā. pūrā ghaur gīt setī gūṃji ge.",
        "na-na ji na pu-ra-nu re-di-yo kho-li. va-ma gadh-va-li man-gal baj-na chha. pu-ra ghaur gunj-i ge",
        "नाना जी न रेडियो खोळि=नाना जी ने रेडियो खोला | मंगळ बजणा छा=गीत बज रहे थे | गूंजि गे=गूंज उठा",
        []
    ),
    (
        "दादी ने तुलसी के चौबारे पर जल चढ़ाया। उन्होंने धूप जलाई। फिर उन्होंने परिक्रमा की।",
        "दादी न तुळसी का थान पर पाणी चढ़ै। उन धूप बाळि। फिर उन फेरा लगैन।",
        "dādī na tuḷasī kā thān par pāṇī chaṛhai. un dhūp bāḷi. phir un pherā lagain.",
        "da-di na tul-si ka than par pa-ni chad-hai. un dhup ba-li. phir un phe-ra la-gain",
        "दादी न पाणी चढ़ै=दादी ने जल चढ़ाया | धूप बाळि=धूप जलाई | फेरा लगैन=परिक्रमा की",
        []
    ),
    (
        "ज्वाँई जी ने गाँव के बुजुर्गों को प्रणाम किया। उन्होंने आशीर्वाद दिया। सबने उनकी लंबी उम्र की कामना की।",
        "ज्वाँई जी न गाँव का सयाणों तैं ढोग दी। उन असीस दीन। सब्यों न उनकि लम्बी उमरी मँगि।",
        "jwāṃī jī na gāṃv kā sayāṇoṃ taiṃ ḍhog dī. un asīs dīn. sabyoṃ na unaki lambī umarī ma~gi.",
        "jwain ji na ganv ka sa-ya-non tain dhog di. un a-sis din. lam-bi um-ri man-gi",
        "ज्वाँई जी न ढोग दी=दामाद ने प्रणाम किया | असीस दीन=आशीर्वाद दिया | लम्बी उमरी मँगि=लंबी उम्र की कामना की",
        []
    ),
    (
        "नाति ने शाम को दियासलाई जलाई। उसने लालटेन में तेल देखा। फिर उसने उसे बैठक में लटकाया।",
        "नाति न संज्या बखत दियासलाई बाळि। वैन लालटेन मा तेल हेरि। फिर वैन उ तिबारी मा लटकाइ।",
        "nāti na saṃjyā bakhat diyāsalāī bāḷi. vain lālṭen mā tel heri. phir vain u tibārī mā laṭakāi.",
        "na-ti na sanj-ya bak-hat di-ya-sa-la-i ba-li. vain lal-ten ma tel he-ri. ti-ba-ri ma lat-ka-i",
        "नाति न दियासलाई बाळि=नाती ने दीया जलाया | तेल हेरि=तेल देखा | तिबारी मा लटकाइ=बैठक में लटकाया",
        []
    ),
    (
        "पहाड़ी नमक सिलबट्टे पर पिसा। माँ ने उसमें थोड़ा भुना जीरा मिलाया। सबने रोटी के साथ स्वाद लिया।",
        "पहाड़ी लूण सिळ पर पिसी गे। ब्वै न वामा थोड़ु भुंज्यूं जीरु मिलै। सब्यों न रोटी दगड़ि स्वाद ल्ही।",
        "pahāṛī lūṇ siḷ par pisī ge. bwai na vāmā thoṛu bhuṃjyūṃ jīru milai. sabyoṃ na roṭī dagaṛi svād lhī.",
        "pa-ha-di lun sil par pi-si ge. bwai na va-ma tho-du bhun-jyun ji-ru mi-lai. ro-ti dag-di swad lhi",
        "पहाड़ी लूण पिसी गे=पहाड़ी नमक पिसा | जीरु मिलै=जीरा मिलाया | स्वाद ल्ही=स्वाद लिया",
        []
    ),
]

assert len(DATA_C1) == 80, f"Expected 80, got {len(DATA_C1)}"
print(f"Generated {len(DATA_C1)} pairs for C1 successfully.")

# Write b33_c1.py
with open("scripts/b33_c1.py", "w", encoding="utf-8") as f:
    f.write("# 80 pairs for C-DISCOURSE-MULTI-SENTENCE-01\n")
    f.write("# domain: family, register: casual_peer, length: discourse_multi\n\n")
    f.write("DATA_C1 = [\n")
    for row in DATA_C1:
        f.write("    (\n")
        f.write(f'        "{row[0]}",\n')
        f.write(f'        "{row[1]}",\n')
        f.write(f'        "{row[2]}",\n')
        f.write(f'        "{row[3]}",\n')
        f.write(f'        "{row[4]}",\n')
        f.write(f'        {json.dumps(row[5], ensure_ascii=False).replace(": true", ": True").replace(": false", ": False")}\n')
        f.write("    ),\n")
    f.write("]\n")
