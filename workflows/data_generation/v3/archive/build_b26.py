#!/usr/bin/env python3
"""
Generator script for Batch B-26.
Total: 155 pairs.
Cells:
- C-ADJECTIVE-CONCORD-02: 75 pairs (emergency, exclamation, medium_7_14)
  note: -उ/-इ/-आ with head noun.
- C-PRONOUN-PARADIGM-DRILL-01: 80 pairs (daily_conversation, casual_peer, short_3_6)
  note: All 10 MORPH-PRON-* paradigms incl. reflexive अपणु and relative जो/जु.
"""
import json
from pathlib import Path

# 75 pairs for C-ADJECTIVE-CONCORD-02
# domain: emergency, register: exclamation, length: medium_7_14
# construction: adjective_concord (-उ / -इ / -आ with head noun)
DATA_C1 = [
    # 25 Masc Singular (-उ / -ओ)
    (
        "अरे, सड़क पर बड़ा भारी पत्थर अचानक गिर पड़ा!",
        "अरे, सड़कि पर ठुलु भारी ढुंगो अचानक पड़ि गे!",
        "are, saṛki par ṭhulu bhārī ḍhuṃgo achānak paṛi ge!",
        "a-re sad-ki par thu-lu bha-ri dhun-go a-cha-nak pa-di ge",
        "अरे=अरे | सड़कि पर=सड़क पर | ठुलु=बड़ा | भारी=भारी | ढुंगो=पत्थर | अचानक=अचानक | पड़ि गे=गिर पड़ा",
        []
    ),
    (
        "सावधान, जंगल में छोटा लड़का अकेला भटक गया!",
        "सावधान, जंगल मा नानु नौनु एक्लो भटकि गे!",
        "sāvadhān, jaṃgal mā nānu naunu eklo bhaṭaki ge!",
        "sav-dhan jan-gal ma na-nu nau-nu ek-lo bhat-ki ge",
        "सावधान=सावधान | जंगल मा=जंगल में | नानु नौनु=छोटा लड़का | एक्लो=अकेला | भटकि गे=भटक गया",
        []
    ),
    (
        "अरे, चूल्हे पर गरम पानी तेजी से खौल उठा!",
        "अरे, चुला पर तातु पाणी तेजी से ख्वळि गे!",
        "are, chulā par tātu pāṇī tejī se khwaḷi ge!",
        "a-re chu-la par ta-tu pa-ni te-ji se khwa-li ge",
        "अरे=अरे | चुला पर=चूल्हे पर | तातु=गरम | पाणी=पानी | तेजी से=तेजी से | ख्वळि गे=खौल उठा",
        []
    ),
    (
        "बचाओ, बर्फीली हवा से ठंडा कमरा बहुत कांप उठा!",
        "बचावा, ठंडी हवा से ठंडु कमरो भौत कांपि गे!",
        "bacāvā, ṭhaṃḍī havā se ṭhaṃḍu kamaro bhaut kāṃpi ge!",
        "ba-cha-wa than-di ha-wa se than-du kam-ro bhaut kam-pi ge",
        "बचावा=बचाओ | ठंडी हवा से=बर्फीली हवा से | ठंडु कमरो=ठंडा कमरा | भौत=बहुत | कांपि गे=कांप उठा",
        []
    ),
    (
        "होशियार, ढलान पर सूखा पेड़ कभी भी गिर सकता!",
        "होशियार, भिर पर सुख्यु रुख कभि भी ढै सकदु!",
        "hoshiyār, bhir par sukhyu rukh kabhi bhī ḍhai sakadu!",
        "ho-shi-yar bhir par sukh-yu rukh ka-bhi bhi dhai sak-du",
        "होशियार=होशियार | भिर पर=ढलान पर | सुख्यु रुख=सूखा पेड़ | कभि भी=कभी भी | ढै सकदु=गिर सकता",
        []
    ),
    (
        "अरे, तेज आंधी से नया पुल कमजोर होकर टूट पड़ा!",
        "अरे, तेज आंधी से नयु पुळ कमजोड़ ह्वैक टुटि गे!",
        "are, tej āṃdhī se nayu puḷ kamajoṛ hvaik ṭuṭi ge!",
        "a-re tej an-dhi se na-yu pul kam-jor hwaik tu-ti ge",
        "अरे=अरे | तेज आंधी से=तेज आंधी से | नयु पुळ=नया पुल | कमजोड़ ह्वैक=कमजोर होकर | टुटि गे=टूट पड़ा",
        []
    ),
    (
        "सावधान, गंगोत्री मार्ग पर बड़ा पत्थर अचानक नीचे गिरा!",
        "सावधान, गंगोत्री बाटा पर ठुलु ढुंगो अचानक तळे पड़ि!",
        "sāvadhān, gaṃgotrī bāṭā par ṭhulu ḍhuṃgo achānak taḷe paṛi!",
        "sav-dhan gan-got-ri ba-ta par thu-lu dhun-go a-cha-nak ta-le pa-di",
        "सावधान=सावधान | गंगोत्री बाटा पर=गंगोत्री मार्ग पर | ठुलु ढुंगो=बड़ा पत्थर | अचानक=अचानक | तळे पड़ि=नीचे गिरा",
        [{"surface": "गंगोत्री", "type": "place", "copied_verbatim": True}]
    ),
    (
        "होशियार, कंडवाल जी का पुराना मकान बारिश में ढह गया!",
        "होशियार, कंडवाल जी कु पुरोणु मकान बरखा मा ढै गे!",
        "hoshiyār, kaṃḍavāl jī ku puroṇu makān barakhā mā ḍhai ge!",
        "ho-shi-yar kand-wal ji ku pu-ro-nu ma-kan bar-kha ma dhai ge",
        "होशियार=होशियार | कंडवाल जी कु=कंडवाल जी का | पुरोणु मकान=पुराना मकान | बरखा मा=बारिश में | ढै गे=ढह गया",
        [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जल्दी, छोटा लड़का अस्पताल की तरफ तुरंत दौड़ पड़ा!",
        "जल्दी, नानु नौनु अस्पताल का तरफ तुरंत भागी गे!",
        "jaldī, nānu naunu aspātāl kā taraph turaṃt bhāgī ge!",
        "jal-di na-nu nau-nu as-pa-tal ka ta-raph tu-rant bha-gi ge",
        "जल्दी=जल्दी | नानु नौनु=छोटा लड़का | अस्पताल का तरफ=अस्पताल की तरफ | तुरंत=तुरंत | भागी गे=दौड़ पड़ा",
        []
    ),
    (
        "अरे, नदी किनारे गहरा गड्ढा बाढ़ के पानी से भर गया!",
        "अरे, नदी कनि गहिरु खाळ बाढ़ का पाणी से भरी गे!",
        "are, nadī kani gahiru khāḷ bāṛh kā pāṇī se bharī ge!",
        "a-re na-di ka-ni ga-hi-ru khal barh ka pa-ni se bha-ri ge",
        "अरे=अरे | नदी कनि=नदी किनारे | गहिरु खाळ=गहरा गड्ढा | बाढ़ का पाणी से=बाढ़ के पानी से | भरी गे=भर गया",
        []
    ),
    (
        "दैबा, पहाड़ी रास्ते पर सीधा खंभा हवा से झुक गया!",
        "दैबा, डांडा बाटा पर सीधु खम्बो हवा से झुक्यो!",
        "daibā, ḍāṃḍā bāṭā par sīdhu khambo havā se jhukyo!",
        "dai-ba dan-da ba-ta par si-dhu kham-bo ha-wa se jhu-kyo",
        "दैबा=हे दैव | डांडा बाटा पर=पहाड़ी रास्ते पर | सीधु खम्बो=सीधा खंभा | हवा से=हवा से | झुक्यो=झुक गया",
        []
    ),
    (
        "भागो, जंगल की तरफ काला भालू अचानक आ धमका!",
        "भागो, जंगल का तरफ कालु भालू अचानक ऐ गे!",
        "bhāgo, jaṃgal kā taraph kālu bhālū achānak ai ge!",
        "bha-go jan-gal ka ta-raph ka-lu bha-lu a-cha-nak ai ge",
        "भागो=भागो | जंगल का तरफ=जंगल की तरफ | कालु भालू=काला भालू | अचानक=अचानक | ऐ गे=आ धमका",
        []
    ),
    (
        "सावधान, बिजली का गीला तार जमीन पर गिर पड़ा!",
        "सावधान, बिजली कु गीळु तार भुंइ पर पड़ि गे!",
        "sāvadhān, bijalī ku gīḷu tār bhuṃi par paṛi ge!",
        "sav-dhan bij-li ku gi-lu tar bhuin par pa-di ge",
        "सावधान=सावधान | बिजली कु=बिजली का | गीळु तार=गीला तार | भुंइ पर=जमीन पर | पड़ि गे=गिर पड़ा",
        []
    ),
    (
        "अरे, रसोई के अंदर तीखा धुआँ चारों तरफ फैल गया!",
        "अरे, रसोइ का भीतर तीखु धुँवा चारु तरफ फैली गे!",
        "are, rasoi kā bhītar tīkhu dhu~vā chāru taraph phailī ge!",
        "a-re ra-soi ka bhi-tar ti-khu dhun-wa cha-ru ta-raph phai-li ge",
        "अरे=अरे | रसोइ का भीतर=रसोई के अंदर | तीखु धुँवा=तीखा धुआँ | चारु तरफ=चारों तरफ | फैली गे=फैल गया",
        []
    ),
    (
        "रुको, कच्चा रास्ता बारिश के कारण बिल्कुल बंद हो गया!",
        "रुका, कच्चु बाटो बरखा का कारण बिल्कुल बंद ह्वे गे!",
        "rukā, kaccu bāṭo barakhā kā kāraṇ bilkul baṃd hve ge!",
        "ru-ka kach-chu ba-to bar-kha ka ka-ran bil-kul band hwe ge",
        "रुका=रुको | कच्चु बाटो=कच्चा रास्ता | बरखा का कारण=बारिश के कारण | बिल्कुल बंद ह्वे गे=बिल्कुल बंद हो गया",
        []
    ),
    (
        "होशियार, ऊपर से मोटा लट्ठा लुढ़क कर नीचे आ रहा!",
        "होशियार, मथैं बटि म्वटु बल्लो गुड़िक तळे औणु च!",
        "hoshiyār, mathaiṃ baṭi mvaṭu ballo guṛik taḷe auṇu ch!",
        "ho-shi-yar ma-thain ba-ti mwa-tu bal-lo gu-dik ta-le au-nu ch",
        "होशियार=होशियार | मथैं बटि=ऊपर से | म्वटु बल्लो=मोटा लट्ठा | गुड़िक=लुढ़क कर | तळे औणु च=नीचे आ रहा है",
        []
    ),
    (
        "बचाओ, हमारा सफेद बैल पहाड़ी की खाई में फिसल गया!",
        "बचावा, हमारु गोरु बळद भिर कि खाळ मा फिसलि गे!",
        "bacāvā, hamāru goru baḷad bhir ki khāḷ mā phisali ge!",
        "ba-cha-wa ha-ma-ru go-ru ba-lad bhir ki khal ma phi-sa-li ge",
        "बचावा=बचाओ | हमारु गोरु बळद=हमारा सफेद बैल | भिर कि खाळ मा=खाई में | फिसलि गे=फिसल गया",
        []
    ),
    (
        "अरे, यह टेढ़ा खंभा कभी भी सड़क पर गिर पड़ेगा!",
        "अरे, यो टेढ़ु खम्बो कभि भी सड़कि पर ढै जालो!",
        "are, yo ṭeṛhu khambo kabhi bhī saṛki par ḍhai jālo!",
        "a-re yo te-dhu kham-bo ka-bhi bhi sad-ki par dhai ja-lo",
        "अरे=अरे | यो टेढ़ु खम्बो=यह टेढ़ा खंभा | कभि भी=कभी भी | सड़कि पर=सड़क पर | ढै जालो=गिर पड़ेगा",
        []
    ),
    (
        "सावधान, गाँव का लाल झंडा आंधी के झोंके से फटा!",
        "सावधान, गौं कु रतु निसान आंधी का झोका से पाटि!",
        "sāvadhān, gauṃ ku ratu nisān āṃdhī kā jhokā se pāṭi!",
        "sav-dhan gaun ku ra-tu ni-san an-dhi ka jho-ka se pa-ti",
        "सावधान=सावधान | गौं कु=गाँव का | रतु निसान=लाल झंडा | आंधी का झोका से=आंधी के झोंके से | पाटि=फट गया",
        []
    ),
    (
        "दैबा, गोशाला के भीतर पीला साँप दीवार पर चढ़ आया!",
        "दैबा, गौठ का भीतर पीळु साम्प भिट पर चड़ि ऐ!",
        "daibā, gauṭh kā bhītar pīḷu sāmp bhiṭ par chaṛi ai!",
        "dai-ba gauth ka bhi-tar pi-lu samp bhit par cha-di ai",
        "दैबा=हे दैव | गौठ का भीतर=गोशाला के भीतर | पीळु साम्प=पीला साँप | भिट पर=दीवार पर | चड़ि ऐ=चढ़ आया",
        []
    ),
    (
        "होशियार, अंधेरा जंगल बहुत खतरनाक और डरावना लग रहा!",
        "होशियार, अन्ध्यारु जंगल भौत खतरनाक अर डरौणु लगदु च!",
        "hoshiyār, andhyāru jaṃgal bhaut khataranāk ar ḍarauṇu lagadu ch!",
        "ho-shi-yar an-dhya-ru jan-gal bhaut kha-tar-nak ar da-rau-nu lag-du ch",
        "होशियार=होशियार | अन्ध्यारु जंगल=अंधेरा जंगल | भौत खतरनाक=बहुत खतरनाक | अर डरौणु=और डरावना | लगदु च=लग रहा है",
        []
    ),
    (
        "अरे, यह आलसी कुत्ता चोर को देखकर भी नहीं भौंका!",
        "अरे, यो आलसु कुकुर चोर तैं देखिक भी नि भौंक्यो!",
        "are, yo ālasu kukur chor taiṃ dekhik bhī ni bhauṃkyo!",
        "a-re yo a-la-su ku-kur chor tain de-khik bhi ni bhaun-kyo",
        "अरे=अरे | यो आलसु कुकुर=यह आलसी कुत्ता | चोर तैं देखिक=चोर को देखकर | भी नि भौंक्यो=भी नहीं भौंका",
        []
    ),
    (
        "जल्दी, लंबा बांस लाकर बिजली का टूटा तार हटाओ!",
        "जल्दी, लम्बु बांश ल्याइक बिजली कु टुट्यु तार हटौ!",
        "jaldī, lambu bāṃsh lyāik bijalī ku ṭuṭyu tār haṭau!",
        "jal-di lam-bu bans lyaik bij-li ku tut-yu tar ha-tau",
        "जल्दी=जल्दी | लम्बु बांश ल्याइक=लंबा बांस लाकर | बिजली कु टुट्यु तार=टूटा तार | हटौ=हटाओ",
        []
    ),
    (
        "सावधान, तेज बहाव वाला नाला पार करना बहुत मुश्किल!",
        "सावधान, तेजु गाड़ पार करण भौत खरु काम च!",
        "sāvadhān, teju gāṛ pār karaṇ bhaut kharu kām ch!",
        "sav-dhan te-ju gad par ka-ran bhaut kha-ru kam ch",
        "सावधान=सावधान | तेजु गाड़=तेज बहाव वाला नाला | पार करण=पार करना | भौत खरु काम च=बहुत मुश्किल काम है",
        []
    ),
    (
        "अरे, अलकनंदा नदी में बड़ा पानी रातभर में बहुत बढ़ा!",
        "अरे, अलकनंदा नदी मा ठुलु पाणी रातभरि भौत बढ़ि गे!",
        "are, alakanandā nadī mā ṭhulu pāṇī rātabhari bhaut baṛhi ge!",
        "a-re al-ak-nan-da na-di ma thu-lu pa-ni rat-bha-ri bhaut badhi ge",
        "अरे=अरे | अलकनंदा नदी मा=अलकनंदा नदी में | ठुलु पाणी=बड़ा पानी | रातभरि=रातभर में | भौत बढ़ि गे=बहुत बढ़ा",
        [{"surface": "अलकनंदा", "type": "place", "copied_verbatim": True}]
    ),

    # 25 Fem Singular (-इ)
    (
        "अरे, तेज बारिश से छोटी नदी किनारों से बाहर निकली!",
        "अरे, तेज बरखा से नानि गाड़ किनारूं से बाहिर ऐ!",
        "are, tej barakhā se nāni gāṛ kinārūṃ se bāhir ai!",
        "a-re tej bar-kha se na-ni gad ki-na-run se ba-hir ai",
        "अरे=अरे | तेज बरखा से=तेज बारिश से | नानि गाड़=छोटी नदी | किनारूं से=किनारों से | बाहिर ऐ=बाहर निकली",
        []
    ),
    (
        "सावधान, जंगल के रास्ते पर छोटी लड़की अचानक गिर पड़ी!",
        "सावधान, जंगल का बाटा पर नानि नौनी अचानक पड़ि गे!",
        "sāvadhān, jaṃgal kā bāṭā par nāni naunī achānak paṛi ge!",
        "sav-dhan jan-gal ka ba-ta par na-ni nau-ni a-cha-nak pa-di ge",
        "सावधान=सावधान | जंगल का बाटा पर=जंगल के रास्ते पर | नानि नौनी=छोटी लड़की | अचानक पड़ि गे=अचानक गिर पड़ी",
        []
    ),
    (
        "अरे, भंडारी जी की बूढ़ी गाय गहरे गड्ढे में फंसी!",
        "अरे, भंडारी जी कि बुढ्ढि गौ गहिरा खाळ मा फंसी!",
        "are, bhaṃḍārī jī ki buḍḍhi gau gahirā khāḷ mā phaṃsī!",
        "a-re bhan-da-ri ji ki budh-dhi gau ga-hi-ra khal ma phan-si",
        "अरे=अरे | भंडारी जी कि=भंडारी जी की | बुढ्ढि गौ=बूढ़ी गाय | गहिरा खाळ मा=गहरे गड्ढे में | फंसी=फंस गई",
        [{"surface": "भंडारी", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बचाओ, गरम चाय की केतली छोटी बच्ची पर पलट गई!",
        "बचावा, ताति चाय कि केतली नानि नौनी पर उलटी!",
        "bacāvā, tāti chāy ki ketalī nāni naunī par ulaṭī!",
        "ba-cha-wa ta-ti chay ki ket-li na-ni nau-ni par ul-ti",
        "बचावा=बचाओ | ताति चाय कि केतली=गरम चाय की केतली | नानि नौनी पर=छोटी बच्ची पर | उलटी=पलट गई",
        []
    ),
    (
        "होशियार, रात में चलने वाली ठंडी हवा से ठंड बढ़ी!",
        "होशियार, रात मा चलणि वाळि ठंडि हवा से जाड़ बढ़ि!",
        "hoshiyār, rāt mā chalaṇi vāḷi ṭhaṃḍi havā se jāṛ baṛhi!",
        "ho-shi-yar rat ma chal-ni wa-li than-di ha-wa se jad ba-dhi",
        "होशियार=होशियार | रात मा=रात में | चलणि वाळि ठंडि हवा से=ठंडी हवा से | जाड़ बढ़ि=ठंड बढ़ी",
        []
    ),
    (
        "दैबा, पहाड़ी से भारी चट्टान सीधी सड़क पर गिरी!",
        "दैबा, डांडा बटि भारि भिर सीधि सड़कि पर पड़ि!",
        "daibā, ḍāṃḍā baṭi bhāri bhir sīdhi saṛki par paṛi!",
        "dai-ba dan-da ba-ti bha-ri bhir si-dhi sad-ki par pa-di",
        "दैबा=हे दैव | डांडा बटि=पहाड़ी से | भारि भिर=भारी चट्टान | सीधि सड़कि पर=सीधी सड़क पर | पड़ि=गिर पड़ी",
        []
    ),
    (
        "अरे, यह टेढ़ी डाली बिजली की तार पर लटक गई!",
        "अरे, या टेढ़ि डाळि बिजली कि तार पर लटकि गे!",
        "are, yā ṭeṛhi ḍāḷi bijalī ki tār par laṭaki ge!",
        "a-re ya te-dhi da-li bij-li ki tar par la-tak ge",
        "अरे=अरे | या टेढ़ि डाळि=यह टेढ़ी डाली | बिजली कि तार पर=बिजली की तार पर | लटकि गे=लटक गई",
        []
    ),
    (
        "भागो, गोशाला के पास काली नागिन तेजी से रेंगती दिखी!",
        "भागो, गौठ का नजीक कालि नागिन तेजी से रेंगदि दिखि!",
        "bhāgo, gauṭh kā najīk kāli nāgin tejī se reṃgadi dikhi!",
        "bha-go gauth ka na-jik ka-li na-gin te-ji se reng-di di-khi",
        "भागो=भागो | गौठ का नजीक=गोशाला के पास | कालि नागिन=काली नागिन | तेजी से=तेजी से | रेंगदि दिखि=रेंगती दिखी",
        []
    ),
    (
        "सावधान, हमारी सफेद घोड़ी खाई की तरफ फिसल पड़ी!",
        "सावधान, हमारि गोरि घोड़ि खाळ का तरफ फिसलि गे!",
        "sāvadhān, hamāri gori ghoṛi khāḷ kā taraph phisali ge!",
        "sav-dhan ha-ma-ri go-ri gho-di khal ka ta-raph phi-sa-li ge",
        "सावधान=सावधान | हमारि गोरि घोड़ि=हमारी सफेद घोड़ी | खाळ का तरफ=खाई की तरफ | फिसलि गे=फिसल पड़ी",
        []
    ),
    (
        "होशियार, ढलान पर बनी पुरानी दीवार अचानक भरभराकर गिरी!",
        "होशियार, भिर पर बणि पुरोणि भिट अचानक भरभरै पड़ि!",
        "hoshiyār, bhir par baṇi puroṇi bhiṭ achānak bharabharai paṛi!",
        "ho-shi-yar bhir par ba-ni pu-ro-ni bhit a-cha-nak bhar-bha-rai pa-di",
        "होशियार=होशियार | भिर पर बणि=ढलान पर बनी | पुरोणि भिट=पुरानी दीवार | अचानक भरभरै पड़ि=भरभराकर गिरी",
        []
    ),
    (
        "अरे, नदी किनारे की गहरी खाई पानी से पूरी भरी!",
        "अरे, नदी कनि कि गहिरि खाळ पाणी से पुरि भरी!",
        "are, nadī kani ki gahiri khāḷ pāṇī se puri bharī!",
        "a-re na-di ka-ni ki ga-hi-ri khal pa-ni se pu-ri bha-ri",
        "अरे=अरे | नदी कनि कि=नदी किनारे की | गहिरि खाळ=गहरी खाई | पाणी से=पानी से | पुरि भरी=पूरी भरी",
        []
    ),
    (
        "बचाओ, कमजोर और सूखी लकड़ी भार पड़ने से टूट गई!",
        "बचावा, कमजोड़ अर सुखि काठ भार पड़ण से टुटि!",
        "bacāvā, kamajoṛ ar sukhi kāṭh bhār paṛaṇ se ṭuṭi!",
        "ba-cha-wa kam-jor ar su-khi kath bhar pad-an se tu-ti",
        "बचावा=बचाओ | कमजोड़ अर सुखि काठ=सूखी लकड़ी | भार पड़ण से=भार पड़ने से | टुटि=टूट गई",
        []
    ),
    (
        "दैबा, बारिश से भीगी मिट्टी सड़क पर धंसने लगी!",
        "दैबा, बरखा से भीजि माटि सड़कि पर धंसण बैठी!",
        "daibā, barakhā se bhīji māṭi saṛki par dhaṃsaṇ baiṭhī!",
        "dai-ba bar-kha se bhi-ji ma-ti sad-ki par dhan-san bai-thi",
        "दैबा=हे दैव | बरखा से=बारिश से | भीजि माटि=भीगी मिट्टी | सड़कि पर=सड़क पर | धंसण बैठी=धंसने लगी",
        []
    ),
    (
        "सावधान, यह कच्ची सड़क भारी गाड़ी के लिए सुरक्षित नहीं!",
        "सावधान, या कच्चि सड़कि भारि गाड़ी खातिर ठीक नि!",
        "sāvadhān, yā kacci saṛki bhāri gāṛī khātir ṭhīk ni!",
        "sav-dhan ya kach-chi sad-ki bha-ri ga-di kha-tir thik ni",
        "सावधान=सावधान | या कच्चि सड़कि=यह कच्ची सड़क | भारि गाड़ी खातिर=भारी गाड़ी के लिए | ठीक नि=ठीक नहीं",
        []
    ),
    (
        "होशियार, यह पतली रस्सी कभी भी बीच से टूट जाएगी!",
        "होशियार, या पातरि बांदि कभि भी बीच बटि टुटलि!",
        "hoshiyār, yā pātari bāṃdi kabhi bhī bīch baṭi ṭuṭali!",
        "ho-shi-yar ya pa-ta-ri ban-di ka-bhi bhi bich ba-ti tu-ta-li",
        "होशियार=होशियार | या पातरि बांदि=यह पतली रस्सी | कभि भी=कभी भी | बीच बटि=बीच से | टुटलि=टूट जाएगी",
        []
    ),
    (
        "अरे, यह मोटी शाखा तूफान में टूटकर छत पर गिरी!",
        "अरे, या म्वटि डाळि तुफान मा टुटिक छानो पर पड़ि!",
        "are, yā mvaṭi ḍāḷi tuphān mā ṭuṭik chāno par paṛi!",
        "a-re ya mwa-ti da-li tu-phan ma tu-tik cha-no par pa-di",
        "अरे=अरे | या म्वटि डाळि=यह मोटी शाखा | तुफान मा=तूफान में | टुटिक=टूटकर | छानो पर पड़ि=छत पर गिरी",
        []
    ),
    (
        "भागो, जंगल की तरफ लाल आग तेजी से फैलने लगी!",
        "भागो, जंगल का तरफ राति आग तेजी से फैलण बैठी!",
        "bhāgo, jaṃgal kā taraph rāti āg tejī se phailaṇ baiṭhī!",
        "bha-go jan-gal ka ta-raph ra-ti ag te-ji se phai-lan bai-thi",
        "भागो=भागो | जंगल का तरफ=जंगल की तरफ | राति आग=लाल आग | तेजी से=तेजी से | फैलण बैठी=फैलने लगी",
        []
    ),
    (
        "जल्दी, गाँव की बूढ़ी औरत फिसलकर रास्ते पर गिर गई!",
        "जल्दी, गौं कि बुढ्ढि महिला फिसलिक बाटा पर पड़ि गे!",
        "jaldī, gauṃ ki buḍḍhi mahilā phisalīk bāṭā par paṛi ge!",
        "jal-di gaun ki budh-dhi ma-hi-la phi-sa-lik ba-ta par pa-di ge",
        "जल्दी=जल्दी | गौं कि बुढ्ढि महिला=बूढ़ी महिला | फिसलिक=फिसलकर | बाटा पर पड़ि गे=रास्ते पर गिर गई",
        []
    ),
    (
        "रुको, अस्पताल की नई एम्बुलेंस संकरे रास्ते में फंस गई!",
        "रुका, अस्पताल कि नयि गाड़ी बांका बाटा मा फंसी!",
        "rukā, aspātāl ki nayi gāṛī bāṃkā bāṭā mā phaṃsī!",
        "ru-ka as-pa-tal ki na-yi ga-di ban-ka ba-ta ma phan-si",
        "रुका=रुको | अस्पताल कि नयि गाड़ी=अस्पताल की नई गाड़ी | बांका बाटा मा=संकरे रास्ते में | फंसी=फंस गई",
        []
    ),
    (
        "सावधान, यह चौड़ी नाली बारिश के पानी से उफन पड़ी!",
        "सावधान, या चौडि न्हाळि बरखा का पाणी से उफणि!",
        "sāvadhān, yā chauḍi nhāḷi barakhā kā pāṇī se uphaṇi!",
        "sav-dhan ya chau-di nha-li bar-kha ka pa-ni se u-pha-ni",
        "सावधान=सावधान | या चौडि न्हाळि=यह चौड़ी नाली | बरखा का पाणी से=बारिश के पानी से | उफणि=उफन पड़ी",
        []
    ),
    (
        "अरे, गाँव की चतुर लड़की ने खतरे की घंटी बजाई!",
        "अरे, गौं कि बाठि नौनी न खतरे कि घंटी बजै!",
        "are, gauṃ ki bāṭhi naunī na khatare ki ghaṃṭī bajai!",
        "a-re gaun ki ba-thi nau-ni na kha-tre ki ghan-ti ba-jai",
        "अरे=अरे | गौं कि बाठि नौनी=गाँव की चतुर लड़की | खतरे कि घंटी=खतरे की घंटी | बजै=बजाई",
        []
    ),
    (
        "होशियार, हमारी भोली बहन जंगल में लकड़ी काटने मत जाओ!",
        "होशियार, हमारि भोळि भुली जंगल मा काठ काटण जन जा!",
        "hoshiyār, hamāri bhoḷi bhulī jaṃgal mā kāṭh kāṭaṇ jan jā!",
        "ho-shi-yar ha-ma-ri bho-li bhu-li jan-gal ma kath ka-tan jan ja",
        "होशियार=होशियार | हमारि भोळि भुली=हमारी भोली बहन | जंगल मा=जंगल में | काठ काटण=लकड़ी काटने | जन जा=मत जा",
        []
    ),
    (
        "दैबा, खेत की पक्की मेड़ भारी बारिश में बह गई!",
        "दैबा, सारि कि पक्कि मैड़ भारि बरखा मा बह्गि!",
        "daibā, sāri ki pakki maiṛ bhāri barakhā mā bahgi!",
        "dai-ba sa-ri ki pak-ki maid bha-ri bar-kha ma bah-gi",
        "दैबा=हे दैव | सारि कि पक्कि मैड़=खेत की पक्की मेड़ | भारि बरखा मा=भारी बारिश में | बह्गि=बह गई",
        []
    ),
    (
        "बचाओ, हमारी छोटी गाय खाई के दलदल में धंस गई!",
        "बचावा, हमारि नानि गौ खाळ का दळदळ मा धंसी!",
        "bacāvā, hamāri nāni gau khāḷ kā daḷadaḷ mā dhaṃsī!",
        "ba-cha-wa ha-ma-ri na-ni gau khal ka dal-dal ma dhan-si",
        "बचावा=बचाओ | हमारि नानि गौ=हमारी छोटी गाय | खाळ का दळदळ मा=खाई के दलदल में | धंसी=धंस गई",
        []
    ),
    (
        "जल्दी, अस्पताल से आई नई दवा मरीज को तुरंत दो!",
        "जल्दी, अस्पताल बटि ऐ नयि दवा बिमार तैं द्या!",
        "jaldī, aspātāl baṭi ai nayi davā bimār taiṃ dyā!",
        "jal-di as-pa-tal ba-ti ai na-yi da-wa bi-mar tain dya",
        "जल्दी=जल्दी | अस्पताल बटि ऐ=अस्पताल से आई | नयि दवा=नई दवा | बिमार तैं द्या=मरीज को दो",
        []
    ),

    # 25 Masc Plural (-आ)
    (
        "अरे, ऊपर से बड़े पत्थर सड़क पर लगातार गिर रहे!",
        "अरे, मथैं बटि ठुला ढुंगा सड़कि पर लगातार पड़दा छन!",
        "are, mathaiṃ baṭi ṭhulā ḍhuṃgā saṛki par lagātār paṛadā chhan!",
        "a-re ma-thain ba-ti thu-la dhun-ga sad-ki par la-ga-tar pad-da chhan",
        "अरे=अरे | मथैं बटि=ऊपर से | ठुला ढुंगा=बड़े पत्थर | सड़कि पर=सड़क पर | लगातार पड़दा छन=लगातार गिर रहे हैं",
        []
    ),
    (
        "सावधान, गाँव के छोटे लड़के बाढ़ देखने नदी मत जाओ!",
        "सावधान, गौं का नाना नौना बाढ़ देखण नदी जन जा!",
        "sāvadhān, gauṃ kā nānā naunā bāṛh dekhaṇ nadī jan jā!",
        "sav-dhan gaun ka na-na nau-na barh de-khan na-di jan ja",
        "सावधान=सावधान | गौं का नाना नौना=गाँव के छोटे लड़के | बाढ़ देखण=बाढ़ देखने | नदी जन जा=नदी मत जाओ",
        []
    ),
    (
        "होशियार, हमारे पुराने खंभे भारी बर्फ से झुक पड़े!",
        "होशियार, हमार पुरोणा खम्बा भारि हिउँ से झुकि गिन!",
        "hoshiyār, hamār puroṇā khambā bhāri hiu~ se jhuki gin!",
        "ho-shi-yar ha-mar pu-ro-na kham-ba bha-ri hiun se jhu-ki gin",
        "होशियार=होशियार | हमार पुरोणा खम्बा=हमारे पुराने खंभे | भारि हिउँ से=भारी बर्फ से | झुकि गिन=झुक पड़े",
        []
    ),
    (
        "बचाओ, खेत में सूखे पेड़ हवा के झोंके से उखड़े!",
        "बचावा, सारि मा सुखा रुख हवा का झोका से उखड़िन!",
        "bacāvā, sāri mā sukhā rukh havā kā jhokā se ukhaṛin!",
        "ba-cha-wa sa-ri ma su-kha rukh ha-wa ka jho-ka se u-kha-din",
        "बचावा=बचाओ | सारि मा=खेत में | सुखा रुख=सूखे पेड़ | हवा का झोका से=हवा के झोंके से | उखड़िन=उखड़ गए",
        []
    ),
    (
        "दैबा, आग की लपटों से काले बादल आसमान में छाए!",
        "दैबा, आग कि लपटूं से काला बादळ आसमान मा छै गिन!",
        "daibā, āg ki lapaṭūṃ se kālā bādaḷ āsamān mā chhai gin!",
        "dai-ba ag ki lap-tun se ka-la ba-dal as-man ma chhai gin",
        "दैबा=हे दैव | आग कि लपटूं से=आग की लपटों से | काला बादळ=काले बादल | आसमान मा=आसमान में | छै गिन=छा गए",
        []
    ),
    (
        "भागो, जंगल से भूखे जंगली जानवर बस्ती की तरफ आए!",
        "भागो, जंगल बटि भूखा जानवर बस्ती का तरफ ऐ गिन!",
        "bhāgo, jaṃgal baṭi bhūkhā jānavar bastī kā taraph ai gin!",
        "bha-go jan-gal ba-ti bhu-kha jan-war bas-ti ka ta-raph ai gin",
        "भागो=भागो | जंगल बटि=जंगल से | भूखा जानवर=भूखे जानवर | बस्ती का तरफ=बस्ती की तरफ | ऐ गिन=आ गए",
        []
    ),
    (
        "अरे, बिजली के नए तार आंधी में टूटकर जमीन पर गिरे!",
        "अरे, बिजली का नया तार आंधी मा टुटिक भुंइ पड़िन!",
        "are, bijalī kā nayā tār āṃdhī mā ṭuṭik bhuṃi paṛin!",
        "a-re bij-li ka na-ya tar an-dhi ma tu-tik bhuin pa-din",
        "अरे=अरे | बिजली का नया तार=बिजली के नए तार | आंधी मा टुटिक=आंधी में टूटकर | भुंइ पड़िन=जमीन पर गिरे",
        []
    ),
    (
        "सावधान, रास्ते पर पड़े भीगे पत्थर बहुत ज्यादा फिसलते हैं!",
        "सावधान, बाटा पर पड़्या भीजा ढुंगा भौत ज्यादा फिसलदा छन!",
        "sāvadhān, bāṭā par paṛyā bhījā ḍhuṃgā bhaut jyādā phisaladā chhan!",
        "sav-dhan ba-ta par pad-ya bhi-ja dhun-ga bhaut jya-da phi-sal-da chhan",
        "सावधान=सावधान | बाटा पर पड़्या=रास्ते पर पड़े | भीजा ढुंगा=भीगे पत्थर | भौत ज्यादा=बहुत ज्यादा | फिसलदा छन=फिसलते हैं",
        []
    ),
    (
        "होशियार, यह मोटे लट्ठे ढलान से तेजी से लुढ़क रहे!",
        "होशियार, ये म्वटा बल्ला भिर बटि तेजी से लुड़कदा छन!",
        "hoshiyār, ye mvaṭā ballā bhir baṭi tejī se luṛakadā chhan!",
        "ho-shi-yar ye mwa-ta bal-la bhir ba-ti te-ji se lu-dak-da chhan",
        "होशियार=होशियार | ये म्वटा बल्ला=यह मोटे लट्ठे | भिर बटि=ढलान से | तेजी से=तेजी से | लुड़कदा छन=लुढ़क रहे हैं",
        []
    ),
    (
        "जल्दी, बीमार लोगों के लिए गर्म कपड़े तुरंत बाहर निकालो!",
        "जल्दी, बिमार मनखियों खातिर ताता लत्ता तुरंत बाहिर निकाळा!",
        "jaldī, bimār manakhiyoṃ khātir tātā lattā turaṃt bāhir nikāḷā!",
        "jal-di bi-mar man-khi-yon kha-tir ta-ta lat-ta tu-rant ba-hir ni-ka-la",
        "जल्दी=जल्दी | बिमार मनखियों खातिर=बीमार लोगों के लिए | ताता लत्ता=गर्म कपड़े | तुरंत बाहिर निकाळा=तुरंत बाहर निकालो",
        []
    ),
    (
        "बचाओ, हमारे सीधे खंभे आंधी के जोर से उखड़ गए!",
        "बचावा, हमार सीधा खम्बा आंधी का जोर से उखड़ि गिन!",
        "bacāvā, hamār sīdhā khambā āṃdhī kā jor se ukhaṛi gin!",
        "ba-cha-wa ha-mar si-dha kham-ba an-dhi ka jor se u-kha-di gin",
        "बचावा=बचाओ | हमार सीधा खम्बा=हमारे सीधे खंभे | आंधी का जोर से=आंधी के जोर से | उखड़ि गिन=उखड़ गए",
        []
    ),
    (
        "अरे, यह कच्चे मकान भारी बारिश बिल्कुल नहीं सह सकते!",
        "अरे, ये कच्चा मकान भारि बरखा बिल्कुल नि सहि सकदा!",
        "are, ye kaccā makān bhāri barakhā bilkul ni sahi sakadā!",
        "a-re ye kach-cha ma-kan bha-ri bar-kha bil-kul ni sa-hi sak-da",
        "अरे=अरे | ये कच्चा मकान=यह कच्चे मकान | भारि बरखा=भारी बारिश | बिल्कुल नि सहि सकदा=बिल्कुल नहीं सह सकते",
        []
    ),
    (
        "सावधान, नदी के गहरे गड्ढे बच्चों के लिए बहुत खतरनाक!",
        "सावधान, नदी का गहिरा खाळ नौनों खातिर भौत खतरनाक छन!",
        "sāvadhān, nadī kā gahirā khāḷ naunoṃ khātir bhaut khataranāk chhan!",
        "sav-dhan na-di ka ga-hi-ra khal nau-non kha-tir bhaut kha-tar-nak chhan",
        "सावधान=सावधान | नदी का गहिरा खाळ=नदी के गहरे गड्ढे | नौनों खातिर=बच्चों के लिए | भौत खतरनाक छन=बहुत खतरनाक हैं",
        []
    ),
    (
        "होशियार, यह पतले बांस भारी वजन से बीच से टूटे!",
        "होशियार, ये पातरा बांश भारि वजन से बीच टुटिन!",
        "hoshiyār, ye pātarā bāṃsh bhāri vajan se bīch ṭuṭin!",
        "ho-shi-yar ye pa-ta-ra bans bha-ri va-jan se bich tu-tin",
        "होशियार=होशियार | ये पातरा बांश=यह पतले बांस | भारि वजन से=भारी वजन से | बीच टुटिन=बीच से टूटे",
        []
    ),
    (
        "दैबा, गोशाला के कमजोर खूंटे रस्सी के खिंचाव से उखड़े!",
        "दैबा, गौठ का कमजोड़ खूंटा बांदि का खिंचाव से उखड़िन!",
        "daibā, gauṭh kā kamajoṛ khūṃṭā bāṃdi kā khiṃchāv se ukhaṛin!",
        "dai-ba gauth ka kam-jor khun-ta ban-di ka khin-chav se u-kha-din",
        "दैबा=हे दैव | गौठ का कमजोड़ खूंटा=गोशाला के खूंटे | बांदि का खिंचाव से=रस्सी के खिंचाव से | उखड़िन=उखड़ गए",
        []
    ),
    (
        "भागो, पहाड़ी के ऊपर से बड़े हिमखंड नीचे खिसक रहे!",
        "भागो, डांडा का मथैं बटि ठुला हिमखंड तळे खिसकदा छन!",
        "bhāgo, ḍāṃḍā kā mathaiṃ baṭi ṭhulā himakhaṃḍ taḷe khisakadā chhan!",
        "bha-go dan-da ka ma-thain ba-ti thu-la him-khand ta-le khi-sak-da chhan",
        "भागो=भागो | डांडा का मथैं बटि=पहाड़ी के ऊपर से | ठुला हिमखंड=बड़े हिमखंड | तळे खिसकदा छन=नीचे खिसक रहे हैं",
        []
    ),
    (
        "अरे, यह लाल निशान खतरे की चेतावनी देने के लिए लगाए!",
        "अरे, ये राता निसान खतरा कि चेताउनी दिणा खातिर लगैन!",
        "are, ye rātā nisān khatarā ki chetāunī diṇā khātir lagain!",
        "a-re ye ra-ta ni-san kha-tra ki che-tau-ni di-na kha-tir la-gain",
        "अरे=अरे | ये राता निसान=यह लाल निशान | खतरा कि चेताउनी दिणा खातिर=चेतावनी देने के लिए | लगैन=लगाए",
        []
    ),
    (
        "सावधान, गाँव के चतुर लड़के राहत सामग्री लेकर तुरंत पहुंचे!",
        "सावधान, गौं का बाठा नौना मदद कि सामग्री लेक तुरंत पुँचिन!",
        "sāvadhān, gauṃ kā bāṭhā naunā madad ki sāmagrī lek turaṃt pu~chin!",
        "sav-dhan gaun ka ba-tha nau-na ma-dad ki sa-mag-ri lek tu-rant pun-chin",
        "सावधान=सावधान | गौं का बाठा नौना=चतुर लड़के | मदद कि सामग्री लेक=राहत सामग्री लेकर | तुरंत पुँचिन=तुरंत पहुंचे",
        []
    ),
    (
        "होशियार, यह लंबे खंभे किसी भी वक्त रास्ते पर गिरेंगे!",
        "होशियार, ये लम्बा खम्बा कभि भी बाटा पर ढै जाला!",
        "hoshiyār, ye lambā khambā kabhi bhī bāṭā par ḍhai jālā!",
        "ho-shi-yar ye lam-ba kham-ba ka-bhi bhi ba-ta par dhai ja-la",
        "होशियार=होशियार | ये लम्बा खम्बा=यह लंबे खंभे | कभि भी=किसी भी वक्त | बाटा पर ढै जाला=रास्ते पर गिरेंगे",
        []
    ),
    (
        "जल्दी, अस्पताल से आए नए डॉक्टर मरीजों की जांच करो!",
        "जल्दी, अस्पताल बटि आया नया डाक्टर बिमारूं तैं जांचा!",
        "jaldī, aspātāl baṭi āyā nayā ḍākṭar bimārūṃ taiṃ jāṃchā!",
        "jal-di as-pa-tal ba-ti a-ya na-ya dak-tar bi-ma-run tain jan-cha",
        "जल्दी=जल्दी | अस्पताल बटि आया=अस्पताल से आए | नया डाक्टर=नए डॉक्टर | बिमारूं तैं जांचा=मरीजों की जांच करो",
        []
    ),
    (
        "बचाओ, पुराने पुल के कमजोर पिलर नदी में धंस गए!",
        "बचावा, पुरोणा पुळ का कमजोड़ खम्बा नदी मा धंसि गिन!",
        "bacāvā, puroṇā puḷ kā kamajoṛ khambā nadī mā dhaṃsi gin!",
        "ba-cha-wa pu-ro-na pul ka kam-jor kham-ba na-di ma dhan-si gin",
        "बचावा=बचाओ | पुरोणा पुळ का=पुराने पुल के | कमजोड़ खम्बा=कमजोर पिलर | नदी मा=नदी में | धंसि गिन=धंस गए",
        []
    ),
    (
        "अरे, यह तीखे पत्थर गाड़ी के टायरों को तुरंत चीर देंगे!",
        "अरे, ये तीखा ढुंगा गाड़ी का टायरों तैं तुरंत फाड़ि देला!",
        "are, ye tīkhā ḍhuṃgā gāṛī kā ṭāyaroṃ taiṃ turaṃt phāṛi delā!",
        "a-re ye ti-kha dhun-ga ga-di ka tay-ron tain tu-rant pha-di de-la",
        "अरे=अरे | ये तीखा ढुंगा=यह तीखे पत्थर | गाड़ी का टायरों तैं=टायरों को | तुरंत फाड़ि देला=तुरंत चीर देंगे",
        []
    ),
    (
        "सावधान, हमारे भोले भाई जंगल में आग से सावधान रहो!",
        "सावधान, हमार भोळा दाजु जंगल मा आगि से बचिक रवा!",
        "sāvadhān, hamār bhoḷā dāju jaṃgal mā āgi se bacik ravā!",
        "sav-dhan ha-mar bho-la da-ju jan-gal ma a-gi se ba-chik ra-wa",
        "सावधान=सावधान | हमार भोळा दाजु=हमारे भोले भाई | जंगल मा=जंगल में | आगि से बचिक रवा=आग से सावधान रहो",
        []
    ),
    (
        "होशियार, यह पीले बोर्ड सड़क टूटने की सूचना देते हैं!",
        "होशियार, ये पीळा बोर्ड सड़कि टुटण कि सूचना दिन्दा छन!",
        "hoshiyār, ye pīḷā borḍ saṛki ṭuṭaṇ ki sūchanā dindā chhan!",
        "ho-shi-yar ye pi-la bord sad-ki tu-tan ki su-ch-na din-da chhan",
        "होशियार=होशियार | ये पीळा बोर्ड=यह पीले बोर्ड | सड़कि टुटण कि सूचना=सड़क टूटने की सूचना | दिन्दा छन=देते हैं",
        []
    ),
    (
        "दैबा, चारों तरफ फैले गहरे गड्ढों में पानी भर आया!",
        "दैबा, चारु तरफ फैल्यौं गहिरा खाळूं मा पाणी भरि ऐ!",
        "daibā, chāru taraph phailyauṃ gahirā khāḷūṃ mā pāṇī bhari ai!",
        "dai-ba cha-ru ta-raph phai-lyon ga-hi-ra kha-lun ma pa-ni bha-ri ai",
        "दैबा=हे दैव | चारु तरफ फैल्यौं=चारों तरफ फैले | गहिरा खाळूं मा=गहरे गड्ढों में | पाणी भरि ऐ=पानी भर आया",
        []
    ),
]

# 80 pairs for C-PRONOUN-PARADIGM-DRILL-01
# domain: daily_conversation, register: casual_peer, length: short_3_6
# construction: pronoun_paradigm_drill (All 10 MORPH-PRON-* paradigms)
DATA_C2 = [
    # 1. MORPH-PRON-1SG (8 pairs)
    (
        "मैं घर में काम करता हूँ।",
        "मि घौर मा काम करदौं।",
        "mi ghaur mā kām karadauṃ.",
        "mi ghaur ma kam kar-daun",
        "मि=मैं | घौर मा=घर में | काम करदौं=काम करता हूँ",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मैंने कोदु की रोटी खाई।",
        "मैन कोदु कि रोटि खाई।",
        "main kodu ki roṭi khāī.",
        "main ko-du ki ro-ti khai",
        "मैन=मैंने | कोदु कि रोटि=कोदु की रोटी | खाई=खाई",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मुझे गहत की दाल दो।",
        "म्यथैं गहत कि दाल दे।",
        "myathaiṃ gahat ki dāl de.",
        "mya-thain ga-hat ki dal de",
        "म्यथैं=मुझे | गहत कि दाल=गहत की दाल | दे=दो",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मेरा लड़का स्कूल जाता है।",
        "म्यर नौनु स्कूल जान्दु च।",
        "myar naunu skūl jāndu ch.",
        "myar nau-nu skul jan-du ch",
        "म्यर=मेरा | नौनु=लड़का | स्कूल जान्दु च=स्कूल जाता है",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मेरी जेठानी पानी भरती है।",
        "म्यरी जिठान पाणी भरदि च।",
        "myarī jiṭhān pāṇī bharadi ch.",
        "mya-ri ji-than pa-ni bhar-di ch",
        "म्यरी=मेरी | जिठान=जेठानी | पाणी भरदि च=पानी भरती है",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मेरे भाई कल आएँगे।",
        "म्यरा भै भोल औला।",
        "myarā bhai bhol aulā.",
        "mya-ra bhai bhol au-la",
        "म्यरा=मेरे | भै=भाई | भोल=कल | औला=आएँगे",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मुझसे किताब ले लो।",
        "म्यर बटि किताब ले ल्या।",
        "myar baṭi kitāb le lyā.",
        "myar ba-ti ki-tab le lya",
        "म्यर बटि=मुझसे | किताब=किताब | ले ल्या=ले लो",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मुझमें बहुत शक्ति है।",
        "म्यर मा भौत ताकत च।",
        "myar mā bhaut tākat ch.",
        "myar ma bhaut ta-kat ch",
        "म्यर मा=मुझमें | भौत=बहुत | ताकत च=शक्ति है",
        [],
        "MORPH-PRON-1SG"
    ),

    # 2. MORPH-PRON-1PL (8 pairs)
    (
        "हम सब गाँव चलेंगे।",
        "हम सब गौं जौळा।",
        "ham sab gauṃ jauḷā.",
        "ham sab gaun jau-la",
        "हम सब=हम सब | गौं=गाँव | जौळा=चलेंगे",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमने चौंलाई का साग पकाया।",
        "हमन चौंलाई कु साग पकै।",
        "haman chauṃlāī ku sāg pakai.",
        "ha-man chaun-lai ku sag pa-kai",
        "हमन=हमने | चौंलाई कु साग=चौंलाई का साग | पकै=पकाया",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमको रास्ता दिखा दो।",
        "हमतैं बाटो दिखै द्या।",
        "hamataiṃ bāṭo dikhai dyā.",
        "ham-tain ba-to di-khai dya",
        "हमतैं=हमको | बाटो=रास्ता | दिखै द्या=दिखा दो",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमारा गाँव बहुत सुंदर है।",
        "हमारु गौं भौत सुघर च।",
        "hamāru gauṃ bhaut sughar ch.",
        "ha-ma-ru gaun bhaut su-ghar ch",
        "हमारु=हमारा | गौं=गाँव | भौत सुघर च=बहुत सुंदर है",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमारी देवरानी कपड़े धोती है।",
        "हमारि दयुराण लत्ता धोन्दि च।",
        "hamāri dayurāṇ lattā dhondi ch.",
        "ha-ma-ri da-yu-ran lat-ta dhon-di ch",
        "हमारि=हमारी | दयुराण=देवरानी | लत्ता धोन्दि च=कपड़े धोती है",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमारे बैल खेत जोतते हैं।",
        "हमार बळद सारि जोतदा छन।",
        "hamār baḷad sāri jotadā chhan.",
        "ha-mar ba-lad sa-ri jot-da chhan",
        "हमार=हमारे | बळद=बैल | सारि जोतदा छन=खेत जोतते हैं",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमसे मदद मांग लो।",
        "हमार बटि मदद मांगि ल्या।",
        "hamār baṭi madad māṃgi lyā.",
        "ha-mar ba-ti ma-dad man-gi lya",
        "हमार बटि=हमसे | मदद मांगि ल्या=मदद मांग लो",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हममें एकता हमेशा रहती है।",
        "हमार मा एकता हमेस रौन्दि।",
        "hamār mā ekatā hames raundi.",
        "ha-mar ma ek-ta ha-mes raun-di",
        "हमार मा=हममें | एकता=एकता | हमेस रौन्दि=हमेशा रहती है",
        [],
        "MORPH-PRON-1PL"
    ),

    # 3. MORPH-PRON-2SG (8 pairs)
    (
        "तू घर कब जाएगी?",
        "तू घौर कब जलि?",
        "tū ghaur kab jali?",
        "tu ghaur kab ja-li",
        "तू=तू | घौर=घर | कब जलि=कब जाएगी",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तूने अपने हाथ धोए?",
        "त्वैन अपणा हाथ धोया?",
        "tvain apaṇā hāth dhoyā?",
        "twain ap-na hath dho-ya",
        "त्वैन=तूने | अपणा हाथ=अपने हाथ | धोया=धोए",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तुझे क्या चाहिए भाई?",
        "त्वैथैं क्या चइन्द भै?",
        "tvaithaiṃ kyā chaïnd bhai?",
        "twai-thain kya chaind bhai",
        "त्वैथैं=तुझे | क्या चइन्द=क्या चाहिए | भै=भाई",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तेरा भाई कहाँ गया?",
        "त्यर भै कख गे?",
        "tyar bhai kakh ge?",
        "tyar bhai kakh ge",
        "त्यर=तेरा | भै=भाई | कख गे=कहाँ गया",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तेरी माँ कहाँ है?",
        "त्यरि ब्वै कख च?",
        "tyari bwai kakh ch?",
        "tya-ri bwai kakh ch",
        "त्यरि=तेरी | ब्वै=माँ | कख च=कहाँ है",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तेरे लड़के पढ़ते हैं।",
        "त्यारा नौना पढ़दा छन।",
        "tyārā naunā paṛhadā chhan.",
        "tya-ra nau-na padh-da chhan",
        "त्यारा=तेरे | नौना=लड़के | पढ़दा छन=पढ़ते हैं",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तुझसे किसने बात की?",
        "त्यार बटि कैन बात करि?",
        "tyār baṭi kain bāt kari?",
        "tyar ba-ti kain bat ka-ri",
        "त्यार बटि=तुझसे | कैन=किसने | बात करि=बात की",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तू बहुत खुश छै।",
        "तू भौत खुश छै।",
        "tū bhaut khush chhai.",
        "tu bhaut khush chhai",
        "तू=तू | भौत=बहुत | खुश छै=खुश है",
        [],
        "MORPH-PRON-2SG"
    ),

    # 4. MORPH-PRON-2PL (8 pairs)
    (
        "तुम बाजार कब जाओगे?",
        "तुम बजार कब जाला?",
        "tum bajār kab jālā?",
        "tum ba-jar kab ja-la",
        "तुम=तुम | बजार=बाजार | कब जाला=कब जाओगे",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुमने चाय पी ली?",
        "तुमन चाय पी ल्ही?",
        "tuman chāy pī lhī?",
        "tu-man chay pi lhi",
        "तुमन=तुमने | चाय=चाय | पी ल्ही=पी ली",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुमको पैसा मिल गया?",
        "तुमतैं टका मिलि गे?",
        "tumataiṃ ṭakā mili ge?",
        "tum-tain ta-ka mi-li ge",
        "तुमतैं=तुमको | टका=पैसा | मिलि गे=मिल गया",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुम्हारा कुत्ता भौंकता है।",
        "तुमारु कुकुर भौंकदु च।",
        "tumāru kukur bhauṃkadu ch.",
        "tu-ma-ru ku-kur bhaun-kdu ch",
        "तुमारु=तुम्हारा | कुकुर=कुत्ता | भौंकदु च=भौंकता है",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुम्हारी नानी आई हैं।",
        "तुमारी नानी ऐ छन।",
        "tumārī nānī ai chhan.",
        "tu-ma-ri na-ni ai chhan",
        "तुमारी=तुम्हारी | नानी=नानी | ऐ छन=आई हैं",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुम्हारे दोस्त कहाँ हैं?",
        "तुमारा संगी कख छन?",
        "tumārā saṃgī kakh chhan?",
        "tu-ma-ra san-gi kakh chhan",
        "तुमारा=तुम्हारे | संगी=दोस्त | कख छन=कहाँ हैं",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुमसे खबर मिली थी।",
        "तुमर बटि खबर मिली।",
        "tumar baṭi khabar milī.",
        "tu-mar ba-ti kha-bar mi-li",
        "तुमर बटि=तुमसे | खबर मिली=खबर मिली थी",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुम सब यहाँ बैठो।",
        "तुम सब यख बैठा।",
        "tum sab yakh baiṭhā.",
        "tum sab yakh bai-tha",
        "तुम सब=तुम सब | यख=यहाँ | बैठा=बैठो",
        [],
        "MORPH-PRON-2PL"
    ),

    # 5. MORPH-PRON-HON (8 pairs)
    (
        "आप चाय कब बनाएंगे?",
        "आप चाय कब बणौला?",
        "āp chāy kab baṇaulā?",
        "ap chay kab ba-nau-la",
        "आप=आप | चाय=चाय | कब बणौला=कब बनाएंगे",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपने चिट्ठी भेज दी?",
        "आपन चिट्ठी भेजी द्या?",
        "āpan chiṭṭhī bhejī dyā?",
        "a-pan chit-thi bhe-ji dya",
        "आपन=आपने | चिट्ठी=चिट्ठी | भेजी द्या=भेज दी",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपको क्या चाहिए जी?",
        "आपतैं क्या चइन्द जी?",
        "āpataiṃ kyā chaïnd jī?",
        "ap-tain kya chaind ji",
        "आपतैं=आपको | क्या चइन्द=क्या चाहिए | जी=जी",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपके ससुर गाँव आ गए।",
        "आपकु सुसुरु गौं ऐ गे।",
        "āpaku susuru gauṃ ai ge.",
        "ap-ku su-su-ru gaun ai ge",
        "आपकु=आपके | सुसुरु=ससुर | गौं ऐ गे=गाँव आ गए",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपकी दादी जी स्वस्थ हैं।",
        "आपकी दादी जी ठीक छन।",
        "āpakī dādī jī ṭhīk chhan.",
        "ap-ki da-di ji thik chhan",
        "आपकी=आपकी | दादी जी=दादी जी | ठीक छन=स्वस्थ हैं",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपके खेत बहुत बड़े हैं।",
        "आपका सारि भौत ठुला छन।",
        "āpakā sāri bhaut ṭhulā chhan.",
        "ap-ka sa-ri bhaut thu-la chhan",
        "आपका=आपके | सारि=खेत | भौत ठुला छन=बहुत बड़े हैं",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपसे बात करनी है।",
        "आपबटि बात करण च।",
        "āpabaṭi bāt karaṇ ch.",
        "ap-ba-ti bat ka-ran ch",
        "आपबटि=आपसे | बात करण च=बात करनी है",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपमें बहुत आदर है।",
        "आपमा भौत आदर च।",
        "āpamā bhaut ādar ch.",
        "ap-ma bhaut a-dar ch",
        "आपमा=आपमें | भौत आदर च=बहुत आदर है",
        [],
        "MORPH-PRON-HON"
    ),

    # 6. MORPH-PRON-3SG-PROX (8 pairs)
    (
        "यह लड़का रोज खेलता है।",
        "यो नौनु रोज खेलदु च।",
        "yo naunu roj kheladu ch.",
        "yo nau-nu roj khel-du ch",
        "यो=यह | नौनु=लड़का | रोज खेलदु च=रोज खेलता है",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "यह लड़की गीत गाती है।",
        "या नौनी मंगल गौन्दि च।",
        "yā naunī maṃgal gaundi ch.",
        "ya nau-ni man-gal gaun-di ch",
        "या=यह | नौनी=लड़की | मंगल गौन्दि च=गीत गाती है",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसने गरम दूध पिया।",
        "यैन तातु दूध पी।",
        "yain tātu dūdh pī.",
        "yain ta-tu dudh pi",
        "यैन=इसने | तातु दूध=गरम दूध | पी=पिया",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसको नया खिलौना दो।",
        "यातै नयु खिलौणा द्या।",
        "yātai nayu khilauṇā dyā.",
        "ya-tai na-yu khi-lau-na dya",
        "यातै=इसको | नयु खिलौणा=नया खिलौना | द्या=दो",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसका बस्ता भारी है।",
        "येकु बस्तो भारी च।",
        "yeku basto bhārī ch.",
        "ye-ku bas-to bha-ri ch",
        "येकु=इसका | बस्तो=बस्ता | भारी च=भारी है",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसकी माँ कहाँ गई?",
        "येकि ब्वै कख गे?",
        "yeki bwai kakh ge?",
        "ye-ki bwai kakh ge",
        "येकि=इसकी | ब्वै=माँ | कख गे=कहाँ गई",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसके हाथ गंदे हैं।",
        "येका हाथ मैळा छन।",
        "yekā hāth maiḷā chhan.",
        "ye-ka hath mai-la chhan",
        "येका=इसके | हाथ=हाथ | मैळा छन=गंदे हैं",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इससे सच्ची बात पूछो।",
        "येबटि साचि बात पुछा।",
        "yebaṭi sāchi bāt puchhā.",
        "ye-ba-ti sa-chi bat pu-chha",
        "येबटि=इससे | साचि बात=सच्ची बात | पुछा=पूछो",
        [],
        "MORPH-PRON-3SG-PROX"
    ),

    # 7. MORPH-PRON-3SG-REM (8 pairs)
    (
        "वह रोज अखबार पढ़ता है।",
        "उ रोज अखबार पढ़दु च।",
        "u roj akhabār paṛhadu ch.",
        "u roj akh-bar padh-du ch",
        "उ=वह | रोज=रोज | अखबार पढ़दु च=अखबार पढ़ता है",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "वह लड़की रोटी बनाती है।",
        "सी नौनी रोटि बणौन्दि च।",
        "sī naunī roṭi baṇaundi ch.",
        "si nau-ni ro-ti ba-naun-di ch",
        "सी=वह | नौनी=लड़की | रोटि बणौन्दि च=रोटी बनाती है",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसने नया मकान बनाया।",
        "वैन नयु मकान बणै।",
        "vain nayu makān baṇai.",
        "vain na-yu ma-kan ba-nai",
        "वैन=उसने | नयु मकान=नया मकान | बणै=बनाया",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसको थोड़ा पानी पिलाओ।",
        "वैतै थोड़ु पाणी प्यवा।",
        "vaitai thoṛu pāṇī pyavā.",
        "vai-tai tho-du pa-ni pya-wa",
        "वैतै=उसको | थोड़ु पाणी=थोड़ा पानी | प्यवा=पिलाओ",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसका भाई डॉक्टर है।",
        "वेकु भै डाक्टर च।",
        "veku bhai ḍākṭar ch.",
        "ve-ku bhai dak-tar ch",
        "वेकु=उसका | भै=भाई | डाक्टर च=डॉक्टर है",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसकी नातिन खेलती है।",
        "वेकि नातींण खेलदि च।",
        "veki nātīṃṇ kheladi ch.",
        "ve-ki na-tin khel-di ch",
        "वेकि=उसकी | नातींण=नातिन | खेलदि च=खेलती है",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसके कपड़े सूख गए।",
        "वेका लत्ता सुखि गिन।",
        "vekā lattā sukhi gin.",
        "ve-ka lat-ta su-khi gin",
        "वेका=उसके | लत्ता=कपड़े | सुखि गिन=सूख गए",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उससे रास्ता पूछ लो।",
        "वेबटि बाटो पुछि ल्या।",
        "vebaṭi bāṭo puchhi lyā.",
        "ve-ba-ti ba-to pu-chhi lya",
        "वेबटि=उससे | बाटो पुछि ल्या=रास्ता पूछ लो",
        [],
        "MORPH-PRON-3SG-REM"
    ),

    # 8. MORPH-PRON-3PL-PROX (8 pairs)
    (
        "ये लोग कहाँ रहते हैं?",
        "ये मनखि कख रौन्दा छन?",
        "ye manakhi kakh raundā chhan?",
        "ye man-khi kakh raun-da chhan",
        "ये मनखि=ये लोग | कख रौन्दा छन=कहाँ रहते हैं",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इन्होंने भट्ट की दाल खाई।",
        "इनूंन भट्ट कि दाल खाई।",
        "inūṃna bhaṭṭ ki dāl khāī.",
        "i-nun bhatt ki dal khai",
        "इनूंन=इन्होंने | भट्ट कि दाल=भट्ट की दाल | खाई=खाई",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनको नया काम दो।",
        "इन्तैं नयु काम द्या।",
        "intaiṃ nayu kām dyā.",
        "in-tain na-yu kam dya",
        "इन्तैं=इनको | नयु काम=नया काम | द्या=दो",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनका घर बहुत बड़ा है।",
        "इनुकु घौर भौत ठुलु च।",
        "inuku ghaur bhaut ṭhulu ch.",
        "i-nu-ku ghaur bhaut thu-lu ch",
        "इनुकु=इनका | घौर=घर | भौत ठुलु च=बहुत बड़ा है",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनकी चाची बाजार गई।",
        "इनुकि काकी बजार गे।",
        "inuki kākī bajār ge.",
        "i-nu-ki ka-ki ba-jar ge",
        "इनुकि=इनकी | काकी=चाची | बजार गे=बाजार गई",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनके खेत हरे हैं।",
        "इनुका सारि हरा छन।",
        "inukā sāri harā chhan.",
        "i-nu-ka sa-ri ha-ra chhan",
        "इनुका=इनके | सारि=खेत | हरा छन=हरे हैं",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनसे कुछ मदद माँगो।",
        "इनुबटि क्यै मदद मंगा।",
        "inubaṭi kyai madad maṃgā.",
        "i-nu-ba-ti kyai ma-dad man-ga",
        "इनुबटि=इनसे | क्यै मदद=कुछ मदद | मंगा=माँगो",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनमें बहुत प्यार है।",
        "इनुमा भौत मया च।",
        "inumā bhaut mayā ch.",
        "i-nu-ma bhaut ma-ya ch",
        "इनुमा=इनमें | भौत मया च=बहुत प्यार है",
        [],
        "MORPH-PRON-3PL-PROX"
    ),

    # 9. MORPH-PRON-3PL-REM (8 pairs)
    (
        "वे लोग मैदान में बैठे।",
        "वे लोग मैदोन मा बैठिन।",
        "ve log maidon mā baiṭhin.",
        "ve log mai-don ma bai-thin",
        "वे लोग=वे लोग | मैदोन मा=मैदान में | बैठिन=बैठे",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उन्होंने मीठा सेब खाया।",
        "उनूंन मीठु सेब खै।",
        "unūṃna mīṭhu seb khai.",
        "u-nun mi-thu seb khai",
        "उनूंन=उन्होंने | मीठु सेब=मीठा सेब | खै=खाया",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनको गर्म पानी पिलाओ।",
        "उनतैं तातु पाणी प्यवा।",
        "unataiṃ tātu pāṇī pyavā.",
        "un-tain ta-tu pa-ni pya-wa",
        "उनतैं=उनको | तातु पाणी=गर्म पानी | प्यवा=पिलाओ",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनका बगीचा बहुत सुंदर है।",
        "उनुकु फुलवाड़ भौत सुघर च।",
        "unuku phulavāṛ bhaut sughar ch.",
        "u-nu-ku phul-wad bhaut su-ghar ch",
        "उनुकु=उनका | फुलवाड़=बगीचा | भौत सुघर च=बहुत सुंदर है",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनकी दादी घर पर हैं।",
        "उनुकि दादी घौर मा छन।",
        "unuki dādī ghaur mā chhan.",
        "u-nu-ki da-di ghaur ma chhan",
        "उनुकि=उनकी | दादी=दादी | घौर मा छन=घर पर हैं",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनके चाचा दिल्ली गए।",
        "उनुका काका दिल्ली गिन।",
        "unukā kākā dillī gin.",
        "u-nu-ka ka-ka dil-li gin",
        "उनुका=उनके | काका=चाचा | दिल्ली गिन=दिल्ली गए",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनसे पुरानी बात मत पूछो।",
        "उनुबटि पुरोणि बात जन पुछा।",
        "unubaṭi puroṇi bāt jan puchhā.",
        "u-nu-ba-ti pu-ro-ni bat jan pu-chha",
        "उनुबटि=उनसे | पुरोणि बात=पुरानी बात | जन पुछा=मत पूछो",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनमें बहुत साहस है।",
        "उनुमा भौत हिम्मत च।",
        "unumā bhaut himmat ch.",
        "u-nu-ma bhaut him-mat ch",
        "उनुमा=उनमें | भौत हिम्मत च=बहुत साहस है",
        [],
        "MORPH-PRON-3PL-REM"
    ),

    # 10. MORPH-PRON-REFL (4 pairs) & MORPH-PRON-REL (4 pairs)
    (
        "वह खुद बाजार गया।",
        "उ अपु बजार गे।",
        "u apu bajār ge.",
        "u a-pu ba-jar ge",
        "उ=वह | अपु=खुद | बजार गे=बाजार गया",
        [],
        "MORPH-PRON-REFL"
    ),
    (
        "लड़का अपना काम करता है।",
        "नौनु अपणु काम करदु च।",
        "naunu apaṇu kām karadu ch.",
        "nau-nu ap-nu kam kar-du ch",
        "नौनु=लड़का | अपणु काम=अपना काम | करदु च=करता है",
        [],
        "MORPH-PRON-REFL"
    ),
    (
        "लड़की अपनी किताब पढ़ती है।",
        "नौनी अपणि किताब पढ़दि च।",
        "naunī apaṇi kitāb paṛhadī ch.",
        "nau-ni ap-ni ki-tab padh-di ch",
        "नौनी=लड़की | अपणि किताब=अपनी किताब | पढ़दि च=पढ़ती है",
        [],
        "MORPH-PRON-REFL"
    ),
    (
        "वे अपने घर गए।",
        "वे अपणा घौर गिन।",
        "ve apaṇā ghaur gin.",
        "ve ap-na ghaur gin",
        "वे=वे | अपणा घौर=अपने घर | गिन=गए",
        [],
        "MORPH-PRON-REFL"
    ),
    (
        "जो लड़का चिट्ठी लिखता है।",
        "जु नौनु चिट्ठी लिखदु च।",
        "ju naunu chiṭṭhī likhadu ch.",
        "ju nau-nu chit-thi likh-du ch",
        "जु नौनु=जो लड़का | चिट्ठी=चिट्ठी | लिखदु च=लिखता है",
        [],
        "MORPH-PRON-REL"
    ),
    (
        "जिसने मेहनत से काम किया।",
        "जैन मेहनत से काम करि।",
        "jain mehanat se kām kari.",
        "jain meh-nat se kam ka-ri",
        "जैन=जिसने | मेहनत से=मेहनत से | काम करि=काम किया",
        [],
        "MORPH-PRON-REL"
    ),
    (
        "जिसको मीठा फल चाहिए।",
        "जैतैं मीठु फल चइन्द।",
        "jaitaiṃ mīṭhu phal chaïnd.",
        "jai-tain mi-thu phal chaind",
        "जैतैं=जिसको | मीठु फल=मीठा फल | चइन्द=चाहिए",
        [],
        "MORPH-PRON-REL"
    ),
    (
        "जिसका खेत नदी किनारे है।",
        "जैकु सारि नदी कनि च।",
        "jaiku sāri nadī kani ch.",
        "jai-ku sa-ri na-di ka-ni ch",
        "जैकु=जिसका | सारि=खेत | नदी कनि च=नदी किनारे है",
        [],
        "MORPH-PRON-REL"
    )
]

def main():
    records = []
    seq = 1

    # 1. Process C-ADJECTIVE-CONCORD-02 (75 pairs)
    for hi, gbm, rom, pron, gloss, ents in DATA_C1:
        rec = {
            "id": f"V3-B26-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["adjective_gender_concord"],
            "domain": "emergency",
            "register": "exclamation",
            "honorific_tier": "none",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "medium",
            "source_rule": "adjective_gender_concord",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-ADJECTIVE-CONCORD-02",
            "batch_id": "B-26",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    # 2. Process C-PRONOUN-PARADIGM-DRILL-01 (80 pairs)
    for hi, gbm, rom, pron, gloss, ents, morph_tag in DATA_C2:
        tier = "none"
        if "HON" in morph_tag:
            tier = "aap"
        elif "2SG" in morph_tag:
            tier = "tu"
        elif "2PL" in morph_tag:
            tier = "tum"

        rec = {
            "id": f"V3-B26-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["personal_pronouns_core", morph_tag],
            "domain": "daily_conversation",
            "register": "casual_peer",
            "honorific_tier": tier,
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "short_3_6",
            "difficulty": "easy",
            "source_rule": "personal_pronouns_core",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-PRONOUN-PARADIGM-DRILL-01",
            "batch_id": "B-26",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    out_path = Path("data/staging/v3_candidates/B-26.raw.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(records)} records to {out_path}")

if __name__ == "__main__":
    main()
