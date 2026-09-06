import json, re

data = json.load(open("data/staging/v3_candidates/B-28.raw.json"))

# C3 is rows 120 to 164 (45 rows)
# We will inject these 45 rich clinical pairs with exact gender balance and temporal adverbs
RICH_C3 = [
    # 1-10: Medical staff, tools, medicines
    ("डॉक्टर कल नई दवा देंगे।", "डाक्टर भोल नयि ओखद देला।", "ḍākṭar bhol nayi okhad delā.", "dak-tar bhol na-yi o-khad de-la", "डाक्टर=डॉक्टर | भोल=कल | नयि ओखद=नई दवा | देला=देंगे", []),
    ("वैद्य जी कल पट्टी बांधेंगे।", "ब्वैद जी भोल पट्टी बंधला।", "bvaid jī bhol paṭṭī baṃdhalā.", "bwaid ji bhol pat-ti bandh-la", "ब्वैद जी=वैद्य जी | भोल=कल | पट्टी बंधला=पट्टी बांधेंगे", []),
    ("मरीज कल अस्पताल में था।", "बिमार ब्याली अस्पताल मा छौ।", "bimār byālī aspātāl mā chhau.", "bi-mar bya-li as-pa-tal ma chhau", "बिमार=मरीज | ब्याली=कल | अस्पताल मा छौ=अस्पताल में था", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("नर्स ने कल नया टीका लगाया।", "नर्स न ब्याली नयु टीका लगै।", "nars na byālī nayu ṭīkā lagai.", "nars na bya-li na-yu ti-ka la-gai", "नर्स न=नर्स ने | ब्याली=कल | नयु टीका लगै=नया टीका लगाया", []),
    ("कम्पाउंडर कल सुबह रक्त नापेगा।", "कम्पाउंडर भोल सबेर लहू मापलो।", "kampāuṃḍar bhol saber lahū māpalo.", "kam-paun-dar bhol sa-ber la-hu map-lo", "कम्पाउंडर=कम्पाउंडर | भोल सबेर=कल सुबह | लहू मापलो=रक्त नापेगा", []),
    ("डॉक्टर कल सुबह पर्ची लिखेंगे।", "डाक्टर भोल सबेर परची लिखला।", "ḍākṭar bhol saber parachī likhalā.", "dak-tar bhol sa-ber par-chi likh-la", "डाक्टर=डॉक्टर | भोल सबेर=कल सुबह | परची लिखला=पर्ची लिखेंगे", []),
    ("वैद्य कल नई खुराक देंगे।", "ब्वैद भोल नयि खुराक देला।", "bvaid bhol nayi khurāk delā.", "bwaid bhol na-yi khu-rak de-la", "ब्वैद=वैद्य | भोल=कल | खुराक देला=खुराक देंगे", []),
    ("दवाई कल सुबह असर करेगी।", "ओखद भोल सबेर असर करलि।", "okhad bhol saber asar karali.", "o-khad bhol sa-ber a-sar kar-li", "ओखद=दवा | भोल सबेर=कल सुबह | असर करलि=असर करेगी", []),
    ("घाव पर कल रुई लगेगी।", "घाउ पर भोल रुई लगलि।", "ghāu par bhol ruī lagali.", "gha-u par bhol ru-i la-ga-li", "घाउ पर=घाव पर | भोल=कल | रुई लगलि=रुई लगेगी", []),
    ("घाव पर कल टिंचर लगाएंगे।", "घाउ पर भोल टिंचर लगौला।", "ghāu par bhol ṭiṃchar laghaulā.", "gha-u par bhol tin-char la-ghau-la", "घाउ पर=घाव पर | भोल=कल | टिंचर लगौला=टिंचर लगाएंगे", []),

    # 11-20: Symptoms, bodily conditions & remedies
    ("दर्द अब धीरे कम होगा।", "दुख अब बिस्तारै घटलो।", "dukh ab bistārai ghaṭalo.", "dukh ab bis-ta-rai ghat-lo", "दुख=दर्द | अब=अब | बिस्तारै घटलो=धीरे कम होगा", []),
    ("बुखार कल शाम को चढ़ा।", "तापु ब्याली संज्या चढ़ि।", "tāpu byālī saṃjyā chaṛhi.", "ta-pu bya-li san-jya chad-hi", "तापु=बुखार | ब्याली संज्या=कल शाम | चढ़ि=चढ़ा", []),
    ("जख्म कल बिल्कुल सूख गया।", "जखम ब्याली पुरै सुखि गे।", "jakham byālī purai sukhi ge.", "ja-kham bya-li pu-rai su-khi ge", "जखम=जख्म | ब्याली=कल | सुखि गे=सूख गया", []),
    ("गला अब साफ हो गया।", "घँडटु अब सापु ह्वे गे।", "gha~ḍaṭu ab sāpu hve ge.", "ghan-da-tu ab sa-pu hwe ge", "घँडटु=गला | अब=अब | सापु ह्वे गे=साफ हो गया", []),
    ("सूजन कल बहुत ज्यादा थी।", "सूज ब्याली भौत चढी छी।", "sūj byālī bhaut chaṛhī chhī.", "suj bya-li bhaut chad-hi chhi", "सूज=सूजन | ब्याली=कल | भौत चढी छी=बहुत ज्यादा थी", []),
    ("पैर कल चलने में असमर्थ था।", "गोड़ ब्याली हिंडण मा लाचार छौ।", "goṛ byālī hiṃḍaṇ mā lāchār chhau.", "god bya-li hin-dan ma la-char chhau", "गोड़=पैर | ब्याली=कल | लाचार छौ=असमर्थ था", []),
    ("कमर दर्द कल कम था।", "कम्मरपीड़ा ब्याली कम छी।", "kammarapīṛā byālī kam chhī.", "kam-mar-pi-da bya-li kam chhi", "कम्मरपीड़ा=कमर दर्द | ब्याली=कल | कम छी=कम था", []),
    ("मालिश से कल आराम मिला।", "तेळ मालिश से ब्याली चैन मिलि।", "teḷ mālish se byālī chain mili.", "tel ma-lish se bya-li chain mi-li", "तेळ मालिश=तेल मालिश | ब्याली=कल | चैन मिलि=आराम मिला", []),
    ("भूख कल बिल्कुल नहीं लगी।", "भूख ब्याली कभि नि लागि।", "bhūkh byālī kabhi ni lāgi.", "bhukh bya-li ka-bhi ni la-gi", "भूख=भूख | ब्याली=कल | कभि नि लागि=बिल्कुल नहीं लगी", []),
    ("चक्कर अब पूरी तरह रुक गए।", "घिरनी अब पुरि थमि गे।", "ghiranī ab puri thami ge.", "ghir-ni ab pu-ri tha-mi ge", "घिरनी=चक्कर | अब=अब | पुरि थमि गे=पूरी रुक गई", []),

    # 21-30: Masculine subjects (exact gender match)
    ("दाजु आज गरम काढ़ा पिएंगे।", "दाजु आजि तातू काड़ो पीला।", "dāju āji tātū kāṛo pīlā.", "da-ju a-ji ta-tu ka-do pi-la", "दाजु=बड़ा भाई | आजि=आज | तातू काड़ो=गर्म काढ़ा | पीला=पिएंगे", []),
    ("बुबा कल जांच कराने जाएंगे।", "बुबा भोल जाँच कराण जाला।", "bubā bhol jā~ch karāṇ jālā.", "bu-ba bhol janch ka-ran ja-la", "बुबा=पिता जी | भोल=कल | जाँच कराण जाला=जांच कराने जाएंगे", []),
    ("भाई अब आराम से सोएगा।", "भै अब सुख से सोलो।", "bhai ab sukh se solo.", "bhai ab sukh se so-lo", "भै=भाई | अब=अब | सुख से सोलो=आराम से सोएगा", []),
    ("काका कल कमजोरी बताएंगे।", "काका भोल कमजुरी बतला।", "kākā bhol kamajurī batalā.", "ka-ka bhol kam-ju-ri bat-la", "काका=चाचा | भोल=कल | कमजुरी बतला=कमजोरी बताएंगे", []),
    ("दादा जी कल टहलने जाएंगे।", "दादा जी भोल हिंडण जाला।", "dādā jī bhol hiṃḍaṇ jālā.", "da-da ji bhol hin-dan ja-la", "दादा जी=दादा जी | भोल=कल | हिंडण जाला=टहलने जाएंगे", []),
    ("लड़का कल खांसी से परेशान था।", "नौनु ब्याली खंसी से हैरान छौ।", "naunu byālī khaṃsī se hairān chhau.", "nau-nu bya-li khan-si se hai-ran chhau", "नौनु=लड़का | ब्याली=कल | खंसी से हैरान छौ=खांसी से परेशान था", []),
    ("नेगी जी कल कमजोरी बताएंगे।", "नेगी जी भोल कमजोरी बतला।", "negī jī bhol kamajorī batalā.", "ne-gi ji bhol kam-jo-ri bat-la", "नेगी जी=नेगी जी | भोल=कल | कमजोरी बतला=कमजोरी बताएंगे", [{"surface": "नेगी", "type": "person", "copied_verbatim": True}]),
    ("रावत जी कल घाव दिखाएंगे।", "रावत जी भोल घाउ दिखौला।", "rāvat jī bhol ghāu dikhaulā.", "ra-wat ji bhol gha-u di-khau-la", "रावत जी=रावत जी | भोल=कल | घाउ दिखौला=घाव दिखाएंगे", [{"surface": "रावत", "type": "person", "copied_verbatim": True}]),
    ("पिता जी कल दवाखाना गए।", "बुबा ब्याली दवाखाना गिन।", "bubā byālī davākhānā gin.", "bu-ba bya-li da-wa-kha-na gin", "बुबा=पिता जी | ब्याली=कल | दवाखाना गिन=दवाखाना गए", []),
    ("चाचा ने कल गर्म भाप ली।", "काका न ब्याली ताति भाप ल्ही।", "kākā na byālī tāti bhāp lhī.", "ka-ka na bya-li ta-ti bhap lhi", "काका न=चाचा ने | ब्याली=कल | ताति भाप ल्ही=गर्म भाप ली", []),

    # 31-40: Feminine subjects (exact gender match)
    ("दिदी पहले बहुत बीमार थी।", "दिदी पैली भौत बिमार छी।", "didī pailī bhaut bimār chhī.", "di-di pai-li bhaut bi-mar chhi", "दिदी=दीदी | पैली=पहले | भौत बिमार छी=बहुत बीमार थी", []),
    ("ब्वै कल घर वापस लौटीं।", "ब्वै ब्याली घौर बौड़िन।", "bwai byālī ghaur bauṛin.", "bwai bya-li ghaur bau-din", "ब्वै=माँ | ब्याली=कल | घौर बौड़िन=घर लौटीं", []),
    ("बहन कल बुखार में थी।", "भुली ब्याली ज्वर मा छी।", "bhulī byālī jvar mā chhī.", "bhu-li bya-li jwar ma chhi", "भुली=बहन | ब्याली=कल | ज्वर मा छी=बुखार में थी", []),
    ("काकी ने कल लेप लगाया।", "काकी न ब्याली लेप लगै।", "kākī na byālī lep lagai.", "ka-ki na bya-li lep la-gai", "काकी न=चाची ने | ब्याली=कल | लेप लगै=लेप लगाया", []),
    ("दादी ने कल गोलियां खाईं।", "दादी न ब्याली गोलियां खैं।", "dādī na byālī goliyāṃ khaiṃ.", "da-di na bya-li go-li-yan khain", "दादी न=दादी ने | ब्याली=कल | गोलियां खैं=गोलियां खाईं", []),
    ("लड़की कल आंख जांच कराएगी।", "नौनी भोल आँखि जँचौलि।", "naunī bhol ā~khi ja~chauli.", "nau-ni bhol an-khi jan-chau-li", "नौनी=लड़की | भोल=कल | आँखि जँचौलि=आंख जांच कराएगी", []),
    ("सुनीता आज दवाखाना जाएगी।", "सुनीता आजि दवाखाना जलि।", "sunītā āji davākhānā jali.", "su-ni-ta a-ji da-wa-kha-na ja-li", "सुनीता=सुनीता | आजि=आज | दवाखाना जलि=दवाखाना जाएगी", [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}]),
    ("कमला ने कल परहेज़ रखा।", "कमला न ब्याली परहेज राखि।", "kamalā na byālī parahej rākhi.", "kam-la na bya-li par-hej ra-khi", "कमला न=कमला ने | ब्याली=कल | परहेज राखि=परहेज रखा", [{"surface": "कमला", "type": "person", "copied_verbatim": True}]),
    ("बबीता कल सिरदर्द से रोई।", "बबीता ब्याली कपालपीड़ा से रोई।", "babītā byālī kapālapīṛā se roī.", "ba-bi-ta bya-li ka-pal-pi-da se ro-i", "बबीता=बबीता | ब्याली=कल | कपालपीड़ा=सिरदर्द | रोई=रोई", [{"surface": "बबीता", "type": "person", "copied_verbatim": True}]),
    ("ममता कल क्लिनिक गई थी।", "ममता ब्याली क्लिनिक गे छी।", "mamatā byālī klinik ge chhī.", "mam-ta bya-li kli-nik ge chhi", "ममता=ममता | ब्याली=कल | क्लिनिक गे छी=क्लिनिक गई थी", [{"surface": "ममता", "type": "person", "copied_verbatim": True}]),

    # 41-45: Remaining clinical statements with unique terms
    ("गीता आज गर्म दूध पिएगी।", "गीता आजि तातू दूध पीलि।", "gītā āji tātū dūdh pīli.", "gi-ta a-ji ta-tu dudh pi-li", "गीता=गीता | आजि=आज | तातू दूध=गर्म दूध | पीलि=पिएगी", [{"surface": "गीता", "type": "person", "copied_verbatim": True}]),
    ("रेखा कल रिपोर्ट लेने जाएगी।", "रेखा भोल रिपोर्ट लेण जलि।", "rekhā bhol riporṭ leṇ jali.", "re-kha bhol ri-port len ja-li", "रेखा=रेखा | भोल=कल | रिपोर्ट लेण जलि=रिपोर्ट लेने जाएगी", [{"surface": "रेखा", "type": "person", "copied_verbatim": True}]),
    ("रोगी कल उल्टी से दुखी था।", "बिमार ब्याली छ्वैंट से दुखि छौ।", "bimār byālī chhvaiṃṭ se dukhi chhau.", "bi-mar bya-li chhwaint se du-khi chhau", "बिमार=रोगी | ब्याली=कल | छ्वैंट से दुखि छौ=उल्टी से दुखी था", []),
    ("कान कल बहुत बहता था।", "कन्न ब्याली भौत बगदु छौ।", "kann byālī bhaut bagadu chhau.", "kann bya-li bhaut bag-du chhau", "कन्न=कान | ब्याली=कल | बगदु छौ=बहता था", []),
    ("नींद कल रात अच्छी आई।", "नींद ब्याली रात भलि ऐ।", "nīṃd byālī rāt bhali ai.", "nind bya-li rat bha-li ai", "नींद=नींद | ब्याली रात=कल रात | भलि ऐ=अच्छी आई", [])
]

# Update rows 120-164
for i, item in enumerate(RICH_C3):
    row = data[120 + i]
    row["hindi_devanagari"] = item[0]
    row["garhwali_devanagari"] = item[1]
    row["garhwali_roman"] = item[2]
    row["pronunciation"] = item[3]
    row["gloss"] = item[4]
    row["entities"] = item[5]

with open("data/staging/v3_candidates/B-28.raw.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

from test_b28_metrics import check_records
check_records(data)
