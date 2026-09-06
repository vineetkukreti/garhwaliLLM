#!/usr/bin/env python3
"""
Generator script for Batch B-25.
Total: 175 pairs.
Cells:
- C-COMITATIVE-DAGAD-01: 50 pairs (migration_city, casual_peer, medium_7_14)
  note: दगड़/दगड़ि, never के साथ.
- C-COMITATIVE-DAGAD-02: 50 pairs (folk_proverbs, respectful_elder, medium_7_14)
  note: दगड़/दगड़ि, never के साथ.
- C-ADJECTIVE-CONCORD-01: 75 pairs (modern_tech, casual_peer, short_3_6)
  note: -उ/-इ/-आ with head noun.
"""
import json
from pathlib import Path

# 50 pairs for C-COMITATIVE-DAGAD-01
# domain: migration_city, register: casual_peer, length: medium_7_14
# construction: comitative_dagad (दगड़ / दगड़ि)
DATA_C1 = [
    (
        "चौहान अपने चाचा के साथ दिल्ली में नौकरी करता है।",
        "चौहान अपणा काका दगड़ दिल्ली मा नौकरी करदु च।",
        "chauhān apaṇā kākā dagaṛ dillī mā naukarī karadu ch.",
        "chau-han ap-na ka-ka da-gad dil-li ma nau-kri kar-du ch",
        "चौहान=चौहान | अपणा काका दगड़=चाचा के साथ | दिल्ली मा=दिल्ली में | नौकरी करदु च=नौकरी करता है",
        [
            {"surface": "चौहान", "type": "person", "copied_verbatim": True},
            {"surface": "दिल्ली", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "धस्माना अपनी चाची के साथ ऋषिकेश में किराए पर रहता है।",
        "धस्माना अपणी काकी दगड़ि ऋषिकेश मा किरायो पर रौंदु च।",
        "dhasmānā apaṇī kākī dagaṛi ṛṣikesh mā kirāyo par raundu ch.",
        "dhas-ma-na ap-ni ka-ki da-gdi ri-shi-kesh ma ki-ra-yo par raun-du ch",
        "धस्माना=धस्माना | अपणी काकी दगड़ि=चाची के साथ | ऋषिकेश मा=ऋषिकेश में | किरायो पर रौंदु च=किराए पर रहता है",
        [
            {"surface": "धस्माना", "type": "person", "copied_verbatim": True},
            {"surface": "ऋषिकेश", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "नौटियाल अपने बड़े भाई के साथ शहर में होटल चलाता है।",
        "नौटियाल अपणा दाजु दगड़ शहर मा होटल चलौंदु च।",
        "nauṭiyāl apaṇā dāju dagaṛ shahar mā hoṭal chalaundu ch.",
        "nau-ti-yal ap-na da-ju da-gad sha-har ma ho-tel cha-laun-du ch",
        "नौटियाल=नौटियाल | अपणा दाजु दगड़=बड़े भाई के साथ | शहर मा=शहर में | होटल चलौंदु च=होटल चलाता है",
        [{"surface": "नौटियाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "लड़का अपने पिता के साथ गोपेश्वर से काम पर गया।",
        "नौनु अपणा बुबा दगड़ि गोपेश्वर बटि काम पर गे।",
        "naunu apaṇā bubā dagaṛi gopeshvar baṭi kām par ge.",
        "nau-nu ap-na bu-ba da-gdi go-pesh-war ba-ti kam par ge",
        "नौनु=लड़का | अपणा बुबा दगड़ि=पिता के साथ | गोपेश्वर बटि=गोपेश्वर से | काम पर गे=काम पर गया",
        [{"surface": "गोपेश्वर", "type": "place", "copied_verbatim": True}]
    ),
    (
        "लड़की अपनी मां के साथ केदारनाथ रास्ते पर दुकान चलाती है।",
        "नौनी अपणी ब्वै दगड़ केदारनाथ बाटा मा दुकान चलौंदी च।",
        "naunī apaṇī bwai dagaṛ kedāranāth bāṭā mā dukān chalaundī ch.",
        "nau-ni ap-ni bwai da-gad ke-dar-nath ba-ta ma du-kan cha-laun-di ch",
        "नौनी=लड़की | अपणी ब्वै दगड़=माँ के साथ | केदारनाथ बाटा मा=केदारनाथ रास्ते में | दुकान चलौंदी च=दुकान चलाती है",
        [{"surface": "केदारनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "मामा अपने भांजे के साथ शहर में कमरा ढूंढता है।",
        "मामा अपणा भांजा दगड़ि शहर मा कमरो खोजदु च।",
        "māmā apaṇā bhāṃjā dagaṛi shahar mā kamaro khojadu ch.",
        "ma-ma ap-na bhan-ja da-gdi sha-har ma kam-ro khoj-du ch",
        "मामा=मामा | अपणा भांजा दगड़ि=भांजे के साथ | शहर मा=शहर में | कमरो खोजदु च=कमरा ढूंढता है",
        []
    ),
    (
        "मामी अपनी ननद के साथ ऋषिकेश के आश्रम में समय बिताती हैं।",
        "मामी अपणी ननद दगड़ ऋषिकेश का आश्रम मा वखत बितौंदी च।",
        "māmī apaṇī nanad dagaṛ ṛṣikesh kā āshram mā vakhat bitaundī ch.",
        "ma-mi ap-ni na-nad da-gad ri-shi-kesh ka ash-ram ma va-khat bi-taun-di ch",
        "मामी=मामी | अपणी ननद दगड़=ननद के साथ | ऋषिकेश का आश्रम मा=ऋषिकेश के आश्रम में | वखत बितौंदी च=समय बिताती हैं",
        [{"surface": "ऋषिकेश", "type": "place", "copied_verbatim": True}]
    ),
    (
        "बहू अपनी सास के साथ शहर में मंडुआ और झंगोरा पकाती है।",
        "ब्वारी अपणी सस्या दगड़ि शहर मा मंडुवा अर झंगोरा पकौंदी च।",
        "bvārī apaṇī sasyā dagaṛi shahar mā maṇḍuvā ar jhaṃgorā pakaundī ch.",
        "bwa-ri ap-ni sas-ya da-gdi sha-har ma man-du-wa ar jhan-go-ra pa-kaun-di ch",
        "ब्वारी=बहू | अपणी सस्या दगड़ि=सास के साथ | शहर मा=शहर में | मंडुवा अर झंगोरा पकौंदी च=मंडुआ और झंगोरा पकाती है",
        []
    ),
    (
        "बेटा अपने साथियों के साथ शाम को देर से सोता है।",
        "बेटु अपणा संगियों दगड़ ब्याली अबेर मा सौंदु च।",
        "beṭu apaṇā saṃgiyoṃ dagaṛ byālī aber mā sauṃdu ch.",
        "be-tu ap-na san-gi-yon da-gad bya-li a-ber ma saun-du ch",
        "बेटु=बेटा | अपणा संगियों दगड़=साथियों के साथ | ब्याली अबेर मा=शाम को देर से | सौंदु च=सोता है",
        []
    ),
    (
        "युवक अपने मित्रों के साथ सुबह जल्दी काम पर उठता है।",
        "नौनु अपणा साथियों दगड़ि सबेर जल्दी उठदु च।",
        "naunu apaṇā sāthiyoṃ dagaṛi saber jaldī uṭhadu ch.",
        "nau-nu ap-na sa-thi-yon da-gdi sa-ber jal-di uth-du ch",
        "नौनु=युवक | अपणा साथियों दगड़ि=मित्रों के साथ | सबेर जल्दी=सुबह जल्दी | उठदु च=उठता है",
        []
    ),
    (
        "चौहान अपने भाई के साथ ऋषिकेश से सीधे दिल्ली गया।",
        "चौहान अपणा भै दगड़ ऋषिकेश बटि दिल्ली गे।",
        "chauhān apaṇā bhai dagaṛ ṛṣikesh baṭi dillī ge.",
        "chau-han ap-na bhai da-gad ri-shi-kesh ba-ti dil-li ge",
        "चौहान=चौहान | अपणा भै दगड़=भाई के साथ | ऋषिकेश बटि=ऋषिकेश से | दिल्ली गे=दिल्ली गया",
        [
            {"surface": "चौहान", "type": "person", "copied_verbatim": True},
            {"surface": "ऋषिकेश", "type": "place", "copied_verbatim": True},
            {"surface": "दिल्ली", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "धस्माना अपनी बहन के साथ गोपेश्वर के कॉलेज में पढ़ता है।",
        "धस्माना अपणी बैणी दगड़ि गोपेश्वर का कॉलेज मा पढ़दु च।",
        "dhasmānā apaṇī baiṇī dagaṛi gopeshvar kā kŏlej mā paṛhadu ch.",
        "dhas-ma-na ap-ni bai-ni da-gdi go-pesh-war ka col-lege ma padh-du ch",
        "धस्माना=धस्माना | अपणी बैणी दगड़ि=बहन के साथ | गोपेश्वर का कॉलेज मा=गोपेश्वर के कॉलेज में | पढ़दु च=पढ़ता है",
        [
            {"surface": "धस्माना", "type": "person", "copied_verbatim": True},
            {"surface": "गोपेश्वर", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "नौटियाल अपने साथी के साथ केदारनाथ में प्रसाद की दुकान लगाता है।",
        "नौटियाल अपणा संगी दगड़ केदारनाथ मा दुकान लगौंदु च।",
        "nauṭiyāl apaṇā saṃgī dagaṛ kedāranāth mā dukān lagaundu ch.",
        "nau-ti-yal ap-na san-gi da-gad ke-dar-nath ma du-kan la-gaun-du ch",
        "नौटियाल=नौटियाल | अपणा संगी दगड़=साथी के साथ | केदारनाथ मा=केदारनाथ में | दुकान लगौंदु च=दुकान लगाता है",
        [
            {"surface": "नौटियाल", "type": "person", "copied_verbatim": True},
            {"surface": "केदारनाथ", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "महिला अपनी बेटी के साथ परदेस में गांव की भाषा बोलती है।",
        "औरत अपणी नौनी दगड़ि परदेस मा गौं की बोली बुलदी च।",
        "aurat apaṇī naunī dagaṛi parades mā gauṃ kī bolī buladī ch.",
        "au-rat ap-ni nau-ni da-gdi par-des ma gaun ki bo-li bul-di ch",
        "औरत=महिला | अपणी नौनी दगड़ि=बेटी के साथ | परदेस मा=परदेस में | गौं की बोली बुलदी च=गांव की भाषा बोलती है",
        []
    ),
    (
        "पुरुष अपने बेटे के साथ शहर में मजदूरी करने जाता है।",
        "मनखि अपणा नौना दगड़ शहर मा काम पर जांदु च।",
        "manakhi apaṇā naunā dagaṛ shahar mā kām par jāṃdu ch.",
        "man-khi ap-na nau-na da-gad sha-har ma kam par jan-du ch",
        "मनखि=पुरुष | अपणा नौना दगड़=बेटे के साथ | शहर मा=शहर में | काम पर जांदु च=काम पर जाता है",
        []
    ),
    (
        "दादी अपने नाती के साथ ऋषिकेश में गंगा दर्शन को जाती हैं।",
        "दादी अपणा नाति दगड़ि ऋषिकेश मा गंगा जी जांदी च।",
        "dādī apaṇā nāti dagaṛi ṛṣikesh mā gaṃgā jī jāndī ch.",
        "da-di ap-na na-ti da-gdi ri-shi-kesh ma gan-ga ji jan-di ch",
        "दादी=दादी | अपणा नाति दगड़ि=नाती के साथ | ऋषिकेश मा=ऋषिकेश में | गंगा जी जांदी च=गंगा दर्शन जाती हैं",
        [{"surface": "ऋषिकेश", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दादा अपने पोते के साथ सुबह पार्क में टहलने निकलते हैं।",
        "दादा अपणा नाति दगड़ सबेर पार्क मा घूमादा छन।",
        "dādā apaṇā nāti dagaṛ saber pārk mā ghūmādā chhan.",
        "da-da ap-na na-ti da-gad sa-ber park ma ghu-ma-da chhan",
        "दादा=दादा | अपणा नाति दगड़=पोते के साथ | सबेर पार्क मा=सुबह पार्क में | घूमादा छन=घूमते हैं",
        []
    ),
    (
        "चाचा अपने भतीजे के साथ फैक्ट्री में दिन-रात काम करता है।",
        "चाचा अपणा भतीजा दगड़ि फैक्ट्री मा खटदु च।",
        "chāchā apaṇā bhatījā dagaṛi phaikṭarī mā khaṭadu ch.",
        "cha-cha ap-na bha-ti-ja da-gdi fac-to-ry ma khat-du ch",
        "चाचा=चाचा | अपणा भतीजा दगड़ि=भतीजे के साथ | फैक्ट्री मा=फैक्ट्री में | खटदु च=काम करता है",
        []
    ),
    (
        "चाची अपनी देवरानी के साथ शहर में सिलाई का काम करती हैं।",
        "चाची अपणी देवरानी दगड़ शहर मा सिलाई करदी च।",
        "chāchī apaṇī devarānī dagaṛ shahar mā silāī karadī ch.",
        "cha-chi ap-ni dew-ra-ni da-gad sha-har ma si-la-i kar-di ch",
        "चाची=चाची | अपणी देवरानी दगड़=देवरानी के साथ | शहर मा=शहर में | सिलाई करदी च=सिलाई करती हैं",
        []
    ),
    (
        "बड़ी बहन अपने छोटे भाई के साथ स्कूल से घर लौटती है।",
        "दिदी अपणा नौना भै दगड़ि स्कूल बटि घौर बौड़दी च।",
        "didī apaṇā naunā bhai dagaṛi skūl baṭi ghaur bauṛadī ch.",
        "di-di ap-na nau-na bhai da-gdi school ba-ti ghaur baur-di ch",
        "दिदी=बड़ी बहन | अपणा नौना भै दगड़ि=छोटे भाई के साथ | स्कूल बटि=स्कूल से | घौर बौड़दी च=घर लौटती है",
        []
    ),
    (
        "बड़ा भाई अपनी छोटी बहन के साथ बाज़ार में घूमता है।",
        "दाजु अपणी भुली दगड़ बाज़ार मा घुमदु च।",
        "dāju apaṇī bhulī dagaṛ bāzār mā ghumadu ch.",
        "da-ju ap-ni bhu-li da-gad ba-zar ma ghum-du ch",
        "दाजु=बड़ा भाई | अपणी भुली दगड़=छोटी बहन के साथ | बाज़ार मा=बाज़ार में | घुमदु च=घूमता है",
        [{"surface": "बाज़ार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "चौहान अपने कमरे के साथी के साथ शाम को खाना बनाता है।",
        "चौहान अपणा संगी दगड़ि ब्याली खाणु बणौंदु च।",
        "chauhān apaṇā saṃgī dagaṛi byālī khāṇu baṇaundu ch.",
        "chau-han ap-na san-gi da-gdi bya-li kha-nu ba-naun-du ch",
        "चौहान=चौहान | अपणा संगी दगड़ि=साथी के साथ | ब्याली=शाम को | खाणु बणौंदु च=खाना बनाता है",
        [{"surface": "चौहान", "type": "person", "copied_verbatim": True}]
    ),
    (
        "धस्माना अपने गांव के लोगों के साथ परदेस में त्योहार मनाता है।",
        "धस्माना गौं का मनखियों दगड़ त्योहार मणौंदु च।",
        "dhasmānā gauṃ kā manakhiyoṃ dagaṛ tyohār maṇaundu ch.",
        "dhas-ma-na gaun ka man-khi-yon da-gad tyo-har ma-naun-du ch",
        "धस्माना=धस्माना | गौं का मनखियों दगड़=गांव के लोगों के साथ | त्योहार मणौंदु च=त्योहार मनाता है",
        [{"surface": "धस्माना", "type": "person", "copied_verbatim": True}]
    ),
    (
        "नौटियाल अपने पुराने मालिक के साथ गोपेश्वर में नया काम करता है।",
        "नौटियाल पुराणा मालिक दगड़ि गोपेश्वर मा नौळो काम करदु च।",
        "nauṭiyāl purāṇā mālik dagaṛi gopeshvar mā nauḷo kām karadu ch.",
        "nau-ti-yal pu-ra-na ma-lik da-gdi go-pesh-war ma nau-lo kam kar-du ch",
        "नौटियाल=नौटियाल | पुराणा मालिक दगड़ि=पुराने मालिक के साथ | गोपेश्वर मा=गोपेश्वर में | नौळो काम करदु च=नया काम करता है",
        [
            {"surface": "नौटियाल", "type": "person", "copied_verbatim": True},
            {"surface": "गोपेश्वर", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "लड़का अपने मामा के साथ ऋषिकेश की बस में बैठ गया।",
        "नौनु अपणा मामा दगड़ ऋषिकेश की बस मा बैठो।",
        "naunu apaṇā māmā dagaṛ ṛṣikesh kī bas mā baiṭho.",
        "nau-nu ap-na ma-ma da-gad ri-shi-kesh ki bus ma bai-tho",
        "नौनु=लड़का | अपणा मामा दगड़=मामा के साथ | ऋषिकेश की बस मा=ऋषिकेश की बस में | बैठो=बैठ गया",
        [
            {"surface": "ऋषिकेश", "type": "place", "copied_verbatim": True},
            {"surface": "मामा", "type": "person", "copied_verbatim": True}
        ]
    ),
    (
        "लड़की अपनी मामी के साथ केदारनाथ जाने के लिए तैयार हुई।",
        "नौनी अपणी मामी दगड़ि केदारनाथ जाणा खातिर तैयार ह्वे।",
        "naunī apaṇī māmī dagaṛi kedāranāth jāṇā khātir taiyār hve.",
        "nau-ni ap-ni ma-mi da-gdi ke-dar-nath ja-na kha-tir tai-yar hwe",
        "नौनी=लड़की | अपणी मामी दगड़ि=मामी के साथ | केदारनाथ जाणा खातिर=केदारनाथ जाने के लिए | तैयार ह्वे=तैयार हुई",
        [
            {"surface": "केदारनाथ", "type": "place", "copied_verbatim": True},
            {"surface": "मामी", "type": "person", "copied_verbatim": True}
        ]
    ),
    (
        "महिला अपनी सास के साथ शहर के मंदिर में दर्शन को गई।",
        "औरत अपणी सस्या दगड़ मंदिर मा धोक दीण गै।",
        "aurat apaṇī sasyā dagaṛ maṃdir mā dhok dīṇ gai.",
        "au-rat ap-ni sas-ya da-gad man-dir ma dhok din gai",
        "औरत=महिला | अपणी सस्या दगड़=सास के साथ | मंदिर मा=मंदिर में | धोक दीण गै=नमन करने गई",
        []
    ),
    (
        "पुरुष अपने बेटे के साथ रविवार को रेलवे स्टेशन गया।",
        "मनखि अपणा बेटु दगड़ि स्टेशन गे।",
        "manakhi apaṇā beṭu dagaṛi sṭeshan ge.",
        "man-khi ap-na be-tu da-gdi ste-shan ge",
        "मनखि=पुरुष | अपणा बेटु दगड़ि=बेटे के साथ | स्टेशन गे=स्टेशन गया",
        []
    ),
    (
        "पिता अपनी बेटी के साथ दिल्ली की मेट्रो ट्रेन में चढ़ा।",
        "बुबा अपणी नौनी दगड़ दिल्ली की मेट्रो मा चढ़ो।",
        "bubā apaṇī naunī dagaṛ dillī kī meṭro mā chaṛho.",
        "bu-ba ap-ni nau-ni da-gad dil-li ki met-ro ma chad-ho",
        "बुबा=पिता | अपणी नौनी दगड़=बेटी के साथ | दिल्ली की मेट्रो मा=दिल्ली की मेट्रो में | चढ़ो=चढ़ा",
        [{"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "माँ अपने बेटे के साथ परदेस में गांव की याद करती है।",
        "ब्वै अपणा नौना दगड़ि गौं की सुध करदी च।",
        "bwai apaṇā naunā dagaṛi gauṃ kī sudh karadī ch.",
        "bwai ap-na nau-na da-gdi gaun ki sudh kar-di ch",
        "ब्वै=माँ | अपणा नौना दगड़ि=बेटे के साथ | गौं की सुध करदी च=गांव की याद करती है",
        []
    ),
    (
        "चौहान अपने बुजुर्ग चाचा के साथ अस्पताल में दवाई लेने गया।",
        "चौहान काका दगड़ अस्पताल मा ओखती ल्हीण गे।",
        "chauhān kākā dagaṛ aspatāl mā okhatī lhīṇ ge.",
        "chau-han ka-ka da-gad as-pa-tal ma okh-ti lhin ge",
        "चौहान=चौहान | काका दगड़=चाचा के साथ | अस्पताल मा=अस्पताल में | ओखती ल्हीण गे=दवाई लेने गया",
        [{"surface": "चौहान", "type": "person", "copied_verbatim": True}]
    ),
    (
        "धस्माना अपनी चाची के साथ ऋषिकेश के त्रिवेणी घाट पर घूमा।",
        "धस्माना काकी दगड़ि ऋषिकेश का घाट पर घूम्यो।",
        "dhasmānā kākī dagaṛi ṛṣikesh kā ghāṭ par ghūmyo.",
        "dhas-ma-na ka-ki da-gdi ri-shi-kesh ka ghat par ghum-yo",
        "धस्माना=धस्माना | काकी दगड़ि=चाची के साथ | ऋषिकेश का घाट पर=घाट पर | घूम्यो=घूमा",
        [
            {"surface": "धस्माना", "type": "person", "copied_verbatim": True},
            {"surface": "ऋषिकेश", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "नौटियाल अपने भाई के साथ केदारनाथ धाम की यात्रा पर निकला।",
        "नौटियाल भै दगड़ केदारनाथ की जात्रा पर निकळ्यो।",
        "nauṭiyāl bhai dagaṛ kedāranāth kī jātrā par nikaḷyo.",
        "nau-ti-yal bhai da-gad ke-dar-nath ki jat-ra par ni-kal-yo",
        "नौटियाल=नौटियाल | भै दगड़=भाई के साथ | केदारनाथ की जात्रा पर=यात्रा पर | निकळ्यो=निकला",
        [
            {"surface": "नौटियाल", "type": "person", "copied_verbatim": True},
            {"surface": "केदारनाथ", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "लड़का अपने मित्रों के साथ गोपेश्वर के मैदान में खेलता है।",
        "नौनु संगियों दगड़ि गोपेश्वर का मैदान मा खेलदु च।",
        "naunu saṃgiyoṃ dagaṛi gopeshvar kā maidān mā kheladu ch.",
        "nau-nu san-gi-yon da-gdi go-pesh-war ka mai-dan ma khel-du ch",
        "नौनु=लड़का | संगियों दगड़ि=मित्रों के साथ | गोपेश्वर का मैदान मा=मैदान में | खेलदु च=खेलता है",
        [{"surface": "गोपेश्वर", "type": "place", "copied_verbatim": True}]
    ),
    (
        "लड़की अपनी सहेली के साथ शाम को पुस्तकालय में पढ़ाई करती है।",
        "नौनी संगी दगड़ लाइब्रेरी मा पढ़ाई करदी च।",
        "naunī saṃgī dagaṛ lāibrerī mā paṛhāī karadī ch.",
        "nau-ni san-gi da-gad li-bra-ry ma padh-a-i kar-di ch",
        "नौनी=लड़की | संगी दगड़=सहेली के साथ | लाइब्रेरी मा=पुस्तकालय में | पढ़ाई करदी च=पढ़ाई करती है",
        []
    ),
    (
        "महिला अपनी ननद के साथ बाज़ार से राशन का सामान लाई।",
        "औरत ननद दगड़ि बाज़ार बटि सामान ल्हायै।",
        "aurat nanad dagaṛi bāzār baṭi sāmān lhāyai.",
        "au-rat na-nad da-gdi ba-zar ba-ti sa-man lha-yai",
        "औरत=महिला | ननद दगड़ि=ननद के साथ | बाज़ार बटि=बाज़ार से | सामान ल्हायै=सामान लाई",
        [{"surface": "बाज़ार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "पुरुष अपने सहकर्मी के साथ दफ्तर में रात तक काम करता है।",
        "मनखि संगी दगड़ दफ्तर मा रात तक काम करदु च।",
        "manakhi saṃgī dagaṛ daphatar mā rāt tak kām karadu ch.",
        "man-khi san-gi da-gad daf-tar ma rat tak kam kar-du ch",
        "मनखि=पुरुष | संगी दगड़=सहकर्मी के साथ | दफ्तर मा=दफ्तर में | रात तक काम करदु च=रात तक काम करता है",
        []
    ),
    (
        "चाचा अपने भतीजे के साथ दिल्ली के लाल किले में घूमा।",
        "चाचा भतीजा दगड़ि दिल्ली मा घूम्यो।",
        "chāchā bhatījā dagaṛi dillī mā ghūmyo.",
        "cha-cha bha-ti-ja da-gdi dil-li ma ghum-yo",
        "चाचा=चाचा | भतीजा दगड़ि=भतीजे के साथ | दिल्ली मा=दिल्ली में | घूम्यो=घूमा",
        [{"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "चाची अपनी बेटी के साथ ऋषिकेश में नए कपड़े सिलवाने गई।",
        "चाची नौनी दगड़ ऋषिकेश मा कुर्ती सिलौण गै।",
        "chāchī naunī dagaṛ ṛṣikesh mā kurtī silauṇ gai.",
        "cha-chi nau-ni da-gad ri-shi-kesh ma kur-ti si-laun gai",
        "चाची=चाची | नौनी दगड़=बेटी के साथ | ऋषिकेश मा=ऋषिकेश में | कुर्ती सिलौण गै=कपड़े सिलवाने गई",
        [{"surface": "ऋषिकेश", "type": "place", "copied_verbatim": True}]
    ),
    (
        "दाजु अपनी बहन के साथ गोपेश्वर के बाज़ार में गया।",
        "दाजु बैणी दगड़ि गोपेश्वर का बाज़ार मा गे।",
        "dāju baiṇī dagaṛi gopeshvar kā bāzār mā ge.",
        "da-ju bai-ni da-gdi go-pesh-war ka ba-zar ma ge",
        "दाजु=बड़ा भाई | बैणी दगड़ि=बहन के साथ | गोपेश्वर का बाज़ार मा गे=बाज़ार गया",
        [
            {"surface": "गोपेश्वर", "type": "place", "copied_verbatim": True},
            {"surface": "बाज़ार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "दिदी अपने छोटे भाई के साथ केदारनाथ के लिए पैदल चली।",
        "दिदी भै दगड़ केदारनाथ खातिर हिंडी।",
        "didī bhai dagaṛ kedāranāth khātir hiṃḍī.",
        "di-di bhai da-gad ke-dar-nath kha-tir hin-di",
        "दिदी=बड़ी बहन | भै दगड़=भाई के साथ | केदारनाथ खातिर हिंडी=पैदल चली",
        [{"surface": "केदारनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "चौहान अपने कमरे के साथी के साथ शाम को चाय पीता है।",
        "चौहान संगी दगड़ि ब्याली चा पिंदु च।",
        "chauhān saṃgī dagaṛi byālī chā piṃdu ch.",
        "chau-han san-gi da-gdi bya-li cha pin-du ch",
        "चौहान=चौहान | संगी दगड़ि=साथी के साथ | ब्याली चा पिंदु च=शाम को चाय पीता है",
        [{"surface": "चौहान", "type": "person", "copied_verbatim": True}]
    ),
    (
        "धस्माना अपने मित्र के साथ ऋषिकेश की गंगा आरती में बैठा।",
        "धस्माना संगी दगड़ ऋषिकेश मा आरती मा बैठो।",
        "dhasmānā saṃgī dagaṛ ṛṣikesh mā āratī mā baiṭho.",
        "dhas-ma-na san-gi da-gad ri-shi-kesh ma aar-ti ma bai-tho",
        "धस्माना=धस्माना | संगी दगड़=मित्र के साथ | ऋषिकेश मा=ऋषिकेश में | आरती मा बैठो=आरती में बैठा",
        [
            {"surface": "धस्माना", "type": "person", "copied_verbatim": True},
            {"surface": "ऋषिकेश", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "नौटियाल अपने परिचित के साथ गोपेश्वर के अस्पताल में पहुंचा।",
        "नौटियाल संगी दगड़ि गोपेश्वर का अस्पताल पहुँचो।",
        "nauṭiyāl saṃgī dagaṛi gopeshvar kā aspatāl pau~chho.",
        "nau-ti-yal san-gi da-gdi go-pesh-war ka as-pa-tal paun-chho",
        "नौटियाल=नौटियाल | संगी दगड़ि=परिचित के साथ | गोपेश्वर का अस्पताल पहुँचो=अस्पताल पहुंचा",
        [
            {"surface": "नौटियाल", "type": "person", "copied_verbatim": True},
            {"surface": "गोपेश्वर", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "लड़का अपने पिता के साथ दिल्ली के चिड़ियाघर में घूमा।",
        "नौनु बुबा दगड़ दिल्ली मा घूम्यो।",
        "naunu bubā dagaṛ dillī mā ghūmyo.",
        "nau-nu bu-ba da-gad dil-li ma ghum-yo",
        "नौनु=लड़का | बुबा दगड़=पिता के साथ | दिल्ली मा घूम्यो=दिल्ली में घूमा",
        [{"surface": "दिल्ली", "type": "place", "copied_verbatim": True}]
    ),
    (
        "लड़की अपनी मां के साथ केदारनाथ के रास्ते में विश्राम करती है।",
        "नौनी ब्वै दगड़ि केदारनाथ का बाटा मा बैठदी च।",
        "naunī bwai dagaṛi kedāranāth kā bāṭā mā baiṭhadī ch.",
        "nau-ni bwai da-gdi ke-dar-nath ka ba-ta ma baith-di ch",
        "नौनी=लड़की | ब्वै दगड़ि=माँ के साथ | केदारनाथ का बाटा मा=रास्ते में | बैठदी च=बैठती है",
        [{"surface": "केदारनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "महिला अपनी बेटी के साथ ऋषिकेश के बाज़ार में सामान खरीदती है।",
        "औरत नौनी दगड़ ऋषिकेश का बाज़ार मा सामान खरीददी च।",
        "aurat naunī dagaṛ ṛṣikesh kā bāzār mā sāmān kharīdadī ch.",
        "au-rat nau-ni da-gad ri-shi-kesh ka ba-zar ma sa-man kha-rid-di ch",
        "औरत=महिला | नौनी दगड़=बेटी के साथ | ऋषिकेश का बाज़ार मा=बाज़ार में | सामान खरीददी च=सामान खरीदती है",
        [
            {"surface": "ऋषिकेश", "type": "place", "copied_verbatim": True},
            {"surface": "बाज़ार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "पुरुष अपने साथी के साथ शहर में नई नौकरी की तलाश करता है।",
        "मनखि संगी दगड़ि शहर मा नौकरी खोजदु च।",
        "manakhi saṃgī dagaṛi shahar mā naukarī khojadu ch.",
        "man-khi san-gi da-gdi sha-har ma nau-kri khoj-du ch",
        "मनखि=पुरुष | संगी दगड़ि=साथी के साथ | शहर मा=शहर में | नौकरी खोजदु च=नौकरी खोजता है",
        []
    ),
    (
        "पिता अपने बेटे के साथ गोपेश्वर के बस अड्डे पर पहुंचा।",
        "बुबा नौना दगड़ गोपेश्वर का अड्डा पर पहुँचो।",
        "bubā naunā dagaṛ gopeshvar kā aḍḍā par pau~chho.",
        "bu-ba nau-na da-gad go-pesh-war ka ad-da par paun-chho",
        "बुबा=पिता | नौना दगड़=बेटे के साथ | गोपेश्वर का अड्डा पर=अड्डे पर | पहुँचो=पहुंचा",
        [{"surface": "गोपेश्वर", "type": "place", "copied_verbatim": True}]
    ),
    (
        "माँ अपनी बेटी के साथ परदेस में सुख-दुख साझा करती है।",
        "ब्वै नौनी दगड़ि सुख-दुख की बात करदी च।",
        "bwai naunī dagaṛi sukh-dukh kī bāt karadī ch.",
        "bwai nau-ni da-gdi sukh-dukh ki bat kar-di ch",
        "ब्वै=माँ | नौनी दगड़ि=बेटी के साथ | सुख-दुख की बात करदी च=सुख-दुख साझा करती है",
        []
    )
]

# 50 pairs for C-COMITATIVE-DAGAD-02
# domain: folk_proverbs, register: respectful_elder, length: medium_7_14
# construction: comitative_dagad (दगड़ / दगड़ि)
DATA_C2 = [
    (
        "सज्जनों के साथ बैठने से मनुष्य की बुद्धि बढ़ती है।",
        "भला मनखियों दगड़ बैठणा से अकल बढ़दी च।",
        "bhalā manakhiyoṃ dagaṛ baiṭhaṇā se akal baṛhadī ch.",
        "bha-la man-khi-yon da-gad baith-na se a-kal badh-di ch",
        "भला मनखियों दगड़ बैठणा से=सज्जनों के साथ बैठने से | अकल बढ़दी च=बुद्धि बढ़ती है",
        []
    ),
    (
        "चैंसू के साथ गर्म भात खाने से ठंड भागती है।",
        "चैंसू दगड़ि तातो भात खाणा से जाड़ भागदु च।",
        "chaiṃsū dagaṛi tāto bhāt khāṇā se jāṛ bhāgadu ch.",
        "chain-su da-gdi ta-to bhat kha-na se jad bhag-du ch",
        "चैंसू दगड़ि=चैंसू के साथ | तातो भात खाणा से=गर्म भात खाने से | जाड़ भागदु च=ठंड भागती है",
        []
    ),
    (
        "दादी कहती हैं कि फाणु के साथ झंगोरा बहुत बलशाली भोजन है।",
        "दादी बोलदी च कि फाणु दगड़ झंगोरा बड़ो बलकारी खाणु च।",
        "dādī boladī ch ki phāṇu dagaṛ jhaṃgorā baṛo balakārī khāṇu ch.",
        "da-di bol-di ch ki pha-nu da-gad jhan-go-ra ba-do bal-ka-ri kha-nu ch",
        "दादी बोलदी च कि=दादी कहती हैं कि | फाणु दगड़ झंगोरा=फाणु के साथ झंगोरा | बड़ो बलकारी खाणु च=बलशाली भोजन है",
        []
    ),
    (
        "दादा जी मानते हैं कि बाड़ी के साथ पहाड़ी नमक/लूण अत्यंत स्वादिष्ट है।",
        "दादा जी मान्दा छन कि बाड़ी दगड़ि लूण भौत सुआदु च।",
        "dādā jī māndā chhan ki bāṛī dagaṛi lūṇ bhaut suādu ch.",
        "da-da ji man-da chhan ki ba-di da-gdi lun bhaut su-a-du ch",
        "दादा जी मान्दा छन कि=दादा जी मानते हैं कि | बाड़ी दगड़ि लूण=बाड़ी के साथ नमक | भौत सुआदु च=बहुत स्वादिष्ट है",
        [{"surface": "पहाड़ी नमक/लूण", "type": "item", "copied_verbatim": False}]
    ),
    (
        "सच्चे मित्र के साथ चलने से कठिन राह भी आसान होती है।",
        "सच्चा संगी दगड़ हिंडणा से डांडी सोरी होंदी च।",
        "sachchā saṃgī dagaṛ hiṃḍaṇā se ḍāṃḍī sorī hoṃdī ch.",
        "sach-cha san-gi da-gad hin-dna se dan-di so-ri hon-di ch",
        "सच्चा संगी दगड़ हिंडणा से=सच्चे मित्र के साथ चलने से | डांडी सोरी होंदी च=राह आसान होती है",
        []
    ),
    (
        "काकी जी समझाती हैं कि धैर्य के साथ कार्य करने से फल मिलता है।",
        "काकी जी समझांदी च कि धीरज दगड़ि काम करणा से फल मिलदु च।",
        "kākī jī samajhāndī ch ki dhīraj dagaṛi kām karaṇā se phal miladu ch.",
        "ka-ki ji sam-jhan-di ch ki dhi-raj da-gdi kam kar-na se phal mil-du ch",
        "काकी जी समझांदी च कि=काकी जी समझाती हैं कि | धीरज दगड़ि काम करणा से=धैर्य के साथ काम करने से | फल मिलदु च=फल मिलता है",
        []
    ),
    (
        "परिवार के साथ बैठकर भोजन करने से आपसी स्नेह सदा बढ़ता है।",
        "घर वाळों दगड़ खाणु खाणा से प्यार बढ़दु च।",
        "ghar vāḷoṃ dagaṛ khāṇu khāṇā se pyār baṛhadu ch.",
        "ghar va-lon da-gad kha-nu kha-na se pyar badh-du ch",
        "घर वाळों दगड़ खाणु खाणा से=परिवार के साथ भोजन करने से | प्यार बढ़दु च=प्यार बढ़ता है",
        []
    ),
    (
        "पंडित जी बताते हैं कि सत्य के साथ रहने वाला सदा विजयी होता है।",
        "पंडित जी बतांदा छन कि सच दगड़ि रौण वाळो सदा जीतदु च।",
        "paṃḍit jī batāndā chhan ki sach dagaṛi rauṇ vāḷo sadā jītadu ch.",
        "pan-dit ji ba-tan-da chhan ki sach da-gdi raun va-lo sa-da jit-du ch",
        "पंडित जी बतांदा छन कि=पंडित जी बताते हैं कि | सच दगड़ि रौण वाळो=सत्य के साथ रहने वाला | सदा जीतदु च=सदा जीतता है",
        []
    ),
    (
        "मेहनत के साथ उद्यम करने पर भाग्य भी अवश्य साथ देता है।",
        "मेहनत दगड़ लगन हौणा पर किस्मत भि साथ दींदी च।",
        "mehanat dagaṛ lagan hauṇā par kismat bhi sāth dīndī ch.",
        "meh-nat da-gad la-gan hau-na par kis-mat bhi sath din-di ch",
        "मेहनत दगड़ लगन हौणा पर=मेहनत के साथ लगन होने पर | किस्मत भि साथ दींदी च=किस्मत भी साथ देती है",
        []
    ),
    (
        "बच्चों के साथ मधुर वचन बोलने से वे उत्तम संस्कार पाते हैं।",
        "नौनों दगड़ि मीठो बोल्णा से वे सुसंस्कृत बणदा छन।",
        "naunoṃ dagaṛi mīṭho bolṇā se ve susaṃskṛt baṇadā chhan.",
        "nau-non da-gdi mi-tho bol-na se ve su-sans-krit ban-da chhan",
        "नौनों दगड़ि मीठो बोल्णा से=बच्चों के साथ मीठा बोलने से | वे सुसंस्कृत बणदा छन=वे संस्कारी बनते हैं",
        []
    ),
    (
        "गुरु के साथ रहकर ज्ञान अर्जन करने से जीवन संवरता है।",
        "गुरु दगड़ बैठिक ज्ञान लीणा से जीवन संवरदु च।",
        "guru dagaṛ baiṭhik jñān līṇā se jīvan saṃvaradu ch.",
        "gu-ru da-gad baith-ik gyan li-na se ji-wan sam-war-du ch",
        "गुरु दगड़ बैठिक ज्ञान लीणा से=गुरु के साथ रहकर ज्ञान लेने से | जीवन संवरदु च=जीवन संवरता है",
        []
    ),
    (
        "पहाड़ी गीतों के साथ ढोल की थाप मन मोह लेती है।",
        "पहाड़ी गीतां दगड़ि ढोल की ताल मन मोणदी च।",
        "pahāṛī gītāṃ dagaṛi ḍhol kī tāl man moṇadī ch.",
        "pa-ha-di gi-tan da-gdi dhol ki tal man mon-di ch",
        "पहाड़ी गीतां दगड़ि=पहाड़ी गीतों के साथ | ढोल की ताल मन मोणदी च=ढोल की ताल मन मोहती है",
        []
    ),
    (
        "चौहान जी कहते हैं कि ऋषिकेश के संतों के साथ सत्संग उत्तम है।",
        "चौहान जी बोलदा छन कि ऋषिकेश का संतों दगड़ सत्संग नीको च।",
        "chauhān jī boladā chhan ki ṛṣikesh kā saṃtoṃ dagaṛ satsaṃg nīko ch.",
        "chau-han ji bol-da chhan ki ri-shi-kesh ka san-ton da-gad sat-sang ni-ko ch",
        "चौहान=चौहान | जी बोलदा छन कि=जी कहते हैं कि | ऋषिकेश का संतों दगड़=संतों के साथ | सत्संग नीको च=सत्संग अच्छा है",
        [
            {"surface": "चौहान", "type": "person", "copied_verbatim": True},
            {"surface": "ऋषिकेश", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "गोपेश्वर के अनुभवी बुजुर्गों के साथ चर्चा करने से ज्ञान बढ़ता है।",
        "गोपेश्वर का सयानों दगड़ि गोठ करणा से ज्ञान बढ़दु च।",
        "gopeshvar kā sayānoṃ dagaṛi goṭh karaṇā se jñān baṛhadu ch.",
        "go-pesh-war ka sa-ya-non da-gdi goth kar-na se gyan badh-du ch",
        "गोपेश्वर का सयानों दगड़ि=गोपेश्वर के बुजुर्गों के साथ | गोठ करणा से=बात करने से | ज्ञान बढ़दु च=ज्ञान बढ़ता है",
        [{"surface": "गोपेश्वर", "type": "place", "copied_verbatim": True}]
    ),
    (
        "केदारनाथ के तपस्वियों के साथ सत्संग करने से आत्मिक शांति मिलती है।",
        "केदारनाथ का संतों दगड़ ध्यान लगौणा से शांति मिलदी च।",
        "kedāranāth kā saṃtoṃ dagaṛ dhyān lagauṇā se shāṃti miladī ch.",
        "ke-dar-nath ka san-ton da-gad dhyan la-gau-na se shan-ti mil-di ch",
        "केदारनाथ का संतों दगड़=केदारनाथ के संतों के साथ | ध्यान लगौणा से=ध्यान लगाने से | शांति मिलदी च=शांति मिलती है",
        [{"surface": "केदारनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "एकाग्रता के साथ अध्ययन करने से परीक्षा में उत्तम सफलता मिलती है।",
        "ध्यान दगड़ि पढ़ाई करणा से परीक्षा मा सफलता मिलदी च।",
        "dhyān dagaṛi paṛhāī karaṇā se parīkṣā mā saphalatā miladī ch.",
        "dhyan da-gdi padh-a-i kar-na se pa-rik-sha ma saph-al-ta mil-di ch",
        "ध्यान दगड़ि पढ़ाई करणा से=ध्यान के साथ पढ़ाई करने से | परीक्षा मा सफलता मिलदी च=सफलता मिलती है",
        []
    ),
    (
        "दादी सिखाती हैं कि सच्चाई के साथ चलने वाला कभी नहीं डगमगाता।",
        "दादी सिखेन्दी च कि सच दगड़ चलण वाळो कभि नि डोलदु।",
        "dādī sikhendī ch ki sach dagaṛ chalaṇ vāḷo kabhi ni ḍoladu.",
        "da-di sikhen-di ch ki sach da-gad chal-an va-lo ka-bhi ni dol-du",
        "दादी सिखेन्दी च कि=दादी सिखाती हैं कि | सच दगड़ चलण वाळो=सच्चाई के साथ चलने वाला | कभि नि डोलदु=कभी नहीं डगमगाता",
        []
    ),
    (
        "मधुर वाणी के साथ व्यवहार करने से विरोधी भी अपने बनते हैं।",
        "मीठी बोली दगड़ि व्यवहार करणा से बैरी भि अपणा बणदा छन।",
        "mīṭhī bolī dagaṛi vyavahār karaṇā se bairī bhi apaṇā baṇadā chhan.",
        "mi-thi bo-li da-gdi vya-wa-har kar-na se bai-ri bhi ap-na ban-da chhan",
        "मीठी बोली दगड़ि=मीठी बोली के साथ | व्यवहार करणा से=व्यवहार करने से | बैरी भि अपणा बणदा छन=शत्रु भी अपने बनते हैं",
        []
    ),
    (
        "परिवर्तन के साथ तालमेल बिठाने वाला समाज सदा प्रगतिशील रहता है।",
        "वखत दगड़ कदम बढ़ौण वाळो समाज सदा अगाड़ी बढ़दु च।",
        "vakhat dagaṛ kadam baṛhauṇ vāḷo samāj sadā agāṛī baṛhadu ch.",
        "va-khat da-gad ka-dam badh-aun va-lo sa-maj sa-da a-ga-di badh-du ch",
        "वखत दगड़ कदम बढ़ौण वाळो=समय के साथ कदम बढ़ाने वाला | समाज सदा अगाड़ी बढ़दु च=सदा आगे बढ़ता है",
        []
    ),
    (
        "स्नेह के साथ परोसी गई रूखी रोटी भी स्वादिष्ट लगती है।",
        "प्यार दगड़ि खवै सूखी रोटी भि स्वादिष्ठ लगदी च।",
        "pyār dagaṛi khavai sūkhī roṭī bhi svādishṭh lagadī ch.",
        "pyar da-gdi kha-wai su-khi ro-ti bhi swa-disht lag-di ch",
        "प्यार दगड़ि खवै=प्यार के साथ खिलाई | सूखी रोटी भि स्वादिष्ठ लगदी च=सूखी रोटी भी स्वादिष्ट लगती है",
        []
    ),
    (
        "संतोष के साथ जीवन व्यतीत करने में ही सबसे बड़ा सुख है।",
        "संतोष दगड़ जीवन बितौणा मा ही बड़ो सुख च।",
        "saṃtosh dagaṛ jīvan bitauṇā mā hī baṛo sukh ch.",
        "san-tosh da-gad ji-wan bi-tau-na ma hi ba-do sukh ch",
        "संतोष दगड़ जीवन बितौणा मा=संतोष के साथ जीवन बिताने में | ही बड़ो सुख च=ही बड़ा सुख है",
        []
    ),
    (
        "बुजुर्गों के आशीर्वाद के साथ आगे बढ़ने से अमंगल दूर होता है।",
        "सयानों की अशीस दगड़ि अगाड़ी बढ़णा से संकट मिटदु च।",
        "sayānoṃ kī ashīs dagaṛi agāṛī baṛhaṇā se saṃkaṭ miṭadu ch.",
        "sa-ya-non ki a-shis da-gdi a-ga-di badh-na se san-kat mit-du ch",
        "सयानों की अशीस दगड़ि=बुजुर्गों के आशीर्वाद के साथ | अगाड़ी बढ़णा से=आगे बढ़ने से | संकट मिटदु च=संकट दूर होता है",
        []
    ),
    (
        "विद्या के साथ नम्रता का गुण मनुष्य को श्रेष्ठ बनाता है।",
        "विद्या दगड़ नम्रता मनखि तैं महान बणौंदी च।",
        "vidyā dagaṛ namratā manakhi taiṃ mahān baṇaundī ch.",
        "vid-ya da-gad nam-ra-ta man-khi tain ma-han ba-naun-di ch",
        "विद्या दगड़ नम्रता=विद्या के साथ नम्रता | मनखि तैं महान बणौंदी च=मनुष्य को महान बनाती है",
        []
    ),
    (
        "श्रद्धा के साथ अर्पण करने से छोटा दान भी महादान बनता है।",
        "श्रद्धा दगड़ि दीनी भिक्षा भि बड़ो दान बणदी च।",
        "shraddhā dagaṛi dīnī bhikṣā bhi baṛo dān baṇadī ch.",
        "shrad-dha da-gdi di-ni bhik-sha bhi ba-do dan ban-di ch",
        "श्रद्धा दगड़ि दीनी भिक्षा=श्रद्धा के साथ दिया दान | भि बड़ो दान बणदी च=भी बड़ा दान बनता है",
        []
    ),
    (
        "कठिन श्रम के साथ की गई खेती सदा भरपूर अन्न देती है।",
        "कड़ी मेहनत दगड़ करे खेती सदा अनाज दींदी च।",
        "kaṛī mehanat dagaṛ kare khetī sadā anāj dīndī ch.",
        "ka-di meh-nat da-gad ka-re khe-ti sa-da a-naj din-di ch",
        "कड़ी मेहनत दगड़ करे खेती=मेहनत के साथ की खेती | सदा अनाज दींदी च=सदा अनाज देती है",
        []
    ),
    (
        "वात्सल्य के साथ पाले गए बालक सदा आज्ञाकारी बनते हैं।",
        "दुलार दगड़ि पल्यो नौनु सदा आदर करदु च।",
        "dulār dagaṛi palyo naunu sadā ādar karadu ch.",
        "du-lar da-gdi pal-yo nau-nu sa-da a-dar kar-du ch",
        "दुलार दगड़ि पल्यो नौनु=दुलार के साथ पला बालक | सदा आदर करदु च=सदा आदर करता है",
        []
    ),
    (
        "सतर्कता के साथ पहाड़ी मार्ग पर चलने से दुर्घटना नहीं होती।",
        "होश दगड़ पहाड़ मा हिंडणा से चोट नि लगदी।",
        "hosh dagaṛ pahāṛ mā hiṃḍaṇā se choṭ ni lagadī.",
        "hosh da-gad pa-had ma hin-dna se chot ni lag-di",
        "होश दगड़=सतर्कता के साथ | पहाड़ मा हिंडणा से=पहाड़ में चलने से | चोट नि लगदी=चोट नहीं लगती",
        []
    ),
    (
        "पारस्परिक प्रेम के साथ रहने से घर स्वर्ग समान बन जाता है।",
        "प्यार दगड़ि घौर मा रौणा से सुख मिलदु च।",
        "pyār dagaṛi ghaur mā rauṇā se sukh miladu ch.",
        "pyar da-gdi ghaur ma rau-na se sukh mil-du ch",
        "प्यार दगड़ि घौर मा रौणा से=प्यार के साथ घर में रहने से | सुख मिलदु च=सुख मिलता है",
        []
    ),
    (
        "उत्तम बीज के साथ उपजाऊ मिट्टी से अच्छी फसल पैदा होती है।",
        "अच्छु बी दगड़ उपजाऊ माटी से बढ़िया अनाज होंदु च।",
        "achchhu bī dagaṛ upajāū māṭī se baṛhiyā anāj hoṃdu ch.",
        "achh-chhu bi da-gad up-ja-u ma-ti se badh-i-ya a-naj hon-du ch",
        "अच्छु बी दगड़=अच्छे बीज के साथ | उपजाऊ माटी से=उपजाऊ मिट्टी से | बढ़िया अनाज होंदु च=अच्छा अनाज होता है",
        []
    ),
    (
        "सदाचारियों के साथ संगति करने से मनुष्य के दुर्गुण मिटते हैं।",
        "भला मनखियों दगड़ि बैठणा से अवगुण छूटदा छन।",
        "bhalā manakhiyoṃ dagaṛi baiṭhaṇā se avaguṇ chhūṭadā chhan.",
        "bha-la man-khi-yon da-gdi baith-na se av-gun chhut-da chhan",
        "भला मनखियों दगड़ि बैठणा से=अच्छे लोगों के साथ बैठने से | अवगुण छूटदा छन=दोष मिटते हैं",
        []
    ),
    (
        "चौहान जी उपदेश देते हैं कि न्याय के साथ शासन करना चाहिए।",
        "चौहान जी बोलदा छन कि न्याय दगड़ राज करणु चैंदु।",
        "chauhān jī boladā chhan ki nyāy dagaṛ rāj karaṇu chaiṃdu.",
        "chau-han ji bol-da chhan ki nya-y da-gad raj kar-nu chain-du",
        "चौहान=चौहान | जी बोलदा छन कि=जी कहते हैं कि | न्याय दगड़=न्याय के साथ | राज करणु चैंदु=शासन करना चाहिए",
        [{"surface": "चौहान", "type": "person", "copied_verbatim": True}]
    ),
    (
        "धस्माना जी कहते हैं कि मर्यादा के साथ आचरण प्रतिष्ठा बढ़ाता है।",
        "धस्माना जी बोलदा छन कि धरम दगड़ि चलणा से मान बढ़दु च।",
        "dhasmānā jī boladā chhan ki dharam dagaṛi chalaṇā se mān baṛhadu ch.",
        "dhas-ma-na ji bol-da chhan ki dha-ram da-gdi chal-na se man badh-du ch",
        "धस्माना=धस्माना | जी बोलदा छन कि=जी कहते हैं कि | धरम दगड़ि चलणा से=मर्यादा के साथ चलने से | मान बढ़दु च=प्रतिष्ठा बढ़ती है",
        [{"surface": "धस्माना", "type": "person", "copied_verbatim": True}]
    ),
    (
        "नौटियाल जी बताते हैं कि निष्काम भाव के साथ पूजा फलदायी है।",
        "नौटियाल जी बतांदा छन कि भाव दगड़ पूजा सदा फल दींदी च।",
        "nauṭiyāl jī batāndā chhan ki bhāv dagaṛ pūjā sadā phal dīndī ch.",
        "nau-ti-yal ji ba-tan-da chhan ki bhav da-gad pu-ja sa-da phal din-di ch",
        "नौटियाल=नौटियाल | जी बतांदा छन कि=जी बताते हैं कि | भाव दगड़ पूजा=भाव के साथ पूजा | सदा फल दींदी च=सदा फल देती है",
        [{"surface": "नौटियाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "मीठी वाणी के साथ दिया रूखा भोजन भी अत्यंत प्रिय लगता है।",
        "प्रेम दगड़ि दियो सुखो खाणु भि नीको लगदु च।",
        "prem dagaṛi diyo sukho khāṇu bhi nīko lagadu ch.",
        "prem da-gdi di-yo su-kho kha-nu bhi ni-ko lag-du ch",
        "प्रेम दगड़ि दियो सुखो खाणु=प्रेम के साथ दिया सूखा भोजन | भि नीको लगदु च=भी प्रिय लगता है",
        []
    ),
    (
        "शीतल बयार के साथ खिलने वाली धूप स्वास्थ्य के लिए हितकारी है।",
        "बयाळ दगड़ खिल्यो घाम शरीर खातिर नीको होंदु च।",
        "bayāḷ dagaṛ khilyo ghām sharīr khātir nīko hoṃdu ch.",
        "ba-yal da-gad khil-yo gham sha-rir kha-tir ni-ko hon-du ch",
        "बयाळ दगड़ खिल्यो घाम=हवा के साथ खिली धूप | शरीर खातिर नीको होंदु च=शरीर के लिए हितकारी होती है",
        []
    ),
    (
        "बचपन के मित्रों के साथ बैठते ही पुरानी स्मृतियां जाग उठती हैं।",
        "पुराणा संगियों दगड़ि बैठदा ही पुरानी सुध औंदी च।",
        "purāṇā saṃgiyoṃ dagaṛi baiṭhadā hī purānī sudh aundī ch.",
        "pu-ra-na san-gi-yon da-gdi baith-da hi pu-ra-ni sudh aun-di ch",
        "पुराणा संगियों दगड़ि बैठदा ही=पुराने मित्रों के साथ बैठते ही | पुरानी सुध औंदी च=पुरानी यादें आती हैं",
        []
    ),
    (
        "सच्चाई के साथ कमाए धन में ही वास्तविक बरकत और शांति है।",
        "सच दगड़ कमाय टका मा बरकत अर शांति होंदी च।",
        "sach dagaṛ kamāya ṭakā mā barakat ar shāṃti hoṃdī ch.",
        "sach da-gad ka-ma-ya ta-ka ma bar-kat ar shan-ti hon-di ch",
        "सच दगड़ कमाय टका मा=सच्चाई के साथ कमाए धन में | बरकत अर शांति होंदी च=बरकत और शांति होती है",
        []
    ),
    (
        "पवित्र भाव के साथ की गई गोसेवा से गृहक्लेश समाप्त होता है।",
        "सेवा दगड़ि गौ पालणा से घौर कु क्लेश मिटदु च।",
        "sevā dagaṛi gau pālaṇā se ghaur ku klesh miṭadu ch.",
        "se-wa da-gdi gau pal-na se ghaur ku klesh mit-du ch",
        "सेवा दगड़ि गौ पालणा से=सेवा के साथ गाय पालने से | घौर कु क्लेश मिटदु च=गृहक्लेश मिटता है",
        []
    ),
    (
        "अतिथियों के साथ विनम्रतापूर्वक संवाद करना गृहस्थ का परम धर्म है।",
        "परौणों दगड़ नम्रता से बोल्णु गृहस्थ कु धर्म च।",
        "parauṇoṃ dagaṛ namratā se bolṇu gṛhasth ku dharm ch.",
        "pa-rau-non da-gad nam-ra-ta se bol-nu gri-hasth ku dhar-ma ch",
        "परौणों दगड़=अतिथियों के साथ | नम्रता से बोल्णु=विनम्रता से बोलना | गृहस्थ कु धर्म च=गृहस्थ का धर्म है",
        []
    ),
    (
        "माता-पिता के आदेश के साथ चलने वाला पुत्र सदा यशस्वी होता है।",
        "माई-बाप का हुकुम दगड़ि चलण वाळो नौनु नाम कमौंदु च।",
        "māī-bāp kā hukum dagaṛi chalaṇ vāḷo naunu nām kamaundu ch.",
        "ma-i-bap ka hu-kum da-gdi chal-an va-lo nau-nu nam ka-maun-du ch",
        "माई-बाप का हुकुम दगड़ि चलण वाळो=माता-पिता के हुक्म के साथ चलने वाला | नौनु नाम कमौंदु च=बेटा नाम कमाता है",
        []
    ),
    (
        "आत्मविश्वास के साथ संघर्ष करने पर कठिन संकट भी परास्त होता है।",
        "हिम्मत दगड़ लड़णा पर खोटो वखत भि टळी जांदु च।",
        "himmat dagaṛ laṛaṇā par khoṭo vakhat bhi taḷī jāndu ch.",
        "him-mat da-gad lad-na par kho-to va-khat bhi ta-li jan-du ch",
        "हिम्मत दगड़ लड़णा पर=साहस के साथ लड़ने पर | खोटो वखत भि टळी जांदु च=कठिन समय भी टल जाता है",
        []
    ),
    (
        "सदाचार के साथ बड़ा हुआ बालक कभी कुमार्ग पर नहीं जाता।",
        "संस्कार दगड़ि बढ़यो नौनु कभि खोटा बाटा नि जांदु।",
        "saṃskār dagaṛi baṛhayo naunu kabhi khoṭā bāṭā ni jāṃdu.",
        "san-skar da-gdi badh-yo nau-nu ka-bhi kho-ta ba-ta ni jan-du",
        "संस्कार दगड़ि बढ़यो नौनु=संस्कार के साथ बड़ा हुआ बालक | कभि खोटा बाटा नि जांदु=कभी गलत रास्ते नहीं जाता",
        []
    ),
    (
        "ज्ञान के साथ सरलता का समन्वय विद्वान का आभूषण माना गया है।",
        "ज्ञान दगड़ सरलता मनखि कु आभूषण होंदु च।",
        "jñān dagaṛ saralatā manakhi ku ābhūṣaṇ hoṃdu ch.",
        "gyan da-gad sar-al-ta man-khi ku a-bhu-shan hon-du ch",
        "ज्ञान दगड़ सरलता=ज्ञान के साथ सरलता | मनखि कु आभूषण होंदु च=मनुष्य का आभूषण होता है",
        []
    ),
    (
        "मातृभूमि के साथ अटूट अनुराग रखना प्रत्येक नागरिक का कर्तव्य है।",
        "अपणी माटी दगड़ि गहरा प्यार रखणु फर्ज च।",
        "apaṇī māṭī dagaṛi gaharā pyār rakhaṇu pharj ch.",
        "ap-ni ma-ti da-gdi gah-ra pyar rakh-nu farz ch",
        "अपणी माटी दगड़ि गहरा प्यार रखणु=अपनी मिट्टी के साथ गहरा प्यार रखना | फर्ज च=कर्तव्य है",
        []
    ),
    (
        "अडिग साहस के साथ धर्म मार्ग पर चलना ही वीरों का लक्षण है।",
        "साहस दगड़ धर्म का बाटा चलणु वीरों कु काम च।",
        "sāhas dagaṛ dharm kā bāṭā chalaṇu vīroṃ ku kām ch.",
        "sa-has da-gad dhar-ma ka ba-ta chal-nu vi-ron ku kam ch",
        "साहस दगड़=साहस के साथ | धर्म का बाटा चलणु=धर्म मार्ग पर चलना | वीरों कु काम च=वीरों का काम है",
        []
    ),
    (
        "न्याय के साथ दृढ़ता से खड़े रहने वाले महापुरुष अमर होते हैं।",
        "न्याय दगड़ि खड़ो रौण वाळो सदा अमर होंदु च।",
        "nyāy dagaṛi khaṛo rauṇ vāḷo sadā amar hoṃdu ch.",
        "nya-y da-gdi kha-do raun va-lo sa-da a-mar hon-du ch",
        "न्याय दगड़ि खड़ो रौण वाळो=न्याय के साथ खड़े रहने वाले | सदा अमर होंदु च=सदा अमर होते हैं",
        []
    ),
    (
        "कठिन साधना के साथ दिया गया बलिदान सदा इतिहास में गूंजता है।",
        "तपस्या दगड़ दियो बलिदान सदा याद रौंदु च।",
        "tapasyā dagaṛ diyo balidān sadā yād raundu ch.",
        "ta-pas-ya da-gad di-yo ba-li-dan sa-da yad raun-du ch",
        "तपस्या दगड़ दियो बलिदान=तपस्या के साथ दिया बलिदान | सदा याद रौंदु च=सदा याद रहता है",
        []
    ),
    (
        "मधुर व्यवहार के साथ शत्रुता भी स्वतः समाप्त हो जाती है।",
        "मीठी बोली दगड़ि दुश्मनी भि खत्म ह्वे जांदी च।",
        "mīṭhī bolī dagaṛi dushmanī bhi khatm hve jāndī ch.",
        "mi-thi bo-li da-gdi dush-ma-ni bhi khat-ma hwe jan-di ch",
        "मीठी बोली दगड़ि=मीठी बोली के साथ | दुश्मनी भि खत्म ह्वे जांदी च=दुश्मनी भी समाप्त हो जाती है",
        []
    ),
    (
        "निर्मल अंतःकरण के साथ की गई पूजा से परमात्मा शीघ्र मिलते हैं।",
        "साफ मन दगड़ पूजा करणा से भगवान मिलदा छन।",
        "sāph man dagaṛ pūjā karaṇā se bhagavān miladā chhan.",
        "saf man da-gad pu-ja kar-na se bha-ga-wan mil-da chhan",
        "साफ मन दगड़ पूजा करणा से=साफ मन के साथ पूजा करने से | भगवान मिलदा छन=भगवान मिलते हैं",
        []
    ),
    (
        "सत्कर्मों के साथ व्यतीत किया गया मानव जीवन सार्थक कहलाता है।",
        "भला कामां दगड़ि बित्यो जीवन सदा सफल मानिंदु च।",
        "bhalā kāmāṃ dagaṛi bityo jīvan sadā saphal mānīṃdu ch.",
        "bha-la ka-man da-gdi bit-yo ji-wan sa-da sa-phal ma-nin-du ch",
        "भला कामां दगड़ि बित्यो जीवन=अच्छे कर्मों के साथ बीता जीवन | सदा सफल मानिंदु च=सदा सफल माना जाता है",
        []
    )
]

# 75 pairs for C-ADJECTIVE-CONCORD-01
# domain: modern_tech, register: casual_peer, length: short_3_6 (strictly 4-6 tokens!)
# construction: adjective_concord (-उ / -ओ masc sg, -इ fem sg, -आ masc pl)
DATA_C3 = [
    # Adjective gender/number concord: varied nouns, adjectives, and verbs
    (
        "नया मोबाइल बाज़ार में बिका।",
        "नौळो मोबाइल बाज़ार मा बिक्यो।",
        "nauḷo mobāil bāzār mā bikyo.",
        "nau-lo mo-bile ba-zar ma bik-yo",
        "नौळो=नया | मोबाइल=मोबाइल | बाज़ार मा बिक्यो=बाज़ार में बिका",
        [{"surface": "बाज़ार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "नई बैटरी तुरंत चालू हुई।",
        "नौळी बैटरी तुरंत सुरू ह्वे।",
        "nauḷī baiṭarī turaṃt surū hve.",
        "nau-li bat-te-ry tu-rant su-ru hwe",
        "नौळी=नई | बैटरी=बैटरी | तुरंत सुरू ह्वे=तुरंत चालू हुई",
        []
    ),
    (
        "नए चार्जर तेजी से बिके।",
        "नौळा चार्जर जोर से बिकिन।",
        "nauḷā chārjar jor se bikin.",
        "nau-la char-ger jor se bi-kin",
        "नौळा=नए | चार्जर=चार्जर | जोर से बिकिन=तेजी से बिके",
        []
    ),
    (
        "अच्छा कंप्यूटर मेज पर सजा।",
        "अच्छु कंप्यूटर मेज पर सज्यो।",
        "achchhu kaṃpyūṭar mej par sajyo.",
        "achh-chhu com-pu-ter mej par saj-yo",
        "अच्छु=अच्छा | कंप्यूटर=कंप्यूटर | मेज पर सज्यो=मेज पर सजा",
        []
    ),
    (
        "अच्छी स्क्रीन साफ चमक उठी।",
        "अच्छि स्क्रीन साफ चमकी।",
        "achchhi skrīn sāph chamakī.",
        "achh-chhi screen saf cham-ki",
        "अच्छि=अच्छी | स्क्रीन=स्क्रीन | साफ चमकी=साफ चमकी",
        []
    ),
    (
        "अच्छे हेडफोन डिब्बे से निकले।",
        "अच्छा हेडफोन डब्बा बटि निकळिन।",
        "achchhā heḍaphon ḍabbā baṭi nikaḷin.",
        "achh-chha head-phone dab-ba ba-ti ni-ka-lin",
        "अच्छा=अच्छे | हेडफोन=हेडफोन | डब्बा बटि निकळिन=डिब्बे से निकले",
        []
    ),
    (
        "चौहान ने नया फोन खरीदा।",
        "चौहान न नौळो फोन खरीदो।",
        "chauhān na nauḷo phon kharīdo.",
        "chau-han na nau-lo phone kha-ri-do",
        "चौहान=चौहान | न=ने | नौळो=नया | फोन खरीदो=फोन खरीदा",
        [{"surface": "चौहान", "type": "person", "copied_verbatim": True}]
    ),
    (
        "धस्माना ने नई चिप खरीदी।",
        "धस्माना न नौळी चिप खरीदी।",
        "dhasmānā na nauḷī chip kharīdī.",
        "dhas-ma-na na nau-li chip kha-ri-di",
        "धस्माना=धस्माना | न=ने | नौळी=नई | चिप खरीदी=चिप खरीदी",
        [{"surface": "धस्माना", "type": "person", "copied_verbatim": True}]
    ),
    (
        "नौटियाल ने नए उपकरण खरीदे।",
        "नौटियाल न नौळा यंत्र खरीदीन।",
        "nauṭiyāl na nauḷā yaṃtr kharīdīn.",
        "nau-ti-yal na nau-la yan-tra kha-ri-din",
        "नौटियाल=नौटियाल | न=ने | नौळा=नए | यंत्र खरीदीन=उपकरण खरीदे",
        [{"surface": "नौटियाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "ऋषिकेश में नया टावर लगा।",
        "ऋषिकेश मा नौळो टावर लग्यो।",
        "ṛṣikesh mā nauḷo ṭāvar lagyo.",
        "ri-shi-kesh ma nau-lo to-wer lag-yo",
        "ऋषिकेश मा=ऋषिकेश में | नौळो=नया | टावर लग्यो=टावर लगा",
        [{"surface": "ऋषिकेश", "type": "place", "copied_verbatim": True}]
    ),
    (
        "गोपेश्वर में नई केबल बिछी।",
        "गोपेश्वर मा नौळी केबल बिछी।",
        "gopeshvar mā nauḷī kebal bichhī.",
        "go-pesh-war ma nau-li ca-ble bi-chhi",
        "गोपेश्वर मा=गोपेश्वर में | नौळी=नई | केबल बिछी=केबल बिछी",
        [{"surface": "गोपेश्वर", "type": "place", "copied_verbatim": True}]
    ),
    (
        "केदारनाथ में नए कैमरे लगे।",
        "केदारनाथ मा नौळा कैमरा लगिन।",
        "kedāranāth mā nauḷā kaimarā lagin.",
        "ke-dar-nath ma nau-la ca-me-ra la-gin",
        "केदारनाथ मा=केदारनाथ में | नौळा=नए | कैमरा लगिन=कैमरे लगे",
        [{"surface": "केदारनाथ", "type": "place", "copied_verbatim": True}]
    ),
    (
        "पुराना रेडियो कमरे में बजा।",
        "पुराणो रेडियो कमरा मा बज्यो।",
        "purāṇo reḍiyo kamarā mā bajyo.",
        "pu-ra-no ra-dio kam-ra ma baj-yo",
        "पुराणो=पुराना | रेडियो=रेडियो | कमरा मा बज्यो=कमरे में बजा",
        []
    ),
    (
        "पुरानी टार्च बक्से में मिली।",
        "पुरानि टार्च बक्सा मा मिली।",
        "purāni ṭārch baksā mā milī.",
        "pu-ra-ni torch bak-sa ma mi-li",
        "पुरानि=पुरानी | टार्च=टार्च | बक्सा मा मिली=बक्से में मिली",
        []
    ),
    (
        "पुराने तार खंभे से टूटे।",
        "पुराणा तार खम्बा बटि टूटिन।",
        "purāṇā tār khambā baṭi ṭūṭin.",
        "pu-ra-na tar kham-ba ba-ti tu-tin",
        "पुराणा=पुराने | तार=तार | खम्बा बटि टूटिन=खंभे से टूटे",
        []
    ),
    (
        "बड़ा मॉनिटर मेज पर आया।",
        "बडो मॉनिटर मेज पर आयो।",
        "baṛo mŏniṭar mej par āyo.",
        "ba-do mo-ni-tor mej par a-yo",
        "बडो=बड़ा | मॉनिटर=मॉनिटर | मेज पर आयो=मेज पर आया",
        []
    ),
    (
        "बड़ी मशीन शोर मचाने लगी।",
        "बडि मशीन आवाज करण बैठी।",
        "baṛi mashīn āvāj karaṇ baiṭhī.",
        "ba-di ma-chine a-waj kar-an bai-thi",
        "बडि=बड़ी | मशीन=मशीन | आवाज करण बैठी=शोर करने लगी",
        []
    ),
    (
        "बड़े लाउडस्पीकर दूर तक गूंजे।",
        "बडा भोंपू दूर तक गाजिन।",
        "baṛā bhoṃpū dūr tak gājin.",
        "ba-da bhon-pu dur tak ga-jin",
        "बडा=बड़े | भोंपू=लाउडस्पीकर | दूर तक गाजिन=दूर तक गूंजे",
        []
    ),
    (
        "छोटा लैपटॉप बैग में समाया।",
        "नौनू लैपटॉप थैला मा ऐ।",
        "naunū laipaṭŏp thailā mā ai.",
        "nau-nu lap-top thai-la ma ai",
        "नौनू=छोटा | लैपटॉप=लैपटॉप | थैला मा ऐ=बैग में आया",
        []
    ),
    (
        "छोटी घड़ी कलाई पर बंधी।",
        "नौनी घड़ी हाथ मा बंधी।",
        "naunī ghaṛī hāth mā baṃdhī.",
        "nau-ni gha-di hath ma ban-dhi",
        "नौनी=छोटी | घड़ी=घड़ी | हाथ मा बंधी=कलाई पर बंधी",
        []
    ),
    (
        "छोटे पुर्जे जमीन पर गिरे।",
        "नौना पुर्जा भ्वैं पर गिरिन।",
        "naunā purjā bhvaiṃ par girin.",
        "nau-na pur-ja bhwain par gi-rin",
        "नौना=छोटे | पुर्जा=पुर्जे | भ्वैं पर गिरिन=जमीन पर गिरे",
        []
    ),
    (
        "लंबा केबल दीवार पर फैला।",
        "लामो केबल भींत पर फैलो।",
        "lāmo kebal bhīṃt par phailo.",
        "la-mo ca-ble bhint par phai-lo",
        "लामो=लंबा | केबल=केबल | भींत पर फैलो=दीवार पर फैला",
        []
    ),
    (
        "लंबी तार जमीन पर बिछी।",
        "लामि तार जमीन पर बिछी।",
        "lāmi tār jamīn par bichhī.",
        "la-mi tar ja-min par bi-chhi",
        "लामि=लंबी | तार=तार | जमीन पर बिछी=जमीन पर बिछी",
        []
    ),
    (
        "लंबे पाइप नाली से जुड़े।",
        "लामा पाइप नाळी से जुड़िन।",
        "lāmā pāip nāḷī se juṛin.",
        "la-ma pipe na-li se jud-in",
        "लामा=लंबे | पाइप=पाइप | नाळी से जुड़िन=नाली से जुड़े",
        []
    ),
    (
        "भारी जनरेटर कमरे में रखा।",
        "भारू जनरेटर कमरा मा राख्यो।",
        "bhārū janareṭar kamarā mā rākhyo.",
        "bha-ru ge-ne-ra-tor kam-ra ma rakh-yo",
        "भारू=भारी | जनरेटर=जनरेटर | कमरा मा राख्यो=कमरे में रखा",
        []
    ),
    (
        "भारी मोटर धीरे से घूमी।",
        "भारि मोटर हौले से घुमी।",
        "bhāri moṭar haule se ghumī.",
        "bha-ri mo-tor hau-le se ghu-mi",
        "भारि=भारी | मोटर=मोटर | हौले से घुमी=धीरे से घूमी",
        []
    ),
    (
        "भारी बॉक्स गाड़ी में चढ़े।",
        "भारा बक्सा मोटर मा चढ़िन।",
        "bhārā baksā moṭar mā chaṛhin.",
        "bha-ra bak-sa mo-tor ma chad-hin",
        "भारा=भारी | बक्सा=बॉक्स | मोटर मा चढ़िन=गाड़ी में चढ़े",
        []
    ),
    (
        "हल्का फोन हाथ से फिसला।",
        "हल्को फोन हाथ बटि फिसलो।",
        "halko phon hāth baṭi phisalo.",
        "hal-ko phone hath ba-ti phis-lo",
        "हल्को=हल्का | फोन=फोन | हाथ बटि फिसलो=हाथ से फिसला",
        []
    ),
    (
        "हल्की डिवाइस जेब में समाई।",
        "हल्कि मशीन खीसा मा ऐ।",
        "halki mashīn khīsā mā ai.",
        "hal-ki ma-chine khi-sa ma ai",
        "हल्कि=हल्की | मशीन=डिवाइस | खीसा मा ऐ=जेब में आई",
        []
    ),
    (
        "हल्के कवर मेज से उड़े।",
        "हल्का कवर मेज बटि उड़िन।",
        "halkā kavar mej baṭi uṛin.",
        "hal-ka co-ver mej ba-ti ud-in",
        "हल्का=हल्के | कवर=कवर | मेज बटि उड़िन=मेज से उड़े",
        []
    ),
    (
        "सस्ता माउस जल्दी खराब हुआ।",
        "सस्तो माउस जल्दी बिगड़ी गे।",
        "sasto māus jaldī bigaṛī ge.",
        "sas-to mouse jal-di big-di ge",
        "सस्तो=सस्ता | माउस=माउस | जल्दी बिगड़ी गे=जल्दी खराब हुआ",
        []
    ),
    (
        "सस्ती केबल तुरंत टूट गई।",
        "सस्ति केबल तुरंत टूटी गै।",
        "sastī kebal turaṃt ṭūṭī gai.",
        "sas-ti ca-ble tu-rant tu-ti gai",
        "सस्ति=सस्ती | केबल=केबल | तुरंत टूटी गै=तुरंत टूट गई",
        []
    ),
    (
        "सस्ते सॉकेट आग से जले।",
        "सस्ता सॉकेट आग मा सळगिन।",
        "sastā sŏkeṭ āg mā saḷagin.",
        "sas-ta soc-ket ag ma sal-gin",
        "सस्ता=सस्ते | सॉकेट=सॉकेट | आग मा सळगिन=आग से जले",
        []
    ),
    (
        "महंगा प्रिंटर दफ्तर में लगा।",
        "मंहगो प्रिंटर दफ्तर मा लग्यो।",
        "maṃhago priṃṭar daphatar mā lagyo.",
        "mahn-go prin-ter daf-tar ma lag-yo",
        "मंहगो=महंगा | प्रिंटर=प्रिंटर | दफ्तर मा लग्यो=दफ्तर में लगा",
        []
    ),
    (
        "महंगी स्क्रीन दीवार पर टंगी।",
        "मंहगि स्क्रीन भींत पर टंगी।",
        "maṃhagi skrīn bhīṃt par ṭaṃgī.",
        "mahn-gi screen bhint par tan-gi",
        "मंहगि=महंगी | स्क्रीन=स्क्रीन | भींत पर टंगी=दीवार पर टंगी",
        []
    ),
    (
        "महंगे कैमरे अलमारी में रखे।",
        "मंहगा कैमरा अलमारी मा राखिन।",
        "maṃhagā kaimarā alamārī mā rākhin.",
        "mahn-ga ca-me-ra al-ma-ri ma ra-khin",
        "मंहगा=महंगे | कैमरा=कैमरे | अलमारी मा राखिन=अलमारी में रखे",
        []
    ),
    (
        "तेज प्रोसेसर तुरंत गर्म हुआ।",
        "तेज प्रोसेसर तुरंत तातो ह्वे।",
        "tej prosesar turaṃt tāto hve.",
        "tej pro-ces-sor tu-rant ta-to hwe",
        "तेज=तेज | प्रोसेसर=प्रोसेसर | तुरंत तातो ह्वे=तुरंत गर्म हुआ",
        []
    ),
    (
        "धीमी ड्राइव देर से खुली।",
        "ढीलि ड्राइव अबेर मा खुली।",
        "ḍhīli ḍrāiv aber mā khulī.",
        "dhi-li drive a-ber ma khu-li",
        "ढीलि=धीमी | ड्राइव=ड्राइव | अबेर मा खुली=देर से खुली",
        []
    ),
    (
        "धीमे कंप्यूटर बंद हो गए।",
        "ढीला कंप्यूटर बंद ह्वै गैन।",
        "ḍhīlā kaṃpyūṭar baṃd hvai gain.",
        "dhi-la com-pu-ter band hwai gain",
        "ढीला=धीमे | कंप्यूटर=कंप्यूटर | बंद ह्वै गैन=बंद हो गए",
        []
    ),
    (
        "चौड़ा मॉनिटर मेज पर चमका।",
        "चौड़ो मॉनिटर मेज पर चमक्यो।",
        "chauṛo mŏniṭar mej par chamakyo.",
        "chau-do mo-ni-tor mej par chamk-yo",
        "चौड़ो=चौड़ा | मॉनिटर=मॉनिटर | मेज पर चमक्यो=मेज पर चमका",
        []
    ),
    (
        "चौड़ी खिड़की से रोशनी आई।",
        "चौड़ि खिड़की बटि घाम ऐ।",
        "chauṛi khiṛakī baṭi ghām ai.",
        "chau-di khid-ki ba-ti gham ai",
        "चौड़ि=चौड़ी | खिड़की बटि=खिड़की से | घाम ऐ=धूप आई",
        []
    ),
    (
        "चौड़े पैनल दीवार पर सजे।",
        "चौड़ा पैनल भींत पर सजिन।",
        "chauṛā painal bhīṃt par sajin.",
        "chau-da pa-nel bhint par sa-jin",
        "चौड़ा=चौड़े | पैनल=पैनल | भींत पर सजिन=दीवार पर सजे",
        []
    ),
    (
        "सीधा तार खंभे तक पहुंचा।",
        "सीधो तार खम्बा तक पहुँचो।",
        "sīdho tār khambā tak pau~chho.",
        "si-dho tar kham-ba tak paun-chho",
        "सीधो=सीधा | तार=तार | खम्बा तक पहुँचो=खंभे तक पहुंचा",
        []
    ),
    (
        "सीधी रेखा स्क्रीन पर खिंची।",
        "सीधि लीर स्क्रीन पर खिंची।",
        "sīdhi līr skrīn par khiṃchī.",
        "si-dhi lir screen par khin-chi",
        "सीधि=सीधी | लीर=रेखा | स्क्रीन पर खिंची=स्क्रीन पर खिंची",
        []
    ),
    (
        "सीधे रास्ते से केबल गुजरी।",
        "सीधा बाटा से केबल गै।",
        "sīdhā bāṭā se kebal gai.",
        "si-dha ba-ta se ca-ble gai",
        "सीधा बाटा से=सीधे रास्ते से | केबल गै=केबल गई",
        []
    ),
    (
        "टेढ़ा स्विच झटके से टूटा।",
        "टेढ़ो स्विच झटको से टूट्यो।",
        "ṭeṛho svich jhaṭako se ṭūṭyo.",
        "te-dho switch jhat-ko se tut-yo",
        "टेढ़ो=टेढ़ा | स्विच=स्विच | झटको से टूट्यो=झटके से टूटा",
        []
    ),
    (
        "टेढ़ी पिन सॉकेट में फंसी।",
        "टेढ़ि पिन सॉकेट मा फँसी।",
        "ṭeṛhi pin sŏkeṭ mā pha~sī.",
        "te-dhi pin soc-ket ma fan-si",
        "टेढ़ि=टेढ़ी | पिन=पिन | सॉकेट मा फँसी=सॉकेट में फंसी",
        []
    ),
    (
        "टेढ़े तार खंभे से लटके।",
        "टेढ़ा तार खम्बा बटि लटकिन।",
        "ṭeṛhā tār khambā baṭi laṭakin.",
        "te-dha tar kham-ba ba-ti lat-kin",
        "टेढ़ा=टेढ़े | तार=तार | खम्बा बटि लटकिन=खंभे से लटके",
        []
    ),
    (
        "पतला मोबाइल जेब में अटका।",
        "पातुळो मोबाइल खीसा मा फँस्यो।",
        "pātuḷo mobāil khīsā mā pha~syo.",
        "pa-tu-lo mo-bile khi-sa ma fan-syo",
        "पातुळो=पतला | मोबाइल=मोबाइल | खीसा मा फँस्यो=जेब में अटका",
        []
    ),
    (
        "पतली वायर कैंची से कटी।",
        "पातुळि तार कैंची से कटी।",
        "pātuḷi tār kaiṃchī se kaṭī.",
        "pa-tu-li tar kain-chi se ka-ti",
        "पातुळि=पतली | तार=तार | कैंची से कटी=कैंची से कटी",
        []
    ),
    (
        "पतले कवर धूप में मुड़े।",
        "पातुळा कवर घाम मा मुड़िन।",
        "pātuḷā kavar ghām mā muṛin.",
        "pa-tu-la co-ver gham ma mud-in",
        "पातुळा=पतले | कवर=कवर | घाम मा मुड़िन=धूप में मुड़े",
        []
    ),
    (
        "मोटा अडैप्टर बोर्ड में लगा।",
        "मोटो अडैप्टर बोर्ड मा लग्यो।",
        "moṭo aḍaipṭar borḍ mā lagyo.",
        "mo-to a-dap-tor board ma lag-yo",
        "मोटो=मोटा | अडैप्टर=अडैप्टर | बोर्ड मा लग्यो=बोर्ड में लगा",
        []
    ),
    (
        "मोटी बैटरी मशीन में फंसी।",
        "मोटि बैटरी मशीन मा फँसी।",
        "moṭi baiṭarī mashīn mā pha~sī.",
        "mo-ti bat-te-ry ma-chine ma fan-si",
        "मोटि=मोटी | बैटरी=बैटरी | मशीन मा फँसी=मशीन में फंसी",
        []
    ),
    (
        "मोटे स्विच अंगुली से दबे।",
        "मोटा स्विच अंगुली से दबिन।",
        "moṭā svich aṃgulī se dabin.",
        "mo-ta switch an-gu-li se da-bin",
        "मोटा=मोटे | स्विच=स्विच | अंगुली से दबिन=उंगली से दबे",
        []
    ),
    (
        "चमकीला डिस्प्ले अंधेरे में चमका।",
        "चमकीलो डिस्प्ले अंध्यार मा चमक्यो।",
        "chamakīlo ḍisple aṃdhyār mā chamakyo.",
        "cham-ki-lo dis-play an-dhyar ma chamk-yo",
        "चमकीलो=चमकीला | डिस्प्ले=डिस्प्ले | अंध्यार मा चमक्यो=अंधेरे में चमका",
        []
    ),
    (
        "चमकीली लाइट रात में जली।",
        "चमकीलि लाइट रात मा बली।",
        "chamakīli lāiṭ rāt mā balī.",
        "cham-ki-li light rat ma ba-li",
        "चमकीलि=चमकीली | लाइट=लाइट | रात मा बली=रात में जली",
        []
    ),
    (
        "चमकीले बटन दूर से दिखे।",
        "चमकीला बटन दूर बटि दिखिन।",
        "chamakīlā baṭan dūr baṭi dikhin.",
        "cham-ki-la but-ton dur ba-ti di-khin",
        "चमकीला=चमकीले | बटन=बटन | दूर बटि दिखिन=दूर से दिखे",
        []
    ),
    (
        "सुंदर गैजेट मेज पर रखा।",
        "सुघड़ गैजेट मेज पर धर्यो।",
        "sughaṛ gaijeṭ mej par dharyo.",
        "su-ghad gad-get mej par dhar-yo",
        "सुघड़=सुंदर | गैजेट=गैजेट | मेज पर धर्यो=मेज पर रखा",
        []
    ),
    (
        "सुंदर केस अलमारी में सजा।",
        "सुघड़ केस अलमारी मा सज्यो।",
        "sughaṛ kes alamārī mā sajyo.",
        "su-ghad case al-ma-ri ma saj-yo",
        "सुघड़=सुंदर | केस=केस | अलमारी मा सज्यो=अलमारी में सजा",
        []
    ),
    (
        "सुंदर खिलौने डिब्बे में भरे।",
        "सुघड़ खिलौना डब्बा मा भरिन।",
        "sughaṛ khilaunā ḍabbā mā bharin.",
        "su-ghad khi-lau-na dab-ba ma bha-rin",
        "सुघड़=सुंदर | खिलौना=खिलौने | डब्बा मा भरिन=डिब्बे में भरे",
        []
    ),
    (
        "कठिन पासवर्ड याद नहीं रहा।",
        "कठिन पासवर्ड याद नि रौ।",
        "kaṭhin pāsavarḍ yād ni rau.",
        "ka-thin pass-word yad ni rau",
        "कठिन=कठिन | पासवर्ड=पासवर्ड | याद नि रौ=याद नहीं रहा",
        []
    ),
    (
        "कठिन कोडिंग छात्र ने सीखी।",
        "कठिन कोडिंग नौना न सीखी।",
        "kaṭhin koḍiṃg naunā na sīkhī.",
        "ka-thin co-ding nau-na na si-khi",
        "कठिन=कठिन | कोडिंग=कोडिंग | नौना न सीखी=लड़के ने सीखी",
        []
    ),
    (
        "कठिन सवाल शिक्षक ने सुलझाए।",
        "कठिन सवाल मास्टर न सुलझैं।",
        "kaṭhin savāl māsṭar na sulajhaiṃ.",
        "ka-thin sa-wal mas-ter na sul-jhain",
        "कठिन=कठिन | सवाल=सवाल | मास्टर न सुलझैं=शिक्षक ने सुलझाए",
        []
    ),
    (
        "गोल माउस हाथ में बैठा।",
        "गोळो माउस हाथ मा बैठो।",
        "goḷo māus hāth mā baiṭho.",
        "go-lo mouse hath ma bai-tho",
        "गोळो=गोल | माउस=माउस | हाथ मा बैठो=हाथ में बैठा",
        []
    ),
    (
        "गोल घड़ी कलाई पर सजी।",
        "गोळी घड़ी हाथ मा सजी।",
        "goḷī ghaṛī hāth mā sajī.",
        "go-li gha-di hath ma sa-ji",
        "गोळी=गोल | घड़ी=घड़ी | हाथ मा सजी=कलाई पर सजी",
        []
    ),
    (
        "गोल लेंस कैमरे में लगे।",
        "गोळा लेंस कैमरा मा लगिन।",
        "goḷā laiṃs kaimarā mā lagin.",
        "go-la lens ca-me-ra ma la-gin",
        "गोळा=गोल | लेंस=लेंस | कैमरा मा लगिन=कैमरे में लगे",
        []
    ),
    (
        "चकोर चिप सॉकेट में बैठी।",
        "चकोर चिप सॉकेट मा बैठी।",
        "chakor chip sŏkeṭ mā baiṭhī.",
        "cha-kor chip soc-ket ma bai-thi",
        "चकोर=चकोर | चिप=चिप | सॉकेट मा बैठी=सॉकेट में बैठी",
        []
    ),
    (
        "नया हेडसेट बक्से से निकाला।",
        "नौळो हेडसेट बक्सा बटि निकालो।",
        "nauḷo heḍaseṭ baksā baṭi nikālo.",
        "nau-lo head-set bak-sa ba-ti ni-ka-lo",
        "नौळो=नया | हेडसेट=हेडसेट | बक्सा बटि निकालो=बक्से से निकाला",
        []
    ),
    (
        "नई घंटी दरवाजे पर बजी।",
        "नौळी घंटी दरवजा पर बजी।",
        "nauḷī ghaṃṭī daravajā par bajī.",
        "nau-li ghan-ti dar-wa-ja par ba-ji",
        "नौळी=नई | घंटी=घंटी | दरवजा पर बजी=दरवाजे पर बजी",
        []
    ),
    (
        "नए कैमरे छत पर लगे।",
        "नौळा कैमरा छथ पर लगिन।",
        "nauḷā kaimarā chhath par lagin.",
        "nau-la ca-me-ra chhath par la-gin",
        "नौळा=नए | कैमरा=कैमरे | छथ पर लगिन=छत पर लगे",
        []
    ),
    (
        "पुराना मॉनिटर कमरे से हटाया।",
        "पुराणो मॉनिटर कमरा बटि हटै।",
        "purāṇo mŏniṭar kamarā baṭi haṭai.",
        "pu-ra-no mo-ni-tor kam-ra ba-ti ha-tai",
        "पुराणो=पुराना | मॉनिटर=मॉनिटर | कमरा बटि हटै=कमरे से हटाया",
        []
    ),
    (
        "पुरानी बैटरी कचरे में फेंकी।",
        "पुरानि बैटरी कूड़ा मा फ्यांकी।",
        "purāni baiṭarī kūṛā mā phyāṃkī.",
        "pu-ra-ni bat-te-ry ku-da ma phyan-ki",
        "पुरानि=पुरानी | बैटरी=बैटरी | कूड़ा मा फ्यांकी=कचरे में फेंकी",
        []
    ),
    (
        "पुराने चार्जर दुकान में जमाए।",
        "पुराणा चार्जर दुकान मा रखिन।",
        "purāṇā chārjar dukān mā rakhin.",
        "pu-ra-na char-ger du-kan ma ra-khin",
        "पुराणा=पुराने | चार्जर=चार्जर | दुकान मा रखिन=दुकान में रखे",
        []
    ),
    (
        "बड़ा पैनल छत पर चमका।",
        "बडो पैनल छथ पर चमक्यो।",
        "baṛo painal chhath par chamakyo.",
        "ba-do pa-nel chhath par chamk-yo",
        "बडो=बड़ा | पैनल=पैनल | छथ पर चमक्यो=छत पर चमका",
        []
    ),
    (
        "बड़ी मशीन जमीन पर हिली।",
        "बडि मशीन भ्वैं पर हल्ली।",
        "baṛi mashīn bhvaiṃ par hallī.",
        "ba-di ma-chine bhwain par hal-li",
        "बडि=बड़ी | मशीन=मशीन | भ्वैं पर हल्ली=जमीन पर हिली",
        []
    )
]

def main():
    records = []
    seq = 1

    for hi, gbm, rom, pron, gloss, ents in DATA_C1:
        rec = {
            "id": f"V3-B25-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["comitative_dagad", "copula_present"],
            "domain": "migration_city",
            "register": "casual_peer",
            "honorific_tier": "none",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "medium",
            "source_rule": "comitative_dagad",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-COMITATIVE-DAGAD-01",
            "batch_id": "B-25",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    for hi, gbm, rom, pron, gloss, ents in DATA_C2:
        rec = {
            "id": f"V3-B25-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["comitative_dagad", "copula_present"],
            "domain": "folk_proverbs",
            "register": "respectful_elder",
            "honorific_tier": "aap",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "medium",
            "source_rule": "comitative_dagad",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-COMITATIVE-DAGAD-02",
            "batch_id": "B-25",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    for hi, gbm, rom, pron, gloss, ents in DATA_C3:
        rec = {
            "id": f"V3-B25-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["adjective_gender_concord", "copula_present"],
            "domain": "modern_tech",
            "register": "casual_peer",
            "honorific_tier": "none",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "short_3_6",
            "difficulty": "easy",
            "source_rule": "adjective_gender_concord",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-ADJECTIVE-CONCORD-01",
            "batch_id": "B-25",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    out_path = Path("data/staging/v3_candidates/B-25.raw.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(records)} records to {out_path}")

if __name__ == "__main__":
    main()
