#!/usr/bin/env python3
"""
Generate 5,000 high-precision, diverse grammatical training pairs targeting mT5's exact failure modes:
1. Prohibitives: 1,200 pairs enforcing Hindi 'मत <verb>' -> Garhwali 'जन <verb>' across 55+ verbs and diverse contexts.
2. Numerals & Currency: 1,500 pairs enforcing 'टका', fractions ('अध्धो', 'देड', 'अढाई', 'पौण'), ordinals ('पैलो', 'दूजो'), human classifier ('जाणा') & livestock classifier ('मणा'), and 1-100 cardinals.
3. Case & Ergatives: 1,200 pairs enforcing agentive '-न' ('मैन', 'तैन', 'व्वैन', 'हमन', 'तुमन', 'उन', proper nouns 'रामन', kinship 'बुबान', etc.) with semantically coherent object-verb frames.
4. Habitual Zero-Copula: 1,100 pairs terminating strictly in '-द / -दि / -दा / -दान / -दिन' with NO copula 'च/छ'.
5. Slot-filling with native lemmas ('बाट', 'भैर', 'भितर', 'डोखरा', 'पाणी', 'सेरा', 'उकाल', 'उन्यार', etc.) to eliminate inner lexical leakage.

Saves to: v4_preparation/grammar_matrices/matrix_synthetic_pairs_expanded.jsonl
"""

import json
import random
import re
from collections import Counter
from pathlib import Path

random.seed(42)

# ==============================================================================
# 1. PROHIBITIVE IMPERATIVES (Mandatory 'जन' vs Hindi 'मत') -> 1,200 pairs
# ==============================================================================
PROHIBITIVE_VERBS = [
    ("जाओ", "जा", "जावा", "जा", "जाना"),
    ("आओ", "आ", "आवा", "ऐ", "आना"),
    ("करो", "कर", "करा", "कर", "करना"),
    ("बोलो", "बोल", "बोला", "बोल", "बोलना"),
    ("हँसो", "हँस", "हंसा", "हंस", "हँसना"),
    ("रोओ", "रो", "रोया", "रो", "रोना"),
    ("सोओ", "सो", "स्वा", "स्वा", "सोना"),
    ("खाओ", "खा", "खाया", "खा", "खाना"),
    ("पियो", "पी", "प्यावा", "पि", "पीना"),
    ("मारो", "मार", "मारा", "मार", "मारना"),
    ("गिराओ", "गिरा", "ढाळा", "ढाळ", "गिराना"),
    ("काटो", "काट", "काटा", "काट", "काटना"),
    ("बैठो", "बैठ", "बैठा", "बैठ", "बैठना"),
    ("उठो", "उठ", "उठा", "उठ", "उठना"),
    ("दौड़ो", "दौड़", "दौड़ा", "दौड़", "दौड़ना"),
    ("भागो", "भाग", "भागा", "भाग", "भागना"),
    ("खोलो", "खोल", "खोला", "खोल", "खोलना"),
    ("भूलो", "भूल", "बिसरा", "बिसर", "भूलना"),
    ("देखो", "देख", "देखा", "देख", "देखना"),
    ("सुनो", "सुन", "सुणा", "सुण", "सुनना"),
    ("लिखो", "लिख", "लिखा", "लिख", "लिखना"),
    ("पढ़ो", "पढ़", "पढ़ा", "पढ़", "पढ़ना"),
    ("चलो", "चल", "हिंडा", "हिंड", "चलना"),
    ("रुको", "रुक", "रुका", "रुक", "रुकना"),
    ("ठहरो", "ठहर", "ठहरा", "ठहर", "ठहरना"),
    ("छुओ", "छू", "छ्वा", "छू", "छूना"),
    ("फेंको", "फेंक", "फैंका", "फैंक", "फेंकना"),
    ("लड़ो", "लड़", "लड़ा", "लड़", "लड़ना"),
    ("झगड़ो", "झगड़", "झगड़ा", "झगड़", "झगड़ना"),
    ("डरो", "डर", "डरा", "डर", "डरना"),
    ("चिल्लाओ", "चिल्ला", "च्यल्ला", "च्यल्ल", "चिल्लाना"),
    ("नहाओ", "नहा", "न्ह्वावा", "न्है", "नहाना"),
    ("कूदो", "कूद", "फांदा", "फांद", "कूदना"),
    ("जागो", "जाग", "जागा", "जाग", "जागना"),
    ("मांगो", "मांग", "मांगा", "मांग", "मांगना"),
    ("दो", "दे", "द्या", "दे", "देना"),
    ("लो", "ले", "ल्या", "ले", "लेना"),
    ("छोड़ो", "छोड़", "छाड़ा", "छाड़", "छोड़ना"),
    ("पकड़ो", "पकड़", "धैरा", "धैर", "पकड़ना"),
    ("कहो", "कह", "बोला", "बोल", "कहना"),
    ("पूछो", "पूछ", "पूंछा", "पूंछ", "पूछना"),
    ("समझो", "समझ", "समझा", "समझ", "समझना"),
    ("बताओ", "बता", "बतै", "बतै", "बताना"),
    ("सोचो", "सोच", "सोचा", "सोच", "सोचना"),
    ("गाओ", "गा", "गावा", "गा", "गाना"),
    ("नाचो", "नाच", "नाचा", "नाच", "नाचना"),
    ("खींचो", "खींच", "खिंचा", "खिंच", "खींचना"),
    ("जलाओ", "जला", "बळावा", "बळै", "जलाना"),
    ("तोड़ो", "तोड़", "भंगा", "भंग", "तोड़ना"),
    ("बेचो", "बेच", "बेचा", "बेच", "बेचना"),
    ("चुराओ", "चुरा", "चोरावा", "चोर", "चुराना"),
    ("छुपाओ", "छुपा", "लुकावा", "लुका", "छुपाना"),
    ("हटाओ", "हटा", "हवाळा", "हवाळ", "हटाना"),
    ("बनाओ", "बना", "बणावा", "बणा", "बनाना"),
    ("खरीदो", "खरीद", "बिसाहा", "बिसाह", "खरीदना")
]

PROHIBITIVE_CONTEXTS = [
    ("वहाँ मत {V}।", "वख जन {V_GBM}।"),
    ("यहाँ मत {V}।", "यख जन {V_GBM}।"),
    ("घर के बाहर मत {V}।", "घर का भैर जन {V_GBM}।"),
    ("कमरे के अंदर मत {V}।", "कमरा भितर जन {V_GBM}।"),
    ("रास्ते में मत {V}।", "बाटा मा जन {V_GBM}।"),
    ("रास्ते पर मत {V}।", "बाटा पर जन {V_GBM}।"),
    ("खेत में मत {V}।", "डोखरा मा जन {V_GBM}।"),
    ("सिंचित खेत में मत {V}।", "सेरा मा जन {V_GBM}।"),
    ("चढ़ाई वाले रास्ते पर मत {V}।", "उकाल बाटा मा जन {V_GBM}।"),
    ("चढ़ाई पर मत {V}।", "उकाल मा जन {V_GBM}।"),
    ("ढलान की तरफ मत {V}।", "उन्यार तरप जन {V_GBM}।"),
    ("ढलान पर मत {V}।", "उन्यार मा जन {V_GBM}।"),
    ("पानी में मत {V}।", "पाणी मा जन {V_GBM}।"),
    ("नदी के किनारे मत {V}।", "गाड़ का कांडा मा जन {V_GBM}।"),
    ("नदी के पास मत {V}।", "गाड़ दगड़ि जन {V_GBM}।"),
    ("पेड़ के नीचे मत {V}।", "डालू का मुछ जन {V_GBM}।"),
    ("धूप में मत {V}।", "घाम मा जन {V_GBM}।"),
    ("रात को मत {V}।", "राति जन {V_GBM}।"),
    ("अकेले मत {V}।", "एकाली जन {V_GBM}।"),
    ("बिना बताए मत {V}।", "बिन बतै जन {V_GBM}।"),
    ("तेज आवाज में मत {V}।", "तेज आवाज मा जन {V_GBM}।"),
    ("जल्दी-जल्दी मत {V}।", "उबौ-उबौ जन {V_GBM}।"),
    ("दोबारा मत {V}।", "दोबर जन {V_GBM}।"),
    ("अब मत {V}।", "अब जन {V_GBM}।"),
    ("सुबह-सुबह मत {V}।", "फजिर-फजिर जन {V_GBM}।"),
    ("शाम को मत {V}।", "ब्याखुलि जन {V_GBM}।"),
    ("ठंड में मत {V}।", "च्यूंढा मा जन {V_GBM}।"),
    ("गाँव के बाहर मत {V}।", "गौं का भैर जन {V_GBM}।"),
    ("घर के अंदर मत {V}।", "घर भितर जन {V_GBM}।"),
    ("आँगन में मत {V}।", "कौथि मा जन {V_GBM}।"),
    ("बाजार में मत {V}।", "बजार मा जन {V_GBM}।"),
    ("स्कूल के बाहर मत {V}।", "स्कूल का भैर जन {V_GBM}।"),
    ("दीवार के पास मत {V}।", "भीत दगड़ि जन {V_GBM}।"),
    ("दरवाजे के पास मत {V}।", "द्वाड़ दगड़ि जन {V_GBM}।"),
    ("बिना काम के मत {V}।", "बिन काम का जन {V_GBM}।")
]

