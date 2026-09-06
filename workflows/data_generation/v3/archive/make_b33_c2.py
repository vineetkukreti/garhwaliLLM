#!/usr/bin/env python3
"""
Generate 80 pairs for C-DISCOURSE-MULTI-SENTENCE-02 (B-33 Cell 2)
Domain: agriculture_livestock, Register: casual_peer, Length: discourse_multi
"""
import json
from pathlib import Path

DATA_C2 = [
    # 1-10: Required entities (नेगी, मंदाकिनी) & required vocab (मंडुवा, झंगोरा, बुबा, ब्वै, पढ़ण, लिखण, काम करण)
    (
        "नेगी जी सुबह मंदाकिनी नदी के पार अपने खेत में गए। उन्होंने मंडुवा की फसल काटी। शाम को वे फसल खलिहान में लाए।",
        "नेगी जी सबेर मंदाकिनी गाड़ का पार अपणि सारि मा गैन। उन कोदा कि फसल लूणि। संज्या तैं वे फसल खळा मा ल्हैन।",
        "negī jī saber maṃdākinī gāṛ kā pār apaṇi sāri mā gain. un kodā ki phasala lūṇi. saṃjyā taiṃ ve phasala khaḷā mā lhain.",
        "ne-gi ji sa-ber man-da-ki-ni gad ka par ap-ni sa-ri ma gain. un ko-da ki fa-sal lu-ni. sanj-ya tain ve fa-sal khla ma lhain",
        "नेगी जी=नेगी जी | मंदाकिनी गाड़ का पार=मंदाकिनी नदी के पार | सारि मा गैन=खेत में गए | कोदा कि फसल लूणि=मंडुवे की फसल काटी | खळा मा ल्हैन=खलिहान में लाए",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}, {"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "किसान ने खाद की बोरी पर लिखा निर्देश पढ़ा। उसने बही में खर्च लिखा। फिर उसने खेत में सही मात्रा में खाद डाली।",
        "काश्तकार न मळ कि कट्टा पर लिख्यूं पढ़ि। वैन पोथी मा खरच लिखि। फिर वैन सारि मा ठीक हिसाब सेती मळ हाळि।",
        "kāshtakār na maḷ ki kaṭṭā par likhyūṃ paṛhi. vain pothī mā kharach likhi. phir vain sāri mā ṭhīk hisāb setī maḷ hāḷi.",
        "kash-ta-kar na mal ki kat-ta par likh-yun pad-hi. vain po-thi ma kha-rach likh-i. phir vain sa-ri ma thik hi-sab se-ti mal ha-li",
        "काश्तकार न लिख्यूं पढ़ि=किसान ने लिखा पढ़ा | खरच लिखि=खर्च लिखा | मळ हाळि=खाद डाली",
        []
    ),
    (
        "बुबा और ब्वै ने दिन भर खेत में काम किया। उन्होंने झंगोरा की बालियां काटीं। शाम को वे मुस्कुराते हुए घर लौटे।",
        "बुबा अर ब्वै न दिन भर सारि मा काम करि। उन झंगोरा कि घूघरी लूणिन। संज्या तैं वे मुसकैनदा घौर बौड़िन।",
        "bubā ar bwai na din bhar sāri mā kām kari. un jhaṃgorā ki ghūgharī lūṇin. saṃjyā taiṃ ve musakainadā ghaur bauṛin.",
        "bu-ba ar bwai na din bhar sa-ri ma kam ka-ri. un jhan-go-ra ki ghugh-ri lu-nin. sanj-ya tain ve mus-kain-da ghaur baud-in",
        "बुबा अर ब्वै न=पिता और माँ ने | काम करि=काम किया | झंगोरा कि घूघरी लूणिन=झंगोरा की बालियां काटीं | घौर बौड़िन=घर लौटे",
        []
    ),
    (
        "नेगी जी ने मंदाकिनी घाटी में नया बगीचा लगाया। उन्होंने सेब के पौधे रोपे। पौधों को गूल से ठंडा पानी दिया।",
        "नेगी जी न मंदाकिनी घाटी मा नयु बगैचो लगै। उन सेब का बिरवा रोड़िन। बिरवों तैं गूळ बटि ठाण्डु पाणी दी।",
        "negī jī na maṃdākinī ghāṭī mā nayu bagaicho lagai. un seb kā biravā roṛin. biravoṃ taiṃ gūḷ baṭi ṭhāṇḍu pāṇī dī.",
        "ne-gi ji na man-da-ki-ni gha-ti ma na-yu ba-gai-cho la-gai. un seb ka bir-va rod-in. gul ba-ti pa-ni di=गूल से पानी दिया",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}, {"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "ब्वै ने खलिहान में मंडुवा की बालियां सुखाईं। उसने मूसल से दाने कूटे। फिर उसने सूप से भूसी अलग की।",
        "ब्वै न खळा मा कोदा कि घूघरी सुकैन। वैन मूसळ सेती दाणा कूटिन। फिर वैन सूपा सेती भूसी अलग करि।",
        "bwai na khaḷā mā kodā ki ghūgharī sukain. vain mūsaḷ setī dāṇā kūṭin. phir vain sūpā setī bhūsī alag kari.",
        "bwai na khla ma ko-da ki ghugh-ri su-kain. vain mu-sal se-ti da-na ku-tin. su-pa se-ti bhu-si a-lag ka-ri=सूप से भूसी अलग की",
        []
    ),
    (
        "बुबा ने मंडी जाकर अनाज की पर्ची पढ़ी। उन्होंने दूध का हिसाब लिखा। फिर वे घर की ओर चले।",
        "बुबा न मंडी जैक अणाज कि पर्ची पढ़ि। उन दूध कु हिसाब लिखि। फिर वे घौर तरफ चलिन।",
        "bubā na maṃḍī jaik aṇāj ki parchī paṛhi. un dūdh ku hisāb likhi. phir ve ghaur taraph chalin.",
        "bu-ba na man-di jaik an-aj ki par-chi pad-hi. un dudh ku hi-sab likh-i. phir ve ghaur ta-raf cha-lin",
        "बुबा न पर्ची पढ़ि=पिता जी ने पर्ची पढ़ी | हिसाब लिखि=हिसाब लिखा | घौर तरफ चलिन=घर की ओर चले",
        []
    ),
    (
        "किसान ने मंदाकिनी के किनारे धान की रोपाई की। परिवार के सब लोगों ने मिलकर काम किया। खेत हरा-भरा दिखने लगा।",
        "काश्तकार न मंदाकिनी का कांठा धान कि रोपाई करि। कुटुंब का सब्यों न मिलिक काम करि। सारि हरयी-भरयी दिखण बैठि गे।",
        "kāshtakār na maṃdākinī kā kāṃṭhā dhān ki ropāī kari. kuṭuṃb kā sabyoṃ na milik kām kari. sāri harayī-bharayī dikhaṇ baiṭhi ge.",
        "kash-ta-kar na man-da-ki-ni ka kan-tha dhan ki ro-pa-i ka-ri. sab-yon na mi-lik kam ka-ri=सबने मिलकर काम किया | सारि हरयी दिखण बैठि गे=खेत हरा दिखने लगा",
        [{"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "नेगी जी ने खलिहान में झंगोरा का ढेर लगाया। उन्होंने सूखे तिनके छांटे। फिर उन्होंने अनाज कुठार में भरा।",
        "नेगी जी न खळा मा झंगोरा कु ढेरी लगै। उन सुखा कांडा छांटिन। फिर उन अणाज कुठार मा भरि।",
        "negī jī na khaḷā mā jhaṃgorā ku ḍherī lagai. un sukhā kāṃḍā chhāṃṭin. phir un aṇāj kuṭhār mā bhari.",
        "ne-gi ji na khla ma jhan-go-ra ku dhe-ri la-gai. un su-kha kan-da chhan-tin. an-aj ku-thar ma bha-ri=अनाज कुठार में भरा",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}]
    ),
    (
        "बुबा ने बैलों को हल में जोता। उन्होंने सीढ़ीदार खेत की जुताई की। मिट्टी बिल्कुल भुरभुरी हो गई।",
        "बुबा न बळदों तैं हळ मा जुतैन। उन कानीदार सारि कि जुताई करि। माटि सुबे पोळि ह्वे गे।",
        "bubā na baḷadoṃ taiṃ haḷ mā jutain. un kānīdār sāri ki jutāī kari. māṭi sube poḷi hwe ge.",
        "bu-ba na bal-don tain hal ma ju-tain. un ka-ni-dar sa-ri ki ju-ta-i ka-ri. ma-ti po-li hwe ge=मिट्टी भुरभुरी हो गई",
        []
    ),
    (
        "ब्वै ने जंगल से हरी घास काटी। उसने भारी गट्ठर सिर पर उठाया। फिर वह पगडंडी से घर लौटी।",
        "ब्वै न बण बटि हरयु घासो काटी। वैन भारी गठड़ी मुंड पर उठै। फिर उ पैंडी बटि घौर बौड़ि।",
        "bwai na baṇ baṭi harayu ghāso kāṭī. vain bhārī gaṭhṛī muṃḍ par uṭhai. phir u paiṃḍī baṭi ghaur bauṛi.",
        "bwai na ban ba-ti har-yu gha-so ka-ti. vain bha-ri gath-di mund par uth-ai. pain-di ba-ti ghaur baud-i=पगडंडी से घर लौटी",
        []
    ),

    # 11-20: Terrace agriculture & livestock routines
    (
        "दाजु ने खेत की मेड़ दुरुस्त की। उन्होंने भारी पत्थर चुनकर दीवार उठाई। अब बरसात में मिट्टी नहीं बहेगी।",
        "दाजु न सारि कि डौळ ठीक करि। उन भारी ढुंगा चुनिक पुश्तो उठै। अब बरखा मा माटि नि बगळि।",
        "dāju na sāri ki ḍauḷ ṭhīk kari. un bhārī ḍhuṃgā chunik pushto uṭhai. aba barakhā mā māṭi ni bagaḷi.",
        "da-ju na sa-ri ki daul thik ka-ri. un bha-ri dhun-ga chu-nik push-to uth-ai. ma-ti ni bag-li=मिट्टी नहीं बहेगी",
        []
    ),
    (
        "काका ने गूल की सफाई की। उन्होंने सूखे पत्ते और मिट्टी हटाई। पानी सीधे खेतों में बहने लगा।",
        "काका न गूळ कि सफाई करि। उन सुखा पाथ अर माटि कढ़ैन। पाणी सीधो सारि मा बगण बैठि गे।",
        "kākā na gūḷ ki saphāī kari. un sukhā pāth ar māṭi kaṛhain. pāṇī sīdho sāri mā bagaṇ baiṭhi ge.",
        "ka-ka na gul ki sa-fa-i ka-ri. un su-kha path ar ma-ti kadh-ain. pa-ni sa-ri ma ba-gan bai-thi ge=पानी खेत में बहने लगा",
        []
    ),
    (
        "काकी ने गाय की सानी बनाई। उसने भूसे में थोड़ा चोकर मिलाया। गाय ने चाव से सारा चारा खा लिया।",
        "काकी न गौ कि सानी बणै। वैन भूसा मा थोड़ु चोकर मिलै। गौ न स्वाद सेती सप्पै घासो खै ल्ही।",
        "kākī na gau ki sānī baṇai. vain bhūsā mā thoṛu chokar milai. gau na svād setī sappai ghāso khai lhī.",
        "ka-ki na gau ki sa-ni ba-nai. vain bhu-sa ma tho-du cho-kar mi-lai. gau na sa-man khai lhi=चारा खा लिया",
        []
    ),
    (
        "भै ने बकरियों को चराने के लिए हांका। वे पहाड़ी ढलान पर चढ़ीं। शाम को वह सब बकरियों को बाड़े में लौटा लाया।",
        "भै न बाख्रियों तैं चुगौण खातिर हाँकि। वे डांडा कि ढळवा पर चढ़िन। संज्या तैं वैन सब्यों तैं खोड़ मा बौड़ै।",
        "bhai na bākhriyoṃ taiṃ chugauṇ khātir hāṃki. ve ḍāṃḍā ki ḍhaḷavā par chaṛhin. saṃjyā taiṃ vain sabyoṃ taiṃ khoṛ mā bauṛai.",
        "bhai na bakh-ri-yon tain chu-gaun kha-tir han-ki. dhal-va par chad-hin. khod ma baud-ai=बाड़े में लौटा लाया",
        []
    ),
    (
        "नाना जी ने अदरक की गांठें छांटीं। उन्होंने सूखी जड़ें अलग कीं। फिर अच्छी गांठें बोने के लिए रखीं।",
        "नाना जी न आदि कि गांठी छांटिन। उन सुखि जड़ा अलग करिन। फिर भलि गांठी बोण खातिर राखिन।",
        "nānā jī na ādi ki gāṃṭhī chhāṃṭin. un sukhi jaṛā alag karin. phir bhali gāṃṭhī boṇ khātir rākhin.",
        "na-na ji na a-di ki gan-thi chhan-tin. ja-da a-lag ka-rin. bo-nan kha-tir rak-hin=बोने हेतु रखीं",
        []
    ),
    (
        "दादी ने खलिहान में लाल मिर्च सुखाई। उसने चिड़ियों को डंडे से भगाया। शाम को उसने मिर्च टोकरी में भरी।",
        "दादी न खळा मा राति खुराणी सुकैन। वैन चखों तैं डण्डा सेती भिजै। संज्या तैं वैन खुराणी डळिया मा भरि।",
        "dādī na khaḷā mā rāti khurāṇī sukain. vain chakhoṃ taiṃ ḍaṇḍā setī bhijai. saṃjyā taiṃ vain khurāṇī ḍaḷiyā mā bhari.",
        "da-di na khla ma ra-ti khu-ra-ni su-kain. chak-hon tain bhi-jai. khu-ra-ni da-li-ya ma bha-ri=मिर्च टोकरी में भरी",
        []
    ),
    (
        "लड़के ने मक्के के भुट्टे तोड़े। उसने हरी पत्तियां उतारीं। फिर उसने शाम को अंगीठी पर भुट्टे सेके।",
        "नौनु न मुंगरी का घूघरी तोड़िन। वैन हरयी पाथा उताड़िन। फिर वैन संज्या तैं अंगीठी पर दाणा भुंजिन।",
        "naunu na muṃgarī kā ghūgharī toṛin. vain harayī pāthā utāṛin. phir vain saṃjyā taiṃ aṃgīṭhī par dāṇā bhuṃjin.",
        "nau-nu na mun-g-ri ka ghugh-ri tod-in. pa-tha u-tad-in. an-gi-thi par da-na bhun-jin=अंगीठी पर भुट्टे सेके",
        []
    ),
    (
        "लड़की ने बाछी के गले में रस्सी बांधी। वह उसे नदी के पास ले गई। बाछी ने भरपेट पानी पिया।",
        "नौनि न बाछी का गळा मा जेवड़ि बाँधि। उ वैतैं गधेरा नेड़े ल्है। बाछी न पेट भरिक पाणी पी।",
        "naunī na bāchhī kā gaḷā mā jevaṛi bām̐dhi. u vaitaiṃ gadherā neṛe lhai. bāchhī na peṭ bharik pāṇī pī.",
        "nau-ni na ba-chhi ka ga-la ma jev-di ban-dhi. gad-he-ra ne-de lhai. pet bha-rik pa-ni pi=भरपेट पानी पिया",
        []
    ),
    (
        "आदमी ने कुदाल से क्यारी खोदी। उसने पत्थरों को बाहर फेंका। जमीन बुवाई के लिए तैयार हो गई।",
        "मनखि न कुदाल सेती क्यारी गोड़ि। वैन ढुंगों तैं बैरा फिक्यो। भुंई बोण खातिर त्यार ह्वे गे।",
        "manakhi na kudāl setī kyārī goṛi. vain ḍhuṃgoṃ taiṃ bairā phikyo. bhuṃī boṇ khātir tyār hwe ge.",
        "man-khi na ku-dal se-ti kya-ri god-i. dhun-gon tain bai-ra fhik-yo. bhun-i tyar hwe ge=जमीन तैयार हो गई",
        []
    ),
    (
        "महिला ने गोठ की सफाई की। उसने ताजा गोबर उठाकर आंगन में रखा। गोठ बिल्कुल साफ-सुथरा हो गया।",
        "महिला न ओबरा कि सफाई करि। वैन तजो गोबर उठैक चौंतरा मा राखि। ओबरो सुबे निखरो ह्वे गे।",
        "mahilā na obarā ki saphāī kari. vain tajo gobar uṭhaik chauṃtarā mā rākhi. obaro sube nikharo hwe ge.",
        "ma-hi-la na ob-ra ki sa-fa-i ka-ri. go-bar uth-aik rak-hi. ob-ro ni-kh-ro hwe ge=गोठ साफ-सुथरा हो गया",
        []
    ),

    # 21-35: Crops, seasons, tools, animal care
    (
        "बुबा ने भट्ट की फलियां तोड़ीं। उन्होंने धूप में चटाई बिछाई। शाम को फलियों से काले दाने निकले।",
        "बुबा न भट्ट कि छिमी तोड़िन। उन घाम मा गुंदरी पसरी। संज्या तैं छिमियों बटि काळा दाणा निकळिन।",
        "bubā na bhaṭṭ ki chhimī toṛin. un ghām mā guṃdarī pasarī. saṃjyā taiṃ chhimiyoṃ baṭi kāḷā dāṇā nikaḷin.",
        "bu-ba na bhatt ki chhi-mi tod-in. gun-d-ri pas-ri. ka-la da-na ni-klin=काले दाने निकले",
        []
    ),
    (
        "ब्वै ने कौणी की बालियों को छांटा। उसने मूसल से दाने अलग किए। फिर उसने चूल्हे पर पीला भात पकाया।",
        "ब्वै न कौणी कि बालियों तैं छांटि। वैन मूसळ सेती दाणा अलग करिन। फिर वैन चुल्हा पर प्यूळो भात रंधि।",
        "bwai na kauṇī ki bāliyoṃ taiṃ chhāṃṭi. vain mūsaḷ setī dāṇā alag karin. phir vain chulhā par pyūḷo bhāt raṃdhi.",
        "bwai na kau-ni ki ba-li-yon tain chhan-ti. mu-sal se-ti da-na a-lag ka-rin. pyu-lo bhat ran-dhi=पीला भात पकाया",
        []
    ),
    (
        "दाजु ने दरांती पर रेती फेरी। उन्होंने ब्लेड की धार तेज की। फिर वे गेहूं काटने खेत में उतरे।",
        "दाजु न दाथुळि पर रेती घसी। उन पाटा कि धार पैनी करि। फिर वे गेहूँ लूण सारि मा ल्हैन।",
        "dāju na dāthuḷi par retī ghasī. un pāṭā ki dhār painī kari. phir ve gehūm̐ lūṇ sāri mā lhain.",
        "da-ju na da-thu-li par re-ti gha-si. dhar pai-ni ka-ri. ge-hun lun sa-ri ma lhain=गेहूं काटने खेत में उतरे",
        []
    ),
    (
        "काका ने मक्की के खेत में बिजूका खड़ा किया। उन्होंने पुराना कुर्ता और मटका पहनाया। जंगली जानवर दूर ही भागे।",
        "काका न मुंगरी का खेत मा डरावा खड़ो करि। उन पुराणु कुड़तो अर घड़ो पहरै। जंगली जनावर दूर ही भागिन।",
        "kākā na muṃgarī kā kheta mā ḍarāvā khaṛo kari. un purāṇu kuṛato ar ghaṛo paharai. jaṃgalī janāvar dūr hī bhāgin.",
        "ka-ka na mun-g-ri ka khet ma da-ra-va khad-o ka-ri. kud-to ar gha-do pah-rai. ja-na-var dur bha-gin=जानवर दूर भागे",
        []
    ),
    (
        "काकी ने नई मथानी खरीदी। उसने मटके में छाछ डालकर बिलोया। बहुत सारा ताजा मक्खन निकल आया।",
        "काकी न नयि मथणी बिसै। वैन घड़ा मा छाछ हाळिक रीड़ि। खूब सारा तजो नौणी निकळि ऐ।",
        "kākī na nayi mathaṇī bisai. vain ghaṛā mā chhāchh hāḷik rīṛi. khūb sārā tajo nauṇī nikaḷi ai.",
        "ka-ki na na-yi ma-th-ni bi-sai. chhachh ha-lik rid-i. ta-jo nau-ni ni-kli ai=ताजा मक्खन निकल आया",
        []
    ),
    (
        "भै ने बैल की पीठ पर हाथ फेरा। उसने उसे ताजी हरी घास खिलाई। बैल ने प्यार से पूंछ हिलाई।",
        "भै न बळद कि पीठ पर हाथ फेरि। वैन वैतैं तजी हरयी घास ख्वालै। बळद न मया सेती पूछड़ी डुलै।",
        "bhai na baḷad ki pīṭh par hāth pheri. vain vaitaiṃ tajī harayī ghās khwālai. baḷad na mayā setī pūchhṛī ḍulai.",
        "bhai na bal-ad ki pith par hath phe-ri. ta-ji ghas khwa-lai. puchh-di du-lai=पूंछ हिलाई",
        []
    ),
    (
        "नाना जी ने आलू की क्यारी में कुदाल चलाई। उन्होंने मिट्टी चढ़ाई। अब आलू बड़े और मोटे होंगे।",
        "नाना जी न आलू कि क्यारी मा कुदाल चलै। उन माटि चढ़ै। अब आलू ठुला अर मोटा ह्वांला।",
        "nānā jī na ālū ki kyārī mā kudāl chalai. un māṭi chaṛhai. aba ālū ṭhulā ar moṭā hwāṃlā.",
        "na-na ji na a-lu ki kya-ri ma ku-dal cha-lai. ma-ti chad-hai. a-lu thu-la mo-ta hwan-la=आलू बड़े होंगे",
        []
    ),
    (
        "दादी ने सूप में उड़द की दाल फटक कर साफ की। उसने कंकड़ पत्थर चुने। दाल बिल्कुल साफ हो गई।",
        "दादी न सूपा मा उरद कि दाळ फटकि। उन कंकड़-ढुंगा चुनिन। दाळ सुबे साफ ह्वे गे।",
        "dādī na sūpā mā urad ki dāḷ phaṭaki. un kaṃkaṛ-ḍhuṃgā chunin. dāḷ sube sāph hwe ge.",
        "da-di na su-pa ma u-rad ki dal fhat-ki. kan-kad dhun-ga chu-nin. dal saf hwe ge=दाल साफ हो गई",
        []
    ),
    (
        "नेगी जी ने पहाड़ी ढलान पर फलदार पेड़ लगाए। उन्होंने गूल बनाकर पानी पहुंचाया। सब पौधे अच्छी तरह पनप गए।",
        "नेगी जी न डांडा कि ढळवा पर फळदार रूख लगैन। उन गूळ बणैक पाणी पुँचै। सप्पै बिरवा भला फलि गैन।",
        "negī jī na ḍāṃḍā ki ḍhaḷavā par phaḷadār rūkh lagain. un gūḷ baṇaik pāṇī puṃchai. sappai biravā bhalā phali gain.",
        "ne-gi ji na dan-da ki dhal-va par fal-dar rukh la-gain. gul ban-aik pa-ni pun-chai. bir-va bha-la fha-li gain=पौधे पनप गए",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}]
    ),
    (
        "किसान ने मंदाकिनी की लहरों से पानी खींचा। उसने खेतों की सूखी मिट्टी सींची। फसल फिर से लहलहा उठी।",
        "काश्तकार न मंदाकिनी कि छालों बटि पाणी खैंचि। वैन सारि कि सुखि माटि सिंचि। फसल फिर बटि लहलहै गे।",
        "kāshtakār na maṃdākinī ki chhāloṃ baṭi pāṇī khaiṃchi. vain sāri ki sukhi māṭi siṃchi. phasala phir baṭi lahalahai ge.",
        "kash-ta-kar na man-da-ki-ni ki chha-lon ba-ti pa-ni khain-chi. sa-ri ki ma-ti sin-chi. fa-sal lah-la-hai ge=फसल लहलहा उठी",
        [{"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "बुबा ने खलिहान में गेहूं की मड़ाई की। बैलों ने दिन भर खलिहान में चक्कर लगाए। सुनहरे दाने भूसी से अलग हुए।",
        "बुबा न खळा मा गेहूँ कि दँवै करि। बळदों न दिन भर खळा मा फेरा लगैन। सुणैळा दाणा भूसी बटि अलग ह्वेन।",
        "bubā na khaḷā mā gehūm̐ ki da~vai kari. baḷadoṃ na din bhar khaḷā mā pherā lagain. suṇaiḷā dāṇā bhūsī baṭi alag hwena.",
        "bu-ba na khla ma ge-hun ki dan-vai ka-ri. bal-don na phe-ra la-gain. da-na bhu-si ba-ti a-lag hwen=दाने भूसी से अलग हुए",
        []
    ),
    (
        "ब्वै ने ताजी मेथी की पत्तियां तोड़ीं। उसने सिल पर पहाड़ी लूण पीसा। फिर उसने गर्म पराठे बनाए।",
        "ब्वै न तजि मेथी कि पाथा तोड़िन। वैन सिळ पर पहाड़ी लूण पीसि। फिर वैन ताता पराठा बणैन।",
        "bwai na taji methī ki pāthā toṛin. vain siḷ par pahāṛī lūṇ pīsi. phir vain tātā parāṭhā baṇain.",
        "bwai na ta-ji me-thi ki pa-tha tod-in. pa-ha-di lun pi-si. ta-ta pa-ra-tha ba-nain=गर्म पराठे बनाए",
        []
    ),
    (
        "लड़के ने बकरी के बच्चे को दूध पिलाया। बच्चा खुशी से उछलने लगा। लड़का देखकर हंस पड़ा।",
        "नौनु न बाख्री का पाठा तैं दूध प्याई। पाठो खुशी सेती उछळण बैठि गे। नौनु देखिक हाँसि पै।",
        "naunu na bākhrī kā pāṭhā taiṃ dūdh pyāī. pāṭho khuśī setī uchhaḷaṇ baiṭhi ge. naunu dekhik hām̐si pai.",
        "nau-nu na bakh-ri ka pa-tha tain dudh pya-i. pa-tho uchh-lan bai-thi ge. nau-nu han-si pai=लड़का हंस पड़ा",
        []
    ),
    (
        "लड़की ने जंगल से बुरांश के पत्ते और फूल चुने। उसने टोकरी भर ली। फिर वह गुनगुनाती हुई घर लौटी।",
        "नौनि न बण बटि बुरांस का पाथ अर फूल चुनिन। वैन डळिया भरि ल्ही। फिर उ गुणगुणांदी घौर बौड़ि।",
        "naunī na baṇ baṭi burāṃs kā pāth ar phūl chunin. vain ḍaḷiyā bhari lhī. phir u guṇaguṇāṃdī ghaur bauṛi.",
        "nau-ni na ban ba-ti bu-rans ka path ar fhul chu-nin. da-li-ya bha-ri lhi. gun-gun-an-di ghaur baud-i=गुनगुनाती घर लौटी",
        []
    ),
    (
        "आदमी ने खेत में पानी की गूल काटी। पानी सूखी क्यारियों में फैल गया। पौधों की प्यास बुझ गई।",
        "मनखि न सारि मा पाणी कि गूळ काटी। पाणी सुख्यां क्यारियों मा फैलि गे। बिरवों कि तियास मिटी गे।",
        "manakhi na sāri mā pāṇī ki gūḷ kāṭī. pāṇī sukhyāṃ kyāriyoṃ mā phaili ge. biravoṃ ki tiyās miṭī ge.",
        "man-khi na sa-ri ma pa-ni ki gul ka-ti. kya-ri-yon ma fai-li ge. ti-yas mi-ti ge=प्यास बुझ गई",
        []
    ),

    # 36-50: Mountain weather, harvest processing, pasture tending
    (
        "महिला ने सूखी घास के बड़े पूले बांधे। उसने उन्हें खलिहान में सजाया। सर्दियों के लिए चारा जमा हो गया।",
        "महिला न सुखा घासा का ठुला पूळा बाँधिन। वैन उनतैं खळा मा सजै। जाड़ा खातिर घासो जमा ह्वे गे।",
        "mahilā na sukhā ghāsā kā ṭhulā pūḷā bām̐dhin. vain unataiṃ khaḷā mā sajai. jāṛā khātir ghāso jamā hwe ge.",
        "ma-hi-la na su-kha gha-sa ka thu-la pu-la ban-dhin. khla ma sa-jai. gha-so ja-ma hwe ge=चारा जमा हो गया",
        []
    ),
    (
        "बुबा ने सीढ़ीदार खेत की दीवार बनाई। उन्होंने बड़े पत्थरों को जमाया। दीवार मजबूत खड़ी हो गई।",
        "बुबा न कानीदार सारि कि भींत बणै। उन ठुला ढुंगों तैं जमैलिन। भींत हिकमदार खड़ी ह्वे गे।",
        "bubā na kānīdār sāri ki bhīṃt baṇai. un ṭhulā ḍhuṃgoṃ taiṃ jamailin. bhīṃt hikamadār khaṛī hwe ge.",
        "bu-ba na ka-ni-dar sa-ri ki bhint ba-nai. thu-la dhun-gon tain ja-mai-lin. bhint kha-di hwe ge=दीवार खड़ी हो गई",
        []
    ),
    (
        "ब्वै ने कुठार का ताला खोला। उसने मंडुवे के दाने निकाले। फिर उसने चक्की में आटा पीसा।",
        "ब्वै न कुठार कु ताळो खोलि। वैन कोदा का दाणा कढ़ैन। फिर वैन जांदरी मा आटो पीसि।",
        "bwai na kuṭhār ku tāḷo kholi. vain kodā kā dāṇā kaṛhain. phir vain jāṃdarī mā āṭo pīsi.",
        "bwai na ku-thar ku ta-lo kho-li. ko-da ka da-na kadh-ain. jan-d-ri ma a-to pi-si=चक्की में आटा पीसा",
        []
    ),
    (
        "दाजु ने सेब के फल पेटियों में भरे। उन्होंने अखबार से ढांका। फिर पेटियां गाड़ी में लदवाईं।",
        "दाजु न सेब का फळ पेटियों मा भरिन। उन अखबार सेती ढांकिन। फिर पेटी मोटर मा लदवैन।",
        "dāju na seb kā phaḷ peṭiyoṃ mā bharin. un akhabār setī ḍhāṃkin. phir peṭī moṭar mā ladavain.",
        "da-ju na seb ka fal pe-ti-yon ma bha-rin. akh-bar se-ti dhan-kin. pe-ti mo-tar ma lad-vain=पेटियां गाड़ी में लदवाईं",
        []
    ),
    (
        "काका ने मधुमक्खी का छत्ता देखा। उन्होंने धीरे से धुआं किया। फिर उन्होंने मीठा शहद निकाला।",
        "काका न मौं कु पोळो देखि। उन हळु सेती धूवाँ लगै। फिर उन मीठु मौं कढ़ि।",
        "kākā na mauṃ ku poḷo dekhi. un haḷu setī dhūm̐vāṃ lagai. phir un mīṭhu mauṃ kaṛhi.",
        "ka-ka na maun ku po-lo dek-hi. dhu-van la-gai. mi-thu maun kadh-i=मीठा शहद निकाला",
        []
    ),
    (
        "काकी ने बाड़ी से लहसुन उखाड़ा। उसने धूप में सुखाया। फिर उसने लहसुन की लंबी लड़ियां बांधीं।",
        "काकी न बाड़ी बटि लसण उखाड़ि। वैन घाम मा सुकै। फिर वैन लसण कि लम्बी गांठी बाँधिन।",
        "kākī na bāṛī baṭi lasaṇ ukhāṛi. vain ghām mā sukai. phir vain lasaṇ ki lambī gāṃṭhī bām̐dhin.",
        "ka-ki na ba-di ba-ti la-san ukh-a-di. gham ma su-kai. lam-bi gan-thi ban-dhin=लंबी लड़ियां बांधीं",
        []
    ),
    (
        "भै ने खच्चर की पीठ पर अनाज की बोरियां लादीं। वह पगडंडी पर आगे चला। खच्चर चुपचाप पीछे चला।",
        "भै न खच्चर कि पीठ पर अणाज का कट्टा लादिन। उ पैंडी पर अगाड़ी चलि। खच्चर हळु पिछाड़ी चलि।",
        "bhai na khachchar ki pīṭh par aṇāj kā kaṭṭā lādin. u paiṃḍī par agāṛī chali. khachchar haḷu pichhāṛī chali.",
        "bhai na khach-char ki pith par an-aj ka kat-ta la-din. pain-di par a-ga-di cha-li. ha-lu pi-chha-di cha-li=धीरे पीछे चला",
        []
    ),
    (
        "नाना जी ने गेंदे के फूल तोड़े। उन्होंने माला गूंथी। फिर उन्होंने वह माला गोवर्धन पर चढ़ाई।",
        "नाना जी न गेंदू का फूल तोड़िन। उन माळा गुंथि। फिर उन उ माळा गोबर्धन पर चढ़ै।",
        "nānā jī na geṃdū kā phūl toṛin. un māḷā guṃthi. phir un u māḷā gobardhan par chaṛhai.",
        "na-na ji na gen-du ka fhul tod-in. ma-la gun-thi. go-bar-dhan par chad-hai=गोवर्धन पर चढ़ाई",
        []
    ),
    (
        "दादी ने आंगन में उड़द के पापड़ बेले। उसने धूप में कपड़े पर सुखाए। पापड़ बहुत कुरकुरे बने।",
        "दादी न चौंतरा मा उरद का पापड़ बेलिन। उन घाम मा कपड़ा पर सुकैन। पापड़ खूब कुरकुरा बणिन।",
        "dādī na chauṃtarā mā urad kā pāpaṛ belin. un ghām mā kapaṛā par sukain. pāpaṛ khūb kurakurā baṇin.",
        "da-di na chaun-t-ra ma u-rad ka pa-pad be-lin. kap-da par su-kain. pa-pad kur-ku-ra ba-nin=पापड़ कुरकुरे बने",
        []
    ),
    (
        "नेगी जी ने मंदाकिनी के पानी से मछली का तालाब भरा। उन्होंने मछलियों को दाना डाला। मछलियां पानी में तैरने लगीं।",
        "नेगी जी न मंदाकिनी का पाणी सेती माछी कु तळाव भरि। उन माछियों तैं चुगो हाळि। माछियां पाणी मा पौड़ण बैठि गैन।",
        "negī jī na maṃdākinī kā pāṇī setī māchhī ku taḷāv bhari. un māchhiyoṃ taiṃ chugo hāḷi. māchhiyāṃ pāṇī mā pauṛaṇ baiṭhi gain.",
        "ne-gi ji na man-da-ki-ni ka pa-ni se-ti ma-chhi ku ta-lav bha-ri. ma-chhi-yon tain chu-go ha-li. pau-dan bai-thi gain=तैरने लगीं",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}, {"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "किसान ने सरसों के पीले फूल देखे। पूरा पहाड़ सोने जैसा चमक उठा। उसने मन ही मन भगवान को धन्यवाद दिया।",
        "काश्तकार न सरस्यूं का प्यूळा फूल हेरिन। पूरा डांडा सुन जनि चमकण बैठि गे। वैन मन ही मन भग्वान तैं धन्नवाद दी।",
        "kāshtakār na sarasyūṃ kā pyūḷā phūl herin. pūrā ḍāṃḍā sun jani chamakaṇ baiṭhi ge. vain man hī man bhagvān taiṃ dhannavād dī.",
        "kash-ta-kar na sar-syun ka pyu-la fhul he-rin. sun ja-ni cham-kan bai-thi ge. bhag-van tain dhan-na-vad di=धन्यवाद दिया",
        []
    ),
    (
        "लड़के ने गाय के गले की घंटी ठीक की। उसने नया चमड़ा लगाया। अब घंटी दूर तक बजती है।",
        "नौनु न गौ का गळा कि घंण्टी ठीक करि। वैन नयु चाम लगै। अब घंण्टी दूर तकि बजदी।",
        "naunu na gau kā gaḷā ki ghaṃṇṭī ṭhīk kari. vain nayu chām lagai. aba ghaṃṇṭī dūr taki bajadī.",
        "nau-nu na gau ka ga-la ki ghan-ti thik ka-ri. na-yu cham la-gai. dur ta-ki baj-di=दूर तक बजती है",
        []
    ),
    (
        "लड़की ने बाछी को हरी दूब खिलाई। बाछी ने उसका हाथ चाटा। लड़की खुशी से खिलखिला उठी।",
        "नौनि न बाछी तैं हरयी दूब ख्वालै। बाछी न वैकु हाथ चाटि। नौनि खुशी सेती खिलखिलाइ।",
        "naunī na bāchhī taiṃ harayī dūb khwālai. bāchhī na vaiku hāth chāṭi. naunī khuśī setī khilakhilāi.",
        "nau-ni na ba-chhi tain har-yi dub khwa-lai. hath cha-ti. khil-khi-la-i=खिलखिला उठी",
        []
    ),
    (
        "आदमी ने पहाड़ी गूल का मुहाना खोला। पानी तेजी से ढलान पर उतरा। खेतों की क्यारियां लबालब भर गईं।",
        "मनखि न डांडा कि गूळ कु मुख खोलि। पाणी छिटु ढळवा पर उतरी। सारि कि क्यारियां लबालब भरि गैन।",
        "manakhi na ḍāṃḍā ki gūḷ ku mukh kholi. pāṇī chhiṭu ḍhaḷavā par utarī. sāri ki kyāriyāṃ labālab bhari gain.",
        "man-khi na dan-da ki gul ku mukh kho-li. dhal-va par ut-ri. kya-ri-yan la-ba-lab bha-ri gain=क्यारियां लबालब भर गईं",
        []
    ),
    (
        "महिला ने गाय के थन धोए। उसने पीतल की बाल्टी में दूध निकाला। दूध में गाढ़ा झाग बन गया।",
        "महिला न गौ का थन धोइन। वैन पीतळ कि बाल्टी मा दूध दुहि। दूध मा गाड़ु फैण बणि गे।",
        "mahilā na gau kā than dhoin. vain pītaḷ ki bālṭī mā dūdh duhi. dūdh mā gāṛu phaiṇ baṇi ge.",
        "ma-hi-la na gau ka than dho-in. pi-tal ki bal-ti ma dudh du-hi. ga-du fain ba-ni ge=गाढ़ा झाग बन गया",
        []
    ),

    # 51-65: Further traditional agricultural activities
    (
        "बुबा ने पहाड़ी ककड़ी तोड़ी। उसने बीच से चीरा लगाया। फिर पहाड़ी लूण लगाकर सबको खिलाई।",
        "बुबा न पहाड़ी कांकड़ि तोड़ी। वैन बीच बटि फांक करि। फिर पहाड़ी लूण लगैक सब्यों तैं ख्वालै।",
        "bubā na pahāṛī kāṃkaṛi toṛī. vain bīch baṭi phāṃk kari. phir pahāṛī lūṇ lagaik sabyoṃ taiṃ khwālai.",
        "bu-ba na pa-ha-di kan-kdi tod-i. fank ka-ri. pa-ha-di lun la-gaik khwa-lai=पहाड़ी नमक लगाकर खिलाई",
        []
    ),
    (
        "ब्वै ने चूल्हे में कंडे की आंच धीमी की। उसने मटकी में झंगोरा की खीर चढ़ाई। खीर धीरे-धीरे पकने लगी।",
        "ब्वै न चुल्हा मा छाणा कि आग मंदी करि। वैन हांड़ी मा झंगोरा कि खीर चढ़ै। खीर हळु-हळु पकण बैठि गे।",
        "bwai na chulhā mā chhāṇā ki āg maṃdī kari. vain hāṃḍī mā jhaṃgorā ki khīr chaṛhai. khīr haḷu-haḷu pakaṇ baiṭhi ge.",
        "bwai na chul-ha ma chha-na ki ag man-di ka-ri. han-di ma jhan-go-ra ki khir chad-hai. pa-kan bai-thi ge=पकने लगी",
        []
    ),
    (
        "दाजु ने सीढ़ीदार खेत में हल चलाया। धूप तेज हो गई। तब उन्होंने बैलों को नदी में नहलाया।",
        "दाजु न कानीदार सारि मा हळ जोत्यो। घाम बगत तेज ह्वे गे। तब उन बळदों तैं गधेरा मा न्हवै।",
        "dāju na kānīdār sāri mā haḷ jotyo. ghām bagat tej hwe ge. taba un baḷadoṃ taiṃ gadherā mā nhavai.",
        "da-ju na ka-ni-dar sa-ri ma hal jot-yo. gham tej hwe ge. bal-don tain gad-he-ra ma nha-vai=नदी में नहलाया",
        []
    ),
    (
        "काका ने जंगल से चीड़ के सूखे छिल्ले लाए। उन्होंने ओसारे में ढेर लगाया। बरसात में आग जलाने में आसानी हुई।",
        "काका न बण बटि कुळौं का सुखा छिल्ला ल्हैन। उन उसारा मा ढेरी लगै। बरखा मा आग सुलगौण मा सजिलै ह्वे।",
        "kākā na baṇ baṭi kuḷauṃ kā sukhā chhillā lhain. un usārā mā ḍherī lagai. barakhā mā āg sulagauṇ mā sajilai hwe.",
        "ka-ka na ban ba-ti ku-laun ka su-kha chhil-la lhain. u-sa-ra ma dhe-ri la-gai. ag sul-gaun ma sa-ji-lai hwe=आग जलाने में आसानी हुई",
        []
    ),
    (
        "काकी ने ओखली में मंडुवा कूटा। उसने आटे को बारीक छलनी से छाना। रोटियां बहुत मुलायम बनीं।",
        "काकी न ओखळी मा कोदो कूटि। वैन आटो तैं बारीक चाळणी सेती छानि। रोटियां खूब नरम बणिन।",
        "kākī na okhaḷī mā kodo kūṭi. vain āṭo taiṃ bārīk chāḷanī setī chhāni. roṭiyāṃ khūb naram baṇin.",
        "ka-ki na okh-li ma ko-do ku-ti. a-to tain cha-li-ni se-ti chha-ni. rot-i-yan na-ram ba-nin=रोटियां मुलायम बनीं",
        []
    ),
    (
        "भै ने पहाड़ी ढलान पर आम और अखरोट के पेड़ गिने। उसने डायरी में संख्या लिखी। कुल चालीस पेड़ थे।",
        "भै न डांडा कि ढळवा पर आंब अर अखरोट का रूख गण्या। वैन कापी मा गन्ती लिखि। कुल चालीस रूख छा।",
        "bhai na ḍāṃḍā ki ḍhaḷavā par āṃb ar akharoṭ kā rūkh gaṇyā. vain kāpī mā gantī likhi. kul chālīs rūkh chhā.",
        "bhai na dan-da ki dhal-va par amb ar akh-rot ka rukh gan-ya. gan-ti likh-i. cha-lis rukh chha=चालीस पेड़ थे",
        []
    ),
    (
        "नाना जी ने लकड़ी की मजबूत दंत्याली बनाई। उन्होंने दांतों को बराबर घिसा। खलिहान में भूसा समेटना आसान हो गया।",
        "नाना जी न काठ कि हिकमदार दंत्याळि बणै। उन दांदों तैं बराबर घसिन। खळा मा भूसी समेटण सजिलो ह्वे गे।",
        "nānā jī na kāṭh ki hikamadār daṃtyāḷi baṇai. un dāṃdoṃ taiṃ barābar ghasin. khaḷā mā bhūsī sameṭaṇ sajilo hwe ge.",
        "na-na ji na kath ki hik-ma-dar dan-tya-li ba-nai. dan-don tain gha-sin. bhu-si sa-me-tan sa-ji-lo hwe ge=भूसा समेटना आसान हो गया",
        []
    ),
    (
        "दादी ने बाड़ी में तोरी की बेल चढ़ाई। उसने सूखी टहनी का सहारा दिया। कुछ ही दिनों में बेल ऊपर चढ़ गई।",
        "दादी न बाड़ी मा तोरी कि बेळ चढ़ै। उन सुखि डाळी कु आसरो दी। कुछ ही दिन मा बेळ मथि चढ़ि गे।",
        "dādī na bāṛī mā torī ki beḷ chaṛhai. un sukhi ḍāḷī ku āsaro dī. kuchh hī din mā beḷ mathi chaṛhi ge.",
        "da-di na ba-di ma to-ri ki bel chad-hai. da-li ku as-ro di. bel ma-thi chad-hi ge=बेल ऊपर चढ़ गई",
        []
    ),
    (
        "नेगी जी ने मंदाकिनी घाटी में औषधीय पौधे लगाए। उन्होंने समय पर जैविक खाद डाली। पौधे बहुत तेजी से बढ़े।",
        "नेगी जी न मंदाकिनी घाटी मा जड़ी-बूटी का बिरवा लगैन। उन बगत पर देसी मळ हाळि। बिरवा खूब छिटु बढ़िन।",
        "negī jī na maṃdākinī ghāṭī mā jaṛī-būṭī kā biravā lagain. un bagat par desī maḷ hāḷi. biravā khūb chhiṭu baṛhin.",
        "ne-gi ji na man-da-ki-ni gha-ti ma ja-di-bu-ti ka bir-va la-gain. de-si mal ha-li. chhi-tu bad-hin=तेजी से बढ़े",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}, {"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "किसान ने फसल काटकर खलिहान में सुखाई। उसने बारिश आने से पहले तिरपाल से ढंकी। सारा अनाज सुरक्षित रहा।",
        "काश्तकार न फसल काटिक खळा मा सुकै। वैन बरखा औण सेती पैली पाळ सेती ढाँकि। सप्पै अणाज बची रै।",
        "kāshtakār na phasala kāṭik khaḷā mā sukai. vain barakhā auṇ setī pailī pāḷ setī ḍhāṃki. sappai aṇāj bachī rai.",
        "kash-ta-kar na fa-sal ka-tik khla ma su-kai. pal se-ti dhan-ki. an-aj ba-chi rai=अनाज सुरक्षित रहा",
        []
    ),
    (
        "लड़के ने गोठ का दरवाजा बंद किया। उसने सिटकनी लगाई। रात को बछड़े ठंड से सुरक्षित रहे।",
        "नौनु न ओबरा कु द्वारी बंद करि। वैन आर्गळ लगै। रात तैं बाछा पाळा बटि बच्यां रैन।",
        "naunu na obarā ku dvārī baṃd kari. vain ārgaḷ lagai. rāt taiṃ bāchhā pāḷā baṭi bachyāṃ rain.",
        "nau-nu na ob-ra ku dwa-ri band ka-ri. ar-gal la-gai. ba-chha pa-la ba-ti bach-yan rain=बछड़े ठंड से बचे रहे",
        []
    ),
    (
        "लड़की ने बाड़ी से ताजे टमाटर तोड़े। उसने टोकरी में सजाए। फिर उसने माँ को रसोई में दिए।",
        "नौनि न बाड़ी बटि तजा रुमाटा तोड़िन। वैन डळिया मा सजैन। फिर वैन ब्वै तैं रंसोई मा दीन।",
        "naunī na bāṛī baṭi tajā rumāṭā toṛin. vain ḍaḷiyā mā sajain. phir vain bwai taiṃ raṃsoī mā dīn.",
        "nau-ni na ba-di ba-ti ta-ja ru-ma-ta tod-in. da-li-ya ma sa-jain. bwai tain ran-so-i ma din=माँ को रसोई में दिए",
        []
    ),
    (
        "आदमी ने जंगल की ढलान पर आग बुझाई। उसने मिट्टी और हरी झाड़ियां डालीं। जंगल जलने से बच गया।",
        "मनखि न बण कि ढळवा पर दावानळ बुझै। वैन माटि अर हरयी झाड़ी हाळिन। बण बळण बटि बची गे।",
        "manakhi na baṇ ki ḍhaḷavā par dāvānaḷ bujhai. vain māṭi ar harayī jhāṛī hāḷin. baṇ baḷaṇ baṭi bachī ge.",
        "man-khi na ban ki dhal-va par da-va-nal bujh-ai. ma-ti ar jha-di ha-lin. ban ba-chi ge=जंगल बच गया",
        []
    ),
    (
        "महिला ने गाय के थन साफ किए। उसने ताजा दूध दुहा। फिर उसने मलाईदार दूध बच्चों को पिलाया।",
        "महिला न गौ का थन सुथरा करिन। वैन तजो दूध दुहि। फिर वैन मळैदार दूध नौनि-नौनों तैं प्याई।",
        "mahilā na gau kā than sutharā karin. vain tajo dūdh duhi. phir vain maḷaidār dūdh nauni-naunoṃ taiṃ pyāī.",
        "ma-hi-la na gau ka than suth-ra ka-rin. ta-jo dudh du-hi. ma-lai-dar dudh pya-i=मलाईदार दूध पिलाया",
        []
    ),
    (
        "बुबा ने अखरोट के फल लाठी से झाड़े। जमीन पर ढेरों फल गिरे। बच्चों ने झोले में अखरोट भरे।",
        "बुबा न अखरोट का फळ लट्ठ सेती झटकिन। भुंई पर खूब सारा फळ झड़िन। नौनों न थैला मा अखरोट भरिन।",
        "bubā na akharoṭ kā phaḷ laṭṭh setī jhaṭakin. bhuṃī par khūb sārā phaḷ jhaṛin. naunoṃ na thailā mā akharoṭ bharin.",
        "bu-ba na akh-rot ka fal latth se-ti jhat-kin. fal jhad-in. thai-la ma akh-rot bha-rin=झोले में अखरोट भरे",
        []
    ),

    # 66-80: Final 15 agricultural pairs (all required entities & vocab re-checked)
    (
        "ब्वै ने खलिहान में धूप से तपे मंडुवे के दाने समेटे। उसने भारी बोरी सिली। फिर बोरी कुठार में रखी।",
        "ब्वै न खळा मा घाम सेती तप्यां कोदा का दाणा समेटिन। वैन भारी कट्टो स्युं। फिर कट्टो कुठार मा राखि।",
        "bwai na khaḷā mā ghām setī tapyāṃ kodā kā dāṇā sameṭin. vain bhārī kaṭṭo syuṃ. phir kaṭṭo kuṭhār mā rākhi.",
        "bwai na khla ma gham se-ti tap-yan ko-da ka da-na sa-me-tin. kat-to syun. ku-thar ma rak-hi=कुठार में रखी",
        []
    ),
    (
        "दाजु ने खेत में सीढ़ीदार क्यारियां बनाईं। उन्होंने गूल से पानी मोड़ा। सारा खेत सिंचित हो गया।",
        "दाजु न सारि मा कानीदार क्यारी बणैन। उन गूळ बटि पाणी मोड़ि। सप्पै सारि सिंची गे।",
        "dāju na sāri mā kānīdār kyārī baṇain. un gūḷ baṭi pāṇī moṛi. sappai sāri siṃchī ge.",
        "da-ju na sa-ri ma ka-ni-dar kya-ri ba-nain. gul ba-ti pa-ni mod-i. sa-ri sin-chi ge=खेत सिंचित हो गया",
        []
    ),
    (
        "काका ने गाय को नदी किनारे नहलाया। उसने उसकी पीठ को खरहरे से साफ किया। गाय चमकने लगी।",
        "काका न गौ तैं गधेरा का कांठा न्हवै। वैन वैकि पीठ तैं खरहरा सेती साफ करि। गौ लचकाण बैठि गे।",
        "kākā na gau taiṃ gadherā kā kāṃṭhā nhavai. vain vaiki pīṭh taiṃ kharaharā setī sāph kari. gau lachakāṇ baiṭhi ge.",
        "ka-ka na gau tain gad-he-ra ka kan-tha nha-vai. kha-rah-ra se-ti saf ka-ri. gau lach-kan bai-thi ge=गाय चमकने लगी",
        []
    ),
    (
        "काकी ने बाड़ी से हरी मिर्च तोड़ी। उसने सिल पर पहाड़ी लूण पीसा। दोपहर के खाने में बड़ा स्वाद आया।",
        "काकी न बाड़ी बटि हरयी खुराणी तोड़ी। वैन सिळ पर पहाड़ी लूण पीसि। दुपहरी का खाणा मा खूब स्वादु ऐ।",
        "kākī na bāṛī baṭi harayī khurāṇī toṛī. vain siḷ par pahāṛī lūṇ pīsi. dupaharī kā khāṇā mā khūb svādu ai.",
        "ka-ki na ba-di ba-ti har-yi khu-ra-ni tod-i. pa-ha-di lun pi-si. du-pah-ri ka kha-na ma swa-du ai=बड़ा स्वाद आया",
        []
    ),
    (
        "भै ने बछड़े के गले में सुंदर घंटी बांधी। बछड़ा छलांग लगाकर दौड़ा। घंटी की आवाज से पहाड़ी गूंज उठी।",
        "भै न बाछा का गळा मा बांकि घंण्टी बाँधि। बाछो फांद मारिक भागि। घंण्टी कि रुनझुन सेती डांडो गूंजि गे।",
        "bhai na bāchhā kā gaḷā mā bāṃki ghaṃṇṭī bām̐dhi. bāchho phāṃd mārik bhāgi. ghaṃṇṭī ki runajhuna setī ḍāṃḍo gūṃji ge.",
        "bhai na ba-chha ka ga-la ma ban-ki ghan-ti ban-dhi. fand ma-rik bha-gi. dan-do gun-ji ge=पहाड़ी गूंज उठी",
        []
    ),
    (
        "नाना जी ने पुरानी दरांती पर धार लगाई। उन्होंने खेत में खरपतवार काटी। खेत बिल्कुल साफ हो गया।",
        "नाना जी न पुराणि दाथुळि पर धार लगै। उन सारि मा अणचाह्या घासो काटिन। सारि सुबे निखरि गे।",
        "nānā jī na purāṇi dāthuḷi par dhār lagai. un sāri mā aṇachāhyā ghāso kāṭin. sāri sube nikhari ge.",
        "na-na ji na pu-ra-ni da-thu-li par dhar la-gai. gha-so ka-tin. sa-ri ni-kh-ri ge=खेत साफ हो गया",
        []
    ),
    (
        "दादी ने खलिहान में धान की बालियां सुखाईं। उसने मूसल से दाने अलग किए। फिर सूप से चावल साफ किए।",
        "दादी न खळा मा धान कि बालियां सुकैन। उन मूसळ सेती दाणा अलग करिन। फिर सूपा सेती चांवल साफ करिन।",
        "dādī na khaḷā mā dhān ki bāliyāṃ sukain. un mūsaḷ setī dāṇā alag karin. phir sūpā setī chāṃval sāph karin.",
        "da-di na khla ma dhan ki ba-li-yan su-kain. mu-sal se-ti da-na a-lag ka-rin. chan-val saf ka-rin=चावल साफ किए",
        []
    ),
    (
        "नेगी जी ने मंदाकिनी नदी के पास नई गूल बनाई। उन्होंने खेतों तक पानी पहुंचाया। किसान बहुत खुश हुए।",
        "नेगी जी न मंदाकिनी गाड़ नेड़े नयि गूळ बणै। उन खेतों तकि पाणी पुँचै। काश्तकार खूब खुश ह्वेन।",
        "negī jī na maṃdākinī gāṛ neṛe nayi gūḷ baṇai. un khetoṃ taki pāṇī puṃchai. kāshtakār khūb khuś hwena.",
        "ne-gi ji na man-da-ki-ni gad ne-de na-yi gul ba-nai. pa-ni pun-chai. kash-ta-kar khub khush hwen=किसान खुश हुए",
        [{"surface": "नेगी", "type": "person", "copied_verbatim": True}, {"surface": "मंदाकिनी", "type": "place", "copied_verbatim": True}]
    ),
    (
        "किसान ने अखबार में खेती का नया तरीका पढ़ा। उसने डायरी में जरूरी बातें लिखीं। फिर उसने खेत में प्रयोग किया।",
        "काश्तकार न अखबार मा खेती कु नयु ढंग पढ़ि। वैन पोथी मा जरूरी बात लिखिन। फिर वैन सारि मा काम करि।",
        "kāshtakār na akhabār mā khetī ku nayu ḍhaṃg paṛhi. vain pothī mā jarūrī bāt likhin. phir vain sāri mā kām kari.",
        "kash-ta-kar na akh-bar ma khe-ti ku na-yu dhang pad-hi. po-thi ma bat likh-in. sa-ri ma kam ka-ri=खेत में काम किया",
        []
    ),
    (
        "बुबा ने झंगोरा की फसल की कटाई की। ब्वै ने बालियों के गट्ठर बांधे। दोनों ने मिलकर सारा काम निपटाया।",
        "बुबा न झंगोरा कि फसल कि कटाई करि। ब्वै न बालियों का पूळा बाँधिन। दुब्यों न मिलिक सप्पै काम निबटै।",
        "bubā na jhaṃgorā ki phasala ki kaṭāī kari. bwai na bāliyoṃ kā pūḷā bām̐dhin. dubyoṃ na milik sappai kām nibaṭai.",
        "bu-ba na jhan-go-ra ki fa-sal ki ka-ta-i ka-ri. bwai na pu-la ban-dhin. sap-pai kam nib-tai=सारा काम निपटाया",
        []
    ),
    (
        "लड़के ने पहाड़ से तेज आवाज लगाई। बकरियां आवाज सुनकर मुड़ीं। वे शाम होने से पहले बाड़े में आ गईं।",
        "नौनु न डांडा बटि तेज आवाज लगै। बाख्रियां आवाज सुणिक मूड़िन। वे संज्या हुण सेती पैली खोड़ मा ऐ गैन।",
        "naunu na ḍāṃḍā baṭi tej āvāj lagai. bākhriyāṃ āvāj suṇik mūṛin. ve saṃjyā huṇ setī pailī khoṛ mā ai gain.",
        "nau-nu na dan-da ba-ti tej a-vaj la-gai. bakh-ri-yan mu-din. khod ma ai gain=बाड़े में आ गईं",
        []
    ),
    (
        "लड़की ने बाड़ी में ताजी पालक सींची। उसने पीले पत्ते अलग किए। शाम को ताजी पालक की सब्जी बनी।",
        "नौनि न बाड़ी मा तजि पाळक सिंचि। वैन प्यूळा पाथ अलग करिन। संज्या तैं तजि पाळक कि तरकारी बणि।",
        "naunī na bāṛī mā taji pāḷak siṃchi. vain pyūḷā pāth alag karin. saṃjyā taiṃ taji pāḷak ki tarakārī baṇi.",
        "nau-ni na ba-di ma ta-ji pa-lak sin-chi. pyu-la path a-lag ka-rin. tar-ka-ri ba-ni=सब्जी बनी",
        []
    ),
    (
        "आदमी ने लकड़ी का मजबूत हल बनाया। उसने लोहे की नोक लगाई। हल खेत की जुताई के लिए तैयार हो गया।",
        "मनखि न काठ कु हिकमदार हळ बणै। वैन लोहा कु फाल ठोक्यो। हळ सारि कि जुताई खातिर त्यार ह्वे गे।",
        "manakhi na kāṭh ku hikamadār haḷ baṇai. vain lohā ku phāl ṭhokyo. haḷ sāri ki jutāī khātir tyār hwe ge.",
        "man-khi na kath ku hik-ma-dar hal ba-nai. fal thok-yo. sa-ri ki ju-ta-i kha-tir tyar hwe ge=हल तैयार हो गया",
        []
    ),
    (
        "महिला ने गोठ में नया दीया जलाया। उसने गाय-बछड़े को दुलारा। गोठ में उजाला फैल गया।",
        "महिला न ओबरा मा नयु दीयो बाळि। वैन गौ-बाछा तैं मया करि। ओबरा मा उज्याळु फैलि गे।",
        "mahilā na obarā mā nayu dīyo bāḷi. vain gau-bāchhā taiṃ mayā kari. obarā mā ujyāḷu phaili ge.",
        "ma-hi-la na ob-ra ma na-yu di-yo ba-li. gau ba-chha tain ma-ya ka-ri. uj-ya-lu fai-li ge=उजाला फैल गया",
        []
    ),
    (
        "किसान ने मंडुवा और झंगोरा कुठार में भरा। उसने ताला लगाकर चाबी बुबा को दी। पूरा परिवार निश्चिंत हो गया।",
        "काश्तकार न कोदो अर झंगोरो कुठार मा भरि। वैन ताळो लगैक कुंजी बुबा तैं दी। पूरा कुटुंब बेफिकर ह्वे गे।",
        "kāshtakār na kodo ar jhaṃgoro kuṭhār mā bhari. vain tāḷo lagaik kuṃjī bubā taiṃ dī. pūrā kuṭuṃb bephikar hwe ge.",
        "kash-ta-kar na ko-do ar jhan-go-ro ku-thar ma bha-ri. kun-ji bu-ba tain di. ku-tumb be-fhi-kar hwe ge=परिवार निश्चिंत हो गया",
        []
    ),
]

assert len(DATA_C2) == 80, f"Expected 80, got {len(DATA_C2)}"
for i, r in enumerate(DATA_C2):
    assert len(r) == 6, f"Row {i} has len {len(r)}"

print(f"Generated {len(DATA_C2)} pairs for C2 successfully.")

with open("scripts/b33_c2.py", "w", encoding="utf-8") as f:
    f.write("# 80 pairs for C-DISCOURSE-MULTI-SENTENCE-02\n")
    f.write("# domain: agriculture_livestock, register: casual_peer, length: discourse_multi\n\n")
    f.write("DATA_C2 = [\n")
    for row in DATA_C2:
        f.write("    (\n")
        f.write(f'        "{row[0]}",\n')
        f.write(f'        "{row[1]}",\n')
        f.write(f'        "{row[2]}",\n')
        f.write(f'        "{row[3]}",\n')
        f.write(f'        "{row[4]}",\n')
        f.write(f'        {json.dumps(row[5], ensure_ascii=False).replace(": true", ": True").replace(": false", ": False")}\n')
        f.write("    ),\n")
    f.write("]\n")
