#!/usr/bin/env python3
import json

DATA_C1 = [
    # 1-10: Required entities (सुनीता, बबीता, ममता, गीता, रेखा, कमला, यमुनोत्री)
    (
        "सुनीता सुबह जल्दी उठी। उसने चूल्हा सुलगाकर सबको गर्म चाय पिलाई।",
        "सुनीता सबेर छिटु उठी। वैन चुल्हो सुलगैक सब्यों तैं ताति चाय प्याई।",
        "sunītā saber chhiṭu uṭhī. vain chulho sulagaik sabyoṃ taiṃ tāti chāy pyāī.",
        "su-ni-ta sa-ber chhi-tu u-thi. vain chul-ho sul-gaik sab-yon tain ta-ti chay pya-i",
        "सुनीता=सुनीता | सबेर छिटु उठी=सुबह जल्दी उठी | वैन=उसने | चुल्हो सुलगैक=चूल्हा सुलगाकर | सब्यों तैं=सबको | ताति चाय प्याई=गर्म चाय पिलाई",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बबीता यमुनोत्री की यात्रा से लौटी। उसने सबको मीठा प्रसाद बांटकर बहुत खुश किया।",
        "बबीता यमुनोत्री कि जात्रा बटि बौड़ि। वैन सब्यों तैं मीठु प्रसाद बाँटिक खूब राजी करि।",
        "babītā yamunotrī ki jātrā baṭi bauṛi. vain sabyoṃ taiṃ mīṭhu prasād bāṃṭik khūb rājī kari.",
        "ba-bi-ta ya-mu-no-tri ki jat-ra ba-ti baud-i. vain sab-yon tain mi-thu pra-sad ban-tik khub ra-ji ka-ri",
        "बबीता=बबीता | यमुनोत्री कि जात्रा बटि बौड़ि=यमुनोत्री की यात्रा से लौटी | वैन=उसने | प्रसाद बाँटिक=प्रसाद बांटकर | खूब राजी करि=बहुत खुश किया",
        [{"surface": "बबीता", "type": "person", "copied_verbatim": True}, {"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}]
    ),
    (
        "ममता ने आंगन में झाड़ू लगाया। उसने गमलों में ताजा पानी डालकर आराम किया।",
        "ममता न चौंतरा मा झाड़ू लगै। वैन गमळा मा तजो पाणी हाळिक सुस्ताइ।",
        "mamatā na chauṃtarā mā jhāṛū lagai. vain gamaḷā mā tajo pāṇī hāḷik sustāi.",
        "mam-ta na chaun-t-ra ma jha-du la-gai. vain gam-la ma ta-jo pa-ni ha-lik sus-ta-i",
        "ममता न=ममता ने | झाड़ू लगै=झाड़ू लगाया | वैन=उसने | पाणी हाळिक=पानी डालकर | सुस्ताइ=आराम किया",
        [{"surface": "ममता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "गीता ने बाड़ी से ताजी पालक तोड़ी। उसने पहाड़ी लूण मिलाकर स्वादिष्ट साग पकाया।",
        "गीता न बाड़ी बटि तजी पाळक तोड़ी। वैन पहाड़ी लूण मिळैक स्वादु साग रंधि।",
        "gītā na bāṛī baṭi tajī pāḷak toṛī. vain pahāṛī lūṇ miḷaik svādu sāg raṃdhi.",
        "gi-ta na ba-di ba-ti ta-ji pa-lak tod-i. vain pa-ha-di lun mi-laik swa-du sag ran-dhi",
        "गीता न=गीता ने | पाळक तोड़ी=पालक तोड़ी | वैन=उसने | पहाड़ी लूण मिळैक=पहाड़ी नमक मिलाकर | स्वादु साग रंधि=स्वादिष्ट साग पकाया",
        [{"surface": "गीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "रेखा ने ऊन का सुंदर स्वेटर बुना। उसने वह अपनी छोटी बहन को खुशी से दिया।",
        "रेखा न ऊन कु बांकु स्वेटर बुनिन। वैन उ अपणि भुली तैं खुशी सेती दी।",
        "rekhā na ūn ku bāṃku sveṭar bunin. vain u apaṇi bhulī taiṃ khuśī setī dī.",
        "re-kha na un ku ban-ku swe-tar bu-nin. vain u ap-ni bhu-li tain khu-shi se-ti di",
        "रेखा न=रेखा ने | स्वेटर बुनिन=स्वेटर बुना | वैन=उसने | भुली तैं=छोटी बहन को | खुशी सेती दी=खुशी से दिया",
        [{"surface": "रेखा", "type": "person", "copied_verbatim": True}]
    ),
    (
        "कमला ने गाय का दूध दुहा। उसने बछड़े को हरा चारा खिलाकर दूध उबाला।",
        "कमला न गौ कु दूध दुहि। वैन बाछा तैं हरयु घासो ख्वालैक दूध औटै।",
        "kamalā na gau ku dūdh duhi. vain bāchhā taiṃ harayu ghāso khwālaik dūdh auṭai.",
        "kam-la na gau ku dudh du-hi. vain ba-chha tain har-yu gha-so khwa-laik dudh au-tai",
        "कमला न=कमला ने | दूध दुहि=दूध दुहा | वैन=उसने | घासो ख्वालैक=चारा खिलाकर | दूध औटै=दूध उबाला",
        [{"surface": "कमला", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सुनीता और बबीता नदी किनारे गईं। उन्होंने ठंडे पानी में बर्तन धोकर घर का रुख किया।",
        "सुनीता अर बबीता गधेरा का कांठा गैन। उन ठाण्डा पाणी मा बासण धोइक घौर कु रुख करि।",
        "sunītā ar babītā gadherā kā kāṃṭhā gain. un ṭhāṇḍā pāṇī mā bāsaṇ dhoik ghaur ku rukh kari.",
        "su-ni-ta ar ba-bi-ta gad-he-ra ka kan-tha gain. un bas-an dho-ik ghaur ku rukh ka-ri=रुख किया",
        "सुनीता अर बबीता=सुनीता और बबीता | गधेरा का कांठा गैन=नदी किनारे गईं | बासण धोइक=बर्तन धोकर | रुख करि=रुख किया",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}, {"surface": "बबीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "ममता ने रसोई में माँ की मदद की। उसने मंडुवे की रोटियां सेककर सबको खिलाईं।",
        "ममता न रंसोई मा ब्वै कि मदद करि। वैन कोदा कि रोटियां सेकिक सब्यों तैं ख्वालीन।",
        "mamatā na raṃsoī mā bwai ki madad kari. vain kodā ki roṭiyāṃ sekik sabyoṃ taiṃ khwālīn.",
        "mam-ta na ran-so-i ma bwai ki ma-dad ka-ri. vain ko-da ki rot-i-yan se-kik khwa-lin=खिलाईं",
        "ममता न=ममता ने | ब्वै कि मदद करि=माँ की मदद की | रोटियां सेकिक=रोटियां सेककर | ख्वालीन=खिलाईं",
        [{"surface": "ममता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "गीता ने शाम को दीया जलाया। उसने मंदिर में हाथ जोड़कर प्रार्थना की।",
        "गीता न संज्या बखत दीयो बाळि। वैन मंदर मा हाथ जोड़िक विनती करि।",
        "gītā na saṃjyā bakhat dīyo bāḷi. vain maṃdar mā hāth joṛik vinatī kari.",
        "gi-ta na sanj-ya bak-hat di-yo ba-li. vain man-dar ma hath jod-ik vin-ti ka-ri",
        "गीता न=गीता ने | दीयो बाळि=दीया जलाया | हाथ जोड़िक=हाथ जोड़कर | विनती करि=प्रार्थना की",
        [{"surface": "गीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "रेखा और कमला बाड़ी में काम कर रही थीं। उन्होंने ताजी मूली उखाड़कर डलिया में सजाई।",
        "रेखा अर कमला बाड़ी मा काम करणी छिन। उन तजि मूळि उखाड़िक डळिया मा सजै।",
        "rekhā ar kamalā bāṛī mā kām karṇī chhin. un taji mūḷi ukhāṛik ḍaḷiyā mā sajai.",
        "re-kha ar kam-la ba-di ma kam kar-ni chhin. mu-li ukh-dik da-li-ya ma sa-jai=सजाई",
        "रेखा अर कमला=रेखा और कमला | बाड़ी मा काम करणी छिन=बाड़ी में काम कर रही थीं | मूळि उखाड़िक=मूली उखाड़कर | डळिया मा सजै=डलिया में सजाई",
        [{"surface": "रेखा", "type": "person", "copied_verbatim": True}, {"surface": "कमला", "type": "person", "copied_verbatim": True}]
    ),

    # 11-20: Required vocab (ज्वाँई, नाति, सोण, चलण, भागुणु, बाड़ी, पहाड़ी लूण)
    (
        "ज्वाँई जी पहली बार ससुराल आए। बुबा ने उनका चरण छूकर स्वागत किया।",
        "ज्वाँई जी पैली बार सौरास ऐन। बुबा न उनकु आदर-सत्कार करिक स्वागत करि।",
        "jwāṃī jī pailī bār saurās ain. bubā na unaku ādar-satkār karik svāgat kari.",
        "jwain ji pai-li bar sau-ras ain. bu-ba na a-dar sat-kar ka-rik swa-gat ka-ri",
        "ज्वाँई जी=दामाद जी | सौरास ऐन=ससुराल आए | आदर करिक=आदर करके | स्वागत करि=स्वागत किया",
        []
    ),
    (
        "नाति आंगन में गेंद से खेल रहा था। वह तितली देखकर खुशी से पीछे भागा।",
        "नाति चौंतरा मा गेंद सेती खेलणु छौ। उ पुतळि देखिक खुशी सेती पिछाड़ी भागि।",
        "nāti chauṃtarā mā geṃd setī khelaṇu chhau. u putaḷi dekhik khuśī setī pichhāṛī bhāgi.",
        "na-ti chaun-t-ra ma gend se-ti khel-nu chhau. u put-li dekh-ik khu-shi se-ti pi-chha-di bha-gi",
        "नाति=नाती | गेंद सेती खेलणु छौ=गेंद से खेल रहा था | पुतळि देखिक=तितली देखकर | पिछाड़ी भागि=पीछे भागा",
        []
    ),
    (
        "छोटा बालक दिन भर खेलता रहा। वह चारपाई पर लेटते ही गहरी नींद सो गया।",
        "छोटु नौनु दिन भर खेलदो रै। उ खट्वा पर पौड़दा ही गाड़ि नींद सोइ गे।",
        "chhoṭu naunu din bhar khelado rai. u khaṭvā par pauṛadā hī gāṛi nīṃd soi ge.",
        "chho-tu nau-nu din bhar khel-do rai. u khat-va par paud-da hi ga-di nind so-i ge",
        "छोटु नौनु=छोटा बालक | खेलदो रै=खेलता रहा | पौड़दा ही=लेटते ही | सोइ गे=सो गया",
        []
    ),
    (
        "बुबा सुबह की धूप में पैदल चले। नाति भी उनका हाथ पकड़कर साथ चला।",
        "बुबा सबेर कि घाम मा पैंदल चलिन। नाति भि उनकु हाथ धरिक दगड़ि चलि।",
        "bubā saber ki ghām mā paiṃdal chalin. nāti bhi unaku hāth dharik dagaṛi chali.",
        "bu-ba sa-ber ki gham ma pain-dal cha-lin. na-ti bhi hath dha-rik dag-di cha-li=साथ चला",
        "बुबा चलिन=पिता जी चले | हाथ धरिक=हाथ पकड़कर | दगड़ि चलि=साथ चला",
        []
    ),
    (
        "बिल्ली को देखकर चूहा तेजी से भागा। वह दीवार के छेद में घुसकर छिप गया।",
        "ब्याळि तैं देखिक मूसो तेज भागि। उ भीत का दुमड़ा मा पैठिक लुक्यि गे।",
        "byāḷi taiṃ dekhik mūso tej bhāgi. u bhīt kā dumaṛā mā paiṭhik lukyi ge.",
        "bya-li tain dekh-ik mu-so tej bha-gi. dum-da ma pai-thik luk-yi ge=छिप गया",
        "ब्याळि तैं देखिक=बिल्ली को देखकर | मूसो भागि=चूहा भागा | पैठिक=घुसकर | लुक्यि गे=छिप गया",
        []
    ),
    (
        "दादी ने बाड़ी में ककड़ी की बेल लगाई। उसने पानी सींचकर नए फूल खिलाए।",
        "दादी न बाड़ी मा कांकड़ि कि बेळ लगै। वैन पाणी सिंचिक नया फूल ख्वालीन।",
        "dādī na bāṛī mā kāṃkaṛi ki beḷ lagai. vain pāṇī siṃchik nayā phūl khwālīn.",
        "da-di na ba-di ma kan-kdi ki bel la-gai. pa-ni sin-chik na-ya fhul khwa-lin=खिलाए",
        "दादी न=दादी ने | बेळ लगै=बेल लगाई | पाणी सिंचिक=पानी सींचकर | फूल ख्वालीन=फूल खिलाए",
        []
    ),
    (
        "नानी ने सिलबट्टे पर पहाड़ी लूण पीसा। उसने लहसुन और जीरा मिलाकर स्वादिष्ट चटनी बनाई।",
        "नानी न सिळ पर पहाड़ी लूण पीसि। वैन लसण अर जीरु मिळैक स्वादु चटणी बणै।",
        "nānī na siḷ par pahāṛī lūṇ pīsi. vain lasaṇ ar jīru miḷaik svādu chaṭaṇī baṇai.",
        "na-ni na sil par pa-ha-di lun pi-si. la-san ar ji-ru mi-laik chat-ni ba-nai=चटनी बनाई",
        "नानी न लूण पीसि=नानी ने नमक पीसा | मिळैक=मिलाकर | चटणी बणै=चटनी बनाई",
        []
    ),
    (
        "दाजु बाजार से नई किताब लाए। उन्होंने दीया जलाकर देर रात तक अध्ययन किया।",
        "दाजु बजार बटि नयि पोथी ल्हैन। उन दीयो बाळिक देर रात तकि पढ़ाई करि।",
        "dāju bajār baṭi nayi pothī lhain. un dīyo bāḷik der rāt taki paṛhāī kari.",
        "da-ju ba-jar ba-ti na-yi po-thi lhain. di-yo ba-lik pad-ha-i ka-ri=पढ़ाई की",
        "दाजु पोथी ल्हैन=बड़े भाई किताब लाए | दीयो बाळिक=दीया जलाकर | पढ़ाई करि=पढ़ाई की",
        []
    ),
    (
        "काका जंगल से सूखी लकड़ियां लाए। उन्होंने कुल्हाड़ी से फाड़कर आंगन में ढेर लगाया।",
        "काका बण बटि सुखि लकुड़ि ल्हैन। उन कुल्हाड़ी सेती चीरिक चौंतरा मा ढेरी लगै।",
        "kākā baṇ baṭi sukhi lakuṛi lhain. un kulhāṛī setī chīrik chauṃtarā mā ḍherī lagai.",
        "ka-ka ban ba-ti la-kud-i lhain. chi-rik dhe-ri la-gai=ढेर लगाया",
        "काका लकुड़ि ल्हैन=चाचा लकड़ियां लाए | चीरिक=फाड़कर | ढेरी लगै=ढेर लगाया",
        []
    ),
    (
        "ज्वाँई जी के लिए खीर बनी। सास ने चांदी के कटोरे में परोसकर आदर दिया।",
        "ज्वाँई जी खातिर खीर बणि। सासु न चांदी कि कौळी मा परोसिक आदर दी।",
        "jwāṃī jī khātir khīr baṇi. sāsu na chāṃdī ki kauḷī mā parosik ādar dī.",
        "jwain ji kha-tir khir ba-ni. sa-su na pa-ro-sik a-dar di=आदर दिया",
        "ज्वाँई जी खातिर=दामाद हेतु | खीर बणि=खीर बनी | परोसिक=परोसकर | आदर दी=आदर दिया",
        []
    ),

    # 21-35: Everyday family domestic scenes
    (
        "बुबा ने सुबह गाय को पानी पिलाया। फिर वे बाड़ी की ओर चलकर निराई करने लगे।",
        "बुबा न सबेर गौ तैं पाणी प्याई। फिर वे बाड़ी तरफ चलिक गोड़ाई करण बैठिन।",
        "bubā na saber gau taiṃ pāṇī pyāī. phir ve bāṛī taraph chalik goṛāī karaṇ baiṭhin.",
        "bu-ba na sa-ber gau tain pa-ni pya-i. ba-di ta-raf cha-lik go-da-i ka-ran bai-thin=निराई करने लगे",
        "बुबा पाणी प्याई=पिता जी ने पानी पिलाया | चलिक=चलकर | गोड़ाई करण बैठिन=निराई करने लगे",
        []
    ),
    (
        "ब्वै ने चूल्हे पर दाल पकाई। उसने गरम रोटियां बनाकर सबको प्रेम से खिलाईं।",
        "ब्वै न चुल्हा पर दाळ रंधि। वैन ताति रोटियां बणैक सब्यों तैं मया सेती ख्वालीन।",
        "bwai na chulhā par dāḷ raṃdhi. vain tāti roṭiyāṃ baṇaik sabyoṃ taiṃ mayā setī khwālīn.",
        "bwai na dal ran-dhi=दाल पकाई | ba-naik khwa-lin=बनाकर खिलाईं",
        "ब्वै न=माँ ने | दाळ रंधि=दाल पकाई | बणैक=बनाकर | ख्वालीन=खिलाईं",
        []
    ),
    (
        "भै ने नदी में छलांग लगाई। उसने तैरकर दूसरा किनारा छूते ही खुशी जताई।",
        "भै न गधेरा मा फांद मारी। वैन पौड़ीक दूसरु कांठो छुंदा ही खुशी देखै।",
        "bhai na gadherā mā phāṃd mārī. vain pauṛīk dūsuru kāṃṭho chhuṃdā hī khuśī dekhai.",
        "bhai na fand ma-ri. pau-dik du-su-ru kan-tho chhun-da hi khu-shi de-khai=खुशी जताई",
        "भै न=भाई ने | फांद मारी=छलांग लगाई | पौड़ीक=तैरकर | खुशी देखै=खुशी जताई",
        []
    ),
    (
        "भुली ने गुड़िया के नए कपड़े सिले। उसने उसे पालने में सुलाकर खुद भी विश्राम किया।",
        "भुली न कठपुतळि का नया कपड़ा सींन। वैन वैतैं हिंडोळा मा सुतैक खुद भि आराम करि।",
        "bhulī na kaṭhaputaḷi kā nayā kapaṛā sīṃna. vain vaitaiṃ hiṃḍoḷā mā sutaik khud bhi ārām kari.",
        "bhu-li na kap-da sin. hin-do-la ma su-taik a-ram ka-ri=आराम किया",
        "भुली न=बहन ने | कपड़ा सींन=कपड़े सिले | सुतैक=सुलाकर | आराम करि=आराम किया",
        []
    ),
    (
        "काका ने पुरानी टोकरी की मरम्मत की। उन्होंने बांस की तीलियां छीलकर नया रूप दिया।",
        "काका न पुराणि डळिया कि मरम्मत करि। उन रिंगाळ कि सींक छीलिक नयु रूप दी।",
        "kākā na purāṇi ḍaḷiyā ki marammat kari. un riṃgāḷ ki sīṃk chhīlik nayu rūp dī.",
        "ka-ka na da-li-ya ki ma-ram-mat ka-ri. sink chhi-lik na-yu rup di=नया रूप दिया",
        "काका न=चाचा ने | मरम्मत करि=मरम्मत की | छीलिक=छीलकर | रूप दी=रूप दिया",
        []
    ),
    (
        "काकी ने छत पर उड़द की दाल सुखाई। उसने बंदरों को डंडे से भगाकर दाल समेटी।",
        "काकी न छात पर उरद कि दाळ सुकै। वैन बानरों तैं डण्डा सेती भिजैक दाळ बटोरी।",
        "kākī na chhāt par urad ki dāḷ sukai. vain bānaroṃ taiṃ ḍaṇḍā setī bhijaik dāḷ baṭorī.",
        "ka-ki na dal su-kai. ban-ron tain bhi-jaik dal ba-to-ri=दाल समेटी",
        "काकी न=चाची ने | दाळ सुकै=दाल सुखाई | भिजैक=भगाकर | दाळ बटोरी=दाल समेटी",
        []
    ),
    (
        "दाजु ने खेत में हल चलाया। उन्होंने बैलों को छांव में बांधकर ठंडा पानी पिलाया।",
        "दाजु न सारि मा हळ जोत्यो। उन बळदों तैं छौं मा बाँधिक ठाण्डु पाणी प्याई।",
        "dāju na sāri mā haḷ jotyo. un baḷadoṃ taiṃ chhauṃ mā bāṃdhik ṭhāṇḍu pāṇī pyāī.",
        "da-ju na hal jot-yo. bal-don tain ban-dhik than-du pa-ni pya-i=पानी पिलाया",
        "दाजु न=बड़े भाई ने | हळ जोत्यो=हल चलाया | बाँधिक=बांधकर | पाणी प्याई=पानी पिलाया",
        []
    ),
    (
        "नाना जी ने बाग से मीठे सेब तोड़े। उन्होंने नाति को दो बड़े सेब देकर प्यार किया।",
        "नाना जी न बगैचा बटि मीठा सेब तोड़िन। उन नाति तैं दुई ठुला सेब देइक मया करि।",
        "nānā jī na bagaichā baṭi mīṭhā seb toṛin. un nāti taiṃ duī ṭhulā seb deik mayā kari.",
        "na-na ji na seb tod-in. na-ti tain seb de-ik ma-ya ka-ri=प्यार किया",
        "नाना जी न=नाना जी ने | सेब तोड़िन=सेब तोड़े | देइक=देकर | मया करि=प्यार किया",
        []
    ),
    (
        "दादी ने पुराने संदूक से ऊनी चादर निकाली। उसने धूप में सुखाकर शाम को समेटी।",
        "दादी न पुराणा संदूक बटि ऊनी चद्दर निकाळि। वैन घाम मा सुकैक संज्या तैं समेटी।",
        "dādī na purāṇā saṃdūk baṭi ūnī chaddar nikāḷi. vain ghām mā sukaik saṃjyā taiṃ sameṭī.",
        "da-di na san-duk ba-ti chad-dar ni-ka-li. su-kaik sa-me-ti=समेटी",
        "दादी न=दादी ने | चद्दर निकाळि=चादर निकाली | सुकैक=सुखाकर | समेटी=समेटी",
        []
    ),
    (
        "लड़के ने पहाड़ की पगडंडी पकड़ी। उसने चोटी पर पहुंचकर जोर से सीटी बजाई।",
        "नौनु न डांडा कि पैंडी पकड़ी। वैन धार पर पुँछिक जोर सेती सीटी बजै।",
        "naunu na ḍāṃḍā ki paiṃḍī pakaṛī. vain dhār par puṃchhik jor setī sīṭī bajai.",
        "nau-nu na pain-di pak-di. dhar par pun-chhik si-ti ba-jai=सीटी बजाई",
        "नौनु न=लड़के ने | पैंडी पकड़ी=पगडंडी पकड़ी | पुँछिक=पहुंचकर | सीटी बजै=सीटी बजाई",
        []
    ),
    (
        "लड़की ने जंगल से बुरांश के फूल चुने। उसने घर आकर स्वादिष्ट मीठा शरबत बनाया।",
        "नौनि न बण बटि बुरांस का फूल चुनिन। वैन घौर ऐक स्वादु मीठु शरबत बणै।",
        "naunī na baṇ baṭi burāṃs kā phūl chunin. vain ghaur aik svādu mīṭhu śarabat baṇai.",
        "nau-ni na fhul chu-nin. ghaur aik shar-bat ba-nai=शरबत बनाया",
        "नौनि न=लड़की ने | फूल चुनिन=फूल चुने | ऐक=आकर | शरबत बणै=शरबत बनाया",
        []
    ),
    (
        "दामाद जी ने ससुर के लिए गर्म शाल खरीदी। उसने आदरपूर्वक भेंट करके उनका आशीर्वाद लिया।",
        "ज्वाँई जी न ससुर खातिर ताति शाळ बिसै। वैन मया सेती भेंट करिक उनकु असीस ल्ही।",
        "jwāṃī jī na sasur khātir tāti śāḷ bisai. vain mayā setī bheṃṭ karik unaku asīs lhī.",
        "jwain ji na shal bi-sai. bhent ka-rik a-sis lhi=आशीर्वाद लिया",
        "ज्वाँई जी न=दामाद ने | शाळ बिसै=शाल खरीदी | भेंट करिक=भेंट करके | असीस ल्ही=आशीर्वाद लिया",
        []
    ),
    (
        "नाति ने स्कूल का बस्ता खोला। उसने सुंदर चित्र बनाकर दादी को दिखाया।",
        "नाति न इस्कूल कु थैलो खोलि। वैन बांकु नकसो बणैक दादी तैं दिखै।",
        "nāti na iskūl ku thailo kholi. vain bāṃku nakaso baṇaik dādī taiṃ dikhai.",
        "na-ti na thai-lo kho-li. nak-so ba-naik da-di tain di-khai=दादी को दिखाया",
        "नाति न=नाती ने | थैलो खोलि=बस्ता खोला | बणैक=बनाकर | दिखै=दिखाया",
        []
    ),
    (
        "आदमी दिन भर मजदूरी करके लौटा। उसने हाथ-मुंह धोकर खाट पर विश्राम किया।",
        "मनखि दिन भर मजूरी करिक बौड़ि। वैन हाथ-मुख धोइक खाट पर आराम करि।",
        "manakhi din bhar majūrī karik bauṛi. vain hāth-mukh dhoik khāṭ par ārām kari.",
        "man-khi ma-ju-ri ka-rik baud-i. hath mukh dho-ik a-ram ka-ri=विश्राम किया",
        "मनखि=आदमी | बौड़ि=लौटा | धोइक=धोकर | आराम करि=विश्राम किया",
        []
    ),
    (
        "औरत ने गाय को पौष्टिक सानी खिलाई। उसने बछड़े को सहलाकर बाड़ी की ओर रुख किया।",
        "महिला न गौ तैं पोष्टिक सानी ख्वालै। वैन बाछा तैं पुचकारिक बाड़ी तरफ रुख करि।",
        "mahilā na gau taiṃ poṣṭik sānī khwālai. vain bāchhā taiṃ puchakārik bāṛī taraph rukh kari.",
        "ma-hi-la na sa-ni khwa-lai. pu-chka-rik rukh ka-ri=रुख किया",
        "महिला न=औरत ने | सानी ख्वालै=सानी खिलाई | पुचकारिक=सहलाकर | रुख करि=रुख किया",
        []
    ),

    # 36-50: Elders, children, household repairs & seasons
    (
        "चाचा ने आंगन में नया तख्त बिछाया। उन्होंने परिवार के साथ बैठकर पुरानी बातें याद कीं।",
        "काका न चौंतरा मा नयु तखत बिछै। उन कुटुंब दगड़ि बैठिक पुराणि बाथुं चेत करिन।",
        "kākā na chauṃtarā mā nayu takhat bichhai. un kuṭuṃb dagaṛi baiṭhik purāṇi bāthuṃ chet karin.",
        "ka-ka na takh-at bi-chhai. bai-thik ba-thun chet ka-rin=बातें याद कीं",
        "काका न=चाचा ने | तखत बिछै=तख्त बिछाया | बैठिक=बैठकर | चेत करिन=याद कीं",
        []
    ),
    (
        "चाची ने मटके में ठंडा पानी भरा। उसने थके हुए पथिक को पानी पिलाकर आशीर्वाद पाया।",
        "काकी न घड़ा मा ठाण्डु पाणी भरि। वैन थक्यां बटोही तैं पाणी प्याइक असीस ल्ही।",
        "kākī na ghaṛā mā ṭhāṇḍu pāṇī bhari. vain thakyāṃ baṭohī taiṃ pāṇī pyāik asīs lhī.",
        "ka-ki na pa-ni bha-ri. pa-ni pya-ik a-sis lhi=आशीर्वाद पाया",
        "काकी न=चाची ने | पाणी भरि=पानी भरा | प्याइक=पिलाकर | असीस ल्ही=आशीर्वाद लिया",
        []
    ),
    (
        "दाजु ने लकड़ी की सुंदर कुर्सी बनाई। उन्होंने उस पर पॉलिश लगाकर बैठक में सजाई।",
        "दाजु न काठ कि बांकि कुरसी बणै। उन वैपर बारनिश लगैक तिबारी मा सजै।",
        "dāju na kāṭh ki bāṃki kurasī baṇai. un vaipar bāraniś lagaik tibārī mā sajai.",
        "da-ju na kur-si ba-nai. bar-nish la-gaik sa-jai=सजाई",
        "दाजु न=बड़े भाई ने | कुरसी बणै=कुर्सी बनाई | लगैक=लगाकर | सजै=सजाई",
        []
    ),
    (
        "भुली ने सवेरे बालों में तेल लगाया। उसने दो चोटियां गूंथकर बस्ता उठाया।",
        "भुली न सबेर सैंणा मा तेल लगै। वैन दुई चोटि गुंथिक थैलो उठै।",
        "bhulī na saber saiṃṇā mā tel lagai. vain duī choṭi guṃthik thailo uṭhai.",
        "bhu-li na tel la-gai. cho-ti gun-thik thai-lo uth-ai=बस्ता उठाया",
        "भुली न=बहन ने | तेल लगै=तेल लगाया | गुंथिक=गूंथकर | थैलो उठै=बस्ता उठाया",
        []
    ),
    (
        "बुबा ने अखरोट के पेड़ की छंटाई की। उन्होंने सूखी टहनियां काटकर खाद के लिए रखीं।",
        "बुबा न अखरोट का रूख कि छांट-कांट करि। उन सुखि डाळियां काटिक मळ खातिर राखिन।",
        "bubā na akharoṭ kā rūkh ki chhāṃṭ-kāṃṭ kari. un sukhi ḍāḷiyāṃ kāṭik maḷ khātir rākhin.",
        "bu-ba na rukh ki chhan-tin. da-li-yan ka-tik rak-hin=रखीं",
        "बुबा न=पिता जी ने | छांट-कांट करि=छंटाई की | काटिक=काटकर | राखिन=रखीं",
        []
    ),
    (
        "ब्वै ने मक्की के दाने भूने। उसने बच्चों को कटोरी में देकर प्यार से दुलारा।",
        "ब्वै न मुंगरी का दाणा भुंजिन। वैन नौनि-नौनों तैं कौळी मा देइक मया सेती पुचकारि।",
        "bwai na muṃgarī kā dāṇā bhuṃjin. vain nauni-naunoṃ taiṃ kauḷī mā deik mayā setī puchakāri.",
        "bwai na da-na bhun-jin. de-ik puch-ka-ri=दुलारा",
        "ब्वै न=माँ ने | दाणा भुंजिन=दाने भूने | देइक=देकर | पुचकारि=दुलारा",
        []
    ),
    (
        "भै ने बांसुरी की मधुर तान छेड़ी। उसने सुर बजाकर शाम का समां बांध दिया।",
        "भै न मुरळि कि मीठि तान छेड़ि। वैन सुर बजैक संज्या कु समां बाँधि दी।",
        "bhai na muraḷi ki mīṭhi tān chheṛi. vain sur bajaik saṃjyā ku samāṃ bām̐dhi dī.",
        "bhai na mur-li chhe-di. sur ba-jaik sa-man ban-dhi di=समां बांध दिया",
        "भै न=भाई ने | तान छेड़ि=तान छेड़ी | बजैक=बजाकर | समां बाँधि दी=समां बांध दिया",
        []
    ),
    (
        "नाना जी ने पुराना छाता निकाला। उन्होंने उसकी तीलियां ठीक करके बारिश से बचाव किया।",
        "नाना जी न पुराणी छतरी निकाळि। उन वैकि तीळियां ठीक करिक बरखा बटि बचाव करि।",
        "nānā jī na purāṇī chhatarī nikāḷi. un vaiki tīḷiyāṃ ṭhīk karik barakhā baṭi bachāv kari.",
        "na-na ji na chhat-ri ni-ka-li. thik ka-rik ba-chav ka-ri=बचाव किया",
        "नाना जी न=नाना जी ने | छतरी निकाळि=छाता निकाला | ठीक करिक=ठीक करके | बचाव करि=बचाव किया",
        []
    ),
    (
        "दादी ने मिट्टी के दीये धोए। उसने सरसों का तेल डालकर सुंदर बत्तियां सजाईं।",
        "दादी न माटि का दिया धोइन। वैन सरसों कु तेल हाळिक बांकि बाति सजैन।",
        "dādī na māṭi kā diyā dhoin. vain sarasoṃ ku tel hāḷik bāṃki bāti sajain.",
        "da-di na di-ya dho-in. tel ha-lik ba-ti sa-jain=बत्तियां सजाईं",
        "दादी न=दादी ने | दिया धोइन=दीये धोए | हाळिक=डालकर | बाति सजैन=बत्तियां सजाईं",
        []
    ),
    (
        "कुत्ते ने अजनबी को देखा। उसने जोर से भौंककर उसे दूर भगा दिया।",
        "कुकुर न अणजाण मनखि देखि। वैन जोर सेती भुकि-क वैतैं दूर भिजै दी।",
        "kukura na aṇajāṇ manakhi dekhi. vain jor setī bhuki-ka vaitaiṃ dūr bhijai dī.",
        "ku-kur na man-khi dek-hi. bhu-kik dur bhi-jai di=दूर भगा दिया",
        "कुकुर न=कुत्ते ने | देखि=देखा | भुकि-क=भौंककर | भिजै दी=भगा दिया",
        []
    ),
    (
        "बिल्ली छत के छज्जे पर चढ़ी। उसने कबूतर पर झपटकर उसे उड़ा दिया।",
        "ब्याळि छज्या पर चढ़ि। वैन परेवा पर लपकि-क वैतैं उड़ै दी।",
        "byāḷi chhajyā par chaṛhi. vain parevā par lapaki-ka vaitaiṃ uṛai dī.",
        "bya-li chhaj-ya par chad-hi. la-pa-kik u-dai di=उड़ा दिया",
        "ब्याळि=बिल्ली | चढ़ि=चढ़ी | लपकि-क=झपटकर | उड़ै दी=उड़ा दिया",
        []
    ),
    (
        "ज्वाँई जी ने नया कमरा देखा। उन्होंने खिड़की खोलकर ऊंचे पहाड़ों को निहारा।",
        "ज्वाँई जी न नयु कमरो देखि। उन मोरी खोळिक डण्डा डांडों तैं हेरि।",
        "jwāṃī jī na nayu kamaro dekhi. un morī khoḷik ḍaṇḍā ḍāṃḍoṃ taiṃ heri.",
        "jwain ji na kam-ro dek-hi. mo-ri kho-lik dan-da he-ri=पहाड़ देखे",
        "ज्वाँई जी न=दामाद ने | कमरो देखि=कमरा देखा | खोळिक=खोलकर | हेरि=देखा",
        []
    ),
    (
        "नाति ने दादा जी की लाठी थामी। वह धीरे-धीरे चलकर आंगन के पार पहुंचा।",
        "नाति न दादा जी कि सोंटी थमी। उ हळु-हळु चलिक चौंतरा का पार पुँचि।",
        "nāti na dādā jī ki soṃṭī thamī. u haḷu-haḷu chalik chauṃtarā kā pār puṃchi.",
        "na-ti na son-ti tha-mi. cha-lik chaun-t-ra par pun-chhi=पार पहुंचा",
        "नाति न=नाती ने | सोंटी थमी=लाठी थामी | चलिक=चलकर | पुँचि=पहुंचा",
        []
    ),
    (
        "माँ ने बाड़ी में पहाड़ी लूण और धनिया बोया। उसने रोज पानी सींचकर हरी पत्तियां उगाईं।",
        "ब्वै न बाड़ी मा पहाड़ी लूण अर धनियाँ बोइ। वैन रोज पाणी सिंचिक हरयी पात जमैन।",
        "bwai na bāṛī mā pahāṛī lūṇ ar dhaniyām̐ boi. vain roja pāṇī siṃchik harayī pāt jamain.",
        "bwai na lun ar dha-ni-yan bo-i. pa-ni sin-chik pat ja-main=पत्तियां उगाईं",
        "ब्वै न=माँ ने | धनियाँ बोइ=धनिया बोया | सिंचिक=सींचकर | पात जमैन=पत्तियां उगाईं",
        []
    ),
    (
        "पिता जी ने बाजार से नमक और गुड़ खरीदा। उन्होंने थैले में भरकर घर पहुंचाया।",
        "बुबा न बजार बटि लूण अर गुड़ बिसै। उन थैला मा भरिक घौर पुँचै।",
        "bubā na bajār baṭi lūṇ ar guṛ bisai. un thailā mā bharik ghaur puṃchai.",
        "bu-ba na lun ar gud bi-sai. thai-la ma bha-rik ghaur pun-chai=घर पहुंचाया",
        "बुबा न=पिता जी ने | गुड़ बिसै=गुड़ खरीदा | भरिक=भरकर | घौर पुँचै=घर पहुंचाया",
        []
    ),

    # 51-65: Further traditional domestic chores
    (
        "दीदी ने तांबे की गागर मांजकर चमकाई। वह नौले से ताजा ठंडा पानी भर लाई।",
        "दिदी न तामा कि गागरी माँजिक चमके। उ नौळा बटि तजो ठाण्डु पाणी भरिक ल्है।",
        "didī na tāmā ki gāgarī māṃjik chamake. u nauḷā baṭi tajo ṭhāṇḍu pāṇī bharik lhai.",
        "di-di na ga-g-ri man-jik cham-ke. pa-ni bha-rik lhai=पानी लाई",
        "दिदी न=दीदी ने | गागरी माँजिक=गागर मांजकर | चमके=चमकाई | भरिक ल्है=भर लाई",
        []
    ),
    (
        "छोटे भाई ने छत पर पतंग उड़ाई। उसने हवा का रुख देखकर लंबी डोर छोड़ी।",
        "भै न छज्या पर कनकौआ उड़ै। वैन हवा कु रुख देखिक लम्बी डोर छोड़ी।",
        "bhai na chhajyā par kanakauā uṛai. vain havā ku rukh dekhik lambī ḍor chhoṛī.",
        "bhai na ka-na-kau-a u-dai. rukh dekh-ik dor chho-di=डोर छोड़ी",
        "भै न=भाई ने | कनकौआ उड़ै=पतंग उड़ाई | देखिक=देखकर | डोर छोड़ी=डोर छोड़ी",
        []
    ),
    (
        "चाचा ने बाड़ी में ककड़ी की नई पौध लगाई। उन्होंने बांस की खपच्चियां गाड़कर सहारा दिया।",
        "काका न बाड़ी मा कांकड़ि कि नयि पौध लगै। उन रिंगाळ कि सींक रोड़िक आसरो दी।",
        "kākā na bāṛī mā kāṃkaṛi ki nayi paudh lagai. un riṃgāḷ ki sīṃk roṛik āsaro dī.",
        "ka-ka na paudh la-gai. sink ro-dik as-ro di=सहारा दिया",
        "काका न=चाचा ने | पौध लगै=पौध लगाई | रोड़िक=गाड़कर | आसरो दी=सहारा दिया",
        []
    ),
    (
        "चाची ने मटके में मट्ठा बिलोया। उसने मथानी चलाकर बहुत सारा ताजा मक्खन निकाला।",
        "काकी न घड़ा मा छाछ रीड़ि। वैन मथणी चलैक खूब सारा तजो नौणी निकाळि।",
        "kākī na ghaṛā mā chhāchh rīṛi. vain mathaṇī chalaik khūb sārā tajo nauṇī nikāḷi.",
        "ka-ki na chhachh rid-i. ma-th-ni cha-laik nau-ni ni-ka-li=मक्खन निकाला",
        "काकी न=चाची ने | छाछ रीड़ि=मट्ठा बिलोया | चलैक=चलाकर | नौणी निकाळि=मक्खन निकाला",
        []
    ),
    (
        "दाजु ने लकड़ी की सीढ़ी बनाई। उन्होंने दीवार से सटाकर छत पर कदम रखा।",
        "दाजु न काठ कि पैड़ी बणै। उन भीत दगड़ि सटाक छात पर डांग धरिन।",
        "dāju na kāṭh ki paiṛī baṇai. un bhīt dagaṛi saṭāk chhāt par ḍāṃg dharin.",
        "da-ju na pai-di ba-nai. sa-tak chhat par dang dha-rin=कदम रखा",
        "दाजु न=बड़े भाई ने | पैड़ी बणै=सीढ़ी बनाई | सटाक=सटाकर | डांग धरिन=कदम रखा",
        []
    ),
    (
        "नाना जी ने धूप में बैठकर हुक्का पिया। उन्होंने नाति को पास बुलाकर पुरानी पहेली सुनाई।",
        "नाना जी न घाम मा बैठिक तमाखु कि हुड़की पी। उन नाति तैं नेड़े बुलैक पुराणि आंण सुणै।",
        "nānā jī na ghām mā baiṭhik tamākhu ki huṛakī pī. un nāti taiṃ neṛe bulaik purāṇi āṃṇ suṇai.",
        "na-na ji na hud-ki pi. bu-laik an sun-ai=पहेली सुनाई",
        "नाना जी न=नाना जी ने | हुड़की पी=हुक्का पिया | बुलैक=बुलाकर | आंण सुणै=पहेली सुनाई",
        []
    ),
    (
        "दादी ने पुराने कपड़ों की रजाई बनाई। उसने रुई भरकर सर्दियों के लिए तैयार की।",
        "दादी न पुराणा कपड़ा कि सौड़ बणै। वैन कपास भरिक जाड़ा खातिर त्यार करि।",
        "dādī na purāṇā kapaṛā ki sauṛ baṇai. vain kapās bharik jāṛā khātir tyār kari.",
        "da-di na saud ba-nai. ka-pas bha-rik tyar ka-ri=तैयार की",
        "दादी न=दादी ने | सौड़ बणै=रजाई बनाई | भरिक=भरकर | त्यार करि=तैयार की",
        []
    ),
    (
        "लड़के ने चीड़ का सूखा लीसा इकट्ठा किया। उसने छिल्ले बनाकर चूल्हा आसानी से सुलगाया।",
        "नौनु न कुळौं कु सुखु लीसो बटोरि। वैन छिल्ला बणैक चुल्हो सजिलै सुलगै।",
        "naunu na kuḷauṃ ku sukhu līso baṭori. vain chhillā baṇaik chulho sajilai sulagai.",
        "nau-nu na li-so ba-to-ri. chhil-la ba-naik chul-ho sul-gai=सुलगाया",
        "नौनु न=लड़के ने | लीसो बटोरि=लीसा बटोरा | बणैक=बनाकर | सुलगै=सुलगाया",
        []
    ),
    (
        "लड़की ने बाड़ी से ताजी राई तोड़ी। उसने सिल पर पहाड़ी लूण पीसकर स्वादिष्ट रायता बनाया।",
        "नौनि न बाड़ी बटि तजि राई तोड़ी। वैन सिळ पर पहाड़ी लूण पीसिक स्वादु झोइ बणै।",
        "naunī na bāṛī baṭi taji rāī toṛī. vain siḷ par pahāṛī lūṇ pīsik svādu jhoi baṇai.",
        "nau-ni na ra-i tod-i. lun pi-sik jho-i ba-nai=रायता बनाया",
        "नौनि न=लड़की ने | राई तोड़ी=राई तोड़ी | पीसिक=पीसकर | झोइ बणै=रायता बनाया",
        []
    ),
    (
        "आदमी ने पहाड़ी रास्ते से भारी बोझ उठाया। उसने धीरे-धीरे चढ़कर गांव में विश्राम पाया।",
        "मनखि न डांडा का बाटा बटि भारी बोझा उठै। वैन हळु-हळु चढ़िक गाँव मा बिसराम पायो।",
        "manakhi na ḍāṃḍā kā bāṭā baṭi bhārī bojhā uṭhai. vain haḷu-haḷu chaṛhik gāṃv mā bisarām pāyo.",
        "man-khi na boj-ha uth-ai. cha-dhik bis-ram pa-yo=विश्राम पाया",
        "मनखि न=आदमी ने | बोझा उठै=बोझ उठाया | चढ़िक=चढ़कर | बिसराम पायो=विश्राम पाया",
        []
    ),
    (
        "औरत ने गाय का गोबर लीपा। उसने दहलीज पर सुंदर मांडने बनाकर घर की शोभा बढ़ाई।",
        "महिला न गौ कु गोबर लिप्यो। वैन द्यली पर बांका ऐपण बणैक घौर कि सोभा बढ़ै।",
        "mahilā na gau ku gobar lipyo. vain dyalī par bāṃkā aipaṇ baṇaik ghaur ki sobhā baṛhai.",
        "ma-hi-la na go-bar lip-yo. ai-pan ba-naik so-bha bad-hai=शोभा बढ़ाई",
        "महिला न=औरत ने | गोबर लिप्यो=गोबर लीपा | बणैक=बनाकर | सोभा बढ़ै=शोभा बढ़ाई",
        []
    ),
    (
        "ज्वाँई जी के साथ पूरा परिवार यमुनोत्री गया। सबने मंदिर में दर्शन करके मंगल कामना की।",
        "ज्वाँई जी दगड़ि सप्पै कुटुंब यमुनोत्री गे। सब्यों न मंदर मा दर्शन करिक मंगल कामना करि।",
        "jwāṃī jī dagaṛi sappai kuṭuṃb yamunotrī ge. sabyoṃ na maṃdar mā darśan karik maṃgal kāmanā kari.",
        "jwain ji dag-di ya-mu-no-tri ge. dar-shan ka-rik kam-na ka-ri=कामना की",
        "ज्वाँई जी दगड़ि=दामाद के साथ | यमुनोत्री गे=यमुनोत्री गए | दर्शन करिक=दर्शन करके | कामना करि=कामना की",
        [{"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}]
    ),
    (
        "नाति ने बिल्ली का बच्चा पाला। वह उसे कटोरी में दूध पिलाकर आंगन में दौड़ाता था।",
        "नाति न ब्याळि कु छांगरु पाल्यो। उ वैतैं कौळी मा दूध प्याइक चौंतरा मा दौड़ांदो छौ।",
        "nāti na byāḷi ku chhāṃgaru pālyo. u vaitaiṃ kauḷī mā dūdh pyāik chauṃtarā mā dauṛāṃdo chhau.",
        "na-ti na chhan-g-ru pal-yo. dudh pya-ik dau-dan-do chhau=दौड़ाता था",
        "नाति न=नाती ने | छांगरु पाल्यो=बच्चा पाला | प्याइक=पिलाकर | दौड़ांदो छौ=दौड़ाता था",
        []
    ),
    (
        "सुनीता ने आंगन में मक्के के भुट्टे सुखाए। उसने चिड़ियों को उड़ाकर शाम को बोरी में भरे।",
        "सुनीता न चौंतरा मा मुंगरी का घूघरी सुकैन। वैन चखों तैं उड़ैक संज्या तैं कट्टा मा भरिन।",
        "sunītā na chauṃtarā mā muṃgarī kā ghūgharī sukain. vain chakhoṃ taiṃ uṛaik saṃjyā taiṃ kaṭṭā mā bharin.",
        "su-ni-ta na ghugh-ri su-kain. u-daik kat-ta ma bha-rin=बोरी में भरे",
        "सुनीता न=सुनीता ने | घूघरी सुकैन=भुट्टे सुखाए | उड़ैक=उड़ाकर | भरिन=भरे",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बबीता ने बाड़ी में पहाड़ी लूण छिड़का। उसने खरगोशों को भगाकर चारों ओर मजबूत जाली लगाई।",
        "बबीता न बाड़ी मा पहाड़ी लूण छिड़कि। वैन खरवों तैं भिजैक चारूं तरफ हिकमदार जाळी लगै।",
        "babītā na bāṛī mā pahāṛī lūṇ chhiṛaki. vain kharavoṃ taiṃ bhijaik chārūṃ taraph hikamadār jāḷī lagai.",
        "ba-bi-ta na lun chhid-ki. bhi-jaik ja-li la-gai=जाली लगाई",
        "बबीता न=बबीता ने | लूण छिड़कि=नमक छिड़का | भिजैक=भगाकर | जाळी लगै=जाली लगाई",
        [{"surface": "बबीता", "type": "person", "copied_verbatim": True}]
    ),

    # 66-80: Remaining family narratives
    (
        "ममता ने पुरानी पेटी खोली। उसने नानी की सोने की कंठी देखकर यादें ताजा कीं।",
        "ममता न पुराणी पेटी खोलि। वैन नानी कि सुणैळि कंठी देखिक पुराणि बाथुं ताजी करिन।",
        "mamatā na purāṇī peṭī kholi. vain nānī ki suṇaiḷi kaṃṭhī dekhik purāṇi bāthuṃ tājī karin.",
        "mam-ta na pe-ti kho-li. kan-thi dekh-ik ta-ji ka-rin=ताजा कीं",
        "ममता न=ममता ने | पेटी खोलि=पेटी खोली | देखिक=देखकर | ताजी करिन=ताजा कीं",
        [{"surface": "ममता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "गीता ने बग्वाल के पर्व पर घर सजाया। उसने गेरू से दीवारें रंगकर सुंदर दीप जलाए।",
        "गीता न बग्वाळ का कौथिक पर घौर सजै। वैन मटीळ सेती भीतुं रंगिक बांका दिया बाळिन।",
        "gītā na bagvāl kā kauthik par ghaur sajai. vain maṭīḷ setī bhītuṃ raṃgik bāṃkā diyā bāḷin.",
        "gi-ta na ghaur sa-jai. ran-gik di-ya ba-lin=दीपक जलाए",
        "गीता न=गीता ने | घौर सजै=घर सजाया | रंगिक=रंगकर | दिया बाळिन=दीपक जलाए",
        [{"surface": "गीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "रेखा ने चूल्हे की पुरानी राख साफ की। उसने नया उपला सुलगाकर पानी की केतली रखी।",
        "रेखा न चुल्हा कि पुराणि छार निखेड़ि। वैन नयु छाणो सुलगैक पाणी कि केतली राखी।",
        "rekhā na chulhā ki purāṇi chhār nikheṛi. vain nayu chhāṇo sulagaik pāṇī ki ketalī rākhī.",
        "re-kha na chhar nikh-e-di. sul-gaik ket-li rak-hi=केतली रखी",
        "रेखा न=रेखा ने | छार निखेड़ि=राख साफ की | सुलगैक=सुलगाकर | केतली राखी=केतली रखी",
        [{"surface": "रेखा", "type": "person", "copied_verbatim": True}]
    ),
    (
        "कमला ने जंगल से हरी बिच्छू घास तोड़ी। उसने उबालकर स्वादिष्ट कफली बनाई।",
        "कमला न बण बटि हरयी कंडाळि तोड़ी। वैन औटैक स्वादु कफळी बणै।",
        "kamalā na baṇ baṭi harayī kaṃḍāḷi toṛī. vain auṭaik svādu kaphaḷī baṇai.",
        "kam-la na kan-da-li tod-i. au-taik kaf-li ba-nai=कफली बनाई",
        "कमला न=कमला ने | कंडाळि तोड़ी=बिच्छू घास तोड़ी | औटैक=उबालकर | कफळी बणै=कफली बनाई",
        [{"surface": "कमला", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बुबा ने नाति को कंधे पर बिठाया। उन्होंने गांव के मेले में घूमकर रंग-बिरंगी फिरकी खरीदी।",
        "बुबा न नाति तैं कान्ह पर बिठै। उन गाँव का कौथिक मा हिंडिक रंगीळि फिरकी बिसै।",
        "bubā na nāti taiṃ kānha par biṭhai. un gāṃv kā kauthik mā hiṃḍik raṃgīḷi phirakī bisai.",
        "bu-ba na na-ti tain kanh par bi-thai. hin-dik phir-ki bi-sai=फिरकी खरीदी",
        "बुबा न=पिता जी ने | कान्ह पर बिठै=कंधे पर बिठाया | हिंडिक=घूमकर | फिरकी बिसै=फिरकी खरीदी",
        []
    ),
    (
        "ब्वै ने सवेरे गाय को गुड़ की भेली खिलाई। उसने बछड़े के गले में घंटी बांधकर दुलारा।",
        "ब्वै न सबेर गौ तैं गुड़ कि भेळी ख्वालै। वैन बाछा का गळा मा घंण्टी बाँधिक मया करि।",
        "bwai na saber gau taiṃ guṛ ki bheḷī khwālai. vain bāchhā kā gaḷā mā ghaṃṇṭī bāṃdhik mayā kari.",
        "bwai na bhe-li khwa-lai. ban-dhik ma-ya ka-ri=दुलारा",
        "ब्वै न=माँ ने | भेळी ख्वालै=भेली खिलाई | बाँधिक=बांधकर | मया करि=प्यार किया",
        []
    ),
    (
        "दाजु ने नई कुल्हाड़ी में बेंत ठोका। उन्होंने पत्थर पर धार पैनी करके जंगल की राह पकड़ी।",
        "दाजु न नया कुल्हाड़ा मा बेत ठोक्यो। उन ढुंगा पर धार पैनी करिक बण कि बाट पकड़ी।",
        "dāju na nayā kulhāṛā mā bet ṭhokyo. un ḍhuṃgā par dhār painī karik baṇ ki bāṭ pakaṛī.",
        "da-ju na bet thok-yo. pai-ni ka-rik bat pak-di=राह पकड़ी",
        "दाजु न=बड़े भाई ने | बेत ठोक्यो=बेंत ठोका | पैनी करिक=तेज करके | बाट पकड़ी=राह पकड़ी",
        []
    ),
    (
        "भुली ने तितली को पकड़ना चाहा। तितली उड़कर गुलाब के फूल पर जाकर बैठ गई।",
        "भुली न पुतळि तैं पकड़ण चह्वै। पुतळि उड़िक गुळाब का फूल पर जैक बैठी गे।",
        "bhulī na putaḷi taiṃ pakaṛaṇ chahwai. putaḷi uṛik guḷāb kā phūl par jaik baiṭhī ge.",
        "bhu-li na put-li pak-dan chah-wai. jaik bai-thi ge=जाकर बैठ गई",
        "भुली न=बहन ने | पकड़ण चह्वै=पकड़ना चाहा | उड़िक=उड़कर | बैठी गे=बैठ गई",
        []
    ),
    (
        "काका ने मक्की के खेत में मचान बनाया। उन्होंने रात भर पहरा देकर फसल को जंगली सुअरों से बचाया।",
        "काका न मुंगरी का खेत मा मचान बणै। उन रात भर रख्वाळी करिक फसल तैं जंगली सूकरों बटि बचै।",
        "kākā na muṃgarī kā kheta mā machān baṇai. un rāt bhar rakhwāḷī karik phasala taiṃ jaṃgalī sūkaroṃ baṭi bachai.",
        "ka-ka na ma-chan ba-nai. rakh-wa-li ka-rik ba-chai=बचाया",
        "काका न=चाचा ने | मचान बणै=मचान बनाया | रख्वाळी करिक=पहरा देकर | बचै=बचाया",
        []
    ),
    (
        "काकी ने बाड़ी से गोल कद्दू तोड़ा। उसने छिलका उतारकर दोपहर के लिए स्वादिष्ट सब्जी पकाई।",
        "काकी न बाड़ी बटि डटु कद्दू तोड़ी। वैन छोयों निकाळिक दुपहरी खातिर स्वादु तरकारी रंधि।",
        "kākī na bāṛī baṭi ḍaṭu kaddū toṛī. vain chhoyoṃ nikāḷik dupaharī khātir svādu tarakārī raṃdhi.",
        "ka-ki na kad-du tod-i. ni-ka-lik tar-ka-ri ran-dhi=सब्जी पकाई",
        "काकी न=चाची ने | कद्दू तोड़ी=कद्दू तोड़ा | निकाळिक=निकालकर | तरकारी रंधि=सब्जी पकाई",
        []
    ),
    (
        "नाना जी ने पुराना रेडियो खोला। उन्होंने मंगल गीत सुनकर पूरे घर में आनंद फैलाया।",
        "नाना जी न पुराणु रेडियो खोळि। उन मंगळ गीत सुणिक पूरा घौर मा आनंद फैळै।",
        "nānā jī na purāṇu reḍiyo khoḷi. un maṃgaḷ gīt suṇik pūrā ghaur mā ānaṃd phaiḷai.",
        "na-na ji na re-di-yo kho-li. su-nik an-and fai-lai=आनंद फैलाया",
        "नाना जी न=नाना जी ने | रेडियो खोळि=रेडियो खोला | सुणिक=सुनकर | आनंद फैळै=आनंद फैलाया",
        []
    ),
    (
        "दादी ने तुलसी के चौबारे पर जल चढ़ाया। उसने धूप जलाकर श्रद्धा से परिक्रमा की।",
        "दादी न तुळसी का थान पर पाणी चढ़ै। वैन धूप बाळिक सरधा सेती फेरा लगैन।",
        "dādī na tuḷasī kā thān par pāṇī chaṛhai. vain dhūp bāḷik saradhā setī pherā lagain.",
        "da-di na pa-ni chad-hai. ba-lik phe-ra la-gain=परिक्रमा की",
        "दादी न=दादी ने | पाणी चढ़ै=जल चढ़ाया | बाळिक=जलाकर | फेरा लगैन=परिक्रमा की",
        []
    ),
    (
        "ज्वाँई जी ने गाँव के बुजुर्गों को प्रणाम किया। उन्होंने आशीर्वाद देकर लंबी उम्र की कामना की।",
        "ज्वाँई जी न गाँव का सयाणों तैं ढोग दी। उन असीस देइक लम्बी उमरी कि कामना करि।",
        "jwāṃī jī na gāṃv kā sayāṇoṃ taiṃ ḍhog dī. un asīs deik lambī umarī ki kāmanā kari.",
        "jwain ji na dhog di. de-ik kam-na ka-ri=कामना की",
        "ज्वाँई जी न=दामाद ने | ढोग दी=प्रणाम किया | देइक=देकर | कामना करि=कामना की",
        []
    ),
    (
        "नाति ने शाम को दियासलाई जलाई। उसने लालटेन जलाकर बैठक की खूंटी पर टांग दी।",
        "नाति न संज्या बखत दियासलाई बाळि। वैन लालटेन बाळिक तिबारी कि खूंटी पर टांगि दी।",
        "nāti na saṃjyā bakhat diyāsalāī bāḷi. vain lālṭen bāḷik tibārī ki khūṃṭī par ṭāṃgi dī.",
        "na-ti na di-ya-sa-la-i ba-li. ba-lik tan-gi di=टांग दी",
        "नाति न=नाती ने | दियासलाई बाळि=दियासलाई जलाई | बाळिक=जलाकर | टांगि दी=टांग दी",
        []
    ),
    (
        "पहाड़ी नमक सिलबट्टे पर पिसा। माँ ने भुना जीरा मिलाकर रोटी के साथ परोसा।",
        "पहाड़ी लूण सिळ पर पिसी गे। ब्वै न भुंज्यूं जीरु मिळैक रोटी दगड़ि परोस।",
        "pahāṛī lūṇ siḷ par pisī ge. bwai na bhuṃjyūṃ jīru miḷaik roṭī dagaṛi parosa.",
        "pa-ha-di lun pi-si ge. mi-laik pa-ros=परोसा",
        "पहाड़ी लूण=पहाड़ी नमक | पिसी गे=पिस गया | मिळैक=मिलाकर | परोस=परोसा",
        []
    ),
]

assert len(DATA_C1) == 80
for i, r in enumerate(DATA_C1):
    assert len(r) == 6, f"Row {i} len {len(r)}"

print("DATA_C1 successfully built with 80 2-sentence pairs!")

with open("scripts/b33_c1.py", "w", encoding="utf-8") as f:
    f.write("# 80 pairs for C-DISCOURSE-MULTI-SENTENCE-01 (condensed 2-sentence mini-narratives)\n")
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
print("Wrote scripts/b33_c1.py successfully.")