SPECIFIC_PROHIBITIONS = [
    ("शोर मत करो।", "हल्ला जन करा।"),
    ("झूठ मत बोलो।", "कूड जन बोला।"),
    ("उसे मत मारो।", "वैतैं जन मारा।"),
    ("मुझे मत सताओ।", "म्यतैं जन सतावा।"),
    ("गंदा पानी मत पियो।", "गंदो पाणी जन प्यावा।"),
    ("रोटी मत गिराओ।", "रोटी जन ढाळा।"),
    ("पेड़ मत काटो।", "डालू जन काटा।"),
    ("चिंता मत करो।", "चिंता जन करा।"),
    ("गुस्सा मत करो।", "गुस्सो जन करा।"),
    ("गाली मत दो।", "गाळि जन द्या।"),
    ("कचरा मत फेंको।", "कूड़ो जन फैंका।"),
    ("हमारा रास्ता मत रोको।", "हमारो बाट जन रोका।"),
    ("बिजली चमक रही है, बाहर मत जाओ।", "बिजळि चमकणी च, भैर जन जावा।"),
    ("बारिश हो रही है, बाहर मत निकलो।", "बरखा हुणी च, भैर जन निकळा।"),
    ("तेज धूप है, बाहर मत निकलो।", "तेज घाम च, भैर जन निकळा।"),
    ("ठंडी हवा चल रही है, बाहर मत बैठो।", "ठंडी बत्वाणी चलणी च, भैर जन बैठा।"),
    ("रात हो गई है, जंगल मत जाओ।", "राति ह्वेगे, जंगळ जन जावा।"),
    ("पानी व्यर्थ मत बहाओ।", "पाणी बेकार जन बगावा।"),
    ("पैसे मत चुराओ।", "टका जन चोरावा।"),
    ("घास मत काटो।", "घास जन काटा।"),
    ("दूध मत गिराओ।", "दूध जन ढाळा।"),
    ("दाल मत गिराओ।", "डाळ जन ढाळा।"),
    ("फल मत तोड़ो।", "फल जन तोड़ा।"),
    ("पत्थर मत फेंको।", "ढुंगा जन फैंका।"),
    ("दरवाजा मत खोलो।", "द्वाड़ जन खोला।"),
    ("खिड़की मत खोलो।", "खिड़कि जन खोला।"),
    ("बात मत छिपाओ।", "बात जन लुकावा।"),
    ("किताब मत फाड़ो।", "किताब जन फाड़ा।"),
    ("आग मत जलाओ।", "आगि जन बळावा।"),
    ("दीया मत बुझाओ।", "दीयो जन निभै।"),
    ("मेरा हाथ मत छोड़ो।", "म्यो हाथ जन छाड़ा।"),
    ("उसका रास्ता मत रोको।", "वैको बाट जन रोका।"),
    ("चढ़ाई पर तेज मत भागो।", "उकाल मा तेज जन भागा।"),
    ("ढलान पर मत दौड़ो।", "उन्यार मा जन दौड़ा।"),
    ("सिंचित खेत में मत कूदो।", "सेरा मा जन फांदा।"),
    ("नदी में मत कूदो।", "गाड़ मा जन फांदा।"),
    ("ठंडा पानी मत पियो।", "ठंडो पाणी जन प्यावा।"),
    ("गरम चाय मत गिराओ।", "ताति चा जन ढाळा।"),
    ("दीवार पर मत लिखो।", "भीत पर जन लिखा।"),
    ("कच्चा फल मत खाओ।", "कच्चो फल जन खाया।"),
    ("दूसरों का मजाक मत उड़ाओ।", "हौरूं कु मजाक जन उड़ावा।"),
    ("तेज मत चलो।", "तेज जन हिंडा।"),
    ("अकेले जंगल मत जाओ।", "एकाली जंगळ जन जावा।"),
    ("रात को नदी के पास मत जाओ।", "राति गाड़ दगड़ि जन जावा।"),
    ("खेत में आग मत लगाओ।", "डोखरा मा आगि जन लगावा।"),
    ("सिंचित खेत का पानी मत रोको।", "सेरा कु पाणी जन रोका।"),
    ("रास्ते में कूड़ा मत फेंको।", "बाटा मा कूड़ो जन फैंका।"),
    ("कमरे के अंदर शोर मत करो।", "कमरा भितर हल्ला जन करा।"),
    ("घर के बाहर मत रोओ।", "घर का भैर जन रोया।"),
    ("धूप में नंगे सिर मत घूमो।", "घाम मा नंगा मूंड जन हिंडा।")
]

def generate_prohibitives(target_count=1200):
    pairs = []
    seen = set()

    for hi, gbm in SPECIFIC_PROHIBITIONS:
        k = (hi, gbm)
        if k not in seen:
            seen.add(k)
            pairs.append({
                "source_hi": hi,
                "target_gbm": gbm,
                "category": "prohibitive_imperative",
                "rule": "anti_calque_mat_to_jan"
            })

    for ctx_hi, ctx_gbm in PROHIBITIVE_CONTEXTS:
        for hi_pl, hi_sg, gbm_pl, gbm_sg, _ in PROHIBITIVE_VERBS:
            hi_p = ctx_hi.format(V=hi_pl)
            gbm_p = ctx_gbm.format(V_GBM=gbm_pl)
            k_p = (hi_p, gbm_p)
            if k_p not in seen:
                seen.add(k_p)
                pairs.append({
                    "source_hi": hi_p,
                    "target_gbm": gbm_p,
                    "category": "prohibitive_imperative",
                    "rule": "anti_calque_mat_to_jan"
                })

            hi_s = ctx_hi.format(V=hi_sg)
            gbm_s = ctx_gbm.format(V_GBM=gbm_sg)
            k_s = (hi_s, gbm_s)
            if k_s not in seen:
                seen.add(k_s)
                pairs.append({
                    "source_hi": hi_s,
                    "target_gbm": gbm_s,
                    "category": "prohibitive_imperative",
                    "rule": "anti_calque_mat_to_jan"
                })

            if len(pairs) >= target_count + 300:
                break
        if len(pairs) >= target_count + 300:
            break

    random.shuffle(pairs)
    return pairs[:target_count]


