#!/usr/bin/env python3
"""
Builder for Batch B-14 (115 translation pairs).
Cells:
  - C-IMPERATIVE-AAP-POLITE-02 (45 pairs, medium_7_14, daily_conversation, respectful_elder, imperative_aap_polite in -यां)
  - C-PROHIBITIVE-MAT-01 (35 pairs, short_3_6, family, command, prohibitive_mat in मत)
  - C-PROHIBITIVE-MAT-02 (35 pairs, short_3_6, agriculture_livestock, child_directed, prohibitive_mat in मत)
"""

import json
from pathlib import Path

DATA_C1 = [
    # C-IMPERATIVE-AAP-POLITE-02: 45 pairs (medium_7_14, daily_conversation, respectful_elder, aap)
    ("बामण जी, आप आज हमारे घर भोजन के लिए आइए।", "बामण जी, आप आज म्यर घौर रोटि खणा आयां।", "bāmaṇ jī, āp āj myar ghaur roṭi khaṇā āyā~.", "ba-man ji, ap aj myar ghaur ro-ti kha-na a-yan", "बामण=बामण | जी=जी | आप=आप | आज=आज | म्यर=हमारे | घौर=घर | रोटि खणा=भोजन के लिए | आयां=आइए", []),
    ("धस्माना जी, आप धूप में थोड़ी देर आराम कीजिए।", "धस्माना जी, आप घाम मा छिन भर आराम कर्यां।", "dhasmānā jī, āp ghām mā chhin bhar ārām karyā~.", "dhas-ma-na ji, ap gham ma chhin bhar a-ram kar-yan", "धस्माना=धस्माना | जी=जी | आप=आप | घाम मा=धूप में | छिन भर=थोड़ी देर | आराम कर्यां=आराम कीजिए", [{"surface": "धस्माना", "type": "person", "copied_verbatim": True}]),
    ("नौटियाल जी, आप हमारे साथ चाय और पानी पीजिए।", "नौटियाल जी, आप हमूं दगड़ि चा अर पाणी प्यां।", "nauṭiyāl jī, āp hamū~ dagaṛi chā ar pāṇī pyā~.", "nau-ti-yal ji, ap ha-mun dag-di cha ar pa-ni pyan", "नौटियाल=नौटियाल | जी=जी | आप=आप | हमूं दगड़ि=हमारे साथ | चा=चाय | अर=और | पाणी=पानी | प्यां=पीजिए", [{"surface": "नौटियाल", "type": "person", "copied_verbatim": True}]),
    ("चौहान जी, आप इस विषय पर अपनी बात कहिए।", "चौहान जी, आप या बात पर अपुणी बात बोल्यां।", "chauhān jī, āp yā bāt par apuṇī bāt bolyā~.", "chau-han ji, ap ya bat par a-pu-ni bat bol-yan", "चौहान=चौहान | जी=जी | आप=आप | या बात पर=इस विषय पर | अपुणी=अपनी | बात बोल्यां=बात कहिए", [{"surface": "चौहान", "type": "person", "copied_verbatim": True}]),
    ("मामा जी, आप मुंबई से लौटकर गाँव जरूर आइए।", "मामा जी, आप मुंबई बटि बौड़िकि गौं जरूर आयां।", "māmā jī, āp muṃbaī baṭi bauṛiki gauṃ jarūr āyā~.", "ma-ma ji, ap mum-bai ba-ti baud-i-ki gaun ja-rur a-yan", "मामा=मामा | जी=जी | आप=आप | मुंबई बटि=मुंबई से | बौड़िकि=लौटकर | गौं=गाँव | जरूर आयां=जरूर आइए", [{"surface": "मुंबई", "type": "place", "copied_verbatim": True}]),
    ("काकी जी, आप आज जांच के लिए अस्पताल जाइए।", "काकी जी, आप आज जांच कु खातिर अस्पताल जायां।", "kākī jī, āp āj jā~ch ku khātir aspatāl jāyā~.", "ka-ki ji, ap aj janch ku kha-tir as-pa-tal ja-yan", "काकी=चाची | जी=जी | आप=आप | आज=आज | जांच कु खातिर=जांच के लिए | अस्पताल जायां=अस्पताल जाइए", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("दादा जी, आप बच्चों के साथ प्राथमिक स्कूल जाइए।", "दादा जी, आप नौनों दगड़ि प्राथमिक स्कूल जायां।", "dādā jī, āp naunõ dagaṛi prāthamik skūl jāyā~.", "da-da ji, ap nau-non dag-di pra-tha-mik school ja-yan", "दादा=दादा | जी=जी | आप=आप | नौनों दगड़ि=बच्चों के साथ | प्राथमिक स्कूल जायां=प्राथमिक स्कूल जाइए", [{"surface": "स्कूल", "type": "place", "copied_verbatim": True}]),
    ("प्रधान जी, आप गाँव की पंचायत में जरूर बैठिए।", "प्रधान जी, आप गौं की पंचायत मा जरूर बैठ्यां।", "pradhān jī, āp gauṃ kī paṃchāyat mā jarūr baiṭhyā~.", "pra-dhan ji, ap gaun ki pan-cha-yat ma ja-rur baith-yan", "प्रधान=प्रधान | जी=जी | आप=आप | गौं की=गाँव की | पंचायत मा=पंचायत में | जरूर बैठ्यां=जरूर बैठिए", []),
    ("सस्या जी, आप गरम चाय पीकर यहाँ आराम कीजिए।", "सस्या जी, आप ताती चा पीकि यख आराम कर्यां।", "sasyā jī, āp tātī chā pīki yakh ārām karyā~.", "sas-ya ji, ap ta-ti cha pi-ki yakh a-ram kar-yan", "सस्या=सास | जी=जी | आप=आप | ताती चा=गरम चाय | पीकि=पीकर | यख=यहाँ | आराम कर्यां=आराम कीजिए", []),
    ("मामी जी, आप रसोई में ताजा खाना प्रेम से पकाइए।", "मामी जी, आप भंसा मा ताज्या खाणा प्रेम से पकायाँ।", "māmī jī, āp bhaṃsā mā tājyā khāṇā prem se pakāyā~.", "ma-mi ji, ap bhan-sa ma taj-ya kha-na prem se pa-ka-yan", "मामी=मामी | जी=जी | आप=आप | भंसा मा=रसोई में | ताज्या=ताजा | खाणा=खाना | प्रेम से=प्रेम से | पकायाँ=पकाइए", []),
    ("मामा जी, आप गाँव के बाजार से ताजे फल खरीदिए।", "मामा जी, आप गौं का बजार बटि ताजा फल खरीद्यां।", "māmā jī, āp gauṃ kā bajār baṭi tājā phal kharīdyā~.", "ma-ma ji, ap gaun ka ba-jar ba-ti ta-ja phal kha-rid-yan", "मामा=मामा | जी=जी | आप=आप | गौं का बजार बटि=गाँव के बाजार से | ताजा फल=ताजे फल | खरीद्यां=खरीदिए", []),
    ("काका जी, आप मंडी में अपनी फसल ठीक भाव पर बेचिए।", "काका जी, आप मंडी मा अपुणी फसल ठीक भाव मा बेच्यां।", "kākā jī, āp maṃḍī mā apuṇī phasal ṭhīk bhāv mā bechyā~.", "ka-ka ji, ap man-di ma a-pu-ni pha-sal thik bhav ma bech-yan", "काका=चाचा | जी=जी | आप=आप | मंडी मा=मंडी में | अपुणी फसल=अपनी फसल | ठीक भाव मा=ठीक भाव पर | बेच्यां=बेचिए", []),
    ("दादी जी, आप सीढ़ियों से धीरे-धीरे नीचे उतरिए।", "दादी जी, आप सीढ़ी बटि सौ-सौ पल्या उत्र्यां।", "dādī jī, āp sīṛhī baṭi sau-sau palyā utryā~.", "da-di ji, ap si-dhi ba-ti sau-sau pal-ya ut-ryan", "दादी=दादी | जी=जी | आप=आप | सीढ़ी बटि=सीढ़ियों से | सौ-सौ=धीरे-धीरे | पल्या उत्र्यां=नीचे उतरिए", []),
    ("बुबा जी, आप सुबह की ताजी धूप में बैठिए।", "बुबा जी, आप ब्याळ की ताजी घाम मा बैठ्यां।", "bubā jī, āp byāḷ kī tājī ghām mā baiṭhyā~.", "bu-ba ji, ap byal ki ta-ji gham ma baith-yan", "बुबा=पिता | जी=जी | आप=आप | ब्याळ की=सुबह की | ताजी घाम मा=ताजी धूप में | बैठ्यां=बैठिए", []),
    ("ब्वै जी, आप गरम दूध का एक गिलास पीजिए।", "ब्वै जी, आप ताता दूध कु एक गिलास प्यां।", "bwai jī, āp tātā dūdh ku ek gilās pyā~.", "bwai ji, ap ta-ta dudh ku ek gi-las pyan", "ब्वै=माँ | जी=जी | आप=आप | ताता दूध कु=गरम दूध का | एक गिलास=एक गिलास | प्यां=पीजिए", []),
    ("दाजु जी, आप खेत से शाम को समय पर लौटिए।", "दाजु जी, आप सारि बटि ब्याळि बखत पर बौड़्यां।", "dāju jī, āp sāri baṭi byāḷi bakhat par bauṛyā~.", "da-ju ji, ap sa-ri ba-ti bya-li ba-khat par baud-yan", "दाजु=बड़े भाई | जी=जी | आप=आप | सारि बटि=खेत से | ब्याळि=शाम को | बखत पर=समय पर | बौड़्यां=लौटिए", []),
    ("दिदी जी, आप पूजा के लिए ताजे फूल चुनिए।", "दिदी जी, आप पूजा कु खातिर ताजा फूल चुण्यां।", "didī jī, āp pūjā ku khātir tājā phūl chuṇyā~.", "di-di ji, ap pu-ja ku kha-tir ta-ja phul chun-yan", "दिदी=दीदी | जी=जी | आप=आप | पूजा कु खातिर=पूजा के लिए | ताजा फूल=ताजे फूल | चुण्यां=चुनिए", []),
    ("चाचा जी, आप आज हमारे साथ गाँव के मेले में चलिए।", "काका जी, आप आज हमूं दगड़ि गौं का कौथिग मा चल्यां।", "kākā jī, āp āj hamū~ dagaṛi gauṃ kā kauthig mā chalyā~.", "ka-ka ji, ap aj ha-mun dag-di gaun ka kau-thig ma chal-yan", "काका=चाचा | जी=जी | आप=आप | आज=आज | हमूं दगड़ि=हमारे साथ | गौं का कौथिग मा=गाँव के मेले में | चल्यां=चलिए", []),
    ("चाची जी, आप आँगन में बैठकर अपनी बात बताइए।", "काकी जी, आप चौक मा बैठिकि अपुणी बात बतायां।", "kākī jī, āp chauk mā baiṭhiki apuṇī bāt batāyā~.", "ka-ki ji, ap chauk ma baith-i-ki a-pu-ni bat ba-ta-yan", "काकी=चाची | जी=जी | आप=आप | चौक मा=आँगन में | बैठिकि=बैठकर | अपुणी बात=अपनी बात | बतायां=बताइए", []),
    ("नाना जी, आप शाम के समय यह पुरानी कहानी सुनाइए।", "नाना जी, आप ब्याळ का बखत या पुरानी कथा सुण्यां।", "nānā jī, āp byāḷ kā bakhat yā purānī kathā suṇyā~.", "na-na ji, ap byal ka ba-khat ya pu-ra-ni ka-tha sun-yan", "नाना=नाना | जी=जी | आप=आप | ब्याळ का बखत=शाम के समय | या पुरानी कथा=यह पुरानी कहानी | सुण्यां=सुनाइए", []),
    ("नानी जी, आप आँगन में तुलसी के पौधे को पानी दीजिए।", "नानी जी, आप चौक मा तुलसी का डाळा तैं पाणी द्यां।", "nānī jī, āp chauk mā tulasī kā ḍāḷā taiṃ pāṇī dyā~.", "na-ni ji, ap chauk ma tul-si ka da-la tain pa-ni dyan", "नानी=नानी | जी=जी | आप=आप | चौक मा=आँगन में | तुलसी का डाळा तैं=तुलसी के पौधे को | पाणी द्यां=पानी दीजिए", []),
    ("भाई जी, आप आज के समाचार पत्र को ध्यान से पढ़िए।", "भाई जी, आप आज का अखबार तैं ध्यान से बांच्यां।", "bhāī jī, āp āj kā akhabār taiṃ dhyān se bāṃchyā~.", "bha-i ji, ap aj ka akh-bar tain dhyan se ban-chyan", "भाई=भाई | जी=जी | आप=आप | आज का अखबार तैं=आज के समाचार पत्र को | ध्यान से=ध्यान से | बांच्यां=पढ़िए", []),
    ("बहन जी, आप गाँव की महिलाओं के साथ बैठक में बैठिए।", "बैणी जी, आप गौं की महिलाओं दगड़ि बैठकां मा बैठ्यां।", "baiṇī jī, āp gauṃ kī mahilāõ dagaṛi baiṭhakā~ mā baiṭhyā~.", "bai-ni ji, ap gaun ki ma-hi-la-on dag-di baith-kan ma baith-yan", "बैणी=बहन | जी=जी | आप=आप | गौं की महिलाओं दगड़ि=गाँव की महिलाओं के साथ | बैठकां मा=बैठक में | बैठ्यां=बैठिए", []),
    ("दादा जी, आप शाम को गाँव के चबूतरे पर बैठिए।", "दादा जी, आप ब्याळि गौं का चबूतरा पर बैठ्यां।", "dādā jī, āp byāḷi gauṃ kā chabūtarā par baiṭhyā~.", "da-da ji, ap bya-li gaun ka cha-bu-tra par baith-yan", "दादा=दादा | जी=जी | आप=आप | ब्याळि=शाम को | गौं का चबूतरा पर=गाँव के चबूतरे पर | बैठ्यां=बैठिए", []),
    ("दादी जी, आप मंदिर से प्रसाद लाकर सबको दीजिए।", "दादी जी, आप देवल बटि परसाद ल्हैकि सबूं तैं द्यां।", "dādī jī, āp deval baṭi parasād lhaiki sabū~ taiṃ dyā~.", "da-di ji, ap de-val ba-ti par-sad lhai-ki sa-bun tain dyan", "दादी=दादी | जी=जी | आप=आप | देवल बटि=मंदिर से | परसाद ल्हैकि=प्रसाद लाकर | सबूं तैं द्यां=सबको दीजिए", []),
    ("काका जी, आप दोपहर में कमरे के अंदर आराम कीजिए।", "काका जी, आप दुपारी मा कोठरी का भीतर आराम कर्यां।", "kākā jī, āp dupārī mā koṭharī kā bhītar ārām karyā~.", "ka-ka ji, ap du-pa-ri ma koth-ri ka bhi-tar a-ram kar-yan", "काका=चाचा | जी=जी | आप=आप | दुपारी मा=दोपहर में | कोठरी का भीतर=कमरे के अंदर | आराम कर्यां=आराम कीजिए", []),
    ("काकी जी, आप शाम को घर के आँगन में बैठिए।", "काकी जी, आप ब्याळि घौर का चौक मा बैठ्यां।", "kākī jī, āp byāḷi ghaur kā chauk mā baiṭhyā~.", "ka-ki ji, ap bya-li ghaur ka chauk ma baith-yan", "काकी=चाची | जी=जी | आप=आप | ब्याळि=शाम को | घौर का चौक मा=घर के आँगन में | बैठ्यां=बैठिए", []),
    ("दाजु जी, आप कल सुबह की पहली बस से आइए।", "दाजु जी, आप भोल ब्याळ की पैली बस बटि आयां।", "dāju jī, āp bhol byāḷ kī pailī bas baṭi āyā~.", "da-ju ji, ap bhol byal ki pai-li bas ba-ti a-yan", "दाजु=बड़े भाई | जी=जी | आप=आप | भोल=कल | ब्याळ की=सुबह की | पैली बस बटि=पहली बस से | आयां=आइए", []),
    ("दिदी जी, आप हमारे घर में दो दिन जरूर ठहरिए।", "दिदी जी, आप म्यर घौर मा दुई दिन जरूर रयाँ।", "didī jī, āp myar ghaur mā duī din jarūr rayā~.", "di-di ji, ap myar ghaur ma du-i din ja-rur ra-yan", "दिदी=दीदी | जी=जी | आप=आप | म्यर घौर मा=हमारे घर में | दुई दिन=दो दिन | जरूर रयाँ=जरूर ठहरिए", []),
    ("बुबा जी, आप आज शाम को जल्दी घर आ जाइए।", "बुबा जी, आप आज ब्याळि जल्दी घौर ऐ जायां।", "bubā jī, āp āj byāḷi jaldī ghaur ai jāyā~.", "bu-ba ji, ap aj bya-li jal-di ghaur ai ja-yan", "बुबा=पिता | जी=जी | आप=आप | आज ब्याळि=आज शाम को | जल्दी=जल्दी | घौर ऐ जायां=घर आ जाइए", []),
    ("ब्वै जी, आप ठंड में बाहर जाने से बचिए।", "ब्वै जी, आप जाड़ा मा बथों जाणा बटि बच्यां।", "bwai jī, āp jāṛā mā bathõ jāṇā baṭi bachyā~.", "bwai ji, ap ja-da ma ba-thon ja-na ba-ti bach-yan", "ब्वै=माँ | जी=जी | आप=आप | जाड़ा मा=ठंड में | बथों جاणा बटि=बाहर जाने से | बच्यां=बचिए", []),
    ("मास्टर जी, आप बच्चों को पाठ अच्छी तरह समझाइए।", "मास्टर जी, आप नौनों तैं पाठ भली भांति समझ्यां।", "māsṭar jī, āp naunõ taiṃ pāṭh bhalī bhāṃti samajhyā~.", "mas-tar ji, ap nau-non tain path bha-li bhan-ti sam-jhyan", "मास्टर=मास्टर | जी=जी | आप=आप | नौनों तैं=बच्चों को | पाठ=पाठ | भली भांति=अच्छी तरह | समझ्यां=समझाइए", []),
    ("डॉक्टर जी, आप मरीज की दवा का पर्चा लिखिए।", "डॉक्टर जी, आप बिमार की दवाई कु कागद लेख्यां।", "ḍôkṭar jī, āp bimār kī davāī ku kāgad lekhyā~.", "doc-tor ji, ap bi-mar ki da-va-i ku ka-gad lekh-yan", "डॉक्टर=डॉक्टर | जी=जी | आप=आप | बिमार की=मरीज की | दवाई कु कागद=दवा का पर्चा | लेख्यां=लिखिए", []),
    ("पटवारी जी, आप जमीन के कागजात ध्यान से देखिए।", "पटवारी जी, आप जमीन का कागद ध्यान से दिख्यां।", "paṭavārī jī, āp jamīn kā kāgad dhyān se dikhyā~.", "pat-wa-ri ji, ap ja-min ka ka-gad dhyan se dikh-yan", "पटवारी=पटवारी | जी=जी | आप=आप | जमीन का कागद=जमीन के कागजात | ध्यान से=ध्यान से | दिख्यां=देखिए", []),
    ("पंडित जी, आप कल सुबह हमारे घर पूजा कीजिए।", "पंडित जी, आप भोल ब्याळ म्यर घौर पूजा कर्यां।", "paṃḍit jī, āp bhol byāḷ myar ghaur pūjā karyā~.", "pan-dit ji, ap bhol byal myar ghaur pu-ja kar-yan", "पंडित=पंडित | जी=जी | आप=आप | भोल ब्याळ=कल सुबह | म्यर घौर=हमारे घर | पूजा कर्यां=पूजा कीजिए", []),
    ("वैद्य जी, आप इस रोगी के लिए ताजी जड़ी-बूटी दीजिए।", "वैद्य जी, आप या बिमार कु खातिर ताजी जड़ी-बूटी द्यां।", "vaidya jī, āp yā bimār ku khātir tājī jaṛī-būṭī dyā~.", "vaid-ya ji, ap ya bi-mar ku kha-tir ta-ji jad-i-bu-ti dyan", "वैद्य=वैद्य | जी=जी | आप=आप | या बिमार कु खातिर=इस रोगी के लिए | ताजी जड़ी-बूटी द्यां=ताजी जड़ी-बूटी दीजिए", []),
    ("सरपंच जी, आप सड़क के निर्माण की बात सुनिए।", "सरपंच जी, आप सड़क बणाणा की बात सुण्यां।", "sarapaṃch jī, āp saṛak baṇāṇā kī bāt suṇyā~.", "sar-panch ji, ap sa-dak ba-na-na ki bat sun-yan", "सरपंच=सरपंच | जी=जी | आप=आप | सड़क बणाणा की बात=सड़क के निर्माण की बात | सुण्यां=सुनिए", []),
    ("मेहमान जी, आप भोजन के बाद थोड़ा आराम कीजिए।", "मेहमान जी, आप खाणा का बाद छिन आराम कर्यां।", "mehamān jī, āp khāṇā kā bād chhin ārām karyā~.", "meh-man ji, ap kha-na ka bad chhin a-ram kar-yan", "मेहमान=मेहमान | जी=जी | आप=आप | खाणा का बाद=भोजन के बाद | छिन=थोड़ा | आराम कर्यां=आराम कीजिए", []),
    ("अधिकारी जी, आप गाँव के पानी की समस्या सुनिए।", "अधिकारी जी, आप गौं का पाणी की समस्या सुण्यां।", "adhikārī jī, āp gauṃ kā pāṇī kī samasyā suṇyā~.", "adh-i-ka-ri ji, ap gaun ka pa-ni ki sa-mas-ya sun-yan", "अधिकारी=अधिकारी | जी=जी | आप=आप | गौं का पाणी की=गाँव के पानी की | समस्या सुण्यां=समस्या सुनिए", []),
    ("गुरु जी, आप हमें जीवन की सही राह दिखाइए।", "गुरु जी, आप हमूं तैं जिंदगी की सांची बाट दिख्यां।", "guru jī, āp hamū~ taiṃ jiṃdagī kī sāṃchī bāṭ dikhyā~.", "gu-ru ji, ap ha-mun tain jin-da-gi ki san-chi bat dikh-yan", "गुरु=गुरु | जी=जी | आप=आप | हमूं तैं=हमें | जिंदगी की=जीवन की | सांची बाट दिख्यां=सही राह दिखाइए", []),
    ("दादा जी, आप धूप में छतरी लेकर ही बाहर जाइए।", "दादा जी, आप घाम मा छतरी ल्हैकि ही बथों जायां।", "dādā jī, āp ghām mā chhatarī lhaiki hī bathõ jāyā~.", "da-da ji, ap gham ma chhat-ri lhai-ki hi ba-thon ja-yan", "दादा=दादा | जी=जी | आप=आप | घाम मा=धूप में | छतरी ल्हैकि=छतरी लेकर | ही=ही | बथों जायां=बाहर जाइए", []),
    ("दादी जी, आप रात को गरम हल्दी वाला दूध पीजिए।", "दादी जी, आप रात तैं ताता हरदी दूध प्यां।", "dādī jī, āp rāt taiṃ tātā hardī dūdh pyā~.", "da-di ji, ap rat tain ta-ta har-di dudh pyan", "दादी=दादी | जी=जी | आप=आप | रात तैं=रात को | ताता हरदी दूध=गरम हल्दी वाला दूध | प्यां=पीजिए", []),
    ("भाई जी, आप कल सुबह समय पर खेत पहुँचिए।", "भाई जी, आप भोल ब्याळ बखत पर सारि पुज्यां।", "bhāī jī, āp bhol byāḷ bakhat par sāri pujyā~.", "bha-i ji, ap bhol byal ba-khat par sa-ri puj-yan", "भाई=भाई | जी=जी | आप=आप | भोल ब्याळ=कल सुबह | बखत पर=समय पर | सारि पुज्यां=खेत पहुँचिए", []),
    ("भुली जी, आप अपनी पढ़ाई पर पूरा ध्यान दीजिए।", "भुली जी, आप अपुणी पढ़ाई पर पुरो ध्यान द्यां।", "bhulī jī, āp apuṇī paṛhāī par puro dhyān dyā~.", "bhu-li ji, ap a-pu-ni padh-a-i par pu-ro dhyan dyan", "भुली=छोटी बहन | जी=जी | आप=आप | अपुणी पढ़ाई पर=अपनी पढ़ाई पर | पुरो ध्यान द्यां=पूरा ध्यान दीजिए", []),
    ("दाजु जी, आप शाम की ठंडी हवा में टहलिए।", "दाजु जी, आप ब्याळि की ठंडी बथौ मा हिंड्यां।", "dāju jī, āp byāḷi kī ṭhaṃḍī bathau mā hiṃḍyā~.", "da-ju ji, ap bya-li ki than-di ba-thau ma hin-dyan", "दाजु=बड़े भाई | जी=जी | आप=आप | ब्याळि की=शाम की | ठंडी बथौ मा=ठंडी हवा में | हिंड्यां=टहलिए", [])
]

DATA_C2 = [
    # C-PROHIBITIVE-MAT-01: 35 pairs (short_3_6, family, command, prohibitive_mat in मत)
    ("लड़की, धूप में मत खेलो!", "नौनि, घाम मा मत खेल!", "nauni, ghām mā mat khel!", "nau-ni, gham ma mat khel", "नौनि=लड़की | घाम मा=धूप में | मत खेल=मत खेलो", []),
    ("लड़का, नदी किनारे मत जाओ!", "नौनु, गदेरा तीर मत जा!", "naunu, gaderā tīr mat jā!", "nau-nu, ga-de-ra tir mat ja", "नौनु=लड़का | गदेरा तीर=नदी किनारे | मत जा=मत जाओ", []),
    ("दीदी, ठंडे पानी से मत नहाओ!", "दिदी, ठंडा पाणी बटि मत न्है!", "didī, ṭhaṃḍā pāṇī baṭi mat nhai!", "di-di, than-da pa-ni ba-ti mat nhai", "दिदी=दीदी | ठंडा पाणी बटि=ठंडे पानी से | मत न्है=मत नहाओ", []),
    ("भाई, आज बाहर मत निकलो!", "भाई, आज बथों मत निगल!", "bhāī, āj bathõ mat nigal!", "bha-i, aj ba-thon mat ni-gal", "भाई=भाई | आज=आज | बथों=बाहर | मत निगल=मत निकलो", []),
    ("बहन, अँधेरे में मत जाओ!", "बैणी, आंधरा मा मत जा!", "baiṇī, āṃdharā mā mat jā!", "bai-ni, an-dha-ra ma mat ja", "बैणी=बहन | आंधरा मा=अँधेरे में | मत जा=मत जाओ", []),
    ("दाजु, भारी बोझ मत उठाओ!", "दाजु, भारी बोझ मत छाँट!", "dāju, bhārī bojh mat chhā~ṭ!", "da-ju, bha-ri bojh mat chhant", "दाजु=बड़े भाई | भारी बोझ=भारी बोझ | मत छाँट=मत उठाओ", []),
    ("भुली, जोर से मत चिल्लाओ!", "भुली, जोर से मत चिलै!", "bhulī, jor se mat chilai!", "bhu-li, jor se mat chi-lai", "भुली=छोटी बहन | जोर से=जोर से | मत चिलै=मत चिल्लाओ", []),
    ("काका, इस समय मत जाइए!", "काका, या बखत मत जावा!", "kākā, yā bakhat mat jāvā!", "ka-ka, ya ba-khat mat ja-wa", "काका=चाचा | या बखत=इस समय | मत जावा=मत जाइए", []),
    ("नौनी, गीले फर्श पर मत दौड़ो!", "नौनि, गील फर्श पर मत दौड़!", "nauni, gīl pharsh par mat dauṛ!", "nau-ni, gil farsh par mat daud", "नौनि=लड़की | गील फर्श पर=गीले फर्श पर | मत दौड़=मत दौड़ो", []),
    ("नौनु, छत पर मत चढ़ो!", "नौनु, छत पर मत चड़!", "naunu, chhat par mat chaṛ!", "nau-nu, chhat par mat chad", "नौनु=लड़का | छत पर=छत पर | मत चड़=मत चढ़ो", []),
    ("दीदी, कड़वी दवा मत छोड़ो!", "दिदी, कडवी दवाई मत छोड़!", "didī, kaḍavī davāī mat chhoṛ!", "di-di, kad-vi da-va-i mat chhod", "दिदी=दीदी | कडवी दवाई=कड़वी दवा | मत छोड़=मत छोड़ो", []),
    ("भाई, रात को बाहर मत घूमो!", "भाई, रात तैं बथों मत हिंड!", "bhāī, rāt taiṃ bathõ mat hiṃḍ!", "bha-i, rat tain ba-thon mat hind", "भाई=भाई | रात तैं=रात को | बथों=बाहर | मत हिंड=मत घूमो", []),
    ("बैणी, फटे कपड़े मत पहनो!", "बैणी, फाट्या लुगड़ा मत पैंर!", "baiṇī, phāṭyā lugaṛā mat paiṃr!", "bai-ni, phat-ya lug-da mat painr", "बैणी=बहन | फाट्या लुगड़ा=फटे कपड़े | मत पैंर=मत पहनो", []),
    ("दाजु, पुरानी बात मत दोहराओ!", "दाजु, पुरानी बात मत रट!", "dāju, purānī bāt mat raṭ!", "da-ju, pu-ra-ni bat mat rat", "दाजु=बड़े भाई | पुरानी बात=पुरानी बात | मत रट=मत दोहराओ", []),
    ("भुली, अकेले जंगल मत जाओ!", "भुली, अकेलि बण मा मत जा!", "bhulī, akeli baṇ mā mat jā!", "bhu-li, a-ke-li ban ma mat ja", "भुली=छोटी बहन | अकेलि=अकेली | बण मा=जंगल में | मत जा=मत जाओ", []),
    ("काका, झूठी बात मत मानो!", "काका, झूठी बात मत मान!", "kākā, jhūṭhī bāt mat mān!", "ka-ka, jhu-thi bat mat man", "काका=चाचा | झूठी बात=झूठी बात | मत मान=मत मानो", []),
    ("लड़की, कच्चा फल मत खाओ!", "नौनि, काचो फल मत खा!", "nauni, kācho phal mat khā!", "nau-ni, ka-cho phal mat kha", "नौनि=लड़की | काचो फल=कच्चा फल | मत खा=मत खाओ", []),
    ("लड़का, पत्थर नीचे मत फेंको!", "नौनु, ढुंग पल्या मत फिक!", "naunu, ḍhuṃg palyā mat phik!", "nau-nu, dhung pal-ya mat phik", "नौनु=लड़का | ढुंग=पत्थर | पल्या=नीचे | मत फिक=मत फेंको", []),
    ("दीदी, बासी रोटी मत खाओ!", "दिदी, बस्याल रोटि मत खा!", "didī, basyāl roṭi mat khā!", "di-di, bas-yal ro-ti mat kha", "दिदी=दीदी | बस्याल रोटि=बासी रोटी | मत खा=मत खाओ", []),
    ("भाई, किसी से झगड़ा मत करो!", "भाई, कसै दगड़ि झगड़ा मत कर!", "bhāī, kasai dagaṛi jhagaṛā mat kar!", "bha-i, ka-sai dag-di jhag-da mat kar", "भाई=भाई | कसै दगड़ि=किसी से | झगड़ा=झगड़ा | मत कर=मत करो", []),
    ("बैणी, झूठी बातें मत बोलो!", "बैणी, झूठी बात मत बोल!", "baiṇī, jhūṭhī bāt mat bol!", "bai-ni, jhu-thi bat mat bol", "बैणी=बहन | झूठी बात=झूठी बातें | मत बोल=मत बोलो", []),
    ("दाजु, तेज धूप में मत बैठो!", "दाजु, तेज घाम मा मत बैठ!", "dāju, tej ghām mā mat baiṭh!", "da-ju, tej gham ma mat baith", "दाजु=बड़े भाई | तेज घाम मा=तेज धूप में | मत बैठ=मत बैठो", []),
    ("नौनी, अनजान से बात मत करो!", "नौनि, अनजान दगड़ि बात मत कर!", "nauni, anajān dagaṛi bāt mat kar!", "nau-ni, an-jan dag-di bat mat kar", "नौनि=लड़की | अनजान दगड़ि=अनजान से | बात मत कर=बात मत करो", []),
    ("नौनु, कीचड़ में पैर मत रखो!", "नौनु, चीखला मा खूंट मत रख!", "naunu, chīkhalā mā khūṃṭ mat rakh!", "nau-nu, chik-hla ma khunt mat rakh", "नौनु=लड़का | चीखला मा=कीचड़ में | खूंट मत रख=पैर मत रखो", []),
    ("दीदी, बिना बताए मत जाओ!", "दिदी, बिना बतै मत जा!", "didī, binā batai mat jā!", "di-di, bi-na ba-tai mat ja", "दिदी=दीदी | बिना बतै=बिना बताए | मत जा=मत जाओ", []),
    ("भाई, बेकार में चिंता मत करो!", "भाई, बिना बात चिंता मत कर!", "bhāī, binā bāt chiṃtā mat kar!", "bha-i, bi-na bat chin-ta mat kar", "भाई=भाई | बिना बात=बेकार में | चिंता मत कर=चिंता मत करो", []),
    ("बैणी, गर्म बर्तन मत छुओ!", "बैणी, तातो भांडो मत छू!", "baiṇī, tāto bhāṃḍo mat chhū!", "bai-ni, ta-to bhan-do mat chhu", "बैणी=बहन | तातो भांडो=गर्म बर्तन | मत छू=मत छुओ", []),
    ("दाजु, कच्ची लकड़ी मत जलाओ!", "दाजु, काची लकड़ी मत बाळ!", "dāju, kāchī lakaṛī mat bāḷ!", "da-ju, ka-chi lak-di mat bal", "दाजु=बड़े भाई | काची लकड़ी=कच्ची लकड़ी | मत बाळ=मत जलाओ", []),
    ("लड़की, ठंडी हवा में मत बैठो!", "नौनि, ठंडी बथौ मा मत बैठ!", "nauni, ṭhaṃḍī bathau mā mat baiṭh!", "nau-ni, than-di ba-thau ma mat baith", "नौनि=लड़की | ठंडी बथौ मा=ठंडी हवा में | मत बैठ=मत बैठो", []),
    ("लड़का, गहरे पानी में मत उतरो!", "नौनु, गहरा पाणी मा मत उतर!", "naunu, gaharā pāṇī mā mat utar!", "nau-nu, gah-ra pa-ni ma mat u-tar", "नौनु=लड़का | गहरा पाणी मा=गहरे पानी में | मत उतर=मत उतरो", []),
    ("बेटु, रात को देर मत लौटो!", "बेटु, रात तैं अबेर मत बौड़!", "beṭu, rāt taiṃ aber mat bauṛ!", "be-tu, tu rat tain a-ber mat baud", "बेटु=बेटा | रात तैं=रात को | अबेर=देर | मत बौड़=मत लौटो", []),
    ("बच्चे, शमशान की तरफ मत जाना!", "नौना, मसाण का बाट मत जै!", "naunā, masāṇ kā bāṭ mat jai!", "nau-na, ma-san ka bat mat jai", "नौना=बच्चे | मसाण का बाट=शमशान की तरफ | मत जै=मत जाना", []),
    ("बेटु, झूठी गवाही मत दो!", "बेटु, झूठी गवाही मत दे!", "beṭu, jhūṭhī gavāhī mat de!", "be-tu, jhu-thi ga-va-hi mat de", "बेटु=बेटा | झूठी गवाही=झूठी गवाही | मत दे=मत दो", []),
    ("बालक, आग के पास मत खेलो!", "नौना, आग का पास मत खेल!", "naunā, āg kā pās mat khel!", "nau-na, ag ka pas mat khel", "नौना=बालक | आग का पास=आग के पास | मत खेल=मत खेलो", []),
    ("बेटु, अपनी किताब मत फाड़ो!", "बेटु, अपुणी किताब मत पाड़!", "beṭu, apuṇī kitāb mat pāṛ!", "be-tu, a-pu-ni ki-tab mat pad", "बेटु=बेटा | अपुणी किताब=अपनी किताब | मत पाड़=मत फाड़ो", [])
]

DATA_C3 = [
    # C-PROHIBITIVE-MAT-02: 35 pairs (short_3_6, agriculture_livestock, child_directed, prohibitive_mat in मत)
    ("लड़की, हरी डाळि मत काटो!", "नौनि, हरी डाळि मत काट!", "nauni, harī ḍāḷi mat kāṭ!", "nau-ni, ha-ri da-li mat kat", "नौनि=लड़की | हरी डाळि=हरी डाळि | मत काट=मत काटो", []),
    ("लड़का, बिना धोए दूध मत दुहो!", "नौनु, बिना धुये दूध मत दुह!", "naunu, binā dhuye dūdh mat duh!", "nau-nu, bi-na dhu-ye dudh mat duh", "नौनु=लड़का | बिना धुये=बिना धोए | दूध=दूध | मत दुह=मत दुहो", []),
    ("लड़की, गीली घास मत काटो!", "नौनि, गील घास मत काट!", "nauni, gīl ghās mat kāṭ!", "nau-ni, gil ghas mat kat", "नौनि=लड़की | गील घास=गीली घास | मत काट=मत काटो", []),
    ("लड़का, जंगल में लकड़ी मत काटो!", "नौनु, बण मा लकड़ी मत काट!", "naunu, baṇ mā lakaṛī mat kāṭ!", "nau-nu, ban ma lak-di mat kat", "नौनु=लड़का | बण मा=जंगल में | लकड़ी=लकड़ी | मत काट=मत काटो", []),
    ("लड़की, दलदल में गाय मत चराओ!", "नौनि, चीखला मा गौ मत चरे!", "nauni, chīkhalā mā gau mat chare!", "nau-ni, chik-hla ma gau mat cha-re", "नौनि=लड़की | चीखला मा=दलदल में | गौ=गाय | मत चरे=मत चराओ", []),
    ("लड़का, सूखी मिट्टी में बीज मत बोओ!", "नौनु, सुखी माटि मा बी मत बो!", "naunu, sukhī māṭi mā bī mat bo!", "nau-nu, su-khi ma-ti ma bi mat bo", "नौनु=लड़का | सुखी माटि मा=सूखी मिट्टी में | बी=बीज | मत बो=मत बोओ", []),
    ("लड़की, कच्चे फल मत तोड़ो!", "नौनि, काचा फल मत भांग!", "nauni, kāchā phal mat bhāṃg!", "nau-ni, ka-cha phal mat bhang", "नौनि=लड़की | काचा फल=कच्चे फल | मत भांग=मत तोड़ो", []),
    ("लड़का, खेत की मेड़ मत तोड़ो!", "नौनु, सारि की म्यार मत भांग!", "naunu, sāri kī myār mat bhāṃg!", "nau-nu, sa-ri ki myar mat bhang", "नौनु=लड़का | सारि की म्यार=खेत की मेड़ | मत भांग=मत तोड़ो", []),
    ("लड़की, बछड़े को मत खींचो!", "नौनि, बाछी तैं मत तण!", "nauni, bāchhī taiṃ mat taṇ!", "nau-ni, ba-chhi tain mat tan", "नौनि=लड़की | बाछी तैं=बछड़े को | मत तण=मत खींचो", []),
    ("लड़का, मवेशियों को मत मारो!", "नौनु, डांडों तैं मत मार!", "naunu, ḍāṃḍõ taiṃ mat mār!", "nau-nu, dan-don tain mat mar", "नौनु=लड़का | डांडों तैं=मवेशियों को | मत मार=मत मारो", []),
    ("लड़की, बैलों को धूप में मत बांधो!", "नौनि, गोरुओं तैं घाम मा मत बांध!", "nauni, goruõ taiṃ ghām mā mat bāṃdh!", "nau-ni, go-ru-on tain gham ma mat bandh", "नौनि=लड़की | गोरुओं तैं=बैलों को | घाम मा=धूप में | मत बांध=मत बांधो", []),
    ("लड़का, पके टमाटर मत गिराओ!", "नौनु, पाक्या टमाटर मत गिरा!", "naunu, pākyā ṭamāṭar mat girā!", "nau-nu, pak-ya ta-ma-tar mat gi-ra", "नौनु=लड़का | पाक्या टमाटर=पके टमाटर | मत गिरा=मत गिराओ", []),
    ("लड़की, खेत में पत्थर मत फेंको!", "नौनि, सारि मा ढुंग मत फिक!", "nauni, sāri mā ḍhuṃg mat phik!", "nau-ni, sa-ri ma dhung mat phik", "नौनि=लड़की | सारि मा=खेत में | ढुंग=पत्थर | मत फिक=मत फेंको", []),
    ("लड़का, घास का गट्ठर मत गिराओ!", "नौनु, घास कु पूळा मत गिरा!", "naunu, ghās ku pūḷā mat girā!", "nau-nu, ghas ku pu-la mat gi-ra", "नौनु=लड़का | घास कु पूळा=घास का गट्ठर | मत गिरा=मत गिराओ", []),
    ("लड़की, बकरी को नदी मत भेजो!", "नौनि, बाखरि तैं गदेरा मत भेज!", "nauni, bākhari taiṃ gaderā mat bhej!", "nau-ni, bakh-ri tain ga-de-ra mat bhej", "नौनि=लड़की | बाखरि तैं=बकरी को | गदेरा=नदी | मत भेज=मत भेजो", []),
    ("लड़का, खलिहान में आग मत जलाओ!", "नौनु, खळ मा आग मत बाळ!", "naunu, khaḷ mā āg mat bāḷ!", "nau-nu, khal ma ag mat bal", "नौनु=लड़का | खळ मा=खलिहान में | आग=आग | मत बाळ=मत जलाओ", []),
    ("लड़की, हल की नोक मत छुओ!", "नौनि, फाल की नोक मत छू!", "nauni, phāl kī nok mat chhū!", "nau-ni, phal ki nok mat chhu", "नौनि=लड़की | फाल की नोक=हल की नोक | मत छू=मत छुओ", []),
    ("लड़का, बासी चारा मत डालो!", "नौनु, बासी चारो मत डाल!", "naunu, bāsī chāro mat ḍāl!", "nau-nu, ba-si cha-ro mat dal", "नौनु=लड़का | बासी चारो=बासी चारा | मत डाल=मत डालो", []),
    ("लड़की, अनाज में धूल मत मिलाओ!", "नौनि, नाज मा धूल मत मिला!", "nauni, nāj mā dhūl mat milā!", "nau-ni, naj ma dhul mat mi-la", "नौनि=लड़की | नाज मा=अनाज में | धूल=धूल | मत मिला=मत मिलाओ", []),
    ("लड़का, मधुमक्खी का छत्ता मत छेड़ो!", "नौनु, मौंर कु छातो मत छेड़!", "naunu, maũr ku chhāto mat chheṛ!", "nau-nu, maunr ku chha-to mat chhed", "नौनु=लड़का | मौंर कु छातो=मधुमक्खी का छत्ता | मत छेड़=मत छेड़ो", []),
    ("लड़की, छोटे चूजों को मत डराओ!", "नौनि, कुकड़ी का छौनों तैं मत डरै!", "nauni, kukaṛī kā chhaunõ taiṃ mat ḍarai!", "nau-ni, kuk-di ka chhau-non tain mat da-rai", "नौनि=लड़की | कुकड़ी का छौनों तैं=छोटे चूजों को | मत डरै=मत डराओ", []),
    ("लड़का, पानी की नाली मत रोको!", "नौनु, गूल कु पाणी मत रोक!", "naunu, gūl ku pāṇī mat rok!", "nau-nu, gul ku pa-ni mat rok", "नौनु=लड़का | गूल कु पाणी=पानी की नाली | मत रोक=मत रोको", []),
    ("लड़की, कद्दू के फूल मत तोड़ो!", "नौनि, काखड़ी का फूल मत भांग!", "nauni, kākhaṛī kā phūl mat bhāṃg!", "nau-ni, kakh-di ka phul mat bhang", "नौनि=लड़की | काखड़ी का फूल=कद्दू के फूल | मत भांग=मत तोड़ो", []),
    ("लड़का, कुल्हाड़ी मत उठाओ!", "नौनु, कुल्हाड़ी मत छाँट!", "naunu, kulhāṛī mat chhā~ṭ!", "nau-nu, kul-ha-di mat chhant", "नौनु=लड़का | कुल्हाड़ी=कुल्हाड़ी | मत छाँट=मत उठाओ", []),
    ("लड़की, बांझ के पेड़ पर मत चढ़ो!", "नौनि, बांज का डाळा पर मत चड़!", "nauni, bāṃj kā ḍāḷā par mat chaṛ!", "nau-ni, banj ka da-la par mat chad", "नौनि=लड़की | बांज का डाळा पर=बांझ के पेड़ पर | मत चड़=मत चढ़ो", []),
    ("लड़का, खेत में पत्तियां मत जलाओ!", "नौनु, सारि मा पत्ता मत बाळ!", "naunu, sāri mā pattā mat bāḷ!", "nau-nu, sa-ri ma pat-ta mat bal", "नौनु=लड़का | सारि मा=खेत में | पत्ता=पत्तियां | मत बाळ=मत जलाओ", []),
    ("लड़की, छोटे मेमने को मत भगाओ!", "नौनि, ल्हुर्या तैं मत भगै!", "nauni, lhuryā taiṃ mat bhagai!", "nau-ni, lhur-ya tain mat bha-gai", "नौनि=लड़की | ल्हुर्या तैं=छोटे मेमने को | मत भगै=मत भगाओ", []),
    ("लड़का, मक्का की बाली मत नोचो!", "नौनु, कुकड़ी की घांणी मत खेंच!", "naunu, kukaṛī kī ghā~ṇī mat khaiṃch!", "nau-nu, kuk-di ki ghan-ni mat khainch", "नौनु=लड़का | कुकड़ी की घांणी=मक्का की बाली | मत खेंच=मत नोचो", []),
    ("लड़की, बीज का थैला मत फाड़ो!", "नौनि, बी कु थैलो मत पाड़!", "nauni, bī ku thailo mat pāṛ!", "nau-ni, bi ku thai-lo mat pad", "नौनि=लड़की | बी कु थैलो=बीज का थैला | मत पाड़=मत फाड़ो", []),
    ("लड़का, कीचड़ में हल मत छोड़ो!", "नौनु, चीखला मा ह्वैल मत छोड़!", "naunu, chīkhalā mā hvail mat chhoṛ!", "nau-nu, chik-hla ma hvail mat chhod", "नौनु=लड़का | चीखला मा=कीचड़ में | ह्वैल=हल | मत छोड़=मत छोड़ो", []),
    ("बच्चे, तेज धार वाली दरांती मत छुओ!", "नौना, तेज धार की दाँत्री मत छू!", "naunā, tej dhār kī dā~trī mat chhū!", "nau-na, tej dhar ki dan-tri mat chhu", "नौना=बच्चे | तेज धार की दाँत्री=तेज धार वाली दरांती | मत छू=मत छुओ", []),
    ("बच्चे, जंगल के कांटों में मत जाओ!", "नौना, बण का कांडा मा मत जा!", "naunā, baṇ kā kāṃḍā mā mat jā!", "nau-na, ban ka kan-da ma mat ja", "नौना=बच्चे | बण का कांडा मा=जंगल के कांटों में | मत जा=मत जाओ", []),
    ("बच्चे, गौशाला का दरवाजा मत खोलो!", "नौना, गोठ कु द्वार मत खोल!", "naunā, goṭh ku dvār mat khol!", "nau-na, goth ku dwar mat khol", "नौना=बच्चे | गोठ कु द्वार=गौशाला का दरवाजा | मत खोल=मत खोलो", []),
    ("बच्चे, गीली मिट्टी में पैर मत डालो!", "नौना, गील माटि मा खूंट मत डाल!", "naunā, gīl māṭi mā khūṃṭ mat ḍāl!", "nau-na, gil ma-ti ma khunt mat dal", "नौना=बच्चे | गील माटि मा=गीली मिट्टी में | खूंट मत डाल=पैर मत डालो", []),
    ("बच्चे, खेत की फसल मत रौंदो!", "नौना, सारि की फसल मत रौंद!", "naunā, sāri kī phasal mat rauṃd!", "nau-na, sa-ri ki pha-sal mat raund", "नौना=बच्चे | सारि की फसल=खेत की फसल | मत रौंद=मत रौंदो", [])
]

records = []
seq = 1

# Process C1
for hi, gbm, rom, pron, gloss, ents in DATA_C1:
    rec = {
        "id": f"V3-B14-{seq:05d}",
        "hindi_devanagari": hi,
        "garhwali_devanagari": gbm,
        "garhwali_roman": rom,
        "pronunciation": pron,
        "gloss": gloss,
        "grammar_tags": ["imperative_mood", "MORPH-PRON-HON"],
        "domain": "daily_conversation",
        "register": "respectful_elder",
        "honorific_tier": "aap",
        "dialect": "srinagariya_central",
        "dialect_variant_note": None,
        "entities": ents,
        "length_bucket": "medium_7_14",
        "difficulty": "medium",
        "source_rule": "imperative_mood",
        "confidence": "high",
        "needs_native_review": False,
        "code_mixed": False,
        "cell_id": "C-IMPERATIVE-AAP-POLITE-02",
        "batch_id": "B-14",
        "provenance_type": "synthetic_grammar_constrained_v3",
        "human_verified": False,
        "training_ready_gold": False
    }
    records.append(rec)
    seq += 1

# Process C2
for hi, gbm, rom, pron, gloss, ents in DATA_C2:
    rec = {
        "id": f"V3-B14-{seq:05d}",
        "hindi_devanagari": hi,
        "garhwali_devanagari": gbm,
        "garhwali_roman": rom,
        "pronunciation": pron,
        "gloss": gloss,
        "grammar_tags": ["negation_ni_na", "imperative_mood"],
        "domain": "family",
        "register": "command",
        "honorific_tier": "tum" if "काका" in hi else "tu",
        "dialect": "srinagariya_central",
        "dialect_variant_note": None,
        "entities": ents,
        "length_bucket": "short_3_6",
        "difficulty": "easy",
        "source_rule": "negation_ni_na",
        "confidence": "high",
        "needs_native_review": False,
        "code_mixed": False,
        "cell_id": "C-PROHIBITIVE-MAT-01",
        "batch_id": "B-14",
        "provenance_type": "synthetic_grammar_constrained_v3",
        "human_verified": False,
        "training_ready_gold": False
    }
    records.append(rec)
    seq += 1

# Process C3
for hi, gbm, rom, pron, gloss, ents in DATA_C3:
    rec = {
        "id": f"V3-B14-{seq:05d}",
        "hindi_devanagari": hi,
        "garhwali_devanagari": gbm,
        "garhwali_roman": rom,
        "pronunciation": pron,
        "gloss": gloss,
        "grammar_tags": ["negation_ni_na", "imperative_mood"],
        "domain": "agriculture_livestock",
        "register": "child_directed",
        "honorific_tier": "tu",
        "dialect": "srinagariya_central",
        "dialect_variant_note": None,
        "entities": ents,
        "length_bucket": "short_3_6",
        "difficulty": "easy",
        "source_rule": "negation_ni_na",
        "confidence": "high",
        "needs_native_review": False,
        "code_mixed": False,
        "cell_id": "C-PROHIBITIVE-MAT-02",
        "batch_id": "B-14",
        "provenance_type": "synthetic_grammar_constrained_v3",
        "human_verified": False,
        "training_ready_gold": False
    }
    records.append(rec)
    seq += 1

out_path = Path("data/staging/v3_candidates/B-14.raw.json")
out_path.parent.mkdir(parents=True, exist_ok=True)
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Wrote {len(records)} records to {out_path}")
