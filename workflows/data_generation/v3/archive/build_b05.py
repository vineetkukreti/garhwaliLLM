#!/usr/bin/env python3
"""Generator script for V3 Batch B-05:
- C-HABITUAL-PRESENT-02 (87 pairs, short_3_6, government_public, respectful_elder)
- C-HABITUAL-PRESENT-03 (86 pairs, medium_7_14, festivals_religion, formal_written)
Total: 173 pairs.
"""

import json
from pathlib import Path

# ==============================================================================
# CELL 1: C-HABITUAL-PRESENT-02 (87 pairs)
# Short sentences (3-6 words), respectful elder, government/public domain
# Habitual present markers: -दु/-दि/-दा/-दीं + च/छन/छा/छौं
# Zero Hindi copulas / postpositions / markers!
# ==============================================================================

c2_data = [
    # 1-10: Male public figures / elders
    ("प्रधान जी रोज़ दफ़्तर जाते हैं।",
     "परधान जी सदैं दफ्तर जांदा छन।",
     "paradhān jī sadaiṃ daphtar jāndā chhan.",
     "par-dhan ji sa-dain daph-tar jan-da chhan",
     "परधान=प्रधान | जी=जी | सदैं=रोज़ | दफ्तर=दफ़्तर | जांदा=जाते | छन=हैं",
     "aap", []),

    ("पटवारी जी नया नक्शा जाँचते हैं।",
     "पटवारी जी नौ नक्शा परख्दा छन।",
     "paṭavārī jī nau nakshā parakhdā chhan.",
     "pat-va-ri ji nau nak-sha parakh-da chhan",
     "पटवारी=पटवारी | जी=जी | नौ=नया | नक्शा=नक्शा | परख्दा=जाँचते | छन=हैं",
     "aap", []),

    ("कंडवाल जी बैठक में बैठते हैं।",
     "कंडवाल जी बैठक मा बठदा छन।",
     "kaṇḍavāl jī baiṭhak mā baṭhdā chhan.",
     "kand-val ji bai-thak ma bath-da chhan",
     "कंडवाल=कंडवाल | जी=जी | बैठक=बैठक | मा=में | बठदा=बैठते | छन=हैं",
     "aap", [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]),

    ("सुयाल जी समय पर आते हैं।",
     "सुयाल जी बखत पर आंदा छन।",
     "suyāl jī bakhat par āndā chhan.",
     "su-yal ji ba-khat par an-da chhan",
     "सुयाल=सुयाल | जी=जी | बखत=समय | पर=पर | आंदा=आते | छन=हैं",
     "aap", [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]),

    ("तहसीलदार साहब फ़रियाद सुनते हैं।",
     "तहसीलदार साब फरियाद सुणदा छन।",
     "tahasīladār sāb phariyād suṇdā chhan.",
     "tah-sil-dar sab pha-ri-yad sun-da chhan",
     "तहसीलदार=तहसीलदार | साब=साहब | फरियाद=फ़रियाद | सुणदा=सुनते | छन=हैं",
     "aap", []),

    ("हाकिम साहब फ़ैसला सुनाते हैं।",
     "हाकिम साब फैसला सुणौंदा छन।",
     "hākim sāb phaisalā suṇaundā chhan.",
     "ha-kim sab phai-sa-la su-naun-da chhan",
     "हाकिम=हाकिम | साब=साहब | फैसला=फ़ैसला | सुणौंदा=सुनाते | छन=हैं",
     "aap", []),

    ("वकील साहब अर्जी लिखते हैं।",
     "वकील साब दरखास्त लिखदा छन।",
     "vakīl sāb darakhāst likhdā chhan.",
     "va-kil sab dar-khas-t likh-da chhan",
     "वकील=वकील | साब=साहब | दरखास्त=अर्जी | लिखदा=लिखते | छन=हैं",
     "aap", []),

    ("सरपंच जी सभा बुलाते हैं।",
     "सरपंच जी सभा बुलौंदा छन।",
     "sarapañch jī sabhā bulaundā chhan.",
     "sar-panch ji sa-bha bu-laun-da chhan",
     "सरपंच=सरपंच | जी=जी | सभा=सभा | बुलौंदा=बुलाते | छन=हैं",
     "aap", []),

    ("अधिकारी कानून अच्छी तरह समझते हैं।",
     "अधिकारी कानूँ भली-भाँति समझदा छन।",
     "adhikārī kānū~ bhalī-bhā~ti samajhdā chhan.",
     "a-dhi-ka-ri ka-nun bha-li bhan-ti sa-majh-da chhan",
     "अधिकारी=अधिकारी | कानूँ=कानून | भली-भाँति=अच्छी तरह | समझदा=समझते | छन=हैं",
     "aap", []),

    ("बुज़ुर्ग लोग सब नियम जानते हैं।",
     "बुजुर्ग मनखि सब नेमु जांणदा छन।",
     "bujurg manakhi sab nemu jā~ṇdā chhan.",
     "bu-jurg ma-nakhi sab ne-mu jan-da chhan",
     "बुजुर्ग=बुज़ुर्ग | मनखि=लोग | सब=सब | नेमु=नियम | जांणदा=जानते | छन=हैं",
     "aap", []),

    # 11-20: Female public figures / elders (Feminine)
    ("महिला सरपंच नियम बताती हैं।",
     "जनानि सरपंच नेमु बतौंदीं छन।",
     "janāni sarapañch nemu bataundīṃ chhan.",
     "ja-na-ni sar-panch ne-mu ba-taun-din chhan",
     "जनानि=महिला | सरपंच=सरपंच | नेमु=नियम | बतौंदीं=बताती | छन=हैं",
     "aap", []),

    ("महिला पटवारी नक्शा जाँचती हैं।",
     "जनानि पटवारी नक्शा परख्दीं छन।",
     "janāni paṭavārī nakshā parakhdīṃ chhan.",
     "ja-na-ni pat-va-ri nak-sha pa-rakh-din chhan",
     "जनानि=महिला | पटवारी=पटवारी | नक्शा=नक्शा | परख्दीं=जाँचती | छन=हैं",
     "aap", []),

    ("आशा कार्यकर्ती गाँव जाती हैं।",
     "आशा कार्यकर्ती गौं जांदीं छन।",
     "āshā kāryakartī gauṃ jāndīṃ chhan.",
     "a-sha kar-ya-kar-ti gaun jan-din chhan",
     "आशा=आशा | कार्यकर्ती=कार्यकर्ता | गौं=गाँव | जांदीं=जाती | छन=हैं",
     "aap", []),

    ("प्रधानाध्यापिका घंटी बजाती हैं।",
     "मुख्य अधिप्याका घंटी बजौंदीं छन।",
     "mukhya adhipyākā ghaṇṭī bajaundīṃ chhan.",
     "mukh-ya a-dhip-ya-ka ghan-ti ba-jaun-din chhan",
     "मुख्य=प्रधान | अधिप्याका=अध्यापिका | घंटी=घंटी | बजौंदीं=बजाती | छन=हैं",
     "aap", []),

    ("ग्राम विकास अधिकारी दीदी बैठती हैं।",
     "ग्राम विकास अधिकारी दीदी बठदीं छन।",
     "grām vikās adhikārī dīdī baṭhdīṃ chhan.",
     "gram vi-kas a-dhi-ka-ri di-di bath-din chhan",
     "ग्राम=ग्राम | विकास=विकास | अधिकारी=अधिकारी | दीदी=दीदी | बठदीं=बैठती | छन=हैं",
     "aap", []),

    ("महिला लेखपाल कागज़ लिखती हैं।",
     "जनानि लेखपाल कागद लिखदीं छन।",
     "janāni lekhapāl kāgad likhdīṃ chhan.",
     "ja-na-ni lekh-pal ka-gad likh-din chhan",
     "जनानि=महिला | लेखपाल=लेखपाल | कागद=कागज़ | लिखदीं=लिखती | छन=हैं",
     "aap", []),

    ("अध्यापिका बच्चों को पढ़ाती हैं।",
     "गुरुआणि नौन्यालों तैं पढ़ौंदीं छन।",
     "guruāṇi naunyāloṃ taiṃ paṛhaundīṃ chhan.",
     "gu-ru-a-ni naun-ya-lon tain padh-aun-din chhan",
     "गुरुआणि=अध्यापिका | नौन्यालों=बच्चों | तैं=को | पढ़ौंदीं=पढ़ाती | छन=हैं",
     "aap", []),

    ("नर्स दीदी दवा देती हैं।",
     "नर्स दीदी ओखति देंदीं छन।",
     "nars dīdī okhati dendīṃ chhan.",
     "nars di-di okh-ti den-din chhan",
     "नर्स=नर्स | दीदी=दीदी | ओखति=दवा | देंदीं=देती | छन=हैं",
     "aap", []),

    ("महिला डॉक्टर मरीज़ देखती हैं।",
     "जनानि डाक्टर बिमार देख्दीं छन।",
     "janāni ḍākṭar bimār dekhdīṃ chhan.",
     "ja-na-ni dak-tar bi-mar dekh-din chhan",
     "जनानि=महिला | डाक्टर=डॉक्टर | बिमार=मरीज़ | देख्दीं=देखती | छन=हैं",
     "aap", []),

    ("सभासद मौसी सवाल पूछती हैं।",
     "सभासद मौसि सवाल पुछदीं छन।",
     "sabhāsad mausi savāl puchhdīṃ chhan.",
     "sa-bha-sad mau-si sa-val puchh-din chhan",
     "सभासद=सभासद | मौसि=मौसी | सवाल=सवाल | पुछदीं=पूछती | छन=हैं",
     "aap", []),

    # 21-30: Male public figures / elders
    ("डाकिया चिट्ठी लाते हैं।",
     "डाक्यु पाती ल्हौंदा छन।",
     "ḍākyu pātī lhaundā chhan.",
     "dak-yu pa-ti lhaun-da chhan",
     "डाक्यु=डाकिया | पाती=चिट्ठी | ल्हौंदा=लाते | छन=हैं",
     "aap", []),

    ("मास्टर जी गिनती सिखाते हैं।",
     "मास्साब गिणती सखौंदा छन।",
     "māssāb giṇatī sakhaundā chhan.",
     "mas-sab gin-ti sa-khaun-da chhan",
     "मास्साब=मास्टर जी | गिणती=गिनती | सखौंदा=सिखाते | छन=हैं",
     "aap", []),

    ("आप चौपाल में बैठते हैं।",
     "आप चौपाल मा बठदा छा।",
     "āp chaupāl mā baṭhdā chhā.",
     "ap chau-pal ma bath-da chha",
     "आप=आप | चौपाल=चौपाल | मा=में | बठदा=बैठते | छा=हैं",
     "aap", []),

    ("मुखिया जी बात सुनते हैं।",
     "मुखिया जी बात सुणदा छन।",
     "mukhiyā jī bāt suṇdā chhan.",
     "mu-khi-ya ji bat sun-da chhan",
     "मुखिया=मुखिया | जी=जी | बात=बात | सुणदा=सुनते | छन=हैं",
     "aap", []),

    ("सचिवालय में मंत्री मिलते हैं।",
     "सचिवालय मा मंत्री मिलदा छन।",
     "sachivālaya mā maṅtrī mildā chhan.",
     "sa-chi-va-lay ma man-tri mil-da chhan",
     "सचिवालय=सचिवालय | मा=में | मंत्री=मंत्री | मिलदा=मिलते | छन=हैं",
     "aap", []),

    ("दीदा कागज़ संभालते हैं।",
     "दीदा कागद सांच्दा छन।",
     "dīdā kāgad sāñchdā chhan.",
     "di-da ka-gad sanch-da chhan",
     "दीदा=बड़े भाई | कागद=कागज़ | सांच्दा=संभालते | छन=हैं",
     "aap", []),

    ("काका जी कर चुकाते हैं।",
     "काका जी टैक्स तिर्दा छन।",
     "kākā jī ṭaiks tirdā chhan.",
     "ka-ka ji taiks tir-da chhan",
     "काका=चाचा | जी=जी | टैक्स=कर | तिर्दा=चुकाते | छन=हैं",
     "aap", []),

    ("बुबा जी हाल पूछते हैं।",
     "बुबा जी हाल पुछदा छन।",
     "bubā jī hāl puchhdā chhan.",
     "bu-ba ji hal puchh-da chhan",
     "बुबा=पिताजी | जी=जी | हाल=हाल | पुछदा=पूछते | छन=हैं",
     "aap", []),

    ("थानेदार साहब गश्त लगाते हैं।",
     "थानेदार साब पहरा लगौंदा छन।",
     "thānedār sāb paharā lagaundā chhan.",
     "tha-ne-dar sab pah-ra la-gaun-da chhan",
     "थानेदार=थानेदार | साब=साहब | पहरा=गश्त | लगौंदा=लगाते | छन=हैं",
     "aap", []),

    ("चौकीदार रात को जागते हैं।",
     "चौकीदार राति तै जगदा छन।",
     "chaukīdār rāti tai jagdā chhan.",
     "chau-ki-dar ra-ti tai jag-da chhan",
     "चौकीदार=चौकीदार | राति=रात | तै=को | जगदा=जागते | छन=हैं",
     "aap", []),

    # 31-40: Female figures / elders (Feminine)
    ("महिला सचिव हिसाब रखती हैं।",
     "जनानि सचिव हिसाब धरदीं छन।",
     "janāni sachiv hisāb dhardīṃ chhan.",
     "ja-na-ni sa-chiv hi-sab dhar-din chhan",
     "जनानि=महिला | सचिव=सचिव | हिसाब=हिसाब | धरदीं=रखती | छन=हैं",
     "aap", []),

    ("प्रधान जी की चाची बैठती हैं।",
     "परधान जी की काकि बठदीं छन।",
     "paradhān jī kī kāki baṭhdīṃ chhan.",
     "par-dhan ji ki ka-ki bath-din chhan",
     "परधान=प्रधान | जी=जी | की=की | काकि=चाची | बठदीं=बैठती | छन=हैं",
     "aap", []),

    ("जिला पंचायत सदस्या बोलती हैं।",
     "जिला पंचायत सदस्या बोलदीं छन।",
     "jilā pañchāyat sadasyā boladīṃ chhan.",
     "ji-la pan-cha-yat sa-das-ya bol-din chhan",
     "जिला=जिला | पंचायत=पंचायत | सदस्या=सदस्या | बोलदीं=बोलती | छन=हैं",
     "aap", []),

    ("आंगनबाड़ी कार्यकर्ता दलिया बाँटती हैं।",
     "आंगनबाड़ी कार्यकर्ता दलिया बाँटदीं छन।",
     "āṅganabāṛī kāryakartā daliyā bā~ṭdīṃ chhan.",
     "an-gan-ba-di kar-ya-kar-ta da-li-ya bant-din chhan",
     "आंगनबाड़ी=आंगनबाड़ी | कार्यकर्ता=कार्यकर्ता | दलिया=दलिया | बाँटदीं=बाँटती | छन=हैं",
     "aap", []),

    ("महिला दारोगा गश्त करती हैं।",
     "जनानि दरोगा पहरा करदीं छन।",
     "janāni darogā paharā kardīṃ chhan.",
     "ja-na-ni da-ro-ga pah-ra kar-din chhan",
     "जनानि=महिला | दरोगा=दारोगा | पहरा=गश्त | करदीं=करती | छन=हैं",
     "aap", []),

    ("महिला जज फ़ैसला सुनाती हैं।",
     "जनानि जज फैसला सुणौंदीं छन।",
     "janāni jaj phaisalā suṇaundīṃ chhan.",
     "ja-na-ni jaj phai-sa-la su-naun-din chhan",
     "जनानि=महिला | जज=जज | फैसला=फ़ैसला | सुणौंदीं=सुनाती | छन=हैं",
     "aap", []),

    ("तहसीलदार मैडम नोटिस देती हैं।",
     "तहसीलदार मैडम नोटिस देंदीं छन।",
     "tahasīladār maiḍam noṭis dendīṃ chhan.",
     "tah-sil-dar mai-dam no-tis den-din chhan",
     "तहसीलदार=तहसीलदार | मैडम=मैडम | नोटिस=नोटिस | देंदीं=देती | छन=हैं",
     "aap", []),

    ("महिला क्लर्क रसीद बनाती हैं।",
     "जनानि मुंशी रसीद बणौंदीं छन।",
     "janāni muṅshī rasīd baṇaundīṃ chhan.",
     "ja-na-ni mun-shi ra-sid ba-naun-din chhan",
     "जनानि=महिला | मुंशी=क्लर्क | रसीद=रसीद | बणौंदीं=बनाती | छन=हैं",
     "aap", []),

    ("बुज़ुर्ग दादी पेंशन लेती हैं।",
     "बुजुर्ग आजी पेंशन ल्हन्दीं छन।",
     "bujurg ājī peṅshan lhandīṃ chhan.",
     "bu-jurg a-ji pen-shan lhan-din chhan",
     "बुजुर्ग=बुज़ुर्ग | आजी=दादी | पेंशन=पेंशन | ल्हन्दीं=लेती | छन=हैं",
     "aap", []),

    ("काकी जी तहसील जाती हैं।",
     "काकि जी तहसील जांदीं छन।",
     "kāki jī tahasīl jāndīṃ chhan.",
     "ka-ki ji tah-sil jan-din chhan",
     "काकि=चाची | जी=जी | तहसील=तहसील | जांदीं=जाती | छन=हैं",
     "aap", []),

    # 41-50: Elders / public workers (Masc & Fem mix)
    ("बुआ जी चौपाल आती हैं।",
     "फुफू जी चौपाल आंदीं छन।",
     "phuphū jī chaupāl āndīṃ chhan.",
     "phu-phu ji chau-pal an-din chhan",
     "फुफू=बुआ | जी=जी | चौपाल=चौपाल | आंदीं=आती | छन=हैं",
     "aap", []),

    ("बड़ी दीदी बैंक जाती हैं।",
     "बडि दीदी बैंक जांदीं छन।",
     "baḍi dīdī baiṅk jāndīṃ chhan.",
     "ba-di di-di baink jan-din chhan",
     "बडि=बड़ी | दीदी=दीदी | बैंक=बैंक | जांदीं=जाती | छन=हैं",
     "aap", []),

    ("महिला मंत्री भाषण देती हैं।",
     "जनानि मंत्री भासण देंदीं छन।",
     "janāni maṅtrī bhāsaṇ dendīṃ chhan.",
     "ja-na-ni man-tri bha-san den-din chhan",
     "जनानि=महिला | मंत्री=मंत्री | भासण=भाषण | देंदीं=देती | छन=हैं",
     "aap", []),

    ("महिला अधिकारी दफ़्तर आती हैं।",
     "जनानि अधिकारी दफ्तर आंदीं छन।",
     "janāni adhikārī daphtar āndīṃ chhan.",
     "ja-na-ni a-dhi-ka-ri daph-tar an-din chhan",
     "जनानि=महिला | अधिकारी=अधिकारी | दफ्तर=दफ़्तर | आंदीं=आती | छन=हैं",
     "aap", []),

    ("महिला वकील अर्जी पढ़ती हैं।",
     "जनानि वकील दरखास्त पढ़दीं छन।",
     "janāni vakīl darakhāst paṛhdīṃ chhan.",
     "ja-na-ni va-kil dar-khas-t padh-din chhan",
     "जनानि=महिला | वकील=वकील | दरखास्त=अर्जी | पढ़दीं=पढ़ती | छन=हैं",
     "aap", []),

    ("सरपंच आजी सबको बुलाती हैं।",
     "सरपंच आजी सबुकु बुलौंदीं छन।",
     "sarapañch ājī sabuku bulaundīṃ chhan.",
     "sar-panch a-ji sa-bu-ku bu-laun-din chhan",
     "सरपंच=सरपंच | आजी=दादी | सबुकु=सबको | बुलौंदीं=बुलाती | छन=हैं",
     "aap", []),

    ("महिला कानूगो सीमा नापती हैं।",
     "जनानि कानूगो सीमा नाप्दीं छन।",
     "janāni kānūgo sīmā nāpdīṃ chhan.",
     "ja-na-ni ka-nu-go si-ma nap-din chhan",
     "जनानि=महिला | कानूगो=कानूगो | सीमा=सीमा | नाप्दीं=नापती | छन=हैं",
     "aap", []),

    ("दीदी सब नियम जानती हैं।",
     "दीदी कुल नेमु जांणदीं छन।",
     "dīdī kul nemu jā~ṇdīṃ chhan.",
     "di-di kul ne-mu jan-din chhan",
     "दीदी=दीदी | कुल=सब | नेमु=नियम | जांणदीं=जानती | छन=हैं",
     "aap", []),

    ("चाची जी फ़रियाद लाती हैं।",
     "काकि जी फरियाद ल्हौंदीं छन।",
     "kāki jī phariyād lhaundīṃ chhan.",
     "ka-ki ji pha-ri-yad lhaun-din chhan",
     "काकि=चाची | जी=जी | फरियाद=फ़रियाद | ल्हौंदीं=लाती | छन=हैं",
     "aap", []),

    ("महिला इंस्पेक्टर गवाह बुलाती हैं।",
     "जनानि इंस्पेक्टर गवाह बुलौंदीं छन।",
     "janāni iṅspekṭar gavāh bulaundīṃ chhan.",
     "ja-na-ni ins-pek-tar ga-vah bu-laun-din chhan",
     "जनानि=महिला | इंस्पेक्टर=इंस्पेक्टर | गवाह=गवाह | बुलौंदीं=बुलाती | छन=हैं",
     "aap", []),

    # 51-60: Male figures / elders
    ("व्यापारी कर चुकाते हैं।",
     "बौपारी टैक्स तिर्दा छन।",
     "baupārī ṭaiks tirdā chhan.",
     "bau-pa-ri taiks tir-da chhan",
     "बौपारी=व्यापारी | टैक्स=कर | तिर्दा=चुकाते | छन=हैं",
     "aap", []),

    ("बैंक प्रबंधक कर्ज़ देते हैं।",
     "बैंक प्रबंधक करज देंदा छन।",
     "baiṅk prabaṅdhak karaj dendā chhan.",
     "baink pra-ban-dhak ka-raj den-da chhan",
     "बैंक=बैंक | प्रबंधक=प्रबंधक | करज=कर्ज़ | देंदा=देते | छन=हैं",
     "aap", []),

    ("सफाई कर्मी सड़क बुहारते हैं।",
     "सफाई कर्मी सड़क बुहर्दा छन।",
     "saphāī karmī saṛak buhardā chhan.",
     "sa-pha-i kar-mi sa-dak bu-har-da chhan",
     "सफाई=सफाई | कर्मी=कर्मी | सड़क=सड़क | बुहर्दा=बुहारते | छन=हैं",
     "aap", []),

    ("वैद्य जी नाड़ी टटोलते हैं।",
     "बैद्या जी नाड़ी परखदा छन।",
     "baidyā jī nāṛī parakhdā chhan.",
     "baid-ya ji na-di pa-rakh-da chhan",
     "बैद्या=वैद्य | जी=जी | नाड़ी=नाड़ी | परखदा=टटोलते | छन=हैं",
     "aap", []),

    ("अमीन साहब लगान गिनते हैं।",
     "अमीन साब लगान गिनदा छन।",
     "amīn sāb lagān ginadā chhan.",
     "a-min sab la-gan gin-da chhan",
     "अमीन=अमीन | साब=साहब | लगान=लगान | गिनदा=गिनते | छन=हैं",
     "aap", []),

    ("कोतवाल साहब गश्त करते हैं।",
     "कोतवाल साब पहरा करदा छन।",
     "kotavāl sāb paharā kardā chhan.",
     "kot-val sab pah-ra kar-da chhan",
     "कोतवाल=कोतवाल | साब=साहब | पहरा=गश्त | करदा=करते | छन=हैं",
     "aap", []),

    ("पार्षद जी सड़क बनवाते हैं।",
     "पार्षद जी सड़क बणवौंदा छन।",
     "pārṣad jī saṛak baṇavaundā chhan.",
     "par-shad ji sa-dak ban-vaun-da chhan",
     "पार्षद=पार्षद | जी=जी | सड़क=सड़क | बणवौंदा=बनवाते | छन=हैं",
     "aap", []),

    ("ग्राम सेवक बीज बाँटते हैं।",
     "ग्राम सेवक ब्युँ बाँटदा छन।",
     "grām sevak byu~ bā~ṭdā chhan.",
     "gram se-vak byun bant-da chhan",
     "ग्राम=ग्राम | सेवक=सेवक | ब्युँ=बीज | बाँटदा=बाँटते | छन=हैं",
     "aap", []),

    ("डॉक्टर साहब घाव धोते हैं।",
     "डाक्टर साब घाव धुंदा छन।",
     "ḍākṭar sāb ghāv dhundā chhan.",
     "dak-tar sab ghav dhun-da chhan",
     "डाक्टर=डॉक्टर | साब=साहब | घाव=घाव | धुंदा=धोते | छन=हैं",
     "aap", []),

    ("डाकपाल साहब मोहर लगाते हैं।",
     "डाकपाल साब छापो लगौंदा छन।",
     "ḍākapāl sāb chhāpo lagaundā chhan.",
     "dak-pal sab chha-po la-gaun-da chhan",
     "डाकपाल=डाकपाल | साब=साहब | छापो=मोहर | लगौंदा=लगाते | छन=हैं",
     "aap", []),

    # 61-70: Female elders / figures (Feminine)
    ("बड़ी नानी कहानी सुनाती हैं।",
     "बडि ब्वड़ी बाता सुणौंदीं छन।",
     "baḍi bwaṛī bātā suṇaundīṃ chhan.",
     "ba-di bwa-di ba-ta su-naun-din chhan",
     "बडि=बड़ी | ब्वड़ी=नानी | बाता=कहानी | सुणौंदीं=सुनाती | छन=हैं",
     "aap", []),

    ("मौसी जी पानी भरती हैं।",
     "मौसि जी पाणी भर्दीं छन।",
     "mausi jī pāṇī bhardīṃ chhan.",
     "mau-si ji pa-ni bhar-din chhan",
     "मौसि=मौसी | जी=जी | पाणी=पानी | भर्दीं=भरती | छन=हैं",
     "aap", []),

    ("महिला वार्डन कमरा देखती हैं।",
     "जनानि वार्डन कोठरि देख्दीं छन।",
     "janāni vārḍan koṭhari dekhdīṃ chhan.",
     "ja-na-ni var-dan koth-ri dekh-din chhan",
     "जनानि=महिला | वार्डन=वार्डन | कोठरि=कमरा | देख्दीं=देखती | छन=हैं",
     "aap", []),

    ("महिला चौकीदार फाटक खोलती हैं।",
     "जनानि चौकीदार द्वार खूल्हन्दीं छन।",
     "janāni chaukīdār dvār khūlhandīṃ chhan.",
     "ja-na-ni chau-ki-dar dvar khul-han-din chhan",
     "जनानि=महिला | चौकीदार=चौकीदार | द्वार=फाटक | खूल्हन्दीं=खोलती | छन=हैं",
     "aap", []),

    ("महिला सिपाही पहरा देती हैं।",
     "जनानि सिपाही पहरा देंदीं छन।",
     "janāni sipāhī paharā dendīṃ chhan.",
     "ja-na-ni si-pa-hi pah-ra den-din chhan",
     "जनानि=महिला | सिपाही=सिपाही | पहरा=पहरा | देंदीं=देती | छन=हैं",
     "aap", []),

    ("अध्यापिका दीदी गीत गाती हैं।",
     "अध्यापिका दीदी मंगल गान्दीं छन।",
     "adhyāpikā dīdī maṅgal gāndīṃ chhan.",
     "adh-ya-pi-ka di-di man-gal gan-din chhan",
     "अध्यापिका=अध्यापिका | दीदी=दीदी | मंगल=गीत | गान्दीं=गाती | छन=हैं",
     "aap", []),

    ("महिला डाकपाल पार्सल तोलती हैं।",
     "जनानि डाकपाल पार्सल तुल्दीं छन।",
     "janāni ḍākapāl pārsal tuldīṃ chhan.",
     "ja-na-ni dak-pal par-sal tul-din chhan",
     "जनानि=महिला | डाकपाल=डाकपाल | पार्सल=पार्सल | तुल्दीं=तोलती | छन=हैं",
     "aap", []),

    ("बुजुर्ग महिला दवा खाती हैं।",
     "बुजुर्ग जनानि ओखति खन्दीं छन।",
     "bujurg janāni okhati khandīṃ chhan.",
     "bu-jurg ja-na-ni okh-ti khan-din chhan",
     "बुजुर्ग=बुजुर्ग | जनानि=महिला | ओखति=दवा | खन्दीं=खाती | छन=हैं",
     "aap", []),

    ("महिला वैज्ञानिक परीक्षण करती हैं।",
     "जनानि वैज्ञानिक जाँच करदीं छन।",
     "janāni vaijñānik jā~ch kardīṃ chhan.",
     "ja-na-ni vaij-nya-nik janch kar-din chhan",
     "जनानि=महिला | वैज्ञानिक=वैज्ञानिक | जाँच=परीक्षण | करदीं=करती | छन=हैं",
     "aap", []),

    ("महिला फ़ार्मासिस्ट गोलियाँ देती हैं।",
     "जनानि फार्मासिस्ट गोलि देंदीं छन।",
     "janāni phārmāsīsṭ goli dendīṃ chhan.",
     "ja-na-ni phar-ma-sis-t go-li den-din chhan",
     "जनानि=महिला | फार्मासिस्ट=फ़ार्मासिस्ट | गोलि=गोलियाँ | देंदीं=देती | छन=हैं",
     "aap", []),

    # 71-80: Male / Neutral figures
    ("कंडवाल जी प्रमाण-पत्र देते हैं।",
     "कंडवाल जी परमान-पत्तर देंदा छन।",
     "kaṇḍavāl jī paramān-pattar dendā chhan.",
     "kand-val ji par-man pat-tar den-da chhan",
     "कंडवाल=कंडवाल | जी=जी | परमान-पत्तर=प्रमाण-पत्र | देंदा=देते | छन=हैं",
     "aap", [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]),

    ("सुयाल जी रसीद काटते हैं।",
     "सुयाल जी रसीद कटौंदा छन।",
     "suyāl jī rasīd kaṭaundā chhan.",
     "su-yal ji ra-sid ka-taun-da chhan",
     "सुयाल=सुयाल | जी=जी | रसीद=रसीद | कटौंदा=काटते | छन=हैं",
     "aap", [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]),

    ("दीदा पंचायत घर जाते हैं।",
     "दीदा पंचायत घौर जांदा छन।",
     "dīdā pañchāyat ghaur jāndā chhan.",
     "di-da pan-cha-yat ghaur jan-da chhan",
     "दीदा=बड़े भाई | पंचायत=पंचायत | घौर=घर | जांदा=जाते | छन=हैं",
     "aap", []),

    ("मास्टर जी सवाल पूछते हैं।",
     "मास्साब सवाल पुछदा छन।",
     "māssāb savāl puchhdā chhan.",
     "mas-sab sa-val puchh-da chhan",
     "मास्साब=मास्टर जी | सवाल=सवाल | पुछदा=पूछते | छन=हैं",
     "aap", []),

    ("बुबा जी चिट्ठी पढ़ते हैं।",
     "बुबा जी पाती पढ़दा छन।",
     "bubā jī pātī paṛhdā chhan.",
     "bu-ba ji pa-ti padh-da chhan",
     "बुबा=पिताजी | जी=जी | पाती=चिट्ठी | पढ़दा=पढ़ते | छन=हैं",
     "aap", []),

    ("अमीन साहब ज़मीन नापते हैं।",
     "अमीन साब जमीन नाप्दा छन।",
     "amīn sāb jamīn nāpdā chhan.",
     "a-min sab ja-min nap-da chhan",
     "अमीन=अमीन | साब=साहब | जमीन=ज़मीन | नाप्दा=नापते | छन=हैं",
     "aap", []),

    ("नायब तहसीलदार कागज़ देखते हैं।",
     "नायब तहसीलदार कागद देख्दा छन।",
     "nāyab tahasīladār kāgad dekhdā chhan.",
     "na-yab tah-sil-dar ka-gad dekh-da chhan",
     "नायब=नायब | तहसीलदार=तहसीलदार | कागद=कागज़ | देख्दा=देखते | छन=हैं",
     "aap", []),

    ("थानेदार साहब गवाह बुलाते हैं।",
     "थानेदार साब गवाह बुलौंदा छन।",
     "thānedār sāb gavāh bulaundā chhan.",
     "tha-ne-dar sab ga-vah bu-laun-da chhan",
     "थानेदार=थानेदार | साब=साहब | गवाह=गवाह | बुलौंदा=बुलाते | छन=हैं",
     "aap", []),

    ("प्रधान जी सड़क बनवाते हैं।",
     "परधान जी सड़क बणवौंदा छन।",
     "paradhān jī saṛak baṇavaundā chhan.",
     "par-dhan ji sa-dak ban-vaun-da chhan",
     "परधान=प्रधान | जी=जी | सड़क=सड़क | बणवौंदा=बनवाते | छन=हैं",
     "aap", []),

    ("पटवारी जी सीमा तय करते हैं।",
     "पटवारी जी हद बाँधदा छन।",
     "paṭavārī jī had bā~dhdā chhan.",
     "pat-va-ri ji had bandh-da chhan",
     "पटवारी=पटवारी | जी=जी | हद=सीमा | बाँधदा=तय करते | छन=हैं",
     "aap", []),

    # 81-87: Female & Male mix to reach 87
    ("महिला वकील बहस करती हैं।",
     "जनानि वकील बहस करदीं छन।",
     "janāni vakīl bahas kardīṃ chhan.",
     "ja-na-ni va-kil ba-has kar-din chhan",
     "जनानि=महिला | वकील=वकील | बहस=बहस | करदीं=करती | छन=हैं",
     "aap", []),

    ("अध्यापिका जी कॉपियाँ जाँचती हैं।",
     "गुरुआणि जी कापी परख्दीं छन।",
     "guruāṇi jī kāpī parakhdīṃ chhan.",
     "gu-ru-a-ni ji ka-pi pa-rakh-din chhan",
     "गुरुआणि=अध्यापिका | जी=जी | कापी=कॉपी | परख्दीं=जाँचती | छन=हैं",
     "aap", []),

    ("दादी जी रामायण सुनती हैं।",
     "आजी जी रामायण सुणदीं छन।",
     "ājī jī rāmāyaṇ suṇdīṃ chhan.",
     "a-ji ji ra-ma-yan sun-din chhan",
     "आजी=दादी | जी=जी | रामायण=रामायण | सुणदीं=सुनती | छन=हैं",
     "aap", []),

    ("महिला अधिकारी राशन जाँचती हैं।",
     "जनानि अधिकारी रसद परख्दीं छन।",
     "janāni adhikārī rasad parakhdīṃ chhan.",
     "ja-na-ni a-dhi-ka-ri ra-sad pa-rakh-din chhan",
     "जनानि=महिला | अधिकारी=अधिकारी | रसद=राशन | परख्दीं=जाँचती | छन=हैं",
     "aap", []),

    ("काकी जी दफ़्तर आती हैं।",
     "काकि जी दफ्तर आंदीं छन।",
     "kāki jī daphtar āndīṃ chhan.",
     "ka-ki ji daph-tar an-din chhan",
     "काकि=चाची | जी=जी | दफ्तर=दफ़्तर | आंदीं=आती | छन=हैं",
     "aap", []),

    ("वार्डन मैडम हाजिरी लेती हैं।",
     "वार्डन मैडम हाजिरी ल्हन्दीं छन।",
     "vārḍan maiḍam hājirī lhandīṃ chhan.",
     "var-dan mai-dam ha-ji-ri lhan-din chhan",
     "वार्डन=वार्डन | मैडम=मैडम | हाजिरी=हाजिरी | ल्हन्दीं=लेती | छन=हैं",
     "aap", []),

    ("अधिकारी साहब फ़ाइल भेजते हैं।",
     "अधिकारी साब मिसिल भेंज्दा छन।",
     "adhikārī sāb misil bheñjdā chhan.",
     "a-dhi-ka-ri sab mi-sil bhenj-da chhan",
     "अधिकारी=अधिकारी | साब=साहब | मिसिल=फ़ाइल | भेंज्दा=भेजते | छन=हैं",
     "aap", [])
]