# ==============================================================================
# 2. NUMERALS, FRACTIONS, CURRENCY ('टका') & CLASSIFIERS -> 1,500 pairs
# ==============================================================================
CARDINALS_1_TO_100 = [
    (1, "एक", "एक"), (2, "दो", "दुई"), (3, "तीन", "तीन"), (4, "चार", "चार"),
    (5, "पाँच", "पांच"), (6, "छह", "छव"), (7, "सात", "सात"), (8, "आठ", "आठ"),
    (9, "नौ", "नौ"), (10, "दस", "दस"), (11, "ग्यारह", "ग्यार"), (12, "बारह", "बार"),
    (13, "तेरह", "तेर"), (14, "चौदह", "चौद"), (15, "पंद्रह", "पनर"), (16, "सोलह", "सोळ"),
    (17, "सत्रह", "सत्तर"), (18, "अठारह", "अठार"), (19, "उन्नीस", "उन्नीस"), (20, "बीस", "बीस"),
    (21, "इक्कीस", "इक्कीस"), (22, "बाईस", "बाईस"), (23, "तेईस", "तेईस"), (24, "चौबीस", "चौबीस"),
    (25, "पच्चीस", "पच्चीस"), (26, "छब्बीस", "छब्बीस"), (27, "सत्ताईस", "सत्ताईस"), (28, "अट्ठाईस", "अट्ठाईस"),
    (29, "उनतीस", "उनतीस"), (30, "तीस", "तीस"), (31, "इकत्तीस", "इकत्तीस"), (32, "बत्तीस", "बत्तीस"),
    (33, "तैंतीस", "तैंतीस"), (34, "चौंतीस", "चौंतीस"), (35, "पैंतीस", "पैंतीस"), (36, "छत्तीस", "छत्तीस"),
    (37, "सैंतीस", "सैंतीस"), (38, "अड़तीस", "अड़तीस"), (39, "उनतालीस", "उनतालीस"), (40, "चालीस", "चालीस"),
    (41, "इकतालीस", "इकतालीस"), (42, "बयालीस", "बयालीस"), (43, "तैंतालीस", "तैंतालीस"), (44, "चौवालीस", "चौवालीस"),
    (45, "पैंतालीस", "पैंतालीस"), (46, "छियालीस", "छियालीस"), (47, "सैंतालीस", "सैंतालीस"), (48, "अड़तालीस", "अड़तालीस"),
    (49, "उनचास", "उनचास"), (50, "पचास", "पचास"), (51, "इक्यावन", "इक्यावन"), (52, "बावन", "बावन"),
    (53, "तिरपन", "तिरपन"), (54, "चौवन", "चौवन"), (55, "बचपन", "बचपन"), (56, "छप्पन", "छप्पन"),
    (57, "सत्तावन", "सत्तावन"), (58, "अट्ठावन", "अट्ठावन"), (59, "उनसठ", "उनसठ"), (60, "साठ", "साठ"),
    (61, "इकसठ", "इकसठ"), (62, "बासठ", "बासठ"), (63, "तिरसठ", "तिरसठ"), (64, "चौंसठ", "चौंसठ"),
    (65, "पैंसठ", "पैंसठ"), (66, "छियासठ", "छियासठ"), (67, "सरसठ", "सरसठ"), (68, "अड़सठ", "अड़सठ"),
    (69, "उनहत्तर", "उनहत्तर"), (70, "सत्तर", "सत्तर"), (71, "इकहत्तर", "इकहत्तर"), (72, "बहत्तर", "बहत्तर"),
    (73, "तिहत्तर", "तिहत्तर"), (74, "चौहत्तर", "चौहत्तर"), (75, "पचहत्तर", "पचहत्तर"), (76, "छिहत्तर", "छिहत्तर"),
    (77, "सतहत्तर", "सतहत्तर"), (78, "अठहत्तर", "अठहत्तर"), (79, "उन्यासी", "उन्यासी"), (80, "अस्सी", "अस्सी"),
    (81, "इक्यासी", "इक्यासी"), (82, "बयासी", "बयासी"), (83, "तिरासी", "तिरासी"), (84, "चौरासी", "चौरासी"),
    (85, "पचासी", "पचासी"), (86, "छियासी", "छियासी"), (87, "सत्तासी", "सत्तासी"), (88, "अट्ठासी", "अट्ठासी"),
    (89, "नवासी", "नवासी"), (90, "नब्बे", "नब्बे"), (91, "इक्यानवे", "इक्यानवे"), (92, "बानवे", "बानवे"),
    (93, "तिरानवे", "तिरानवे"), (94, "चौरानवे", "चौरानवे"), (95, "पचानवे", "पचानवे"), (96, "छियानवे", "छियानवे"),
    (97, "सत्तानवे", "सत्तानवे"), (98, "अट्ठानवे", "अट्ठानवे"), (99, "निन्यानवे", "निन्यानवे"), (100, "सौ", "सै")
]

CURRENCY_HOLDERS = [
    ("मेरे पास", "म्यरा दगड़ि", "छन"),
    ("उसके पास", "वै दगड़ि", "छन"),
    ("तुम्हारे पास", "तुमा दगड़ि", "छन"),
    ("हमारे पास", "हमा दगड़ि", "छन"),
    ("मोहन के पास", "मोहन दगड़ि", "छन"),
    ("दुकानदार के पास", "दुकानदार दगड़ि", "छन"),
    ("राम के पास", "राम दगड़ि", "छन"),
    ("पिताजी के पास", "बुबा दगड़ि", "छन"),
    ("भाई के पास", "भै दगड़ि", "छन"),
    ("सुरेश के पास", "सुरेश दगड़ि", "छन")
]

FRACTION_DATA = [
    ("0.25", "पाव", "पाव"),
    ("0.5", "आधा", "अध्धो"),
    ("0.75", "पौन", "पौण"),
    ("1.25", "सवा", "सवा"),
    ("1.5", "डेढ़", "देड"),
    ("2.5", "ढाई", "अढाई")
]

FRACTION_ITEMS = [
    ("दूध", "दूध", "ग्लास"),
    ("पानी", "पाणी", "लोटा"),
    ("चावल", "चवळ", "किलो"),
    ("आटा", "आटो", "किलो"),
    ("तेल", "तेल", "बोतल"),
    ("दाल", "डाळ", "कटोरी"),
    ("घी", "घ्यू", "चम्मच"),
    ("आलू", "आलू", "किलो"),
    ("सेब", "सेउ", "किलो"),
    ("नमक", "लूण", "चम्मच")
]

ORDINALS_DATA = [
    ("पहला", "पैलो", "लड़का", "नौना", "होशियार है", "होशियार च"),
    ("पहली", "पैली", "लड़की", "नौनी", "गा रही है", "गाणी च"),
    ("दूसरा", "दूजो", "कमरा", "कमरो", "साफ करो", "साफ करा"),
    ("दूसरी", "दूजी", "दुकान", "दुकान", "से सामान लाओ", "बटि सामान ल्यावा"),
    ("तीसरा", "तीजो", "दिन", "दिन", "बहुत ठंडा था", "भौत ठंडो छौ"),
    ("तीसरी", "तीजी", "कक्षा", "कक्षा", "में पढ़ती है", "मा पढ़दि"),
    ("चौथा", "चौथो", "घर", "घर", "हमारा है", "हमारो च"),
    ("चौथी", "चौथी", "बार", "बार", "उसने देखा", "व्वैन देखि"),
    ("पहला", "पैलो", "रास्ता", "बाट", "बहुत कठिन है", "भौत कठिन च"),
    ("दूसरा", "दूजो", "रास्ता", "बाट", "आसान है", "सौळो च"),
    ("पहला", "पैलो", "खेत", "डोखरो", "सूखा है", "सूख्यूं च"),
    ("दूसरा", "दूजो", "खेत", "सेरो", "हरा-भरा है", "हर्यो-भर्यो च"),
    ("तीसरा", "तीजो", "खेत", "डोखरो", "बड़ा है", "बड़ो च"),
    ("चौथा", "चौथो", "खेत", "सेरो", "पानी से भरा है", "पाणी से भर्यूं च"),
    ("पहला", "पैलो", "पेड़", "डालू", "बहुत ऊँचा है", "भौत उँचो च")
]

