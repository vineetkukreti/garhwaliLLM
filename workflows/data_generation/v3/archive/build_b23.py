#!/usr/bin/env python3
"""
Generator script for Batch B-23.
Total: 135 pairs.
Cells:
- C-LOCATIVE-MA-PAR-02: 75 pairs (health_clinic, formal_written, medium_7_14)
  note: मा vs पर vs मुण्ड.
- C-ABLATIVE-BATI-01: 60 pairs (school_education, casual_peer, medium_7_14)
  note: Source/origin ONLY; contrast with instrumental.
"""
import json
from pathlib import Path

# 75 pairs for C-LOCATIVE-MA-PAR-02
# domain: health_clinic, register: formal_written, length: medium_7_14
# construction: locative_ma_par
DATA_C1 = [
    # 1-10: Doctor, hospital, ward, bed, room
    (
        "वरिष्ठ डॉक्टर अस्पताल के मुख्य कक्ष में मरीजों की जांच करते हैं।",
        "सयाना डॉक्टर अस्पताल का मुख्य कमरा मा बिमारों की जांच करदा छन।",
        "sayānā ḍŏkṭar aspatāl kā mukhya kamarā mā bimāroṃ kī jāṃch karadā chhan.",
        "sa-ya-na doc-tor as-pa-tal ka mukh-ya kam-ra ma bi-ma-ron ki janch kar-da chhan",
        "सयाना=वरिष्ठ | डॉक्टर=डॉक्टर | अस्पताल का=अस्पताल के | मुख्य कमरा मा=मुख्य कमरे में | बिमारों की=मरीजों की | जांच करदा छन=जांच करते हैं",
        []
    ),
    (
        "मुख्य चिकित्सा अधिकारी ने अस्पताल में नई दवाइयों की सूची लगाई।",
        "बड़ा डॉक्टर न अस्पताल मा नौळी ओखतियों की सूची लगै।",
        "baṛā ḍŏkṭar na aspatāl mā nauḷī okhatiyoṃ kī sūchī lagai.",
        "ba-da doc-tor na as-pa-tal ma nau-li okh-ti-yon ki su-chi la-gai",
        "बड़ा डॉक्टर न=मुख्य चिकित्सा अधिकारी ने | अस्पताल मा=अस्पताल में | नौळी ओखतियों की=नई दवाइयों की | सूची लगै=सूची लगाई",
        []
    ),
    (
        "नेगी जी जिला अस्पताल के सामान्य वार्ड में भर्ती हुए।",
        "नेगी जी जिला अस्पताल का सामान्य वार्ड मा भर्ती ह्वैन।",
        "negī jī jilā aspatāl kā sāmānya vārḍ mā bhartī hvain.",
        "ne-gi ji ji-la as-pa-tal ka sa-man-ya ward ma bhar-ti hwain",
        "नेगी=नेगी | जी=जी | जिला अस्पताल का=जिला अस्पताल के | सामान्य वार्ड मा=सामान्य वार्ड में | भर्ती ह्वैन=भर्ती हुए",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सुनीता ने सामुदायिक स्वास्थ्य केंद्र में अपनी आंखों की जांच कराई।",
        "सुनीता न स्वास्थ्य केंद्र मा अपणी आँखियों की जांच करै।",
        "sunitā na svāsthya keṃdra mā apaṇī ā~khiyoṃ kī jāṃch karai.",
        "su-ni-ta na swas-thya ken-dra ma ap-ni an-khi-yon ki janch ka-rai",
        "सुनीता=सुनीता | न=ने | स्वास्थ्य केंद्र मा=स्वास्थ्य केंद्र में | अपणी आँखियों की=अपनी आंखों की | जांच करै=जांच कराई",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बबीता टिहरी के सरकारी अस्पताल में नर्स के पद पर कार्यरत हैं।",
        "बबीता टिहरी का सरकारी अस्पताल मा नर्स का पद पर काम करदी च।",
        "babītā ṭiharī kā sarakārī aspatāl mā nars kā pad par kām karadī ch.",
        "ba-bi-ta teh-ri ka sar-ka-ri as-pa-tal ma nurse ka pad par kam kar-di ch",
        "बबीता=बबीता | टिहरी का=टिहरी के | सरकारी अस्पताल मा=सरकारी अस्पताल में | नर्स का पद पर=नर्स के पद पर | काम करदी च=कार्यरत हैं",
        [
            {"surface": "बबीता", "type": "person", "copied_verbatim": True},
            {"surface": "टिहरी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "ममता ने पौड़ी के बाल रोग विशेषज्ञ से दवा का परामर्श लिया।",
        "ममता न पौड़ी का डॉक्टर बटि ओखती कु परामर्श ल्हीनी।",
        "mamatā na pauṛī kā ḍŏkṭar baṭi okhatī ku parāmarsha lhīnī.",
        "mam-ta na pau-di ka doc-tor ba-ti okh-ti ku pa-ra-marsh lhi-ni",
        "ममता=ममता | न=ने | पौड़ी का=पौड़ी के | डॉक्टर बटि=डॉक्टर से | ओखती कु=दवा का | परामर्श ल्हीनी=परामर्श लिया",
        [
            {"surface": "ममता", "type": "person", "copied_verbatim": True},
            {"surface": "पौड़ी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "गीता ने प्राथमिक उपकेंद्र में शिशु का टीकाकरण कराया।",
        "गीता न उपकेंद्र मा नौना कु सुई लग्वै।",
        "gītā na upakeṃdra mā naunā ku suī lagvai.",
        "gi-ta na up-ken-dra ma nau-na ku su-i lag-wai",
        "गीता=गीता | न=ने | उपकेंद्र मा=उपकेंद्र में | नौना कु=बच्चे का | सुई लग्वै=टीकाकरण कराया",
        [{"surface": "गीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "रेखा ने अस्पताल के पंजीकरण काउंटर पर शुल्क जमा किया।",
        "रेखा न अस्पताल का पर्चा काउंटर पर टका जमा करे।",
        "rekhā na aspatāl kā parchā kāuṃṭar par ṭakā jamā kare.",
        "re-kha na as-pa-tal ka par-cha coun-ter par ta-ka ja-ma ka-re",
        "रेखा=रेखा | न=ने | अस्पताल का=अस्पताल के | पर्चा काउंटर पर=पंजीकरण काउंटर पर | टका जमा करे=पैसे जमा किए",
        [{"surface": "रेखा", "type": "person", "copied_verbatim": True}]
    ),
    (
        "कमला ने प्रसव केंद्र में नवजात शिशु को जन्म दिया।",
        "कमला न अस्पताल मा नन्हा नौना तैं जनम दियो।",
        "kamalā na aspatāl mā nanhā naunā taiṃ janam diyo.",
        "kam-la na as-pa-tal ma nan-ha nau-na tain ja-nam di-yo",
        "कमला=कमला | न=ने | अस्पताल मा=अस्पताल में | नन्हा नौना तैं=छोटे बच्चे को | जनम दियो=जन्म दिया",
        [{"surface": "कमला", "type": "person", "copied_verbatim": True}]
    ),
    (
        "मरीज अस्पताल की खाट पर शांति से लेटा है।",
        "बिमार अस्पताल की खाट पर चुपचाप ल्योटो च।",
        "bimār aspatāl kī khāṭ par chupachāp lyoṭo ch.",
        "bi-mar as-pa-tal ki khat par chup-chap lyo-to ch",
        "बिमार=मरीज | अस्पताल की खाट पर=अस्पताल की खाट पर | चुपचाप=शांति से | ल्योटो च=लेटा है",
        []
    ),

    # 11-20: Body parts (मुण्ड, हाथ, गोड, पेट) + ailments
    (
        "बुजुर्ग आदमी के सिर में तेज दर्द हो रहा है।",
        "सयाना आदमी का मुंड मा तेज पीड़ होंदी च।",
        "sayānā ādamī kā muṃḍ mā tej pīṛ hoṃdī ch.",
        "sa-ya-na aad-mi ka mund ma tej pid hon-di ch",
        "सयाना आदमी का=बुजुर्ग आदमी के | मुंड मा=सिर में | तेज पीड़=तेज दर्द | होंदी च=होता है",
        []
    ),
    (
        "डॉक्टर ने घायल लड़के के माथे पर पट्टी बांधी।",
        "डॉक्टर न चोट्या नौनु का कपाल पर पट्टी बाँधी।",
        "ḍŏkṭar na choṭyā naunu kā kapāl par paṭṭī bā~dhī.",
        "doc-tor na chot-ya nau-nu ka ka-pal par pat-ti ban-dhi",
        "डॉक्टर न=डॉक्टर ने | चोट्या नौनु का=घायल लड़के के | कपाल पर=माथे पर | पट्टी बाँधी=पट्टी बांधी",
        []
    ),
    (
        "काकी जी के घुटने में अत्यधिक सूजन आ गई है।",
        "काकी जी का खूंटा मा भौत सूज औईं च।",
        "kākī jī kā khū~ṭā mā bhaut sūj auīṃ ch.",
        "ka-ki ji ka khun-ta ma bhaut suj au-in ch",
        "काकी जी का=चाची जी के | खूंटा मा=घुटने में | भौत सूज=बहुत सूजन | औईं च=आई है",
        []
    ),
    (
        "दीपक के बाएं हाथ पर गंभीर चोट लगी है।",
        "दीपक का देबरा हाथ पर भारी चोट लगीं च।",
        "dīpak kā debarā hāth par bhārī choṭ lagīṃ ch.",
        "di-pak ka deb-ra hath par bha-ri chot la-gin ch",
        "दीपक का=दीपक के | देबरा हाथ पर=बाएं हाथ पर | भारी चोट=गंभीर चोट | लगीं च=लगी है",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "हरीश के पेट में सुबह से तेज ऐंठन हो रही है।",
        "हरीश का पेट मा सबेर बटि मरोड़ होंदी च।",
        "harīsh kā peṭ mā saber baṭi maroṛ hoṃdī ch.",
        "ha-rish ka pet ma sa-ber ba-ti ma-rod hon-di ch",
        "हरीश का=हरीश के | पेट मा=पेट में | सबेर बटि=सुबह से | मरोड़ होंदी च=ऐंठन हो रही है",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश के दाएं कान में गहरा संक्रमण फैल गया है।",
        "महेश का दांया कान मा संक्रमण फैली गे च।",
        "mahesh kā dāṃyā kān mā saṃkramaṇ phailī ge ch.",
        "ma-hesh ka dan-ya kan ma san-kra-man phai-li ge ch",
        "महेश का=महेश के | दांया कान मा=दाएं कान में | संक्रमण फैली गे च=संक्रमण फैल गया है",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश के तलवे में नुकीला कांटा चुभ गया था।",
        "जगदीश का गोड का तळा मा कांटो चुभी छौ।",
        "jagadīsh kā goḍ kā taḷā mā kāṃṭo chubhī chhau.",
        "jag-dish ka god ka ta-la ma kan-to chu-bhi chhau",
        "जगदीश का=जगदीश के | गोड का तळा मा=पैर के तलवे में | कांटो चुभी छौ=कांटा चुभा था",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "विनोद की आंख में धूल का बारीक कण चला गया।",
        "विनोद की आंखी मा धूड़ि कु कणा चल्ली गे।",
        "vinod kī ā~khī mā dhūṛi ku kaṇā challī ge.",
        "vi-nod ki an-khi ma dhu-di ku ka-na chal-li ge",
        "विनोद की=विनोद की | आंखी मा=आंख में | धूड़ि कु कणा=धूल का कण | चल्ली गे=चला गया",
        [{"surface": "विनोद", "type": "person", "copied_verbatim": True}]
    ),
    (
        "प्रकाश के गले में तीखा दर्द और खराश है।",
        "प्रकाश का गळा मा तेज पीड़ अर खसखस च।",
        "prakāsh kā gaḷā mā tej pīṛ ar khasakhas ch.",
        "pra-kash ka ga-la ma tej pid ar khas-khas ch",
        "प्रकाश का=प्रकाश के | गळा मा=गले में | तेज पीड़ अर खसखस च=तीखा दर्द और खराश है",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "डॉक्टर ने बीमार आदमी की पीठ पर स्टेथोस्कोप लगाया।",
        "डॉक्टर न बिमार आदमी की पीठ पर मशीन लगै।",
        "ḍŏkṭar na bimār ādamī kī pīṭh par mashīn lagai.",
        "doc-tor na bi-mar aad-mi ki pith par ma-chine la-gai",
        "डॉक्टर न=डॉक्टर ने | बिमार आदमी की पीठ पर=बीमार आदमी की पीठ पर | मशीन लगै=मशीन लगाई",
        []
    ),

    # 21-30: Family members in clinic + vocabulary items (ब्वै, बुबा, नाति, ज्वाँई, बामण, खरीदण, चाहण)
    (
        "ब्वै ने अस्पताल के चिकित्सालय से जरूरी दवाइयां खरीदीं।",
        "ब्वैन अस्पताल की दुकान बटि जरूरी ओखती खरीदीन।",
        "bwain aspatāl kī dukān baṭi jarūrī okhatī kharīdīn.",
        "bwain as-pa-tal ki du-kan ba-ti ja-ru-ri okh-ti kha-ri-din",
        "ब्वैन=माँ ने | अस्पताल की दुकान बटि=अस्पताल की दुकान से | जरूरी ओखती खरीदीन=जरूरी दवाइयां खरीदीं",
        []
    ),
    (
        "बुबा जी ने टिहरी के अस्पताल में रक्तचाप नपवाया।",
        "बुबा जी न टिहरी का अस्पताल मा बीपी नप्वै।",
        "bubā jī na ṭiharī kā aspatāl mā bīpī napvai.",
        "bu-ba ji na teh-ri ka as-pa-tal ma BP nap-wai",
        "बुबा जी न=पिता जी ने | टिहरी का अस्पताल मा=टिहरी के अस्पताल में | बीपी नप्वै=रक्तचाप नपवाया",
        [{"surface": "टिहरी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दादी जी अपने नन्हे नाति को लेकर क्लिनिक पहुंचीं।",
        "दादी अपणा नौना नाति तैं ल्हैक अस्पताल पहुँचीन।",
        "dādī apaṇā naunā nāti taiṃ lhaik aspatāl pau~chhīn.",
        "da-di ap-na nau-na na-ti tain lhaik as-pa-tal paun-chhin",
        "दादी=दादी | अपणा नौना नाति तैं ल्हैक=अपने नन्हे नाति को लेकर | अस्पताल पहुँचीन=अस्पताल पहुंचीं",
        []
    ),
    (
        "ज्वाँई जी ने बीमार सास के लिए ताजे फल खरीदे।",
        "ज्वाँई जी न बिमार सासु खातिर ताता फल खरीदीन।",
        "jwā~ī jī na bimār sāsu khātir tātā phal kharīdīn.",
        "jwan-i ji na bi-mar sa-su kha-tir ta-ta phal kha-ri-din",
        "ज्वाँई जी न=दामाद जी ने | बिमार सासु खातिर=बीमार सास के लिए | ताता फल खरीदीन=ताजे फल खरीदे",
        []
    ),
    (
        "गांव के बामण जी ने अस्पताल में स्वस्थ रहने की प्रार्थना की।",
        "गौं का बामण जी न अस्पताल मा नीको रौणा की पूजा करी।",
        "gauṃ kā bāmaṇ jī na aspatāl mā nīko rauṇā kī pūjā karī.",
        "gaun ka ba-man ji na as-pa-tal ma ni-ko rau-na ki pu-ja ka-ri",
        "गौं का बामण जी न=गांव के बामण जी ने | अस्पताल मा=अस्पताल में | नीको रौणा की पूजा करी=स्वस्थ रहने की प्रार्थना की",
        []
    ),
    (
        "रोगी शीघ्र स्वस्थ होकर सुख से जीना चाहता है।",
        "बिमार जल्दी ठीक ह्वैक सुख से जीण चंदु च।",
        "bimār jaldī ṭhīk hvaik sukh se jīṇ chaṃdu ch.",
        "bi-mar jal-di thik hwaik sukh se jin chan-du ch",
        "बिमार=रोगी | जल्दी ठीक ह्वैक=जल्दी ठीक होकर | सुख से जीण चंदु च=सुख से जीना चाहता है",
        []
    ),
    (
        "छोटा बच्चा सुई के नाम से बहुत डरता है।",
        "नौनु सुई का नौं बटि भौत डरदु च।",
        "naunu suī kā nauṃ baṭi bhaut ḍaradu ch.",
        "nau-nu su-i ka naun ba-ti bhaut dar-du ch",
        "नौनु=छोटा बच्चा | सुई का नौं बटि=सुई के नाम से | भौत डरदु च=बहुत डरता है",
        []
    ),
    (
        "घायल महिला जंगल में घास/लकड़ी काटते समय पत्थर से फिसल गई।",
        "औरत बण मा घास/लकड़ी कटदा वखत पाथर बटि फिसली गे।",
        "aurat baṇ mā ghās/lakaṛī kaṭadā vakhat pāthar baṭi phisalī ge.",
        "au-rat ban ma ghas/lak-di kat-da va-khat pa-thar ba-ti phis-li ge",
        "औरत=महिला | बण मा=जंगल में | घास/लकड़ी कटदा वखत=घास/लकड़ी काटते समय | पाथर बटि फिसली गे=पत्थर से फिसल गई",
        []
    ),
    (
        "गंभीर रूप से बीमार वृद्ध अस्पताल में जिंदगी से लड़ रहा है।",
        "भारी बिमार सयानो अस्पताल मा जीण खातिर लड़दु च।",
        "bhārī bimār sayāno aspatāl mā jīṇ khātir laṛadu ch.",
        "bha-ri bi-mar sa-ya-no as-pa-tal ma jin kha-tir lad-du ch",
        "भारी बिमार सयानो=गंभीर बीमार वृद्ध | अस्पताल मा=अस्पताल में | जीण खातिर लड़दु च=जीने के लिए लड़ रहा है",
        []
    ),
    (
        "डॉक्टर ने कहा कि सही उपचार से मरीज नहीं मरेगा।",
        "डॉक्टर न बोल्यो कि सही इलाज से बिमार नि मरलो।",
        "ḍŏkṭar na bolyo ki sahī ilāj se bimār ni maralo.",
        "doc-tor na bol-yo ki sa-hi i-laj se bi-mar ni mar-lo",
        "डॉक्टर न बोल्यो कि=डॉक्टर ने कहा कि | सही इलाज से=सही इलाज से | बिमार नि मरलो=मरीज नहीं मरेगा",
        []
    ),

    # 31-40: Hospital spaces, counters, benches, stretcher
    (
        "मरीज स्ट्रेचर पर लेटकर आपातकालीन कक्ष में पहुंचा।",
        "बिमार स्ट्रेचर पर ल्योटिक इमरजेंसी कमरा मा पहुँचो।",
        "bimār sṭrechar par lyoṭik imarajeṃsī kamarā mā pau~chho.",
        "bi-mar stret-cher par lyo-tik e-mer-gen-cy kam-ra ma paun-chho",
        "बिमार=मरीज | स्ट्रेचर पर ल्योटिक=स्ट्रेचर पर लेटकर | इमरजेंसी कमरा मा पहुँचो=आपातकालीन कक्ष में पहुंचा",
        []
    ),
    (
        "तीमारदार बरामदे में रखी लकड़ी की बेंच पर बैठे हैं।",
        "कुरुड़ी बरामदा मा राखी बेंच पर बैठ्या छन।",
        "kuruṛī barāmadā mā rākhī beṃch par baiṭhyā chhan.",
        "ku-ru-di ba-ram-da ma ra-khi bench par baith-ya chhan",
        "कुरुड़ी=तीमारदार | बरामदा मा राखी=बरामदे में रखी | बेंच पर=बेंच पर | बैठ्या छन=बैठे हैं",
        []
    ),
    (
        "सुरक्षा कर्मी मुख्य द्वार पर सभी आगंतुकों की पर्ची देखता है।",
        "चौकीदार फाटक पर सब मनखियों की पर्ची देखदु च।",
        "chaukīdār phāṭak par sab manakhiyoṃ kī parchī dekhadu ch.",
        "chau-ki-dar pha-tak par sab man-khi-yon ki par-chi dekh-du ch",
        "चौकीदार=सुरक्षा कर्मी | फाटक पर=गेट पर | सब मनखियों की पर्ची देखदु च=सब लोगों की पर्ची देखता है",
        []
    ),
    (
        "प्रयोगशाला में रक्त के नमूनों की गहन जांच चल रही है।",
        "जांच घर मा खून का नमूनों की जांच चल्दणी च।",
        "jāṃch ghar mā khūn kā namūnoṃ kī jāṃch chaldaṇī ch.",
        "janch ghar ma khun ka na-mu-non ki janch chal-da-ni ch",
        "जांच घर मा=जांच घर में | खून का नमूनों की=रक्त नमूनों की | जांच चल्दणी च=जांच चल रही है",
        []
    ),
    (
        "नेगी जी ने पौड़ी के अस्पताल में एक्स-रे करवाया।",
        "नेगी जी न पौड़ी का अस्पताल मा फोटो खिंच्वै।",
        "negī jī na pauṛī kā aspatāl mā phoṭo khiṃchvai.",
        "ne-gi ji na pau-di ka as-pa-tal ma pho-to khinch-wai",
        "नेगी=नेगी | जी न=जी ने | पौड़ी का अस्पताल मा=पौड़ी के अस्पताल में | फोटो खिंच्वै=एक्स-रे कराया",
        [
            {"surface": "नेगी", "type": "person", "copied_verbatim": True},
            {"surface": "पौड़ी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "फार्मासिस्ट ने काउंटर पर रखी सभी पेटियों को व्यवस्थित किया।",
        "दवाई वाळा न काउंटर पर राखी पेटियों तैं ठीक करे।",
        "davāī vāḷā na kāuṃṭar par rākhī peṭiyoṃ taiṃ ṭhīk kare.",
        "da-wa-i va-la na coun-ter par ra-khi pe-ti-yon tain thik ka-re",
        "दवाई वाळा न=दवा वाले ने | काउंटर पर राखी=काउंटर पर रखी | पेटियों तैं ठीक करे=पेटियों को व्यवस्थित किया",
        []
    ),
    (
        "सुनीता ने महिला वार्ड में नई चादरें बिछाईं।",
        "सुनीता न जनाना वार्ड मा नौळी चादर बिछैं।",
        "sunitā na janānā vārḍ mā nauḷī chādar bichhaiṃ.",
        "su-ni-ta na ja-na-na ward ma nau-li cha-dar bichh-ain",
        "सुनीता=सुनीता | न=ने | जनाना वार्ड मा=महिला वार्ड में | नौळी चादर बिछैं=नई चादरें बिछाईं",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बबीता ने प्रसव कक्ष के फर्श पर फिनाइल का पोछा लगाया।",
        "बबीता न प्रसव कमरा का भ्वैं पर पोछा लगै।",
        "babītā na prasav kamarā kā bhvaiṃ par pochhā lagai.",
        "ba-bi-ta na pra-sav kam-ra ka bhwain par po-chha la-gai",
        "बबीता=बबीता | न=ने | प्रसव कमरा का भ्वैं पर=कमरे के फर्श पर | पोछा लगै=पोछा लगाया",
        [{"surface": "बबीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "ममता ने ऑपरेशन थिएटर में सभी औजार विसंक्रमित किए।",
        "ममता न आपरेशन थियेटर मा सब औजार साफ करिन।",
        "mamatā na āpareshan thīyeṭar mā sab aujār sāph karin.",
        "mam-ta na o-pe-ra-tion the-a-tre ma sab au-jar saf ka-rin",
        "ममता=ममता | न=ने | आपरेशन थियेटर मा=ऑपरेशन थिएटर में | सब औजार साफ करिन=सब औजार साफ किए",
        [{"surface": "ममता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "गीता ने प्रतीक्षालय में बैठे सभी ग्रामीणों को पानी पिलाया।",
        "गीता न बैठका मा बैठ्या सब मनखियों तैं पाणी प्यवै।",
        "gītā na baiṭhakā mā baiṭhyā sab manakhiyoṃ taiṃ pāṇī pyavai.",
        "gi-ta na baith-ka ma baith-ya sab man-khi-yon tain pa-ni pya-wai",
        "गीता=गीता | न=ने | बैठका मा बैठ्या=प्रतीक्षालय में बैठे | सब मनखियों तैं पाणी प्यवै=सब लोगों को पानी पिलाया",
        [{"surface": "गीता", "type": "person", "copied_verbatim": True}]
    ),

    # 41-50: Health records, registers, doctor advice, injections
    (
        "मुख्य लिपिक ने उपस्थिति पंजिका में सभी कर्मचारियों के हस्ताक्षर लिए।",
        "बड़ा मुंशी न हाजिरी रजिस्टर मा सब कर्मचारियों का दस्तखत लीनी।",
        "baṛā muṃshī na hājirī rajisṭar mā sab karamachāriyoṃ kā dastakhat līnī.",
        "ba-da mun-shi na ha-ji-ri re-gis-ter ma sab kar-ma-cha-ri-yon ka das-ta-khat li-ni",
        "बड़ा मुंशी न=मुख्य लिपिक ने | हाजिरी रजिस्टर मा=हाजिरी रजिस्टर में | सब कर्मचारियों का दस्तखत लीनी=कर्मचारियों के हस्ताक्षर लिए",
        []
    ),
    (
        "रेखा ने मरीज की पुरानी केस फाइल में नई रिपोर्ट लगाई।",
        "रेखा न बिमार की पुरानी फाइल मा नौळी रिपोर्ट लगै।",
        "rekhā na bimār kī purānī phāil mā nauḷī riporṭ lagai.",
        "re-kha na bi-mar ki pu-ra-ni file ma nau-li re-port la-gai",
        "रेखा=रेखा | न=ने | बिमार की पुरानी फाइल मा=मरीज की पुरानी फाइल में | नौळी रिपोर्ट लगै=नई रिपोर्ट लगाई",
        [{"surface": "रेखा", "type": "person", "copied_verbatim": True}]
    ),
    (
        "कमला ने दवा के पर्चे पर खुराक की पूरी जानकारी लिखी।",
        "कमला न पर्चा पर ओखती की पूरी बात लिखी।",
        "kamalā na parchā par okhatī kī pūrī bāt likhī.",
        "kam-la na par-cha par okh-ti ki pu-ri bat li-khi",
        "कमला=कमला | न=ने | पर्चा पर=पर्चे पर | ओखती की पूरी बात लिखी=दवा की पूरी बात लिखी",
        [{"surface": "कमला", "type": "person", "copied_verbatim": True}]
    ),
    (
        "डॉक्टर ने गंभीर मरीज को एम्बुलेंस में तुरंत शिफ्ट किया।",
        "डॉक्टर न भारी बिमार तैं एम्बुलेंस मा तुरंत भेज्यो।",
        "ḍŏkṭar na bhārī bimār taiṃ embuleṃs mā turaṃt bhejyo.",
        "doc-tor na bha-ri bi-mar tain am-bu-lance ma tu-rant bhej-yo",
        "डॉक्टर न=डॉक्टर ने | भारी बिमार तैं=गंभीर मरीज को | एम्बुलेंस मा तुरंत भेज्यो=एम्बुलेंस में तुरंत भेजा",
        []
    ),
    (
        "नर्स ने मरीज के हाथ की नस में ग्लूकोज की बोतल लगाई।",
        "नर्स न बिमार का हाथ की नस मा ग्लूकोज की बोतल लगै।",
        "nars na bimār kā hāth kī nas mā glūkoj kī botal lagai.",
        "nurse na bi-mar ka hath ki nas ma glu-cose ki bo-tal la-gai",
        "नर्स न=नर्स ने | बिमार का हाथ की नस मा=मरीज के हाथ की नस में | ग्लूकोज की बोतल लगै=ग्लूकोज की बोतल लगाई",
        []
    ),
    (
        "वार्ड ब्वाय ने पहिएदार कुर्सी पर मरीज को बिठाया।",
        "वार्ड ब्वाय न कुर्सी पर बिमार तैं बैठै।",
        "vārḍ bvāy na kursī par bimār taiṃ baiṭhai.",
        "ward boy na kur-si par bi-mar tain baith-ai",
        "वार्ड ब्वाय न=वार्ड ब्वाय ने | कुर्सी पर=कुर्सी पर | बिमार तैं बैठै=मरीज को बिठाया",
        []
    ),
    (
        "महिला डॉक्टर ने प्रसूति कक्ष में सभी आवश्यक दवाइयां मंगवाईं।",
        "लेडी डॉक्टर न जनाना कमरा मा जरूरी ओखती मंग्वैं।",
        "leḍī ḍŏkṭar na janānā kamarā mā jarūrī okhatī maṃgvaiṃ.",
        "la-dy doc-tor na ja-na-na kam-ra ma ja-ru-ri okh-ti mang-wain",
        "लेडी डॉक्टर न=महिला डॉक्टर ने | जनाना कमरा मा=महिला कक्ष में | जरूरी ओखती मंग्वैं=आवश्यक दवाइयां मंगवाईं",
        []
    ),
    (
        "सफाई कर्मी ने अस्पताल के आंगन में झाड़ू लगाई।",
        "सफाई वाळा न अस्पताल का चौक मा बुहारी लगै।",
        "saphāī vāḷā na aspatāl kā chauk mā buhārī lagai.",
        "sa-fa-i va-la na as-pa-tal ka chauk ma bu-ha-ri la-gai",
        "सफाई वाळा न=सफाई कर्मी ने | अस्पताल का चौक मा=अस्पताल के आंगन में | बुहारी लगै=झाड़ू लगाई",
        []
    ),
    (
        "दीपक ने अस्पताल के प्रवेश द्वार पर सैनिटाइजर लगाया।",
        "दीपक न फाटक पर हाथ मा दवाई लगै।",
        "dīpak na phāṭak par hāth mā davāī lagai.",
        "di-pak na pha-tak par hath ma da-wa-i la-gai",
        "दीपक=दीपक | न=ने | फाटक पर=द्वार पर | हाथ मा दवाई लगै=हाथ में दवा लगाई",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश ने दवाई की पुड़िया जेब में सुरक्षित रख ली।",
        "महेशन ओखती की पुड़िया खीसा मा राखी।",
        "maheshan okhatī kī puṛiyā khīsā mā rākhī.",
        "ma-hesh-an okh-ti ki pud-ya khi-sa ma ra-khi",
        "महेशन=महेश ने | ओखती की पुड़िया=दवाई की पुड़िया | खीसा मा राखी=जेब में रखी",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),

    # 51-60: Treatment, advice, resting, pulse, thermometer
    (
        "डॉक्टर ने मरीज के मुंह में थर्मामीटर लगाया।",
        "डॉक्टर न बिमार का मुख मा थर्मामीटर लगै।",
        "ḍŏkṭar na bimār kā mukh mā tharmāmīṭar lagai.",
        "doc-tor na bi-mar ka mukh ma ther-mo-me-ter la-gai",
        "डॉक्टर न=डॉक्टर ने | बिमार का मुख मा=मरीज के मुंह में | थर्मामीटर लगै=थर्मामीटर लगाया",
        []
    ),
    (
        "कंपाउंडर ने मरीज की कलाई पर नाड़ी की गति जांची।",
        "कंपाउंडर न बिमार की नब्ज पर हाथ धरे।",
        "kaṃpāuṃḍar na bimār kī nabz par hāth dhare.",
        "com-poun-der na bi-mar ki nabz par hath dha-re",
        "कंपाउंडर न=कंपाउंडर ने | बिमार की नब्ज पर=मरीज की नब्ज पर | हाथ धरे=हाथ रखा",
        []
    ),
    (
        "बुजुर्ग महिला ने अपनी छाती में भारीपन की शिकायत की।",
        "सयानी औरतन अपणी छाती मा भारीपन की बात बोली।",
        "sayānī auratan apaṇī chhātī mā bhārīpan kī bāt bolī.",
        "sa-ya-ni au-rat-an ap-ni chha-ti ma bha-ri-pan ki bat bo-li",
        "सयानी औरतन=बुजुर्ग महिला ने | अपणी छाती मा=अपनी छाती में | भारीपन की बात बोली=भारीपन की शिकायत की",
        []
    ),
    (
        "जगदीश ने टिहरी के चिकित्सालय में खून की जांच कराई।",
        "जगदीशन टिहरी का अस्पताल मा खून की जांच करै।",
        "jagadīshan ṭiharī kā aspatāl mā khūn kī jāṃch karai.",
        "jag-dish-an teh-ri ka as-pa-tal ma khun ki janch ka-rai",
        "जगदीशन=जगदीश ने | टिहरी का अस्पताल मा=टिहरी के अस्पताल में | खून की जांच करै=खून की जांच कराई",
        [
            {"surface": "जगदीश", "type": "person", "copied_verbatim": True},
            {"surface": "टिहरी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "विनोद ने पौड़ी के अस्पताल में आंख का मोतियाबिंद दिखाया।",
        "विनोदन पौड़ी का अस्पताल मा आँखि दिखाई।",
        "vinodan pauṛī kā aspatāl mā ā~khi dikhāī.",
        "vi-nod-an pau-di ka as-pa-tal ma an-khi di-kha-i",
        "विनोदन=विनोद ने | पौड़ी का अस्पताल मा=पौड़ी के अस्पताल में | आँखि दिखाई=आंख दिखाई",
        [
            {"surface": "विनोद", "type": "person", "copied_verbatim": True},
            {"surface": "पौड़ी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "प्रकाश के कंधे पर गर्म पट्टी का लेप लगाया गया।",
        "प्रकाश का कांधा पर ताती पट्टी लगै।",
        "prakāsh kā kāṃdhā par tātī paṭṭī lagai.",
        "pra-kash ka kan-dha par ta-ti pat-ti la-gai",
        "प्रकाश का कांधा पर=प्रकाश के कंधे पर | ताती पट्टी लगै=गर्म पट्टी लगाई",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "दादी जी ने धूप में बैठकर जोड़ों का दर्द सेका।",
        "दादी न घाम मा बैठिक गाठ्यों की पीड़ सेकी।",
        "dādī na ghām mā baiṭhik gāṭhyoṃ kī pīṛ sekī.",
        "da-di na gham ma baith-ik gath-yon ki pid se-ki",
        "दादी न=दादी ने | घाम मा बैठिक=धूप में बैठकर | गाठ्यों की पीड़ सेकी=जोड़ों का दर्द सेका",
        []
    ),
    (
        "दादा जी के पैर में सूजन कम करने के लिए बर्फ रखी।",
        "दादा जी का गोड मा बर्फ राखी।",
        "dādā jī kā goḍ mā barph rākhī.",
        "da-da ji ka god ma barph ra-khi",
        "दादा जी का=दादा जी के | गोड मा=पैर में | बर्फ राखी=बर्फ रखी",
        []
    ),
    (
        "ब्वै जी ने बच्चे के माथे पर ठंडा पानी छिड़का।",
        "ब्वै जी न नौना का कपाल पर ठंडो पाणी छिटके।",
        "bwai jī na naunā kā kapāl par ṭhaṃḍo pāṇī chhiṭake.",
        "bwai ji na nau-na ka ka-pal par than-do pa-ni chhit-ke",
        "ब्वै जी न=माँ जी ने | नौना का कपाल पर=बच्चे के माथे पर | ठंडो पाणी छिटके=ठंडा पानी छिड़का",
        []
    ),
    (
        "बुबा जी ने डॉक्टर के निर्देशानुसार दवा समय पर खाई।",
        "बुबा जी न डॉक्टर का बोलणा पर ओखती वखत पर खाई।",
        "bubā jī na ḍŏkṭar kā bolaṇā par okhatī vakhat par khāī.",
        "bu-ba ji na doc-tor ka bol-na par okh-ti va-khat par kha-i",
        "बुबा जी न=पिता जी ने | डॉक्टर का बोलणा पर=डॉक्टर के कहने पर | ओखती वखत पर खाई=दवा समय पर खाई",
        []
    ),

    # 61-75: More clinic contexts, notice board, dressing, cleanliness
    (
        "नेगी जी ने सूचना पट्ट पर डॉक्टरों के समय की सारणी देखी।",
        "नेगी जी न सूचना बोर्ड पर डॉक्टरों कु वखत देख्यो।",
        "negī jī na sūchanā borḍ par ḍŏkṭaroṃ ku vakhat dekhyo.",
        "ne-gi ji na su-ch-na board par doc-to-ron ku va-khat dekh-yo",
        "नेगी=नेगी | जी न=जी ने | सूचना बोर्ड पर=सूचना बोर्ड पर | डॉक्टरों कु वखत देख्यो=डॉक्टरों का समय देखा",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}]
    ),
    (
        "सुनीता ने ड्रेसिंग रूम में घाव की सावधानी से मरहम-पट्टी की।",
        "सुनीता न ड्रेसिंग कमरा मा घाव पर मलम लगै।",
        "sunitā na ḍresiṃg kamarā mā ghāv par malam lagai.",
        "su-ni-ta na dres-sing kam-ra ma ghav par ma-lam la-gai",
        "सुनीता=सुनीता | न=ने | ड्रेसिंग कमरा मा=ड्रेसिंग रूम में | घाव पर मलम लगै=घाव पर मरहम लगाया",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बबीता ने दवा के डिब्बे पर समाप्ति तिथि की मुहर जांची।",
        "बबीता न ओखती का डब्बा पर तारीख जांची।",
        "babītā na okhatī kā ḍabbā par tārīkh jāṃchī.",
        "ba-bi-ta na okh-ti ka dab-ba par ta-rikh jan-chi",
        "बबीता=बबीता | न=ने | ओखती का डब्बा पर=दवा के डिब्बे पर | तारीख जांची=तारीख जांची",
        [{"surface": "बबीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "ममता ने प्रयोगशाला की मेज पर कांच की परखनलियां रखीं।",
        "ममता न जांच घर की मेज पर काँच की शीशी राखिन।",
        "mamatā na jāṃch ghar kī mej par kā~ch kī shīshī rākhin.",
        "mam-ta na janch ghar ki mej par kanch ki shi-shi ra-khin",
        "ममता=ममता | न=ने | जांच घर की मेज पर=प्रयोगशाला की मेज पर | काँच की शीशी राखिन=कांच की शीशी रखीं",
        [{"surface": "ममता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "गीता ने आपातकालीन कक्ष की दीवार पर दिशा-निर्देश चिपकाए।",
        "गीता न अस्पताल की भींत पर जरूरी नियम लगैं।",
        "gītā na aspatāl kī bhīṃt par jarūrī niyam lagaiṃ.",
        "gi-ta na as-pa-tal ki bhint par ja-ru-ri ni-yam la-gain",
        "गीता=गीता | न=ने | अस्पताल की भींत पर=अस्पताल की दीवार पर | जरूरी नियम लगैं=निर्देश लगाए",
        [{"surface": "गीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "रेखा ने औषधालय के रजिस्टर में सभी दवाओं का हिसाब लिखा।",
        "रेखा न रजिस्टर मा सब ओखतियों कु हिसाब लिख्यो।",
        "rekhā na rajisṭar mā sab okhatiyoṃ ku hisāb likhyo.",
        "re-kha na re-gis-ter ma sab okh-ti-yon ku hi-sab likh-yo",
        "रेखा=रेखा | न=ने | रजिस्टर मा=रजिस्टर में | सब ओखतियों कु हिसाब लिख्यो=सब दवाओं का हिसाब लिखा",
        [{"surface": "रेखा", "type": "person", "copied_verbatim": True}]
    ),
    (
        "कमला ने प्रसूति गृह के बाहर नवजात के परिजनों को बधाई दी।",
        "कमला न कमरा का भैर घर वाळों तैं बधाई दीनी।",
        "kamalā na kamarā kā bhair ghar vāḷoṃ taiṃ badhāī dīnī.",
        "kam-la na kam-ra ka bhair ghar va-lon tain badh-a-i di-ni",
        "कमला=कमला | न=ने | कमरा का भैर=कक्ष के बाहर | घर वाळों तैं बधाई दीनी=घर वालों को बधाई दी",
        [{"surface": "कमला", "type": "person", "copied_verbatim": True}]
    ),
    (
        "डॉक्टर ने पौड़ी के स्वास्थ्य शिविर में सैकड़ों मरीजों का परीक्षण किया।",
        "डॉक्टर न पौड़ी का शिविर मा भौत बिमारों तैं देख्यो।",
        "ḍŏkṭar na pauṛī kā shivir mā bhaut bimāroṃ taiṃ dekhyo.",
        "doc-tor na pau-di ka shi-vir ma bhaut bi-ma-ron tain dekh-yo",
        "डॉक्टर न=डॉक्टर ने | पौड़ी का शिविर मा=पौड़ी के शिविर में | भौत बिमारों तैं देख्यो=बहुत मरीजों को देखा",
        [{"surface": "पौड़ी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "नेगी जी ने अस्पताल के स्वच्छ परिसर की भूरि-भूरि प्रशंसा की।",
        "नेगी जी न अस्पताल का साफ चौक की भौत तारीफ करी।",
        "negī jī na aspatāl kā sāph chauk kī bhaut tārīph karī.",
        "ne-gi ji na as-pa-tal ka saf chauk ki bhaut ta-rif ka-ri",
        "नेगी=नेगी | जी न=जी ने | अस्पताल का साफ चौक की=अस्पताल के साफ परिसर की | भौत तारीफ करी=बहुत प्रशंसा की",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}]
    ),
    (
        "तीमारदार ने पर्चा काउंटर के सामने कतार में धैर्य से प्रतीक्षा की।",
        "मनखि पर्चा काउंटर का अगाड़ी लाइन मा चुपचाप बैठो।",
        "manakhi parchā kāuṃṭar kā agāṛī lāin mā chupachāp baiṭho.",
        "man-khi par-cha coun-ter ka a-ga-di line ma chup-chap bai-tho",
        "मनखि=व्यक्ति | पर्चा काउंटर का अगाड़ी=पर्चा काउंटर के सामने | लाइन मा=लाइन में | चुपचाप बैठो=शांति से बैठा",
        []
    ),
    (
        "नर्स ने रोगी के बाएं पैर पर आयोडीन का लेप लगाया।",
        "नर्स न बिमार का देबरा खूंटा पर दवा लगै।",
        "nars na bimār kā debarā khū~ṭā par davā lagai.",
        "nurse na bi-mar ka deb-ra khun-ta par da-wa la-gai",
        "नर्स न=नर्स ने | बिमार का देबरा खूंटा पर=मरीज के बाएं पैर पर | दवा लगै=दवा लगाई",
        []
    ),
    (
        "दीपक ने अस्पताल के कमरे में खिड़की का पर्दा हटाया।",
        "दीपक न अस्पताल का कमरा मा खिड़की कु पर्दो हटै।",
        "dīpak na aspatāl kā kamarā mā khiṛakī ku pardo haṭai.",
        "di-pak na as-pa-tal ka kam-ra ma khid-ki ku par-do ha-tai",
        "दीपक=दीपक | न=ने | अस्पताल का कमरा मा=अस्पताल के कमरे में | खिड़की कु पर्दो हटै=खिड़की का पर्दा हटाया",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश ने औषधालय के बाहर छायादार बांज के नीचे विश्राम किया।",
        "महेशन अस्पताल का भैर बांज का छां मा आराम करे।",
        "maheshan aspatāl kā bhair bāṃj kā chhāṃ mā ārām kare.",
        "ma-hesh-an as-pa-tal ka bhair banj ka chhan ma a-ram ka-re",
        "महेशन=महेश ने | अस्पताल का भैर=अस्पताल के बाहर | बांज का छां मा आराम करे=बांज की छांव में आराम किया",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश ने टिहरी के अस्पताल से सभी चिकित्सकीय रिपोर्ट एकत्र कीं।",
        "जगदीशन टिहरी का अस्पताल बटि सब कागजात जमा करिन।",
        "jagadīshan ṭiharī kā aspatāl baṭi sab kāgajāt jamā karin.",
        "jag-dish-an teh-ri ka as-pa-tal ba-ti sab ka-ga-jat ja-ma ka-rin",
        "जगदीशन=जगदीश ने | टिहरी का अस्पताल बटि=टिहरी के अस्पताल से | सब कागजात जमा करिन=कागजात एकत्र किए",
        [
            {"surface": "जगदीश", "type": "person", "copied_verbatim": True},
            {"surface": "टिहरी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "हरीश ने स्वास्थ्य केंद्र के मुख्य सूचना पटल पर नया फोन नंबर लिखा।",
        "हरीश न बोर्ड पर नौळो फोन नंबर लिख्यो।",
        "harīsh na borḍ par nauḷo phon naṃbar likhyo.",
        "ha-rish na board par nau-lo phone num-ber likh-yo",
        "हरीश=हरीश | न=ने | बोर्ड पर=बोर्ड पर | नौळो फोन नंबर लिख्यो=नया फोन नंबर लिखा",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}]
    )
]

# 60 pairs for C-ABLATIVE-BATI-01
# domain: school_education, register: casual_peer, length: medium_7_14
# construction: ablative_bati (Source/origin ONLY)
DATA_C2 = [
    # 1-10: Returning from school, village, classroom, library
    (
        "सुनीता दोपहर में स्कूल से पैदल चलकर अपने घर आई।",
        "सुनीता दुपहर मा स्कूल बटि हिंडिक घौर ऐ।",
        "sunitā dupahar mā skūl baṭi hiṃḍik ghaur ai.",
        "su-ni-ta du-pa-har ma school ba-ti hin-dik ghaur ai",
        "सुनीता=सुनीता | दुपहर मा=दोपहर में | स्कूल बटि=स्कूल से | हिंडिक घौर ऐ=पैदल घर आई",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बबीता टिहरी से नई किताबें और कापियां खरीदकर लाई।",
        "बबीता टिहरी बटि नौळी किताब अर कापी ल्है।",
        "babītā ṭiharī baṭi nauḷī kitāb ar kāpī lhai.",
        "ba-bi-ta teh-ri ba-ti nau-li ki-tab ar ka-pi lhai",
        "बबीता=बबीता | टिहरी बटि=टिहरी से | नौळी किताब अर कापी ल्है=नई किताबें और कापियां लाई",
        [
            {"surface": "बबीता", "type": "person", "copied_verbatim": True},
            {"surface": "टिहरी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "ममता ने वाचनालय से विज्ञान की सुंदर पुस्तक निकाली।",
        "ममता न किताब घर बटि विज्ञान की पोथी निकाली।",
        "mamatā na kitāb ghar baṭi vijñān kī pothī nikālī.",
        "mam-ta na ki-tab ghar ba-ti vig-yan ki po-thi ni-ka-li",
        "ममता=ममता | न=ने | किताब घर बटि=वाचनालय से | विज्ञान की पोथी निकाली=विज्ञान की पुस्तक निकाली",
        [{"surface": "ममता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "गीता पौड़ी के विद्यालय से प्रमाण पत्र लेकर वापस लौटी।",
        "गीता पौड़ी का स्कूल बटि कागज ल्हैक बौड़ी।",
        "gītā pauṛī kā skūl baṭi kāgaj lhaik bauṛī.",
        "gi-ta pau-di ka school ba-ti ka-gaj lhaik bau-di",
        "गीता=गीता | पौड़ी का स्कूल बटि=पौड़ी के स्कूल से | कागज ल्हैक बौड़ी=प्रमाण पत्र लेकर लौटी",
        [
            {"surface": "गीता", "type": "person", "copied_verbatim": True},
            {"surface": "पौड़ी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "रेखा ने अपने पुराने बस्ते से गणित की अभ्यास पुस्तिका निकाली।",
        "रेखा न अपणा बस्ता बटि गणित की कापी निकाली।",
        "rekhā na apaṇā bastā baṭi gaṇit kī kāpī nikālī.",
        "re-kha na ap-na bas-ta ba-ti ga-nit ki ka-pi ni-ka-li",
        "रेखा=रेखा | न=ने | अपणा बस्ता बटि=अपने बस्ते से | गणित की कापी निकाली=गणित की कापी निकाली",
        [{"surface": "रेखा", "type": "person", "copied_verbatim": True}]
    ),
    (
        "कमला कक्षा से बाहर आकर मैदान में खेलने लगी।",
        "कमला क्लास बटि भैर ऐक मैदान मा खेलण बैठी।",
        "kamalā klās baṭi bhair aik maidān mā khelaṇ baiṭhī.",
        "kam-la class ba-ti bhair aik mai-dan ma khel-an bai-thi",
        "कमला=कमला | क्लास बटि भैर ऐक=कक्षा से बाहर आकर | मैदान मा खेलण बैठी=मैदान में खेलने लगी",
        [{"surface": "कमला", "type": "person", "copied_verbatim": True}]
    ),
    (
        "नेगी जी के पुत्र ने प्राथमिक विद्यालय से अच्छी शिक्षा पाई।",
        "नेगी जी का नौना न स्कूल बटि बढ़िया पढ़ाई करी।",
        "negī jī kā naunā na skūl baṭi baṛhiyā paṛhāī karī.",
        "ne-gi ji ka nau-na na school ba-ti badh-i-ya padh-a-i ka-ri",
        "नेगी=नेगी | जी का नौना न=जी के बेटे ने | स्कूल बटि=स्कूल से | बढ़िया पढ़ाई करी=अच्छी पढ़ाई की",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}]
    ),
    (
        "दीपक ने शिक्षक के हाथ से पुरस्कार और पदक प्राप्त किया।",
        "दीपक न मास्टर जी का हाथ बटि इनाम लीनी।",
        "dīpak na māsṭar jī kā hāth baṭi inām līnī.",
        "di-pak na mas-ter ji ka hath ba-ti i-nam li-ni",
        "दीपक=दीपक | न=ने | मास्टर जी का हाथ बटि=शिक्षक के हाथ से | इनाम लीनी=इनाम लिया",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश घने बण से पगडंडी पकड़कर रोज स्कूल जाता है।",
        "महेश बण बटि डांडी पकड़िक रोज स्कूल जांदु च।",
        "mahesh baṇ baṭi ḍāṃḍī pakaṛik roj skūl jāṃdu ch.",
        "ma-hesh ban ba-ti dan-di pak-dik roj school jan-du ch",
        "महेश=महेश | बण बटि=जंगल से | डांडी पकड़िक=पगडंडी पकड़कर | रोज स्कूल जांदु च=रोज स्कूल जाता है",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश ने विशाल डाळि से मीठे फल तोड़कर साथियों को बांटे।",
        "जगदीशन डाळि बटि फल तोड़ीक संगियों तैं बांडिन।",
        "jagadīshan dāḷi baṭi phal toṛīk saṃgiyoṃ taiṃ bāṃḍin.",
        "jag-dish-an da-li ba-ti phal tod-ik san-gi-yon tain ban-din",
        "जगदीशन=जगदीश ने | डाळि बटि फल तोड़ीक=पेड़ से फल तोड़कर | संगियों तैं बांडिन=साथियों को बांटे",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),

    # 11-20: Origin points: shop, house, master ji, village, table
    (
        "हरीश ने नेगी जी की दुकान से सुंदर कलम खरीदी।",
        "हरीश न नेगी जी की दुकान बटि कलम खरीदी।",
        "harīsh na negī jī kī dukān baṭi kalam kharīdī.",
        "ha-rish na ne-gi ji ki du-kan ba-ti ka-lam kha-ri-di",
        "हरीश=हरीश | न=ने | नेगी=नेगी | जी की दुकान बटि=जी की दुकान से | कलम खरीदी=कलम खरीदी",
        [
            {"surface": "हरीश", "type": "person", "copied_verbatim": True},
            {"surface": "नेगी", "type": "person", "copied_verbatim": True}
        ]
    ),
    (
        "विनोद पुस्तकालय से ली हुई पुस्तक समय पर लौटाने गया।",
        "विनोद लाइब्रेरी बटि ल्ही पोथी वखत पर बौड़ाण गे।",
        "vinod lāibrerī baṭi lhī pothī vakhat par bauṛāṇ ge.",
        "vi-nod li-bra-ry ba-ti lhi po-thi va-khat par bau-dan ge",
        "विनोद=विनोद | लाइब्रेरी बटि ल्ही पोथी=पुस्तकालय से ली पुस्तक | वखत पर बौड़ाण गे=समय पर लौटाने गया",
        [{"surface": "विनोद", "type": "person", "copied_verbatim": True}]
    ),
    (
        "प्रकाश अपने गांव से चलकर सुबह की प्रार्थना सभा में पहुंचा।",
        "प्रकाश गौं बटि हिंडिक सबेर की सभा मा पहुँचो।",
        "prakāsh gauṃ baṭi hiṃḍik saber kī sabhā mā pau~chho.",
        "pra-kash gaun ba-ti hin-dik sa-ber ki sa-bha ma paun-chho",
        "प्रकाश=प्रकाश | गौं बटि हिंडिक=गांव से चलकर | सबेर की सभा मा पहुँचो=सुबह की सभा में पहुंचा",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "ब्वै ने सुबह घर से अपने लाडले बच्चे को स्कूल भेजा।",
        "ब्वैन घौर बटि अपणा नौना तैं स्कूल भेज्यो।",
        "bwain ghaur baṭi apaṇā naunā taiṃ skūl bhejyo.",
        "bwain ghaur ba-ti ap-na nau-na tain school bhej-yo",
        "ब्वैन=माँ ने | घौर बटि=घर से | अपणा नौना तैं=अपने बच्चे को | स्कूल भेज्यो=स्कूल भेजा",
        []
    ),
    (
        "बुबा जी ने दूर के बाज़ार से लड़के के लिए नया बस्ता खरीदा।",
        "बुबा जी न बाज़ार बटि नौना खातिर बस्तो खरीदो।",
        "bubā jī na bāzār baṭi naunā khātir basto kharīdo.",
        "bu-ba ji na ba-zar ba-ti nau-na kha-tir bas-to kha-ri-do",
        "बुबा जी न=पिता जी ने | बाज़ार बटि=बाज़ार से | नौना खातिर बस्तो खरीदो=लड़के के लिए बस्ता खरीदा",
        [{"surface": "बाज़ार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दादी जी ने अपने छोटे नाति को घर से विदा किया।",
        "दादी न अपणा नाति तैं घौर बटि स्कूल भेज्यो।",
        "dādī na apaṇā nāti taiṃ ghaur baṭi skūl bhejyo.",
        "da-di na ap-na na-ti tain ghaur ba-ti school bhej-yo",
        "दादी न=दादी ने | अपणा नाति तैं=अपने नाति को | घौर बटि=घर से | स्कूल भेज्यो=स्कूल भेजा",
        []
    ),
    (
        "चाचा जी ने अपनी पुरानी अलमारी से पुरानी किताबें निकालीं।",
        "चाचा जी न अलमारी बटि पुरानी पोथी निकालिन।",
        "chāchā jī na alamārī baṭi purānī pothī nikālin.",
        "cha-cha ji na al-ma-ri ba-ti pu-ra-ni po-thi ni-ka-lin",
        "चाचा जी न=चाचा जी ने | अलमारी बटि=अलमारी से | पुरानी पोथी निकालिन=पुरानी किताबें निकालीं",
        []
    ),
    (
        "दादा जी ने मंदिर से निकलकर बच्चों को आशीर्वाद दिया।",
        "दादा जी न मंदिर बटि निकळिक नौनों तैं अशीस दीनी।",
        "dādā jī na maṃdir baṭi nikaḷik naunoṃ taiṃ ashīs dīnī.",
        "da-da ji na man-dir ba-ti ni-ka-lik nau-non tain a-shis di-ni",
        "दादा जी न=दादा जी ने | मंदिर बटि निकळिक=मंदिर से निकलकर | नौनों तैं अशीस दीनी=बच्चों को आशीर्वाद दिया",
        []
    ),
    (
        "दुकानदार ने अपनी दुकान से सभी पुरानी कापियां बेचीं।",
        "दुकानदार न दुकान बटि सब पुरानी कापी बेचीन।",
        "dukānadār na dukān baṭi sab purānī kāpī bechīn.",
        "du-kan-dar na du-kan ba-ti sab pu-ra-ni ka-pi be-chin",
        "दुकानदार न=दुकानदार ने | दुकान बटि=दुकान से | सब पुरानी कापी बेचीन=सब पुरानी कापियां बेचीं",
        []
    ),
    (
        "शिक्षक ने मेज से चौक उठाकर श्यामपट्ट पर सुंदर अक्षर लिखे।",
        "मास्टर जी न मेज बटि खड़िया उठैक बोर्ड पर लिख्यो।",
        "māsṭar jī na mej baṭi khaṛiyā uṭhaik borḍ par likhyo.",
        "mas-ter ji na mej ba-ti kha-di-ya uth-aik board par likh-yo",
        "मास्टर जी न=शिक्षक ने | मेज बटि=मेज से | खड़िया उठैक=चौक उठाकर | बोर्ड पर लिख्यो=बोर्ड पर लिखा",
        []
    ),

    # 21-30: Forest, trees, bus stop, playground, classroom
    (
        "सुनीता ने विद्यालय के बगीचे से ताजे लाल फूल तोड़े।",
        "सुनीता न फुलवारी बटि ताता फूल तोड़िन।",
        "sunitā na phulavārī baṭi tātā phūl toṛin.",
        "su-ni-ta na phul-wa-ri ba-ti ta-ta phul tod-in",
        "सुनीता=सुनीता | न=ने | फुलवारी बटि=बगीचे से | ताता फूल तोड़िन=ताजे फूल तोड़े",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बबीता ने खेल के मैदान से अपनी खोई हुई गेंद ढूंढी।",
        "बबीता न मैदान बटि अपणी गेंदी खोजी।",
        "babītā na maidān baṭi apaṇī geṃdī khojī.",
        "ba-bi-ta na mai-dan ba-ti ap-ni gen-di kho-ji",
        "बबीता=बबीता | न=ने | मैदान बटि=मैदान से | अपणी गेंदी खोजी=अपनी गेंद ढूंढी",
        [{"surface": "बबीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "ममता ने बस स्टैंड से स्कूल तक तेज दौड़ लगाई।",
        "ममता न बस अड्डा बटि स्कूल तक दौड़ लगै।",
        "mamatā na bas aḍḍā baṭi skūl tak dauṛ lagai.",
        "mam-ta na bus stan-da ba-ti school tak daud la-gai",
        "ममता=ममता | न=ने | बस अड्डा बटि=बस स्टैंड से | स्कूल तक दौड़ लगै=स्कूल तक दौड़ लगाई",
        [{"surface": "ममता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "गीता ने अलमारी के ऊपरी खाने से भूगोल का नक्शा निकाला।",
        "गीता न अलमारी बटि नक्शा निकालिन।",
        "gītā na alamārī baṭi nakshā nikālin.",
        "gi-ta na al-ma-ri ba-ti nak-sha ni-ka-lin",
        "गीता=गीता | न=ने | अलमारी बटि=अलमारी से | नक्शा निकालिन=नक्शा निकाला",
        [{"surface": "गीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "रेखा ने टिहरी के केंद्र से परीक्षा का प्रवेश पत्र प्राप्त किया।",
        "रेखा न टिहरी बटि परीक्षा कु प्रवेश पत्र ल्हीनी।",
        "rekhā na ṭiharī baṭi parīkṣā ku pravesh patr lhīnī.",
        "re-kha na teh-ri ba-ti pa-rik-sha ku pra-vesh pat-ra lhi-ni",
        "रेखा=रेखा | न=ने | टिहरी बटि=टिहरी से | परीक्षा कु प्रवेश पत्र ल्हीनी=प्रवेश पत्र प्राप्त किया",
        [
            {"surface": "रेखा", "type": "person", "copied_verbatim": True},
            {"surface": "टिहरी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "कमला ने पौड़ी के पुस्तकालय से इतिहास की मोटी किताब ली।",
        "कमला न पौड़ी की लाइब्रेरी बटि मोटी पोथी ल्ही।",
        "kamalā na pauṛī kī lāibrerī baṭi moṭī pothī lhī.",
        "kam-la na pau-di ki li-bra-ry ba-ti mo-ti po-thi lhi",
        "कमला=कमला | न=ने | पौड़ी की लाइब्रेरी बटि=पौड़ी के पुस्तकालय से | मोटी पोथी ल्ही=मोटी किताब ली",
        [
            {"surface": "कमला", "type": "person", "copied_verbatim": True},
            {"surface": "पौड़ी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "नेगी जी के भतीजे ने कॉलेज के छात्रावास से छुट्टी मांगी।",
        "नेगी जी का भतीजा न हास्टल बटि छुट्टी मांगी।",
        "negī jī kā bhatījā na hāsṭal baṭi chhuṭṭī māṃgī.",
        "ne-gi ji ka bha-ti-ja na hos-tel ba-ti chhut-ti man-gi",
        "नेगी=नेगी | जी का भतीजा न=जी के भतीजे ने | हास्टल बटि=छात्रावास से | छुट्टी मांगी=छुट्टी मांगी",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}]
    ),
    (
        "दीपक ने कक्षा की खिड़की से बाहर उड़ती चिड़िया देखी।",
        "दीपक न खिड़की बटि भैर उड़दी चड़ी देखी।",
        "dīpak na khiṛakī baṭi bhair uṛadī chaṛī dekhī.",
        "di-pak na khid-ki ba-ti bhair ud-di cha-di dekh-i",
        "दीपक=दीपक | न=ने | खिड़की बटि=खिड़की से | भैर उड़दी चड़ी देखी=बाहर उड़ती चिड़िया देखी",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश ने प्रयोगशाला से रासायनिक घोल की शीशी सावधानी से उठाई।",
        "महेशन प्रयोगशाला बटि शीशी उठै।",
        "maheshan prayogashālā baṭi shīshī uṭhai.",
        "ma-hesh-an pra-yog-sha-la ba-ti shi-shi uth-ai",
        "महेशन=महेश ने | प्रयोगशाला बटि=प्रयोगशाला से | शीशी उठै=शीशी उठाई",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश ने पेड़ की डाल से सूखी टहनियां नीचे गिराईं।",
        "जगदीशन डाळि बटि सूखी लाठी भूईं गिरी।",
        "jagadīshan dāḷi baṭi sūkhī lāṭhī bhūīṃ girī.",
        "jag-dish-an da-li ba-ti su-khi la-thi bhuin gi-ri",
        "जगदीशन=जगदीश ने | डाळि बटि=पेड़ की डाल से | सूखी लाठी भूईं गिरी=सूखी लकड़ी नीचे गिराई",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),

    # 31-40: Friends walking, bells ringing, returning home, stationery
    (
        "हरीश छुट्टी की घंटी बजते ही कमरे से तेजी से निकला।",
        "हरीश घंटी बजणा पर कमरा बटि जोर से निकळ्यो।",
        "harīsh ghaṃṭī bajaṇā par kamarā baṭi jor se nikaḷyo.",
        "ha-rish ghan-ti baj-na par kam-ra ba-ti jor se ni-kal-yo",
        "हरीश=हरीश | घंटी बजणा पर=घंटी बजने पर | कमरा बटि=कमरे से | जोर से निकळ्यो=तेजी से निकला",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "विनोद ने प्रधानाचार्य के कार्यालय से अपना स्थानांतरण प्रमाण पत्र लिया।",
        "विनोद न दफ्तर बटि अपणा कागज ल्हीनी।",
        "vinod na daphatar baṭi apaṇā kāgaj lhīnī.",
        "vi-nod na daf-tar ba-ti ap-na ka-gaj lhi-ni",
        "विनोद=विनोद | न=ने | दफ्तर बटि=कार्यालय से | अपणा कागज ल्हीनी=कागज लिया",
        [{"surface": "विनोद", "type": "person", "copied_verbatim": True}]
    ),
    (
        "प्रकाश अपने सहपाठी के घर से गृहकार्य की कापी लाया।",
        "प्रकाश संगी का घौर बटि होमवर्क की कापी ल्हायो।",
        "prakāsh saṃgī kā ghaur baṭi homavark kī kāpī lhāyo.",
        "pra-kash san-gi ka ghaur ba-ti home-work ki ka-pi lha-yo",
        "प्रकाश=प्रकाश | संगी का घौर बटि=साथी के घर से | होमवर्क की कापी ल्हायो=गृहकार्य की कापी लाया",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "लड़की ने मंच से उतरकर अपनी अध्यापिका के चरण छुए।",
        "नौनी न मंच बटि उतरिक गुरुजी की धोक दीनी।",
        "naunī na maṃch baṭi utarik gurujī kī dhok dīnī.",
        "nau-ni na manch ba-ti ut-rik gu-ru-ji ki dhok di-ni",
        "नौनी न=लड़की ने | मंच बटि उतरिक=मंच से उतरकर | गुरुजी की धोक दीनी=गुरुजी के चरण छुए",
        []
    ),
    (
        "लड़के ने खेल के कमरे से फुटबॉल निकालकर मित्रों को दी।",
        "नौनु न कमरा बटि बाल निकालिक संगियों तैं दीनी।",
        "naunu na kamarā baṭi bāl nikālik saṃgiyoṃ taiṃ dīnī.",
        "nau-nu na kam-ra ba-ti ball ni-ka-lik san-gi-yon tain di-ni",
        "नौनु न=लड़के ने | कमरा बटि=कमरे से | बाल निकालिक=गेंद निकालकर | संगियों तैं दीनी=साथियों को दी",
        []
    ),
    (
        "सुनीता ने घर से निकलते समय अपनी मां के पैर छुए।",
        "सुनीता न घौर बटि निकळदा वखत ब्वै की धोक लीनी।",
        "sunitā na ghaur baṭi nikaḷadā vakhat bwai kī dhok līnī.",
        "su-ni-ta na ghaur ba-ti ni-kal-da va-khat bwai ki dhok li-ni",
        "सुनीता=सुनीता | न=ने | घौर बटि निकळदा वखत=घर से निकलते समय | ब्वै की धोक लीनी=माँ के पैर छुए",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बबीता ने विद्यालय के जलपान गृह से ताजी समोसा प्लेट ली।",
        "बबीता न कैंटीन बटि तातो समोसो ल्हीनी।",
        "babītā na kaiṃṭīn baṭi tāto samoso lhīnī.",
        "ba-bi-ta na can-teen ba-ti ta-to sa-mo-so lhi-ni",
        "बबीता=बबीता | न=ने | कैंटीन बटि=कैंटीन से | तातो समोसो ल्हीनी=ताजा समोसा लिया",
        [{"surface": "बबीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "ममता ने टिहरी के मुख्य बस अड्डे से सीधी बस पकड़ी।",
        "ममता न टिहरी का अड्डा बटि सीधी बस पकड़ी।",
        "mamatā na ṭiharī kā aḍḍā baṭi sīdhī bas pakaṛī.",
        "mam-ta na teh-ri ka ad-da ba-ti si-dhi bus pak-di",
        "ममता=ममता | न=ने | टिहरी का अड्डा बटि=टिहरी के अड्डे से | सीधी बस पकड़ी=सीधी बस पकड़ी",
        [
            {"surface": "ममता", "type": "person", "copied_verbatim": True},
            {"surface": "टिहरी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "गीता ने पौड़ी के डाकघर से शैक्षिक पत्रिका का पार्सल लिया।",
        "गीता न पौड़ी का डाकघर बटि पत्रिका ल्हीनी।",
        "gītā na pauṛī kā ḍākaghar baṭi patrikā lhīnī.",
        "gi-ta na pau-di ka dak-ghar ba-ti pat-ri-ka lhi-ni",
        "गीता=गीता | न=ने | पौड़ी का डाकघर बटि=पौड़ी के डाकघर से | पत्रिका ल्हीनी=पत्रिका ली",
        [
            {"surface": "गीता", "type": "person", "copied_verbatim": True},
            {"surface": "पौड़ी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "रेखा ने विद्यालय के सभागार से अपनी खोई हुई छतरी पाई।",
        "रेखा न हाल बटि अपणी छतरी पाई।",
        "rekhā na hāl baṭi apaṇī chhatarī pāī.",
        "re-kha na hall ba-ti ap-ni chhat-ri pa-i",
        "रेखा=रेखा | न=ने | हाल बटि=हॉल से | अपणी छतरी पाई=अपनी छतरी पाई",
        [{"surface": "रेखा", "type": "person", "copied_verbatim": True}]
    ),

    # 41-50: Leaving school premises, returning, stationery items
    (
        "कमला ने दर्जी की दुकान से नई स्कूली पोशाक सिलवाई।",
        "कमला न दर्जी की दुकान बटि नौळी वर्दी सिलै।",
        "kamalā na darjī kī dukān baṭi nauḷī vardī silai.",
        "kam-la na dar-ji ki du-kan ba-ti nau-li var-di si-lai",
        "कमला=कमला | न=ने | दर्जी की दुकान बटि=दर्जी की दुकान से | नौळी वर्दी सिलै=नई वर्दी सिलवाई",
        [{"surface": "कमला", "type": "person", "copied_verbatim": True}]
    ),
    (
        "नेगी जी के छोटे बेटे ने मंच से मधुर लोकगीत गाया।",
        "नेगी जी का नौना न मंच बटि सुंदर गीत गायो।",
        "negī jī kā naunā na maṃch baṭi suṃdar gīt gāyo.",
        "ne-gi ji ka nau-na na manch ba-ti sun-dar git ga-yo",
        "नेगी=नेगी | जी का नौना न=जी के बेटे ने | मंच बटि=मंच से | सुंदर गीत गायो=सुंदर गीत गाया",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}]
    ),
    (
        "दीपक ने स्कूल के मुख्य फाटक से बाहर निकलकर मित्रों को पुकारा।",
        "दीपक न फाटक बटि भैर निकळिक संगियों तैं बुलै।",
        "dīpak na phāṭak baṭi bhair nikaḷik saṃgiyoṃ taiṃ bulai.",
        "di-pak na pha-tak ba-ti bhair ni-ka-lik san-gi-yon tain bu-lai",
        "दीपक=दीपक | न=ने | फाटक बटि भैर निकळिक=फाटक से बाहर निकलकर | संगियों तैं बुलै=साथियों को बुलाया",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश ने नदी के पुल से गुजरकर अपने स्कूल की राह नापी।",
        "महेश पुळ बटि जाइक अपणा स्कूल गे।",
        "mahesh puḷ baṭi jāik apaṇā skūl ge.",
        "ma-hesh pul ba-ti ja-ik ap-na school ge",
        "महेश=महेश | पुळ बटि जाइक=पुल से जाकर | अपणा स्कूल गे=अपने स्कूल गया",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जगदीश ने पहाड़ी रास्ते से तेज चलकर पहली घंटी सुनी।",
        "जगदीश डांडी बटि हिंडिक पैली घंटी सुणी।",
        "jagadīsh ḍāṃḍī baṭi hiṃḍik pailī ghaṃṭī suṇī.",
        "jag-dish dan-di ba-ti hin-dik pai-li ghan-ti su-ni",
        "जगदीश=जगदीश | डांडी बटि हिंडिक=रास्ते से चलकर | पैली घंटी सुणी=पहली घंटी सुनी",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "हरीश ने अलमारी के दराज से अपनी खोई हुई पेंसिल पाई।",
        "हरीश न दराज बटि अपणी पेंसिल निकाली।",
        "harīsh na darāj baṭi apaṇī peṃsil nikālī.",
        "ha-rish na da-raj ba-ti ap-ni pen-cil ni-ka-li",
        "हरीश=हरीश | न=ने | दराज बटि=दराज से | अपणी पेंसिल निकाली=अपनी पेंसिल निकाली",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}]
    ),
    (
        "विनोद ने टिहरी के बस डिपो से सुबह की पहली बस ली।",
        "विनोद न टिहरी का डिपो बटि सबेर की बस ल्हीनी।",
        "vinod na ṭiharī kā ḍipo baṭi saber kī bas lhīnī.",
        "vi-nod na teh-ri ka de-pot ba-ti sa-ber ki bus lhi-ni",
        "विनोद=विनोद | न=ने | टिहरी का डिपो बटि=टिहरी के डिपो से | सबेर की बस ल्हीनी=सुबह की बस ली",
        [
            {"surface": "विनोद", "type": "person", "copied_verbatim": True},
            {"surface": "टिहरी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "प्रकाश ने पौड़ी के शिक्षा कार्यालय से अपनी छात्रवृत्ति प्राप्त की।",
        "प्रकाश न पौड़ी का दफ्तर बटि छात्रवृत्ति ल्हीनी।",
        "prakāsh na pauṛī kā daphatar baṭi chhātravṛtti lhīnī.",
        "pra-kash na pau-di ka daf-tar ba-ti chhat-ra-vrit-ti lhi-ni",
        "प्रकाश=प्रकाश | न=ने | पौड़ी का दफ्तर बटि=पौड़ी के कार्यालय से | छात्रवृत्ति ल्हीनी=छात्रवृत्ति ली",
        [
            {"surface": "प्रकाश", "type": "person", "copied_verbatim": True},
            {"surface": "पौड़ी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "लड़की ने विद्यालय के बगीचे से ताजे गेंदे के फूल चुने।",
        "नौनी न फुलवारी बटि गेंदा का फूल चुणिन।",
        "naunī na phulavārī baṭi geṃdā kā phūl chuṇin.",
        "nau-ni na phul-wa-ri ba-ti gen-da ka phul chu-nin",
        "नौनी न=लड़की ने | फुलवारी बटि=बगीचे से | गेंदा का फूल चुणिन=गेंदे के फूल चुने",
        []
    ),
    (
        "लड़के ने कक्षा की पहली पंक्ति से उठकर प्रश्न पूछा।",
        "नौनु न पैली लाइन बटि उठिक सवाल पूंछे।",
        "naunu na pailī lāin baṭi uṭhik savāl pūṃchhe.",
        "nau-nu na pai-li line ba-ti uth-ik sa-wal pun-chhe",
        "नौनु न=लड़के ने | पैली लाइन बटि उठिक=पहली पंक्ति से उठकर | सवाल पूंछे=प्रश्न पूछा",
        []
    ),

    # 51-60: Final 10 pairs covering various student origin points
    (
        "सुनीता ने घर की छत से पहाड़ की सुंदर चोटियां देखीं।",
        "सुनीता न छथ बटि डांडा की धार देखी।",
        "sunitā na chhath baṭi ḍāṃḍā kī dhār dekhī.",
        "su-ni-ta na chhath ba-ti dan-da ki dhar dekh-i",
        "सुनीता=सुनीता | न=ने | छथ बटि=छत से | डांडा की धार देखी=पहाड़ की चोटी देखी",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बबीता ने अपने बक्से से पुरानी मार्कशीट और सनद निकाली।",
        "बबीता न बक्सा बटि अपणी मार्कशीट निकाली।",
        "babītā na baksā baṭi apaṇī mārkashīṭ nikālī.",
        "ba-bi-ta na bak-sa ba-ti ap-ni mark-sheet ni-ka-li",
        "बबीता=बबीता | न=ने | बक्सा बटि=बक्से से | अपणी मार्कशीट निकाली=अपनी मार्कशीट निकाली",
        [{"surface": "बबीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "ममता ने कंप्यूटर लैब से प्रिंट आउट लेकर शिक्षक को दिखाया।",
        "ममता न कंप्यूटर रूम बटि प्रिंट ल्हैक मास्टर तैं देखै।",
        "mamatā na kaṃpyūṭar rūm baṭi priṃṭ lhaik māsṭar taiṃ dekhai.",
        "mam-ta na com-pu-ter room ba-ti print lhaik mas-ter tain dekh-ai",
        "ममता=ममता | न=ने | कंप्यूटर रूम बटि=कंप्यूटर कक्ष से | प्रिंट ल्हैक=प्रिंट लेकर | मास्टर तैं देखै=शिक्षक को दिखाया",
        [{"surface": "ममता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "गीता ने खेल के मैदान से धूल भरे जूते साफ किए।",
        "गीता न मैदान बटि ऐक जूता साफ करिन।",
        "gītā na maidān baṭi aik jūtā sāph karin.",
        "gi-ta na mai-dan ba-ti aik ju-ta saf ka-rin",
        "गीता=गीता | न=ने | मैदान बटि ऐक=मैदान से आकर | जूता साफ करिन=जूते साफ किए",
        [{"surface": "गीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "रेखा ने अपनी सहेली के हाथ से गर्म चाय का प्याला लिया।",
        "रेखा न संगी का हाथ बटि ताती चा ल्हीनी।",
        "rekhā na saṃgī kā hāth baṭi tātī chā lhīnī.",
        "re-kha na san-gi ka hath ba-ti ta-ti cha lhi-ni",
        "रेखा=रेखा | न=ने | संगी का हाथ बटि=सहेली के हाथ से | ताती चा ल्हीनी=गरम चाय ली",
        [{"surface": "रेखा", "type": "person", "copied_verbatim": True}]
    ),
    (
        "कमला ने विद्यालय के नल से ठंडा पानी बोतल में भरा।",
        "कमला न धारा बटि ठंडो पाणी बोतल मा भर्यो।",
        "kamalā na dhārā baṭi ṭhaṃḍo pāṇī botal mā bharyo.",
        "kam-la na dha-ra ba-ti than-do pa-ni bo-tal ma bhar-yo",
        "कमला=कमला | न=ने | धारा बटि=नल से | ठंडो पाणी=ठंडा पानी | बोतल मा भर्यो=बोतल में भरा",
        [{"surface": "कमला", "type": "person", "copied_verbatim": True}]
    ),
    (
        "नेगी जी ने दूर के गांव से आए नए शिक्षक का स्वागत किया।",
        "नेगी जी न गौं बटि आया नौळा मास्टर कु स्वागत करे।",
        "negī jī na gauṃ baṭi āyā nauḷā māsṭar ku svāgat kare.",
        "ne-gi ji na gaun ba-ti a-ya nau-la mas-ter ku swa-gat ka-re",
        "नेगी=नेगी | जी न=जी ने | गौं बटि आया=गांव से आए | नौळा मास्टर कु स्वागत करे=नए शिक्षक का स्वागत किया",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}]
    ),
    (
        "दीपक ने छात्रावास की रसोई से गरमा-गरम रोटियां लीं।",
        "दीपक न रसोई बटि ताती रोटी लीनी।",
        "dīpak na rasoī baṭi tātī roṭī līnī.",
        "di-pak na ra-so-i ba-ti ta-ti ro-ti li-ni",
        "दीपक=दीपक | न=ने | रसोई बटि=रसोई से | ताती रोटी लीनी=गरम रोटी ली",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}]
    ),
    (
        "महेश ने टिहरी के मुख्य मार्ग से होकर गांव की डगर पकड़ी।",
        "महेश टिहरी का रास्ता बटि गौं गे।",
        "mahesh ṭiharī kā rāstā baṭi gauṃ ge.",
        "ma-hesh teh-ri ka ras-ta ba-ti gaun ge",
        "महेश=महेश | टिहरी का रास्ता बटि=टिहरी के रास्ते से | गौं गे=गांव गया",
        [
            {"surface": "महेश", "type": "person", "copied_verbatim": True},
            {"surface": "टिहरी", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "जगदीश ने पौड़ी की ढलान से उतरकर अपनी साइकिल चलाई।",
        "जगदीश पौड़ी बटि उतरिक साइकिल चल्लै।",
        "jagadīsh pauṛī baṭi utarik sāikil challai.",
        "jag-dish pau-di ba-ti ut-rik cy-cle chal-lai",
        "जगदीश=जगदीश | पौड़ी बटि उतरिक=पौड़ी से उतरकर | साइकिल चल्लै=साइकिल चलाई",
        [
            {"surface": "जगदीश", "type": "person", "copied_verbatim": True},
            {"surface": "पौड़ी", "type": "place", "copied_verbatim": True}
        ]
    )
]

def main():
    records = []
    seq = 1

    for hi, gbm, rom, pron, gloss, ents in DATA_C1:
        rec = {
            "id": f"V3-B23-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["postposition_locative_ma", "copula_present"],
            "domain": "health_clinic",
            "register": "formal_written",
            "honorific_tier": "aap",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "medium",
            "source_rule": "postposition_locative_ma",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-LOCATIVE-MA-PAR-02",
            "batch_id": "B-23",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    for hi, gbm, rom, pron, gloss, ents in DATA_C2:
        rec = {
            "id": f"V3-B23-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["postposition_ablative_origin", "copula_present"],
            "domain": "school_education",
            "register": "casual_peer",
            "honorific_tier": "tum",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "medium",
            "source_rule": "postposition_ablative_origin",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-ABLATIVE-BATI-01",
            "batch_id": "B-23",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    out_path = Path("data/staging/v3_candidates/B-23.raw.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(records)} records to {out_path}")

if __name__ == "__main__":
    main()
