#!/usr/bin/env python3
"""
Generator script for Batch B-18.
Total: 120 pairs.
Cells:
- C-YES-NO-QUESTION-01: 60 pairs (festivals_religion, question, short_3_6)
- C-YES-NO-QUESTION-02: 60 pairs (migration_city, casual_peer, medium_7_14)
"""
import json
from pathlib import Path

DATA_C1 = [
    (
        "क्या आप मंदिर में बैठेंगे?",
        "आप मंदिर मा बैठला?",
        "āp maṃdir mā baiṭhalā?",
        "ap man-dir ma baith-la",
        "आप=आप | मंदिर मा=मंदिर में | बैठला=बैठेंगे",
        []
    ),
    (
        "क्या दाजु पूजा में बैठे?",
        "दाजु पूजा मा बैठा?",
        "dāju pūjā mā baiṭhā?",
        "da-ju pu-ja ma bai-tha",
        "दाजु=बड़े भाई | पूजा मा=पूजा में | बैठा=बैठे",
        []
    ),
    (
        "क्या दिदी सुबह जल्दी उठीं?",
        "दिदी सबेर जल्दी उठीं?",
        "didī saber jaldī uṭhīṃ?",
        "di-di sa-ber jal-di u-thin",
        "दिदी=बड़ी बहन | सबेर=सुबह | जल्दी=जल्दी | उठीं=उठीं",
        []
    ),
    (
        "क्या बालक रात को सोया?",
        "नौनु रात मा सूतो?",
        "naunu rāt mā sūto?",
        "nau-nu rat ma su-to",
        "नौनु=बालक | रात मा=रात को | सूतो=सोया",
        []
    ),
    (
        "क्या तुमने कोदु का भोग लगाया?",
        "तैन कोदु कु भोग लगै?",
        "tain kodu ku bhog lagai?",
        "tain ko-du ku bhog la-gai",
        "तैन=तुमने | कोदु कु=कोदु का | भोग लगै=भोग लगाया",
        []
    ),
    (
        "क्या बुबा ने गहत पकाया?",
        "बुबान गहत पकै?",
        "bubān gahat pakai?",
        "bu-ban ga-hat pa-kai",
        "बुबान=पिता ने | गहत=गहत | पकै=पकाया",
        []
    ),
    (
        "क्या मसूरी में मेला लगा?",
        "मसूरी मा कौथिग लग्युं?",
        "masūrī mā kauthig lagyuṃ?",
        "ma-su-ri ma kau-thig lag-yun",
        "मसूरी मा=मसूरी में | कौथिग लग्युं=मेला लगा",
        [{"surface": "मसूरी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या रावत जी मंदिर आए?",
        "रावत जी मंदिर आया?",
        "rāvat jī maṃdir āyā?",
        "ra-wat ji man-dir a-ya",
        "रावत=रावत | जी=जी | मंदिर आया=मंदिर आए",
        [{"surface": "रावत", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या ब्वै ने दीया जलाया?",
        "ब्वैन दीयो बाल्यो?",
        "bwain dīyo bālyo?",
        "bwain di-yo bal-yo",
        "ब्वैन=माँ ने | दीयो बाल्यो=दीया जलाया",
        []
    ),
    (
        "क्या पंडित जी हवन करेंगे?",
        "पंडित जी होम करला?",
        "paṃḍit jī hom karalā?",
        "pan-dit ji hom kar-la",
        "पंडित जी=पंडित जी | होम करला=हवन करेंगे",
        []
    ),
    (
        "क्या काकी ने व्रत रखा?",
        "काकीन बरत राख्यो?",
        "kākīn barat rākhyo?",
        "ka-kin ba-rat rakh-yo",
        "काकीन=चाची ने | बरत राख्यो=व्रत रखा",
        []
    ),
    (
        "क्या काका ने शंख बजाया?",
        "काकान शंख बजयो?",
        "kākān shaṃkh bajayo?",
        "ka-kan shankh ba-ja-yo",
        "काकान=चाचा ने | शंख बजयो=शंख बजाया",
        []
    ),
    (
        "क्या दादी ने कथा सुनी?",
        "दादीन कथा सुणी?",
        "dādīn kathā suṇī?",
        "da-din ka-tha su-ni",
        "दादीन=दादी ने | कथा सुणी=कथा सुनी",
        []
    ),
    (
        "क्या दादा जी तीर्थ गए?",
        "दादा जी तीरथ गैन?",
        "dādā jī tīrath gain?",
        "da-da ji ti-rath gain",
        "दादा जी=दादा जी | तीरथ गैन=तीर्थ गए",
        []
    ),
    (
        "क्या लड़की ने आरती उतारी?",
        "नौनीन आरती उतै?",
        "naunīn āratī utai?",
        "nau-nin ar-ti u-tai",
        "नौनीन=लड़की ने | आरती उतै=आरती उतारी",
        []
    ),
    (
        "क्या चाची ने फूल चढ़ाए?",
        "चाचीन फूल चढ़ाया?",
        "chāchīn phūl chaṛhāyā?",
        "cha-chin phul chad-ha-ya",
        "चाचीन=चाची ने | फूल चढ़ाया=फूल चढ़ाए",
        []
    ),
    (
        "क्या चाचा ने नारियल फोड़ा?",
        "चाचान नारियल फोड़ि?",
        "chāchān nāriyal phoṛi?",
        "cha-chan na-ri-yal pho-di",
        "चाचान=चाचा ने | नारियल फोड़ि=नारियल फोड़ा",
        []
    ),
    (
        "क्या माता जी गंगा नहाईं?",
        "मातान गंगा नहाईं?",
        "mātān gaṃgā nahāīṃ?",
        "ma-tan gan-ga na-ha-in",
        "मातान=माता जी ने | गंगा नहाईं=गंगा नहाईं",
        []
    ),
    (
        "क्या भक्त ने भजन गाया?",
        "भक्तन भजन गायो?",
        "bhaktan bhajan gāyo?",
        "bhak-tan bha-jan ga-yo",
        "भक्तन=भक्त ने | भजन गायो=भजन गाया",
        []
    ),
    (
        "क्या साधु ने धूनी रमाई?",
        "साधुन धूणी रमै?",
        "sādhun dhūṇī ramai?",
        "sa-dhun dhu-ni ra-mai",
        "साधुन=साधु ने | धूणी रमै=धूनी रमाई",
        []
    ),
    (
        "क्या तुमने नया टीका लगाया?",
        "तैन नौळो टीको लगै?",
        "tain nauḷo ṭīko lagai?",
        "tain nau-lo ti-ko la-gai",
        "तैन=तुमने | नौळो टीको लगै=नया टीका लगाया",
        []
    ),
    (
        "क्या आप गंगाजल लाए?",
        "आप गंगाजळ ल्हाया?",
        "āp gaṃgājaḷ lhāyā?",
        "ap gan-ga-jal lha-ya",
        "आप=आप | गंगाजळ ल्हाया=गंगाजल लाए",
        []
    ),
    (
        "क्या दाजु धूप में बैठे?",
        "दाजु घाम मा बैठा?",
        "dāju ghām mā baiṭhā?",
        "da-ju gham ma bai-tha",
        "दाजु=बड़े भाई | घाम मा=धूप में | बैठा=बैठे",
        []
    ),
    (
        "क्या दिदी पूजा में बैठीं?",
        "दिदी पूजा मा बैठीं?",
        "didī pūjā mā baiṭhīṃ?",
        "di-di pu-ja ma bai-thin",
        "दिदी=बड़ी बहन | पूजा मा=पूजा में | बैठीं=बैठीं",
        []
    ),
    (
        "क्या बुबा तड़के उठे?",
        "बुबा भोर मा उठा?",
        "bubā bhor mā uṭhā?",
        "bu-ba bhor ma u-tha",
        "बुबा=पिता जी | भोर मा=तड़के | उठा=उठे",
        []
    ),
    (
        "क्या ब्वै रात में सोई?",
        "ब्वै रात मा सूती?",
        "bwai rāt mā sūtī?",
        "bwai rat ma su-ti",
        "ब्वै=माँ | रात मा=रात में | सूती=सोई",
        []
    ),
    (
        "क्या तुमने कोदु साफ किया?",
        "तैन कोदु साफ करी?",
        "tain kodu sāph karī?",
        "tain ko-du saf ka-ri",
        "तैन=तुमने | कोदु साफ करी=कोदु साफ किया",
        []
    ),
    (
        "क्या दिदी ने गहत धोया?",
        "दिदीन गहत धोयो?",
        "didīn gahat dhoyo?",
        "di-din ga-hat dho-yo",
        "दिदीन=दीदी ने | गहत धोयो=गहत धोया",
        []
    ),
    (
        "क्या मसूरी का मंदिर खुला?",
        "मसूरी कु मंदिर खुल्यो?",
        "masūrī ku maṃdir khulyo?",
        "ma-su-ri ku man-dir khul-yo",
        "मसूरी कु=मसूरी का | मंदिर खुल्यो=मंदिर खुला",
        [{"surface": "मसूरी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या रावत जी कल आएंगे?",
        "रावत जी भोल आला?",
        "rāvat jī bhol ālā?",
        "ra-wat ji bhol a-la",
        "रावत=रावत | जी=जी | भोल आला=कल आएंगे",
        [{"surface": "रावत", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या तुमने धूप बत्ती जलाई?",
        "तैन धूप बाल्यो?",
        "tain dhūp bālyo?",
        "tain dhup bal-yo",
        "तैन=तुमने | धूप बाल्यो=धूप जलाई",
        []
    ),
    (
        "क्या पुजारी ने घंटी बजाई?",
        "पुजारीन घंटी बजै?",
        "pujārīn ghaṃṭī bajai?",
        "pu-ja-rin ghan-ti ba-jai",
        "पुजारीन=पुजारी ने | घंटी बजै=घंटी बजाई",
        []
    ),
    (
        "क्या महिला ने कलश भरा?",
        "औरतन कलश भरि?",
        "auratan kalash bhari?",
        "au-rat-an ka-lash bha-ri",
        "औरतन=महिला ने | कलश भरि=कलश भरा",
        []
    ),
    (
        "क्या आदमी ने प्रसाद बाँटा?",
        "मनखिन प्रसाद बांडि?",
        "manakhin prasād bāṃḍi?",
        "man-khin pra-sad ban-di",
        "मनखिन=आदमी ने | प्रसाद बांडि=प्रसाद बाँटा",
        []
    ),
    (
        "क्या नौनी ने उपवास रखा?",
        "नौनीन उपास राख्यो?",
        "naunīn upās rākhyo?",
        "nau-nin u-pas rakh-yo",
        "नौनीन=लड़की ने | उपास राख्यो=उपवास रखा",
        []
    ),
    (
        "क्या नौनु ने अगरबत्ती ली?",
        "नौनुन धूप ल्ही?",
        "naunun dhūp lhī?",
        "nau-nun dhup lhi",
        "नौनुन=लड़के ने | धूप ल्ही=अगरबत्ती ली",
        []
    ),
    (
        "क्या पंडित जी मंत्र पढ़ेंगे?",
        "पंडित जी मंत्र पढ़ला?",
        "paṃḍit jī maṃtra paṛhalā?",
        "pan-dit ji man-tra padh-la",
        "पंडित जी=पंडित जी | मंत्र पढ़ला=मंत्र पढ़ेंगे",
        []
    ),
    (
        "क्या भक्त ने ढोल बजाया?",
        "भक्तन ढोल बजयो?",
        "bhaktan ḍhol bajayo?",
        "bhak-tan dhol ba-ja-yo",
        "भक्तन=भक्त ने | ढोल बजयो=ढोल बजाया",
        []
    ),
    (
        "क्या चाची ने दिया देखा?",
        "चाचीन दीयो दिखि?",
        "chāchīn dīyo dikhi?",
        "cha-chin di-yo di-khi",
        "चाचीन=चाची ने | दीयो दिखि=दिया देखा",
        []
    ),
    (
        "क्या चाचा जी उठ गए?",
        "चाचा जी उठी गैन?",
        "chāchā jī uṭhī gain?",
        "cha-cha ji u-thi gain",
        "चाचा जी=चाचा जी | उठी गैन=उठ गए",
        []
    ),
    (
        "क्या दादी चटाई पर बैठीं?",
        "दादी चटाई मा बैठीं?",
        "dādī chaṭāī mā baiṭhīṃ?",
        "da-di cha-ta-i ma bai-thin",
        "दादी=दादी | चटाई मा=चटाई पर | बैठीं=बैठीं",
        []
    ),
    (
        "क्या दादा जी जल्दी सोए?",
        "दादा जी जल्दी सूता?",
        "dādā jī jaldī sūtā?",
        "da-da ji jal-di su-ta",
        "दादा जी=दादा जी | जल्दी सूता=जल्दी सोए",
        []
    ),
    (
        "क्या दाजु ने सिंदूर लाया?",
        "दाजुन पिठैं ल्हायो?",
        "dājun piṭhaiṃ lhāyo?",
        "da-jun pi-thain lha-yo",
        "दाजुन=बड़े भाई ने | पिठैं ल्हायो=सिंदूर लाया",
        []
    ),
    (
        "क्या दिदी ने माला बनाई?",
        "दिदीन माळा बणै?",
        "didīn māḷā baṇai?",
        "di-din ma-la ba-nai",
        "दिदीन=दीदी ने | माळा बणै=माला बनाई",
        []
    ),
    (
        "क्या तुमने कोदु पीसा?",
        "तैन कोदु पीस?",
        "tain kodu pīs?",
        "tain ko-du pis",
        "तैन=तुमने | कोदु पीस=कोदु पीसा",
        []
    ),
    (
        "क्या बुबा ने गहत बेचा?",
        "बुबान गहत बेच्यो?",
        "bubān gahat bechyo?",
        "bu-ban ga-hat bech-yo",
        "बुबान=पिता ने | गहत बेच्यो=गहत बेचा",
        []
    ),
    (
        "क्या मसूरी में बर्फ पड़ी?",
        "मसूरी मा हिउँ प्वड़ि?",
        "masūrī mā hiu~ pwaṛi?",
        "ma-su-ri ma hi-un pwo-di",
        "मसूरी मा=मसूरी में | हिउँ प्वड़ि=बर्फ पड़ी",
        [{"surface": "मसूरी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या रावत जी पूजा करेंगे?",
        "रावत जी पूजा करला?",
        "rāvat jī pūjā karalā?",
        "ra-wat ji pu-ja kar-la",
        "रावत=रावत | जी=जी | पूजा करला=पूजा करेंगे",
        [{"surface": "रावत", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या ब्वै ने रोटियां बनाईं?",
        "ब्वैन रोटियां बणैं?",
        "bwain roṭiyā~ baṇaiṃ?",
        "bwain ro-ti-yan ba-nain",
        "ब्वैन=माँ ने | रोटियां बणैं=रोटियां बनाईं",
        []
    ),
    (
        "क्या साधु ने पानी पिया?",
        "साधुन पाणी पी?",
        "sādhun pāṇī pī?",
        "sa-dhun pa-ni pi",
        "साधुन=साधु ने | पाणी पी=पानी पिया",
        []
    ),
    (
        "क्या काकी ने थाली सजाई?",
        "काकीन थाली सजै?",
        "kākīn thālī sajai?",
        "ka-kin tha-li sa-jai",
        "काकीन=चाची ने | थाली सजै=थाली सजाई",
        []
    ),
    (
        "क्या भाई ने झंडा फहराया?",
        "भैन ध्वज फहरै?",
        "bhain dhvaj phaharai?",
        "bhain dhwaj fah-rai",
        "भैन=भाई ने | ध्वज फहरै=झंडा फहराया",
        []
    ),
    (
        "क्या बहन ने हलवा बनाया?",
        "बैणीन सीरो बणै?",
        "baiṇīn sīro baṇai?",
        "bai-nin si-ro ba-nai",
        "बैणीन=बहन ने | सीरो बणै=हलवा बनाया",
        []
    ),
    (
        "क्या तुमने अगरबत्ती सुलगाई?",
        "तैन धूप सलखै?",
        "tain dhūp salakhai?",
        "tain dhup sal-khai",
        "तैन=तुमने | धूप सलखै=धूप जलाई",
        []
    ),
    (
        "क्या आप दर्शन करेंगे?",
        "आप दर्शन करला?",
        "āp darshan karalā?",
        "ap dar-shan kar-la",
        "आप=आप | दर्शन करला=दर्शन करेंगे",
        []
    ),
    (
        "क्या पुजारी जी आश्रम लौटे?",
        "पुजारी जी आश्रम लौटीं?",
        "pujārī jī āshram lauṭīṃ?",
        "pu-ja-ri ji ash-ram lau-tin",
        "पुजारी जी=पुजारी जी | आश्रम लौटीं=आश्रम लौटे",
        []
    ),
    (
        "क्या महिला ने उपवास तोड़ा?",
        "औरतन उपास तोड़ि?",
        "auratan upās toṛi?",
        "au-rat-an u-pas to-di",
        "औरतन=महिला ने | उपास तोड़ि=उपवास तोड़ा",
        []
    ),
    (
        "क्या पुरुष ने दान दिया?",
        "मनखिन दान दियो?",
        "manakhin dān diyo?",
        "man-khin dan di-yo",
        "मनखिन=पुरुष ने | दान दियो=दान दिया",
        []
    ),
    (
        "क्या नौनी ने चुनरी ओढ़ी?",
        "नौनीन ओढ़णी ओढ़ी?",
        "naunīn oṛhaṇī oṛhī?",
        "nau-nin odh-ni odh-i",
        "नौनीन=लड़की ने | ओढ़णी ओढ़ी=चुनरी ओढ़ी",
        []
    ),
    (
        "क्या नौनु मंदिर में दौड़ा?",
        "नौनु मंदिर मा दौड़ी?",
        "naunu maṃdir mā dauṛī?",
        "nau-nu man-dir ma dau-di",
        "नौनु=लड़का | मंदिर मा=मंदिर में | दौड़ी=दौड़ा",
        []
    )
]

DATA_C2 = [
    (
        "क्या तुम कल सुबह बस से हरिद्वार चलोगे?",
        "तू भोल सबेर बस बटि हरिद्वार चल्ला?",
        "tū bhol saber bas baṭi haridvār challā?",
        "tu bhol sa-ber bas ba-ti ha-rid-war chal-la",
        "तू=तुम | भोल=कल | सबेर=सुबह | बस बटि=बस से | हरिद्वार=हरिद्वार | चल्ला=चलोगे",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या बिष्ट जी ने शहर में नया कमरा किराए पर लिया?",
        "बिष्ट जी न सहर मा नौळो कमरो किराय पर ल्ही?",
        "biṣṭ jī na sahar mā nauḷo kamaro kirāy par lhī?",
        "bisht ji na sa-har ma nau-lo kam-ro ki-ray par lhi",
        "बिष्ट=बिष्ट | जी=जी | न=ने | सहर मा=शहर में | नौळो कमरो=नया कमरा | किराय पर=किराए पर | ल्ही=लिया",
        [{"surface": "बिष्ट", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या तुम्हारी भुली देहरादून के बड़े कॉलेज में पढ़ती है?",
        "त्यारी भुली देहरादून का बड़ा कॉलेज मा पढ़दी च?",
        "tyārī bhulī deharādūn kā baṛā kŏlej mā paṛhadī ch?",
        "tya-ri bhu-li deh-ra-dun ka ba-da col-lege ma padh-di ch",
        "त्यारी=तुम्हारी | भुली=छोटी बहन | देहरादून का=देहरादून के | बड़ा कॉलेज मा=बड़े कॉलेज में | पढ़दी च=पढ़ती है",
        []
    ),
    (
        "क्या तुम्हारी भैणि शहर के दफ्तर में नौकरी करती है?",
        "त्यारी भैणि सहर का दफ्तर मा नौकरी करदी च?",
        "tyārī bhaiṇi sahar kā daphtar mā naukarī karadī ch?",
        "tya-ri bhai-ni sa-har ka daf-tar ma nau-kri kar-di ch",
        "त्यारी=तुम्हारी | भैणि=बहन | सहर का=शहर के | दफ्तर मा=दफ्तर में | नौकरी करदी च=नौकरी करती है",
        []
    ),
    (
        "क्या लड़का स्टेशन पर तेजी से भागकर बस में चढ़ा?",
        "नौनु स्टेशन पर तेजी से भागी बस मा चढ़ो?",
        "naunu sṭeshan par tejī se bhāgī bas mā chaṛho?",
        "nau-nu ste-shan par te-ji se bha-gi bas ma chad-ho",
        "नौनु=लड़का | स्टेशन पर=स्टेशन पर | तेजी से=तेजी से | भागी=भागकर | बस मा=बस में | चढ़ो=चढ़ा",
        []
    ),
    (
        "क्या तुमने गांव से शहर आते समय भट्ट की दाल लाई?",
        "तैन गौं बटि सहर आंद वखत भट्ट की दाल ल्हाय?",
        "tain gauṃ baṭi sahar āṃd vakhat bhaṭṭ kī dāl lhāy?",
        "tain gaun ba-ti sa-har and va-khat bhatt ki dal lhay",
        "तैन=तुमने | गौं बटि=गांव से | सहर आंद वखत=शहर आते समय | भट्ट की दाल=भट्ट की दाल | ल्हाय=लाई",
        []
    ),
    (
        "क्या चाचा जी पहाड़ से चौंलाई का साग शहर लाए?",
        "चाचा जी पहाड़ बटि चौंलाई कु साग सहर ल्हाय?",
        "chāchā jī pahāṛ baṭi chauṃlāī ku sāg sahar lhāy?",
        "cha-cha ji pa-had ba-ti chaun-la-i ku sag sa-har lhay",
        "चाचा जी=चाचा जी | पहाड़ बटि=पहाड़ से | चौंलाई कु साग=चौंलाई का साग | सहर ल्हाय=शहर लाए",
        []
    ),
    (
        "क्या तुम शाम को स्टेशन की तरफ हमारे साथ चलोगे?",
        "तू ब्याळ स्टेशन की तरफ हमरा दगड़ि चल्ला?",
        "tū byāḷ sṭeshan kī taraph hamarā dagaṛi challā?",
        "tu byal ste-shan ki ta-raf ham-ra dag-di chal-la",
        "तू=तुम | ब्याळ=शाम को | स्टेशन की तरफ=स्टेशन की तरफ | हमरा दगड़ि=हमारे साथ | चल्ला=चलोगे",
        []
    ),
    (
        "क्या तुम्हारा भाई शहर के छात्रावास में रहकर पढ़ता है?",
        "त्यार भै सहर का हॉस्टल मा रौंकी पढ़दु च?",
        "tyār bhai sahar kā hŏsṭal mā rauṃkī paṛhadu ch?",
        "tyar bhai sa-har ka hos-tal ma raun-ki padh-du ch",
        "त्यार=तुम्हारा | भै=भाई | सहर का=शहर के | हॉस्टल मा=छात्रावास में | रौंकी=रहकर | पढ़दु च=पढ़ता है",
        []
    ),
    (
        "क्या नौजवान स्टेशन पर रेलगाड़ी पकड़ने के लिए तेजी से भागा?",
        "नौजवान स्टेशन पर रेलगाड़ी पकड़ना खातिर तेजी से भागो?",
        "naujavān sṭeshan par relagāṛī pakaṛanā khātir tejī se bhāgo?",
        "nau-ja-wan ste-shan par rel-ga-di pak-ad-na kha-tir te-ji se bha-go",
        "नौजवान=नौजवान | स्टेशन पर=स्टेशन पर | रेलगाड़ी पकड़ना खातिर=रेलगाड़ी पकड़ने के लिए | तेजी से=तेजी से | भागो=भागा",
        []
    ),
    (
        "क्या तुम्हारी भुली ने शहर में सिलाई का काम सीखा?",
        "त्यारी भुलीन सहर मा सिलाई कु काम सीक्यो?",
        "tyārī bhulīn sahar mā silāī ku kām sīkyo?",
        "tya-ri bhu-lin sa-har ma si-la-i ku kam sik-yo",
        "त्यारी=तुम्हारी | भुलीन=छोटी बहन ने | सहर मा=शहर में | सिलाई कु काम=सिलाई का काम | सीक्यो=सीखा",
        []
    ),
    (
        "क्या तुम्हारी भैणि छुट्टी में गांव वापस लौट आई?",
        "त्यारी भैणि छुट्टी मा गौं पाछी ऐगे?",
        "tyārī bhaiṇi chuṭṭī mā gauṃ pāchhī aige?",
        "tya-ri bhai-ni chut-ti ma gaun pa-chhi ai-ge",
        "त्यारी=तुम्हारी | भैणि=बहन | छुट्टी मा=छुट्टी में | गौं=गांव | पाछी ऐगे=वापस लौट आई",
        []
    ),
    (
        "क्या बिष्ट जी ने हरिद्वार में अपनी नई दुकान खोली?",
        "बिष्ट जी न हरिद्वार मा अपणी नौळी दुकान खोली?",
        "biṣṭ jī na haridvār mā apaṇī nauḷī dukān kholī?",
        "bisht ji na ha-rid-war ma ap-ni nau-li du-kan kho-li",
        "बिष्ट=बिष्ट | जी=जी | न=ने | हरिद्वार मा=हरिद्वार में | अपणी नौळी दुकान=अपनी नई दुकान | खोली=खोली",
        [
            {"surface": "बिष्ट", "type": "person", "copied_verbatim": True},
            {"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}
        ]
    ),
    (
        "क्या तुमने डिब्बे में भट्ट और गहत भरकर रखे हैं?",
        "तैन डिब्बा मा भट्ट अर गहत भरिकै राखीं छन?",
        "tain ḍibbā mā bhaṭṭ ar gahat bharikai rākhīṃ chhan?",
        "tain dib-ba ma bhatt ar ga-hat bha-ri-kai ra-khin chhan",
        "तैन=तुमने | डिब्बा मा=डिब्बे में | भट्ट अर गहत=भट्ट और गहत | भरिकै राखीं छन=भरकर रखे हैं",
        []
    ),
    (
        "क्या काकी ने चौंलाई के बीज खेत में बोए थे?",
        "काकीन चौंलाई का बीज सारि मा बोया छा?",
        "kākīn chauṃlāī kā bīj sāri mā boyā chhā?",
        "ka-kin chaun-la-i ka bij sa-ri ma bo-ya chha",
        "काकीन=चाची ने | चौंलाई का बीज=चौंलाई के बीज | सारि मा=खेत में | बोया छा=बोए थे",
        []
    ),
    (
        "क्या तुम सब लोग कल रात पैदल चलकर आए?",
        "तुम सब मनखी कल्या रात हिंडिकै आया?",
        "tum sab manakhī kalyā rāt hiṃḍikai āyā?",
        "tum sab man-khi kal-ya rat hin-di-kai a-ya",
        "तुम सब मनखी=तुम सब लोग | कल्या रात=कल रात | हिंडिकै आया=पैदल चलकर आए",
        []
    ),
    (
        "क्या लड़की परीक्षा की तैयारी के लिए रात भर पढ़ी?",
        "नौनी परीक्षा की तैयारी खातिर रात भरि पढ़ी?",
        "naunī parīkṣā kī taiyārī khātir rāt bhari paṛhī?",
        "nau-ni pa-rik-sha ki tai-ya-ri kha-tir rat bha-ri padh-i",
        "नौनी=लड़की | परीक्षा की तैयारी खातिर=परीक्षा की तैयारी के लिए | रात भरि पढ़ी=रात भर पढ़ी",
        []
    ),
    (
        "क्या यात्री बस छूटने के डर से तेजी से भागा?",
        "यात्री बस छूटणा का डर से तेजी से भागो?",
        "yātrī bas chhūṭanā kā ḍar se tejī se bhāgo?",
        "ya-tri bas chhut-na ka dar se te-ji se bha-go",
        "यात्री=यात्री | बस छूटणा का डर से=बस छूटने के डर से | तेजी से=तेजी से | भागो=भागा",
        []
    ),
    (
        "क्या भुली ने शहर के बड़े बाजार से कपड़े खरीदे?",
        "भुलीन सहर का बड़ा बजार बटि लुगड़ा बिसाता?",
        "bhulīn sahar kā baṛā bajār baṭi lugaṛā bisātā?",
        "bhu-lin sa-har ka ba-da ba-jar ba-ti lug-da bi-sa-ta",
        "भुलीन=छोटी बहन ने | सहर का बड़ा बजार बटि=शहर के बड़े बाजार से | लुगड़ा बिसाता=कपड़े खरीदे",
        []
    ),
    (
        "क्या भैणि ने पहली बार रेलगाड़ी की यात्रा की?",
        "भैणीन पहली बार रेलगाड़ी की जात्रा करी?",
        "bhaiṇīn pahalī bār relagāṛī kī jātrā karī?",
        "bhai-nin pah-li bar rel-ga-di ki jat-ra ka-ri",
        "भैणीन=बहन ने | पहली बार=पहली बार | रेलगाड़ी की जात्रा=रेलगाड़ी की यात्रा | करी=की",
        []
    ),
    (
        "क्या बिष्ट जी दिल्ली से अपने गांव लौट आए?",
        "बिष्ट जी दिल्ली बटि अपणा गौं लौटी ऐन?",
        "biṣṭ jī dillī baṭi apaṇā gauṃ lauṭī ain?",
        "bisht ji dil-li ba-ti ap-na gaun lau-ti ain",
        "बिष्ट=बिष्ट | जी=जी | दिल्ली बटि=दिल्ली से | अपणा गौं=अपने गांव | लौटी ऐन=लौट आए",
        [{"surface": "बिष्ट", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या तुम हरिद्वार जाकर गंगा में स्नान करोगे?",
        "तू हरिद्वार जैकै गंगा मा न्हौला?",
        "tū haridvār jaikai gaṃgā mā nhaulā?",
        "tu ha-rid-war jai-kai gan-ga ma nhau-la",
        "तू=तुम | हरिद्वार जैकै=हरिद्वार जाकर | गंगा मा=गंगा में | न्हौला=स्नान करोगे",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या तुमने शहर के नए कमरे का किराया दे दिया?",
        "तैन सहर का नौळा कमरा कु किरायो दे दे?",
        "tain sahar kā nauḷā kamarā ku kirāyo de de?",
        "tain sa-har ka nau-la kam-ra ku ki-ra-yo de de",
        "तैन=तुमने | सहर का=शहर के | नौळा कमरा कु=नए कमरे का | किरायो दे दे=किराया दे दिया",
        []
    ),
    (
        "क्या चाचा जी ने शहर की कंपनी में काम शुरू किया?",
        "चाचा जी न सहर की कंपनी मा काम शुरू करे?",
        "chāchā jī na sahar kī kaṃpanī mā kām shurū kare?",
        "cha-cha ji na sa-har ki kam-pa-ni ma kam shu-ru ka-re",
        "चाचा जी न=चाचा जी ने | सहर की कंपनी मा=शहर की कंपनी में | काम शुरू करे=काम शुरू किया",
        []
    ),
    (
        "क्या तुमने गांव से भेजे गए पैसे बैंक से निकाले?",
        "तैन गौं बटि भिज्या टका बैंक बटि निकालिन?",
        "tain gauṃ baṭi bhijyā ṭakā baiṃk baṭi nikālin?",
        "tain gaun ba-ti bhij-ya ta-ka bank ba-ti ni-ka-lin",
        "तैन=तुमने | गौं बटि भिज्या टका=गांव से भेजे गए पैसे | बैंक बटि निकालिन=बैंक से निकाले",
        []
    ),
    (
        "क्या बुबा ने तुम्हें शहर जाने की अनुमति दी?",
        "बुबान तुमु तैं सहर जाणा की आज्ञा दीनी?",
        "bubān tumu taiṃ sahar jāṇā kī ājñā dīnī?",
        "bu-ban tu-mu tain sa-har ja-na ki aj-nya di-ni",
        "बुबान=पिता जी ने | तुमु तैं=तुम्हें | सहर जाणा की=शहर जाने की | आज्ञा दीनी=अनुमति दी",
        []
    ),
    (
        "क्या ब्वै ने तुम्हारे साथ घर की रोटियां बांधीं?",
        "ब्वैन त्यारा दगड़ि घौर की रोटियां बाँधिन?",
        "bwain tyārā dagaṛi ghaur kī roṭiyā~ bā~dhin?",
        "bwain tya-ra dag-di ghaur ki ro-ti-yan ban-dhin",
        "ब्वैन=माँ ने | त्यारा दगड़ि=तुम्हारे साथ | घौर की रोटियां=घर की रोटियां | बाँधिन=बांधीं",
        []
    ),
    (
        "क्या तुमने शहर के बाजार से नया मोबाइल फोन खरीदा?",
        "तैन सहर का बजार बटि नौळो फोन बिसायो?",
        "tain sahar kā bajār baṭi nauḷo phon bisāyo?",
        "tain sa-har ka ba-jar ba-ti nau-lo phone bi-sa-yo",
        "तैन=तुमने | सहर का बजार बटि=शहर के बाजार से | नौळो फोन=नया फोन | बिसायो=खरीदा",
        []
    ),
    (
        "क्या दाजु ने शहर में अपनी मोटरसाइकिल ठीक कराई?",
        "दाजुन सहर मा अपणी मोटरसाइकिल ठीक करै?",
        "dājun sahar mā apaṇī moṭarasāikil ṭhīk karai?",
        "da-jun sa-har ma ap-ni mo-tor-cy-cle thik ka-rai",
        "दाजुन=बड़े भाई ने | सहर मा=शहर में | अपणी मोटरसाइकिल=अपनी मोटरसाइकिल | ठीक करै=ठीक कराई",
        []
    ),
    (
        "क्या दिदी ने शहर के अस्पताल में दवाई ली?",
        "दिदीन सहर का अस्पताल मा दवाई ल्ही?",
        "didīn sahar kā aspatāl mā davāī lhī?",
        "di-din sa-har ka as-pa-tal ma da-va-i lhi",
        "दिदीन=दीदी ने | सहर का अस्पताल मा=शहर के अस्पताल में | दवाई ल्ही=दवाई ली",
        []
    ),
    (
        "क्या तुम कल शाम मेरे साथ बाजार चलोगे?",
        "तू भोल ब्याळ म्यारा दगड़ि बजार चल्ला?",
        "tū bhol byāḷ myārā dagaṛi bajār challā?",
        "tu bhol byal mya-ra dag-di ba-jar chal-la",
        "तू=तुम | भोल ब्याळ=कल शाम | म्यारा दगड़ि=मेरे साथ | बजार चल्ला=बाजार चलोगे",
        []
    ),
    (
        "क्या नौजवान लड़का सेना की भर्ती के लिए दौड़ा?",
        "नौजवान नौनु सेना की भरती खातिर भागो?",
        "naujavān naunu senā kī bharatī khātir bhāgo?",
        "nau-ja-wan nau-nu se-na ki bhar-ti kha-tir bha-go",
        "नौजवान नौनु=नौजवान लड़का | सेना की भरती खातिर=सेना की भर्ती के लिए | भागो=दौड़ा",
        []
    ),
    (
        "क्या छात्रा ने पुस्तकालय में बैठकर पूरी किताब पढ़ी?",
        "छात्रा न लाइब्रेरी मा बैठिकै पूरी किताब पढ़ी?",
        "chātrā na lāibrerī mā baiṭhikai pūrī kitāb paṛhī?",
        "chat-ra na lib-ra-ry ma bai-thi-kai pu-ri ki-tab padh-i",
        "छात्रा न=छात्रा ने | लाइब्रेरी मा बैठिकै=पुस्तकालय में बैठकर | पूरी किताब पढ़ी=पूरी किताब पढ़ी",
        []
    ),
    (
        "क्या भुली ने शहर के नए स्कूल में दाखिला लिया?",
        "भुलीन सहर का नौळा स्कूल मा दाखिला ल्ही?",
        "bhulīn sahar kā nauḷā skūl mā dākhilā lhī?",
        "bhu-lin sa-har ka nau-la school ma da-khi-la lhi",
        "भुलीन=छोटी बहन ने | सहर का नौळा स्कूल मा=शहर के नए स्कूल में | दाखिला ल्ही=दाखिला लिया",
        []
    ),
    (
        "क्या भैणि ने गांव के परिजनों के लिए पत्र लिखा?",
        "भैणीन गौं का मनखियों खातिर चिट्ठी लिखी?",
        "bhaiṇīn gauṃ kā manakhiyoṃ khātir chiṭṭhī likhī?",
        "bhai-nin gaun ka man-khi-yon kha-tir chit-thi li-khi",
        "भैणीन=बहन ने | गौं का मनखियों खातिर=गांव के परिजनों के लिए | चिट्ठी लिखी=पत्र लिखा",
        []
    ),
    (
        "क्या दादी ने कपड़े के थैले में काला भट्ट बांधा?",
        "दादीन झोला मा काळो भट्ट बाँध्यो?",
        "dādīn jholā mā kāḷo bhaṭṭ bā~dhyo?",
        "da-din jho-la ma ka-lo bhatt ban-dhyo",
        "दादीन=दादी ने | झोला मा=झोले में | काळो भट्ट=काला भट्ट | बाँध्यो=बांधा",
        []
    ),
    (
        "क्या काकी ने शहर वालों के लिए चौंलाई की रोटी बनाई?",
        "काकीन सहर वाळौं खातिर चौंलाई की रोटी बणै?",
        "kākīn sahar vāḷauṃ khātir chauṃlāī kī roṭī baṇai?",
        "ka-kin sa-har va-laun kha-tir chaun-la-i ki ro-ti ba-nai",
        "काकीन=चाची ने | सहर वाळौं खातिर=शहर वालों के लिए | चौंलाई की रोटी=चौंलाई की रोटी | बणै=बनाई",
        []
    ),
    (
        "क्या हरिद्वार से आने वाली बस समय पर पहुँची?",
        "हरिद्वार बटि औणी बस टैम पर पहुँची?",
        "haridvār baṭi auṇī bas ṭaim par pau~chhī?",
        "ha-rid-war ba-ti au-ni bas time par paun-chhi",
        "हरिद्वार बटि=हरिद्वार से | औणी बस=आने वाली बस | टैम पर=समय पर | पहुँची=पहुँची",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या बिष्ट जी ने शहर के कारखाने में काम पाया?",
        "बिष्ट जी न सहर का कारखाना मा काम पायो?",
        "biṣṭ jī na sahar kā kārakhānā mā kām pāyo?",
        "bisht ji na sa-har ka kar-kha-na ma kam pa-yo",
        "बिष्ट=बिष्ट | जी=जी | न=ने | सहर का कारखाना मा=शहर के कारखाने में | काम पायो=काम पाया",
        [{"surface": "बिष्ट", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या तुम पैदल चलकर बड़े शहर की सड़क तक पहुँचोगे?",
        "तू हिंडिकै बड़ा सहर की सड़क तक पहुँचला?",
        "tū hiṃḍikai baṛā sahar kī saṛak tak pau~chhalā?",
        "tu hin-di-kai ba-da sa-har ki sa-dak tak paun-chha-la",
        "तू=तुम | हिंडिकै=पैदल चलकर | बड़ा सहर की सड़क तक=बड़े शहर की सड़क तक | पहुँचला=पहुँचोगे",
        []
    ),
    (
        "क्या तुमने परीक्षा पास करने के लिए रात दिन पढ़ाई की?",
        "तैन परीक्षा पास करणा खातिर रात दिन पढ़ाई करी?",
        "tain parīkṣā pās karaṇā khātir rāt din paṛhāī karī?",
        "tain pa-rik-sha pas kar-na kha-tir rat din padh-a-i ka-ri",
        "तैन=तुमने | परीक्षा पास करणा खातिर=परीक्षा पास करने के लिए | रात दिन=रात दिन | पढ़ाई करी=पढ़ाई की",
        []
    ),
    (
        "क्या छोटा बालक मैदान में लाल गेंद के पीछे भागा?",
        "नौनु मैदान मा लाल गेंद का पछाड़ी भागो?",
        "naunu maidān mā lāl geṃd kā pachhāṛī bhāgo?",
        "nau-nu mai-dan ma lal gend ka pa-chha-di bha-go",
        "नौनु=बालक | मैदान मा=मैदान में | लाल गेंद का पछाड़ी=लाल गेंद के पीछे | भागो=भागा",
        []
    ),
    (
        "क्या भुली ने शहर के बैंक में नया खाता खोला?",
        "भुलीन सहर का बैंक मा नौळो खातो खोल्यो?",
        "bhulīn sahar kā baiṃk mā nauḷo khāto kholyo?",
        "bhu-lin sa-har ka bank ma nau-lo kha-to khol-yo",
        "भुलीन=छोटी बहन ने | सहर का बैंक मा=शहर के बैंक में | नौळो खातो खोल्यो=नया खाता खोला",
        []
    ),
    (
        "क्या भैणि ने भाई को राखी डाक के जरिए भेजी?",
        "भैणीन भै तैं राखी डाक का जरिया भेजी?",
        "bhaiṇīn bhai taiṃ rākhī ḍāk kā jariyā bhejī?",
        "bhai-nin bhai tain ra-khi dak ka ja-ri-ya bhe-ji",
        "भैणीन=बहन ने | भै तैं=भाई को | राखी=राखी | डाक का जरिया=डाक के जरिए | भेजी=भेजी",
        []
    ),
    (
        "क्या तुमने आज दोपहर स्वादिष्ट भट्ट का भात खाया?",
        "तैन आज दुपारी स्वादिष्ठ भट्ट कु भात खायो?",
        "tain āj dupārī svādiṣṭh bhaṭṭ ku bhāt khāyo?",
        "tain aj du-pa-ri swa-dishth bhatt ku bhat kha-yo",
        "तैन=तुमने | आज दुपारी=आज दोपहर | स्वादिष्ठ भट्ट कु भात=स्वादिष्ट भट्ट का भात | खायो=खाया",
        []
    ),
    (
        "क्या ब्वै ने खेत से ताजी चौंलाई का साग तोड़ा?",
        "ब्वैन सारि बटि ताजी चौंलाई कु साग तोड़ि?",
        "bwain sāri baṭi tājī chauṃlāī ku sāg toṛi?",
        "bwain sa-ri ba-ti ta-ji chaun-la-i ku sag to-di",
        "ब्वैन=माँ ने | सारि बटि=खेत से | ताजी चौंलाई कु साग=ताजी चौंलाई का साग | तोड़ि=तोड़ा",
        []
    ),
    (
        "क्या हरिद्वार के रेलवे स्टेशन पर बहुत भारी भीड़ थी?",
        "हरिद्वार का रेलवे स्टेशन पर भारी भीड़ छी?",
        "haridvār kā relave sṭeshan par bhārī bhīṛ chhī?",
        "ha-rid-war ka rel-way ste-shan par bha-ri bhid chhi",
        "हरिद्वार का=हरिद्वार के | रेलवे स्टेशन पर=रेलवे स्टेशन पर | भारी भीड़ छी=भारी भीड़ थी",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या बिष्ट जी के बड़े लड़के को अच्छी नौकरी मिली?",
        "बिष्ट जी का नौना तैं बढ़िया नौकरी मिली?",
        "biṣṭ jī kā naunā taiṃ baṛhiyā naukarī milī?",
        "bisht ji ka nau-na tain badh-i-ya nau-kri mi-li",
        "बिष्ट=बिष्ट | जी=जी | का नौना तैं=के लड़के को | बढ़िया नौकरी=अच्छी नौकरी | मिली=मिली",
        [{"surface": "बिष्ट", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या तुम सुबह की मीठी धूप में टहलने चलोगे?",
        "तू सबेर की घाम मा घुमणा चल्ला?",
        "tū saber kī ghām mā ghumaṇā challā?",
        "tu sa-ber ki gham ma ghum-na chal-la",
        "तू=तुम | सबेर की घाम मा=सुबह की धूप में | घुमणा चल्ला=टहलने चलोगे",
        []
    ),
    (
        "क्या छात्र ने कक्षा में बैठकर भूगोल का पाठ पढ़ा?",
        "छात्र न क्लास मा बैठिकै भूगोल कु पाठ पढ़ी?",
        "chātra na klās mā baiṭhikai bhūgol ku pāṭh paṛhī?",
        "chat-ra na class ma bai-thi-kai bhu-gol ku path padh-i",
        "छात्र न=छात्र ने | क्लास मा बैठिकै=कक्षा में बैठकर | भूगोल कु पाठ=भूगोल का पाठ | पढ़ी=पढ़ा",
        []
    ),
    (
        "क्या शिकारी कुत्ता अजनबी को देखकर तेजी से भागा?",
        "कुकुर परदेसी तैं देखिकै तेजी से भागो?",
        "kukur paradesī taiṃ dekhikai tejī se bhāgo?",
        "ku-kur par-de-si tain dekh-i-kai te-ji se bha-go",
        "कुकुर=कुत्ता | परदेसी तैं देखिकै=अजनबी को देखकर | तेजी से भागो=तेजी से भागा",
        []
    ),
    (
        "क्या भुली ने शहर की दुकान से नई पुस्तकें खरीदीं?",
        "भुलीन सहर की दुकान बटि नौळी किताबें बिसातीं?",
        "bhulīn sahar kī dukān baṭi nauḷī kitābeṃ bisātīṃ?",
        "bhu-lin sa-har ki du-kan ba-ti nau-li ki-ta-ben bi-sa-tin",
        "भुलीन=छोटी बहन ने | सहर की दुकान बटि=शहर की दुकान से | नौळी किताबें=नई पुस्तकें | बिसातीं=खरीदीं",
        []
    ),
    (
        "क्या भैणि ने बीमार भाई के लिए फल और दवाई भेजी?",
        "भैणीन बिमार भै खातिर फल अर दवाई भेजी?",
        "bhaiṇīn bimār bhai khātir phal ar davāī bhejī?",
        "bhai-nin bi-mar bhai kha-tir phal ar da-va-i bhe-ji",
        "भैणीन=बहन ने | बिमार भै खातिर=बीमार भाई के लिए | फल अर दवाई भेजी=फल और दवाई भेजी",
        []
    ),
    (
        "क्या तुमने रसोई में आज स्वादिष्ट भट्ट का डुबका पकाया?",
        "तैन रसोई मा स्वादिष्ठ भट्ट कु डुबकु पकै?",
        "tain rasoī mā svādiṣṭh bhaṭṭ ku ḍubaku pakai?",
        "tain ra-so-i ma swa-dishth bhatt ku dub-ku pa-kai",
        "तैन=तुमने | रसोई मा=रसोई में | स्वादिष्ठ भट्ट कु डुबकु=स्वादिष्ट भट्ट का डुबका | पकै=पकाया",
        []
    ),
    (
        "क्या किसान ने शहर की मंडी में चौंलाई की फसल बेची?",
        "किसान न सहर की मंडी मा चौंलाई की फसल बेची?",
        "kisān na sahar kī maṃḍī mā chauṃlāī kī phasal bechī?",
        "ki-san na sa-har ki man-di ma chaun-la-i ki fa-sal be-chi",
        "किसान न=किसान ने | सहर की मंडी मा=शहर की मंडी में | चौंलाई की फसल=चौंलाई की फसल | बेची=बेची",
        []
    ),
    (
        "क्या तुमने हरिद्वार के बड़े पुल पर पावन गंगा देखी?",
        "तैन हरिद्वार का पुळ पर गंगा दिखी?",
        "tain haridvār kā puḷ par gaṃgā dikhī?",
        "tain ha-rid-war ka pul par gan-ga di-khi",
        "तैन=तुमने | हरिद्वार का पुळ पर=हरिद्वार के बड़े पुल पर | गंगा दिखी=गंगा देखी",
        [{"surface": "हरिद्वार", "type": "place", "copied_verbatim": True}]
    ),
    (
        "क्या बिष्ट जी ने शहर में अपने परिवार के लिए मकान बनाया?",
        "बिष्ट जी न सहर मा अपणा परिवार खातिर मकान बणै?",
        "biṣṭ jī na sahar mā apaṇā parivār khātir makān baṇai?",
        "bisht ji na sa-har ma ap-na pa-ri-war kha-tir ma-kan ba-nai",
        "बिष्ट=बिष्ट | जी=जी | न=ने | सहर मा=शहर में | अपणा परिवार खातिर=अपने परिवार के लिए | मकान बणै=मकान बनाया",
        [{"surface": "बिष्ट", "type": "person", "copied_verbatim": True}]
    ),
    (
        "क्या मजदूर भारी बोरी उठाकर पक्की सड़क पर चला?",
        "मजदूर भारी बोरी उठैकै सड़क पर चलो?",
        "majadūr bhārī borī uṭhaikai saṛak par chalo?",
        "maj-dur bha-ri bo-ri u-thai-kai sa-dak par cha-lo",
        "मजदूर=मजदूर | भारी बोरी उठैकै=भारी बोरी उठाकर | सड़क पर चलो=सड़क पर चला",
        []
    ),
    (
        "क्या तुमने शाम के समय आज का समाचार पत्र पूरा पढ़ा?",
        "तैन ब्याळ का बखत आज कु अखबार पूरो पढ़ी?",
        "tain byāḷ kā bakhat āj ku akhabār pūro paṛhī?",
        "tain byal ka ba-khat aj ku akh-bar pu-ro padh-i",
        "तैन=तुमने | ब्याळ का बखत=शाम के समय | आज कु अखबार=आज का समाचार पत्र | पूरो पढ़ी=पूरा पढ़ा",
        []
    ),
    (
        "क्या हिरन शिकारी कुत्ते को देखकर घने जंगल की ओर भागा?",
        "हिरन शिकारी कुकुर तैं देखिकै जंगल की तरफ भागो?",
        "hiran shikārī kukur taiṃ dekhikai jaṃgal kī taraph bhāgo?",
        "hi-ran shi-ka-ri ku-kur tain dekh-i-kai jan-gal ki ta-raf bha-go",
        "हिरन=हिरन | शिकारी कुकुर तैं देखिकै=शिकारी कुत्ते को देखकर | जंगल की तरफ भागो=जंगल की ओर भागा",
        []
    )
]

def main():
    records = []
    seq = 1

    for hi, gbm, rom, pron, gloss, ents in DATA_C1:
        rec = {
            "id": f"V3-B18-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["copula_present", "question_words_mapping"],
            "domain": "festivals_religion",
            "register": "question",
            "honorific_tier": "aap" if "आप" in hi or "जी" in hi else ("tu" if "तू" in gbm or "तैन" in gbm else "none"),
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "short_3_6",
            "difficulty": "easy",
            "source_rule": "question_words_mapping",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-YES-NO-QUESTION-01",
            "batch_id": "B-18",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    for hi, gbm, rom, pron, gloss, ents in DATA_C2:
        rec = {
            "id": f"V3-B18-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["copula_present", "question_words_mapping"],
            "domain": "migration_city",
            "register": "casual_peer",
            "honorific_tier": "aap" if "आप" in hi or "जी" in hi else ("tu" if "तू" in gbm or "तैन" in gbm else "none"),
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "medium",
            "source_rule": "question_words_mapping",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-YES-NO-QUESTION-02",
            "batch_id": "B-18",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    out_path = Path("data/staging/v3_candidates/B-18.raw.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(records)} records to {out_path}")

if __name__ == "__main__":
    main()
