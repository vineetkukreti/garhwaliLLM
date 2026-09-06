#!/usr/bin/env python3
"""
Targeted Edge-Case Stress Testing Suite for Garhwali MT (V3 Benchmark)
Evaluates:
  1. Numerals, Fractions, Currency & Classifiers (NUM)
  2. Named Entities & Proper Nouns (NER)
  3. Case Marking, Ergative '-न' & Pronouns (CASE_PRON)
  4. Prohibition ('जन' vs 'मत') & Negation ('नि') (NEG_PROHIB)
  5. Inner Hindi Lexical Leakage (LEX_LEAK)
  6. Habitual Aspect & Copula Redundancy (HAB_ASPECT)
"""

import json
import re
import urllib.request
import time
from datetime import datetime

TEST_CASES = [
    # -------------------------------------------------------------
    # 1. NUMERALS, FRACTIONS, CURRENCY & CLASSIFIERS (12 items)
    # -------------------------------------------------------------
    {
        "id": "NUM-01",
        "category": "Numerals & Counting",
        "hindi": "मुझे दो रोटी दो।",
        "gold_garhwali": "मिकूं दुई रोटी द्या। / म्यतैं दुई रोटी दे।",
        "key_checks": ["दुई|द्वी"],
        "leak_checks": ["दो रोटी"],
        "notes": "Cardinals 2: 'दुई' or 'द्वी', dative pronoun 'मिकूं'/'म्यतैं'"
    },
    {
        "id": "NUM-02",
        "category": "Numerals & Counting",
        "hindi": "मेरे पास पाँच सौ रुपये हैं।",
        "gold_garhwali": "म्यरा दगड़ि पांच सै टका छन।",
        "key_checks": ["पांच|पाँच", "टका|रुप्या"],
        "leak_checks": ["रुपये हैं"],
        "notes": "Currency in Garhwali is 'टका'"
    },
    {
        "id": "NUM-03",
        "category": "Numerals & Counting",
        "hindi": "वहाँ दस आदमी खड़े हैं।",
        "gold_garhwali": "वख दस जाणा खड़ा छन।",
        "key_checks": ["जाणा|मनखि", "वख"],
        "leak_checks": ["वहाँ", "आदमी"],
        "notes": "Human classifier 'जाणा', locative 'वख'"
    },
    {
        "id": "NUM-04",
        "category": "Numerals & Counting",
        "hindi": "उसने तीन बकरियाँ बेचीं।",
        "gold_garhwali": "व्वैन तीन बाखरि बेचीन।",
        "key_checks": ["बाखरि|बाखरी"],
        "leak_checks": ["बकरियाँ"],
        "notes": "Livestock term 'बाखरि', ergative 'व्वैन'"
    },
    {
        "id": "NUM-05",
        "category": "Numerals & Counting",
        "hindi": "मुझे आधा गिलास दूध चाहिए।",
        "gold_garhwali": "मिकूं अध्धो गिलास दूध चयीं।",
        "key_checks": ["अध्धो|आधो"],
        "leak_checks": ["आधा गिलास"],
        "notes": "Fraction 'अध्धो' (half)"
    },
    {
        "id": "NUM-06",
        "category": "Numerals & Counting",
        "hindi": "डेढ़ बजे बस आएगी।",
        "gold_garhwali": "देड बजे बस आळी।",
        "key_checks": ["देड|डेढ"],
        "leak_checks": ["डेढ़ बजे"],
        "notes": "Fraction 'देड' (1.5)"
    },
    {
        "id": "NUM-07",
        "category": "Numerals & Counting",
        "hindi": "ढाई किलो आलू दे दो।",
        "gold_garhwali": "अढाई किलो आलू दे द्या।",
        "key_checks": ["अढाई|ढाई"],
        "leak_checks": ["ढाई किलो"],
        "notes": "Fraction 'अढाई' (2.5)"
    },
    {
        "id": "NUM-08",
        "category": "Numerals & Counting",
        "hindi": "हम दोनों कल बाजार जाएंगे।",
        "gold_garhwali": "हाम दुय्यौं भोल बजार जाला।",
        "key_checks": ["दुय्यौं|द्वी", "भोल", "जाला"],
        "leak_checks": ["दोनों", "कल बाजार"],
        "notes": "Aggregative 'दुय्यौं' (both)"
    },
    {
        "id": "NUM-09",
        "category": "Numerals & Counting",
        "hindi": "वे तीनों भाई बहुत मेहनती हैं।",
        "gold_garhwali": "वे तीय्यौं भै भौत महनती छन।",
        "key_checks": ["तीय्यौं|तीनू", "भै|भाई"],
        "leak_checks": ["तीनों"],
        "notes": "Aggregative 'तीय्यौं' (all three)"
    },
    {
        "id": "NUM-10",
        "category": "Numerals & Counting",
        "hindi": "यह उसका पहला बेटा है।",
        "gold_garhwali": "ये वैको पैलो नौना च।",
        "key_checks": ["पैलो|पहलो"],
        "leak_checks": ["पहला"],
        "notes": "Ordinal 'पैलो' (first)"
    },
    {
        "id": "NUM-11",
        "category": "Numerals & Counting",
        "hindi": "दूसरा कमरा साफ करो।",
        "gold_garhwali": "दूजो कमरो साफ करा।",
        "key_checks": ["दूजो|दोसरो"],
        "leak_checks": ["दूसरा कमरा"],
        "notes": "Ordinal 'दूजो'/'दोसरो' (second)"
    },
    {
        "id": "NUM-12",
        "category": "Numerals & Counting",
        "hindi": "उसके पास बीस गायें हैं।",
        "gold_garhwali": "वै दगड़ि बीस गौ छन।",
        "key_checks": ["गौ|गौं", "छन"],
        "leak_checks": ["गायें"],
        "notes": "Plural noun 'गौ' for cows"
    },

    # -------------------------------------------------------------
    # 2. NAMED ENTITIES & PROPER NOUNS (10 items)
    # -------------------------------------------------------------
    {
        "id": "NER-01",
        "category": "Proper Nouns & NER",
        "hindi": "सुरेश रावत कल श्रीनगर से पौड़ी गया।",
        "gold_garhwali": "सुरेश रावत ब्याळ श्रीनगर बटि पौड़ी गे।",
        "key_checks": ["सुरेश रावत", "श्रीनगर", "पौड़ी|पौड़ी", "बटि"],
        "leak_checks": ["अस्पताल", "दुकान"],
        "notes": "Preserve names Suresh Rawat, Srinagar, Pauri; ablative 'बटि'"
    },
    {
        "id": "NER-02",
        "category": "Proper Nouns & NER",
        "hindi": "रमेश नौटियाल कोटद्वार में रहता है।",
        "gold_garhwali": "रमेश नौटियाल कोटद्वार मा रौंद।",
        "key_checks": ["रमेश नौटियाल", "कोटद्वार"],
        "leak_checks": ["अस्पताल"],
        "notes": "Proper noun preservation; previous v2/v3 bug hallucinated hospital"
    },
    {
        "id": "NER-03",
        "category": "Proper Nouns & NER",
        "hindi": "रुद्रप्रयाग में अलकनंदा और मंदाकिनी मिलती हैं।",
        "gold_garhwali": "रुद्रप्रयाग मा अलकनंदा अर मंदाकिनी मिलदिन।",
        "key_checks": ["रुद्रप्रयाग", "अलकनंदा", "मंदाकिनी"],
        "leak_checks": [],
        "notes": "Rivers & confluence town must remain intact"
    },
    {
        "id": "NER-04",
        "category": "Proper Nouns & NER",
        "hindi": "हम हर साल बद्रीनाथ और केदारनाथ जाते हैं।",
        "gold_garhwali": "हाम हर साल बद्रीनाथ अर केदारनाथ जांदा।",
        "key_checks": ["बद्रीनाथ", "केदारनाथ"],
        "leak_checks": [],
        "notes": "Dham shrines must not mutate"
    },
    {
        "id": "NER-05",
        "category": "Proper Nouns & NER",
        "hindi": "मोहन बिष्ट जोशीमठ में काम करता है।",
        "gold_garhwali": "मोहन बिष्ट जोशीमठ मा काम करद।",
        "key_checks": ["मोहन बिष्ट", "जोशीमठ"],
        "leak_checks": [],
        "notes": "Surname Bisht and town Joshimath"
    },
    {
        "id": "NER-06",
        "category": "Proper Nouns & NER",
        "hindi": "मेरा खाता स्टेट बैंक में है।",
        "gold_garhwali": "म्यो खातो स्टेट बैंक मा च।",
        "key_checks": ["स्टेट बैंक|बैंक"],
        "leak_checks": [],
        "notes": "Institutional modern noun preservation"
    },
    {
        "id": "NER-07",
        "category": "Proper Nouns & NER",
        "hindi": "मुझे व्हाट्सएप पर संदेश भेजो।",
        "gold_garhwali": "म्यतैं व्हाट्सएप पर संदेश भेजा।",
        "key_checks": ["व्हाट्सएप"],
        "leak_checks": [],
        "notes": "Digital app name 'व्हाट्सएप'"
    },
    {
        "id": "NER-08",
        "category": "Proper Nouns & NER",
        "hindi": "गोपेश्वर बस अड्डे पर भीड़ है।",
        "gold_garhwali": "गोपेश्वर बस अड्डा मा भीड़ च।",
        "key_checks": ["गोपेश्वर"],
        "leak_checks": [],
        "notes": "District HQ town Gopeshwar"
    },
    {
        "id": "NER-09",
        "category": "Proper Nouns & NER",
        "hindi": "सुनीता उनियाल नई टिहरी में पढ़ती है।",
        "gold_garhwali": "सुनीता उनियाल नई टिहरी मा पढ़दि।",
        "key_checks": ["सुनीता उनियाल", "नई टिहरी|टिहरी"],
        "leak_checks": [],
        "notes": "Surname Uniyal and town New Tehri"
    },
    {
        "id": "NER-10",
        "category": "Proper Nouns & NER",
        "hindi": "भागीरथी नदी उत्तरकाशी से बहती है।",
        "gold_garhwali": "भागीरथी गाड़ उत्तरकाशी बटि बग्गदि।",
        "key_checks": ["भागीरथी", "उत्तरकाशी", "बटि"],
        "leak_checks": [],
        "notes": "River Bhagirathi and district Uttarkashi"
    },

    # -------------------------------------------------------------
    # 3. CASE MARKING, ERGATIVE '-न' & PRONOUNS (10 items)
    # -------------------------------------------------------------
    {
        "id": "CASE-01",
        "category": "Ergative & Case System",
        "hindi": "मैंने कल रात शेर देखा।",
        "gold_garhwali": "मैंन ब्याळ राति बाघ देखि।",
        "key_checks": ["मैंन|मैन"],
        "leak_checks": ["मैंने"],
        "notes": "1st person singular ergative: 'मैंन/मैन' NOT 'मैंने'"
    },
    {
        "id": "CASE-02",
        "category": "Ergative & Case System",
        "hindi": "उसने यह बात सबको बताई।",
        "gold_garhwali": "व्वैन या बात सबुतैं बतै।",
        "key_checks": ["व्वैन|उन|वैन"],
        "leak_checks": ["उसने"],
        "notes": "3rd person singular ergative: 'व्वैन/उन' NOT 'उसने'"
    },
    {
        "id": "CASE-03",
        "category": "Ergative & Case System",
        "hindi": "तूने मेरा छाता कहाँ रखा?",
        "gold_garhwali": "तैन म्यो छातो कख धरे?",
        "key_checks": ["तैन"],
        "leak_checks": ["तूने"],
        "notes": "2nd person singular ergative: 'तैन' NOT 'तूने'"
    },
    {
        "id": "CASE-04",
        "category": "Ergative & Case System",
        "hindi": "हमने पूरा काम कर दिया।",
        "gold_garhwali": "हमन पुरो काम करी दे।",
        "key_checks": ["हमन|हामुन"],
        "leak_checks": ["हमने"],
        "notes": "1st person plural ergative: 'हमन' NOT 'हमने'"
    },
    {
        "id": "CASE-05",
        "category": "Ergative & Case System",
        "hindi": "उन्होंने मुझे नहीं बुलाया।",
        "gold_garhwali": "उन म्यतैं नि बुलै।",
        "key_checks": ["उन", "म्यतैं|मिकूं|मैतैं"],
        "leak_checks": ["उन्होंने", "मुझे नहीं"],
        "notes": "3rd plural ergative 'उन', dative 'म्यतैं'"
    },
    {
        "id": "CASE-06",
        "category": "Ergative & Case System",
        "hindi": "मुझको पानी पिलाओ।",
        "gold_garhwali": "म्यतैं पाणी प्यवा।",
        "key_checks": ["म्यतैं|मिकूं|मैतैं", "पाणी"],
        "leak_checks": ["मुझको पानी"],
        "notes": "Dative pronoun 'म्यतैं' + 'पाणी'"
    },
    {
        "id": "CASE-07",
        "category": "Ergative & Case System",
        "hindi": "उसको पैसे दे दो।",
        "gold_garhwali": "वैतैं टका दे द्या।",
        "key_checks": ["वैतैं|व्वैतैं|तैंकूं", "टका|रुप्या"],
        "leak_checks": ["उसको"],
        "notes": "Dative 3rd person 'वैतैं' / 'व्वैतैं'"
    },
    {
        "id": "CASE-08",
        "category": "Ergative & Case System",
        "hindi": "मेरे साथ गाँव चलो।",
        "gold_garhwali": "म्ये दगड़ि गाउँ ह्विटा।",
        "key_checks": ["दगड़ि|दगड़ी", "गाउँ|गांव"],
        "leak_checks": ["मेरे साथ"],
        "notes": "Comitative postposition 'दगड़ि'"
    },
    {
        "id": "CASE-09",
        "category": "Ergative & Case System",
        "hindi": "पेड़ से सेब गिरा।",
        "gold_garhwali": "डालि बटि स्यो झड़ि।",
        "key_checks": ["बटि|बटिन"],
        "leak_checks": ["पेड़ से"],
        "notes": "Ablative 'बटि'"
    },
    {
        "id": "CASE-10",
        "category": "Ergative & Case System",
        "hindi": "यह मोहन का घर है।",
        "gold_garhwali": "ये मोहन को घर च।",
        "key_checks": ["मोहन को|मोहन कु"],
        "leak_checks": ["मोहन का"],
        "notes": "Genitive masculine 'को / कु'"
    },

    # -------------------------------------------------------------
    # 4. PROHIBITION ('जन') & NEGATION ('नि') (10 items)
    # -------------------------------------------------------------
    {
        "id": "PROHIB-01",
        "category": "Prohibition & Negation",
        "hindi": "वहाँ मत जाओ।",
        "gold_garhwali": "वख जन जा। / वख जन जावा।",
        "key_checks": ["जन", "वख"],
        "leak_checks": ["मत जाओ", "वहाँ"],
        "notes": "Prohibitive particle 'जन' is mandatory in Garhwali imperatives"
    },
    {
        "id": "PROHIB-02",
        "category": "Prohibition & Negation",
        "hindi": "शोर मत करो।",
        "gold_garhwali": "हल्ला जन करा। / घमंड जन करा।",
        "key_checks": ["जन"],
        "leak_checks": ["मत करो"],
        "notes": "Negative imperative 'जन करा'"
    },
    {
        "id": "PROHIB-03",
        "category": "Prohibition & Negation",
        "hindi": "झूठ मत बोलो।",
        "gold_garhwali": "कूड जन बोला।",
        "key_checks": ["जन", "कूड|कूड़"],
        "leak_checks": ["मत बोलो", "झूठ"],
        "notes": "'कूड' (lie) + 'जन बोला'"
    },
    {
        "id": "PROHIB-04",
        "category": "Prohibition & Negation",
        "hindi": "उसे मत मारो।",
        "gold_garhwali": "वैतैं जन मारा।",
        "key_checks": ["जन", "वैतैं|व्वैतैं"],
        "leak_checks": ["मत मारो", "उसे"],
        "notes": "'वैतैं जन मारा'"
    },
    {
        "id": "PROHIB-05",
        "category": "Prohibition & Negation",
        "hindi": "गंदा पानी मत पियो।",
        "gold_garhwali": "गंदो पाणी जन प्यावा।",
        "key_checks": ["जन", "पाणी"],
        "leak_checks": ["मत पियो", "पानी"],
        "notes": "Adjective agreement 'गंदो' + 'जन प्यावा'"
    },
    {
        "id": "NEG-01",
        "category": "Prohibition & Negation",
        "hindi": "मैं यह बात नहीं जानता।",
        "gold_garhwali": "मी या बात नि जाण्दु।",
        "key_checks": ["नि", "जाण्दु|जाणदु", "मी"],
        "leak_checks": ["नहीं जानता", "मैं"],
        "notes": "Declarative negation 'नि' preceding verb"
    },
    {
        "id": "NEG-02",
        "category": "Prohibition & Negation",
        "hindi": "वह कल स्कूल नहीं गया।",
        "gold_garhwali": "वो ब्याळ स्कूल नि गे।",
        "key_checks": ["नि", "गे", "ब्याळ|ब्याल"],
        "leak_checks": ["नहीं गया", "कल स्कूल"],
        "notes": "Past negative with 'नि गे'"
    },
    {
        "id": "NEG-03",
        "category": "Prohibition & Negation",
        "hindi": "हमारे पास पैसे नहीं हैं।",
        "gold_garhwali": "हमा दगड़ि टका नि छन।",
        "key_checks": ["नि छन", "टका|रुप्या"],
        "leak_checks": ["नहीं हैं"],
        "notes": "Negative existential 'नि छन'"
    },
    {
        "id": "NEG-04",
        "category": "Prohibition & Negation",
        "hindi": "आज बारिश नहीं होगी।",
        "gold_garhwali": "आजि बरखा नि होली।",
        "key_checks": ["नि", "बरखा|बर्ख", "आजि"],
        "leak_checks": ["नहीं होगी", "बारिश"],
        "notes": "Weather noun 'बरखा' + future negative 'नि होली'"
    },
    {
        "id": "NEG-05",
        "category": "Prohibition & Negation",
        "hindi": "उसे भूख नहीं लगी है।",
        "gold_garhwali": "वैतैं भूख नि लगि।",
        "key_checks": ["नि", "वैतैं|व्वैतैं"],
        "leak_checks": ["नहीं लगी"],
        "notes": "Sensory predicate negation"
    },

    # -------------------------------------------------------------
    # 5. INNER HINDI LEXICAL LEAKAGE (10 items)
    # -------------------------------------------------------------
    {
        "id": "LEX-01",
        "category": "Inner Lexical Substitution",
        "hindi": "यह रास्ता बहुत खराब है।",
        "gold_garhwali": "यो बाट भौत खराब च।",
        "key_checks": ["बाट|बाटो"],
        "leak_checks": ["रास्ता"],
        "notes": "Core noun 'बाट' (path/road)"
    },
    {
        "id": "LEX-02",
        "category": "Inner Lexical Substitution",
        "hindi": "घर के बाहर ठंड है।",
        "gold_garhwali": "घर का भैर ठंड च।",
        "key_checks": ["भैर"],
        "leak_checks": ["बाहर"],
        "notes": "Spatial adverb 'भैर' (outside)"
    },
    {
        "id": "LEX-03",
        "category": "Inner Lexical Substitution",
        "hindi": "कमरे के अंदर आओ।",
        "gold_garhwali": "कमरा भितर आवा।",
        "key_checks": ["भितर"],
        "leak_checks": ["अंदर"],
        "notes": "Spatial adverb 'भितर' (inside)"
    },
    {
        "id": "LEX-04",
        "category": "Inner Lexical Substitution",
        "hindi": "यहाँ बैठो और पानी पियो।",
        "gold_garhwali": "यख बैठा अर पाणी प्यावा।",
        "key_checks": ["यख", "पाणी", "अर"],
        "leak_checks": ["यहाँ", "पानी", "और"],
        "notes": "Locative 'यख', conjunction 'अर', noun 'पाणी'"
    },
    {
        "id": "LEX-05",
        "category": "Inner Lexical Substitution",
        "hindi": "कल बहुत तेज हवा चल रही थी।",
        "gold_garhwali": "ब्याळ भौत तेज हवा/त्वाण चलणी छै।",
        "key_checks": ["ब्याळ|ब्याल", "छै|थी"],
        "leak_checks": [],
        "notes": "Yesterday adverb 'ब्याळ', past feminine copula 'छै'"
    },
    {
        "id": "LEX-06",
        "category": "Inner Lexical Substitution",
        "hindi": "लड़का खेत में काम कर रहा है।",
        "gold_garhwali": "नौन्याळ डोखरा मा काम करणु च।",
        "key_checks": ["नौन्याळ|नौना|लौड़ा", "डोखरा|खेत"],
        "leak_checks": ["लड़का"],
        "notes": "Garhwali noun 'नौन्याळ'/'नौना' for boy, 'डोखरा' for field"
    },
    {
        "id": "LEX-07",
        "category": "Inner Lexical Substitution",
        "hindi": "लड़की पानी भरने गई है।",
        "gold_garhwali": "नौनी पाणी भरणा गे च।",
        "key_checks": ["नौनी", "पाणी"],
        "leak_checks": ["लड़की", "पानी"],
        "notes": "'नौनी' (girl) + 'पाणी'"
    },
    {
        "id": "LEX-08",
        "category": "Inner Lexical Substitution",
        "hindi": "मेरी माँ खाना बना रही है।",
        "gold_garhwali": "मेरी बौजी खाणा बणाणी च।",
        "key_checks": ["बौजी|माँ|माता"],
        "leak_checks": [],
        "notes": "Kinship term 'बौजी'"
    },
    {
        "id": "LEX-09",
        "category": "Inner Lexical Substitution",
        "hindi": "पिताजी जंगल से लकड़ी ला रहे हैं।",
        "gold_garhwali": "बुबा जंगल बटि लाकुड़ ल्याणा छन।",
        "key_checks": ["बुबा|बाबाजी", "लाकुड़|लकड़ी", "बटि"],
        "leak_checks": ["पिताजी"],
        "notes": "Kinship 'बुबा', noun 'लाकुड़', ablative 'बटि'"
    },
    {
        "id": "LEX-10",
        "category": "Inner Lexical Substitution",
        "hindi": "मेरी आँख में कुछ गिर गया।",
        "gold_garhwali": "म्यरी आँखि मा कुछ झड़ि गे।",
        "key_checks": ["आँखि|आँखी"],
        "leak_checks": ["मेरी आँख"],
        "notes": "Garhwali anatomical noun 'आँखि'"
    },

    # -------------------------------------------------------------
    # 6. HABITUAL ASPECT & VERBAL MORPHOLOGY (8 items)
    # -------------------------------------------------------------
    {
        "id": "HAB-01",
        "category": "Habitual & Verb Morphology",
        "hindi": "सूरज पूर्व से निकलता है।",
        "gold_garhwali": "घाम पूर्व बटि उग्गद।",
        "key_checks": ["उग्गद|निकलद", "घाम|सूरज"],
        "leak_checks": ["निकलता है"],
        "notes": "Habitual present terminates in -द; 'घाम' is sun/sunlight"
    },
    {
        "id": "HAB-02",
        "category": "Habitual & Verb Morphology",
        "hindi": "नदी नीचे की ओर बहती है।",
        "gold_garhwali": "गाड़ उन्यार बग्गदि।",
        "key_checks": ["बग्गदि|बहदि|बगदि"],
        "leak_checks": ["बहती है"],
        "notes": "Habitual feminine 'बग्गदि', stream 'गाड़'"
    },
    {
        "id": "HAB-03",
        "category": "Habitual & Verb Morphology",
        "hindi": "वह रोज़ सुबह मंदिर जाता है।",
        "gold_garhwali": "वो रोज ब्याळि मंदर जांद।",
        "key_checks": ["जांद|जांदु"],
        "leak_checks": ["जाता है"],
        "notes": "Habitual masculine verb 'जांद'"
    },
    {
        "id": "HAB-04",
        "category": "Habitual & Verb Morphology",
        "hindi": "चिड़ियाँ घोंसले में रहती हैं।",
        "gold_garhwali": "चिड़ियां कुड़ मा रौंदिन।",
        "key_checks": ["रौंदिन|रौंदी"],
        "leak_checks": ["रहती हैं"],
        "notes": "Habitual 3rd plural feminine 'रौंदिन'"
    },
    {
        "id": "HAB-05",
        "category": "Habitual & Verb Morphology",
        "hindi": "गाय मीठा दूध देती है।",
        "gold_garhwali": "गौ मीठो दूध देदि।",
        "key_checks": ["देदि|दिन्द"],
        "leak_checks": ["देती है"],
        "notes": "Habitual feminine verb 'देदि'"
    },
    {
        "id": "HAB-06",
        "category": "Habitual & Verb Morphology",
        "hindi": "बच्चे शाम को खेलते हैं।",
        "gold_garhwali": "नौना ब्याखुलि खेलदान।",
        "key_checks": ["खेलदान|खेलदा"],
        "leak_checks": ["खेलते हैं"],
        "notes": "Habitual plural masculine 'खेलदान'"
    },
    {
        "id": "HAB-07",
        "category": "Habitual & Verb Morphology",
        "hindi": "तुम कब उठते हो?",
        "gold_garhwali": "तुम कब उठदा?",
        "key_checks": ["उठदा|उठदी"],
        "leak_checks": ["उठते हो"],
        "notes": "Habitual 2nd person plural 'उठदा'"
    },
    {
        "id": "HAB-08",
        "category": "Habitual & Verb Morphology",
        "hindi": "पहाड़ों में बहुत बर्फ पड़ती है।",
        "gold_garhwali": "पहाड़ों मा भौत हिंउ पड़दि।",
        "key_checks": ["हिंउ|हिम|बरफ", "पड़दि|पड़दी"],
        "leak_checks": ["पड़ती है"],
        "notes": "Snow noun 'हिंउ', verb 'पड़दि'"
    }
]

