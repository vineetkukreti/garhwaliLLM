#!/usr/bin/env python3
"""
Generator script for Batch B-27.
Total: 160 pairs.
Cells:
- C-PRONOUN-PARADIGM-DRILL-02: 80 pairs (family, respectful_elder, medium_7_14)
  note: All 10 MORPH-PRON-* paradigms incl. reflexive अपणु and relative जो/जु.
- C-PRONOUN-PARADIGM-DRILL-03: 80 pairs (agriculture_livestock, child_directed, short_3_6)
  note: All 10 MORPH-PRON-* paradigms incl. reflexive अपणु and relative जो/जु.
"""
import json
from pathlib import Path

# 80 pairs for C-PRONOUN-PARADIGM-DRILL-02
# domain: family, register: respectful_elder, length: medium_7_14
# construction: pronoun_paradigm_drill (All 10 MORPH-PRON-* paradigms)
DATA_C1 = [
    # 1. MORPH-PRON-1SG (8 pairs)
    (
        "मैं अपने दादा जी के साथ सुबह पूजा करता हूँ।",
        "मि अपणा दादा जी दगड़ि सबेर पूजा करदौं।",
        "mi apaṇā dādā jī dagaṛi saber pūjā karadauṃ.",
        "mi ap-na da-da ji da-gdi sa-ber pu-ja kar-daun",
        "मि=मैं | अपणा दादा जी दगड़ि=दादा जी के साथ | सबेर=सुबह | पूजा करदौं=पूजा करता हूँ",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मैंने दादी जी के लिए गर्म दूध तैयार किया।",
        "मैन दादी जी खातिर तातु दूध त्यार करि।",
        "main dādī jī khātir tātu dūdh tyār kari.",
        "main da-di ji kha-tir ta-tu dudh tyar ka-ri",
        "मैन=मैंने | दादी जी खातिर=दादी जी के लिए | तातु दूध=गर्म दूध | त्यार करि=तैयार किया",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मुझे नानी जी की पुरानी सीख हमेशा याद रहती है।",
        "म्यथैं नानी जी कि पुरोणि सीख हमेस याद रौन्दि।",
        "myathaiṃ nānī jī ki puroṇi sīkh hames yād raundi.",
        "mya-thain na-ni ji ki pu-ro-ni sikh ha-mes yad raun-di",
        "म्यथैं=मुझे | नानी जी कि=नानी जी की | पुरोणि सीख=पुरानी सीख | हमेस याद रौन्दि=हमेशा याद रहती है",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मेरा बड़ा भाई परिवार की सेवा पूरी निष्ठा से करता है।",
        "म्यर दाजु कुटुम कि सेवा पुरि निष्ठा से करदु च।",
        "myar dāju kuṭum ki sevā puri niṣṭhā se karadu ch.",
        "myar da-ju ku-tum ki se-wa pu-ri nish-tha se kar-du ch",
        "म्यर=मेरा | दाजु=बड़ा भाई | कुटुम कि सेवा=परिवार की सेवा | पुरि निष्ठा से=पूरी निष्ठा से | करदु च=करता है",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मेरी माता जी घर के सभी काम समय पर निपटाती हैं।",
        "म्यरी ब्वै घौर का सब काम वखत पर करदिन।",
        "myarī bwai ghaur kā sab kām vakhat par karadin.",
        "mya-ri bwai ghaur ka sab kam va-khat par kar-din",
        "म्यरी=मेरी | ब्वै=माता जी | घौर का सब काम=घर के सभी काम | वखत पर करदिन=समय पर निपटाती हैं",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मेरी चाची जी तीर्थ यात्रा से सकुशल गाँव लौट आईं।",
        "म्यरी काकी जी तीरथ जात्रा बटि ठीक गौं ऐ गिन।",
        "myarī kākī jī tīrath jātrā baṭi ṭhīk gauṃ ai gin.",
        "mya-ri ka-ki ji ti-rath jat-ra ba-ti thik gaun ai gin",
        "म्यरी=मेरी | काकी जी=चाची जी | तीरथ जात्रा बटि=तीर्थ यात्रा से | ठीक गौं ऐ गिन=गाँव लौट आईं",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मुझसे बड़ी दीदी हमेशा आशीर्वाद और प्रेम से बोलती हैं।",
        "म्यर बटि ठुलि दिदी हमेस आशीष अर मया से बोलदिन।",
        "myar baṭi ṭhuli didī hames āshīṣ ar mayā se boladin.",
        "myar ba-ti thu-li di-di ha-mes a-shish ar ma-ya se bol-din",
        "म्यर बटि=मुझसे | ठुलि दिदी=बड़ी दीदी | हमेस=हमेशा | आशीष अर मया से=आशीर्वाद और प्रेम से | बोलदिन=बोलती हैं",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मुझमें अपने बड़ों के प्रति गहरा आदर भाव है।",
        "म्यर मा अपणा बुजुर्गां प्रति गहिरु आदर च।",
        "myar mā apaṇā bujurgāṃ prati gahiru ādar ch.",
        "myar ma ap-na bu-jur-gan pra-ti ga-hi-ru a-dar ch",
        "म्यर मा=मुझमें | अपणा बुजुर्गां प्रति=अपने बड़ों के प्रति | गहिरु आदर च=गहरा आदर है",
        [],
        "MORPH-PRON-1SG"
    ),

    # 2. MORPH-PRON-1PL (8 pairs)
    (
        "हम अपने बुजुर्गों का आदर पूरे मन से करते हैं।",
        "हम अपणा बुजुर्गां कु आदर पुर मन से करदा छौं।",
        "ham apaṇā bujurgāṃ ku ādar pur man se karadā chhauṃ.",
        "ham ap-na bu-jur-gan ku a-dar pur man se kar-da chhaun",
        "हम=हम | अपणा बुजुर्गां कु आदर=बुजुर्गों का आदर | पुर मन से=पूरे मन से | करदा छौं=करते हैं",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमने घर के मंदिर में शुद्ध घी का दीया जलाया।",
        "हमन घौर का मंदर मा चोखु घी कु दियु लगै।",
        "haman ghaur kā maṃdar mā chokhu ghī ku diyu lagai.",
        "ha-man ghaur ka man-dar ma cho-khu ghi ku di-yu la-gai",
        "हमन=हमने | घौर का मंदर मा=घर के मंदिर में | चोखु घी कु दियु=शुद्ध घी का दीया | लगै=जलाया",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमको बड़ों का आशीर्वाद सदा सही राह दिखाता है।",
        "हमतैं बुजुर्गां कु आशीष हमेस साचि बाट दिखौंदु च।",
        "hamataiṃ bujurgāṃ ku āshīṣ hames sāchi bāṭ dikhaundu ch.",
        "ham-tain bu-jur-gan ku a-shish ha-mes sa-chi bat di-khaun-du ch",
        "हमतैं=हमको | बुजुर्गां कु आशीष=बड़ों का आशीर्वाद | हमेस=सदा | साचि बाट दिखौंदु च=सही राह दिखाता है",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमारा परिवार शाम को एक साथ बैठकर भोजन करता है।",
        "हमारु कुटुम ब्याली एक दगड़ि बैठिक खाण खान्दु च।",
        "hamāru kuṭum byālī ek dagaṛi baiṭhik khāṇ khāndu ch.",
        "ha-ma-ru ku-tum bya-li ek da-gdi bai-thik khan khan-du ch",
        "हमारु कुटुम=हमारा परिवार | ब्याली=शाम को | एक दगड़ि बैठिक=एक साथ बैठकर | खाण खान्दु च=भोजन करता है",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमारी धियांण ससुराल से खुशी-खुशी अपने मायके आई है।",
        "हमारि धियांण सौरॉस बटि खुशी-खुशी अपणि मैति ऐ च।",
        "hamāri dhiyāṃṇ saurōs baṭi khushī-khushī apaṇi maiti ai ch.",
        "ha-ma-ri dhi-yan sau-ros ba-ti khu-shi khu-shi ap-ni mai-ti ai ch",
        "हमारि धियांण=हमारी बेटी | सौरॉस बटि=ससुराल से | खुशी-खुशी=खुशी-खुशी | अपणि मैति ऐ च=मायके आई है",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमारे चाचा जी सबको प्रेम और सद्भाव की सीख देते हैं।",
        "हमार काका जी सबतैं मया अर धर्म कि सीख दिन्दा छन।",
        "hamār kākā jī sabataiṃ mayā ar dharm ki sīkh dindā chhan.",
        "ha-mar ka-ka ji sab-tain ma-ya ar dharm ki sikh din-da chhan",
        "हमार काका जी=हमारे चाचा जी | सबतैं=सबको | मया अर धर्म कि सीख=सीख | दिन्दा छन=देते हैं",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमसे सभी संबंधी बहुत आदर और प्रेम से मिलते हैं।",
        "हमार बटि सब रिश्तेदार भौत आदर अर मया से मिलदा छन।",
        "hamār baṭi sab riṣtedār bhaut ādar ar mayā se miladā chhan.",
        "ha-mar ba-ti sab rish-te-dar bhaut a-dar ar ma-ya se mil-da chhan",
        "हमार बटि=हमसे | सब रिश्तेदार=सभी संबंधी | भौत आदर अर मया से=बहुत आदर और प्रेम से | मिलदा छन=मिलते हैं",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हममें आपस में बहुत गहरा तालमेल और भरोसा बना है।",
        "हमार मा आपस मा भौत गहिरु भरोसो बणि च।",
        "hamār mā āpas mā bhaut gahiru bharoso baṇi ch.",
        "ha-mar ma a-pas ma bhaut ga-hi-ru bha-ro-so ba-ni ch",
        "हमार मा=हममें | आपस मा=आपस में | भौत गहिरु भरोसो=गहरा भरोसा | बणि च=बना है",
        [],
        "MORPH-PRON-1PL"
    ),

    # 3. MORPH-PRON-2SG (8 pairs)
    (
        "तू दादा जी के पैर छूकर आशीर्वाद जरूर ले।",
        "तू दादा जी का खुटा छुइक आशीष जरूर ले।",
        "tū dādā jī kā khuṭā chuïk āshīṣ jarūr le.",
        "tu da-da ji ka khu-ta chhuik a-shish ja-rur le",
        "तू=तू | दादा जी का खुटा छुइक=पैर छूकर | आशीष जरूर ले=आशीर्वाद जरूर ले",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तूने दादी जी को समय पर दवाई दी थी?",
        "त्वैन दादी जी तैं वखत पर दवाई दी छी?",
        "tvain dādī jī taiṃ vakhat par davāī dī chhī?",
        "twain da-di ji tain va-khat par da-wa-i di chhi",
        "त्वैन=तूने | दादी जी तैं=दादी जी को | वखत पर दवाई=दवाई | दी छी=दी थी",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तुझे माता जी का सदा सम्मान करना चाहिए।",
        "त्वैथैं ब्वै जी कु हमेस आदर करण चइन्द।",
        "tvaithaiṃ bwai jī ku hames ādar karaṇ chaïnd.",
        "twai-thain bwai ji ku ha-mes a-dar ka-ran chaind",
        "त्वैथैं=तुझे | ब्वै जी कु=माता जी का | हमेस आदर=सदा सम्मान | करण चइन्द=करना चाहिए",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तेरा भाई शाम को घर के जरूरी काम संभालता है।",
        "त्यर भै ब्याली घौर कु जरूरी काम संभालदु च।",
        "tyar bhai byālī ghaur ku jarūrī kām saṃbhāladu ch.",
        "tyar bhai bya-li ghaur ku ja-ru-ri kam sam-bhal-du ch",
        "त्यर भै=तेरा भाई | ब्याली=शाम को | घौर कु जरूरी काम=घर के जरूरी काम | संभालदु च=संभालता है",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तेरी बहन ससुराल में सबका बहुत ध्यान रखती है।",
        "त्यरि भुली सौरॉस मा सबुकु भौत ध्यान रखदि च।",
        "tyari bhulī saurōs mā sabuku bhaut dhyān rakhadi ch.",
        "tya-ri bhu-li sau-ros ma sa-bu-ku bhaut dhyan rakh-di ch",
        "त्यरि भुली=तेरी बहन | सौरॉस मा=ससुराल में | सबुकु भौत ध्यान=सबका ध्यान | रखदि च=रखती है",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तेरे ताऊ जी गाँव के सबसे सम्मानित व्यक्ति हैं।",
        "त्यारा बडा बुबा गौं का सब से आदर जोग मनखि छन।",
        "tyārā baḍā bubā gauṃ kā sab se ādar jog manakhi chhan.",
        "tya-ra ba-da bu-ba gaun ka sab se a-dar jog man-khi chhan",
        "त्यारा बडा बुबा=तेरे ताऊ जी | गौं का=गाँव के | सब से आदर जोग मनखि छन=सम्मानित व्यक्ति हैं",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तुझसे चाची जी ने पुरानी खेती के बारे में पूछा।",
        "त्यार बटि काकी जी न पुरोणि खेती बाबत पुछि।",
        "tyār baṭi kākī jī na puroṇi khetī bābat puchhi.",
        "tyar ba-ti ka-ki ji na pu-ro-ni khe-ti ba-bat pu-chhi",
        "त्यार बटि=तुझसे | काकी जी न=चाची जी ने | पुरोणि खेती बाबत=खेती के बारे में | पुछि=पूछा",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तू अपने परिवार के संस्कारों को अच्छी तरह समझती है।",
        "तू अपणा कुटुम का संसकारों तैं भलि तरै समझदि छै।",
        "tū apaṇā kuṭum kā saṃsakāroṃ taiṃ bhali tarai samajhadī chhai.",
        "tu ap-na ku-tum ka san-ska-ron tain bha-li ta-rai sa-majh-di chhai",
        "तू=तू | अपणा कुटुम का संसकारों तैं=संस्कारों को | भलि तरै समझदि छै=अच्छी तरह समझती है",
        [],
        "MORPH-PRON-2SG"
    ),

    # 4. MORPH-PRON-2PL (8 pairs)
    (
        "तुम सब परिवार के साथ हरिद्वार गंगा स्नान कब जाओगे?",
        "तुम सब कुटुम दगड़ि हरिद्वार गंगा नहौण कब जाला?",
        "tum sab kuṭum dagaṛi haridvār gaṃgā nahauṇ kab jālā?",
        "tum sab ku-tum da-gdi ha-rid-war gan-ga na-haun kab ja-la",
        "तुम सब=तुम सब | कुटुम दगड़ि=परिवार के साथ | हरिद्वार गंगा नहौण=स्नान | कब जाला=कब जाओगे",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुमने दादा जी के कमरे में ताजी हवा की खिड़की खोली?",
        "तुमन दादा जी का कमरा मा खुळि हवा कि खिड़कि खोली?",
        "tuman dādā jī kā kamarā mā khuḷi havā ki khiṛki kholī?",
        "tu-man da-da ji ka kam-ra ma khu-li ha-wa ki khid-ki kho-li",
        "तुमन=तुमने | दादा जी का कमरा मा=दादा जी के कमरे में | खिड़कि खोली=खिड़की खोली",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुमको अपने बुजुर्गों की सेवा में हमेशा तत्पर रहना चाहिए।",
        "तुमतैं अपणा बुजुर्गां कि सेवा मा हमेस त्यार रौण चइन्द।",
        "tumataiṃ apaṇā bujurgāṃ ki sevā mā hames tyār rauṇ chaïnd.",
        "tum-tain ap-na bu-jur-gan ki se-wa ma ha-mes tyar raun chaind",
        "तुमतैं=तुमको | अपणा बुजुर्गां कि सेवा मा=बुजुर्गों की सेवा में | त्यार रौण चइन्द=तत्पर रहना चाहिए",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुम्हारा बड़ा भाई दीपक शहर में रहकर परिवार चलाता है।",
        "तुमारु दाजु दीपक शहर मा रैक कुटुम चलौंदु च।",
        "tumāru dāju dīpak shahar mā raik kuṭum chalaundu ch.",
        "tu-ma-ru da-ju di-pak sha-har ma raik ku-tum cha-laun-du ch",
        "तुमारु दाजु दीपक=तुम्हारा भाई दीपक | शहर मा रैक=शहर में रहकर | कुटुम चलौंदु च=परिवार चलाता है",
        [{"surface": "दीपक", "type": "person", "copied_verbatim": True}],
        "MORPH-PRON-2PL"
    ),
    (
        "तुम्हारी समधिन सुयाल जी के परिवार से मिलने आई हैं।",
        "तुमारी संधिण सुयाल जी का कुटुम से मिलण ऐ छन।",
        "tumārī saṃdhiṇ suyāl jī kā kuṭum se milaṇ ai chhan.",
        "tu-ma-ri san-dhin su-yal ji ka ku-tum se mi-lan ai chhan",
        "तुमारी संधिण=तुम्हारी समधिन | सुयाल जी का कुटुम से=सुयाल जी के परिवार से | मिलण ऐ छन=मिलने आई हैं",
        [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}],
        "MORPH-PRON-2PL"
    ),
    (
        "तुम्हारी चाची जी गाँव की बहुत भली और दयालु महिला हैं।",
        "तुमारी काकी जी गौं कि भौत भलि अर दयाळु महिला छन।",
        "tumārī kākī jī gauṃ ki bhaut bhali ar dayāḷu mahilā chhan.",
        "tu-ma-ri ka-ki ji gaun ki bhaut bha-li ar da-ya-lu ma-hi-la chhan",
        "तुमारी काकी जी=तुम्हारी चाची जी | भौत भलि महिला छन=भली महिला हैं",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुमसे गाँव के बड़े बुजुर्ग हर सलाह बड़े ध्यान से लेते हैं।",
        "तुमर बटि गौं का बुजुर्गा हर सलाह भौत ध्यान से लिन्दा छन।",
        "tumar baṭi gauṃ kā bujurgā har salāh bhaut dhyān se lindā chhan.",
        "tu-mar ba-ti gaun ka bu-jur-ga har sa-lah bhaut dhyan se lin-da chhan",
        "तुमर बटि=तुमसे | गौं का बुजुर्गा=गाँव के बुजुर्ग | हर सलाह=हर सलाह | लिन्दा छन=लेते हैं",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुम सब परिवार के संस्कारों को बहुत अच्छी तरह जानते हो।",
        "तुम सब कुटुम का संसकारों तैं भौत भलि तरै जाणदा छा।",
        "tum sab kuṭum kā saṃsakāroṃ taiṃ bhaut bhali tarai jāṇadā chhā.",
        "tum sab ku-tum ka san-ska-ron tain bhaut bha-li ta-rai jan-da chha",
        "तुम सब=तुम सब | कुटुम का संसकारों तैं=संस्कारों को | भलि तरै जाणदा छा=अच्छी तरह जानते हो",
        [],
        "MORPH-PRON-2PL"
    ),

    # 5. MORPH-PRON-HON (8 pairs)
    (
        "आप भागीरथी नदी के किनारे बैठकर सुबह ध्यान लगाते हैं।",
        "आप भागीरथी नदी का कनि बैठिक सबेर ध्यान लगौन्दा छा।",
        "āp bhāgīrathī nadī kā kani baiṭhik saber dhyān lagaundā chhā.",
        "ap bha-gi-ra-thi na-di ka ka-ni bai-thik sa-ber dhyan la-gaun-da chha",
        "आप=आप | भागीरथी नदी का कनि बैठिक=किनारे बैठकर | सबेर=सुबह | ध्यान लगौन्दा छा=ध्यान लगाते हैं",
        [{"surface": "भागीरथी", "type": "place", "copied_verbatim": True}],
        "MORPH-PRON-HON"
    ),
    (
        "आपने जगदीश जी को अपने घर में आदर सहित बुलाया।",
        "आपन जगदीश जी तैं अपणा घौर मा आदर दगड़ि बुलै।",
        "āpan jagadīsh jī taiṃ apaṇā ghaur mā ādar dagaṛi bulai.",
        "a-pan jag-dish ji tain ap-na ghaur ma a-dar da-gdi bu-lai",
        "आपन=आपने | जगदीश जी तैं=जगदीश जी को | अपणा घौर मा=अपने घर में | आदर दगड़ि बुलै=आदर सहित बुलाया",
        [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}],
        "MORPH-PRON-HON"
    ),
    (
        "आपको परिवार के सभी बड़े मामलों में मुख्य निर्णय लेना है।",
        "आपतैं कुटुम का सब ठुला मामलूं मा मुख्य फैसलो लेण च।",
        "āpataiṃ kuṭum kā sab ṭhulā māmalūṃ mā mukhya phaisalo leṇ ch.",
        "ap-tain ku-tum ka sab thu-la mam-lun ma mukh-ya phai-sa-lo len ch",
        "आपतैं=आपको | कुटुम का सब ठुला मामलूं मा=बड़े मामलों में | मुख्य फैसलो लेण च=निर्णय लेना है",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपका भाई महेश तीर्थ यात्रा से सकुशल घर लौट आया।",
        "आपकु भै महेश तीरथ जात्रा बटि ठीक घौर ऐ गे।",
        "āpaku bhai mahesh tīrath jātrā baṭi ṭhīk ghaur ai ge.",
        "ap-ku bhai ma-hesh ti-rath jat-ra ba-ti thik ghaur ai ge",
        "आपकु भै महेश=आपका भाई महेश | तीरथ जात्रा बटि=तीर्थ यात्रा से | ठीक घौर ऐ गे=घर लौट आया",
        [{"surface": "महेश", "type": "person", "copied_verbatim": True}],
        "MORPH-PRON-HON"
    ),
    (
        "आपकी माता जी चौखंबा पर्वत की तरफ देखकर पुरानी कथा सुनाती हैं।",
        "आपकी ब्वै चौखंबा डांडा का तरफ देखिक पुरोणि कथा सुणौन्दिन।",
        "āpakī bwai chaukhambā ḍāṃḍā kā taraph dekhik puroṇi kathā suṇaundin.",
        "ap-ki bwai chau-kham-ba dan-da ka ta-raph de-khik pu-ro-ni ka-tha su-naun-din",
        "आपकी ब्वै=आपकी माता जी | चौखंबा डांडा का तरफ=चौखंबा पर्वत की तरफ | पुरोणि कथा सुणौन्दिन=कथा सुनाती हैं",
        [{"surface": "चौखंबा", "type": "place", "copied_verbatim": True}],
        "MORPH-PRON-HON"
    ),
    (
        "आपके पिता जी हरीश बाबू के साथ गाँव में रहते हैं।",
        "आपका बुबा जी हरीश बाबू दगड़ि गौं मा रौन्दा छन।",
        "āpakā bubā jī harīsh bābū dagaṛi gauṃ mā raundā chhan.",
        "ap-ka bu-ba ji ha-rish ba-bu da-gdi gaun ma raun-da chhan",
        "आपका बुबा जी=आपके पिता जी | हरीश बाबू दगड़ि=हरीश बाबू के साथ | गौं मा रौन्दा छन=गाँव में रहते हैं",
        [{"surface": "हरीश", "type": "person", "copied_verbatim": True}],
        "MORPH-PRON-HON"
    ),
    (
        "आपसे परिवार के सभी छोटे बच्चे बहुत प्रेम से मिलते हैं।",
        "आपबटि कुटुम का सब नाना नौना भौत मया से मिलदा छन।",
        "āpabaṭi kuṭum kā sab nānā naunā bhaut mayā se miladā chhan.",
        "ap-ba-ti ku-tum ka sab na-na nau-na bhaut ma-ya se mil-da chhan",
        "आपबटि=आपसे | कुटुम का सब नाना नौना=सभी छोटे बच्चे | भौत मया से मिलदा छन=प्रेम से मिलते हैं",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपमें बड़ों का आदर और छोटों के लिए अपार स्नेह है।",
        "आपमा बुजुर्गां कु आदर अर नौनों खातिर भौत मया च।",
        "āpamā bujurgāṃ ku ādar ar naunoṃ khātir bhaut mayā ch.",
        "ap-ma bu-jur-gan ku a-dar ar nau-non kha-tir bhaut ma-ya ch",
        "आपमा=आपमें | बुजुर्गां कु आदर=बड़ों का आदर | नौनों खातिर=छोटों के लिए | भौत मया च=स्नेह है",
        [],
        "MORPH-PRON-HON"
    ),

    # 6. MORPH-PRON-3SG-PROX (8 pairs)
    (
        "यह बुजुर्ग आदमी अपने गाँव में सबका बहुत भला चाहता है।",
        "यो बुजुर्गु मनखि अपणा गौं मा सबुकु भौत भलु चहन्दु च।",
        "yo bujurgu manakhi apaṇā gauṃ mā sabuku bhaut bhalu chahandu ch.",
        "yo bu-jur-gu man-khi ap-na gaun ma sa-bu-ku bhaut bha-lu cha-han-du ch",
        "यो बुजुर्गु मनखि=यह बुजुर्ग आदमी | अपणा गौं मा=गाँव में | सबुकु भौत भलु चहन्दु च=भला चाहता है",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "यह महिला अपनी सास के साथ सुबह गंगा स्नान करती है।",
        "या महिला अपणि सस्या दगड़ि सबेर गंगा नहौन्दि च।",
        "yā mahilā apaṇi sasyā dagaṛi saber gaṃgā nahaundi ch.",
        "ya ma-hi-la ap-ni sas-ya da-gdi sa-ber gan-ga na-haun-di ch",
        "या महिला=यह महिला | अपणि सस्या दगड़ि=सास के साथ | सबेर गंगा नहौन्दि च=स्नान करती है",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसने अपने माता-पिता की सेवा में पूरा जीवन लगा दिया।",
        "यैन अपणा मा-बुबा कि सेवा मा पुरि जिंदगी लगै।",
        "yain apaṇā mā-bubā ki sevā mā puri jiṃdagī lagai.",
        "yain ap-na ma bu-ba ki se-wa ma pu-ri jin-da-gi la-gai",
        "यैन=इसने | अपणा मा-बुबा कि सेवा मा=माता-पिता की सेवा में | पुरि जिंदगी लगै=जीवन लगा दिया",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसको अपने बड़े भाई विनोद से बहुत अच्छा मार्गदर्शन मिला।",
        "यातै अपणा दाजु विनोद बटि भौत अच्छु मार्ग मिलि।",
        "yātai apaṇā dāju vinod baṭi bhaut acchu mārg mili.",
        "ya-tai ap-na da-ju vi-nod ba-ti bhaut ach-chu marg mi-li",
        "यातै=इसको | अपणा दाजु विनोद बटि=भाई विनोद से | भौत अच्छु मार्ग मिलि=मार्गदर्शन मिला",
        [{"surface": "विनोद", "type": "person", "copied_verbatim": True}],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसका परिवार पूरे गाँव में अपने अच्छे संस्कारों के लिए प्रसिद्ध है।",
        "येकु कुटुम पुर गौं मा अपणा भला संसकारों खातिर प्रसिद्ध च।",
        "yeku kuṭum pur gauṃ mā apaṇā bhalā saṃsakāroṃ khātir prasiddh ch.",
        "ye-ku ku-tum pur gaun ma ap-na bha-la san-ska-ron kha-tir pra-sid-dh ch",
        "येकु कुटुम=इसका परिवार | पुर गौं मा=गाँव में | संसकारों खातिर प्रसिद्ध च=प्रसिद्ध है",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसकी दादी जी रोज सुबह रामायण का पाठ करती हैं।",
        "येकि दादी जी रोज सबेर रामायण कु पाठ करदिन।",
        "yeki dādī jī roj saber rāmāyaṇ ku pāṭh karadin.",
        "ye-ki da-di ji roj sa-ber ra-ma-yan ku path kar-din",
        "येकि दादी जी=इसकी दादी जी | रोज सबेर=रोज सुबह | रामायण कु पाठ करदिन=पाठ करती हैं",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसके चाचा जी प्रकाश बाबू खेती का काम पूरी लगन से करते हैं।",
        "येका काका जी प्रकाश बाबू खेती कु काम पुरि लगन से करदा छन।",
        "yekā kākā jī prakāsh bābū khetī ku kām puri lagan se karadā chhan.",
        "ye-ka ka-ka ji pra-kash ba-bu khe-ti ku kam pu-ri la-gan se kar-da chhan",
        "येका काका जी प्रकाश बाबू=चाचा प्रकाश बाबू | खेती कु काम करदा छन=काम करते हैं",
        [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इससे परिवार के सभी लोग बहुत स्नेह और आदर से पेश आते हैं।",
        "येबटि कुटुम का सब मनखि भौत मया अर आदर से मिलदा छन।",
        "yebaṭi kuṭum kā sab manakhi bhaut mayā ar ādar se miladā chhan.",
        "ye-ba-ti ku-tum ka sab man-khi bhaut ma-ya ar a-dar se mil-da chhan",
        "येबटि=इससे | कुटुम का सब मनखि=परिवार के सभी लोग | भौत मया अर आदर से मिलदा छन=पेश आते हैं",
        [],
        "MORPH-PRON-3SG-PROX"
    ),

    # 7. MORPH-PRON-3SG-REM (8 pairs)
    (
        "वह बुजुर्ग व्यक्ति हमेशा गाँव की भलाई के लिए काम करता है।",
        "उ बुजुर्गु मनखि हमेस गौं कि भलाई खातिर काम करदु च।",
        "u bujurgu manakhi hames gauṃ ki bhalāī khātir kām karadu ch.",
        "u bu-jur-gu man-khi ha-mes gaun ki bha-la-i kha-tir kam kar-du ch",
        "उ बुजुर्गु मनखि=वह बुजुर्ग व्यक्ति | हमेस गौं कि भलाई खातिर=भलाई के लिए | काम करदु च=काम करता है",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "वह लड़की अपनी दादी को देखकर बहुत जोर से हँसती है।",
        "सी नौनी अपणि दादी तैं देखिक भौत जोर से हँसदि च।",
        "sī naunī apaṇi dādī taiṃ dekhik bhaut jor se ha~sadī ch.",
        "si nau-ni ap-ni da-di tain de-khik bhaut jor se han-sdi ch",
        "सी नौनी=वह लड़की | अपणि दादी तैं देखिक=दादी को देखकर | भौत जोर से हँसदि च=हँसती है",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसने अपने बुजुर्ग माता-पिता की सेवा में कभी कोई कमी नहीं छोड़ी।",
        "वैन अपणा बुजुर्गा मा-बुबा कि सेवा मा कभि क्यै कमि नि छोड़ि।",
        "vain apaṇā bujurgā mā-bubā ki sevā mā kabhi kyai kami ni chhoṛi.",
        "vain ap-na bu-jur-ga ma bu-ba ki se-wa ma ka-bhi kyai ka-mi ni chho-di",
        "वैन=उसने | अपणा बुजुर्गा मा-बुबा कि सेवा मा=माता-पिता की सेवा में | कमि नि छोड़ि=कमी नहीं छोड़ी",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसको अपने दादा जी की पुरानी बातें हमेशा याद आती हैं।",
        "वैतै अपणा दादा जी कि पुरोणि बात हमेस याद औन्दिन।",
        "vaitai apaṇā dādā jī ki puroṇi bāt hames yād aundin.",
        "vai-tai ap-na da-da ji ki pu-ro-ni bat ha-mes yad aun-din",
        "वैतै=उसको | अपणा दादा जी कि पुरोणि बात=दादा जी की पुरानी बातें | हमेस याद औन्दिन=याद आती हैं",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसका परिवार गाँव में अपनी ईमानदारी और नेकनीयती के लिए जाना जाता है।",
        "वेकु कुटुम गौं मा अपणि ईमानदारी अर नेकि खातिर जाण्यु जान्दु।",
        "veku kuṭum gauṃ mā apaṇi īmānadārī ar neki khātir jāṇyu jāndu.",
        "ve-ku ku-tum gaun ma ap-ni i-man-da-ri ar ne-ki kha-tir jan-yu jan-du",
        "वेकु कुटुम=उसका परिवार | गौं मा=गाँव में | ईमानदारी अर नेकि खातिर=ईमानदारी के लिए | जाण्यु जान्दु=जाना जाता है",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसकी चाची जी शाम के समय गोशाला में गाय की सेवा करती हैं।",
        "वेकि काकी जी ब्याली का वखत गौठ मा गौ कि सेवा करदिन।",
        "veki kākī jī byālī kā vakhat gauṭh mā gau ki sevā karadin.",
        "ve-ki ka-ki ji bya-li ka va-khat gauth ma gau ki se-wa kar-din",
        "वेकि काकी जी=उसकी चाची जी | ब्याली का वखत=शाम के समय | गौठ मा=गोशाला में | सेवा करदिन=सेवा करती हैं",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसके पिता जी गाँव की चौपाल में बैठकर सबको अच्छी सलाह देते हैं।",
        "वेका बुबा जी गौं कि चौपाळ मा बैठिक सबतैं अच्छि सीख दिन्दा छन।",
        "vekā bubā jī gauṃ ki chaupāḷ mā baiṭhik sabataiṃ acchi sīkh dindā chhan.",
        "ve-ka bu-ba ji gaun ki chau-pal ma bai-thik sab-tain ach-chi sikh din-da chhan",
        "वेका बुबा जी=उसके पिता जी | चौपाळ मा बैठिक=चौपाल में बैठकर | अच्छि सीख दिन्दा छन=सलाह देते हैं",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उससे परिवार की छोटी लड़की दूर जाने पर बहुत रोने लगी।",
        "वेबटि कुटुम कि नानि नौनी दूर जाण पर भौत रौण बैठि।",
        "vebaṭi kuṭum ki nāni naunī dūr jāṇ par bhaut rauṇ baiṭhi.",
        "ve-ba-ti ku-tum ki na-ni nau-ni dur jan par bhaut raun bai-thi",
        "वेबटि=उससे | नानि नौनी=छोटी लड़की | दूर जाण पर=दूर जाने पर | भौत रौण बैठि=रोने लगी",
        [],
        "MORPH-PRON-3SG-REM"
    ),

    # 8. MORPH-PRON-3PL-PROX (8 pairs)
    (
        "ये बुजुर्ग लोग गाँव की शांति और खुशहाली के लिए रोज प्रार्थना करते हैं।",
        "ये बुजुर्गा गौं कि शांति अर सुख खातिर रोज पूजा करदा छन।",
        "ye bujurgā gauṃ ki shāṃti ar sukh khātir roj pūjā karadā chhan.",
        "ye bu-jur-ga gaun ki shan-ti ar sukh kha-tir roj pu-ja kar-da chhan",
        "ये बुजुर्गा=ये बुजुर्ग लोग | गौं कि शांति खातिर=शांति के लिए | रोज पूजा करदा छन=प्रार्थना करते हैं",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इन्होंने अपने पूरे परिवार को बहुत प्रेम और त्याग से पाला-पोसा है।",
        "इनूंन अपणा पुर कुटुम तैं भौत मया अर त्याग से पालि।",
        "inūṃna apaṇā pur kuṭum taiṃ bhaut mayā ar tyāg se pāli.",
        "i-nun ap-na pur ku-tum tain bhaut ma-ya ar tyag se pa-li",
        "इनूंन=इन्होंने | अपणा पुर कुटुम तैं=पूरे परिवार को | भौत मया से पालि=पाला-पोसा है",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनको अपने माता-पिता के आशीर्वाद से जीवन में बहुत बड़ी सफलता मिली।",
        "इन्तैं अपणा मा-बुबा का आशीष से जिंदगी मा ठुलि सफलता मिली।",
        "intaiṃ apaṇā mā-bubā kā āshīṣ se jiṃdagī mā ṭhuli saphalatā milī.",
        "in-tain ap-na ma bu-ba ka a-shish se jin-da-gi ma thu-li sa-phal-ta mi-li",
        "इन्तैं=इनको | मा-बुबा का आशीष से=माता-पिता के आशीर्वाद से | सफलता मिली=सफलता मिली",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनका परिवार हर साल बद्रीनाथ धाम की यात्रा पर श्रद्धापूर्वक जाता है।",
        "इनुकु कुटुम हर साल बद्रीनाथ धाम कि जात्रा पर सरधा से जान्दु च।",
        "inuku kuṭum har sāl badrīnāth dhām ki jātrā par saradhā se jāndu ch.",
        "i-nu-ku ku-tum har sal bad-ri-nath dham ki jat-ra par sar-dha se jan-du ch",
        "इनुकु कुटुम=इनका परिवार | बद्रीनाथ धाम कि जात्रा पर=यात्रा पर | सरधा से जान्दु च=जाता है",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनकी दादी जी हर शाम को बच्चों को पुरानी लोककथाएं सुनाती हैं।",
        "इनुकि दादी जी हर ब्याली नौनों तैं पुरोणि कथा सुणौन्दिन।",
        "inuki dādī jī har byālī naunoṃ taiṃ puroṇi kathā suṇaundin.",
        "i-nu-ki da-di ji har bya-li nau-non tain pu-ro-ni ka-tha su-naun-din",
        "इनुकि दादी जी=इनकी दादी जी | हर ब्याली=हर शाम | नौनों तैं=बच्चों को | पुरोणि कथा सुणौन्दिन=कथा सुनाती हैं",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनकी चाची जी गाँव के स्कूल में बच्चों को अच्छी शिक्षा देती हैं।",
        "इनुकि काकी जी गौं का स्कूल मा नौनों तैं अच्छि सिख्या दिन्दिन।",
        "inuki kākī jī gauṃ kā skūl mā naunoṃ taiṃ acchi sikhyā dindin.",
        "i-nu-ki ka-ki ji gaun ka skul ma nau-non tain ach-chi sik-hya din-din",
        "इनुकि काकी जी=इनकी चाची जी | स्कूल मा=स्कूल में | अच्छि सिख्या दिन्दिन=शिक्षा देती हैं",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनसे गाँव के सभी लोग संकट के समय सही सलाह और मदद मांगते हैं।",
        "इनुबटि गौं का सब मनखि दुःख का वखत मदद अर सलाह मंगदा छन।",
        "inubaṭi gauṃ kā sab manakhi duḥkh kā vakhat madad ar salāh maṃgadā chhan.",
        "i-nu-ba-ti gaun ka sab man-khi dukh ka va-khat ma-dad ar sa-lah man-gda chhan",
        "इनुबटि=इनसे | गौं का सब मनखि=गाँव के सभी लोग | मदद अर सलाह मंगदा छन=मदद मांगते हैं",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनमें अपने गाँव और परिवार के प्रति अगाध प्रेम और निष्ठा है।",
        "इनुमा अपणा गौं अर कुटुम प्रति भौत मया अर निष्ठा च।",
        "inumā apaṇā gauṃ ar kuṭum prati bhaut mayā ar niṣṭhā ch.",
        "i-nu-ma ap-na gaun ar ku-tum pra-ti bhaut ma-ya ar nish-tha ch",
        "इनुमा=इनमें | गौं अर कुटुम प्रति=गाँव और परिवार के प्रति | भौत मया अर निष्ठा च=निष्ठा है",
        [],
        "MORPH-PRON-3PL-PROX"
    ),

    # 9. MORPH-PRON-3PL-REM (8 pairs)
    (
        "वे बुजुर्ग लोग सुबह सवेरे मंदिर में जाकर ईश्वर का भजन करते हैं।",
        "वे बुजुर्गा सबेर-सबेर मंदर मा जाइक भगवान कु भजन करदा छन।",
        "ve bujurgā saber-saber maṃdar mā jāik bhagavān ku bhajan karadā chhan.",
        "ve bu-jur-ga sa-ber sa-ber man-dar ma jaik bha-gwan ku bha-jan kar-da chhan",
        "वे बुजुर्गा=वे बुजुर्ग लोग | मंदर मा जाइक=मंदिर में जाकर | भगवान कु भजन करदा छन=भजन करते हैं",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उन्होंने अपनी समधिन के साथ बैठकर परिवार के शुभ कार्यों पर चर्चा की।",
        "उनूंन अपणि संधिण दगड़ि बैठिक कुटुम का काज पर बात करि।",
        "unūṃna apaṇi saṃdhiṇ dagaṛi baiṭhik kuṭum kā kāj par bāt kari.",
        "u-nun ap-ni san-dhin da-gdi bai-thik ku-tum ka kaj par bat ka-ri",
        "उनूंन=उन्होंने | अपणि संधिण दगड़ि=समधिन के साथ | बैठिक=बैठकर | बात करि=चर्चा की",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनको अपने बुजुर्गों की हर सीख हमेशा अपने जीवन में याद रहती है।",
        "उनतैं अपणा बुजुर्गां कि हर सीख हमेस जिंदगी मा याद रौन्दि।",
        "unataiṃ apaṇā bujurgāṃ ki har sīkh hames jiṃdagī mā yād raundi.",
        "un-tain ap-na bu-jur-gan ki har sikh ha-mes jin-da-gi ma yad raun-di",
        "उनतैं=उनको | बुजुर्गां कि हर सीख=हर सीख | हमेस जिंदगी मा याद रौन्दि=याद रहती है",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनका परिवार पूरे इलाके में अपनी शालीनता और संस्कार के लिए प्रसिद्ध है।",
        "उनुकु कुटुम पुर इलाका मा अपणि नेकि अर संसकार खातिर प्रसिद्ध च।",
        "unuku kuṭum pur ilākā mā apaṇi neki ar saṃsakār khātir prasiddh ch.",
        "u-nu-ku ku-tum pur i-la-ka ma ap-ni ne-ki ar san-ska-r kha-tir pra-sid-dh ch",
        "उनुकु कुटुम=उनका परिवार | पुर इलाका मा=पूरे इलाके में | प्रसिद्ध च=प्रसिद्ध है",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनकी दादी जी सुबह पूजा करके सभी बच्चों को मीठा प्रसाद बांटती हैं।",
        "उनुकि दादी जी सबेर पूजा करिक सब नौनों तैं प्रसाद बांटदिन।",
        "unuki dādī jī saber pūjā karik sab naunoṃ taiṃ prasād bāṃṭadin.",
        "u-nu-ki da-di ji sa-ber pu-ja ka-rik sab nau-non tain pra-sad ban-ta-din",
        "उनुकि दादी जी=उनकी दादी जी | सब नौनों तैं प्रसाद बांटदिन=प्रसाद बांटती हैं",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनकी चाची जी गाँव में रहकर सभी जरूरतमंद परिवारों की मदद करती हैं।",
        "उनुकि काकी जी गौं मा रैक सब जरूरतमंद कुटुमों कि मदद करदिन।",
        "unuki kākī jī gauṃ mā raik sab jarūratamaṃd kuṭumoṃ ki madad karadin.",
        "u-nu-ki ka-ki ji gaun ma raik sab ja-ru-rat-mand ku-tu-mon ki ma-dad kar-din",
        "उनुकि काकी जी=उनकी चाची जी | गौं मा रैक=गाँव में रहकर | मदद करदिन=मदद करती हैं",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनसे गाँव के सभी लोग अपने बुजुर्गों की तरह गहरा आदर करते हैं।",
        "उनुबटि गौं का सब मनखि अपणा बुजुर्गां चन गहिरु आदर करदा छन।",
        "unubaṭi gauṃ kā sab manakhi apaṇā bujurgāṃ chan gahiru ādar karadā chhan.",
        "u-nu-ba-ti gaun ka sab man-khi ap-na bu-jur-gan chan ga-hi-ru a-dar kar-da chhan",
        "उनुबटि=उनसे | गौं का सब मनखि=गाँव के सभी लोग | गहिरु आदर करदा छन=आदर करते हैं",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनमें परिवार की एकता और मान-मर्यादा के प्रति बहुत गहरी निष्ठा है।",
        "उनुमा कुटुम कि एकता अर मरजादा खातिर भौत गहिरि निष्ठा च।",
        "unumā kuṭum ki ekatā ar marajādā khātir bhaut gahiri niṣṭhā ch.",
        "u-nu-ma ku-tum ki ek-ta ar mar-ja-da kha-tir bhaut ga-hi-ri nish-tha ch",
        "उनुमा=उनमें | कुटुम कि एकता खातिर=परिवार की एकता के लिए | निष्ठा च=निष्ठा है",
        [],
        "MORPH-PRON-3PL-REM"
    ),

    # 10. MORPH-PRON-REFL (4 pairs) & MORPH-PRON-REL (4 pairs)
    (
        "दादा जी खुद चलकर रोज सुबह मंदिर में भगवान के दर्शन करते हैं।",
        "दादा जी अपु हिंडिक रोज सबेर मंदर मा भगवान का दर्सन करदा छन।",
        "dādā jī apu hiṃḍik roj saber maṃdar mā bhagavān kā darsan karadā chhan.",
        "da-da ji a-pu hin-dik roj sa-ber man-dar ma bha-gwan ka dar-san kar-da chhan",
        "दादा जी=दादा जी | अपु हिंडिक=खुद चलकर | रोज सबेर=रोज सुबह | दर्सन करदा छन=दर्शन करते हैं",
        [],
        "MORPH-PRON-REFL"
    ),
    (
        "बड़ा भाई अपने परिवार की भलाई के लिए दिन-रात मेहनत करता है।",
        "दाजु अपणा कुटुम कि भलाई खातिर दिन-रात मेहनत करदु च।",
        "dāju apaṇā kuṭum ki bhalāī khātir din-rāt mehanat karadu ch.",
        "da-ju ap-na ku-tum ki bha-la-i kha-tir din rat meh-nat kar-du ch",
        "दाजु=बड़ा भाई | अपणा कुटुम कि भलाई खातिर=परिवार की भलाई के लिए | मेहनत करदु च=मेहनत करता है",
        [],
        "MORPH-PRON-REFL"
    ),
    (
        "दादी जी अपनी पुरानी संदूक में पूजा की सामग्री संभालकर रखती हैं।",
        "दादी जी अपणि पुरोणि संदूक मा पूजा कि सामग्री संभालिक रखदिन।",
        "dādī jī apaṇi puroṇi saṃdūk mā pūjā ki sāmagrī saṃbhālik rakhadin.",
        "da-di ji ap-ni pu-ro-ni san-duk ma pu-ja ki sa-mag-ri sam-bha-lik rakh-din",
        "दादी जी=दादी जी | अपणि पुरोणि संदूक मा=अपनी पुरानी संदूक में | संभालिक रखदिन=संभालकर रखती हैं",
        [],
        "MORPH-PRON-REFL"
    ),
    (
        "पिता जी अपने सभी बच्चों को ईमानदारी और सच्चाई का मार्ग सिखाते हैं।",
        "बुबा जी अपणा सब नौनों तैं ईमानदारी अर सच्चाई कु बाटो सिखौन्दा छन।",
        "bubā jī apaṇā sab naunoṃ taiṃ īmānadārī ar sachāī ku bāṭo sikhaundā chhan.",
        "bu-ba ji ap-na sab nau-non tain i-man-da-ri ar sach-chai ku ba-to si-khaun-da chhan",
        "बुबा जी=पिता जी | अपणा सब नौनों तैं=अपने सभी बच्चों को | बाटो सिखौन्दा छन=मार्ग सिखाते हैं",
        [],
        "MORPH-PRON-REFL"
    ),
    (
        "जो बुजुर्ग व्यक्ति परिवार को बांधकर रखता है, उसका सब आदर करते हैं।",
        "जु बुजुर्गु मनखि कुटुम तैं बांदिक रखदु च, वैकु सब आदर करदा छन।",
        "ju bujurgu manakhi kuṭum taiṃ bāṃdik rakhadu ch, vaiku sab ādar karadā chhan.",
        "ju bu-jur-gu man-khi ku-tum tain ban-dik rakh-du ch vai-ku sab a-dar kar-da chhan",
        "जु बुजुर्गु मनखि=जो बुजुर्ग व्यक्ति | कुटुम तैं बांदिक रखदु च=परिवार को बांधकर रखता है | वैकु सब आदर करदा छन=उसका सब आदर करते हैं",
        [],
        "MORPH-PRON-REL"
    ),
    (
        "जिसने अपने माता-पिता का दिल से सम्मान किया, उसको हमेशा शांति मिली।",
        "जैन अपणा मा-बुबा कु मन से आदर करि, वैतैं हमेस शांति मिली।",
        "jain apaṇā mā-bubā ku man se ādar kari, vaitaiṃ hames shāṃti milī.",
        "jain ap-na ma bu-ba ku man se a-dar ka-ri vai-tain ha-mes shan-ti mi-li",
        "जैन=जिसने | अपणा मा-बुबा कु आदर करि=माता-पिता का सम्मान किया | वैतैं शांति मिली=उसको शांति मिली",
        [],
        "MORPH-PRON-REL"
    ),
    (
        "जिसको अपने परिवार के बुजुर्गों का सच्चा आशीर्वाद मिला, वह कभी नहीं भटका।",
        "जैतैं अपणा बुजुर्गां कु साच्यु आशीष मिलि, उ कभि नि भटकि।",
        "jaitaiṃ apaṇā bujurgāṃ ku sācyu āshīṣ mili, u kabhi ni bhaṭaki.",
        "jai-tain ap-na bu-jur-gan ku sa-cyu a-shish mi-li u ka-bhi ni bhat-ki",
        "जैतैं=जिसको | साच्यु आशीष मिलि=सच्चा आशीर्वाद मिला | उ कभि नि भटकि=वह कभी नहीं भटका",
        [],
        "MORPH-PRON-REL"
    ),
    (
        "जिसका परिवार हमेशा एकता से रहता है, उसका घर बहुत खुशहाल रहता है।",
        "जैकु कुटुम हमेस एकता से रौन्दु च, वेकु घौर भौत सुखी रौन्दु।",
        "jaiku kuṭum hames ekatā se raundu ch, veku ghaur bhaut sukhī raundu.",
        "jai-ku ku-tum ha-mes ek-ta se raun-du ch ve-ku ghaur bhaut su-khi raun-du",
        "जैकु कुटुम=जिसका परिवार | एकता से रौन्दु च=एकता से रहता है | वेकु घौर सुखी रौन्दु=उसका घर खुशहाल रहता है",
        [],
        "MORPH-PRON-REL"
    )
]