# ==============================================================================
# CELL 2: C-HABITUAL-PRESENT-03 (86 pairs)
# Medium sentences (7-14 words), formal written, festivals/religion domain
# Required vocabulary to include:
# - घ्यू संक्रांति, छोलिया, जागर, ढोल-दमौं, दयुराण, धियांण, नातींण, संधिण,
#   जाणन, पूछण, बुलाण, मिलण, लाण, समझण
# Required entities:
# - बद्रीनाथ, यमुनोत्री, कंडवाल, सुयाल
# ==============================================================================

c3_data = [
    # 1: घ्यू संक्रांति
    ("गाँव के सभी लोग घ्यू संक्रांति पर घरों में घी खाते हैं।",
     "गौं का कुल मनखि घ्यू संक्रांति पर घौरों मा घ्यू खन्दा छन।",
     "gauṃ kā kul manakhi ghyū saṅkrānti par ghauroṃ mā ghyū khandā chhan.",
     "gaun ka kul ma-nakhi ghyu san-kran-ti par ghaun-ron ma ghyu khan-da chhan",
     "गौं=गाँव | का=के | कुल=सभी | मनखि=लोग | घ्यू संक्रांति=घ्यू संक्रांति | पर=पर | घौरों=घरों | मा=में | घ्यू=घी | खन्दा=खाते | छन=हैं",
     "none", []),

    # 2: छोलिया
    ("पर्वतीय मेले में कुशल नर्तक पारंपरिक छोलिया नृत्य करते हैं।",
     "पहाड़ी कौथिग मा सिपहिया नचौंया परम्परागत छोलिया नाच करदा छन।",
     "pahāṛī kauthig mā sipahiyā nachau~yā paramparāgat chholiyā nāch kardā chhan.",
     "pa-ha-di kau-thig ma si-pah-ya na-chaun-ya pa-ram-pa-ra-gat chho-li-ya nach kar-da chhan",
     "पहाड़ी=पर्वतीय | कौथिग=मेले | मा=में | सिपहिया=कुशल | नचौंया=नर्तक | परम्परागत=पारंपरिक | छोलिया=छोलिया | नाच=नृत्य | करदा=करते | छन=हैं",
     "none", []),

    # 3: जागर
    ("गाँव के बुज़ुर्ग रात को कुलदेवता का पवित्र जागर लगाते हैं।",
     "गौं का सयाणा मनखि राति तै कुलदेवता कु पवित्र जागर लगौंदा छन।",
     "gauṃ kā sayāṇā manakhi rāti tai kuladevatā ku pavitra jāgar lagaundā chhan.",
     "gaun ka sa-ya-na ma-nakhi ra-ti tai kul-dev-ta ku pa-vit-ra ja-gar la-gaun-da chhan",
     "गौं=गाँव | का=के | सयाणा=बुज़ुर्ग | मनखि=लोग | राति=रात | तै=को | कुलदेवता=कुलदेवता | कु=का | पवित्र=पवित्र | जागर=जागर | लगौंदा=लगाते | छन=हैं",
     "none", []),

    # 4: ढोल-दमौं
    ("पंडित जी ढोल-दमौं की मंगल ध्वनि के साथ पूजा करते हैं।",
     "पंडित जी ढोल-दमौं की मंगल आवाज दगड़ पूजा करदा छन।",
     "paṇḍit jī ḍhol-damau~ kī maṅgal āvāj dagaṛ pūjā kardā chhan.",
     "pan-dit ji dhol da-maun ki man-gal a-vaj da-gar pu-ja kar-da chhan",
     "पंडित=पंडित | जी=जी | ढोल-दमौं=ढोल-दमौं | की=की | मंगल=मंगल | आवाज=ध्वनि | दगड़=साथ | पूजा=पूजा | करदा=करते | छन=हैं",
     "aap", []),

    # 5: दयुराण (देवरानी)
    ("दयुराण बड़े त्योहार पर रसोई में स्वादिष्ट मीठा भोजन बनाती है।",
     "दयुराण बडा त्यार पर रन्ध्याळ मा स्वादु गुळि खाण बणौंदि च।",
     "dayurāṇ baḍā tyār par randhyāḷ mā svādu guḷi khāṇ baṇaundi ch.",
     "da-yu-ran ba-da tyar par ran-dhyal ma sva-du gu-li khan ba-naun-di ch",
     "दयुराण=देवरानी | बडा=बड़े | त्यार=त्योहार | पर=पर | रन्ध्याळ=रसोई | मा=में | स्वादु=स्वादिष्ट | गुळि=मीठा | खाण=भोजन | बणौंदि=बनाती | च=है",
     "none", []),

    # 6: धियांण (नवविवाहिता बेटी)
    ("धियांण हर साल दीपावली पर मायके का आशीर्वाद लेने आती है।",
     "धियांण हर साल बग्वाल पर मैत कु आसीस ल्येणा आंदि च।",
     "dhiyā~ṇ har sāl bagvāl par mait ku āsīs lyeṇā āndi ch.",
     "dhi-yan har sal bag-val par mait ku a-sis lye-na an-di ch",
     "धियांण=नवविवाहिता बेटी | हर=हर | साल=साल | बग्वाल=दीपावली | पर=पर | मैत=मायके | कु=का | आसीस=आशीर्वाद | ल्येणा=लेने | आंदि=आती | च=है",
     "none", []),

    # 7: नातींण (नातिन)
    ("नातींण हर सुबह दादी के साथ मंदिर में दिया जलाती है।",
     "नातींण हर सबेर ब्वड़ी दगड़ मंदिर मा दीयो बळौंदि च।",
     "nātī~ṇ har saber bwaṛī dagaṛ maṅdir mā dīyo baḷaundi ch.",
     "na-tin har sa-ber bwa-di da-gar man-dir ma di-yo ba-laun-di ch",
     "नातींण=नातिन | हर=हर | सबेर=सुबह | ब्वड़ी=दादी | दगड़=साथ | मंदिर=मंदिर | मा=में | दीयो=दिया | बळौंदि=जलाती | च=है",
     "none", []),

    # 8: संधिण (समधिन)
    ("संधिण उत्सव के समय नए वस्त्र और भेंट उपहार लाती है।",
     "संधिण उत्सव का बखत नौ ल्योड़ा अर भेंट ल्हौंदि च।",
     "saṅdhiṇ utsav kā bakhat nau lyoṛā ar bheṇṭ lhaundi ch.",
     "san-dhin ut-sav ka ba-khat nau lyo-da ar bhent lhaun-di ch",
     "संधिण=समधिन | उत्सव=उत्सव | का=के | बखत=समय | नौ=नए | ल्योड़ा=वस्त्र | अर=और | भेंट=उपहार | ल्हौंदि=लाती | च=है",
     "none", []),

    # 9: बद्रीनाथ
    ("श्रद्धालु वैशाख मास में बद्रीनाथ धाम के पवित्र दर्शन करते हैं।",
     "भगत बैसाख मैणा मा बद्रीनाथ धाम का पवित्र दर्शन करदा छन।",
     "bhagat baisākh maiṇā mā badrīnāth dhām kā pavitra darshan kardā chhan.",
     "bha-gat bai-sakh mai-na ma bad-ri-nath dham ka pa-vit-ra dar-shan kar-da chhan",
     "भगत=श्रद्धालु | बैसाख=वैशाख | मैणा=मास | मा=में | बद्रीनाथ=बद्रीनाथ | धाम=धाम | का=के | पवित्र=पवित्र | दर्शन=दर्शन | करदा=करते | छन=हैं",
     "none", [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]),

    # 10: यमुनोत्री
    ("तीर्थयात्री हर साल ग्रीष्म ऋतु में यमुनोत्री धाम जाते हैं।",
     "जातरू हर साल रूडि मा यमुनोत्री धाम जांदा छन।",
     "jātarū har sāl rūḍi mā yamunotrī dhām jāndā chhan.",
     "ja-ta-ru har sal ru-di ma ya-mu-no-tri dham jan-da chhan",
     "जातरू=तीर्थयात्री | हर=हर | साल=साल | रूडि=ग्रीष्म ऋतु | मा=में | यमुनोत्री=यमुनोत्री | धाम=धाम | जांदा=जाते | छन=हैं",
     "none", [{"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}]),

    # 11: कंडवाल
    ("कंडवाल परिवार के लोग हर नवरात्र देवी की पूजा करते हैं।",
     "कंडवाल कुटुंब का मनखि हर नौराता देवी की पूजा करदा छन।",
     "kaṇḍavāl kuṭuṅb kā manakhi har naurātā devī kī pūjā kardā chhan.",
     "kand-val ku-tumb ka ma-nakhi har nau-ra-ta de-vi ki pu-ja kar-da chhan",
     "कंडवाल=कंडवाल | कुटुंब=परिवार | का=के | मनखि=लोग | हर=हर | नौराता=नवरात्र | देवी=देवी | की=की | पूजा=पूजा | करदा=करते | छन=हैं",
     "none", [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]),

    # 12: सुयाल
    ("सुयाल जी मंदिर के प्रांगण में धर्म ग्रन्थ पढ़ते हैं।",
     "सुयाल जी मंदिर का डांडा मा धरम पोथी पढ़दा छन।",
     "suyāl jī maṅdir kā ḍā~ḍā mā dharam pothī paṛhdā chhan.",
     "su-yal ji man-dir ka dan-da ma dha-ram po-thi padh-da chhan",
     "सुयाल=सुयाल | जी=जी | मंदिर=मंदिर | का=के | डांडा=प्रांगण | मा=में | धरम=धर्म | पोथी=ग्रन्थ | पढ़दा=पढ़ते | छन=हैं",
     "aap", [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]),

    # 13: जाणन (know)
    ("पुराने पुजारी मंदिर की सभी प्राचीन रीतियाँ जानते हैं।",
     "पुराणा पुजारी मंदिर की कुल पुराणि रीती जांणदा छन।",
     "purāṇā pujārī maṅdir kī kul purāṇi rītī jā~ṇdā chhan.",
     "pu-ra-na pu-ja-ri man-dir ki kul pu-ra-ni ri-ti jan-da chhan",
     "पुराणा=पुराने | पुजारी=पुजारी | मंदिर=मंदिर | की=की | कुल=सभी | पुराणि=प्राचीन | रीती=रीतियाँ | जांणदा=जानते | छन=हैं",
     "none", []),

    # 14: पूछण (ask)
    ("भक्त जन पंडित जी से व्रत का शुभ समय पूछते हैं।",
     "भगत जन पंडित जी से बरत कु सुभ बखत पुछदा छन।",
     "bhagat jan paṇḍit jī se barat ku subh bakhat puchhdā chhan.",
     "bha-gat jan pan-dit ji se ba-rat ku subh ba-khat puchh-da chhan",
     "भगत=भक्त | जन=जन | पंडित=पंडित | जी=जी | से=से | बरत=व्रत | कु=का | सुभ=शुभ | बखत=समय | पुछदा=पूछते | छन=हैं",
     "none", []),

    # 15: बुलाण (call/invite)
    ("गाँव के पंच बड़े यज्ञ के लिए विद्वान पुरोहित बुलाते हैं।",
     "गौं का पंच बडा जग खातिर ग्यानी पुरोहित बुलौंदा छन।",
     "gauṃ kā pañch baḍā jag khātir gyānī purohit bulaundā chhan.",
     "gaun ka panch ba-da jag kha-tir gya-ni pu-ro-hit bu-laun-da chhan",
     "गौं=गाँव | का=के | पंच=पंच | बडा=बड़े | जग=यज्ञ | खातिर=के लिए | ग्यानी=विद्वान | पुरोहित=पुरोहित | बुलौंदा=बुलाते | छन=हैं",
     "none", []),

    # 16: मिलण (meet)
    ("मेले के अवसर पर सभी रिश्तेदार आपस में मिलते हैं।",
     "कौथिग का मौक़ा पर कुल सगा-सम्बन्धी आपस मा मिलदा छन।",
     "kauthig kā mauqā par kul sagā-sambandhī āpas mā mildā chhan.",
     "kau-thig ka mau-ka par kul sa-ga sam-ban-dhi a-pas ma mil-da chhan",
     "कौथिग=मेले | का=के | मौक़ा=अवसर | पर=पर | कुल=सभी | सगा-सम्बन्धी=रिश्तेदार | आपस=आपस | मा=में | मिलदा=मिलते | छन=हैं",
     "none", []),

    # 17: लाण (bring)
    ("गाँव की महिलाएं जंगल से पूजा के ताजे फूल लाती हैं।",
     "गौं की जनानियां बण बटि पूजा खातिर सुघरा फूल ल्हौंदीं छन।",
     "gauṃ kī janāniyā~ baṇ baṭi pūjā khātir sugharā phūl lhaundīṃ chhan.",
     "gaun ki ja-na-ni-yan ban ba-ti pu-ja kha-tir sugh-ra phul lhaun-din chhan",
     "गौं=गाँव | की=की | जनानियां=महिलाएं | बण=जंगल | बटि=से | पूजा=पूजा | खातिर=के लिए | सुघरा=ताजे | फूल=फूल | ल्हौंदीं=लाती | छन=हैं",
     "none", []),

    # 18: समझण (understand)
    ("युवा पीढ़ी के लोग धार्मिक अनुष्ठानों का गूढ़ अर्थ समझते हैं।",
     "नया मनखि धार्मिक काज कु गहिरो मतलब समझदा छन।",
     "nayā manakhi dhārmik kāj ku gahiro matalab samajhdā chhan.",
     "na-ya ma-nakhi dhar-mik kaj ku ga-hi-ro mat-lab sa-majh-da chhan",
     "नया=युवा | मनखि=लोग | धार्मिक=धार्मिक | काज=अनुष्ठानों | कु=का | गहिरो=गूढ़ | मतलब=अर्थ | समझदा=समझते | छन=हैं",
     "none", []),

    # 19-35: Festivals, rituals, pilgrimage practices (Varying subjects & genders)
    ("पहाड़ी महिलाएँ हरेला पर्व पर घर में ताज़ा जौ बोती हैं।",
     "पहाड़ी जनानियां हरेला त्यार पर घौर मा सुघरी जौ बोन्दीं छन।",
     "pahāṛī janāniyā~ harelā tyār par ghaur mā sugharī jau bondīṃ chhan.",
     "pa-ha-di ja-na-ni-yan ha-re-la tyar par ghaur ma sugh-ri jau bon-din chhan",
     "पहाड़ी=पहाड़ी | जनानियां=महिलाएँ | हरेला=हरेला | त्यार=पर्व | पर=पर | घौर=घर | मा=में | सुघरी=ताज़ा | जौ=जौ | बोन्दीं=बोती | छन=हैं",
     "none", []),

    ("गाँव के छोटे बच्चे फूलदेई पर घर-घर जाकर फूल डालते हैं।",
     "गौं का नान-तिन फूलदेई पर घौर-घौर जैकि फूल ढलदा छन।",
     "gauṃ kā nān-tin phūladeī par ghaur-ghaur jaiki phūl ḍhaldā chhan.",
     "gaun ka nan-tin phul-de-i par ghaur ghaur jai-ki phul dhal-da chhan",
     "गौं=गाँव | का=के | नान-तिन=छोटे बच्चे | फूलदेई=फूलदेई | पर=पर | घौर-घौर=घर-घर | जैकि=जाकर | फूल=फूल | ढलदा=डालते | छन=हैं",
     "none", []),

    ("श्रद्धालु महिलाएँ कार्तिक मास में पवित्र अलकनंदा नदी में नहाती हैं।",
     "भक्त जनानियां कातिक मैणा मा पवित्र अळखनंदा गाड़ मा न्हौंदीं छन।",
     "bhakt janāniyā~ kātik maiṇā mā pavitra aḷakhanandā gāṛ mā nhaundīṃ chhan.",
     "bhakt ja-na-ni-yan ka-tik mai-na ma pa-vit-ra a-lakh-nan-da gad ma nhaun-din chhan",
     "भक्त=श्रद्धालु | जनानियां=महिलाएँ | कातिक=कार्तिक | मैणा=मास | मा=में | पवित्र=पवित्र | अळखनंदा=अलकनंदा | गाड़=नदी | मा=में | न्हौंदीं=नहाती | छन=हैं",
     "none", []),

    ("गाँव के लोग दीपावली की रात गाय की पूजा करते हैं।",
     "गौं का मनखि बग्वाल की राति गौ की पूजा करदा छन।",
     "gauṃ kā manakhi bagvāl kī rāti gau kī pūjā kardā chhan.",
     "gaun ka ma-nakhi bag-val ki ra-ti gau ki pu-ja kar-da chhan",
     "गौं=गाँव | का=के | मनखि=लोग | बग्वाल=दीपावली | की=की | राति=रात | गौ=गाय | की=की | पूजा=पूजा | करदा=करते | छन=हैं",
     "none", []),

    ("ग्रामवासी मकर संक्रांति पर खिचड़ी और तिल के लड्डू बनाते हैं।",
     "गौं का बासि उत्तरायणी पर खिचड़ि अर तीळ का लाडू बणौंदा छन।",
     "gauṃ kā bāsi uttarāyaṇī par khichaṛi ar tīḷ kā lāḍū baṇaundā chhan.",
     "gaun ka ba-si ut-ta-ra-ya-ni par khi-chad-di ar til ka la-du ba-naun-da chhan",
     "गौं=गाँव | का=के | बासि=ग्रामवासी | उत्तरायणी=मकर संक्रांति | पर=पर | खिचड़ि=खिचड़ी | अर=और | तीळ=तिल | का=के | लाडू=लड्डू | बणौंदा=बनाते | छन=हैं",
     "none", []),

    ("मंदिर के पुजारी संध्या आरती के समय शंख और घंटी बजाते हैं।",
     "मंदिर का पुजारी संझा आरती का बखत संख अर घंटी बजौंदा छन।",
     "maṅdir kā pujārī sañjhā āratī kā bakhat saṅkh ar ghaṇṭī bajaundā chhan.",
     "man-dir ka pu-ja-ri san-jha a-ra-ti ka ba-khat sankh ar ghan-ti ba-jaun-da chhan",
     "मंदिर=मंदिर | का=के | पुजारी=पुजारी | संझा=संध्या | आरती=आरती | का=के | बखत=समय | संख=शंख | अर=और | घंटी=घंटी | बजौंदा=बजाते | छन=हैं",
     "none", []),

    ("तीर्थयात्री केदारनाथ की कठिन यात्रा पूरी निष्ठा से करते हैं।",
     "जातरू केदारनाथ की औखि जात्रा पूरि सरधा से करदा छन।",
     "jātarū kedāranāth kī aukhi jātrā pūri saradhā se kardā chhan.",
     "ja-ta-ru ke-dar-nath ki au-khi jat-ra pu-ri sar-dha se kar-da chhan",
     "जातरू=तीर्थयात्री | केदारनाथ=केदारनाथ | की=की | औखि=कठिन | जात्रा=यात्रा | पूरि=पूरी | सरधा=निष्ठा | से=से | करदा=करते | छन=हैं",
     "none", []),

    ("पहाड़ी कन्याएँ नवरात्र में नौ देवियों के सुंदर गीत गाती हैं।",
     "पहाड़ी नौन्याल नौराता मा नौ देबियों का सुघरा मंगल गान्दीं छन।",
     "pahāṛī naunyāl naurātā mā nau debiyoṃ kā sugharā maṅgal gāndīṃ chhan.",
     "pa-ha-di naun-yal nau-ra-ta ma nau de-bi-yon ka sugh-ra man-gal gan-din chhan",
     "पहाड़ी=पहाड़ी | नौन्याल=कन्याएँ | नौराता=नवरात्र | मा=में | नौ=नौ | देबियों=देवियों | का=के | सुघरा=सुंदर | मंगल=गीत | गान्दीं=गाती | छन=हैं",
     "none", []),

    ("वृद्ध माता जी रोज़ सुबह तुलसी के पौधे पर जल चढ़ाती हैं।",
     "ब्वड़ी माता जी हर सबेर तुलसी का रूख पर पाणी चढौंदीं छन।",
     "bwaṛī mātā jī har saber tulasī kā rūkh par pāṇī chaṛhaundīṃ chhan.",
     "bwa-di ma-ta ji har sa-ber tul-si ka rukh par pa-ni chadh-aun-din chhan",
     "ब्वड़ी=वृद्ध | माता=माता | जी=जी | हर=हर | सबेर=सुबह | तुलसी=तुलसी | का=के | रूख=पौधे | पर=पर | पाणी=जल | चढौंदीं=चढ़ाती | छन=हैं",
     "aap", []),

    ("गाँव की बालिकाएं वैशाखी के दिन नए आभूषण पहनती हैं।",
     "गौं की नौनियां बिखौती का दिन नौ गहणा पैन्दीं छन।",
     "gauṃ kī nauniyā~ bikhautī kā din nau gahaṇā paindīṃ chhan.",
     "gaun ki nau-ni-yan bi-khau-ti ka din nau gah-na pain-din chhan",
     "गौं=गाँव | की=की | नौनियां=बालिकाएं | बिखौती=वैशाखी | का=के | दिन=दिन | नौ=नए | गहणा=आभूषण | पैन्दीं=पहनती | छन=हैं",
     "none", []),

    ("भक्त लोग गंगा जी के तट पर पितरों का तर्पण करते हैं।",
     "भगत मनखि गंगा जी का काँठा पर पितरों कु सरार्द करदा छन।",
     "bhagat manakhi gaṅgā jī kā kā~ṭhā par pitaroṃ ku sarārd kardā chhan.",
     "bha-gat ma-nakhi gan-ga ji ka kan-tha par pit-ron ku sa-rard kar-da chhan",
     "भगत=भक्त | मनखि=लोग | गंगा=गंगा | जी=जी | का=के | काँठा=तट | पर=पर | पितरों=पितरों | कु=का | सरार्द=तर्पण | करदा=करते | छन=हैं",
     "none", []),

    ("पंडित जी विवाह संस्कार में प्राचीन वैदिक मंत्र पढ़ते हैं।",
     "पंडित जी ब्यो काज मा पुराणा वैदिक मन्तर पढ़दा छन।",
     "paṇḍit jī byo kāj mā purāṇā vaidik mantar paṛhdā chhan.",
     "pan-dit ji byo kaj ma pu-ra-na vai-dik man-tar padh-da chhan",
     "पंडित=पंडित | जी=जी | ब्यो=विवाह | काज=संस्कार | मा=में | पुराणा=प्राचीन | वैदिक=वैदिक | मन्तर=मंत्र | पढ़दा=पढ़ते | छन=हैं",
     "aap", []),

    ("गाँव की महिलाएं सावन मास में देवी के भजन गाती हैं।",
     "गौं की जनानियां सौंण मैणा मा देवी का भजन गान्दीं छन।",
     "gauṃ kī janāniyā~ sau~ṇ maiṇā mā devī kā bhajan gāndīṃ chhan.",
     "gaun ki ja-na-ni-yan saun mai-na ma de-vi ka bha-jan gan-din chhan",
     "गौं=गाँव | की=की | जनानियां=महिलाएं | सौंण=सावन | मैणा=मास | मा=में | देवी=देवी | का=के | भजन=भजन | गान्दीं=गाती | छन=हैं",
     "none", []),

    ("नंदा देवी के उपासक हर वर्ष राजजात की तैयारी करते हैं।",
     "नंदा देवी का भगत हर साल राजजात की त्यारी करदा छन।",
     "nandā devī kā bhagat har sāl rājajāt kī tyārī kardā chhan.",
     "nan-da de-vi ka bha-gat har sal raj-jat ki tya-ri kar-da chhan",
     "नंदा=नंदा | देवी=देवी | का=के | भगत=उपासक | हर=हर | साल=वर्ष | राजजात=राजजात | की=की | त्यारी=तैयारी | करदा=करते | छन=हैं",
     "none", []),

    ("पहाड़ी बुजुर्ग लोग भाद्रपद मास में देवताओं की स्तुति करते हैं।",
     "पहाड़ी सयाणा मनखि भादों मैणा मा देवताओं की अस्तुति करदा छन।",
     "pahāṛī sayāṇā manakhi bhādoṃ maiṇā mā devatāoṃ kī astuti kardā chhan.",
     "pa-ha-di sa-ya-na ma-nakhi bha-don mai-na ma dev-ta-on ki as-tu-ti kar-da chhan",
     "पहाड़ी=पहाड़ी | सयाणा=बुजुर्ग | मनखि=लोग | भादों=भाद्रपद | मैणा=मास | मा=में | देवताओं=देवताओं | की=की | अस्तुति=स्तुति | करदा=करते | छन=हैं",
     "none", []),

    ("मंदिर के सेवक रोज़ प्रात:काल देवता को ताज़ा भोग लगाते हैं।",
     "मंदिर का सेवक सदैं सबेर तै देवता तैं सुघरो भोग लगौंदा छन।",
     "maṅdir kā sevak sadaiṃ saber tai devatā taiṃ sugharo bhog lagaundā chhan.",
     "man-dir ka se-vak sa-dain sa-ber tai dev-ta tain sugh-ro bhog la-gaun-da chhan",
     "मंदिर=मंदिर | का=के | सेवक=सेवक | सदैं=रोज़ | सबेर=प्रात:काल | तै=को | देवता=देवता | तैं=को | सुघरो=ताज़ा | भोग=भोग | लगौंदा=लगाते | छन=हैं",
     "none", []),

    ("गाँव की बालिकाएं सावन की फुहार में सुंदर झूला झूलती हैं।",
     "गौं की नौनियां सौंण की रिमझिम मा सुघरो हिंडोळो ह्वुल्दियां छन।",
     "gauṃ kī nauniyā~ sau~ṇ kī rimajhim mā sugharo hiṇḍoḷo hvuldiyā~ chhan.",
     "gaun ki nau-ni-yan saun ki rim-jhim ma sugh-ro hin-do-lo hvul-di-yan chhan",
     "गौं=गाँव | की=की | नौनियां=बालिकाएं | सौंण=सावन | की=की | रिमझिम=फुहार | मा=में | सुघरो=सुंदर | हिंडोळो=झूला | ह्वुल्दियां=झूलती | छन=हैं",
     "none", []),

    # 36-50: Temple rituals, festive traditions, pilgrimage
    ("तुंगनाथ मंदिर में श्रद्धालु भगवान शिव की आराधना करते हैं।",
     "तुंगनाथ मंदिर मा जातरू भगवान शिव जी की अराधना करदा छन।",
     "tuṅganāth maṅdir mā jātarū bhagavān shiv jī kī arādhanā kardā chhan.",
     "tung-nath man-dir ma ja-ta-ru bha-ga-van shiv ji ki a-radh-na kar-da chhan",
     "तुंगनाथ=तुंगनाथ | मंदिर=मंदिर | मा=में | जातरू=श्रद्धालु | भगवान=भगवान | शिव=शिव | जी=जी | की=की | अराधना=आराधना | करदा=करते | छन=हैं",
     "none", []),

    ("गाँव की दादी हर एकादशी पर निर्जला उपवास रखती हैं।",
     "गौं की ब्वड़ी हर एकादसी पर निराहार बरत धरदीं छन।",
     "gauṃ kī bwaṛī har ekādasī par nirāhār barat dhardīṃ chhan.",
     "gaun ki bwa-di har e-ka-da-si par ni-ra-har ba-rat dhar-din chhan",
     "गौं=गाँव | की=की | ब्वड़ी=दादी | हर=हर | एकादसी=एकादशी | पर=पर | निराहार=निर्जला | बरत=उपवास | धरदीं=रखती | छन=हैं",
     "aap", []),

    ("पहाड़ी लोग होली के त्योहार पर घर-घर जाकर गीत गाते हैं।",
     "पहाड़ी मनखि होली का त्यार पर घौर-घौर जैकि गीद गान्दा छन।",
     "pahāṛī manakhi holī kā tyār par ghaur-ghaur jaiki gīd gāndā chhan.",
     "pa-ha-di ma-nakhi ho-li ka tyar par ghaur ghaur jai-ki gid gan-da chhan",
     "पहाड़ी=पहाड़ी | मनखि=लोग | होली=होली | का=के | त्यार=त्योहार | पर=पर | घौर-घौर=घर-घर | जैकि=जाकर | गीद=गीत | गान्दा=गाते | छन=हैं",
     "none", []),

    ("कालिंका मंदिर में भक्त जन नारियल और लाल चुनरी चढ़ाते हैं।",
     "कालिंका मंदिर मा भगत मनखि नरेल अर रतुळि चुनरि चढौंदा छन।",
     "kāliṅkā maṅdir mā bhagat manakhi narel ar ratuḷi chunari chaṛhaundā chhan.",
     "ka-lin-ka man-dir ma bha-gat ma-nakhi na-rel ar ra-tu-li chun-ri chadh-aun-da chhan",
     "कालिंका=कालिंका | मंदिर=मंदिर | मा=में | भगत=भक्त | मनखि=लोग | नरेल=नारियल | अर=और | रतुळि=लाल | चुनरि=चुनरी | चढौंदा=चढ़ाते | छन=हैं",
     "none", []),

    ("चंद्रबदनी धाम में महिलाएं अखंड ज्योति के दर्शन करती हैं।",
     "चंद्रबदनी धाम मा जनानियां अखंड जोत का दर्शन करदीं छन।",
     "chaṅdrabadanī dhām mā janāniyā~ akhaṇḍ jot kā darshan kardīṃ chhan.",
     "chan-dra-bad-ni dham ma ja-na-ni-yan a-khand jot ka dar-shan kar-din chhan",
     "चंद्रबदनी=चंद्रबदनी | धाम=धाम | मा=में | जनानियां=महिलाएं | अखंड=अखंड | जोत=ज्योति | का=के | दर्शन=दर्शन | करदीं=करती | छन=हैं",
     "none", []),

    ("गाँव के नौजवान दीपावली की सुबह भैलू का खेल खेलते हैं।",
     "गौं का नौजवान बग्वाल की सबेर भैलू कु खेल खेलदा छन।",
     "gauṃ kā naujavān bagvāl kī saber bhailū ku khel kheldā chhan.",
     "gaun ka nau-ja-van bag-val ki sa-ber bhai-lu ku khel khel-da chhan",
     "गौं=गाँव | का=के | नौजवान=नौजवान | बग्वाल=दीपावली | की=की | सबेर=सुबह | भैलू=भैलू | कु=का | खेल=खेल | खेलदा=खेलते | छन=हैं",
     "none", []),

    ("सुरकंडा देवी के मेले में हजारों भक्त पैदल यात्रा करते हैं।",
     "सुरकंडा देवी का कौथिग मा हजारौं भगत पैदळ जात्रा करदा छन।",
     "surakaṇḍā devī kā kauthig mā hajārauṃ bhagat paidaḷ jātrā kardā chhan.",
     "sur-kan-da de-vi ka kau-thig ma ha-ja-raun bha-gat pai-dal jat-ra kar-da chhan",
     "सुरकंडा=सुरकंडा | देवी=देवी | का=के | कौथिग=मेले | मा=में | हजारौं=हजारों | भगत=भक्त | पैदळ=पैदल | जात्रा=यात्रा | करदा=करते | छन=हैं",
     "none", []),

    ("वृद्ध चाची जी शाम को घर के आंगन में दिया जलाती हैं।",
     "ब्वड़ी काकि जी संझा तै घौर का चौक मा दीयो बळौंदीं छन।",
     "bwaṛī kāki jī sañjhā tai ghaur kā chauk mā dīyo baḷaundīṃ chhan.",
     "bwa-di ka-ki ji san-jha tai ghaur ka chauk ma di-yo ba-laun-din chhan",
     "ब्वड़ी=वृद्ध | काकि=चाची | जी=जी | संझा=शाम | तै=को | घौर=घर | का=के | चौक=आंगन | मा=में | दीयो=दिया | बळौंदीं=जलाती | छन=हैं",
     "aap", []),

    ("नीलकंठ महादेव के मंदिर में शिव भक्त कांवड़ जल चढ़ाते हैं।",
     "नीलकंठ महादेव का मंदिर मा शिव भगत कावड़ पाणी चढौंदा छन।",
     "nīlakaṇṭh mahādev kā maṅdir mā shiv bhagat kāvaṛ pāṇī chaṛhaundā chhan.",
     "nil-kanth ma-ha-dev ka man-dir ma shiv bha-gat ka-vad pa-ni chadh-aun-da chhan",
     "नीलकंठ=नीलकंठ | महादेव=महादेव | का=के | मंदिर=मंदिर | मा=में | शिव=शिव | भगत=भक्त | कावड़=कांवड़ | पाणी=जल | चढौंदा=चढ़ाते | छन=हैं",
     "none", []),

    ("गाँव की बहनें भाई दूज पर भाई के माथे पर तिलक लगाती हैं।",
     "गौं की भैणियां भैयादूज पर भाई का मथु पर टीको लगौंदीं छन।",
     "gauṃ kī bhaiṇiyā~ bhaiyādūj par bhāī kā mathu par ṭīko lagaundīṃ chhan.",
     "gaun ki bhai-ni-yan bhai-ya-duj par bha-i ka ma-thu par ti-ko la-gaun-din chhan",
     "गौं=गाँव | की=की | भैणियां=बहनें | भैयादूज=भाई दूज | पर=पर | भाई=भाई | का=के | मथु=माथे | पर=पर | टीको=तिलक | लगौंदीं=लगाती | छन=हैं",
     "none", []),

    ("पंडित जी सत्यनारायण कथा के बाद मीठा प्रसाद बाँटते हैं।",
     "पंडित जी सत्यनारायण कथा का बाद गुळि परसाद बाँटदा छन।",
     "paṇḍit jī satyanārāyaṇ kathā kā bād guḷi parasād bā~ṭdā chhan.",
     "pan-dit ji sat-ya-na-ra-yan ka-tha ka bad gu-li par-sad bant-da chhan",
     "पंडित=पंडित | जी=जी | सत्यनारायण=सत्यनारायण | कथा=कथा | का=के | बाद=बाद | गुळि=मीठा | परसाद=प्रसाद | बाँटदा=बाँटते | छन=हैं",
     "aap", []),

    ("भक्त जन त्रिजुगीनारायण मंदिर में अखंड अग्नि की परिक्रमा करते हैं।",
     "भगत जन त्रिजुगीनारायण मंदिर मा अखंड अगनि की परकरमा करदा छन।",
     "bhagat jan trijugīnārāyaṇ maṅdir mā akhaṇḍ agani kī parakaramā kardā chhan.",
     "bha-gat jan tri-ju-gi-na-ra-yan man-dir ma a-khand ag-ni ki par-kar-ma kar-da chhan",
     "भगत=भक्त | जन=जन | त्रिजुगीनारायण=त्रिजुगीनारायण | मंदिर=मंदिर | मा=में | अखंड=अखंड | अगनि=अग्नि | की=की | परकरमा=परिक्रमा | करदा=करते | छन=हैं",
     "none", []),

    ("विवाहित स्त्रियाँ करवा चौथ पर पति की लंबी आयु मांगती हैं।",
     "ब्योरी जनानियां करबा चौथ पर खसम की लामी उमर मंगदीं छन।",
     "byorī janāniyā~ karabā chauth par khasam kī lāmī umar maṅgdīṃ chhan.",
     "byo-ri ja-na-ni-yan kar-ba chauth par kha-sam ki la-mi u-mar mang-din chhan",
     "ब्योरी=विवाहित | जनानियां=स्त्रियाँ | करबा चौथ=करवा चौथ | पर=पर | खसम=पति | की=की | लामी=लंबी | उमर=आयु | मंगदीं=मांगती | छन=हैं",
     "none", []),

    ("हेमकुंड साहिब के दर्शन के लिए तीर्थयात्री ऊंची चढ़ाई चढ़ते हैं।",
     "हेमकुंड साहिब का दर्शन खातिर जातरू ऊँचि चडै चडदा छन।",
     "hemakuṇḍ sāhib kā darshan khātir jātarū ū~chi chaḍai chaḍadā chhan.",
     "hem-kund sa-hib ka dar-shan kha-tir ja-ta-ru un-chi cha-dai chad-da chhan",
     "हेमकुंड=हेमकुंड | साहिब=साहिब | का=के | दर्शन=दर्शन | खातिर=के लिए | जातरू=तीर्थयात्री | ऊँचि=ऊंची | चडै=चढ़ाई | चडदा=चढ़ते | छन=हैं",
     "none", []),

    ("गाँव के गायक पारंपरिक पांडव नृत्य में प्राचीन कथा गाते हैं।",
     "गौं का गवैंया परम्परागत पांडव नाच मा पुराणि कथा गान्दा छन।",
     "gauṃ kā gavai~yā paramparāgat pāṇḍav nāch mā purāṇi kathā gāndā chhan.",
     "gaun ka ga-vain-ya pa-ram-pa-ra-gat pan-dav nach ma pu-ra-ni ka-tha gan-da chhan",
     "गौं=गाँव | का=के | गवैंया=गायक | परम्परागत=पारंपरिक | पांडव=पांडव | नाच=नृत्य | मा=में | पुराणि=प्राचीन | कथा=कथा | गान्दा=गाते | छन=हैं",
     "none", []),

    # 51-65: Festive routines, prayers, social customs
    ("पहाड़ी कन्याएँ बग्वाल के अवसर पर सुंदर रंगोली सजाती हैं।",
     "पहाड़ी नौन्याल बग्वाल का मौक़ा पर सुघरी रंगोळि सजौंदीं छन।",
     "pahāṛī naunyāl bagvāl kā mauqā par sugharī raṅgoḷi sajaundīṃ chhan.",
     "pa-ha-di naun-yal bag-val ka mau-ka par sugh-ri ran-go-li sa-jaun-din chhan",
     "पहाड़ी=पहाड़ी | नौन्याल=कन्याएँ | बग्वाल=दीपावली | का=के | मौक़ा=अवसर | पर=पर | सुघरी=सुंदर | रंगोळि=रंगोली | सजौंदीं=सजाती | छन=हैं",
     "none", []),

    ("धारी देवी मंदिर में पुजारी जी प्रातःकाल महाकाली की आरती करते हैं।",
     "धारी देवी मंदिर मा पुजारी जी सबेर महाकाली की आरती करदा छन।",
     "dhārī devī maṅdir mā pujārī jī saber mahākālī kī āratī kardā chhan.",
     "dha-ri de-vi man-dir ma pu-ja-ri ji sa-ber ma-ha-ka-li ki a-ra-ti kar-da chhan",
     "धारी=धारी | देवी=देवी | मंदिर=मंदिर | मा=में | पुजारी=पुजारी | जी=जी | सबेर=प्रातःकाल | महाकाली=महाकाली | की=की | आरती=आरती | करदा=करते | छन=हैं",
     "aap", []),

    ("गाँव की महिलाएं नए अनाज से देवता को पहला नैवेद्य अर्पित करती हैं।",
     "गौं की जनानियां नौ अनाज से देवता तैं पैलो भोग चढांदीं छन।",
     "gauṃ kī janāniyā~ nau anāj se devatā taiṃ pailo bhog chaḍhāndīṃ chhan.",
     "gaun ki ja-na-ni-yan nau a-naj se dev-ta tain pai-lo bhog chad-han-din chhan",
     "गौं=गाँव | की=की | जनानियां=महिलाएं | नौ=नए | अनाज=अनाज | से=से | देवता=देवता | तैं=को | पैलो=पहला | भोग=नैवेद्य | चढांदीं=अर्पित करती | छन=हैं",
     "none", []),

    ("भक्त लोग गंगा दशहरा पर पापनाशिनी गंगा में डुबकी लगाते हैं।",
     "भगत मनखि गंगा दसहरा पर पाप काटणि गंगा मा डुबकी लगौंदा छन।",
     "bhagat manakhi gaṅgā dasaharā par pāp kāṭaṇi gaṅgā mā ḍubakī lagaundā chhan.",
     "bha-gat ma-nakhi gan-ga da-sah-ra par pap kat-ni gan-ga ma dub-ki la-gaun-da chhan",
     "भगत=भक्त | मनखि=लोग | गंगा=गंगा | दसहरा=दशहरा | पर=पर | पाप=पाप | काटणि=नाशिनी | गंगा=गंगा | मा=में | डुबकी=डुबकी | लगौंदा=लगाते | छन=हैं",
     "none", []),

    ("उत्तराखंड के श्रद्धालु बद्रीनाथ और केदारनाथ की संयुक्त यात्रा करते हैं।",
     "उत्तराखंड का भगत बद्रीनाथ अर केदारनाथ की इकठ्ठा जात्रा करदा छन।",
     "uttarākhaṇḍ kā bhagat badrīnāth ar kedāranāth kī ikaṭhṭhā jātrā kardā chhan.",
     "ut-ta-ra-khand ka bha-gat bad-ri-nath ar ke-dar-nath ki ikath-tha jat-ra kar-da chhan",
     "उत्तराखंड=उत्तराखंड | का=के | भगत=श्रद्धालु | बद्रीनाथ=बद्रीनाथ | अर=और | केदारनाथ=केदारनाथ | की=की | इकठ्ठा=संयुक्त | जात्रा=यात्रा | करदा=करते | छन=हैं",
     "none", [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]),

    ("पहाड़ी महिलाएँ चैत्र मास में फूलदेई का मंगल गान करती हैं।",
     "पहाड़ी जनानियां चैत मैणा मा फूलदेई कु मंगल गान करदीं छन।",
     "pahāṛī janāniyā~ chait maiṇā mā phūladeī ku maṅgal gān kardīṃ chhan.",
     "pa-ha-di ja-na-ni-yan chait mai-na ma phul-de-i ku man-gal gan kar-din chhan",
     "पहाड़ी=पहाड़ी | जनानियां=महिलाएँ | चैत=चैत्र | मैणा=मास | मा=में | फूलदेई=फूलदेई | कु=का | मंगल=मंगल | गान=गान | करदीं=करती | छन=हैं",
     "none", []),

    ("गाँव के सभी परिवार नाग पंचमी पर नाग देवता की पूजा करते हैं।",
     "गौं का कुल कुटुंब नाग पंचमी पर नाग देवता की पूजा करदा छन।",
     "gauṃ kā kul kuṭuṅb nāg pañchamī par nāg devatā kī pūjā kardā chhan.",
     "gaun ka kul ku-tumb nag pan-cha-mi par nag dev-ta ki pu-ja kar-da chhan",
     "गौं=गाँव | का=के | कुल=सभी | कुटुंब=परिवार | नाग=नाग | पंचमी=पंचमी | पर=पर | नाग=नाग | देवता=देवता | की=की | पूजा=पूजा | करदा=करते | छन=हैं",
     "none", []),

    ("मंदिर के बुजुर्ग महंत जी भक्तों को रुद्राक्ष की माला देते हैं।",
     "मंदिर का सयाणा मंहत जी भगतों तैं रुद्राक्ष की माळा देंदा छन।",
     "maṅdir kā sayāṇā maṅhat jī bhagatoṃ taiṃ rudrākṣ kī māḷā dendā chhan.",
     "man-dir ka sa-ya-na man-hat ji bha-g-ton tain rud-raksh ki ma-la den-da chhan",
     "मंदिर=मंदिर | का=के | सयाणा=बुजुर्ग | मंहत=महंत | जी=जी | भगतों=भक्तों | तैं=को | रुद्राक्ष=रुद्राक्ष | की=की | माळा=माला | देंदा=देते | छन=हैं",
     "aap", []),

    ("पहाड़ी कन्याएँ हर रविवार को सूर्य देवता को अर्घ्य देती हैं।",
     "पहाड़ी नौन्याल हर अतवार तै घाम देवता तैं जल देंदीं छन।",
     "pahāṛī naunyāl har atavār tai ghām devatā taiṃ jal dendīṃ chhan.",
     "pa-ha-di naun-yal har at-var tai gham dev-ta tain jal den-din chhan",
     "पहाड़ी=पहाड़ी | नौन्याल=कन्याएँ | हर=हर | अतवार=रविवार | तै=को | घाम=सूर्य | देवता=देवता | तैं=को | जल=अर्घ्य | देंदीं=देती | छन=हैं",
     "none", []),

    ("गाँव की महिलाएं घी और गुड़ से मीठी रोट बनाती हैं।",
     "गौं की जनानियां घ्यू अर गुड़ से गुळि रोट बणौंदीं छन।",
     "gauṃ kī janāniyā~ ghyū ar guṛ se guḷi roṭ baṇaundīṃ chhan.",
     "gaun ki ja-na-ni-yan ghyu ar gud se gu-li rot ba-naun-din chhan",
     "गौं=गाँव | की=की | जनानियां=महिलाएं | घ्यू=घी | अर=और | गुड़=गुड़ | से=से | गुळि=मीठी | रोट=रोट | बणौंदीं=बनाती | छन=हैं",
     "none", []),

    ("शिव भक्त सावन के सोमवार को बेलपत्र और धतूरा चढ़ाते हैं।",
     "शिव भगत सौंण का सोमवार तैं बेलपत्तर अर धतूरो चढौंदा छन।",
     "shiv bhagat sau~ṇ kā somavār taiṃ belapattar ar dhatūro chaṛhaundā chhan.",
     "shiv bha-gat saun ka som-var tain bel-pat-tar ar dha-tu-ro chadh-aun-da chhan",
     "शिव=शिव | भगत=भक्त | सौंण=सावन | का=के | सोमवार=सोमवार | तैं=को | बेलपत्तर=बेलपत्र | अर=और | धतूरो=धतूरा | चढौंदा=चढ़ाते | छन=हैं",
     "none", []),

    ("पहाड़ी लोग यमुनोत्री धाम की पवित्र कालिंदी नदी में स्नान करते हैं।",
     "पहाड़ी मनखि यमुनोत्री धाम की पवित्र कालिंदी गाड़ मा न्हौंदा छन।",
     "pahāṛī manakhi yamunotrī dhām kī pavitra kālindī gāṛ mā nhaundā chhan.",
     "pa-ha-di ma-nakhi ya-mu-no-tri dham ki pa-vit-ra ka-lin-di gad ma nhaun-da chhan",
     "पहाड़ी=पहाड़ी | मनखि=लोग | यमुनोत्री=यमुनोत्री | धाम=धाम | की=की | पवित्र=पवित्र | कालिंदी=कालिंदी | गाड़=नदी | मा=में | न्हौंदा=स्नान करते | छन=हैं",
     "none", [{"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}]),

    ("गाँव के वादक ढोल-दमौं बजाकर जागर में देवताओं को बुलाते हैं।",
     "गौं का बजौंया ढोल-दमौं बजैकि जागर मा देवताओं तैं बुलौंदा छन।",
     "gauṃ kā bajau~yā ḍhol-damau~ bajaiki jāgar mā devatāoṃ taiṃ bulaundā chhan.",
     "gaun ka ba-jaun-ya dhol da-maun ba-jai-ki ja-gar ma dev-ta-on tain bu-laun-da chhan",
     "गौं=गाँव | का=के | बजौंया=वादक | ढोल-दमौं=ढोल-दमौं | बजैकि=बजाकर | जागर=जागर | मा=में | देवताओं=देवताओं | तैं=को | बुलौंदा=बुलाते | छन=हैं",
     "none", []),

    ("विद्वान पुरोहित जी यजमान को सुख और शांति का आशीष देते हैं।",
     "ग्यानी पुरोहित जी जजमान तैं सुख अर सांति कु आसीस देंदा छन।",
     "gyānī purohit jī jajamān taiṃ sukh ar sānti ku āsīs dendā chhan.",
     "gya-ni pu-ro-hit ji jaj-man tain sukh ar san-ti ku a-sis den-da chhan",
     "ग्यानी=विद्वान | पुरोहित=पुरोहित | जी=जी | जजमान=यजमान | तैं=को | सुख=सुख | अर=और | सांति=शांति | कु=का | आसीस=आशीष | देंदा=देते | छन=हैं",
     "aap", []),

    ("भक्त जन बद्रीनाथ जी के कपाट खुलने पर उत्सव मनाते हैं।",
     "भगत मनखि बद्रीनाथ जी का द्वार खुलणा पर त्यार मनौंदा छन।",
     "bhagat manakhi badrīnāth jī kā dvār khulaṇā par tyār manaundā chhan.",
     "bha-gat ma-nakhi bad-ri-nath ji ka dvar khul-na par tyar ma-naun-da chhan",
     "भगत=भक्त | मनखि=लोग | बद्रीनाथ=बद्रीनाथ | जी=जी | का=के | द्वार=कपाट | खुलणा=खुलने | पर=पर | त्यार=उत्सव | मनौंदा=मनाते | छन=हैं",
     "none", [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}]),

    # 66-86: Completing 86 pairs with rich vocabulary & high gender balance
    ("गाँव की कन्याएँ बसंत पंचमी पर पीले वस्त्र पहनती हैं।",
     "गौं की नौनियां बसंत पंचमी पर पीळा ल्योड़ा पैन्दीं छन।",
     "gauṃ kī nauniyā~ basaṅt pañchamī par pīḷā lyoṛā paindīṃ chhan.",
     "gaun ki nau-ni-yan ba-sant pan-cha-mi par pi-la lyo-da pain-din chhan",
     "गौं=गाँव | की=की | नौनियां=कन्याएँ | बसंत=बसंत | पंचमी=पंचमी | पर=पर | पीळा=पीले | ल्योड़ा=वस्त्र | पैन्दीं=पहनती | छन=हैं",
     "none", []),

    ("पहाड़ी समाज में बुजुर्ग महिलाएं पारंपरिक लोकगीत गाती हैं।",
     "पहाड़ी समाज मा सयाणी जनानियां परम्परागत झुमैलो गान्दीं छन।",
     "pahāṛī samāj mā sayāṇī janāniyā~ paramparāgat jhumailo gāndīṃ chhan.",
     "pa-ha-di sa-maj ma sa-ya-ni ja-na-ni-yan pa-ram-pa-ra-gat jhu-mai-lo gan-din chhan",
     "पहाड़ी=पहाड़ी | समाज=समाज | मा=में | सयाणी=बुजुर्ग | जनानियां=महिलाएं | परम्परागत=पारंपरिक | झुमैलो=लोकगीत | गान्दीं=गाती | छन=हैं",
     "none", []),

    ("भक्त लोग गंगोत्री धाम में गंगा का पवित्र जल भरते हैं।",
     "भगत मनखि गंगोत्री धाम मा गंगा कु पवित्र पाणी भर्दा छन।",
     "bhagat manakhi gaṅgotrī dhām mā gaṅgā ku pavitra pāṇī bhardā chhan.",
     "bha-gat ma-nakhi gan-got-ri dham ma gan-ga ku pa-vit-ra pa-ni bhar-da chhan",
     "भगत=भक्त | मनखि=लोग | गंगोत्री=गंगोत्री | धाम=धाम | मा=में | गंगा=गंगा | कु=का | पवित्र=पवित्र | पाणी=जल | भर्दा=भरते | छन=हैं",
     "none", []),

    ("गाँव के युवक छोलिया दल के साथ ढोल पर नाचते हैं।",
     "गौं का नौजवान छोलिया टोळी दगड़ ढोल पर नच्दा छन।",
     "gauṃ kā naujavān chholiyā ṭoḷī dagaṛ ḍhol par nachdā chhan.",
     "gaun ka nau-ja-van chho-li-ya to-li da-gar dhol par nach-da chhan",
     "गौं=गाँव | का=के | नौजवान=युवक | छोलिया=छोलिया | टोळी=दल | दगड़=साथ | ढोल=ढोल | पर=पर | नच्दा=नाचते | छन=हैं",
     "none", []),

    ("मंदिर के पुरोहित जी रोज़ शाम को शंखनाद करते हैं।",
     "मंदिर का पुरोहित जी हर संझा तै संख बजौंदा छन।",
     "maṅdir kā purohit jī har sañjhā tai saṅkh bajaundā chhan.",
     "man-dir ka pu-ro-hit ji har san-jha tai sankh ba-jaun-da chhan",
     "मंदिर=मंदिर | का=के | पुरोहित=पुरोहित | जी=जी | हर=हर | संझा=शाम | तै=को | संख=शंखनाद | बजौंदा=करते | छन=हैं",
     "aap", []),

    ("गाँव की स्त्रियाँ विवाह उत्सव पर चौंफुला नृत्य करती हैं।",
     "गौं की जनानियां ब्यो उत्सव पर चौंफुला नाच करदीं छन।",
     "gauṃ kī janāniyā~ byo utsav par chau~phulā nāch kardīṃ chhan.",
     "gaun ki ja-na-ni-yan byo ut-sav par chaun-phu-la nach kar-din chhan",
     "गौं=गाँव | की=की | जनानियां=स्त्रियाँ | ब्यो=विवाह | उत्सव=उत्सव | पर=पर | चौंफुला=चौंफुला | नाच=नृत्य | करदीं=करती | छन=हैं",
     "none", []),

    ("कंडवाल परिवार के बुजुर्ग मंदिर में नियमित दीप जलाते हैं।",
     "कंडवाल कुटुंब का सयाणा मंदिर मा सदैं दीयो बळौंदा छन।",
     "kaṇḍavāl kuṭuṅb kā sayāṇā maṅdir mā sadaiṃ dīyo baḷaundā chhan.",
     "kand-val ku-tumb ka sa-ya-na man-dir ma sa-dain di-yo ba-laun-da chhan",
     "कंडवाल=कंडवाल | कुटुंब=परिवार | का=के | सयाणा=बुजुर्ग | मंदिर=मंदिर | मा=में | सदैं=नियमित | दीयो=दीप | बळौंदा=जलाते | छन=हैं",
     "none", [{"surface": "कंडवाल", "type": "person", "copied_verbatim": True}]),

    ("सुयाल जी आश्रम में आने वाले संतों का सत्कार करते हैं।",
     "सुयाल जी आश्रम मा आणा वाळा संतों कु आदर करदा छन।",
     "suyāl jī āshram mā āṇā vāḷā saṅtoṃ ku ādar kardā chhan.",
     "su-yal ji ash-ram ma a-na va-la san-ton ku a-dar kar-da chhan",
     "सुयाल=सुयाल | जी=जी | आश्रम=आश्रम | मा=में | आणा=आने | वाळा=वाले | संतों=संतों | कु=का | आदर=सत्कार | करदा=करते | छन=हैं",
     "aap", [{"surface": "सुयाल", "type": "person", "copied_verbatim": True}]),

    ("धियांण ससुराल से मायके आकर माँ की सेवा करती है।",
     "धियांण सौरस बटि मैत ऐकि ब्वै की टहल करदि च।",
     "dhiyā~ṇ sauras baṭi mait aiki bwai kī ṭahal karadi ch.",
     "dhi-yan sau-ras ba-ti mait ai-ki bwai ki ta-hal kar-di ch",
     "धियांण=धियांण | सौरस=ससुराल | बटि=से | मैत=मायके | ऐकि=आकर | ब्वै=माँ | की=की | टहल=सेवा | करदि=करती | च=है",
     "none", []),

    ("दयुराण त्योहार पर देवर के साथ बाज़ार से मिष्ठान लाती है।",
     "दयुराण त्यार पर दयुर दगड़ हाट बटि मिठाई ल्हौंदि च।",
     "dayurāṇ tyār par dayur dagaṛ hāṭ baṭi miṭhāī lhaundi ch.",
     "da-yu-ran tyar par da-yur da-gar hat ba-ti mi-tha-i lhaun-di ch",
     "दयुराण=देवरानी | त्यार=त्योहार | पर=पर | दयुर=देवर | दगड़=साथ | हाट=बाज़ार | बटि=से | मिठाई=मिष्ठान | ल्हौंदि=लाती | च=है",
     "none", []),

    ("नातींण नानी के पास बैठकर पौराणिक कथाएँ सुनती है।",
     "नातींण ब्वड़ी का नजीक बठिकि पुराणि बाता सुणदि च।",
     "nātī~ṇ bwaṛī kā najīk baṭhiki purāṇi bātā suṇadi ch.",
     "na-tin bwa-di ka na-jik bath-i-ki pu-ra-ni ba-ta sun-di ch",
     "नातींण=नातिन | ब्वड़ी=नानी | का=के | नजीक=पास | बठिकि=बैठकर | पुराणि=पौराणिक | बाता=कथाएँ | सुणदि=सुनती | च=है",
     "none", []),

    ("संधिण समधी के घर पहुँचकर कुशल-मंगल की बातें पूछती है।",
     "संधिण समधी का घौर पौंछिकि राजी-खुशी की बात पुछदि च।",
     "saṅdhiṇ samadhī kā ghaur pauñchhiki rājī-khushī kī bāt puchhadi ch.",
     "san-dhin sa-ma-dhi ka ghaur paun-chhi-ki ra-ji khu-shi ki bat puchh-di ch",
     "संधिण=समधिन | समधी=समधी | का=के | घौर=घर | पौंछिकि=पहुँचकर | राजी-खुशी=कुशल-मंगल | की=की | बात=बातें | पुछदि=पूछती | च=है",
     "none", []),

    ("पहाड़ी लोग हर साल वैशाख संक्रांति पर पवित्र स्नान करते हैं।",
     "पहाड़ी मनखि हर साल बिखौती संक्रांति पर पवित्र न्हौंदा छन।",
     "pahāṛī manakhi har sāl bikhautī saṅkrānti par pavitra nhaundā chhan.",
     "pa-ha-di ma-nakhi har sal bi-khau-ti san-kran-ti par pa-vit-ra nhaun-da chhan",
     "पहाड़ी=पहाड़ी | मनखि=लोग | हर=हर | साल=साल | बिखौती=वैशाख | संक्रांति=संक्रांति | पर=पर | पवित्र=पवित्र | न्हौंदा=स्नान करते | छन=हैं",
     "none", []),

    ("वृद्ध आजी शाम को मंदिर में घृत का दीप जलाती हैं।",
     "ब्वड़ी आजी संझा तै मंदिर मा घ्यू कु दीयो बळौंदीं छन।",
     "bwaṛī ājī sañjhā tai maṅdir mā ghyū ku dīyo baḷaundīṃ chhan.",
     "bwa-di a-ji san-jha tai man-dir ma ghyu ku di-yo ba-laun-din chhan",
     "ब्वड़ी=वृद्ध | आजी=दादी | संझा=शाम | तै=को | मंदिर=मंदिर | मा=में | घ्यू=घृत | कु=का | दीयो=दीप | बळौंदीं=जलाती | छन=हैं",
     "aap", []),

    ("गाँव के वादक धार्मिक अनुष्ठानों में रणसिंघा और भंकोरा बजाते हैं।",
     "गौं का बजौंया धार्मिक काज मा रणसिंगा अर भंकोरा बजौंदा छन।",
     "gauṃ kā bajau~yā dhārmik kāj mā raṇasiṅgā ar bhaṅkorā bajaundā chhan.",
     "gaun ka ba-jaun-ya dhar-mik kaj ma ran-sin-ga ar bhan-ko-ra ba-jaun-da chhan",
     "गौं=गाँव | का=के | बजौंया=वादक | धार्मिक=धार्मिक | काज=अनुष्ठानों | मा=में | रणसिंगा=रणसिंघा | अर=और | भंकोरा=भंकोरा | बजौंदा=बजाते | छन=हैं",
     "none", []),

    ("तीर्थयात्री यमुनोत्री के पवित्र तप्त कुंड में चावल पकाते हैं।",
     "जातरू यमुनोत्री का पवित्र ताता कुंड मा चामळ पकौंदा छन।",
     "jātarū yamunotrī kā pavitra tātā kuṇḍ mā chāmaḷ pakaundā chhan.",
     "ja-ta-ru ya-mu-no-tri ka pa-vit-ra ta-ta kund ma cha-mal pa-kaun-da chhan",
     "जातरू=तीर्थयात्री | यमुनोत्री=यमुनोत्री | का=के | पवित्र=पवित्र | ताता=तप्त | कुंड=कुंड | मा=में | चामळ=चावल | पकौंदा=पकाते | छन=हैं",
     "none", [{"surface": "यमुनोत्री", "type": "place", "copied_verbatim": True}]),

    ("पहाड़ी बालक पिता के साथ शिव मंदिर में बिल्वपत्र चढ़ाते हैं।",
     "पहाड़ी नौनु बुबा दगड़ शिव मंदिर मा बेलपत्ती चढौंदा छन।",
     "pahāṛī naunu bubā dagaṛ shiv maṅdir mā belapattī chaṛhaundā chhan.",
     "pa-ha-di nau-nu bu-ba da-gar shiv man-dir ma bel-pat-ti chadh-aun-da chhan",
     "पहाड़ी=पहाड़ी | नौनु=बालक | बुबा=पिता | दगड़=साथ | शिव=शिव | मंदिर=मंदिर | मा=में | बेलपत्ती=बिल्वपत्र | चढौंदा=चढ़ाते | छन=हैं",
     "none", []),

    ("गाँव की महिलाएं गोवर्धन पूजा पर आंगन में गाय के खुर बनाती हैं।",
     "गौं की जनानियां गोवर्धन पूजा पर चौक मा गौ का खुर बणौंदीं छन।",
     "gauṃ kī janāniyā~ govardhan pūjā par chauk mā gau kā khur baṇaundīṃ chhan.",
     "gaun ki ja-na-ni-yan go-var-dhan pu-ja par chauk ma gau ka khur ba-naun-din chhan",
     "गौं=गाँव | की=की | जनानियां=महिलाएं | गोवर्धन=गोवर्धन | पूजा=पूजा | पर=पर | चौक=आंगन | मा=में | गौ=गाय | का=के | खुर=खुर | बणौंदीं=बनाती | छन=हैं",
     "none", []),

    ("भक्त जन देवी के मंदिर में जाकर अपनी मनोकामना मांगते हैं।",
     "भगत मनखि देवी का मंदिर मा जैकि अपणि मनोकामना मंगदा छन।",
     "bhagat manakhi devī kā maṅdir mā jaiki apṇi manokāmanā maṅgdā chhan.",
     "bha-gat ma-nakhi de-vi ka man-dir ma jai-ki ap-ni ma-no-kam-na mang-da chhan",
     "भगत=भक्त | मनखि=लोग | देवी=देवी | का=के | मंदिर=मंदिर | मा=में | जैकि=जाकर | अपणि=अपनी | मनोकामना=मनोकामना | मंगदा=मांगते | छन=हैं",
     "none", []),

    ("पहाड़ी बुजुर्ग संध्या समय मंदिर की घंटी सुनकर हाथ जोड़ते हैं।",
     "पहाड़ी सयाणा संझा बखत मंदिर की घंटी सुणिकि हाथ जुडदा छन।",
     "pahāṛī sayāṇā sañjhā bakhat maṅdir kī ghaṇṭī suṇiki hāth juḍdā chhan.",
     "pa-ha-di sa-ya-na san-jha ba-khat man-dir ki ghan-ti su-ni-ki hath jud-da chhan",
     "पहाड़ी=पहाड़ी | सयाणा=बुजुर्ग | संझा=संध्या | बखत=समय | मंदिर=मंदिर | की=की | घंटी=घंटी | सुणिकि=सुनकर | हाथ=हाथ | जुडदा=जोड़ते | छन=हैं",
     "none", []),

    ("समस्त श्रद्धालु मिलकर बद्रीनाथ धाम में भगवान का जयकारा लगाते हैं।",
     "कुल भगत मिलिकि बद्रीनाथ धाम मा भगवान कु जयकारो लगौंदा छन।",
     "kul bhagat miliki badrīnāth dhām mā bhagavān ku jayakāro lagaundā chhan.",
     "kul bha-gat mi-li-ki bad-ri-nath dham ma bha-ga-van ku jay-ka-ro la-gaun-da chhan",
     "कुल=समस्त | भगत=श्रद्धालु | मिलिकि=मिलकर | बद्रीनाथ=बद्रीनाथ | धाम=धाम | मा=में | भगवान=भगवान | कु=का | जयकारो=जयकारा | लगौंदा=लगाते | छन=हैं",
     "none", [{"surface": "बद्रीनाथ", "type": "place", "copied_verbatim": True}])
]

def build_batch_05():
    assert len(c2_data) == 87, f"Expected 87 for c2, got {len(c2_data)}"
    assert len(c3_data) == 86, f"Expected 86 for c3, got {len(c3_data)}"
    
    records = []
    
    # Process C-HABITUAL-PRESENT-02 (1-87)
    for i, item in enumerate(c2_data):
        hi, gbm, roman, pron, gloss, tier, entities = item
        rec_id = f"V3-B05-{i+1:05d}"
        tags = ["habitual_present", "MORPH-HABITUAL-PRES"]
        if tier == "aap":
            tags.append("MORPH-PRON-HON")
        rec = {
            "id": rec_id,
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": roman,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": tags,
            "domain": "government_public",
            "register": "respectful_elder",
            "honorific_tier": tier,
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": entities,
            "length_bucket": "short_3_6",
            "difficulty": "easy" if tier == "none" else "medium",
            "source_rule": "habitual_aspect",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-HABITUAL-PRESENT-02",
            "batch_id": "B-05",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        
    # Process C-HABITUAL-PRESENT-03 (88-173)
    for i, item in enumerate(c3_data):
        hi, gbm, roman, pron, gloss, tier, entities = item
        rec_id = f"V3-B05-{87+i+1:05d}"
        tags = ["habitual_present", "MORPH-HABITUAL-PRES"]
        if tier == "aap":
            tags.append("MORPH-PRON-HON")
        rec = {
            "id": rec_id,
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": roman,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": tags,
            "domain": "festivals_religion",
            "register": "formal_written",
            "honorific_tier": tier,
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": entities,
            "length_bucket": "medium_7_14",
            "difficulty": "easy" if tier == "none" else "medium",
            "source_rule": "habitual_aspect",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-HABITUAL-PRESENT-03",
            "batch_id": "B-05",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        
    out_path = Path("data/staging/v3_candidates/B-05.raw.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
        
    print(f"Wrote {len(records)} records to {out_path}")

if __name__ == "__main__":
    build_batch_05()
