#!/usr/bin/env python3
"""
Generator script for Batch B-28.
Total: 165 pairs.
Cells:
- C-RELATIVE-CLAUSE-01: 60 pairs (weather_mountains, formal_written, long_15_25)
  note: जो/जु with oblique forms.
- C-RELATIVE-CLAUSE-02: 60 pairs (travel_transport, casual_peer, long_15_25)
  note: जो/जु with oblique forms.
- C-TEMPORAL-ADVERBS-01: 45 pairs (health_clinic, casual_peer, short_3_6)
  note: भोल vs ब्याली — a known confusable.
"""
import json
from pathlib import Path

# Helper to verify token lengths
# C1 & C2: long_15_25 (15 to 25 tokens, 14 <= N <= 28)
# C3: short_3_6 (3 to 6 tokens, 2 <= N <= 7)

# 60 pairs for C-RELATIVE-CLAUSE-01
# domain: weather_mountains, register: formal_written, length: long_15_25
# Relative pronouns: जु/जो, जैन, जैतैं, जैकु/जैकि/जैका, जैबटि, जैमा
DATA_C1 = [
    (
        "जो ऊंचे पर्वत साल भर सफेद बर्फ से ढके रहते हैं, वहाँ सर्दियों के मौसम में तेज ठंडी हवाएं निरंतर चलती रहती हैं।",
        "जु डांडा साल भरि गोरि हिउँ से ढक्याँ रौन्दा छन, वख जाड़ा का मैना मा ठंडी हवा लगातार चलदि रौन्दि।",
        "ju ḍāṃḍā sāl bhari gori hiu~ se ḍhakyā~ raundā chhan, vakh jāṛā kā mainā mā ṭhaṃḍī havā lagātār chaladi raundi.",
        "ju dan-da sal bha-ri go-ri hiun se dhak-yan raun-da chhan vakh ja-da ka mai-na ma than-di ha-wa la-ga-tar chal-di raun-di",
        "जु डांडा=जो पर्वत | साल भरि=साल भर | गोरि हिउँ से=बर्फ से | ढक्याँ रौन्दा छन=ढके रहते हैं | वख=वहाँ | जाड़ा का मैना मा=सर्दियों के मौसम में | ठंडी हवा=ठंडी हवा | लगातार चलदि रौन्दि=चलती रहती है",
        []
    ),
    (
        "जिस तेज तूफान ने कल रात पहाड़ों पर भारी तबाही मचाई, उसने हमारे सीढ़ीदार खेतों की पक्की मेड़ें भी तोड़ दीं।",
        "जैन तुफान न ब्याली डांडा पर भारि नुकसान करि, वैन हमारि सारि कि पक्कि मैड़ भी तोड़ी छन।",
        "jain tuphān na byālī ḍāṃḍā par bhāri nukasān kari, vain hamāri sāri ki pakki maiṛ bhī toṛī chhan.",
        "jain tu-phan na bya-li dan-da par bha-ri nuk-san ka-ri vain ha-ma-ri sa-ri ki pak-ki maid bhi to-di chhan",
        "जैन तुफान न=जिस तूफान ने | ब्याली=कल रात | डांडा पर=पहाड़ों पर | भारि नुकसान करि=तबाही मचाई | वैन=उसने | हमारि सारि कि=खेतों की | पक्कि मैड़=मेड़ें | तोड़ी छन=तोड़ दीं",
        []
    ),
    (
        "जिस खूबसूरत घाटी को स्थानीय लोग फूलों की घाटी कहते हैं, वहाँ बरसात के दिनों में रंग-बिरंगे फूल पूरी तरह खिलते हैं।",
        "जैतैं लोग फूलूं कि घाटी बोलदा छन, वख बरखा का दिनूं मा रंग-बिरंगा फूल पुरि तरै खिलदा छन।",
        "jaitaiṃ log phūlūṃ ki ghāṭī boladā chhan, vakh barakhā kā dinūṃ mā raṃga-biraṃgā phūl puri tarai khiladā chhan.",
        "jai-tain log phu-lun ki gha-ti bol-da chhan vakh bar-kha ka di-nun ma rang bi-ran-ga phul pu-ri ta-rai khi-la-da chhan",
        "जैतैं=जिसको | लोग=लोग | फूलूं कि घाटी बोलदा छन=घाटी कहते हैं | वख=वहाँ | बरखा का दिनूं मा=बरसात के दिनों में | रंग-बिरंगा फूल=फूल | खिलदा छन=खिलते हैं",
        []
    ),
    (
        "जिस पवित्र नदी का शीतल जल पहाड़ों से नीचे की ओर बहता है, उसके निर्मल किनारे श्रद्धालु बड़े प्रेम से पूजा करते हैं।",
        "जैकि नदी कु ठंडु पाणी डांडा बटि तळे बगदु च, वेका कनि सरधालु भौत मया से पूजा करदा छन।",
        "jaiki nadī ku ṭhaṃḍu pāṇī ḍāṃḍā baṭi taḷe bagadu ch, vekā kani saradhālu bhaut mayā se pūjā karadā chhan.",
        "jai-ki na-di ku than-du pa-ni dan-da ba-ti ta-le bag-du ch ve-ka ka-ni sar-dha-lu bhaut ma-ya se pu-ja kar-da chhan",
        "जैकि नदी कु=जिस नदी का | ठंडु पाणी=शीतल जल | डांडा बटि तळे बगदु च=नीचे बहता है | वेका कनि=किनारे | सरधालु=श्रद्धालु | पूजा करदा छन=पूजा करते हैं",
        []
    ),
    (
        "जिस ऊंचे पर्वत शिखर से ठंडी हवाएं चारों तरफ फैलती हैं, उस स्थान पर बादल हमेशा घने रूप में मंडराते रहते हैं।",
        "जैबटि ठंडी हवा चारु तरफ फैलदि च, वे जगा पर बादळ हमेस घणा ह्वैक मंड्रौन्दा रौन्दा छन।",
        "jaibaṭi ṭhaṃḍī havā chāru taraph phailadi ch, ve jagā par bādaḷ hames ghaṇā hvaik maṃḍraundā raundā chhan.",
        "jai-ba-ti than-di ha-wa cha-ru ta-raph phai-la-di ch ve ja-ga par ba-dal ha-mes gha-na hwaik man-draun-da raun-da chhan",
        "जैबटि=जिससे | ठंडी हवा=ठंडी हवा | फैलदि च=फैलती है | वे जगा पर=उस स्थान पर | बादळ=बादल | मंड्रौन्दा रौन्दा छन=मंडराते रहते हैं",
        []
    ),
    (
        "जिस घने जंगल में हरेला पर्व के अवसर पर नए पेड़ लगाए जाते हैं, वहाँ वन्य जीवों का प्राकृतिक आवास सुरक्षित रहता है।",
        "जैमा हरेला का वखत नया रुख लगैन जान्दा छन, वख जंगली जानवरूं कु घर पुरि तरै सुरक्षित रौन्दु च।",
        "jaimā harelā kā vakhat nayā rukh lagain jāndā chhan, vakh jaṃgalī jānavarūṃ ku ghar puri tarai surakṣit raundu ch.",
        "jai-ma ha-re-la ka va-khat na-ya rukh la-gain jan-da chhan vakh jan-ga-li jan-wa-run ku ghar pu-ri ta-rai su-rak-shit raun-du ch",
        "जैमा=जिसमें | हरेला का वखत=हरेला के समय | नया रुख लगैन जान्दा छन=पेड़ लगाए जाते हैं | वख=वहाँ | जानवरूं कु घर=आवास | सुरक्षित रौन्दु च=सुरक्षित रहता है",
        []
    ),
    (
        "जो किसान इगास बग्वाल के पावन त्योहार पर अपने खेतों में दीपक जलाते हैं, वे अपनी पारंपरिक संस्कृति को संजोकर रखते हैं।",
        "जु किसान इगास बग्वाल का त्यौहार पर अपणि सारि मा दिया बळौन्दा छन, वे अपणि पुरानी संस्कृति तैं संभालिक रखदा छन।",
        "ju kisān igās bagvāl kā tyauhār par apaṇi sāri mā diyā baḷaundā chhan, ve apaṇi purānī saṃskṛti taiṃ saṃbhālik rakhadā chhan.",
        "ju ki-san i-gas bag-wal ka tyau-har par ap-ni sa-ri ma di-ya ba-laun-da chhan ve ap-ni pu-ra-ni san-skri-ti tain sam-bha-lik rakh-da chhan",
        "जु किसान=जो किसान | इगास बग्वाल का त्यौहार पर=त्योहार पर | अपणि सारि मा=खेतों में | दिया बळौन्दा छन=दीपक जलाते हैं | वे=वे | संस्कृति तैं संभालिक रखदा छन=संस्कृति संजोकर रखते हैं",
        []
    ),
    (
        "जिस प्राकृतिक पंदेरु से ग्रामीण महिलाएं शुद्ध पेयजल घर लाती हैं, वह जलस्रोत पूरी गर्मी के मौसम में भी कभी सूखता नहीं।",
        "जैकि पंदेरु बटि गौं कि महिला पाणी घौर ल्यान्दिन, उ धारा पुरि गर्मी मा कभि नि सुख्दु च।",
        "jaiki paṃderu baṭi gauṃ ki mahilā pāṇī ghaur lyāndin, u dhārā puri garmī mā kabhi ni sukhdu ch.",
        "jai-ki pan-de-ru ba-ti gaun ki ma-hi-la pa-ni ghaur lyan-din u dha-ra pu-ri gar-mi ma ka-bhi ni sukh-du ch",
        "जैकि पंदेरु बटि=जिस जलस्रोत से | महिला=महिलाएं | पाणी घौर ल्यान्दिन=पानी घर लाती हैं | उ धारा=वह जलस्रोत | कभि नि सुख्दु च=कभी नहीं सूखता",
        []
    ),
    (
        "जो चरवाहे अपनी छाणि में रात बिताकर सुबह मवेशी चराते हैं, वे पहाड़ों की कठिन जीवनशैली का प्रतिदिन प्रत्यक्ष अनुभव करते हैं।",
        "जु ग्वाळ अपणि छाणि मा रात बितैक सबेर गोरु चरौन्दा छन, वे डांडा कि दुखि जिंदगी कु रोज अनुभव करदा छन।",
        "ju gvāḷ apaṇi chāṇi mā rāt bitaik saber goru charaundā chhan, ve ḍāṃḍā ki dukhi jiṃdagī ku roj anubhav karadā chhan.",
        "ju gwal ap-ni cha-ni ma rat bi-taik sa-ber go-ru cha-raun-da chhan ve dan-da ki du-khi jin-da-gi ku roj a-nu-bhav kar-da chhan",
        "जु ग्वाळ=जो चरवाहे | अपणि छाणि मा=छाणि में | रात बितैक=रात बिताकर | गोरु चरौन्दा छन=मवेशी चराते हैं | वे=वे | अनुभव करदा छन=अनुभव करते हैं",
        []
    ),
    (
        "जिस वसंत ऋतु में बच्चे फूलदेई का लोकपर्व बड़े उल्लास से मनाते हैं, उस समय पहाड़ों पर चारों ओर हरियाली छा जाती है।",
        "जैमा नौना फूलदेई कु त्यौहार भौत खुसि से मनौन्दा छन, वे वखत डांडा पर चारु तरफ हरियाळि छै जान्दि च।",
        "jaimā naunā phūladeī ku tyauhār bhaut khusi se manaundā chhan, ve vakhat ḍāṃḍā par chāru taraph hariyāḷi chhai jāndi ch.",
        "jai-ma nau-na phul-de-i ku tyau-har bhaut khu-si se ma-naun-da chhan ve va-khat dan-da par cha-ru ta-raph ha-ri-ya-li chhai jan-di ch",
        "जैमा=जिसमें | नौना=बच्चे | फूलदेई कु त्यौहार=फूलदेई का त्योहार | मनौन्दा छन=मनाते हैं | वे वखत=उस समय | हरियाळि छै जान्दि च=हरियाली छा जाती है",
        []
    ),
    (
        "जो बुजुर्ग नेगी जी गाँव के ऊपर वाले मंदिर में रोज जाते हैं, वे पहाड़ों के मौसम का सटीक अनुमान पहले ही लगा लेते हैं।",
        "जु बुजुर्गु नेगी जी गौं का मथला मंदर मा रोज जान्दा छन, वे डांडा का मौसम कु अंदाज पैली लगौन्दा छन।",
        "ju bujurgu negī jī gauṃ kā mathalā maṃdar mā roj jāndā chhan, ve ḍāṃḍā kā mausam ku aṃdāj pailī lagaundā chhan.",
        "ju bu-jur-gu ne-gi ji gaun ka math-la man-dar ma roj jan-da chhan ve dan-da ka mau-sam ku an-daj pai-li la-gaun-da chhan",
        "जु बुजुर्गु नेगी जी=जो बुजुर्ग नेगी जी | मंदर मा जान्दा छन=मंदिर में जाते हैं | मौसम कु अंदाज लगौन्दा छन=अनुमान लगाते हैं",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जिस पहाड़ी ढलान से रावत जी की गाय धीरे-धीरे नीचे उतरती है, उस पथरीले रास्ते पर चलना वर्षा ऋतु में अत्यंत जोखिम भरा होता है।",
        "जै डांडा कि भिर बटि रावत जी कि गौ बिस्तारै तळे उतरदि च, वे ढुंग्याळा बाटा पर हिंडण बरखा मा भौत खरु हुन्दु।",
        "jai ḍāṃḍā ki bhir baṭi rāvat jī ki gau bistārai taḷe utaradī ch, ve ḍhuṃgyāḷā bāṭā par hiṃḍaṇ barakhā mā bhaut kharu hundu.",
        "jai dan-da ki bhir ba-ti ra-wat ji ki gau bis-ta-rai ta-le ut-ra-di ch ve dhun-gya-la ba-ta par hin-dan bar-kha ma bhaut kha-ru hun-du",
        "जै डांडा कि भिर बटि=जिस ढलान से | रावत जी कि गौ=रावत जी की गाय | तळे उतरदि च=नीचे उतरती है | हिंडण भौत खरु हुन्दु=चलना कठिन होता है",
        [{"surface": "रावत", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जो लड़की सुनीता अपने गाँव के सीढ़ीदार खेतों में सुबह चढ़ती है, वह कठिन पहाड़ी उकाल पर बहुत तेजी से आगे बढ़ती है।",
        "जु नौनी सुनीता अपणा गौं कि सारि मा सबेर चढ़दि च, या डांडा का उकाल पर भौत तेजी से अगाड़ि बढ़दि।",
        "ju naunī sunītā apaṇā gauṃ ki sāri mā saber chaṛhadī ch, yā ḍāṃḍā kā ukāl par bhaut tejī se agāṛi baṛhadi.",
        "ju nau-ni su-ni-ta ap-na gaun ki sa-ri ma sa-ber chad-ha-di ch ya dan-da ka u-kal par bhaut te-ji se a-ga-di badh-di",
        "जु नौनी सुनीता=जो लड़की सुनीता | सारि मा चढ़दि च=खेतों में चढ़ती है | उकाल पर बढ़दि=उकाल पर बढ़ती है",
        [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जिस महिला बबीता ने शाम को ठंडी हवा चलने पर खिड़की बंद की, उसने घर के सभी छोटे बच्चों को ठंड से बचाया।",
        "जै महिला बबीता न ब्याली ठंडि हवा चलण पर खिड़कि बंद करि, वैन घौर का सब नाना नौनों तैं जाड़ से बचै।",
        "jai mahilā babītā na byālī ṭhaṃḍi havā chalaṇ par khiṛki baṃd kari, vain ghaur kā sab nānā naunoṃ taiṃ jāṛ se bacai.",
        "jai ma-hi-la ba-bi-ta na bya-li than-di ha-wa chal-an par khid-ki band ka-ri vain ghaur ka sab na-na nau-non tain jad se ba-chai",
        "जै महिला बबीता न=जिस महिला बबीता ने | खिड़कि बंद करि=खिड़की बंद की | नौनों तैं बचै=बच्चों को बचाया",
        [{"surface": "बबीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जो ऊंचे देवदार के घने पेड़ तेज पहाड़ी हवाओं का सामना करते हैं, उनकी मजबूत जड़ें जमीन को भूस्खलन से पूरी तरह बचाती हैं।",
        "जु ठुला दियार का रुख डांडा कि हवा कु सामना करदा छन, उनुकि मजबूत जड़ माटि तैं खिसकण से पुरि तरै बचौन्दिन।",
        "ju ṭhulā diyār kā rukh ḍāṃḍā ki havā ku sāmanā karadā chhan, unuki majabūt jaṛ māṭi taiṃ khisakaṇ se puri tarai bacaundin.",
        "ju thu-la di-yar ka rukh dan-da ki ha-wa ku sam-na kar-da chhan u-nu-ki maj-but jad ma-ti tain khi-sa-kan se pu-ri ta-rai ba-chaun-din",
        "जु ठुला रुख=जो बड़े पेड़ | हवा कु सामना करदा छन=हवाओं का सामना करते हैं | जड़ माटि तैं बचौन्दिन=जड़ें मिट्टी को बचाती हैं",
        []
    ),
    (
        "जिस गहरी खाई में बरसात के समय पानी का तेज बहाव गरजता है, वहाँ जाने से गाँव के अनुभवी बुजुर्ग सबको हमेशा मना करते हैं।",
        "जैकि गहिरि खाळ मा बरखा का वखत पाणी कु तेजु बहाव गज्जदु च, वख जाण से गौं का बुजुर्गा सबतैं कभि नि बोलदा।",
        "jaiki gahiri khāḷ mā barakhā kā vakhat pāṇī ku teju bahāv gajjadu ch, vakh jāṇ se gauṃ kā bujurgā sabataiṃ kabhi ni boladā.",
        "jai-ki ga-hi-ri khal ma bar-kha ka va-khat pa-ni ku te-ju ba-hav gaj-ja-du ch vakh jan se gaun ka bu-jur-ga sab-tain ka-bhi ni bol-da",
        "जैकि गहिरि खाळ मा=जिस गहरी खाई में | पाणी कु बहाव गज्जदु च=पानी गरजता है | बुजुर्गा नि बोलदा=बुजुर्ग मना करते हैं",
        []
    ),
    (
        "जो ठंडी धारा हिमालय की ऊंची बर्फीली चोटियों से फूटकर निकलती है, उसका जल इतना मीठा और निर्मल होता है कि सब प्रशंसा करते हैं।",
        "जु ठंडि धारा हिमाल कि चोटि बटि फुटिक निकळदि च, वेकु पाणी इतगु मीठु हुन्दु च कि सब बड़ाई करदा छन।",
        "ju ṭhaṃḍi dhārā himāl ki choṭi baṭi phuṭik nikaḷadi ch, veku pāṇī itagu mīṭhu hundu ch ki sab baṛāī karadā chhan.",
        "ju than-di dha-ra hi-mal ki cho-ti ba-ti phu-tik ni-kal-di ch ve-ku pa-ni it-gu mi-thu hun-du ch ki sab ba-da-i kar-da chhan",
        "जु ठंडि धारा=जो ठंडी धारा | चोटि बटि निकळदि च=चोटियों से निकलती है | पाणी मीठु हुन्दु च=पानी मीठा होता है",
        []
    ),
    (
        "जिस कठिन उकाल वाले रास्ते पर यात्री धीरे-धीरे ऊपर चढ़ते हैं, उस संकरी पगडंडी पर थकान के बावजूद सुंदर प्राकृतिक दृश्य दिखाई देते हैं।",
        "जै बाटा का उकाल पर जात्री बिस्तारै मथैं चढ़दा छन, वे संकरा बाटा पर सुघर डांडा दिखिन्दा छन।",
        "jai bāṭā kā ukāl par jātrī bistārai mathaiṃ chaṛhadā chhan, ve saṃkarā bāṭā par sughar ḍāṃḍā dikhindā chhan.",
        "jai ba-ta ka u-kal par jat-ri bis-ta-rai ma-thain chad-ha-da chhan ve san-kra ba-ta par su-ghar dan-da di-khin-da chhan",
        "जै बाटा का उकाल पर=जिस रास्ते के उकाल पर | मथैं चढ़दा छन=ऊपर चढ़ते हैं | सुघर डांडा दिखिन्दा छन=सुंदर पहाड़ दिखाई देते हैं",
        []
    ),
    (
        "जो घने सफेद बादल शाम के समय चारों तरफ पहाड़ों को घेर लेते हैं, वे रात होते ही हल्की-हल्की ठंडी फुहारें बरसाने लगते हैं।",
        "जु गोरा बादळ ब्याली का वखत चारु तरफ डांडा तैं घेरदा छन, वे रात हुन्दै नानि-नानि बरखा करण बैठदा छन।",
        "ju gorā bādaḷ byālī kā vakhat chāru taraph ḍāṃḍā taiṃ gheradā chhan, ve rāt hundai nāni-nāni barakhā karaṇ baiṭhadā chhan.",
        "ju go-ra ba-dal bya-li ka va-khat cha-ru ta-raph dan-da tain gher-da chhan ve rat hun-dai na-ni na-ni bar-kha ka-ran bai-thda chhan",
        "जु गोरा बादळ=जो सफेद बादल | डांडा तैं घेरदा छन=पहाड़ों को घेरते हैं | बरखा करण बैठदा छन=बरसाने लगते हैं",
        []
    ),
    (
        "जिस छोटे बच्चे ने पहली बार पहाड़ों पर गिरती हुई बर्फ देखी, वह खुशी से उछलकर अपने माता-पिता को बुलाने बाहर दौड़ा।",
        "जैन नानु नौनु न पैली बार डांडा पर हिउँ पड़दि देखि, उ खुसि से उफळिक अपणा मा-बुबा तैं बुलौण बाहिर भागी।",
        "jain nānu naunu na pailī bār ḍāṃḍā par hiu~ paṛadī dekhi, u khusi se uphaḷik apaṇā mā-bubā taiṃ bulauṇ bāhir bhāgī.",
        "jain na-nu nau-nu na pai-li bar dan-da par hiun pad-di de-khi u khu-si se u-pha-lik ap-na ma bu-ba tain bu-laun ba-hir bha-gi",
        "जैन नानु नौनु न=जिस छोटे बच्चे ने | हिउँ पड़दि देखि=बर्फ देखी | मा-बुबा तैं बुलौण=माता-पिता को बुलाने | बाहिर भागी=बाहर दौड़ा",
        []
    ),
    # pairs 21 to 60 for C1:
    (
        "जो ठंडी हवा शाम को उत्तर दिशा की बर्फीली चोटियों से आती है, वह पूरे गाँव के घरों में कंपकंपी पैदा कर देती है।",
        "जु ठंडि हवा ब्याली उत्तर दिशा कि चोटि बटि औन्दि च, या पुर गौं का घौरूं मा कांप पैदा करदि।",
        "ju ṭhaṃḍī havā byālī uttar dishā ki choṭi baṭi aundi ch, yā pur gauṃ kā ghaurūṃ mā kāṃp paidā karadi.",
        "ju than-di ha-wa bya-li ut-tar di-sha ki cho-ti ba-ti aun-di ch ya pur gaun ka ghaun-run ma kamp pai-da kar-di",
        "जु ठंडि हवा=जो ठंडी हवा | चोटि बटि औन्दि च=चोटियों से आती है | कांप पैदा करदि=कंपकंपी पैदा करती है",
        []
    ),
    (
        "जिस पुराने मक्के के खेत में जंगली जानवर रात को घुस आते हैं, वहाँ किसान पूरी रात जागकर पहरा देते हैं।",
        "जैकि मुंगरि कि सारि मा जंगली जानवर रात मा औन्दा छन, वख किसान पुरि रात जागिक पहरो दिन्दा छन।",
        "jaiki muṃgari ki sāri mā jaṃgalī jānavar rāt mā aundā chhan, vakh kisān puri rāt jāgik paharo dindā chhan.",
        "jai-ki mun-gri ki sa-ri ma jan-ga-li jan-war rat ma aun-da chhan vakh ki-san pu-ri rat ja-gik pah-ro din-da chhan",
        "जैकि सारि मा=जिस खेत में | जानवर औन्दा छन=जानवर आते हैं | पहरो दिन्दा छन=पहरा देते हैं",
        []
    ),
    (
        "जो घने जंगल पहाड़ों की ऊंची चोटियों की रक्षा करते हैं, वे वर्षा ऋतु में भूस्खलन की घटनाओं को पूरी तरह रोकते हैं।",
        "जु घणा जंगल डांडा कि मथलि चोटि कि रखवाळि करदा छन, वे बरखा का वखत भिर खिसकण से रोकदा छन।",
        "ju ghaṇā jaṃgal ḍāṃḍā ki mathali choṭi ki rakhavāḷi karadā chhan, ve barakhā kā vakhat bhir khisakaṇ se rokadā chhan.",
        "ju gha-na jan-gal dan-da ki math-li cho-ti ki rakh-wa-li kar-da chhan ve bar-kha ka va-khat bhir khi-sa-kan se rok-da chhan",
        "जु घणा जंगल=जो घने जंगल | रखवाळि करदा छन=रक्षा करते हैं | खिसकण से रोकदा छन=रोकते हैं",
        []
    ),
    (
        "जिस सीढ़ीदार खेत में हमने पिछले महीने मंडुआ बोया था, वहाँ अब हरी-हरी नई फसल पूरी तरह लहलहाने लगी है।",
        "जैकि सारि मा हमन पैली का मैना मंडुवा बोयो छौ, वख अब नयि हरयि फसळ भलि तरै लहलहौण बैठी।",
        "jaiki sāri mā haman pailī kā mainā maṇḍuvā boyo chhau, vakh ab nayi haryi phasaḷ bhali tarai lahalahauṇ baiṭhī.",
        "jai-ki sa-ri ma ha-man pai-li ka mai-na man-du-wa bo-yo chhau vakh ab na-yi har-yi pha-sal bha-li ta-rai lah-la-haun bai-thi",
        "जैकि सारि मा=जिस खेत में | मंडुवा बोयो छौ=मंडुआ बोया था | फसळ लहलहौण बैठी=फसल लहलहाने लगी",
        []
    ),
    (
        "जो ठंडी रातें शरद ऋतु के प्रारंभ में पहाड़ों पर आती हैं, उन दिनों लोग घरों के भीतर अंगीठी सुलगाकर बैठते हैं।",
        "जु ठंडि रात डांडा मा जाड़ा का शुरू मा औन्दिन, उन दिनूं मनखि घौर का भीतर अँगेठि लगैक बैठदा छन।",
        "ju ṭhaṃḍi rāt ḍāṃḍā mā jāṛā kā shurū mā aundin, un dinūṃ manakhi ghaur kā bhītar a~geṭhi lagaik baiṭhadā chhan.",
        "ju than-di rat dan-da ma ja-da ka shu-ru ma aun-din un di-nun man-khi ghaur ka bhi-tar an-ge-thi la-gaik bai-thda chhan",
        "जु ठंडि रात=जो ठंडी रातें | औन्दिन=आती हैं | अँगेठि लगैक बैठदा छन=अंगीठी सुलगाकर बैठते हैं",
        []
    ),
    (
        "जिस विशाल पाषाण खंड को भारी वर्षा ने पहाड़ी से नीचे धकेला, उसने नीचे बहने वाले छोटे नाले का रास्ता रोक दिया।",
        "जै ढुंगा तैं भारि बरखा न डांडा बटि तळे ढकेलि, वैन तळे बगणि गाड़ कु बाटो रोकि दे।",
        "jai ḍhuṃgā taiṃ bhāri barakhā na ḍāṃḍā baṭi taḷe ḍhakeli, vain taḷe bagaṇi gāṛ ku bāṭo roki de.",
        "jai dhun-ga tain bha-ri bar-kha na dan-da ba-ti ta-le dha-ke-li vain ta-le bag-ni gad ku ba-to ro-ki de",
        "जै ढुंगा तैं=जिस पत्थर को | बरखा न ढकेलि=बारिश ने धकेला | बाटो रोकि दे=रास्ता रोक दिया",
        []
    ),
    (
        "जो नदियां हिमालय की ऊंची चोटियों से निकलकर मैदानी क्षेत्रों की ओर बहती हैं, वे संपूर्ण प्रदेश की भूमि को उपजाऊ बनाती हैं।",
        "जु नदियां हिमाल कि डांडा बटि निकळिक मैदोन जान्दिन, वे पुर प्रदेश कि माटि तैं उपजाऊ बणौन्दिन।",
        "ju nadīyāṃ himāl ki ḍāṃḍā baṭi nikaḷik maidon jāndin, ve pur pradesh ki māṭi taiṃ upajāū baṇaundin.",
        "ju na-di-yan hi-mal ki dan-da ba-ti ni-ka-lik mai-don jan-din ve pur pra-desh ki ma-ti tain up-ja-u ba-naun-din",
        "जु नदियां=जो नदियां | निकळिक जान्दिन=निकलकर बहती हैं | उपजाऊ बणौन्दिन=उपजाऊ बनाती हैं",
        []
    ),
    (
        "जिस सुरम्य वातावरण में पहाड़ी पक्षी सुबह-सवेरे मधुर स्वर में चहचहाते हैं, वहाँ का प्राकृतिक सौंदर्य मन को अत्यंत शांत कर देता है।",
        "जैमा चखुळा सबेर-सबेर मीठु बोलदा छन, वे जगा कु सुघर रूप मन तैं भौत शांति दिन्दु च।",
        "jaimā chakhuḷā saber-saber mīṭhu boladā chhan, ve jagā ku sughar rūp man taiṃ bhaut shāṃti dindu ch.",
        "jai-ma cha-khu-la sa-ber sa-ber mi-thu bol-da chhan ve ja-ga ku su-ghar rup man tain bhaut shan-ti din-du ch",
        "जैमा=जिसमें | चखुळा बोलदा छन=पक्षी चहचहाते हैं | शांति दिन्दु च=शांति देता है",
        []
    ),
    (
        "जो पगडंडी पहाड़ी गाँव को नीचे मुख्य सड़क से जोड़ने का कार्य करती है, उस पर भारी बर्फबारी के बाद चलना असंभव हो जाता है।",
        "जु बाटो गौं तैं तळा सड़कि दगड़ि जोड़दु च, वे पर भारि हिउँ पड़ण बाद हिंडण मुस्किल हुन्दु।",
        "ju bāṭo gauṃ taiṃ taḷā saṛki dagaṛi joṛadu ch, ve par bhāri hiu~ paṛaṇ bād hiṃḍaṇ muskil hundu.",
        "ju ba-to gaun tain ta-la sad-ki da-gdi jor-du ch ve par bha-ri hiun pad-an bad hin-dan mus-kil hun-du",
        "जु बाटो=जो रास्ता | सड़कि दगड़ि जोड़दु च=सड़क से जोड़ता है | हिंडण मुस्किल हुन्दु=चलना कठिन होता है",
        []
    ),
    (
        "जिस सुंदर चोटी से चारों ओर के विशाल हिमशिखर स्पष्ट रूप से दिखाई देते हैं, उस ऊंचाई पर हवा का दबाव बहुत कम रहता है।",
        "जै डांडा कि चोटि बटि चारु तरफ का हिमाल साफ़ दिखिन्दा छन, वख हवा कु दबाव भौत कम रौन्दु।",
        "jai ḍāṃḍā ki choṭi baṭi chāru taraph kā himāl sāph dikhindā chhan, vakh havā ku dabāv bhaut kam raundu.",
        "jai dan-da ki cho-ti ba-ti cha-ru ta-raph ka hi-mal saf di-khin-da chhan vakh ha-wa ku da-bav bhaut kam raun-du",
        "जै चोटि बटि=जिस चोटी से | हिमाल दिखिन्दा छन=हिमशिखर दिखाई देते हैं | हवा कम रौन्दु=हवा कम रहती है",
        []
    ),
    (
        "जो वन्य जीव गर्मियों के मौसम में ऊंची पर्वत श्रृंखलाओं की ओर चले जाते हैं, वे सर्दी आते ही नीचे जंगलों में लौट आते हैं।",
        "जु जंगली जानवर गर्मी मा मथला डांडा जान्दा छन, वे जाड़ औन्दै तळा जंगल मा बौड़िक औन्दा छन।",
        "ju jaṃgalī jānavar garmī mā mathalā ḍāṃḍā jāndā chhan, ve jāṛ aundai taḷā jaṃgal mā bauṛik aundā chhan.",
        "ju jan-ga-li jan-war gar-mi ma math-la dan-da jan-da chhan ve jad aun-dai ta-la jan-gal ma bau-dik aun-da chhan",
        "जु जानवर=जो जीव | डांडा जान्दा छन=पहाड़ों पर जाते हैं | बौड़िक औन्दा छन=लौट आते हैं",
        []
    ),
    (
        "जिस स्वच्छ जलधारा के निकट गाँव के लोग विश्राम करते हैं, वहाँ की ठंडी छाया यात्रियों की सारी थकान तुरंत मिटा देती है।",
        "जै ठंडि धारा का नजीक गौं का मनखि बैठदा छन, वख कि छांव जात्रियों कि सब थकान मिटौन्दि च।",
        "jai ṭhaṃḍi dhārā kā najīk gauṃ kā manakhi baiṭhadā chhan, vakh ki chāṃv jātriyoṃ ki sab thakān miṭaundi ch.",
        "jai than-di dha-ra ka na-jik gaun ka man-khi bai-thda chhan vakh ki chanw jat-ri-yon ki sab tha-kan mi-taun-di ch",
        "जै धारा का नजीक=जिस धारा के पास | मनखि बैठदा छन=लोग बैठते हैं | थकान मिटौन्दि च=थकान मिटाती है",
        []
    ),
    (
        "जो किसान अपनी फसलों को ओलावृष्टि से सुरक्षित रखने का प्रयास करते हैं, वे मौसम विभाग की चेतावनियों पर सदैव सतर्क दृष्टि रखते हैं।",
        "जु किसान अपणि फसळ तैं गढ़ों से बचौण चहन्दा छन, वे मौसम कि खबर पर हमेस ध्यान रखदा छन।",
        "ju kisān apaṇi phasaḷ taiṃ gaṛhoṃ se bacauṇ chahandā chhan, ve mausam ki khabar par hames dhyān rakhadā chhan.",
        "ju ki-san ap-ni pha-sal tain ga-dhon se ba-chaun cha-han-da chhan ve mau-sam ki kha-bar par ha-mes dhyan rakh-da chhan",
        "जु किसान=जो किसान | फसळ तैं बचौण चहन्दा छन=फसलों को बचाना चाहते हैं | ध्यान रखदा छन=ध्यान रखते हैं",
        []
    ),
    (
        "जिस ढलान पर ग्रामीणों ने मिलकर नए बांज और बुरांश के पौधे रोपे, उस क्षेत्र में मिट्टी का कटाव अब पूरी तरह थम गया है।",
        "जै भिर पर गौं का मनखियों न बंज अर बुरांस लगैन, वे जगा माटि कु खिसकण अब थमि गे च।",
        "jai bhir par gauṃ kā manakhiyoṃ na baṃj ar burāṃs lagain, ve jagā māṭi ku khisakaṇ ab thami ge ch.",
        "jai bhir par gaun ka man-khi-yon na banj ar bu-rans la-gain ve ja-ga ma-ti ku khi-sa-kan ab tha-mi ge ch",
        "जै भिर पर=जिस ढलान पर | पौधे लगैन=पौधे लगाए | खिसकण थमि गे=कटाव थम गया",
        []
    ),
    (
        "जो तेज धूप सुबह पहाड़ों की पूर्वी दिशा पर सबसे पहले पड़ती है, वह रातभर की जमी हुई ठंड को धीरे-धीरे पिघला देती है।",
        "जु तेज घाम सबेर डांडा का पूरब तरफ पैली पड़दु च, उ रातभरि कि जाड़ तैं बिस्तारै पिघळौन्दु च।",
        "ju tej ghām saber ḍāṃḍā kā pūrab taraph pailī paṛadu ch, u rātabhari ki jāṛ taiṃ bistārai pighaḷaundu ch.",
        "ju tej gham sa-ber dan-da ka pu-rab ta-raph pai-li pad-du ch u rat-bha-ri ki jad tain bis-ta-rai pi-gha-laun-du ch",
        "जु तेज घाम=जो तेज धूप | पैली पड़दु च=पहले पड़ती है | जाड़ तैं पिघळौन्दु च=ठंड पिघलाती है",
        []
    ),
    (
        "जिस विशाल पाषाण पर प्राचीन काल के चिन्ह अंकित हैं, उस पवित्र शिला की पूजा गाँव के लोग श्रद्धापूर्वक प्रतिवर्ष करते हैं।",
        "जै ठुला ढुंगा पर पुराणा निसान बण्याँ छन, वे पुज्य ढुंगा कि पूजा गौं का मनखि सरधा से करदा छन।",
        "jai ṭhulā ḍhuṃgā par purāṇā nisān baṇyā~ chhan, ve pujya ḍhuṃgā ki pūjā gauṃ kā manakhi saradhā se karadā chhan.",
        "jai thu-la dhun-ga par pu-ra-na ni-san ban-yan chhan ve puj-ya dhun-ga ki pu-ja gaun ka man-khi sar-dha se kar-da chhan",
        "जै ढुंगा पर=जिस पत्थर पर | निसान बण्याँ छन=चिन्ह बने हैं | पूजा करदा छन=पूजा करते हैं",
        []
    ),
    (
        "जो शीतल बयार शाम होते ही पर्वतीय घाटियों से ऊपर की ओर उठती है, वह संपूर्ण परिवेश को सुखद ठंडक से भर देती है।",
        "जु ठंडि हवा ब्याली हुन्दै डांडा कि घाटी बटि मथैं औन्दि च, उ पुर वातावरण मा अच्छि ठंडक भरि दिन्दी।",
        "ju ṭhaṃḍi havā byālī hundai ḍāṃḍā ki ghāṭī baṭi mathaiṃ aundi ch, u pur vātāvaraṇ mā acchi ṭhaṃḍak bhari dindī.",
        "ju than-di ha-wa bya-li hun-dai dan-da ki gha-ti ba-ti ma-thain aun-di ch u pur va-ta-va-ran ma ach-chi than-dak bha-ri din-di",
        "जु ठंडि हवा=जो ठंडी हवा | घाटी बटि औन्दि च=घाटी से उठती है | ठंडक भरि दिन्दी=ठंडक भर देती है",
        []
    ),
    (
        "जिस पुराने जलाशय के किनारे पशु चरने आते हैं, उसके चारों ओर फैली हरी घास मवेशियों के लिए उत्तम आहार मानी जाती है।",
        "जै पुराणा ताळ का कनि गोरु चरणा औन्दा छन, वेका चारु तरफ कि हरयि गास गोरूं खातिर भलि हुन्दि।",
        "jai purāṇā tāḷ kā kani goru charaṇā aundā chhan, vekā chāru taraph ki haryi gās gorūṃ khātir bhali hundi.",
        "jai pu-ra-na tal ka ka-ni go-ru char-na aun-da chhan ve-ka cha-ru ta-raph ki har-yi gas go-run kha-tir bha-li hun-di",
        "जै ताळ का कनि=जिस जलाशय के किनारे | गोरु चरणा औन्दा छन=पशु आते हैं | गास भलि हुन्दि=घास अच्छी होती है",
        []
    ),
    (
        "जो ऊंचे शिखर सूर्योदय के समय स्वर्णिम आभा से चमक उठते हैं, उनका भव्य आलोक दूर-दूर तक के पर्यटकों को आकर्षित करता है।",
        "जु डांडा घाम लगण पर सुनरा चमकदा छन, उनुकु सुघर रूप दूर-दूर का सैलानियों तैं मोह्न्दु च।",
        "ju ḍāṃḍā ghām lagaṇ par sunarā chamakadā chhan, unuku sughar rūp dūr-dūr kā sailāniyoṃ taiṃ mohndu ch.",
        "ju dan-da gham la-gan par sun-ra cha-mak-da chhan u-nu-ku su-ghar rup dur dur ka sai-la-ni-yon tain mohn-du ch",
        "जु डांडा=जो पर्वत | चमकदा छन=चमकते हैं | सैलानियों तैं मोह्न्दु च=पर्यटकों को आकर्षित करता है",
        []
    ),
    (
        "जिस मार्ग पर हर साल सर्दियों में अत्यधिक पाला जम जाता है, उस पर चलने वाले वाहनों को विशेष सावधानी बरतनी पड़ती है।",
        "जै बाटा पर हर साल जाड़ा मा भौत पाळो पड़दु च, वे पर चलणि गाड़ियां तैं भौत संभळिक चलण चइन्द।",
        "jai bāṭā par har sāl jāṛā mā bhaut pāḷo paṛadu ch, ve par chalaṇi gāṛiyāṃ taiṃ bhaut saṃbhaḷik chalaṇ chaïnd.",
        "jai ba-to par har sal ja-da ma bhaut pa-lo pad-du ch ve par chal-ni ga-di-yan tain bhaut sam-bha-lik chal-an chaind",
        "जै बाटा पर=जिस रास्ते पर | पाळो पड़दु च=पाला जमता है | संभळिक चलण चइन्द=सावधानी बरतनी पड़ती है",
        []
    ),
    (
        "जो किसान वर्षा की पहली बूंद पड़ते ही अपने खेतों को जोतना आरंभ करते हैं, वे समय पर उत्तम उपज प्राप्त करते हैं।",
        "जु किसान बरखा कि पैलि बूंद पड़तै अपणि सारि जोतदा छन, वे वखत पर अच्छि फसळ पाँन्दा छन।",
        "ju kisān barakhā ki paili būṃd paṛatai apaṇi sāri jotadā chhan, ve vakhat par acchi phasaḷ pā~ndā chhan.",
        "ju ki-san bar-kha ki pai-li bund pad-tai ap-ni sa-ri jot-da chhan ve va-khat par ach-chi pha-sal pan-da chhan",
        "जु किसान=जो किसान | सारि जोतदा छन=खेत जोतते हैं | अच्छि फसळ पाँन्दा छन=उपज प्राप्त करते हैं",
        []
    ),
    (
        "जिस पर्वतीय भूभाग में औषधीय जड़ी-बूटियां प्रचुर मात्रा में उगती हैं, उस समृद्ध वन क्षेत्र का संरक्षण स्थानीय समुदाय करता है।",
        "जै डांडा का इलाका मा जड़ी-बूटी खूब हुन्दिन, वे सुघर जंगल कि रखवाळि गौं का मनखि करदा छन।",
        "jai ḍāṃḍā kā ilākā mā jaṛī-būṭī khūb hundin, ve sughar jaṃgal ki rakhavāḷi gauṃ kā manakhi karadā chhan.",
        "jai dan-da ka i-la-ka ma ja-di bu-ti khub hun-din ve su-ghar jan-gal ki rakh-wa-li gaun ka man-khi kar-da chhan",
        "जै डांडा का इलाका मा=जिस भूभाग में | जड़ी-बूटी हुन्दिन=जड़ी-बूटियां उगती हैं | रखवाळि करदा छन=संरक्षण करते हैं",
        []
    ),
    (
        "जो ठंडे झरने घने बांज के वनों के मध्य से कल-कल बहते हैं, उनका निर्मल जल सदैव आरोग्यवर्धक माना जाता है।",
        "जु ठंडा धारा बांझ का जंगल का बीच बटि बगदा छन, उनुकु चोखु पाणी हमेस स्वास्थ खातिर भलु हुन्दु।",
        "ju ṭhaṃḍā dhārā bāṃjh kā jaṃgal kā bīch baṭi bagadā chhan, unuku chokhu pāṇī hames svāsth khātir bhalu hundu.",
        "ju than-da dha-ra banjh ka jan-gal ka bich ba-ti bag-da chhan u-nu-ku cho-khu pa-ni ha-mes swasth kha-tir bha-lu hun-du",
        "जु ठंडा धारा=जो ठंडे झरने | जंगल का बीच बटि बगदा छन=जंगलों के मध्य बहते हैं | पाणी भलु हुन्दु=जल अच्छा होता है",
        []
    ),
    (
        "जिस संकरी घाटी में शाम होते ही कोहरा पूरी तरह छा जाता है, वहाँ दूर-दूर तक देखना अत्यंत कठिन हो जाता है।",
        "जै संकरि घाटी मा ब्याली हुन्दै धुँवा छै जान्दु च, वख दूर तकि देखण भौत खरु ह्वे जान्दु।",
        "jai saṃkari ghāṭī mā byālī hundai dhu~vā chhai jāndu ch, vakh dūr taki dekhaṇ bhaut kharu hve jāndu.",
        "jai san-kri gha-ti ma bya-li hun-dai dhun-wa chhai jan-du ch vakh dur ta-ki de-khan bhaut kha-ru hwe jan-du",
        "जै संकरि घाटी मा=जिस घाटी में | धुँवा छै जान्दु च=कोहरा छा जाता है | देखण खरु ह्वे जान्दु=देखना कठिन हो जाता है",
        []
    ),
    (
        "जो ग्रामीण युवा पहाड़ों पर नई तकनीक से बागवानी का काम करते हैं, वे अपनी भूमि पर आत्मनिर्भरता का नया मार्ग बनाते हैं।",
        "जु नौना डांडा मा नयि तकनीक से बगीचा बणौन्दा छन, वे अपणि जमीन पर खुद कु बाटो बणौन्दा छन।",
        "ju naunā ḍāṃḍā mā nayi takanīk se bagīchā baṇaundā chhan, ve apaṇi jamīn par khud ku bāṭo baṇaundā chhan.",
        "ju nau-na dan-da ma na-yi tak-nik se ba-gi-cha ba-naun-da chhan ve ap-ni ja-min par khud ku ba-to ba-naun-da chhan",
        "जु नौना=जो युवा | बगीचा बणौन्दा छन=बागवानी करते हैं | बाटो बणौन्दा छन=मार्ग बनाते हैं",
        []
    ),
    (
        "जिस प्राचीन मंदिर के परिसर में वर्ष भर शांत वातावरण रहता है, उस पवित्र स्थान पर पहुंचकर मन को असीम शांति मिलती है।",
        "जै पुराणा मंदर मा साल भरि शांत वातावरण रौन्दु च, वे जगा पुँछिक मन तैं भौत शांति मिलदि च।",
        "jai purāṇā maṃdar mā sāl bhari shāṃt vātāvaraṇ raundu ch, ve jagā pu~chik man taiṃ bhaut shāṃti miladi ch.",
        "jai pu-ra-na man-dar ma sal bha-ri shan-t va-ta-va-ran raun-du ch ve ja-ga pun-chik man tain bhaut shan-ti mi-la-di ch",
        "जै मंदर मा=जिस मंदिर में | शांत वातावरण रौन्दु च=शांत वातावरण रहता है | शांति मिलदि च=शांति मिलती है",
        []
    ),
    (
        "जो गहरी गुफाएं पहाड़ों के ऊंचे पत्थरों के भीतर छिपी हैं, उनके भीतर प्राचीन समय में ऋषि-मुनि तपस्या किया करते थे।",
        "जु गहिरि उड्यार डांडा का ढुंगों का भीतर छिप्याँ छन, उनुका भीतर पुरोणा वखत मा मुनि तपस्या करदा छा।",
        "ju gahiri uḍyār ḍāṃḍā kā ḍhuṃgoṃ kā bhītar chipyā~ chhan, unukā bhītar puroṇā vakhat mā muni tapasyā karadā chhā.",
        "ju ga-hi-ri ud-yar dan-da ka dhun-gon ka bhi-tar chhip-yan chhan u-nu-ka bhi-tar pu-ro-na va-khat ma mu-ni ta-pas-ya kar-da chha",
        "जु गहिरि उड्यार=जो गुफाएं | छिप्याँ छन=छिपी हैं | तपस्या करदा छा=तपस्या करते थे",
        []
    ),
    (
        "जिस ढलान पर बुरांश के लाल फूल चैत्र मास में खिलते हैं, वह पूरा पहाड़ लाल रंग की चादर से ढका हुआ प्रतीत होता है।",
        "जै भिर पर बुरांस का राता फूल चैत मा खिलदा छन, उ पुर डांडा राता निसान चन दिखन्दु च।",
        "jai bhir par burāṃs kā rātā phūl chait mā khiladā chhan, u pur ḍāṃḍā rātā nisān chan dikhandu ch.",
        "jai bhir par bu-rans ka ra-ta phul chait ma khi-la-da chhan u pur dan-da ra-ta ni-san chan di-khan-du ch",
        "जै भिर पर=जिस ढलान पर | फूल खिलदा छन=फूल खिलते हैं | पुर डांडा दिखन्दु च=पहाड़ दिखता है",
        []
    ),
    (
        "जो चरवाहे सुबह अपनी भेड़ों को लेकर ऊंचे बुग्यालों में चले जाते हैं, वे शाम ढलते ही अपनी बकरियों के साथ लौट आते हैं।",
        "जु ग्वाळ सबेर अपणि भेड़ी लेक मथला बुग्याल जान्दा छन, वे ब्याली हुन्दै अपणि बाखरि दगड़ि बौड़िक औन्दा छन।",
        "ju gvāḷ saber apaṇi bheṛī lek mathalā bugyāl jāndā chhan, ve byālī hundai apaṇi bākharī dagaṛi bauṛik aundā chhan.",
        "ju gwal sa-ber ap-ni bhe-di lek math-la bug-yal jan-da chhan ve bya-li hun-dai ap-ni ba-kh-ri da-gdi bau-dik aun-da chhan",
        "जु ग्वाळ=जो चरवाहे | बुग्याल जान्दा छन=बुग्यालों में जाते हैं | बौड़िक औन्दा छन=लौट आते हैं",
        []
    ),
    (
        "जिस सुरम्य ताल में आसपास के ऊंचे पहाड़ों की छाया साफ दिखाई देती है, उसका निर्मल जल यात्रियों का मन मोह लेता है।",
        "जै सुघर ताळ मा डांडा कि छाया साफ़ दिखिन्दी च, वेकु चोखु पाणी जात्रियों कु मन मोहि लिन्दु।",
        "jai sughar tāḷ mā ḍāṃḍā ki chhāyā sāph dikhindī ch, veku chokhu pāṇī jātriyoṃ ku man mohi lindu.",
        "jai su-ghar tal ma dan-da ki chha-ya saf di-khin-di ch ve-ku cho-khu pa-ni jat-ri-yon ku man mo-hi lin-du",
        "जै ताळ मा=जिस ताल में | छाया दिखिन्दी च=छाया दिखाई देती है | मन मोहि लिन्दु=मन मोह लेता है",
        []
    ),
    (
        "जो ठंडी बर्फ सर्दियों में घरों की छतों पर भारी मात्रा में जमा होती है, उसे ग्रामीण लोग फावड़े से नीचे गिराते हैं।",
        "जु ठंडि हिउँ जाड़ा मा छानो पर खूब जमदि च, वेतैं गौं का मनखि कुदळि से तळे गिरौन्दा छन।",
        "ju ṭhaṃḍi hiu~ jāṛā mā chāno par khūb jamadi ch, vetaiṃ gauṃ kā manakhi kudaḷi se taḷe giraundā chhan.",
        "ju than-di hiun ja-da ma cha-no par khub ja-ma-di ch ve-tain gaun ka man-khi ku-da-li se ta-le gi-raun-da chhan",
        "जु ठंडि हिउँ=जो बर्फ | छानो पर जमदि च=छतों पर जमती है | तळे गिरौन्दा छन=नीचे गिराते हैं",
        []
    ),
    (
        "जिस पगडंडी के दोनों ओर घने छायादार वृक्ष लगे हैं, उस रास्ते पर चलने वाले पथिकों को धूप बिल्कुल नहीं सताती।",
        "जै बाटा का दुयूँ कनि छायादार रुख छन, वे पर चलणि मनखियों तैं घाम कभि नि सथौन्दु।",
        "jai bāṭā kā duyū~ kani chhāyādār rukh chhan, ve par chalaṇi manakhiyoṃ taiṃ ghām kabhi ni sathaundu.",
        "jai ba-to ka du-yun ka-ni chha-ya-dar rukh chhan ve par chal-ni man-khi-yon tain gham ka-bhi ni sa-thaun-du",
        "जै बाटा का कनि=जिस रास्ते के किनारे | रुख छन=वृक्ष हैं | घाम नि सथौन्दु=धूप नहीं सताती",
        []
    ),
    (
        "जो ऊंचे पर्वत सूर्य की पहली किरण से स्वर्णिम रंग में चमकने लगते हैं, उनका दृश्य देखने पर्यटक तड़के ही जाग जाते हैं।",
        "जु डांडा घाम कि पैलि किरण से सुनरा चमकण बैठदा छन, उनुकि सुघरता देखण सैलानी सबेरै जागदा छन।",
        "ju ḍāṃḍā ghām ki paili kiraṇ se sunarā chamakaṇ baiṭhadā chhan, unuki sugharatā dekhaṇ sailānī saberai jāgadā chhan.",
        "ju dan-da gham ki pai-li ki-ran se sun-ra cha-ma-kan bai-thda chhan u-nu-ki su-ghar-ta de-khan sai-la-ni sa-be-rai jag-da chhan",
        "जु डांडा=जो पर्वत | चमकण बैठदा छन=चमकने लगते हैं | सैलानी जागदा छन=पर्यटक जागते हैं",
        []
    ),
    (
        "जिस ढलान वाली पगडंडी पर वर्षा का पानी तेजी से बहता है, उस पर संभलकर चलना सभी यात्रियों के लिए आवश्यक होता है।",
        "जै भिर का बाटा पर बरखा कु पाणी तेजी से बगदु च, वे पर संभळिक हिंडण सब जात्रियों खातिर जरूरी हुन्दु।",
        "jai bhir kā bāṭā par barakhā ku pāṇī tejī se bagadu ch, ve par saṃbhaḷik hiṃḍaṇ sab jātriyoṃ khātir jarūrī hundu.",
        "jai bhir ka ba-ta par bar-kha ku pa-ni te-ji se bag-du ch ve par sam-bha-lik hin-dan sab jat-ri-yon kha-tir ja-ru-ri hun-du",
        "जै भिर का बाटा पर=जिस ढलान वाले रास्ते पर | पाणी बगदु च=पानी बहता है | संभळिक हिंडण जरूरी=संभलकर चलना आवश्यक",
        []
    ),
    (
        "जो बुजुर्ग लोग सदियों से इन ऊंचे पहाड़ों पर निवास कर रहे हैं, वे प्रकृति के हर छोटे-बड़े बदलाव को भली-भांति समझते हैं।",
        "जु बुजुर्गा सालूं से ये डांडा मा रौन्दा छन, वे प्रकृति का हर बदलाव तैं भलि तरै समझदा छन।",
        "ju bujurgā sālūṃ se ye ḍāṃḍā mā raundā chhan, ve prakṛti kā har badalāv taiṃ bhali tarai samajhadā chhan.",
        "ju bu-jur-ga sa-lun se ye dan-da ma raun-da chhan ve prak-ri-ti ka har bad-lav tain bha-li ta-rai sa-majh-da chhan",
        "जु बुजुर्गा=जो बुजुर्ग | डांडा मा रौन्दा छन=पहाड़ों पर रहते हैं | बदलाव समझदा छन=बदलाव समझते हैं",
        []
    ),
    (
        "जिस घने जंगल में रात को जंगली जानवर विचरण करते हैं, वहाँ के निवासी शाम ढलते ही अपने घरों के कपाट बंद कर लेते हैं।",
        "जै जंगल मा रात मा जानवर हिंडदा छन, वख का मनखि ब्याली हुन्दै अपणा घौर का द्वार बंद करदा छन।",
        "jai jaṃgal mā rāt mā jānavar hiṃḍadā chhan, vakh kā manakhi byālī hundai apaṇā ghaur kā dvār baṃd karadā chhan.",
        "jai jan-gal ma rat ma jan-war hin-da-da chhan vakh ka man-khi bya-li hun-dai ap-na ghaur ka dwar band kar-da chhan",
        "जै जंगल मा=जिस जंगल में | जानवर हिंडदा छन=जानवर घूमते हैं | द्वार बंद करदा छन=दरवाजे बंद करते हैं",
        []
    ),
    (
        "जो तेज हवाएं सर्दियों की रातों में खिड़कियों से टकराती हैं, वे घर के भीतर बैठे परिवार के सदस्यों को डरा देती हैं।",
        "जु तेज हवा जाड़ा कि रात मा खिड़कियों पर लगदिन, वे घौर का भीतर बैठा मनखियों तैं डकौन्दिन।",
        "ju tej havā jāṛā ki rāt mā khiṛkiyoṃ par lagadin, ve ghaur kā bhītar baiṭhā manakhiyoṃ taiṃ ḍakaundin.",
        "ju tej ha-wa ja-da ki rat ma khid-ki-yon par lag-din ve ghaur ka bhi-tar bai-tha man-khi-yon tain da-kaun-din",
        "जु तेज हवा=जो तेज हवाएं | लगदिन=टकराती हैं | मनखियों तैं डकौन्दिन=लोगों को डराती हैं",
        []
    ),
    (
        "जिस सुंदर उपत्यका में बसंत ऋतु के आगमन पर फूल खिलते हैं, उस घाटी का दृश्य देखने योग्य और अत्यंत मनोहारी होता है।",
        "जै सुघर घाटी मा बसंत औण पर फूल खिलदा छन, वे जगा कु रूप देखण जोग अर भौत सुघर हुन्दु।",
        "jai sughar ghāṭī mā basaṃt auṇ par phūl khiladā chhan, ve jagā ku rūp dekhaṇ jog ar bhaut sughar hundu.",
        "jai su-ghar gha-ti ma ba-sant aun par phul khi-la-da chhan ve ja-ga ku rup de-khan jog ar bhaut su-ghar hun-du",
        "जै घाटी मा=जिस घाटी में | फूल खिलदा छन=फूल खिलते हैं | रूप सुघर हुन्दु=रूप सुंदर होता है",
        []
    ),
    (
        "जो किसान समय पर अपने खेतों की सिंचाई ठंडे जलस्रोतों से करते हैं, उनकी फसलें ग्रीष्म ऋतु में भी हरी-भरी बनी रहती हैं।",
        "जु किसान वखत पर अपणि सारि तैं ठंडा पंदेरु से सींचदा छन, उनुकि फसळ गर्मी मा भी हरयि रौन्दि।",
        "ju kisān vakhat par apaṇi sāri taiṃ ṭhaṃḍā paṃderu se sīṃchadā chhan, unuki phasaḷ garmī mā bhī haryi raundi.",
        "ju ki-san va-khat par ap-ni sa-ri tain than-da pan-de-ru se sinch-da chhan u-nu-ki pha-sal gar-mi ma bhi har-yi raun-di",
        "जु किसान=जो किसान | पंदेरु से सींचदा छन=जलस्रोत से सींचते हैं | फसळ हरयि रौन्दि=फसल हरी रहती है",
        []
    ),
    (
        "जिस ऊंचे स्थान पर प्राचीन काल में प्रहरी चौकियां बनाई गई थीं, वहाँ से संपूर्ण घाटी पर नजर रखना बहुत आसान होता था।",
        "जै मथलि जगा पर पुरोणा वखत मा चौकियां बण्यीं छीं, वख बटि पुरि घाटी पर नजर रखण सौळु हुन्दु छौ।",
        "jai mathali jagā par puroṇā vakhat mā chaukiyāṃ baṇyīṃ chhīṃ, vakh baṭi puri ghāṭī par najar rakhaṇ sauḷu hundu chhau.",
        "jai math-li ja-ga par pu-ro-na va-khat ma chau-ki-yan ban-yin chhin vakh ba-ti pu-ri gha-ti par na-jar rakh-an sau-lu hun-du chhau",
        "जै जगा पर=जिस स्थान पर | चौकियां बण्यीं छीं=चौकियां बनी थीं | नजर रखण सौळु=नजर रखना आसान",
        []
    ),
]

# 60 pairs for C-RELATIVE-CLAUSE-02
# domain: travel_transport, register: casual_peer, length: long_15_25
# Relative pronouns: जु/जो, जैन, जैतैं, जैकु/जैकि/जैका, जैबटि, जैमा
DATA_C2 = [
    (
        "जो बस सुबह जल्दी मुंबई जाने के लिए बस अड्डे से निकलती है, वह यात्रियों को शाम तक उनके गंतव्य पर पहुंचा देती है।",
        "जु बस सबेर जल्दी मुंबई जाण खातिर अड्डा बटि निकळदि च, उ जात्रियों तैं ब्याली तकि पुँचै दिन्दी।",
        "ju bas saber jaldī muṃbaī jāṇ khātir aḍḍā baṭi nikaḷadi ch, u jātriyoṃ taiṃ byālī taki pu~chai dindī.",
        "ju bas sa-ber jal-di mum-bai jan kha-tir ad-da ba-ti ni-kal-di ch u jat-ri-yon tain bya-li ta-ki pun-chai din-di",
        "जु बस=जो बस | मुंबई जाण खातिर=मुंबई जाने के लिए | निकळदि च=निकलती है | पुँचै दिन्दी=पहुंचा देती है",
        [{"surface": "मुंबई", "type": "place", "copied_verbatim": True}]
    ),
    (
        "जिस चालक ने कल रात कठिन मोड़ पर गाड़ी को बहुत सावधानी से मोड़ा, उसने सभी यात्रियों की जान सकुशल बचा ली।",
        "जैन ड्राइवर न ब्याली खरो मोड़ पर गाड़ी तैं संभळिक मोड़ि, वैन सब जात्रियों कि जान बचै ल्ही।",
        "jain ḍrāīvar na byālī kharo moṛ par gāṛī taiṃ saṃbhaḷik moṛi, vain sab jātriyoṃ ki jān bacai lhī.",
        "jain drai-var na bya-li kha-ro mod par ga-di tain sam-bha-lik mo-di vain sab jat-ri-yon ki jan ba-chai lhi",
        "जैन ड्राइवर न=जिस चालक ने | मोड़ पर मोड़ि=मोड़ पर मोड़ा | जान बचै ल्ही=जान बचा ली",
        []
    ),
    (
        "जिस यात्री को लंबी पहाड़ी यात्रा में चक्कर आने लगते हैं, उसको हमेशा आगे की खिड़की वाली सीट पर बैठना चाहिए।",
        "जै जात्री तैं डांडा कि जात्रा मा चक्कर औन्दा छन, वैतैं हमेस अगाड़ि कि खिड़कि वाळि सीट पर बैठण चइन्द।",
        "jai jātrī taiṃ ḍāṃḍā ki jātrā mā chakkar aundā chhan, vaitaiṃ hames agāṛi ki khiṛki vāḷi sīṭ par baiṭhaṇ chaïnd.",
        "jai jat-ri tain dan-da ki jat-ra ma chak-kar aun-da chhan vai-tain ha-mes a-ga-di ki khid-ki wa-li sit par bai-than chaind",
        "जै जात्री तैं=जिस यात्री को | चक्कर औन्दा छन=चक्कर आते हैं | सीट पर बैठण चइन्द=सीट पर बैठना चाहिए",
        []
    ),
    (
        "जिस छोटी गाड़ी का पहिया रास्ते में अचानक पंचर हो गया था, उसके चालक ने नया टायर तुरंत बदलकर यात्रा शुरू की।",
        "जै नानि गाड़ी कु पहियो बाटा मा पंचर ह्वे छौ, वेका ड्राइवर न नयु टायर बदलैक जात्रा शुरू करि।",
        "jai nāni gāṛī ku pahiyo bāṭā mā paṃchar hve chhau, vekā ḍrāīvar na nayu ṭāyar badalaik jātrā shurū kari.",
        "jai na-ni ga-di ku pah-yo ba-ta ma pan-char hwe chhau ve-ka drai-var na na-yu tay-ar bad-laik jat-ra shu-ru ka-ri",
        "जै गाड़ी कु पहियो=जिस गाड़ी का पहिया | पंचर ह्वे छौ=पंचर हुआ था | टायर बदलैक शुरू करि=टायर बदलकर शुरू की",
        []
    ),
    (
        "जिस पुराने लोहे के पुल से भारी गाड़ियाँ धीरे-धीरे गुजरती हैं, वहाँ पुलिसकर्मी हर वाहन की गति पर कड़ी नजर रखते हैं।",
        "जै पुराणा पुळ बटि भारि गाड़ियां बिस्तारै जान्दिन, वख पुलिस वाळा हर गाड़ी कि गति पर नजर रखदा छन।",
        "jai purāṇā puḷ baṭi bhāri gāṛiyāṃ bistārai jāndin, vakh pulīs vāḷā har gāṛī ki gati par najar rakhadā chhan.",
        "jai pu-ra-na pul ba-ti bha-ri ga-di-yan bis-ta-rai jan-din vakh pu-lis wa-la har ga-di ki ga-ti par na-jar rakh-da chhan",
        "जै पुराणा पुळ बटि=जिस पुराने पुल से | गाड़ियां जान्दिन=गाड़ियाँ गुजरती हैं | नजर रखदा छन=नजर रखते हैं",
        []
    ),
    (
        "जिस बस में बैठकर हमारे बच्चे स्कूल जाते हैं, उसके चालक बहुत शांत स्वभाव के और अत्यंत जिम्मेदार व्यक्ति हैं।",
        "जै बस मा बैठिक हमार नौना स्कूल जान्दा छन, वेका ड्राइवर भौत भला अर जिम्मेदार मनखि छन।",
        "jai bas mā baiṭhik hamār naunā skūl jāndā chhan, vekā ḍrāīvar bhaut bhalā ar jimmedār manakhi chhan.",
        "jai bas ma bai-thik ha-mar nau-na skul jan-da chhan ve-ka drai-var bhaut bha-la ar jim-me-dar man-khi chhan",
        "जै बस मा=जिस बस में | नौना स्कूल जान्दा छन=बच्चे स्कूल जाते हैं | जिम्मेदार मनखि छन=जिम्मेदार व्यक्ति हैं",
        [{"surface": "स्कूल", "type": "place", "copied_verbatim": True}]
    ),
    (
        "जो महिला ममता अपने गाँव से बाजार के लिए सुबह निकली, उसने रास्ते में अपनी सहेली गीता से कई जरूरी बातें पूछीं।",
        "जु महिला ममता अपणा गौं बटि बजार खातिर सबेर निकली, वैन बाटा मा अपणि संगी गीता बटि बात पुछिन।",
        "ju mahilā mamatā apaṇā gauṃ baṭi bajār khātir saber nikalī, vain bāṭā mā apaṇi saṃgī gītā baṭi bāt puchhin.",
        "ju ma-hi-la mam-ta ap-na gaun ba-ti ba-jar kha-tir sa-ber ni-ka-li vain ba-ta ma ap-ni san-gi gi-ta ba-ti bat pu-chhin",
        "जु महिला ममता=जो महिला ममता | निकली=निकली | गीता बटि बात पुछिन=गीता से बातें पूछीं",
        [
            {"surface": "ममता", "type": "person", "copied_verbatim": True},
            {"surface": "गीता", "type": "person", "copied_verbatim": True}
        ]
    ),
    (
        "जिस टैक्सी में रेखा और कमला ने बैठकर लंबी यात्रा की, उसके चालक ने रास्ते के सभी दर्शनीय स्थल बड़े चाव से दिखाए।",
        "जै टैक्सी मा रेखा अर कमला न बैठिक लम्बि जात्रा करि, वेका ड्राइवर न सब सुघर जगा दिखैन।",
        "jai ṭaiksī mā rekhā ar kamalā na baiṭhik lambi jātrā kari, vekā ḍrāīvar na sab sughar jagā dikhain.",
        "jai taik-si ma re-kha ar kam-la na bai-thik lam-bi jat-ra ka-ri ve-ka drai-var na sab su-ghar ja-ga di-khain",
        "जै टैक्सी मा=जिस टैक्सी में | रेखा अर कमला न=रेखा और कमला ने | जगा दिखैन=स्थल दिखाए",
        [
            {"surface": "रेखा", "type": "person", "copied_verbatim": True},
            {"surface": "कमला", "type": "person", "copied_verbatim": True}
        ]
    ),
    (
        "जो बड़ा भाई दाजु हमारे लिए शहर से नया सामान लाया, उसने गाड़ी का किराया चुकाने के बाद सारा सामान घर के भीतर रखा।",
        "जु दाजु हमार खातिर शहर बटि नयु सामान ल्ये, वैन गाड़ी कु भाड़ो दिक सब सामान घौर मा रखि।",
        "ju dāju hamār khātir shahar baṭi nayu sāmān lye, vain gāṛī ku bhāṛo dik sab sāmān ghaur mā rakhi.",
        "ju da-ju ha-mar kha-tir sha-har ba-ti na-yu sa-man lye vain ga-di ku bha-do dik sab sa-man ghaur ma ra-khi",
        "जु दाजु=जो बड़ा भाई | सामान ल्ये=सामान लाया | सामान घौर मा रखि=सामान घर में रखा",
        []
    ),
    (
        "जिस दामाद ज्वाँई को हमने घर पर आदरपूर्वक बुलाया, उसने यात्रा के दौरान रास्ते की सभी कठिनाइयों के बारे में बताया।",
        "जै ज्वाँई तैं हमन घौर मा आदर दगड़ि बुलै, वैन जात्रा का वखत बाटा कि सब मुस्किलों बाबत बतै।",
        "jai jvā~ī taiṃ haman ghaur mā ādar dagaṛi bulai, vain jātrā kā vakhat bāṭā ki sab musakiloṃ bābat batai.",
        "jai jwan-i tain ha-man ghaur ma a-dar da-gdi bu-lai vain jat-ra ka va-khat ba-ta ki sab mus-ki-lon ba-bat ba-tai",
        "जै ज्वाँई तैं=जिस दामाद को | बुलै=बुलाया | मुस्किलों बाबत बतै=कठिनाइयों के बारे में बताया",
        []
    ),
    (
        "जो छोटा नाति बस की खिड़की से बाहर हाथ निकाल रहा था, उसको उसके पिता ने तुरंत डांटकर अंदर बैठाया।",
        "जु नानु नाति बस कि खिड़कि बटि बाहिर हाथ कढ्ढणु छौ, वैतैं वेका बुबा न तुरंत डांटिक भीतर बैठै।",
        "ju nānu nāti bas ki khiṛki baṭi bāhir hāth kaḍḍhaṇu chhau, vaitaiṃ vekā bubā na turaṃt ḍāṃṭik bhītar baiṭhai.",
        "ju na-nu na-ti bas ki khid-ki ba-ti ba-hir hath kadh-dha-nu chhau vai-tain ve-ka bu-ba na tu-rant dan-tik bhi-tar bai-thai",
        "जु नानु नाति=जो छोटा नाति | हाथ कढ्ढणु छौ=हाथ निकाल रहा था | बुबा न भीतर बैठै=पिता ने अंदर बैठाया",
        []
    ),
    (
        "जिस संकरे मोड़ पर ड्राइवर ने गाड़ी की गति धीमी की, उस स्थान पर अक्सर भूस्खलन का भारी खतरा बना रहता है।",
        "जै बांका मोड़ पर ड्राइवर न गाड़ी कि गति मन्दि करि, वे जगा पर हमेस भिर खिसकण कु खतरो रौन्दु।",
        "jai bāṃkā moṛ par ḍrāīvar na gāṛī ki gati mandi kari, ve jagā par hames bhir khisakaṇ ku khataro raundu.",
        "jai ban-ka mod par drai-var na ga-di ki ga-ti man-di ka-ri ve ja-ga par ha-mes bhir khi-sa-kan ku kha-tro raun-du",
        "जै मोड़ पर=जिस मोड़ पर | गति मन्दि करि=गति धीमी की | खतरो रौन्दु=खतरा रहता है",
        []
    ),
    (
        "जो यात्री समय से पहले बस स्टेशन पहुँचकर अपनी टिकट ले लेते हैं, उन्हें यात्रा के समय किसी प्रकार की परेशानी नहीं होती।",
        "जु जात्री वखत से पैली बस अड्डा पुँचिक टिकट लिन्दा छन, उनतैं जात्रा का वखत क्यै परेशानी नि हुन्दि।",
        "ju jātrī vakhat se pailī bas aḍḍā pu~chik ṭikaṭ lindā chhan, unataiṃ jātrā kā vakhat kyai pareshānī ni hundi.",
        "ju jat-ri va-khat se pai-li bas ad-da pun-chik ti-kat lin-da chhan u-na-tain jat-ra ka va-khat kyai pa-re-sha-ni ni hun-di",
        "जु जात्री=जो यात्री | टिकट लिन्दा छन=टिकट लेते हैं | परेशानी नि हुन्दि=परेशानी नहीं होती",
        []
    ),
    (
        "जिस भारी ट्रक ने रास्ते में खराब होकर पूरा मार्ग रोक दिया था, उसे क्रेन की मदद से हटाकर रास्ता खोला गया।",
        "जै भारि ट्रक न बाटा मा खराब ह्वैक पुरो बाटो रोकि छौ, वैतैं क्रेन कि मदद से हटैक बाटो ख्वळि।",
        "jai bhāri ṭrak na bāṭā mā kharāb hvaik puro bāṭo roki chhau, vaitaiṃ kren ki madad se haṭaik bāṭo khwaḷi.",
        "jai bha-ri trak na ba-ta ma kha-rab hwaik pu-ro ba-to ro-ki chhau vai-tain kren ki ma-dad se ha-taik ba-to khwa-li",
        "जै ट्रक न=जिस ट्रक ने | बाटो रोकि छौ=रास्ता रोका था | बाटो ख्वळि=रास्ता खोला",
        []
    ),
    (
        "जो व्यक्ति पहाड़ी सड़कों पर वाहन चलाने का लंबा अनुभव रखते हैं, वे विषम मौसम में भी गाड़ी बहुत कुशलता से चलाते हैं।",
        "जु मनखि डांडा कि सड़कि पर गाड़ी चलौण कु अच्छु अनुभव रखदा छन, वे खराब मौसम मा भी गाड़ी भलि तरै चलौन्दा छन।",
        "ju manakhi ḍāṃḍā ki saṛki par gāṛī chalauṇ ku acchu anubhav rakhadā chhan, ve kharāb mausam mā bhī gāṛī bhali tarai chalaundā chhan.",
        "ju man-khi dan-da ki sad-ki par ga-di cha-laun ku ach-chu a-nu-bhav rakh-da chhan ve kha-rab mau-sam ma bhi ga-di bha-li ta-rai cha-laun-da chhan",
        "जु मनखि=जो व्यक्ति | अनुभव रखदा छन=अनुभव रखते हैं | गाड़ी चलौन्दा छन=गाड़ी चलाते हैं",
        []
    ),
    (
        "जिस महिला ने कंडक्टर से अगले स्टॉप पर बस रोकने को कहा, उसने अपने भारी थैले को पहले ही दरवाजे के पास रख लिया।",
        "जै महिला न कंडक्टर तैं अगळा स्टाप पर बस रोकण तैं बोलि, वैन अपणु भारु थैलो पैली द्वार कनि रखि।",
        "jai mahilā na kaṃḍakṭar taiṃ agaḷā sṭāp par bas rokaṇ taiṃ boli, vain apaṇu bhāru thailo pailī dvār kani rakhi.",
        "jai ma-hi-la na kan-dak-tar tain ag-la stap par bas rok-an tain bo-li vain ap-nu bha-ru thai-lo pai-li dwar ka-ni ra-khi",
        "जै महिला न=जिस महिला ने | बस रोकण तैं बोलि=बस रोकने को कहा | थैलो रखि=थैला रखा",
        []
    ),
    (
        "जो स्थानीय जीप चालक यात्रियों को उनके गाँव के निकट तक छोड़ते हैं, वे पहाड़ों के कठिन रास्तों से भली-भांति परिचित होते हैं।",
        "जु जीप ड्राइवर जात्रियों तैं उनुका गौं का नजीक छोड़दा छन, वे डांडा का बाटा तैं भलि तरै जाणदा छन।",
        "ju jīp ḍrāīvar jātriyoṃ taiṃ unukā gauṃ kā najīk chhoṛadā chhan, ve ḍāṃḍā kā bāṭā taiṃ bhali tarai jāṇadā chhan.",
        "ju jip drai-var jat-ri-yon tain u-nu-ka gaun ka na-jik chhod-da chhan ve dan-da ka ba-ta tain bha-li ta-rai jan-da chhan",
        "जु जीप ड्राइवर=जो जीप चालक | छोड़दा छन=छोड़ते हैं | बाटा तैं जाणदा छन=रास्तों से परिचित होते हैं",
        []
    ),
    (
        "जिस बस की छत पर यात्रियों का बहुत सारा भारी सामान बंधा था, वह धीरे-धीरे पहाड़ी ढलान से नीचे उतरने लगी।",
        "जै बस कि छानो पर जात्रियों कु भौत सामान बन्ध्यु छौ, उ बिस्तारै डांडा कि भिर बटि तळे उतरण बैठी।",
        "jai bas ki chāno par jātriyoṃ ku bhaut sāmān bandhyu chhau, u bistārai ḍāṃḍā ki bhir baṭi taḷe utaraṇ baiṭhī.",
        "jai bas ki cha-no par jat-ri-yon ku bhaut sa-man ban-dhyu chhau u bis-ta-rai dan-da ki bhir ba-ti ta-le ut-ran bai-thi",
        "जै बस कि छानो पर=जिस बस की छत पर | सामान बन्ध्यु छौ=सामान बंधा था | तळे उतरण बैठी=नीचे उतरने लगी",
        []
    ),
    (
        "जो यात्री लंबी दूरी की यात्रा के लिए सुबह जल्दी घर से निकलते हैं, वे रास्ते में गरम चाय पीकर अपनी थकान दूर करते हैं।",
        "जु जात्री लम्बि जात्रा खातिर सबेर जल्दी घौर बटि निकळदा छन, वे बाटा मा ताति चाय पीक अपणि थकान मिटौन्दा छन।",
        "ju jātrī lambi jātrā khātir saber jaldī ghaur baṭi nikaḷadā chhan, ve bāṭā mā tāti chāy pīk apaṇi thakān miṭaundā chhan.",
        "ju jat-ri lam-bi jat-ra kha-tir sa-ber jal-di ghaur ba-ti ni-kal-da chhan ve ba-ta ma ta-ti chay pik ap-ni tha-kan mi-taun-da chhan",
        "जु जात्री=जो यात्री | निकळदा छन=निकलते हैं | चाय पीक थकान मिटौन्दा छन=थकान दूर करते हैं",
        []
    ),
    (
        "जिस टैक्सी के चालक ने यात्रियों के सामान को सुरक्षित डिग्गी में रखा, उसने सभी को सुखद और सुरक्षित यात्रा का भरोसा दिलाया।",
        "जै टैक्सी का ड्राइवर न जात्रियों का सामान तैं डिग्गी मा रखि, वैन सबतैं सुखि जात्रा कु भरोसो दिवाई।",
        "jai ṭaiksī kā ḍrāīvar na jātriyoṃ kā sāmān taiṃ ḍiggī mā rakhi, vain sabataiṃ sukhi jātrā ku bharoso divāī.",
        "jai taik-si ka drai-var na jat-ri-yon ka sa-man tain dig-gi ma ra-khi vain sab-tain su-khi jat-ra ku bha-ro-so di-wa-i",
        "जै टैक्सी का ड्राइवर न=जिस टैक्सी के चालक ने | सामान रखि=सामान रखा | भरोसो दिवाई=भरोसा दिलाया",
        []
    ),
    # pairs 21 to 60 for C2:
    (
        "जो बस हरिद्वार से कोटद्वार की ओर शाम के समय चलती है, उसमें स्थानीय लोगों की बहुत भारी भीड़ रोज देखने को मिलती है।",
        "जु बस हरिद्वार बटि कोटद्वार खातिर ब्याली जान्दि च, वेमा गौं का मनखियों कि भौत भीड़ दिखिन्दी च।",
        "ju bas haridvār baṭi koṭadvār khātir byālī jāndi ch, vemā gauṃ kā manakhiyoṃ ki bhaut bhīṛ dikhindī ch.",
        "ju bas ha-rid-war ba-ti kot-dwar kha-tir bya-li jan-di ch ve-ma gaun ka man-khi-yon ki bhaut bhid di-khin-di ch",
        "जु बस=जो बस | जान्दि च=चलती है | भीड़ दिखिन्दी च=भीड़ दिखाई देती है",
        []
    ),
    (
        "जिस तीव्र मोड़ पर चालक ने हार्न बजाकर सामने वाली गाड़ी को संकेत दिया, उसने दोनों वाहनों की संभावित टक्कर को बचा लिया।",
        "जै खरो मोड़ पर ड्राइवर न हार्न बजैक सामणि वाळि गाड़ी तैं इशारो करि, वैन गाड़ी तैं टकराण से बचै ल्ही।",
        "jai kharo moṛ par ḍrāīvar na hārn bajāik sāmaṇi vāḷi gāṛī taiṃ ishāro kari, vain gāṛī taiṃ ṭakarāṇ se bacai lhī.",
        "jai kha-ro mod par drai-var na harn ba-jaik sam-ni wa-li ga-di tain i-sha-ro ka-ri vain ga-di tain tak-ran se ba-chai lhi",
        "जै मोड़ पर=जिस मोड़ पर | इशारो करि=संकेत दिया | टकराण से बचै ल्ही=टक्कर से बचा लिया",
        []
    ),
    (
        "जो व्यक्ति पर्वतीय क्षेत्रों में पहली बार यात्रा करने आते हैं, उन्हें घुमावदार रास्तों के कारण प्रायः सिर दर्द होने लगता है।",
        "जु मनखि डांडा मा पैली बार जात्रा करण औन्दा छन, उनतैं बांका बाटा का कारण मुंड पीड़ा हुन्दि च।",
        "ju manakhi ḍāṃḍā mā pailī bār jātrā karaṇ aundā chhan, unataiṃ bāṃkā bāṭā kā kāraṇ muṃḍ pīṛā hundi ch.",
        "ju man-khi dan-da ma pai-li bar jat-ra ka-ran aun-da chhan u-na-tain ban-ka ba-ta ka ka-ran mund pi-da hun-di ch",
        "जु मनखि=जो लोग | औन्दा छन=आते हैं | मुंड पीड़ा हुन्दि च=सिर दर्द होता है",
        []
    ),
    (
        "जिस वाहन चालक ने यातायात के सभी नियमों का कड़ाई से पालन किया, उसे पुलिस प्रशासन द्वारा सम्मानित और पुरस्कृत किया गया।",
        "जै ड्राइवर न गाड़ी चलौण का सब नियम तैं भलि तरै मानि, वैतैं पुलिस न इनाम अर आदर दी।",
        "jai ḍrāīvar na gāṛī chalauṇ kā sab niyam taiṃ bhali tarai māni, vaitaiṃ pulīs na inām ar ādar dī.",
        "jai drai-var na ga-di cha-laun ka sab ni-yam tain bha-li ta-rai ma-ni vai-tain pu-lis na i-nam ar a-dar di",
        "जै ड्राइवर न=जिस चालक ने | नियम तैं मानि=नियमों का पालन किया | इनाम दी=इनाम दिया",
        []
    ),
    (
        "जो यात्री अपनी यात्रा के दौरान प्रकृति की सुंदरता को कैमरे में कैद करते हैं, वे अपने अनुभवों को मित्रों के साथ साझा करते हैं।",
        "जु जात्री अपणि जात्रा का वखत डांडा कि सुघरता तैं फोटो मा खींचदा छन, वे अपणा संगियों तैं दिखौन्दा छन।",
        "ju jātrī apaṇi jātrā kā vakhat ḍāṃḍā ki sugharatā taiṃ phoṭo mā khīṃchadā chhan, ve apaṇā saṃgiyoṃ taiṃ dikhaundā chhan.",
        "ju jat-ri ap-ni jat-ra ka va-khat dan-da ki su-ghar-ta tain pho-to ma khin-chda chhan ve ap-na san-gi-yon tain di-khaun-da chhan",
        "जु जात्री=जो यात्री | फोटो खींचदा छन=फोटो खींचते हैं | संगियों तैं दिखौन्दा छन=मित्रों को दिखाते हैं",
        []
    ),
    (
        "जिस संकरे पुल पर दो गाड़ियाँ एक साथ नहीं निकल सकती थीं, वहाँ दोनों चालकों ने आपसी समझदारी से रास्ता साफ किया।",
        "जै संकरा पुळ पर दुई गाड़ियां एक दगड़ि नि जाइ सकदीं छीं, वख दुयूँ ड्राइवरों न समझदारी से बाटो ख्वळि।",
        "jai saṃkarā puḷ par duī gāṛiyāṃ ek dagaṛi ni jāi sakadīṃ chhīṃ, vakh duyū~ ḍrāīvaroṃ na samajhadārī se bāṭo khwaḷi.",
        "jai san-kra pul par dui ga-di-yan ek da-gdi ni jai sak-din chhin vakh du-yun drai-va-ron na sa-majh-da-ri se ba-to khwa-li",
        "जै पुळ पर=जिस पुल पर | गाड़ियां नि जाइ सकदीं=गाड़ियाँ नहीं जा सकती थीं | बाटो ख्वळि=रास्ता खोला",
        []
    ),
    (
        "जो बुजुर्ग महिला बस में चढ़ने के लिए धीरे-धीरे आगे बढ़ रही थी, उसे कंडक्टर ने हाथ पकड़कर सुरक्षित सीट पर बैठाया।",
        "जु बुढ्ढि महिला बस मा चढ़ण खातिर बिस्तारै अगाड़ि बढ़दि छी, वैतैं कंडक्टर न हाथ पकड़िक सीट पर बैठै।",
        "ju buḍḍhi mahilā bas mā chaṛhaṇ khātir bistārai agāṛi baṛhadi chhī, vaitaiṃ kaṃḍakṭar na hāth pakaṛik sīṭ par baiṭhai.",
        "ju budh-dhi ma-hi-la bas ma chad-han kha-tir bis-ta-rai a-ga-di badh-di chhi vai-tain kan-dak-tar na hath pak-dik sit par bai-thai",
        "जु बुढ्ढि महिला=जो बुजुर्ग महिला | चढ़दि छी=चढ़ रही थी | सीट पर बैठै=सीट पर बैठाया",
        []
    ),
    (
        "जिस टैक्सी स्टैंड पर यात्री सुबह से लंबी कतार में खड़े थे, वहाँ अतिरिक्त गाड़ियाँ मंगाकर भीड़ को तुरंत नियंत्रित किया गया।",
        "जै टैक्सी स्टैंड पर जात्री सबेर बटि लम्बि लाइन मा खड़ा छा, वख होर गाड़ियां मंगैक भीड़ तैं सम्हाळि।",
        "jai ṭaiksī sṭaiṃḍ par jātrī saber baṭi lambi lāin mā khaṛā chhā, vakh hor gāṛiyāṃ maṃgaik bhīṛ taiṃ samhāḷi.",
        "jai taik-si staind par jat-ri sa-ber ba-ti lam-bi la-in ma kha-da chha vakh hor ga-di-yan man-gaik bhid tain sam-ha-li",
        "जै स्टैंड पर=जिस स्टैंड पर | जात्री खड़ा छा=यात्री खड़े थे | भीड़ तैं सम्हाळि=भीड़ नियंत्रित की",
        []
    ),
    (
        "जो व्यक्ति यात्रा के समय अनावश्यक रूप से तेज गति से वाहन चलाते हैं, वे अपने और दूसरों के जीवन को खतरे में डालते हैं।",
        "जु मनखि जात्रा का वखत गाड़ी तैं बिना मतलब तेजु दगड़ौन्दा छन, वे सबुकि जिंदगी तैं खतरा मा डलदा छन।",
        "ju manakhi jātrā kā vakhat gāṛī taiṃ binā matalab teju dagaṛaundā chhan, ve sabuki jiṃdagī taiṃ khatarā mā daladā chhan.",
        "ju man-khi jat-ra ka va-khat ga-di tain bi-na mat-lab te-ju dag-daun-da chhan ve sa-bu-ki jin-da-gi tain kha-tra ma dal-da chhan",
        "जु मनखि=जो लोग | गाड़ी दगड़ौन्दा छन=गाड़ी दौड़ाते हैं | खतरा मा डलदा छन=खतरे में डालते हैं",
        []
    ),
    (
        "जिस रास्ते पर रात में घने कोहरे के कारण कुछ भी नहीं सूझ रहा था, उस पर चालक ने पीली बत्ती जलाकर गाड़ी को आगे बढ़ाया।",
        "जै बाटा पर रात मा घणा धुँवा का कारण क्यै नि दिख्यान्दु छौ, वे पर ड्राइवर न पीळि बत्ती लगैक गाड़ी अगनै बढ़ै।",
        "jai bāṭā par rāt mā ghaṇā dhu~vā kā kāraṇ kyai ni dikhyāndu chhau, ve par ḍrāīvar na pīḷi battī lagaik gāṛī aganai baṛhai.",
        "jai ba-ta par rat ma gha-na dhun-wa ka ka-ran kyai ni di-khyan-du chhau ve par drai-var na pi-li bat-ti la-gaik ga-di ag-nai bad-hai",
        "जै बाटा पर=जिस रास्ते पर | क्यै नि दिख्यान्दु छौ=कुछ नहीं सूझ रहा था | गाड़ी अगनै बढ़ै=गाड़ी आगे बढ़ाई",
        []
    ),
    (
        "जो बस पर्वतीय अंचलों के दूरस्थ गाँवों तक प्रतिदिन जाती है, वह उन दुर्गम क्षेत्रों की जीवन रेखा के समान मानी जाती है।",
        "जु बस डांडा का दूर गौं तकि हर रोज जान्दि च, उ उन दूर इलाकूं खातिर जिंदगी चन हुन्दि च।",
        "ju bas ḍāṃḍā kā dūr gauṃ taki har roj jāndi ch, u un dūr ilākūṃ khātir jiṃdagī chan hundi ch.",
        "ju bas dan-da ka dur gaun ta-ki har roj jan-di ch u un dur i-la-kun kha-tir jin-da-gi chan hun-di ch",
        "जु बस=जो बस | दूर गौं तकि जान्दि च=दूर गाँवों तक जाती है | जिंदगी चन हुन्दि=जीवन रेखा समान होती है",
        []
    ),
    (
        "जिस यात्री का सामान बस की छत से नीचे गिर गया था, उसे पीछे आ रहे दूसरे वाहन चालक ने उठाकर सुरक्षित पहुँचा दिया।",
        "जै जात्री कु सामान बस कि छानो बटि तळे पड़ि छौ, वैतैं पछाड़ी औणि गाड़ी का ड्राइवर न उठाक पुँचै दे।",
        "jai jātrī ku sāmān bas ki chāno baṭi taḷe paṛi chhau, vaitaiṃ pachhāṛī auṇi gāṛī kā ḍrāīvar na uṭhāk pu~chai de.",
        "jai jat-ri ku sa-man bas ki cha-no ba-ti ta-le pa-di chhau vai-tain pa-chha-di au-ni ga-di ka drai-var na u-thaik pun-chai de",
        "जै जात्री कु सामान=जिस यात्री का सामान | तळे पड़ि छौ=नीचे गिरा था | पुँचै दे=पहुँचा दिया",
        []
    ),
    (
        "जो व्यक्ति यात्रा से पूर्व अपने वाहन के ब्रेक और टायरों की जांच कर लेते हैं, वे लंबी यात्रा में किसी दुर्घटना से बचे रहते हैं।",
        "जु मनखि जात्रा से पैली अपणि गाड़ी का ब्रेक अर टायर जांचदा छन, वे लम्बि जात्रा मा दुर्घटना से बच्याँ रौन्दा छन।",
        "ju manakhi jātrā se pailī apaṇi gāṛī kā brek ar ṭāyar jāṃchadā chhan, ve lambi jātrā mā durghaṭanā se bacyā~ raundā chhan.",
        "ju man-khi jat-ra se pai-li ap-ni ga-di ka brek ar tay-ar jan-chda chhan ve lam-bi jat-ra ma dur-ghat-na se bach-yan raun-da chhan",
        "जु मनखि=जो लोग | ब्रेक जांचदा छन=ब्रेक जांचते हैं | दुर्घटना से बच्याँ रौन्दा छन=दुर्घटना से बचे रहते हैं",
        []
    ),
    (
        "जिस मार्ग पर पत्थर गिरने का निरंतर खतरा बना रहता है, उस संवेदनशील क्षेत्र में प्रशासन ने सुरक्षा चेतावनी के बड़े बोर्ड लगाए हैं।",
        "जै बाटा पर ढुंगा पड़णा कु खतरो हमेस बण्यीं रौन्दु, वे जगा प्रशासन न सुरक्षा चेताउनी का ठुला बोर्ड लगैन।",
        "jai bāṭā par ḍhuṃgā paṛaṇā ku khataro hames baṇyī~ raundu, ve jagā prashāsan na surakṣā chetāunī kā ṭhulā borḍ lagain.",
        "jai ba-ta par dhun-ga pad-na ku kha-tro ha-mes ban-yin raun-du ve ja-ga pra-sha-san na su-rak-sha che-tau-ni ka thu-la bord la-gain",
        "जै बाटा पर=जिस रास्ते पर | ढुंगा पड़णा कु खतरो=पत्थर गिरने का खतरा | बोर्ड लगैन=बोर्ड लगाए",
        []
    ),
    (
        "जो पर्यटक स्थानीय चालकों के साथ पर्वतीय यात्रा का आनंद लेते हैं, वे स्थानीय संस्कृति और इतिहास की रोचक जानकारी भी पाते हैं।",
        "जु सैलानी यख का ड्राइवरों दगड़ि डांडा कि जात्रा करदा छन, वे यख कि संस्कृति अर इतिहास तैं भी जाणदा छन।",
        "ju sailānī yakh kā ḍrāīvaroṃ dagaṛi ḍāṃḍā ki jātrā karadā chhan, ve yakh ki saṃskṛti ar itihās taiṃ bhī jāṇadā chhan.",
        "ju sai-la-ni yakh ka drai-va-ron da-gdi dan-da ki jat-ra kar-da chhan ve yakh ki san-skri-ti ar i-ti-has tain bhi jan-da chhan",
        "जु सैलानी=जो पर्यटक | जात्रा करदा छन=यात्रा करते हैं | इतिहास तैं जाणदा छन=इतिहास जानते हैं",
        []
    ),
    (
        "जिस छोटी बच्ची को यात्रा के दौरान भूख लगी थी, उसकी माता ने अपने झोले से ताजा सेब निकालकर उसे खाने को दिया।",
        "जै नानि नौनी तैं जात्रा का वखत भूख लगी छी, वेकि ब्वै न अपणा झोळा बटि नयु सेब निकाळिक वैतैं दी।",
        "jai nāni naunī taiṃ jātrā kā vakhat bhūkh lagī chhī, veki bwai na apaṇā jhoḷā baṭi nayu seb nikāḷik vaitaiṃ dī.",
        "jai na-ni nau-ni tain jat-ra ka va-khat bhukh la-gi chhi ve-ki bwai na ap-na jho-la ba-ti na-yu seb ni-ka-lik vai-tain di",
        "जै नानि नौनी तैं=जिस छोटी बच्ची को | भूख लगी छी=भूख लगी थी | ब्वै न सेब दी=माँ ने सेब दिया",
        []
    ),
    (
        "जो बस चालक पर्वतीय रास्तों पर बिना कारण ओवरटेक नहीं करते, वे सभी यात्रियों को सकुशल और समय पर घर पहुँचाते हैं।",
        "जु बस ड्राइवर डांडा का बाटा पर जबरदस्ती ओवरटेक नि करदा, वे सब जात्रियों तैं ठीक वखत पर घौर पुँचौन्दा छन।",
        "ju bas ḍrāīvar ḍāṃḍā kā bāṭā par jabaradastī ovharaṭek ni karadā, ve sab jātriyoṃ taiṃ ṭhīk vakhat par ghaur pu~chaundā chhan.",
        "ju bas drai-var dan-da ka ba-ta par ja-bar-das-ti o-ver-tek ni kar-da ve sab jat-ri-yon tain thik va-khat par ghaur pun-chaun-da chhan",
        "जु ड्राइवर=जो चालक | ओवरटेक नि करदा=ओवरटेक नहीं करते | घौर पुँचौन्दा छन=घर पहुँचाते हैं",
        []
    ),
    (
        "जिस पुराने पुल के नीचे तेज पानी बह रहा था, उस पर से गुजरते समय यात्रियों ने नदी के अद्भुत दृश्य को निहारा।",
        "जै पुराणा पुळ का तळे तेजु पाणी बगणु छौ, वे पर बटि जान्दा वखत जात्रियों न नदी कु सुघर रूप देखि।",
        "jai purāṇā puḷ kā taḷe teju pāṇī bagaṇu chhau, ve par baṭi jāndā vakhat jātriyoṃ na nadī ku sughar rūp dekhi.",
        "jai pu-ra-na pul ka ta-le te-ju pa-ni bag-nu chhau ve par ba-ti jan-da va-khat jat-ri-yon na na-di ku su-ghar rup de-khi",
        "जै पुळ का तळे=जिस पुल के नीचे | पाणी बगणु छौ=पानी बह रहा था | रूप देखि=दृश्य देखा",
        []
    ),
    (
        "जो युवा प्रतिदिन साइकिल से गाँव से कस्बे के बाजार तक जाते हैं, वे अपने स्वास्थ्य को बहुत मजबूत और निरोगी रखते हैं।",
        "जु नौना रोज साइकिल से गौं बटि कस्बा का बजार जान्दा छन, वे अपणा स्वास्थ तैं भौत तगड़ु अर ठीक रखदा छन।",
        "ju naunā roj sāikil se gauṃ baṭi kasabā kā bajār jāndā chhan, ve apaṇā svāsth taiṃ bhaut tagaṛu ar ṭhīk rakhadā chhan.",
        "ju nau-na roj sai-kil se gaun ba-ti kas-ba ka ba-jar jan-da chhan ve ap-na swasth tain bhaut tag-du ar thik rakh-da chhan",
        "जु नौना=जो युवा | बजार जान्दा छन=बाजार जाते हैं | स्वास्थ ठीक रखदा छन=स्वास्थ्य ठीक रखते हैं",
        []
    ),
    (
        "जिस रेलवे स्टेशन से दिल्ली और देहरादून के लिए ट्रेनें चलती हैं, वहाँ यात्रियों की भारी भीड़ हमेशा देखने को मिलती है।",
        "जै रेलवे स्टेशन बटि दिल्ली अर देहरादूं खातिर रेल जान्दिन, वख जात्रियों कि भौत भीड़ हमेस दिखिन्दी च।",
        "jai relave sṭeshan baṭi dillī ar deharādū~ khātir rel jāndin, vakh jātriyoṃ ki bhaut bhīṛ hames dikhindī ch.",
        "jai rel-ve ste-shan ba-ti dil-li ar deh-ra-dun kha-tir rel jan-din vakh jat-ri-yon ki bhaut bhid ha-mes di-khin-di ch",
        "जै स्टेशन बटि=जिस स्टेशन से | रेल जान्दिन=ट्रेनें चलती हैं | भीड़ दिखिन्दी च=भीड़ दिखाई देती है",
        []
    ),
    (
        "जो व्यक्ति कठिन पहाड़ी यात्रा के दौरान दूसरों की मदद करते हैं, वे समाज में हमेशा आदर और सम्मान के पात्र बनते हैं।",
        "जु मनखि डांडा कि खरि जात्रा का वखत होरूं कि मदद करदा छन, उनतैं समाज मा हमेस आदर अर मान मिलन्दु च।",
        "ju manakhi ḍāṃḍā ki khari jātrā kā vakhat horūṃ ki madad karadā chhan, unataiṃ samāj mā hames ādar ar mān milandu ch.",
        "ju man-khi dan-da ki kha-ri jat-ra ka va-khat ho-run ki ma-dad kar-da chhan u-na-tain sa-maj ma ha-mes a-dar ar man mi-lan-du ch",
        "जु मनखि=जो व्यक्ति | मदद करदा छन=मदद करते हैं | आदर मिलन्दु च=आदर मिलता है",
        []
    ),
    (
        "जिस वाहन ने संकरे मोड़ पर समय पर हार्न देकर सामने से आ रही बस को रुकने का संकेत दिया, उसने बड़ा हादसा टाल दिया।",
        "जै गाड़ी न संकरा मोड़ पर वखत पर हार्न दिक सामणि औणि बस तैं रुकण बोलि, वैन ठुलु हादसो टाळि दे।",
        "jai gāṛī na saṃkarā moṛ par vakhat par hārn dik sāmaṇi auṇi bas taiṃ rukaṇ boli, vain ṭhulu hādaso tāḷi de.",
        "jai ga-di na san-kra mod par va-khat par harn dik sam-ni au-ni bas tain ruk-an bo-li vain thu-lu had-so ta-li de",
        "जै गाड़ी न=जिस गाड़ी ने | हार्न दिक रुकण बोलि=हार्न देकर रुकने को कहा | हादसो टाळि दे=हादसा टाल दिया",
        []
    ),
    (
        "जो यात्री पर्वतीय रास्तों पर स्थानीय परिवहन सेवाओं का उपयोग करते हैं, वे पहाड़ों की अर्थव्यवस्था को मजबूत बनाने में सहयोग देते हैं।",
        "जु जात्री डांडा का बाटा पर यख कि गाड़ियां मा हिंडदा छन, वे डांडा कि कमाई तैं बढ़ौण मा मदद करदा छन।",
        "ju jātrī ḍāṃḍā kā bāṭā par yakh ki gāṛiyāṃ mā hiṃḍadā chhan, ve ḍāṃḍā ki kamāī taiṃ baṛhauṇ mā madad karadā chhan.",
        "ju jat-ri dan-da ka ba-ta par yakh ki ga-di-yan ma hin-da-da chhan ve dan-da ki ka-ma-i tain bad-haun ma ma-dad kar-da chhan",
        "जु जात्री=जो यात्री | गाड़ियां मा हिंडदा छन=गाड़ियों में चलते हैं | मदद करदा छन=मदद करते हैं",
        []
    ),
    (
        "जिस वाहन चालक ने पहाड़ी उकाल पर गाड़ी को प्रथम गियर में रखकर कुशलता से चढ़ाया, उसने सुरक्षित सफर का उदाहरण प्रस्तुत किया।",
        "जै ड्राइवर न डांडा का उकाल पर गाड़ी तैं पैला गियर मा रैक चढ़ै, वैन ठीक जात्रा कु उदाहरण दी।",
        "jai ḍrāīvar na ḍāṃḍā kā ukāl par gāṛī taiṃ pailā giyar mā raik chaṛhai, vain ṭhīk jātrā ku udāharaṇ dī.",
        "jai drai-var na dan-da ka u-kal par ga-di tain pai-la gi-yar ma raik chad-hai vain thik jat-ra ku u-da-ha-ran di",
        "जै ड्राइवर न=जिस चालक ने | उकाल पर चढ़ै=उकाल पर चढ़ाया | उदाहरण दी=उदाहरण दिया",
        []
    ),
    (
        "जो बच्चे प्रतिदिन स्कूल जाने के लिए पहाड़ी पगडंडी से उतरते हैं, वे अपनी पढ़ाई के प्रति अत्यधिक निष्ठावान और परिश्रमी होते हैं।",
        "जु नौना रोज स्कूल जाण खातिर डांडा कि पगडंडी बटि तळे उतरदा छन, वे अपणि पढ़ाई खातिर भौत मेहनती छन।",
        "ju naunā roj skūl jāṇ khātir ḍāṃḍā ki pagaḍaṃḍī baṭi taḷe utaradā chhan, ve apaṇi paṛhāī khātir bhaut mehanatī chhan.",
        "ju nau-na roj skul jan kha-tir dan-da ki pag-dan-di ba-ti ta-le ut-ra-da chhan ve ap-ni padh-a-i kha-tir bhaut meh-na-ti chhan",
        "जु नौना=जो बच्चे | स्कूल जाण खातिर उतरदा छन=स्कूल जाने उतरते हैं | मेहनती छन=मेहनती हैं",
        [{"surface": "स्कूल", "type": "place", "copied_verbatim": True}]
    ),
    (
        "जिस बुजुर्ग नेगी जी ने बस स्टैंड पर अपनी पुरानी लाठी के सहारे चलना जारी रखा, उन्हें देखकर सभी युवाओं ने आदरपूर्वक रास्ता दिया।",
        "जै बुजुर्गु नेगी जी न बस अड्डा पर अपणि लाठि का सहारै हिंडण जारि रखि, उनतैं देखिक नौनों न बाटो दी।",
        "jai bujurgu negī jī na bas aḍḍā par apaṇi lāṭhi kā sahārai hiṃḍaṇ jāri rakhi, unataiṃ dekhik naunoṃ na bāṭo dī.",
        "jai bu-jur-gu ne-gi ji na bas ad-da par ap-ni la-thi ka sa-ha-rai hin-dan ja-ri ra-khi u-na-tain de-khik nau-non na ba-to di",
        "जै नेगी जी न=जिस नेगी जी ने | लाठि का सहारै हिंडण रखि=लाठी के सहारे चले | बाटो दी=रास्ता दिया",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जो महिला बबीता अपने भारी सामान के साथ बस की प्रतीक्षा कर रही थी, उसकी सहायता के लिए स्थानीय युवाओं ने तुरंत हाथ बढ़ाया।",
        "जु महिला बबीता अपणा भारि सामान दगड़ि बस कि बाट हेरणि छी, वेकि मदद खातिर गौं का नौना ऐ गिन।",
        "ju mahilā babītā apaṇā bhāri sāmān dagaṛi bas ki bāṭ heraṇi chhī, veki madad khātir gauṃ kā naunā ai gin.",
        "ju ma-hi-la ba-bi-ta ap-na bha-ri sa-man da-gdi bas ki bat her-ni chhi ve-ki ma-dad kha-tir gaun ka nau-na ai gin",
        "जु महिला बबीता=जो महिला बबीता | बस कि बाट हेरणि छी=बस की प्रतीक्षा कर रही थी | नौना ऐ गिन=युवा आ गए",
        [{"surface": "बबीता", "type": "person", "copied_verbatim": True}]
    ),
    (
        "जिस मोड़ पर सड़क चौड़ीकरण का कार्य तीव्र गति से चल रहा था, वहाँ पुलिस ने दोनों तरफ के वाहनों को बारी-बारी से निकाला।",
        "जै मोड़ पर सड़कि चौड़ी करण कु काम जोर से चळणु छौ, वख पुलिस न दुयूँ तरफ कि गाड़ियां तैं बारि-बारि से कढ़ी।",
        "jai moṛ par saṛki chauṛī karaṇ ku kām jor se chaḷaṇu chhau, vakh pulīs na duyū~ taraph ki gāṛiyāṃ taiṃ bāri-bāri se kaṛhī.",
        "jai mod par sad-ki chau-di ka-ran ku kam jor se chal-nu chhau vakh pu-lis na du-yun ta-raph ki ga-di-yan tain ba-ri ba-ri se kad-hi",
        "जै मोड़ पर=जिस मोड़ पर | काम चळणु छौ=काम चल रहा था | गाड़ियां तैं कढ़ी=गाड़ियों को निकाला",
        []
    ),
    (
        "जो पर्यटक पहली बार बद्रीनाथ धाम की यात्रा पर निकले हैं, वे पहाड़ों के मनोहारी दृश्यों को देखकर अत्यधिक आनंदित और प्रसन्न हैं।",
        "जु सैलानी पैली बार बद्रीनाथ धाम कि जात्रा पर निकळिन, वे डांडा का सुघर रूप तैं देखिक भौत खुसि छन।",
        "ju sailānī pailī bār badrīnāth dhām ki jātrā par nikaḷin, ve ḍāṃḍā kā sughar rūp taiṃ dekhik bhaut khusi chhan.",
        "ju sai-la-ni pai-li bar bad-ri-nath dham ki jat-ra par ni-ka-lin ve dan-da ka su-ghar rup tain de-khik bhaut khu-si chhan",
        "जु सैलानी=जो पर्यटक | जात्रा पर निकळिन=यात्रा पर निकले | भौत खुसि छन=अत्यधिक प्रसन्न हैं",
        []
    ),
    (
        "जिस बस की अंतिम सीट पर बैठकर हमने कल यात्रा की थी, उसमें खिड़की से ठंडी हवा निरंतर आ रही थी।",
        "जै बस कि पछल्लि सीट पर बैठिक हमन ब्याली जात्रा करि छी, वेमा खिड़कि बटि ठंडि हवा लगातार औणि छी।",
        "jai bas ki pachhalli sīṭ par baiṭhik haman byālī jātrā kari chhī, vemā khiṛki baṭi ṭhaṃḍi havā lagātār auṇi chhī.",
        "jai bas ki pachh-li sit par bai-thik ha-man bya-li jat-ra ka-ri chhi ve-ma khid-ki ba-ti than-di ha-wa la-ga-tar au-ni chhi",
        "जै बस कि सीट पर=जिस बस की सीट पर | जात्रा करि छी=यात्रा की थी | हवा औणि छी=हवा आ रही थी",
        []
    ),
    (
        "जो चालक भारी बारिश में भी अपनी गाड़ी पर पूर्ण नियंत्रण बनाए रखते हैं, वे अपनी जिम्मेदारी का निर्वहन पूरी निष्ठा से करते हैं।",
        "जु ड्राइवर भारि बरखा मा भी अपणि गाड़ी पर पुरो काबू रखदा छन, वे अपणा काम तैं पुरि निष्ठा से करदा छन।",
        "ju ḍrāīvar bhāri barakhā mā bhī apaṇi gāṛī par puro kābū rakhadā chhan, ve apaṇā kām taiṃ puri niṣṭhā se karadā chhan.",
        "ju drai-var bha-ri bar-kha ma bhi ap-ni ga-di par pu-ro ka-bu rakh-da chhan ve ap-na kam tain pu-ri nish-tha se kar-da chhan",
        "जु ड्राइवर=जो चालक | काबू रखदा छन=नियंत्रण रखते हैं | काम करदा छन=काम करते हैं",
        []
    ),
    (
        "जिस मार्ग पर भूस्खलन की संभावना को देखते हुए चेतावनी पट लगाए गए हैं, उस संवेदनशील क्षेत्र में रात में यात्रा करना वर्जित है।",
        "जै बाटा पर भिर खिसकण का कारण चेताउनी बोर्ड लगैन, वे जगा रात मा जात्रा करण मना च।",
        "jai bāṭā par bhir khisakaṇ kā kāraṇ chetāunī borḍ lagain, ve jagā rāt mā jātrā karaṇ manā ch.",
        "jai ba-ta par bhir khi-sa-kan ka ka-ran che-tau-ni bord la-gain ve ja-ga rat ma jat-ra ka-ran ma-na ch",
        "जै बाटा पर=जिस रास्ते पर | बोर्ड लगैन=बोर्ड लगाए | जात्रा करण मना च=यात्रा करना मना है",
        []
    ),
    (
        "जो यात्री अपनी यात्रा के दौरान पर्वतीय स्वच्छता का पूर्ण ध्यान रखते हैं, वे हमारी देवभूमि के पावन पर्यावरण को सुरक्षित बनाए रखते हैं।",
        "जु जात्री अपणि जात्रा का वखत डांडा कि सफाई कु ध्यान रखदा छन, वे हमारि देवभूमि का पर्यावरण तैं सुघर रखदा छन।",
        "ju jātrī apaṇi jātrā kā vakhat ḍāṃḍā ki saphāī ku dhyān rakhadā chhan, ve hamāri devabhūmi kā paryāvaraṇ taiṃ sughar rakhadā chhan.",
        "ju jat-ri ap-ni jat-ra ka va-khat dan-da ki sa-pha-i ku dhyan rakh-da chhan ve ha-ma-ri de-va-bhu-mi ka par-ya-va-ran tain su-ghar rakh-da chhan",
        "जु जात्री=जो यात्री | सफाई कु ध्यान रखदा छन=स्वच्छता का ध्यान रखते हैं | पर्यावरण तैं सुघर रखदा छन=पर्यावरण सुरक्षित रखते हैं",
        []
    ),
    (
        "जिस वाहन ने रास्ते में खड़े बीमार व्यक्ति को तुरंत अस्पताल पहुंचाया, उसके चालक की सभी स्थानीय लोगों ने बहुत सराहना की।",
        "जै गाड़ी न बाटा पर खड़ा बिमार मनखि तैं तुरंत अस्पताल पुँचै, वेका ड्राइवर कि सब मनखियों न खूब बड़ाई करि।",
        "jai gāṛī na bāṭā par khaṛā bimār manakhi taiṃ turaṃt aspātāl pu~chai, vekā ḍrāīvar ki sab manakhiyoṃ na khūb baṛāī kari.",
        "jai ga-di na ba-ta par kha-da bi-mar man-khi tain tu-rant as-pa-tal pun-chai ve-ka drai-var ki sab man-khi-yon na khub ba-da-i ka-ri",
        "जै गाड़ी न=जिस वाहन ने | अस्पताल पुँचै=अस्पताल पहुंचाया | बड़ाई करि=सराहना की",
        [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]
    ),
    (
        "जो बस हरिद्वार से सुबह समय पर रवाना होती है, वह ऋषिकेश और देवप्रयाग होते हुए शाम तक अपने अंतिम गंतव्य पर पहुँचती है।",
        "जु बस हरिद्वार बटि सबेर वखत पर निकळदि च, उ ऋषिकेश अर देवप्रयाग ह्वैक ब्याली तकि अपणा ठिकाणा पर पुँछदि।",
        "ju bas haridvār baṭi saber vakhat par nikaḷadi ch, u ṛṣikesh ar devaprayāg hvaik byālī taki apaṇā ṭhikāṇā par pu~chadi.",
        "ju bas ha-rid-war ba-ti sa-ber va-khat par ni-kal-di ch u ri-shi-kesh ar de-va-pra-yag hwaik bya-li ta-ki ap-na thi-ka-na par pun-chha-di",
        "जु बस=जो बस | निकळदि च=रवाना होती है | ठिकाणा पर पुँछदि=गंतव्य पर पहुँचती है",
        []
    ),
    (
        "जिस पहाड़ी मोड़ पर सड़क अत्यंत संकरी हो जाती है, वहाँ दोनों तरफ से आने वाले वाहन चालकों को विशेष सावधानी रखनी होती है।",
        "जै डांडा का मोड़ पर सड़कि भौत संकरि ह्वे जान्दि, वख दुयूँ कनि बटि औणि गाड़ियां तैं भौत संभळण चइन्द।",
        "jai ḍāṃḍā kā moṛ par saṛki bhaut saṃkari hve jāndi, vakh duyū~ kani baṭi auṇi gāṛiyāṃ taiṃ bhaut saṃbhaḷaṇ chaïnd.",
        "jai dan-da ka mod par sad-ki bhaut san-kri hwe jan-di vakh du-yun ka-ni ba-ti au-ni ga-di-yan tain bhaut sam-bha-lan chaind",
        "जै मोड़ पर=जिस मोड़ पर | सड़कि संकरि ह्वे जान्दि=सड़क संकरी हो जाती है | संभळण चइन्द=सावधानी रखनी होती है",
        []
    ),
    (
        "जो स्थानीय युवक यात्रा मार्गों पर छोटे होटल और दुकानें चलाते हैं, वे तीर्थयात्रियों को भोजन और विश्राम की उत्तम सुविधा देते हैं।",
        "जु नौना बाटा पर नानू होटल अर दुकान चलौन्दा छन, वे जात्रियों तैं खाण अर बैठण कि भलि सुविधा दिन्दा छन।",
        "ju naunā bāṭā par nānū hoṭal ar dukān chalaundā chhan, ve jātriyoṃ taiṃ khāṇ ar baiṭhaṇ ki bhali suvidhā dindā chhan.",
        "ju nau-na ba-ta par na-nu ho-tel ar du-kan cha-laun-da chhan ve jat-ri-yon tain khan ar bai-than ki bha-li su-vi-dha din-da chhan",
        "जु नौना=जो युवक | दुकान चलौन्दा छन=दुकान चलाते हैं | सुविधा दिन्दा छन=सुविधा देते हैं",
        []
    ),
    (
        "जिस वाहन चालक ने तीखे मोड़ पर उचित गति बनाए रखी, उसने सभी यात्रियों को सुरक्षित और आरामदायक यात्रा का अनुभव कराया।",
        "जै ड्राइवर न तीखा मोड़ पर ठीक गति रखी, वैन सब जात्रियों तैं सुरक्षित जात्रा कु अनुभव करै।",
        "jai ḍrāīvar na tīkhā moṛ par ṭhīk gati rakhī, vain sab jātriyoṃ taiṃ surakṣit jātrā ku anubhav karai.",
        "jai drai-var na ti-kha mod par thik ga-ti ra-khi vain sab jat-ri-yon tain su-rak-shit jat-ra ku a-nu-bhav ka-rai",
        "जै ड्राइवर न=जिस चालक ने | ठीक गति रखी=उचित गति रखी | अनुभव करै=अनुभव कराया",
        []
    ),
    (
        "जो वृद्ध यात्री कठिन पहाड़ी चढ़ाई पर धीरे-धीरे कदम बढ़ा रहे थे, उन्हें स्थानीय युवाओं ने सहारा देकर गंतव्य तक पहुँचाया।",
        "जु बुजुर्गु जात्री डांडा कि खरि चढ़ाई पर बिस्तारै हिंड्णा छा, उनतैं यख का नौनों न सहारो दिक पुँचै।",
        "ju bujurgu jātrī ḍāṃḍā ki khari chaṛhāī par bistārai hiṃḍṇā chhā, unataiṃ yakh kā naunoṃ na sahāro dik pu~chai.",
        "ju bu-jur-gu jat-ri dan-da ki kha-ri chad-ha-i par bis-ta-rai hin-dna chha u-na-tain yakh ka nau-non na sa-ha-ro dik pun-chai",
        "जु बुजुर्गु जात्री=जो वृद्ध यात्री | हिंड्णा छा=चल रहे थे | सहारो दिक पुँचै=सहारा देकर पहुँचाया",
        []
    ),
    (
        "जिस बस में हमने सुबह का सफर तय किया था, वह पूरे रास्ते में बिना किसी रुकावट के समय पर अपने गंतव्य तक पहुँची।",
        "जै बस मा हमन सबेर कि जात्रा करि छी, उ पुर बाटा मा बिना क्यै रुकावट ठीक वखत पर पुँछी।",
        "jai bas mā haman saber ki jātrā kari chhī, u pur bāṭā mā binā kyai rukāvaṭ ṭhīk vakhat par pu~chhī.",
        "jai bas ma ha-man sa-ber ki jat-ra ka-ri chhi u pur ba-ta ma bi-na kyai ru-ka-vat thik va-khat par pun-chhi",
        "जै बस मा=जिस बस में | जात्रा करि छी=यात्रा की थी | ठीक वखत पर पुँछी=समय पर पहुँची",
        []
    ),
]

# 45 pairs for C-TEMPORAL-ADVERBS-01
# domain: health_clinic, register: casual_peer, length: short_3_6
# Temporal distinction: भोल (कल - coming), ब्याली (कल - past), आजि (आज/अभी)
DATA_C3 = [
    ("डॉक्टर कल अस्पताल में मिलेंगे।", "डाक्टर भोल अस्पताल मा मिलला।", "ḍākṭar bhol aspātāl mā milalā.", "dak-tar bhol as-pa-tal ma mi-la-la", "डाक्टर=डॉक्टर | भोल=कल | अस्पताल मा=अस्पताल में | मिलला=मिलेंगे", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("बुबा कल अस्पताल गए थे।", "बुबा ब्याली अस्पताल गिन छा।", "bubā byālī aspātāl gin chhā.", "bu-ba bya-li as-pa-tal gin chha", "बुबा=पिता जी | ब्याली=कल | अस्पताल गिन छा=अस्पताल गए थे", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("ब्वै कल अस्पताल जाएँगी।", "ब्वै भोल अस्पताल जलि।", "bwai bhol aspātāl jali.", "bwai bhol as-pa-tal ja-li", "ब्वै=माँ | भोल=कल | अस्पताल जलि=अस्पताल जाएँगी", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("दिदी कल अस्पताल से लौटीं।", "दिदी ब्याली अस्पताल बटि लौटीं।", "didī byālī aspātāl baṭi lauṭīṃ.", "di-di bya-li as-pa-tal ba-ti lau-tin", "दिदी=दीदी | ब्याली=कल | अस्पताल बटि=अस्पताल से | लौटीं=लौटीं", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("सुनीता कल अस्पताल जाएगी।", "सुनीता भोल अस्पताल जलि।", "sunītā bhol aspātāl jali.", "su-ni-ta bhol as-pa-tal ja-li", "सुनीता=सुनीता | भोल=कल | अस्पताल जलि=अस्पताल जाएगी", [{"surface": "सुनीता", "type": "person", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("ममता कल अस्पताल आई थी।", "ममता ब्याली अस्पताल ऐ छी।", "mamatā byālī aspātāl ai chhī.", "mam-ta bya-li as-pa-tal ai chhi", "ममता=ममता | ब्याली=कल | अस्पताल ऐ छी=अस्पताल आई थी", [{"surface": "ममता", "type": "person", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("गीता कल अस्पताल में मिलेगी।", "गीता भोल अस्पताल मा मिललि।", "gītā bhol aspātāl mā milali.", "gi-ta bhol as-pa-tal ma mi-la-li", "गीता=गीता | भोल=कल | अस्पताल मा मिललि=अस्पताल में मिलेगी", [{"surface": "गीता", "type": "person", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("कमला कल अस्पताल गई थी।", "कमला ब्याली अस्पताल गे छी।", "kamalā byālī aspātāl ge chhī.", "kam-la bya-li as-pa-tal ge chhi", "कमला=कमला | ब्याली=कल | अस्पताल गे छी=अस्पताल गई थी", [{"surface": "कमला", "type": "person", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("रेखा कल अस्पताल जाएगी।", "रेखा भोल अस्पताल जलि।", "rekhā bhol aspātāl jali.", "re-kha bhol as-pa-tal ja-li", "रेखा=रेखा | भोल=कल | अस्पताल जलि=अस्पताल जाएगी", [{"surface": "रेखा", "type": "person", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("बबीता कल अस्पताल से आई।", "बबीता ब्याली अस्पताल बटि ऐ।", "babītā byālī aspātāl baṭi ai.", "ba-bi-ta bya-li as-pa-tal ba-ti ai", "बबीता=बबीता | ब्याली=कल | अस्पताल बटि ऐ=अस्पताल से आई", [{"surface": "बबीता", "type": "person", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("नेगी जी कल अस्पताल आएँगे।", "नेगी जी भोल अस्पताल औला।", "negī jī bhol aspātāl aulā.", "ne-gi ji bhol as-pa-tal au-la", "नेगी जी=नेगी जी | भोल=कल | अस्पताल औला=अस्पताल आएँगे", [{"surface": "नेगी", "type": "person", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("रावत जी कल अस्पताल गए।", "रावत जी ब्याली अस्पताल गिन।", "rāvat jī byālī aspātāl gin.", "ra-wat ji bya-li as-pa-tal gin", "रावत जी=रावत जी | ब्याली=कल | अस्पताल गिन=अस्पताल गए", [{"surface": "रावत", "type": "person", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("दाजु कल अस्पताल जाएँगे।", "दाजु भोल अस्पताल जाला।", "dāju bhol aspātāl jālā.", "da-ju bhol as-pa-tal ja-la", "दाजु=बड़ा भाई | भोल=कल | अस्पताल जाला=अस्पताल जाएँगे", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("चाची कल अस्पताल गई थीं।", "काकी ब्याली अस्पताल गे छी।", "kākī byālī aspātāl ge chhī.", "ka-ki bya-li as-pa-tal ge chhi", "काकी=चाची | ब्याली=कल | अस्पताल गे छी=अस्पताल गई थीं", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("लड़की कल अस्पताल जाएगी।", "नौनी भोल अस्पताल जलि।", "naunī bhol aspātāl jali.", "nau-ni bhol as-pa-tal ja-li", "नौनी=लड़की | भोल=कल | अस्पताल जलि=अस्पताल जाएगी", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("लड़का कल अस्पताल गया था।", "नौनु ब्याली अस्पताल गे छौ।", "naunu byālī aspātāl ge chhau.", "nau-nu bya-li as-pa-tal ge chhau", "नौनु=लड़का | ब्याली=कल | अस्पताल गे छौ=अस्पताल गया था", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("हम कल अस्पताल जाएँगे।", "हम भोल अस्पताल जौळा।", "ham bhol aspātāl jauḷā.", "ham bhol as-pa-tal jau-la", "हम=हम | भोल=कल | अस्पताल जौळा=अस्पताल जाएँगे", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("तुम कल अस्पताल गए थे?", "तुम ब्याली अस्पताल गे छा?", "tum byālī aspātāl ge chhā?", "tum bya-li as-pa-tal ge chha", "तुम=तुम | ब्याली=कल | अस्पताल गे छा=अस्पताल गए थे", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("आप कल अस्पताल आइएगा।", "आप भोल अस्पताल आया।", "āp bhol aspātāl āyā.", "ap bhol as-pa-tal a-ya", "आप=आप | भोल=कल | अस्पताल आया=अस्पताल आइएगा", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("वह कल अस्पताल आई थी।", "उ ब्याली अस्पताल ऐ छी।", "u byālī aspātāl ai chhī.", "u bya-li as-pa-tal ai chhi", "उ=वह | ब्याली=कल | अस्पताल ऐ छी=अस्पताल आई थी", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("डॉक्टर साहब कल दवा देंगे।", "डाक्टर भोल दवाई देला।", "ḍākṭar bhol davāī delā.", "dak-tar bhol da-wa-i de-la", "डाक्टर=डॉक्टर | भोल=कल | दवाई देला=दवा देंगे", []),
    ("मरीज कल अस्पताल आया था।", "बिमार ब्याली अस्पताल ऐ छौ।", "bimār byālī aspātāl ai chhau.", "bi-mar bya-li as-pa-tal ai chhau", "बिमार=मरीज | ब्याली=कल | अस्पताल ऐ छौ=अस्पताल आया था", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("नर्स कल अस्पताल में मिलेगी।", "नर्स भोल अस्पताल मा मिललि।", "nars bhol aspātāl mā milali.", "nars bhol as-pa-tal ma mi-la-li", "नर्स=नर्स | भोल=कल | अस्पताल मा मिललि=अस्पताल में मिलेगी", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("दादी कल अस्पताल गई थीं।", "दादी ब्याली अस्पताल गे छी।", "dādī byālī aspātāl ge chhī.", "da-di bya-li as-pa-tal ge chhi", "दादी=दादी | ब्याली=कल | अस्पताल गे छी=अस्पताल गई थीं", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("दादा जी कल अस्पताल जाएँगे।", "दादा जी भोल अस्पताल जाला।", "dādā jī bhol aspātāl jālā.", "da-da ji bhol as-pa-tal ja-la", "दादा जी=दादा जी | भोल=कल | अस्पताल जाला=अस्पताल जाएँगे", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("चाचा कल अस्पताल से लौटे।", "काका ब्याली अस्पताल बटि बौड़िन।", "kākā byālī aspātāl baṭi bauṛin.", "ka-ka bya-li as-pa-tal ba-ti bau-din", "काका=चाचा | ब्याली=कल | अस्पताल बटि बौड़िन=अस्पताल से लौटे", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("बहू कल अस्पताल जाएगी।", "ब्वारी भोल अस्पताल जलि।", "bvārī bhol aspātāl jali.", "bwa-ri bhol as-pa-tal ja-li", "ब्वारी=बहू | भोल=कल | अस्पताल जलि=अस्पताल जाएगी", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("बेटा कल अस्पताल गया था।", "बेटु ब्याली अस्पताल गे छौ।", "beṭu byālī aspātāl ge chhau.", "be-tu bya-li as-pa-tal ge chhau", "बेटु=बेटा | ब्याली=कल | अस्पताल गे छौ=अस्पताल गया था", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("बेटी कल अस्पताल जाएगी।", "नौनी भोल अस्पताल जलि।", "naunī bhol aspātāl jali.", "nau-ni bhol as-pa-tal ja-li", "नौनी=बेटी | भोल=कल | अस्पताल जलि=अस्पताल जाएगी", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("भाई कल अस्पताल आया था।", "भै ब्याली अस्पताल ऐ छौ।", "bhai byālī aspātāl ai chhau.", "bhai bya-li as-pa-tal ai chhau", "भै=भाई | ब्याली=कल | अस्पताल ऐ छौ=अस्पताल आया था", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("बहन कल अस्पताल में मिलेगी।", "भुली भोल अस्पताल मा मिललि।", "bhulī bhol aspātāl mā milali.", "bhu-li bhol as-pa-tal ma mi-la-li", "भुली=बहन | भोल=कल | अस्पताल मा मिललि=अस्पताल में मिलेगी", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("पिता जी कल अस्पताल गए।", "बुबा ब्याली अस्पताल गिन।", "bubā byālī aspātāl gin.", "bu-ba bya-li as-pa-tal gin", "बुबा=पिता जी | ब्याली=कल | अस्पताल गिन=अस्पताल गए", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("माँ कल अस्पताल जाएँगी।", "ब्वै भोल अस्पताल जलि।", "bwai bhol aspātāl jali.", "bwai bhol as-pa-tal ja-li", "ब्वै=माँ | भोल=कल | अस्पताल जलि=अस्पताल जाएँगी", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("चाची कल अस्पताल आई थीं।", "काकी ब्याली अस्पताल ऐ छी।", "kākī byālī aspātāl ai chhī.", "ka-ki bya-li as-pa-tal ai chhi", "काकी=चाची | ब्याली=कल | अस्पताल ऐ छी=अस्पताल आई थीं", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("ताऊ जी कल अस्पताल जाएँगे।", "बडा बुबा भोल अस्पताल जाला।", "baḍā bubā bhol aspātāl jālā.", "ba-da bu-ba bhol as-pa-tal ja-la", "बडा बुबा=ताऊ जी | भोल=कल | अस्पताल जाला=अस्पताल जाएँगे", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("ताई जी कल अस्पताल गईं।", "बडि ब्वै ब्याली अस्पताल गिन।", "baḍi bwai byālī aspātāl gin.", "ba-di bwai bya-li as-pa-tal gin", "बडि ब्वै=ताई जी | ब्याली=कल | अस्पताल गिन=अस्पताल गईं", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("दीपक कल अस्पताल जाएगा।", "दीपक भोल अस्पताल जालो।", "dīpak bhol aspātāl jālo.", "di-pak bhol as-pa-tal ja-lo", "दीपक=दीपक | भोल=कल | अस्पताल जालो=अस्पताल जाएगा", [{"surface": "दीपक", "type": "person", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("महेश कल अस्पताल आया था।", "महेश ब्याली अस्पताल ऐ छौ।", "mahesh byālī aspātāl ai chhau.", "ma-hesh bya-li as-pa-tal ai chhau", "महेश=महेश | ब्याली=कल | अस्पताल ऐ छौ=अस्पताल आया था", [{"surface": "महेश", "type": "person", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("हरीश कल अस्पताल जाएगा।", "हरीश भोल अस्पताल जालो।", "harīsh bhol aspātāl jālo.", "ha-rish bhol as-pa-tal ja-lo", "हरीश=हरीश | भोल=कल | अस्पताल जालो=अस्पताल जाएगा", [{"surface": "हरीश", "type": "person", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("विनोद कल अस्पताल से लौटा।", "विनोद ब्याली अस्पताल बटि बौड़ि।", "vinod byālī aspātāl baṭi bauṛi.", "vi-nod bya-li as-pa-tal ba-ti bau-di", "विनोद=विनोद | ब्याली=कल | अस्पताल बटि बौड़ि=अस्पताल से लौटा", [{"surface": "विनोद", "type": "person", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("जगदीश कल अस्पताल जाएगा।", "जगदीश भोल अस्पताल जालो।", "jagadīsh bhol aspātāl jālo.", "jag-dish bhol as-pa-tal ja-lo", "जगदीश=जगदीश | भोल=कल | अस्पताल जालो=अस्पताल जाएगा", [{"surface": "जगदीश", "type": "person", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("प्रकाश कल अस्पताल गया था।", "प्रकाश ब्याली अस्पताल गे छौ।", "prakāsh byālī aspātāl ge chhau.", "pra-kash bya-li as-pa-tal ge chhau", "प्रकाश=प्रकाश | ब्याली=कल | अस्पताल गे छौ=अस्पताल गया था", [{"surface": "प्रकाश", "type": "person", "copied_verbatim": True}, {"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("वैद्य जी कल दवा देंगे।", "ब्वैद जी भोल दवाई देला।", "bvaid jī bhol davāī delā.", "bwaid ji bhol da-wa-i de-la", "ब्वैद जी=वैद्य जी | भोल=कल | दवाई देला=दवा देंगे", []),
    ("रोगी कल अस्पताल आया था।", "बिमार ब्याली अस्पताल ऐ छौ।", "bimār byālī aspātāl ai chhau.", "bi-mar bya-li as-pa-tal ai chhau", "बिमार=रोगी | ब्याली=कल | अस्पताल ऐ छौ=अस्पताल आया था", [{"surface": "अस्पताल", "type": "place", "copied_verbatim": True}]),
    ("डॉक्टर कल छुट्टी पर रहेंगे।", "डाक्टर भोल छुट्टी पर रौला।", "ḍākṭar bhol chuṭṭī par raulā.", "dak-tar bhol chut-ti par rau-la", "डाक्टर=डॉक्टर | भोल=कल | छुट्टी पर रौला=छुट्टी पर रहेंगे", []),
]

def main():
    records = []
    seq = 1

    # 1. C-RELATIVE-CLAUSE-01 (60 pairs)
    for hi, gbm, rom, pron, gloss, ents in DATA_C1:
        rec = {
            "id": f"V3-B28-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["relative_clause", "MORPH-PRON-REL"],
            "domain": "weather_mountains",
            "register": "formal_written",
            "honorific_tier": "none",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "long_15_25",
            "difficulty": "hard",
            "source_rule": "relative_clause",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-RELATIVE-CLAUSE-01",
            "batch_id": "B-28",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    # 2. C-RELATIVE-CLAUSE-02 (60 pairs)
    for hi, gbm, rom, pron, gloss, ents in DATA_C2:
        rec = {
            "id": f"V3-B28-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["relative_clause", "MORPH-PRON-REL"],
            "domain": "travel_transport",
            "register": "casual_peer",
            "honorific_tier": "none",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "long_15_25",
            "difficulty": "hard",
            "source_rule": "relative_clause",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-RELATIVE-CLAUSE-02",
            "batch_id": "B-28",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    # 3. C-TEMPORAL-ADVERBS-01 (45 pairs)
    for hi, gbm, rom, pron, gloss, ents in DATA_C3:
        rec = {
            "id": f"V3-B28-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["temporal_adverbs_core"],
            "domain": "health_clinic",
            "register": "casual_peer",
            "honorific_tier": "none",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "short_3_6",
            "difficulty": "easy",
            "source_rule": "temporal_adverbs_core",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-TEMPORAL-ADVERBS-01",
            "batch_id": "B-28",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    out_path = Path("data/staging/v3_candidates/B-28.raw.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(records)} records to {out_path}")

if __name__ == "__main__":
    main()