# 80 pairs for C-PRONOUN-PARADIGM-DRILL-03
# domain: agriculture_livestock, register: child_directed, length: short_3_6
# construction: pronoun_paradigm_drill (All 10 MORPH-PRON-* paradigms)
DATA_C2 = [
    # 1. MORPH-PRON-1SG (8 pairs)
    (
        "मैं गोठ में गाय दुहता हूँ।",
        "मि गौठ मा गौ दुहन्दौं।",
        "mi gauṭh mā gau duhandauṃ.",
        "mi gauth ma gau du-han-daun",
        "मि=मैं | गौठ मा=गोशाला में | गौ दुहन्दौं=गाय दुहता हूँ",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मैंने बछड़े को हरी घास दी।",
        "मैन पाड़ु तैं हरयु गास दी।",
        "main pāṛu taiṃ haryu gās dī.",
        "main pa-du tain har-yu gas di",
        "मैन=मैंने | पाड़ु तैं=बछड़े को | हरयु गास दी=हरी घास दी",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मुझे ताजा दूध बहुत भाता है।",
        "म्यथैं तातु दूध भौत भान्दु।",
        "myathaiṃ tātu dūdh bhaut bhāndu.",
        "mya-thain ta-tu dudh bhaut bhan-du",
        "म्यथैं=मुझे | तातु दूध=ताजा दूध | भौत भान्दु=बहुत भाता है",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मेरा घोड़ा सीढ़ीदार खेत में दौड़ा।",
        "म्यर घोड़ु सारि मा भागी।",
        "myar ghoṛu sāri mā bhāgī.",
        "myar gho-du sa-ri ma bha-gi",
        "म्यर=मेरा | घोड़ु=घोड़ा | सारि मा=खेत में | भागी=दौड़ा",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मेरी भैंस मीठा दूध देती है।",
        "म्यरी भैंस मीठु दूध दिन्दी।",
        "myarī bhaiṃs mīṭhu dūdh dindī.",
        "mya-ri bhains mi-thu dudh din-di",
        "म्यरी भैंस=मेरी भैंस | मीठु दूध=मीठा दूध | दिन्दी=देती है",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मेरे बैल उकाल पर चढ़ते हैं।",
        "म्यरा बळद उकाल पर चड़दान्।",
        "myarā baḷad ukāl par chaṛadān.",
        "mya-ra ba-lad u-kal par chad-dan",
        "म्यरा बळद=मेरे बैल | उकाल पर=उकाल पर | चड़दान्=चढ़ते हैं",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मुझसे छोटी मुर्गी नहीं डरती।",
        "म्यर बटि नानि कुखड़ि नि डरदि।",
        "myar baṭi nāni kukhaṛi ni ḍaradi.",
        "myar ba-ti na-ni kukh-di ni dar-di",
        "म्यर बटि=मुझसे | नानि कुखड़ि=छोटी मुर्गी | नि डरदि=नहीं डरती",
        [],
        "MORPH-PRON-1SG"
    ),
    (
        "मुझमें बकरी चराने की हिम्मत है।",
        "म्यर मा बाखरि चरौण कि हिम्मत।",
        "myar mā bākharī charauṇ ki himmat.",
        "myar ma ba-kh-ri cha-raun ki him-mat",
        "म्यर मा=मुझमें | बाखरि चरौण कि=बकरी चराने की | हिम्मत=हिम्मत",
        [],
        "MORPH-PRON-1SG"
    ),

    # 2. MORPH-PRON-1PL (8 pairs)
    (
        "हम सब खेत में बीज बोएँगे।",
        "हम सब सारि मा बीज बोळा।",
        "ham sab sāri mā bīj boḷā.",
        "ham sab sa-ri ma bij bo-la",
        "हम सब=हम सब | सारि मा=खेत में | बीज बोळा=बीज बोएँगे",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमने मेमने को पानी पिलाया।",
        "हमन लौटू तैं पाणी प्याई।",
        "haman lauṭū taiṃ pāṇī pyāī.",
        "ha-man lau-tu tain pa-ni pya-i",
        "हमन=हमने | लौटू तैं=मेमने को | पाणी प्याई=पानी पिलाया",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमको खेत से ताजी सब्जी मिली।",
        "हमतैं सारि बटि नयि तरकारी।",
        "hamataiṃ sāri baṭi nayi tarakārī.",
        "ham-tain sa-ri ba-ti na-yi tar-ka-ri",
        "हमतैं=हमको | सारि बटि=खेत से | नयि तरकारी=ताजी सब्जी",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमारी बछिया उन्दार की तरफ भागी।",
        "हमारि बाछि उन्दार का तरफ भागी।",
        "hamāri bāchhi undār kā taraph bhāgī.",
        "ha-ma-ri ba-chhi un-dar ka ta-raph bha-gi",
        "हमारि बाछि=हमारी बछिया | उन्दार का तरफ=उन्दार की तरफ | भागी=भागी",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमारी बकरी हरी पत्तियां खाती है।",
        "हमारि बाखरि हरया पात खान्दि।",
        "hamāri bākharī haryā pāt khāndi.",
        "ha-ma-ri ba-kh-ri har-ya pat khan-di",
        "हमारि बाखरि=हमारी बकरी | हरया पात=हरी पत्तियां | खान्दि=खाती है",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमारे घोड़े मैदान में दौड़ने लगे।",
        "हमार घोड़ा मैदोन मा दौड़ण बैठिन।",
        "hamār ghoṛā maidon mā dauṛaṇ baiṭhin.",
        "ha-mar gho-da mai-don ma dau-dan bai-thin",
        "हमार घोड़ा=हमारे घोड़े | मैदोन मा=मैदान में | दौड़ण बैठिन=दौड़ने लगे",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हमसे बिल्ली डरकर नहीं भागी।",
        "हमार बटि बिलाळ डरिक नि।",
        "hamār baṭi bilāḷ ḍarik ni.",
        "ha-mar ba-ti bi-lal da-rik ni",
        "हमार बटि=हमसे | बिलाळ=बिल्ली | डरिक नि=डरकर नहीं भागी",
        [],
        "MORPH-PRON-1PL"
    ),
    (
        "हममें फसल की रखवाली का जिम्मा।",
        "हमार मा फसळ कि रखवाळि।",
        "hamār mā phasaḷ ki rakhavāḷi.",
        "ha-mar ma pha-sal ki rakh-wa-li",
        "हमार मा=हममें | फसळ कि रखवाळि=फसल की रखवाली",
        [],
        "MORPH-PRON-1PL"
    ),

    # 3. MORPH-PRON-2SG (8 pairs)
    (
        "तू छोटी भेड़ को प्यार से सहला।",
        "तू नानि भेड़ तैं मया से सहला।",
        "tū nāni bheṛ taiṃ mayā se sahalā.",
        "tu na-ni bhed tain ma-ya se sah-la",
        "तू=तू | नानि भेड़ तैं=छोटी भेड़ को | मया से सहला=प्यार से सहला",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तूने गाय को रोटी खिलाई?",
        "त्वैन गौ तैं रोटि खुवै?",
        "tvain gau taiṃ roṭi khuvai?",
        "twain gau tain ro-ti khu-wai",
        "त्वैन=तूने | गौ तैं=गाय को | रोटि खुवै=रोटी खिलाई",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तुझे ताजा दूध पीना है?",
        "त्वैथैं तातु दूध पीण च?",
        "tvaithaiṃ tātu dūdh pīṇ ch?",
        "twai-thain ta-tu dudh pin ch",
        "त्वैथैं=तुझे | तातु दूध=ताजा दूध | पीण च=पीना है",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तेरा कुत्ता बहुत सुंदर दिखता है।",
        "त्यर कुकुर भौत सुघर दिखन्दु।",
        "tyar kukur bhaut sughar dikhandu.",
        "tyar ku-kur bhaut su-ghar di-khan-du",
        "त्यर कुकुर=तेरा कुत्ता | भौत सुघर दिखन्दु=बहुत सुंदर दिखता है",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तेरी बकरी खेत में चरती है।",
        "त्यरि बाखरि सारि मा चरिदि।",
        "tyari bākharī sāri mā charidi.",
        "tya-ri ba-kh-ri sa-ri ma cha-ri-di",
        "त्यरि बाखरि=तेरी बकरी | सारि मा=खेत में | चरिदि=चरती है",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तेरे बैल घास चरते हैं।",
        "त्यारा बळद गास चरदा छन।",
        "tyārā baḷad gās charadā chhan.",
        "tya-ra ba-lad gas char-da chhan",
        "त्यारा बळद=तेरे बैल | गास चरदा छन=घास चरते हैं",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तुझसे गाय कभी नहीं डरती।",
        "त्यार बटि गौ कभि नि।",
        "tyār baṭi gau kabhi ni.",
        "tyar ba-ti gau ka-bhi ni",
        "त्यार बटि=तुझसे | गौ=गाय | कभि नि=कभी नहीं डरती",
        [],
        "MORPH-PRON-2SG"
    ),
    (
        "तू गोठ में बहुत खुश छै।",
        "तू गौठ मा भौत खुश छै।",
        "tū gauṭh mā bhaut khush chhai.",
        "tu gauth ma bhaut khush chhai",
        "तू=तू | गौठ मा=गोशाला में | भौत खुश छै=बहुत खुश है",
        [],
        "MORPH-PRON-2SG"
    ),

    # 4. MORPH-PRON-2PL (8 pairs)
    (
        "तुम सब बिल्ली को दूध पिलाओ।",
        "तुम सब बिलाळ तैं दूध प्यवा।",
        "tum sab bilāḷ taiṃ dūdh pyavā.",
        "tum sab bi-lal tain dudh pya-wa",
        "तुम सब=तुम सब | बिलाळ तैं=बिल्ली को | दूध प्यवा=दूध पिलाओ",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुमने गाय का दूध निकाला?",
        "तुमन गौ कु दूध दुहि?",
        "tuman gau ku dūdh duhi?",
        "tu-man gau ku dudh du-hi",
        "तुमन=तुमने | गौ कु दूध=गाय का दूध | दुहि=निकाला",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुमको खेत में जाना पसंद है?",
        "तुमतैं सारि जाण पसन्द च?",
        "tumataiṃ sāri jāṇ pasand ch?",
        "tum-tain sa-ri jan pa-sand ch",
        "तुमतैं=तुमको | सारि जाण=खेत में जाना | पसन्द च=पसंद है",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुम्हारा तोता बोलता रहता है।",
        "तुमारु सुवा बोलदु रौन्दु च।",
        "tumāru suvā boladu raundu ch.",
        "tu-ma-ru su-wa bol-du raun-du ch",
        "तुमारु सुवा=तुम्हारा तोता | बोलदु रौन्दु च=बोलता रहता है",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुम्हारी बकरी उकाल पर चढ़ती है।",
        "तुमारी बाखरि उकाल पर चड़दि।",
        "tumārī bākharī ukāl par chaṛadi.",
        "tu-ma-ri ba-kh-ri u-kal par chad-di",
        "तुमारी बाखरि=तुम्हारी बकरी | उकाल पर=उकाल पर | चड़दि=चढ़ती है",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुम्हारे खच्चर बहुत मजबूत हैं।",
        "तुमारा खच्चर भौत तगड़ा छन।",
        "tumārā khaccar bhaut tagaṛā chhan.",
        "tu-ma-ra khach-char bhaut tag-da chhan",
        "तुमारा खच्चर=तुम्हारे खच्चर | भौत तगड़ा छन=बहुत मजबूत हैं",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुमसे बछड़ा बहुत प्यार करता।",
        "तुमर बटि बाछरु मया करदु।",
        "tumar baṭi bācharu mayā karadu.",
        "tu-mar ba-ti ba-chha-ru ma-ya kar-du",
        "तुमर बटि=तुमसे | बाछरु=बछड़ा | मया करदु=प्यार करता है",
        [],
        "MORPH-PRON-2PL"
    ),
    (
        "तुम सब गोठ में बैठो।",
        "तुम सब गौठ मा बैठा।",
        "tum sab gauṭh mā baiṭhā.",
        "tum sab gauth ma bai-tha",
        "तुम सब=तुम सब | गौठ मा=गोशाला में | बैठा=बैठो",
        [],
        "MORPH-PRON-2PL"
    ),

    # 5. MORPH-PRON-HON (8 pairs)
    (
        "आप पक्षी को दाना खिलाइए।",
        "आप चखुळि तैं दाणा खुवावा।",
        "āp chakhuḷi taiṃ dāṇā khuvāvā.",
        "ap cha-khu-li tain da-na khu-wa-wa",
        "आप=आप | चखुळि तैं=पक्षी को | दाणा खुवावा=दाना खिलाइए",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपने गाय की रस्सी खोली?",
        "आपन गौ कि बांदि खोली?",
        "āpan gau ki bāṃdi kholī?",
        "a-pan gau ki ban-di kho-li",
        "आपन=आपने | गौ कि बांदि=गाय की रस्सी | खोली=खोली",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपको खेत में टहलना अच्छा लगता?",
        "आपतैं सारि हिंडण भलु लगदु?",
        "āpataiṃ sāri hiṃḍaṇ bhalu lagadu?",
        "ap-tain sa-ri hin-dan bha-lu lag-du",
        "आपतैं=आपको | सारि हिंडण=खेत में टहलना | भलु लगदु=अच्छा लगता",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपका घोड़ा बहुत तेज दौड़ता।",
        "आपकु घोड़ु भौत तेजु भागदु।",
        "āpaku ghoṛu bhaut teju bhāgadu.",
        "ap-ku gho-du bhaut te-ju bhag-du",
        "आपकु घोड़ु=आपका घोड़ा | भौत तेजु भागदु=बहुत तेज दौड़ता",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपकी गाय बहुत सीधी है।",
        "आपकी गौ भौत सीधि च।",
        "āpakī gau bhaut sīdhi ch.",
        "ap-ki gau bhaut si-dhi ch",
        "आपकी गौ=आपकी गाय | भौत सीधि च=बहुत सीधी है",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपके बैल खेत में हैं।",
        "आपका बळद सारि मा छन।",
        "āpakā baḷad sāri mā chhan.",
        "ap-ka ba-lad sa-ri ma chhan",
        "आपका बळद=आपके बैल | सारि मा छन=खेत में हैं",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आपसे बछड़ा डरता नहीं है।",
        "आपबटि बाछरु डरदु नि च।",
        "āpabaṭi bācharu ḍaradu ni ch.",
        "ap-ba-ti ba-chha-ru dar-du ni ch",
        "आपबटि=आपसे | बाछरु=बछड़ा | डरदु नि च=डरता नहीं है",
        [],
        "MORPH-PRON-HON"
    ),
    (
        "आप गोठ में आइए जी।",
        "आप गौठ मा आया जी।",
        "āp gauṭh mā āyā jī.",
        "ap gauth ma a-ya ji",
        "आप=आप | गौठ मा=गोशाला में | आया जी=आइए जी",
        [],
        "MORPH-PRON-HON"
    ),

    # 6. MORPH-PRON-3SG-PROX (8 pairs)
    (
        "यह मेमना उछल-कूद करता है।",
        "यो लौटू उफळ-कूद करदु च।",
        "yo lauṭū uphaḷ-kūd karadu ch.",
        "yo lau-tu u-phal kud kar-du ch",
        "यो लौटू=यह मेमना | उफळ-कूद करदु च=उछल-कूद करता है",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "यह बकरी उन्दार में दौड़ती है।",
        "या बाखरि उन्दार मा भागदि।",
        "yā bākharī undār mā bhāgadi.",
        "ya ba-kh-ri un-dar ma bhag-di",
        "या बाखरि=यह बकरी | उन्दार मा=उन्दार में | भागदि=दौड़ती है",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसने सारा पानी पी लिया।",
        "यैन सब पाणी पी ली।",
        "yain sab pāṇī pī lī.",
        "yain sab pa-ni pi li",
        "यैन=इसने | सब पाणी=सारा पानी | पी ली=पी लिया",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसको ताजी हरी घास दो।",
        "यातै नयि हरयु गास द्या।",
        "yātai nayi haryu gās dyā.",
        "ya-tai na-yi har-yu gas dya",
        "यातै=इसको | नयि हरयु गास=ताजी हरी घास | द्या=दो",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसका पिल्ला बहुत छोटा है।",
        "येकु पिल्लु भौत नानु च।",
        "yeku pillu bhaut nānu ch.",
        "ye-ku pil-lu bhaut na-nu ch",
        "येकु पिल्लु=इसका पिल्ला | भौत नानु च=बहुत छोटा है",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसकी पूंछ बहुत लंबी है।",
        "येकि पूंछ भौत लम्बि च।",
        "yeki pūṃchh bhaut lambi ch.",
        "ye-ki punchh bhaut lam-bi ch",
        "येकि पूंछ=इसकी पूंछ | भौत लम्बि च=बहुत लंबी है",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इसके कान बहुत बड़े हैं।",
        "येका कान भौत ठुला छन।",
        "yekā kān bhaut ṭhulā chhan.",
        "ye-ka kan bhaut thu-la chhan",
        "येका कान=इसके कान | भौत ठुला छन=बहुत बड़े हैं",
        [],
        "MORPH-PRON-3SG-PROX"
    ),
    (
        "इससे धीरे-धीरे बात करो बेटा।",
        "येबटि बिस्तारै बात करा नौना।",
        "yebaṭi bistārai bāt karā naunā.",
        "ye-ba-ti bis-ta-rai bat ka-ra nau-na",
        "येबटि=इससे | बिस्तारै=धीरे-धीरे | बात करा=बात करो | नौना=बेटा",
        [],
        "MORPH-PRON-3SG-PROX"
    ),

    # 7. MORPH-PRON-3SG-REM (8 pairs)
    (
        "वह भैंसा तालाब में नहाता है।",
        "उ भैंसु खाळ मा नहौंदु च।",
        "u bhaiṃsu khāḷ mā nahaundu ch.",
        "u bhain-su khal ma na-haun-du ch",
        "उ भैंसु=वह भैंसा | खाळ मा=तालाब में | नहौंदु च=नहाता है",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "वह गाय दूध देती है।",
        "सी गौ दूध दिन्दी च।",
        "sī gau dūdh dindī ch.",
        "si gau dudh din-di ch",
        "सी गौ=वह गाय | दूध दिन्दी च=दूध देती है",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसने ताजी हरी घास खाई।",
        "वैन नयि हरयु गास खै।",
        "vain nayi haryu gās khai.",
        "vain na-yi har-yu gas khai",
        "वैन=उसने | नयि हरयु गास=ताजी हरी घास | खै=खाई",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसको ठंडा पानी पिला दो।",
        "वैतै ठंडु पाणी प्यवा द्या।",
        "vaitai ṭhaṃḍu pāṇī pyavā dyā.",
        "vai-tai than-du pa-ni pya-wa dya",
        "वैतै=उसको | ठंडु पाणी=ठंडा पानी | प्यवा द्या=पिला दो",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसका रंग बिल्कुल सफेद है।",
        "वेकु रंग बिल्कुल गोरु च।",
        "veku raṃg bilkul goru ch.",
        "ve-ku rang bil-kul go-ru ch",
        "वेकु रंग=उसका रंग | बिल्कुल गोरु च=सफेद है",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसकी सींगें बहुत तीखी हैं।",
        "वेकि सिंग भौत तीखि छन।",
        "veki siṃg bhaut tīkhi chhan.",
        "ve-ki sing bhaut ti-khi chhan",
        "वेकि सिंग=उसकी सींगें | भौत तीखि छन=बहुत तीखी हैं",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उसके पैर बहुत मजबूत हैं।",
        "वेका खुट्टा भौत मजबूत छन।",
        "vekā khuṭṭā bhaut majabūt chhan.",
        "ve-ka khut-ta bhaut maj-but chhan",
        "वेका खुट्टा=उसके पैर | भौत मजबूत छन=बहुत मजबूत हैं",
        [],
        "MORPH-PRON-3SG-REM"
    ),
    (
        "उससे दूर रहकर खेलो बच्ची।",
        "वेबटि दूर रैक खेला नौनी।",
        "vebaṭi dūr raik khelā naunī.",
        "ve-ba-ti dur raik khe-la nau-ni",
        "वेबटि=उससे | दूर रैक=दूर रहकर | खेला=खेलो | नौनी=बच्ची",
        [],
        "MORPH-PRON-3SG-REM"
    ),

    # 8. MORPH-PRON-3PL-PROX (8 pairs)
    (
        "ये पंछी डाल पर गाते हैं।",
        "ये चखुळा डाळ पर गौन्दा छन।",
        "ye chakhuḷā ḍāḷ par gaundā chhan.",
        "ye cha-khu-la dal par gaun-da chhan",
        "ये चखुळा=ये पंछी | डाळ पर=डाल पर | गौन्दा छन=गाते हैं",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इन्होंने सारा दाना खा लिया।",
        "इनूंन सब दाणा खै ली।",
        "inūṃna sab dāṇā khai lī.",
        "i-nun sab da-na khai li",
        "इनूंन=इन्होंने | सब दाणा=सारा दाना | खै ली=खा लिया",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनको गोठ के अंदर ले जाओ।",
        "इन्तैं गौठ का भीतर ल्यावा।",
        "intaiṃ gauṭh kā bhītar lyāvā.",
        "in-tain gauth ka bhi-tar lya-wa",
        "इन्तैं=इनको | गौठ का भीतर=गोशाला के अंदर | ल्यावा=ले जाओ",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनका मक्का यहाँ रखा है।",
        "इनुकु मुंगरि यख रख्यु च।",
        "inuku muṃgari yakh rakhyu ch.",
        "i-nu-ku mun-gri yakh rakh-yu ch",
        "इनुकु मुंगरि=इनका मक्का | यख रख्यु च=यहाँ रखा है",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनकी माँ खेत में चरती है।",
        "इनुकि ब्वै सारि मा चरिदि।",
        "inuki bwai sāri mā charidi.",
        "i-nu-ki bwai sa-ri ma cha-ri-di",
        "इनुकि ब्वै=इनकी माँ | सारि मा=खेत में | चरिदि=चरती है",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनके खुर बहुत साफ हैं।",
        "इनुका खुर भौत सफा छन।",
        "inukā khur bhaut saphā chhan.",
        "i-nu-ka khur bhaut sa-pha chhan",
        "इनुका खुर=इनके खुर | भौत सफा छन=बहुत साफ हैं",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनसे डरने की कोई जरूरत नहीं।",
        "इनुबटि डरणा कि जरूरत नि।",
        "inubaṭi ḍaraṇā ki jarūrat ni.",
        "i-nu-ba-ti dar-na ki ja-ru-rat ni",
        "इनुबटि=इनसे | डरणा कि=डरने की | जरूरत नि=जरूरत नहीं",
        [],
        "MORPH-PRON-3PL-PROX"
    ),
    (
        "इनमें बहुत भोलापन होता है।",
        "इनुमा भौत भोळपण हुन्दु च।",
        "inumā bhaut bhoḷapaṇ hundu ch.",
        "i-nu-ma bhaut bho-la-pan hun-du ch",
        "इनुमा=इनमें | भौत भोळपण=बहुत भोलापन | हुन्दु च=होता है",
        [],
        "MORPH-PRON-3PL-PROX"
    ),

    # 9. MORPH-PRON-3PL-REM (8 pairs)
    (
        "वे भेड़ें शाम को लौटती हैं।",
        "वे भेड़ी ब्याली लौटदिन।",
        "ve bheṛī byālī lauṭadin.",
        "ve bhe-di bya-li lau-t-din",
        "वे भेड़ी=वे भेड़ें | ब्याली=शाम को | लौटदिन=लौटती हैं",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उन्होंने सीढ़ीदार खेत में घास खाई।",
        "उनूंन सारि मा गास खाई।",
        "unūṃna sāri mā gās khāī.",
        "u-nun sa-ri ma gas khai",
        "उनूंन=उन्होंने | सारि मा=खेत में | गास खाई=घास खाई",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनको नदी किनारे पानी पिलाओ।",
        "उनतैं नदी कनि पाणी प्यवा।",
        "unataiṃ nadī kani pāṇī pyavā.",
        "un-tain na-di ka-ni pa-ni pya-wa",
        "उनतैं=उनको | नदी कनि=नदी किनारे | पाणी प्यवा=पानी पिलाओ",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनका मालिक गाँव का किसान है।",
        "उनुकु माळिक गौं कु किसान।",
        "unuku māḷik gauṃ ku kisān.",
        "u-nu-ku ma-lik gaun ku ki-san",
        "उनुकु माळिक=उनका मालिक | गौं कु किसान=गाँव का किसान है",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनकी घंटी दूर तक बजती है।",
        "उनुकि घंटी दूर तकि बज्दि।",
        "unuki ghaṃṭī dūr taki bajdi.",
        "u-nu-ki ghan-ti dur ta-ki baj-di",
        "उनुकि घंटी=उनकी घंटी | दूर तकि बज्दि=दूर तक बजती है",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनके गले में सुंदर माला है।",
        "उनुका गळा मा सुघर माळा।",
        "unukā gaḷā mā sughar māḷā.",
        "u-nu-ka ga-la ma su-ghar ma-la",
        "उनुका गळा मा=उनके गले में | सुघर माळा=सुंदर माला है",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनसे थोड़ा हटकर चलो बच्चे।",
        "उनुबटि थोड़ु हटिक हिंडा नौना।",
        "unubaṭi thoṛu haṭik hiṃḍā naunā.",
        "u-nu-ba-ti tho-du ha-tik hin-da nau-na",
        "उनुबटि=उनसे | थोड़ु हटिक=थोड़ा हटकर | हिंडा=चलो | नौना=बच्चे",
        [],
        "MORPH-PRON-3PL-REM"
    ),
    (
        "उनमें बहुत ताकत होती है।",
        "उनुमा भौत जोर हुन्दु च।",
        "unumā bhaut jor hundu ch.",
        "u-nu-ma bhaut jor hun-du ch",
        "उनुमा=उनमें | भौत जोर=बहुत ताकत | हुन्दु च=होती है",
        [],
        "MORPH-PRON-3PL-REM"
    ),

    # 10. MORPH-PRON-REFL (4 pairs) & MORPH-PRON-REL (4 pairs)
    (
        "बकरी खुद गोठ में आ गई।",
        "बाखरि अपु गौठ मा ऐ गे।",
        "bākharī apu gauṭh mā ai ge.",
        "ba-kh-ri a-pu gauth ma ai ge",
        "बाखरि=बकरी | अपु=खुद | गौठ मा ऐ गे=गोशाला में आ गई",
        [],
        "MORPH-PRON-REFL"
    ),
    (
        "लड़का अपना बछड़ा चराता है।",
        "नौनु अपणु बाछरु चरौंदु च।",
        "naunu apaṇu bācharu chalaundu ch.",
        "nau-nu ap-nu ba-chha-ru cha-laun-du ch",
        "नौनु=लड़का | अपणु बाछरु=अपना बछड़ा | चरौंदु च=चराता है",
        [],
        "MORPH-PRON-REFL"
    ),
    (
        "लड़की अपनी बकरी को सहलाती है।",
        "नौनी अपणि बाखरि तैं सहलौन्दि।",
        "naunī apaṇi bākharī taiṃ sahalaundi.",
        "nau-ni ap-ni ba-kh-ri tain sah-laun-di",
        "नौनी=लड़की | अपणि बाखरि तैं=अपनी बकरी को | सहलौन्दि=सहलाती है",
        [],
        "MORPH-PRON-REFL"
    ),
    (
        "बैल अपने खूंटे पर बंधे हैं।",
        "बळद अपणा खूंटा पर बंधी छन।",
        "baḷad apaṇā khūṃṭā par baṃdhī chhan.",
        "ba-lad ap-na khun-ta par ban-dhi chhan",
        "बळद=बैल | अपणा खूंटा पर=अपने खूंटे पर | बंधी छन=बंधे हैं",
        [],
        "MORPH-PRON-REFL"
    ),
    (
        "जो घोड़ा सफेद है, मेरा है।",
        "जु घोड़ु गोरु च, म्यर च।",
        "ju ghoṛu goru ch, myar ch.",
        "ju gho-du go-ru ch myar ch",
        "जु घोड़ु=जो घोड़ा | गोरु च=सफेद है | म्यर च=मेरा है",
        [],
        "MORPH-PRON-REL"
    ),
    (
        "जिसने हरी घास खाई, खुश है।",
        "जैन हरयु गास खै, खुश च।",
        "jain haryu gās khai, khush ch.",
        "jain har-yu gas khai khush ch",
        "जैन=जिसने | हरयु गास खै=हरी घास खाई | खुश च=खुश है",
        [],
        "MORPH-PRON-REL"
    ),
    (
        "जिसको ताजा पानी चाहिए, यहाँ आओ।",
        "जैतैं तातु पाणी चइन्द, यख आवा।",
        "jaitaiṃ tātu pāṇī chaïnd, yakh āvā.",
        "jai-tain ta-tu pa-ni chaind yakh a-wa",
        "जैतैं=जिसको | तातु पाणी चइन्द=पानी चाहिए | यख आवा=यहाँ आओ",
        [],
        "MORPH-PRON-REL"
    ),
    (
        "जिसका बछड़ा भागा, वह लड़का रोया।",
        "जैकु बाछरु भागी, उ नौनु रोयो।",
        "jaiku bācharu bhāgī, u naunu royo.",
        "jai-ku ba-chha-ru bha-gi u nau-nu ro-yo",
        "जैकु बाछरु भागी=जिसका बछड़ा भागा | उ नौनु रोयो=वह लड़का रोया",
        [],
        "MORPH-PRON-REL"
    )
]