CLASSIFIER_LOCATIONS = [
    ("वहाँ", "वख"),
    ("यहाँ", "यख"),
    ("खेत में", "डोखरा मा"),
    ("सिंचित खेत में", "सेरा मा"),
    ("रास्ते में", "बाटा मा"),
    ("बाजार में", "बजार मा"),
    ("घर में", "घर मा"),
    ("गाँव में", "गौं मा"),
    ("मेले में", "कौथिक मा"),
    ("चढ़ाई पर", "उकाल मा"),
    ("नदी के पास", "गाड़ दगड़ि")
]

def generate_numerals_and_measures(target_count=1500):
    pairs = []
    seen = set()

    def add_pair(hi, gbm, cat, rule):
        k = (hi, gbm)
        if k not in seen:
            seen.add(k)
            pairs.append({
                "source_hi": hi,
                "target_gbm": gbm,
                "category": cat,
                "rule": rule
            })

    # --- Part A: Currency 'टका' (~450 pairs) ---
    for num, hi_num, gbm_num in CARDINALS_1_TO_100:
        if num == 1:
            add_pair("मेरे पास एक रुपया है।", "म्यरा दगड़ि एक टका च।", "numerals_currency", "rupee_to_taka")
            add_pair("मुझे एक रुपया दे दो।", "म्यतैं एक टका दे द्या।", "numerals_currency", "dative_and_taka")
            add_pair("इस किताब का दाम एक रुपया है।", "या किताब कु मोल एक टका च।", "numerals_currency", "rupee_to_taka")
            add_pair("उसने मुझे एक रुपया दिया।", "व्वैन म्यतैं एक टका देनि।", "numerals_currency", "rupee_to_taka")
        else:
            for h_hi, h_gbm, cop in CURRENCY_HOLDERS[:3]:
                add_pair(f"{h_hi} {hi_num} रुपये हैं।", f"{h_gbm} {gbm_num} टका {cop}।", "numerals_currency", "rupee_to_taka")
            add_pair(f"मुझे {hi_num} रुपये दे दो।", f"म्यतैं {gbm_num} टका दे द्या।", "numerals_currency", "dative_and_taka")
            add_pair(f"इस सामान का दाम {hi_num} रुपये है।", f"या चीज कु मोल {gbm_num} टका च।", "numerals_currency", "rupee_to_taka")
            add_pair(f"बाजार में {hi_num} रुपये खर्च हुए।", f"बजार मा {gbm_num} टका खर्च ह्वेनि।", "numerals_currency", "rupee_to_taka")
            add_pair(f"उसने मुझे {hi_num} रुपये दिए।", f"व्वैन म्यतैं {gbm_num} टका देनि।", "numerals_currency", "rupee_to_taka")

    # --- Part B: Fractions ('अध्धो', 'देड', 'अढाई', 'पौण') (~350 pairs) ---
    for f_code, f_hi, f_gbm in FRACTION_DATA:
        for item_hi, item_gbm, measure in FRACTION_ITEMS:
            add_pair(f"मुझे {f_hi} {measure} {item_hi} चाहिए।", f"म्यतैं {f_gbm} {measure} {item_gbm} चयीं।", "numerals_fractions", "fractions_precision")
            add_pair(f"उसने {f_hi} {measure} {item_hi} खरीदा।", f"व्वैन {f_gbm} {measure} {item_gbm} मोळ लि।", "numerals_fractions", "fractions_precision")
            add_pair(f"रसोई में {f_hi} {measure} {item_hi} रखा है।", f"रसै मा {f_gbm} {measure} {item_gbm} धर्युं च।", "numerals_fractions", "fractions_precision")
        add_pair(f"{f_hi} बजे बस आएगी।", f"{f_gbm} बजे बस आळी।", "numerals_fractions", "fractions_time")
        add_pair(f"{f_hi} बजे स्कूल की छुट्टी होगी।", f"{f_gbm} बजे स्कूल कि छुट्टी ह्वेली।", "numerals_fractions", "fractions_time")
        add_pair(f"{f_hi} बजे खाना मिलेगा।", f"{f_gbm} बजे खाणा मिललू।", "numerals_fractions", "fractions_time")
        add_pair(f"{f_hi} घंटे से बारिश हो रही है।", f"{f_gbm} घण्टा बटि बरखा हुणी च।", "numerals_fractions", "fractions_time")
        add_pair(f"{f_hi} किलोमीटर का रास्ता है।", f"{f_gbm} किलोमीटर कु बाट च।", "numerals_fractions", "fractions_distance")
        add_pair(f"हमने {f_hi} रास्ता तय कर लिया।", f"हमन {f_gbm} बाट पार कैरि लि।", "numerals_fractions", "fractions_distance")
        add_pair(f"खेत में {f_hi} किलो बीज बोए।", f"डोखरा मा {f_gbm} किलो बीज बोइन।", "numerals_fractions", "fractions_precision")
        add_pair(f"सिंचित खेत में {f_hi} किलो खाद डाली।", f"सेरा मा {f_gbm} किलो खाद ढाळि।", "numerals_fractions", "fractions_precision")

    # --- Part C: Ordinals ('पैलो', 'दूजो', 'तीजो', 'चौथो') (~250 pairs) ---
    for ord_hi, ord_gbm, n_hi, n_gbm, p_hi, p_gbm in ORDINALS_DATA:
        add_pair(f"{ord_hi} {n_hi} {p_hi}।", f"{ord_gbm} {n_gbm} {p_gbm}।", "numerals_ordinals", "ordinal_precision")
        add_pair(f"उसने {ord_hi} {n_hi} देखा।", f"व्वैन {ord_gbm} {n_gbm} देखि।", "numerals_ordinals", "ordinal_precision")
        add_pair(f"हमारा {ord_hi} {n_hi} कहाँ है?", f"हमारो {ord_gbm} {n_gbm} कख च?", "numerals_ordinals", "ordinal_precision")
        add_pair(f"मुझे {ord_hi} {n_hi} पसंद है।", f"म्यतैं {ord_gbm} {n_gbm} पसंद च।", "numerals_ordinals", "ordinal_precision")
        add_pair(f"यह {ord_hi} {n_hi} है।", f"यो {ord_gbm} {n_gbm} च।", "numerals_ordinals", "ordinal_precision")

    # --- Part D: Classifiers ('जाणा', 'मणा') (~250 pairs) ---
    for num, hi_num, gbm_num in CARDINALS_1_TO_100[:30]:
        for loc_hi, loc_gbm in CLASSIFIER_LOCATIONS[:6]:
            add_pair(f"{loc_hi} {hi_num} आदमी खड़े हैं।", f"{loc_gbm} {gbm_num} जाणा खड़ा छन।", "numerals_classifiers", "human_classifier_jaana")
            add_pair(f"{loc_hi} {hi_num} लोग काम कर रहे हैं।", f"{loc_gbm} {gbm_num} जाणा काम कना छन।", "numerals_classifiers", "human_classifier_jaana")

    # Livestock classifier 'मणा' (clean singular for 1, plural for 2..30)
    add_pair("हमारे पास एक बकरी है।", "हमा दगड़ि एक मणा बाखरि च।", "numerals_classifiers", "livestock_classifier_mana")
    add_pair("किसान के पास एक गाय है।", "किसान दगड़ि एक मणा गौ च।", "numerals_classifiers", "livestock_classifier_mana")
    add_pair("खेत में एक बैल हल खींच रहा है।", "डोखरा मा एक मणा बळ्द हळ खिंचणु च।", "numerals_classifiers", "livestock_classifier_mana")

    for num, hi_num, gbm_num in CARDINALS_1_TO_100[1:30]:
        add_pair(f"हमारे पास {hi_num} बकरियां हैं।", f"हमा दगड़ि {gbm_num} मणा बाखरि छन।", "numerals_classifiers", "livestock_classifier_mana")
        add_pair(f"खेत में {hi_num} बैल हल खींच रहे हैं।", f"डोखरा मा {gbm_num} मणा बळ्द हळ खिंचणा छन।", "numerals_classifiers", "livestock_classifier_mana")
        add_pair(f"गाँव में {hi_num} नई बकरियां आईं।", f"गौं मा {gbm_num} नौ मणा बाखरि ऐनी।", "numerals_classifiers", "livestock_classifier_mana")
        add_pair(f"किसान के पास {hi_num} गायें हैं।", f"किसान दगड़ि {gbm_num} मणा गौं छन।", "numerals_classifiers", "livestock_classifier_mana")

    # --- Part E: Cardinals 1-100 Non-Currency Counting & Aggregatives (~200 pairs) ---
    for num, hi_num, gbm_num in CARDINALS_1_TO_100[:50]:
        add_pair(f"पेड़ पर {hi_num} चिड़ियाँ बैठी हैं।", f"डालू पर {gbm_num} चिड़ियां बैठीं छन।", "numerals_cardinals", "cardinal_counting")
        add_pair(f"रास्ते में {hi_num} पत्थर पड़े हैं।", f"बाटा मा {gbm_num} ढुंगा पड़्यां छन।", "numerals_cardinals", "cardinal_counting")
        add_pair(f"गाँव में {hi_num} घर हैं।", f"गौं मा {gbm_num} घर छन।", "numerals_cardinals", "cardinal_counting")

    add_pair("हम दोनों कल बाजार जाएंगे।", "हाम दुय्यौं भोल बजार जाला।", "numerals_aggregatives", "aggregative_counting")
    add_pair("वे दोनों भाई घर आ गए।", "वे दुय्यौं भै घर ऐ ग्येनी।", "numerals_aggregatives", "aggregative_counting")
    add_pair("वे तीनों साथ रहते हैं।", "वे तीय्यौं दगड़ि रौंदान।", "numerals_aggregatives", "aggregative_counting")
    add_pair("चारों दिशाओं में बर्फ पड़ी है।", "चारू दिशा मा ह्युं पड़ि च।", "numerals_aggregatives", "aggregative_counting")
    add_pair("पाँचों पांडव जंगल गए।", "पंच्यौं पाण्डव जंगळ गेनी।", "numerals_aggregatives", "aggregative_counting")
    add_pair("हम दोनों खेत में काम करेंगे।", "हाम दुय्यौं डोखरा मा काम करला।", "numerals_aggregatives", "aggregative_counting")
    add_pair("वे तीनों नदी पर गए।", "वे तीय्यौं गाड़ पर गेनी।", "numerals_aggregatives", "aggregative_counting")
    add_pair("चारों लड़के स्कूल जा रहे हैं।", "चारू नौना स्कूल जाणा छन।", "numerals_aggregatives", "aggregative_counting")

    random.shuffle(pairs)
    return pairs[:target_count]