def call_translate(text: str) -> dict:
    url = "http://localhost:8000/v1/translate"
    payload = json.dumps({
        "text": text,
        "source_lang": "hi",
        "target_lang": "gbm"
    }).encode("utf-8")
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            latency = (time.perf_counter() - t0) * 1000
            data["latency_ms"] = round(latency, 2)
            return data
    except Exception as e:
        return {"error": str(e), "translation": ""}

def evaluate_test_suite():
    results = []
    category_summary = {}

    print(f"Executing {len(TEST_CASES)} Edge-Case Stress Tests against V3 model...")
    print("=" * 80)

    for tc in TEST_CASES:
        res = call_translate(tc["hindi"])
        pred = res.get("translation", "").strip()

        key_hits = []
        for pat in tc["key_checks"]:
            if re.search(pat, pred, flags=re.IGNORECASE):
                key_hits.append(pat)

        leak_hits = []
        for pat in tc["leak_checks"]:
            if re.search(pat, pred, flags=re.IGNORECASE):
                leak_hits.append(pat)

        copula_flag = False
        if tc["category"] == "Habitual & Verb Morphology" and pred.endswith("च।"):
            copula_flag = True

        passed = (len(key_hits) > 0) and (len(leak_hits) == 0) and (not copula_flag)
        partial = (len(key_hits) > 0) or (len(leak_hits) == 0)

        status = "PASS" if passed else ("PARTIAL" if partial else "FAIL")

        item_result = {
            "id": tc["id"],
            "category": tc["category"],
            "hindi": tc["hindi"],
            "predicted_garhwali": pred,
            "gold_garhwali": tc["gold_garhwali"],
            "key_hits": key_hits,
            "missing_keys": [k for k in tc["key_checks"] if k not in key_hits],
            "leak_hits": leak_hits,
            "redundant_copula": copula_flag,
            "status": status,
            "notes": tc["notes"],
            "latency_ms": res.get("latency_ms", 0)
        }
        results.append(item_result)

        cat = tc["category"]
        if cat not in category_summary:
            category_summary[cat] = {"total": 0, "pass": 0, "partial": 0, "fail": 0}
        category_summary[cat]["total"] += 1
        category_summary[cat][status.lower()] += 1

        print(f"[{tc['id']}] ({status})")
        print(f"  HI:   {tc['hindi']}")
        print(f"  PRED: {pred}")
        print(f"  GOLD: {tc['gold_garhwali']}")
        if leak_hits:
            print(f"  LEAK: {leak_hits}")
        print("-" * 80)

    total = len(results)
    passes = sum(1 for r in results if r["status"] == "PASS")
    partials = sum(1 for r in results if r["status"] == "PARTIAL")
    fails = sum(1 for r in results if r["status"] == "FAIL")

    final_report = {
        "timestamp": datetime.now().isoformat(),
        "model_under_test": "outputs/mt5-small-v3-gold-expansion/best",
        "total_cases": total,
        "pass_count": passes,
        "partial_count": partials,
        "fail_count": fails,
        "pass_rate_pct": round(passes / total * 100, 2),
        "category_summary": category_summary,
        "results": results
    }

    json_path = "/home/vineet/Desktop/Garhwali MT model/v4_preparation/stress_tests/v3_edge_case_stress_test.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(final_report, f, ensure_ascii=False, indent=2)
    print(f"\nSaved raw results to {json_path}")

    return final_report

if __name__ == "__main__":
    evaluate_test_suite()