def main():
    records = []
    seq = 1

    # 1. Process C-PRONOUN-PARADIGM-DRILL-02 (80 pairs)
    for hi, gbm, rom, pron, gloss, ents, morph_tag in DATA_C1:
        tier = "aap"
        if "2SG" in morph_tag:
            tier = "tu"
        elif "2PL" in morph_tag:
            tier = "tum"
        elif "1SG" in morph_tag or "1PL" in morph_tag:
            tier = "none"

        rec = {
            "id": f"V3-B27-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["personal_pronouns_core", morph_tag],
            "domain": "family",
            "register": "respectful_elder",
            "honorific_tier": tier,
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "medium",
            "source_rule": "personal_pronouns_core",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-PRONOUN-PARADIGM-DRILL-02",
            "batch_id": "B-27",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    # 2. Process C-PRONOUN-PARADIGM-DRILL-03 (80 pairs)
    for hi, gbm, rom, pron, gloss, ents, morph_tag in DATA_C2:
        tier = "none"
        if "HON" in morph_tag:
            tier = "aap"
        elif "2SG" in morph_tag:
            tier = "tu"
        elif "2PL" in morph_tag:
            tier = "tum"

        rec = {
            "id": f"V3-B27-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["personal_pronouns_core", morph_tag],
            "domain": "agriculture_livestock",
            "register": "child_directed",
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
            "cell_id": "C-PRONOUN-PARADIGM-DRILL-03",
            "batch_id": "B-27",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    out_path = Path("data/staging/v3_candidates/B-27.raw.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(records)} records to {out_path}")

if __name__ == "__main__":
    main()