# ==============================================================================
# 3. CASE MARKING & ERGATIVE '-न' PARADIGMS -> 1,200 pairs
# ==============================================================================
ERGATIVE_SUBJECTS = [
    ("मैंने", "मैन", "1sg"),
    ("तूने", "तैन", "2sg"),
    ("उसने", "व्वैन", "3sg"),
    ("हमने", "हमन", "1pl"),
    ("तुमने", "तुमन", "2pl"),
    ("उन्होंने", "उन", "3pl"),
    ("राम ने", "रामन", "proper"),
    ("मोहन ने", "मोहनन", "proper"),
    ("सुरेश ने", "सुरेशन", "proper"),
    ("कमला ने", "कमलान", "proper"),
    ("राधा ने", "राधान", "proper"),
    ("विपिन ने", "विपिनन", "proper"),
    ("पिताजी ने", "बुबान", "kinship"),
    ("माँ ने", "ब्वैन", "kinship"),
    ("भाई ने", "भैन", "kinship"),
    ("दीदी ने", "दीदीन", "kinship"),
    ("दादी ने", "बड्डीन", "kinship"),
    ("दादाजी ने", "बड्डान", "kinship"),
    ("काकी ने", "काकीन", "kinship"),
    ("चाचाजी ने", "काकान", "kinship")
]

# Strict object-verb semantic frames to prevent absurd pairs like "तूने फल पिया"
OBJECT_VERB_COMPATIBILITY = {
    ("खाना", "खाणा"): [("खाया", "खै"), ("बनाया", "बणै"), ("पकाया", "पकै"), ("लाया", "ल्याई"), ("देखा", "देखि"), ("रखा", "धरि")],
    ("रोटी", "रोटी"): [("खाई", "खै"), ("बनाई", "बणै"), ("पकाई", "पकै"), ("लाई", "ल्याई"), ("देखी", "देखि"), ("रखी", "धरि")],
    ("पानी", "पाणी"): [("पिया", "पि"), ("भरा", "भरि"), ("लाया", "ल्याई"), ("गिराया", "ढाळि"), ("देखा", "देखि"), ("रखा", "धरि")],
    ("चाय", "चा"): [("पी", "पि"), ("बनाई", "बणै"), ("लाई", "ल्याई"), ("गिराई", "ढाळि"), ("देखी", "देखि"), ("रखी", "धरि")],
    ("दूध", "दूध"): [("पिया", "पि"), ("लाया", "ल्याई"), ("गिराया", "ढाळि"), ("देखा", "देखि"), ("रखा", "धरि")],
    ("फल", "फल"): [("खाया", "खै"), ("तोड़ा", "तोड़ि"), ("खरीदा", "मोळ लि"), ("बेचा", "बेचि"), ("लाया", "ल्याई"), ("धोया", "धुये"), ("देखा", "देखि")],
    ("किताब", "किताब"): [("पढ़ी", "पढ़ी"), ("लिखी", "लिखि"), ("खरीदी", "मोळ लीनि"), ("बेची", "बेचि"), ("लाई", "ल्याई"), ("देखी", "देखि"), ("रखी", "धरि")],
    ("चिट्ठी", "चिट्ठी"): [("पढ़ी", "पढ़ी"), ("लिखी", "लिखि"), ("भेजी", "भेजि"), ("लाई", "ल्याई"), ("देखी", "देखि")],
    ("कपड़े", "लत्ता"): [("धोए", "धुये"), ("खरीदे", "मोळ लीनि"), ("बेचे", "बेचि"), ("लाए", "ल्याया"), ("देखे", "देखे")],
    ("गीत", "गीत"): [("सुना", "सुणि"), ("गाया", "गै"), ("लिखा", "लिखि"), ("सीखा", "सीखि")],
    ("बात", "बात"): [("सुनी", "सुणि"), ("कही", "बोलि"), ("बताई", "बतै"), ("समझी", "समझी")],
    ("रास्ता", "बाट"): [("देखा", "देखि"), ("रोका", "रोकि"), ("पूछा", "पूंछि"), ("बताया", "बतै"), ("बनाया", "बणै")],
    ("पेड़", "डालू"): [("काटा", "काटि"), ("लगाया", "लगै"), ("देखा", "देखि")],
    ("दरवाजा", "द्वाड़"): [("खोला", "खोळि"), ("बंद किया", "बंद कैरि"), ("देखा", "देखि")],
    ("पत्थर", "ढुंगा"): [("फेंका", "फैंकि"), ("उठाया", "उठै"), ("देखा", "देखि")],
    ("खेत", "डोखरा"): [("देखा", "देखि"), ("खरीदा", "मोळ लि"), ("बेचा", "बेचि")],
    ("सिंचित खेत", "सेरा"): [("देखा", "देखि"), ("खरीदा", "मोळ लि"), ("बेचा", "बेचि")]
}

DATIVE_TARGETS = [
    ("मुझे", "म्यतैं"),
    ("तुझे", "त्यतैं"),
    ("उसे", "वैतैं"),
    ("हमें", "हमुतैं"),
    ("तुम्हें", "तुमतैं"),
    ("उन्हें", "उतैं"),
    ("राम को", "रामतैं"),
    ("मोहन को", "मोहनतैं"),
    ("राधा को", "राधातैं")
]

def generate_case_and_ergatives(target_count=1200):
    pairs = []
    seen = set()

    def add_pair(hi, gbm, rule):
        k = (hi, gbm)
        if k not in seen:
            seen.add(k)
            pairs.append({
                "source_hi": hi,
                "target_gbm": gbm,
                "category": "case_ergative",
                "rule": rule
            })

    # 1. Simple transitive S-O-V past with coherent semantic frames (~600 pairs)
    for s_hi, s_gbm, _ in ERGATIVE_SUBJECTS:
        for (o_hi, o_gbm), v_list in OBJECT_VERB_COMPATIBILITY.items():
            for v_hi, v_gbm in v_list:
                add_pair(f"{s_hi} {o_hi} {v_hi}।", f"{s_gbm} {o_gbm} {v_gbm}।", "fused_ergative_na")
                if len(pairs) >= 600:
                    break
            if len(pairs) >= 600:
                break
        if len(pairs) >= 600:
            break

    # 2. Dative recipient + Ergative subject (~300 pairs)
    for s_hi, s_gbm, _ in ERGATIVE_SUBJECTS:
        for dat_hi, dat_gbm in DATIVE_TARGETS:
            if ("मैं" in s_hi and "मुझ" in dat_hi) or ("तू" in s_hi and "तुझ" in dat_hi) or ("तुम" in s_hi and "तुम्हें" in dat_hi):
                continue
            add_pair(f"{s_hi} {dat_hi} देखा।", f"{s_gbm} {dat_gbm} देखि।", "fused_ergative_na_and_dative")
            add_pair(f"{s_hi} {dat_hi} बुलाया।", f"{s_gbm} {dat_gbm} बुलै।", "fused_ergative_na_and_dative")
            add_pair(f"{s_hi} {dat_hi} रास्ता बताया।", f"{s_gbm} {dat_gbm} बाट बतै।", "fused_ergative_na_and_dative")
            add_pair(f"{s_hi} {dat_hi} किताब दी।", f"{s_gbm} {dat_gbm} किताब दीनि।", "fused_ergative_na_and_dative")
            add_pair(f"{s_hi} {dat_hi} पैसे दिए।", f"{s_gbm} {dat_gbm} टका देनि।", "fused_ergative_na_and_dative")
            add_pair(f"{s_hi} {dat_hi} सच बताया।", f"{s_gbm} {dat_gbm} सांच बतै।", "fused_ergative_na_and_dative")
            if len(pairs) >= 900:
                break
        if len(pairs) >= 900:
            break

    # 3. Ablative ('बटि') and Comitative ('दगड़ि') oblique Ergatives (~300 pairs)
    ablative_sources = [
        ("घर से", "घर बटि"),
        ("पहाड़ से", "डांडा बटि"),
        ("बाजार से", "बजार बटि"),
        ("गाँव से", "गौं बटि"),
        ("नदी से", "गाड़ बटि"),
        ("स्कूल से", "स्कूल बटि")
    ]
    comitative_partners = [
        ("मेरे साथ", "म्यरा दगड़ि"),
        ("उसके साथ", "वै दगड़ि"),
        ("हमारे साथ", "हमा दगड़ि"),
        ("तुम्हारे साथ", "तुमा दगड़ि"),
        ("भाई के साथ", "भै दगड़ि"),
        ("राधा के साथ", "राधा दगड़ि")
    ]

    for s_hi, s_gbm, _ in ERGATIVE_SUBJECTS:
        for abl_hi, abl_gbm in ablative_sources:
            add_pair(f"{s_hi} {abl_hi} पानी लाया।", f"{s_gbm} {abl_gbm} पाणी ल्याई।", "ergative_and_ablative_bati")
            add_pair(f"{s_hi} {abl_hi} फल खरीदे।", f"{s_gbm} {abl_gbm} फल मोळ लीनि।", "ergative_and_ablative_bati")
            add_pair(f"{s_hi} {abl_hi} चिट्ठी भेजी।", f"{s_gbm} {abl_gbm} चिट्ठी भेजि।", "ergative_and_ablative_bati")

        for com_hi, com_gbm in comitative_partners:
            add_pair(f"{s_hi} {com_hi} खाना खाया।", f"{s_gbm} {com_gbm} खाणा खै।", "ergative_and_comitative_dagadi")
            add_pair(f"{s_hi} {com_hi} बात की।", f"{s_gbm} {com_gbm} बात कैरि।", "ergative_and_comitative_dagadi")
            add_pair(f"{s_hi} {com_hi} चाय पी।", f"{s_gbm} {com_gbm} चा पि।", "ergative_and_comitative_dagadi")
            add_pair(f"{s_hi} {com_hi} खेत में काम किया।", f"{s_gbm} {com_gbm} डोखरा मा काम कैरि।", "ergative_and_comitative_dagadi")

        if len(pairs) >= target_count + 200:
            break

    random.shuffle(pairs)
    return pairs[:target_count]


# ==============================================================================
# 4. ZERO-COPULA HABITUAL ASPECT -> 1,100 pairs
# ==============================================================================
# Base sentences have NO conflicting embedded time adverbs so dynamic adverb injection is clean and natural.
HABITUAL_PARADIGMS_MASC_SG = [
    ("सूरज पूर्व से निकलता है", "घाम पूर्व बटि उग्गद"),
    ("सूरज पश्चिम में डूबता है", "घाम पश्चिम मा डुबद"),
    ("लड़का स्कूल जाता है", "नौन्याळ स्कूल जांद"),
    ("किसान खेत में काम करता है", "किसान डोखरा मा काम करद"),
    ("किसान सिंचित खेत में हल चलाता है", "किसान सेरा मा हळ चलावांद"),
    ("पानी ढलान की तरफ बहता है", "पाणी उन्यार बग्गद"),
    ("भाई जल्दी उठता है", "भै उबौ उठद"),
    ("कुत्ता अजनबियों पर भौंकता है", "कुकुर बटोइयों पर भुकद"),
    ("घोड़ा रास्ते पर तेज दौड़ता है", "घोड़ो बाटा पर तेज दौड़द"),
    ("बाघ जंगल में घूमता है", "बाघ जंगळ मा हिंडद"),
    ("बढ़ई लकड़ी से मेज बनाता है", "बाढ़ि लक्कड़ से मेज बणौंद"),
    ("दर्जी नए कपड़े सीता है", "दर्जी नौ लत्ता सींद"),
    ("दुकानदार बाजार में सामान बेचता है", "दुकानदार बजार मा सामान बेचद"),
    ("पिताजी अखबार पढ़ते हैं", "बुबा अखबार पढ़द"),
    ("दादाजी लाठी लेकर चलते हैं", "बड्डा लाठी लेके हिंडद"),
    ("बच्चा दूध पीता है", "नौना दूध पींद"),
    ("मोर बारिश में नाचता है", "म्योर बरखा मा नाचद"),
    ("पक्षी आकाश में उड़ता है", "पंछी आकाश मा उडद"),
    ("यात्री रास्ता पूछता है", "बटोई बाट पूंछद"),
    ("वह घर के बाहर बैठता है", "वो घर का भैर बैठद"),
    ("वह कमरे के अंदर सोता है", "वो कमरा भितर स्वांद"),
    ("किसान खेत में बीज बोता है", "किसान डोखरा मा बीज बोद"),
    ("लड़का व्यायाम करता है", "नौना व्यायाम करद"),
    ("बैल खेत में हल खींचता है", "बळ्द डोखरा मा हळ खिंचद"),
    ("वह मंदिर जाता है", "वो मंदर जांद")
]

HABITUAL_PARADIGMS_FEM_SG = [
    ("नदी पहाड़ से नीचे बहती है", "गाड़ डांडा बटि उन्यार बग्गदि"),
    ("गाय खेत में घास चरती है", "गौ डोखरा मा घास चर्दि"),
    ("गाय मीठा दूध देती है", "गौ मीठो दूध देदि"),
    ("लड़की मधुर गीत गाती है", "नौनी मीठो गीत गांदि"),
    ("माँ रसोई में खाना बनाती है", "ब्वै रसै मा खाणा बणौंदि"),
    ("दादी धूप में स्वेटर बुनती है", "बड्डी घाम मा स्वेटर बुणदि"),
    ("दादी सुंदर कहानी सुनाती है", "बड्डी सुघड़ कथा सुणौंदि"),
    ("बकरी चढ़ाई पर चढ़ती है", "बाखरि उकाल मा चड़्दि"),
    ("हवा चलती है", "बत्वाणी चलदि"),
    ("धूप निकलती है", "घाम निकळदि"),
    ("बहन स्कूल जाती है", "भैणि स्कूल जांदि"),
    ("वह मंदिर जाती है", "वो मंदर जांदि"),
    ("माँ जल्दी जागती है", "ब्वै उबौ जागदि"),
    ("राधा सुंदर लिखती है", "राधा सुघड़ लिखदि"),
    ("कमला नदी से पानी लाती है", "कमला गाड़ बटि पाणी लांदि"),
    ("चिड़िया घोंसला बनाती है", "चिड़ि कुड़ बणौंदि"),
    ("बिल्ली दूध पीती है", "बिरौळि दूध पींदि"),
    ("दादी घर के बाहर बैठती है", "बड्डी घर का भैर बैठदि"),
    ("कोयल मीठा गाती है", "कोयल मीठो कुकदि"),
    ("बारिश होती है", "बरखा हुंदि")
]

HABITUAL_PARADIGMS_MASC_PL = [
    ("बच्चे मैदान में खेलते हैं", "नौना मैदौन मा खेलदान"),
    ("किसान खेत में हल जोतते हैं", "किसान डोखरा मा हळ जोतदा"),
    ("गाँव के लोग मेले में जाते हैं", "गौं का मनखि कौथिक जांदा"),
    ("पक्षी घोंसले में रहते हैं", "पंछी कुड़ मा रौंदा"),
    ("लड़के स्कूल जाते हैं", "नौना स्कूल जांदा"),
    ("चरवाहे जंगल में बकरियां चराते हैं", "अनवाळ जंगळ मा बाखरि चरौंदा"),
    ("मजदूर नया रास्ता बनाते हैं", "मजदूर नौ बाट बणौंदा"),
    ("यात्री चढ़ाई पर चढ़ते हैं", "बटोई उकाल मा चड़्दा"),
    ("गाँव के लोग मिलकर काम करते हैं", "गौं का मनखि मिलिकै काम करदा"),
    ("बंदर पेड़ों पर कूदते हैं", "बान्दर डाल्यूं पर फांददा"),
    ("बुजुर्ग धूप में बैठते हैं", "बुजुर्क घाम मा बैठदा"),
    ("बैल खेत में हल खींचते हैं", "बळ्द डोखरा मा हळ खिंचदा"),
    ("विद्यार्थी मन लगाकर पढ़ते हैं", "विद्यार्थी मन लगैक पढ़दा"),
    ("लोग गाँव में रहते हैं", "मनखि गौं मा रौंदा"),
    ("लोग नदी में नहाते हैं", "मनखि गाड़ मा न्हांदा")
]

HABITUAL_PARADIGMS_FEM_PL = [
    ("चिड़ियाँ घोंसले में रहती हैं", "चिड़ियां कुड़ मा रौंदिन"),
    ("लड़कियाँ प्रार्थना गाती हैं", "नौनियां प्रार्थना गांदिन"),
    ("गायें जंगल से घर लौटती हैं", "गौं जंगळ बटि घर लौंटदिन"),
    ("बकरियाँ पहाड़ पर चरती हैं", "बाखरि डांडा पर चर्दिन"),
    ("महिलाएँ खेतों में घास काटती हैं", "जनाना डोखरा मा घास काटदिन"),
    ("महिलाएँ नदी से पानी भरती हैं", "जनाना गाड़ बटि पाणी भरदिन"),
    ("लड़कियाँ पढ़ने जाती हैं", "नौनियां पढ़ण जांदिन"),
    ("बहनें रसोई में खाना बनाती हैं", "भैणियां रसै मा खाणा बणौंदिन"),
    ("महिलाएँ सिंचित खेत में धान लगाती हैं", "जनाना सेरा मा धान लागांदिन"),
    ("बकरियाँ चढ़ाई वाले रास्ते पर चढ़ती हैं", "बाखरि उकाल बाटा पर चड़्दिन")
]

HABITUAL_TIME_ADVERBS = [
    ("रोज", "रोज"),
    ("हमेशा", "सदानि"),
    ("कभी-कभी", "कभि-कभि"),
    ("सुबह-सुबह", "फजिर-फजिर"),
    ("सुबह", "फजिर"),
    ("शाम को", "ब्याखुलि"),
    ("रात को", "राति"),
    ("अक्सर", "अक्सर"),
    ("गर्मियों में", "रूड़ी मा"),
    ("सर्दियों में", "ह्यूंद मा"),
    ("चौमासे में", "चौमासा मा")
]

def generate_habitual_zero_copula(target_count=1100):
    pairs = []
    seen = set()

    def add_pair(hi, gbm):
        # Strict zero-copula check: Absolutely no copula after bare verb endings
        if re.search(r'[चछ]\s*[।?]?$', gbm) or re.search(r'\s+[चछ]', gbm):
            return
        k = (hi, gbm)
        if k not in seen:
            seen.add(k)
            pairs.append({
                "source_hi": hi,
                "target_gbm": gbm,
                "category": "habitual_zero_copula",
                "rule": "habitual_zero_copula_ban_cha"
            })

    all_paradigms = (
        HABITUAL_PARADIGMS_MASC_SG +
        HABITUAL_PARADIGMS_FEM_SG +
        HABITUAL_PARADIGMS_MASC_PL +
        HABITUAL_PARADIGMS_FEM_PL
    )
    for hi, gbm in all_paradigms:
        add_pair(f"{hi}।", f"{gbm}।")

    for adv_hi, adv_gbm in HABITUAL_TIME_ADVERBS:
        for hi, gbm in all_paradigms:
            parts_hi = hi.split(" ", 1)
            parts_gbm = gbm.split(" ", 1)
            if len(parts_hi) == 2 and len(parts_gbm) == 2:
                s_hi, rest_hi = parts_hi
                s_gbm, rest_gbm = parts_gbm
                new_hi = f"{s_hi} {adv_hi} {rest_hi}।"
                new_gbm = f"{s_gbm} {adv_gbm} {rest_gbm}।"
                add_pair(new_hi, new_gbm)

                front_hi = f"{adv_hi}, {hi}।"
                front_gbm = f"{adv_gbm}, {gbm}।"
                add_pair(front_hi, front_gbm)

            if len(pairs) >= target_count + 200:
                break
        if len(pairs) >= target_count + 200:
            break

    random.shuffle(pairs)
    return pairs[:target_count]


# ==============================================================================
# QUALITY GATE VERIFICATION FUNCTION
# ==============================================================================
def verify_against_quality_gates(pairs):
    """Run all 6 quality gate tests across all pairs using Devanagari character boundaries."""
    errors = []
    for idx, r in enumerate(pairs):
        hi = r["source_hi"]
        gbm = r["target_gbm"]
        cat = r["category"]

        # Gate 1: Prohibition Gate
        if re.search(r'(?<![\u0900-\u097F])मत(?![\u0900-\u097F])', hi):
            if not re.search(r'(?<![\u0900-\u097F])(जन|झनि)(?![\u0900-\u097F])', gbm):
                errors.append(f"Pair {idx} FAIL Gate 1: Missing prohibitive 'जन': HI='{hi}', GBM='{gbm}'")
            if re.search(r'(?<![\u0900-\u097F])मत(?![\u0900-\u097F])', gbm):
                errors.append(f"Pair {idx} FAIL Gate 1: Leaked Hindi 'मत': HI='{hi}', GBM='{gbm}'")

        # Gate 2: Ergative Gate
        if re.search(r'(?<![\u0900-\u097F])(मैंने|उसने|तूने|हमने|तुमने|उन्होंने)(?![\u0900-\u097F])', hi):
            if re.search(r'(?<![\u0900-\u097F])ने(?![\u0900-\u097F])', gbm):
                errors.append(f"Pair {idx} FAIL Gate 2: Leaked separate 'ने': HI='{hi}', GBM='{gbm}'")
            if not re.search(r'(?<![\u0900-\u097F])(मैन|मैंन|व्वैन|वैन|तैन|हमन|हामुन|तुमन|उन|ऊन)(?![\u0900-\u097F])', gbm):
                errors.append(f"Pair {idx} FAIL Gate 2: Missing fused ergative '-न': HI='{hi}', GBM='{gbm}'")

        # Gate 3: Habitual Zero-Copula Gate
        if cat == "habitual_zero_copula":
            if re.search(r'[चछ]\s*[।?]?$', gbm) or re.search(r'\b(उग्गद|बग्गदि|जांद|रौंद|खांद|करद|देदि|पड़दि|खेलदान|खेलदा)\s+[चछ]', gbm):
                errors.append(f"Pair {idx} FAIL Gate 3: Redundant copula in habitual verb: HI='{hi}', GBM='{gbm}'")

        # Gate 4: Currency Gate
        if re.search(r'(?<![\u0900-\u097F])(रुपये|रुपया)(?![\u0900-\u097F])', hi):
            if not re.search(r'(?<![\u0900-\u097F])(टका|रुप्या)(?![\u0900-\u097F])', gbm):
                errors.append(f"Pair {idx} FAIL Gate 4: Failed currency mapping to 'टका': HI='{hi}', GBM='{gbm}'")
            if re.search(r'(?<![\u0900-\u097F])(रुपये|रुपया)(?![\u0900-\u097F])', gbm):
                errors.append(f"Pair {idx} FAIL Gate 4: Leaked Hindi 'रुपये/रुपया': HI='{hi}', GBM='{gbm}'")

        # Gate 5: Inner Lexical Leakage Gate
        LEAK_CHECKS = [
            (r'(?<![\u0900-\u097F])रास्ता(?![\u0900-\u097F])', r'(?<![\u0900-\u097F])(बाट|बाटा|बाटु)(?![\u0900-\u097F])', "रास्ता -> बाट"),
            (r'(?<![\u0900-\u097F])बाहर(?![\u0900-\u097F])', r'(?<![\u0900-\u097F])भैर(?![\u0900-\u097F])', "बाहर -> भैर"),
            (r'(?<![\u0900-\u097F])अंदर(?![\u0900-\u097F])', r'(?<![\u0900-\u097F])भितर(?![\u0900-\u097F])', "अंदर -> भितर")
        ]
        for h_pat, g_pat, label in LEAK_CHECKS:
            if re.search(h_pat, hi) and not re.search(g_pat, gbm):
                errors.append(f"Pair {idx} FAIL Gate 5: {label} leak: HI='{hi}', GBM='{gbm}'")

        # Gate 6: Length ratio check
        tokens_hi = hi.split()
        tokens_gbm = gbm.split()
        ratio = len(tokens_gbm) / max(1, len(tokens_hi))
        if ratio < 0.50 or ratio > 2.0:
            errors.append(f"Pair {idx} FAIL Gate 6: Abnormal length ratio {ratio:.2f}: HI='{hi}', GBM='{gbm}'")

    return errors


# ==============================================================================
# MAIN GENERATION & ORCHESTRATION
# ==============================================================================
def main():
    print("=" * 70)
    print("V4 MATRIX SYNTHETIC PAIR EXPANSION ENGINE (5,000 PAIRS)")
    print("Targeting: Prohibitives, Numerals/Currency, Ergatives, Habitual Zero-Copula")
    print("=" * 70)

    # 1. Generate Prohibitives: target 1,200
    print("\n[1/4] Generating Prohibitive Imperatives (Hindi 'मत' -> Garhwali 'जन')...")
    prohib_pairs = generate_prohibitives(target_count=1200)
    print(f"      -> Generated {len(prohib_pairs)} prohibitive pairs")

    # 2. Generate Numerals & Currency: target 1,500
    print("\n[2/4] Generating Numerals, Fractions, Currency ('टका') & Classifiers...")
    num_pairs = generate_numerals_and_measures(target_count=1500)
    print(f"      -> Generated {len(num_pairs)} numerals & currency pairs")

    # 3. Generate Case & Ergatives: target 1,200
    print("\n[3/4] Generating Case & Ergatives (fused '-न' agentives)...")
    erg_pairs = generate_case_and_ergatives(target_count=1200)
    print(f"      -> Generated {len(erg_pairs)} case & ergative pairs")

    # 4. Generate Habitual Zero-Copula: target 1,100
    print("\n[4/4] Generating Habitual Zero-Copula (bare '-द / -दि / -दा' verbs)...")
    hab_pairs = generate_habitual_zero_copula(target_count=1100)
    print(f"      -> Generated {len(hab_pairs)} habitual zero-copula pairs")

    # Combine all
    all_pairs = prohib_pairs + num_pairs + erg_pairs + hab_pairs
    print(f"\nTotal generated pairs before final deduplication: {len(all_pairs)}")

    # Deduplicate strictly on (source_hi, target_gbm)
    unique_pairs = []
    seen = set()
    for r in all_pairs:
        k = (r["source_hi"], r["target_gbm"])
        if k not in seen:
            seen.add(k)
            unique_pairs.append(r)

    print(f"Unique high-precision pairs after deduplication: {len(unique_pairs)}")

    # Run Automated Quality Gate
    print("\n[Validation] Running Automated Quality Gate (6 Linguistic Gates)...")
    gate_errors = verify_against_quality_gates(unique_pairs)
    if gate_errors:
        print(f"  [WARNING] Found {len(gate_errors)} quality gate issues:")
        for err in gate_errors[:10]:
            print(f"    - {err}")
        if len(gate_errors) > 10:
            print(f"    ... and {len(gate_errors) - 10} more.")
        raise ValueError(f"Quality gate failed with {len(gate_errors)} errors!")
    else:
        print("  [SUCCESS] 100% of generated pairs passed ALL 6 Quality Gates with zero violations!")

    # Output path: matrix_synthetic_pairs_expanded.jsonl
    expanded_path = Path("v4_preparation/grammar_matrices/matrix_synthetic_pairs_expanded.jsonl")
    expanded_path.parent.mkdir(parents=True, exist_ok=True)

    with open(expanded_path, "w", encoding="utf-8") as f:
        for r in unique_pairs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"\nSaved expanded pairs to: {expanded_path}")

    # Summary Statistics
    counts_by_cat = Counter(r["category"] for r in unique_pairs)
    counts_by_rule = Counter(r["rule"] for r in unique_pairs)

    print("\n" + "=" * 70)
    print("GENERATION STATISTICS BY CATEGORY:")
    print("=" * 70)
    for cat, count in sorted(counts_by_cat.items(), key=lambda x: -x[1]):
        print(f"  {cat:30s}: {count:5d} pairs")

    print("\nGENERATION STATISTICS BY RULE:")
    print("=" * 70)
    for rule, count in sorted(counts_by_rule.items(), key=lambda x: -x[1]):
        print(f"  {rule:35s}: {count:5d} pairs")

    print("=" * 70)
    print(f"GRAND TOTAL: {len(unique_pairs)} pairs")
    print("=" * 70)


if __name__ == "__main__":
    main()
