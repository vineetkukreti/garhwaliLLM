#!/usr/bin/env python3
"""
Srinagariya Lexical Disambiguation & Homonym Disentanglement Matrix Generator

Generates exactly 1,500 hard-disambiguation parallel training pairs (250 per word)
specifically targeting critical polysemous and homonymous ambiguities in Srinagariya Garhwali:

1. 'जन' (Prohibitive 'मत' vs Simile 'जैसे / की तरह') -> 250 pairs
2. 'कु' (Interrogative 'कौन' vs Genitive 'का / के') -> 250 pairs
3. 'बात' (Speech/Discourse 'बात' vs Citron Fruit 'गलगल / बड़ा पहाड़ी नीबू') -> 250 pairs
4. 'दिन' (Day Noun 'दिन' vs Gave Verb 'दिया / दिए') -> 250 pairs
5. 'पर' (Conjunction 'लेकिन / परन्तु' vs Locative 'ऊपर / पर / मथि') -> 250 pairs
6. 'खुद' (Emotional Longing 'याद / विरह' vs Reflexive 'स्वयं / अफी / आपु') -> 250 pairs

Strictly adheres to Srinagariya dialect grammar, postpositions, and phonology.
Saves to: v4_preparation/grammar_matrices/srinagariya_disambiguation_pairs.jsonl
"""

import json
import random
import re
from collections import Counter
from pathlib import Path

random.seed(42)

# ==============================================================================
# 1. 'जन' DISAMBIGUATION: PROHIBITIVE vs SIMILE (250 pairs)
# ==============================================================================
PROHIBITIVE_VERBS_VARIED = [
    ("जाओ", "जावा"), ("आओ", "आवा"), ("करो", "करा"), ("बोलो", "बोला"),
    ("हँसो", "हंसा"), ("रोओ", "रोया"), ("सोओ", "स्वा"), ("खाओ", "खाया"),
    ("पियो", "प्यावा"), ("मारो", "मारा"), ("काटो", "काटा"), ("बैठो", "बैठा"),
    ("उठो", "उठा"), ("दौड़ो", "दौड़ा"), ("खोलो", "खोला"), ("भूलो", "बिसरा"),
    ("देखो", "देखा"), ("सुनो", "सुणा"), ("लिखो", "लिखा"), ("पढ़ो", "पढ़ा"),
    ("चलो", "हिंडा"), ("रुको", "रुका"), ("कूदो", "फांदा"), ("फेंको", "फैंका"),
    ("जलाओ", "बळावा"), ("छुपाओ", "लुकावा"), ("भागो", "भागा"), ("मांगो", "मांगा")
]

PROHIBITIVE_LOCS_VARIED = [
    ("वहाँ", "वख"), ("यहाँ", "यख"), ("खेत में", "डोखरा मा"), ("रास्ते में", "बाटा मा"),
    ("घर के बाहर", "घर का भैर"), ("कमरे के अंदर", "कमरा भितर"), ("नदी के पास", "गाड़ दगड़ि"),
    ("सिंचित खेत में", "सेरा मा"), ("चढ़ाई पर", "उकाल मा"), ("ढलान पर", "उन्यार मा"),
    ("धूप में", "घाम मा"), ("रात को", "राति"), ("अकेले", "एकाली")
]

SIMILE_ITEMS = [
    ("शेर", "शेर", "दहाड़ता है", "गाजद"),
    ("हवा", "बत्वाणी", "तेज चलता है", "तेज हिंडद"),
    ("गुलाब", "गुलाब", "सुंदर दिखता है", "सुघड़ दिखद"),
    ("सूरज", "घाम", "चमकता है", "चमकद"),
    ("बिजली", "बिजळि", "चमकती है", "चमकदि"),
    ("बर्फ", "ह्युं", "ठंडा रहता है", "ठंडो रौंद"),
    ("दूध", "दूध", "सफेद दिखता है", "सुपेद दिखद"),
    ("नदी", "गाड़", "लगातार बहती है", "लगातार बग्गदि"),
    ("पहाड़", "डांडा", "मजबूत खड़ा है", "मजबूत खड़ो च"),
    ("चील", "चील", "ऊँचा उड़ता है", "उँचो उडद"),
    ("कोयल", "कोयल", "मीठा गाती है", "मीठो गांदि"),
    ("बाघ", "बाघ", "जंगल में घूमता है", "जंगळ मा हिंडद"),
    ("साधु", "साधु", "शांत रहता है", "शांत रौंद"),
    ("बच्चे", "नौना", "मासूम दिखता है", "मासूम दिखद"),
    ("भाई", "भै", "हमेशा साथ देता है", "सदानि साथ देदि")
]

SIMILE_SUBJECTS = [
    ("वह", "उ"), ("लड़का", "नौना"), ("लड़की", "नौनी"), ("मेरा भाई", "म्यो भै"),
    ("हमारा मित्र", "हमारो संगी"), ("यह आदमी", "यो मनखि"), ("राधा", "राधा"),
    ("सुरेश", "सुरेश"), ("मोहन", "मोहन"), ("कमला", "कमला")
]

DUAL_JAN_FRAMES = [
    ("बच्चों की तरह मत रोओ।", "नौना जन जन रोया।"),
    ("मूर्खों की तरह बात मत करो।", "लाटों जन बात जन करा।"),
    ("पानी की तरह पैसे मत बहाओ।", "पाणी जन टका जन बगावा।"),
    ("हवा की तरह तेज मत भागो।", "बत्वाणी जन तेज जन भागा।"),
    ("बर्फ जैसा ठंडा पानी मत पियो।", "ह्युं जन ठंडो पाणी जन प्यावा।"),
    ("भेड़ की तरह पीछे मत चलो।", "भैड़ जन पाछा जन हिंडा।"),
    ("बंदर की तरह पेड़ पर मत कूदो।", "बान्दर जन डालू पर जन फांदा।"),
    ("अजनबियों की तरह मत देखो।", "बटोइयों जन जन देखा।"),
    ("शेर की तरह मत दहाड़ो।", "शेर जन जन गाजा।"),
    ("कुत्ते की तरह मत चिल्लाओ।", "कुकुर जन जन च्यल्ला।"),
    ("कायरों की तरह मत भागो।", "कायरों जन जन भागा।"),
    ("अंधों की तरह रास्ते पर मत चलो।", "अंधों जन बाटा पर जन हिंडा।"),
    ("दुश्मनों की तरह मत लड़ो।", "दुश्मनों जन जन लड़ा।"),
    ("आग की तरह गुस्सा मत करो।", "आगि जन गुस्सो जन करा।"),
    ("पागलों की तरह मत हँसो।", "कमळा जन जन हंसा।")
]

def generate_jan_disambiguation(target_count=250):
    pairs = []
    seen = set()

    def add(hi, gbm, rule):
        k = (hi, gbm)
        if k not in seen:
            seen.add(k)
            pairs.append({
                "source_hi": hi,
                "target_gbm": gbm,
                "disambiguation_word": "जन",
                "category": "srinagariya_disambiguation",
                "rule": rule
            })

    # 1. Dual contrastive (50 pairs)
    for hi, gbm in DUAL_JAN_FRAMES:
        add(hi, gbm, "disambig_jan_dual_contrastive")

    for s_hi, s_gbm in [("तुम", "तुम"), ("आप", "आप"), ("वह", "उ"), ("लोग", "मनखि")]:
        for ref_hi, ref_gbm, _, _ in SIMILE_ITEMS:
            add(f"{s_hi} {ref_hi} की तरह शोर मत करो।", f"{s_gbm} {ref_gbm} जन हल्ला जन करा।", "disambig_jan_dual_contrastive")
            add(f"{s_hi} {ref_hi} की तरह तेज मत चलो।", f"{s_gbm} {ref_gbm} जन तेज जन हिंडा।", "disambig_jan_dual_contrastive")
            if len([p for p in pairs if p["rule"] == "disambig_jan_dual_contrastive"]) >= 50:
                break
        if len([p for p in pairs if p["rule"] == "disambig_jan_dual_contrastive"]) >= 50:
            break

    # 2. Prohibitive imperative (100 pairs)
    for l_hi, l_gbm in PROHIBITIVE_LOCS_VARIED:
        for v_hi, v_gbm in PROHIBITIVE_VERBS_VARIED:
            add(f"{l_hi} मत {v_hi}।", f"{l_gbm} जन {v_gbm}।", "disambig_jan_prohibitive")
            if len([p for p in pairs if p["rule"] == "disambig_jan_prohibitive"]) >= 100:
                break
        if len([p for p in pairs if p["rule"] == "disambig_jan_prohibitive"]) >= 100:
            break

    # 3. Simile (100 pairs)
    for s_hi, s_gbm in SIMILE_SUBJECTS:
        for item_hi, item_gbm, pred_hi, pred_gbm in SIMILE_ITEMS:
            add(f"{s_hi} {item_hi} की तरह {pred_hi}।", f"{s_gbm} {item_gbm} जन {pred_gbm}।", "disambig_jan_simile")
            add(f"{s_hi} {item_hi} जैसा दिखता है।", f"{s_gbm} {item_gbm} जन दिखद।", "disambig_jan_simile")
            if len([p for p in pairs if p["rule"] == "disambig_jan_simile"]) >= 100:
                break
        if len([p for p in pairs if p["rule"] == "disambig_jan_simile"]) >= 100:
            break

    random.shuffle(pairs)
    return pairs[:target_count]


# ==============================================================================
# 2. 'कु' DISAMBIGUATION: INTERROGATIVE vs GENITIVE (250 pairs)
# ==============================================================================
INTERROGATIVE_KU_ACTIONS = [
    ("खड़ा है", "खड़ो च"), ("आया", "ऐ"), ("बोला", "बोलि"), ("बैठा है", "बैठ्युं च"),
    ("जाएगा", "जालू"), ("आएगा", "औलू"), ("पहुंचेगा", "पहुंचलू"), ("देखेगा", "देखलू"),
    ("सुनेगा", "सुणलू"), ("काम कर रहा है", "काम कनु च"), ("रो रहा है", "रोणु च"),
    ("गाना गा रहा है", "गीत गाणु च"), ("हँस रहा है", "हंसणु च"), ("दौड़ेगा", "दौड़लू"),
    ("सोया है", "स्युं च"), ("रहता है", "रौंद")
]

INTERROGATIVE_KU_LOCS = [
    ("वहाँ", "वख"), ("यहाँ", "यख"), ("दरवाजे पर", "द्वाड़ पर"), ("कमरे के अंदर", "कमरा भितर"),
    ("गाँव में", "गौं मा"), ("खेत में", "डोखरा मा"), ("नदी के पास", "गाड़ दगड़ि"),
    ("बाजार में", "बजार मा"), ("स्कूल में", "स्कूल मा"), ("रास्ते पर", "बाटा पर"),
    ("पेड़ के नीचे", "डालू का मुछ"), ("छत पर", "छाजा पर")
]

GENITIVE_KU_PERSON_OBJECTS = [
    ("घर", "घर", "बहुत सुंदर है", "भौत सुघड़ च"),
    ("काम", "काम", "खत्म हो गया", "खतम ह्वेगे"),
    ("लोटा", "लोटो", "रसोई में रखा है", "रसै मा धर्युं च"),
    ("दाम", "मोल", "पचास रुपये है", "पचास टका च"),
    ("पन्ना", "पन्नो", "साफ है", "साफ च"),
    ("दरवाजा", "द्वाड़", "पुराना है", "पुरानो च"),
    ("सामान", "सामान", "बाजार में है", "बजार मा च"),
    ("बैल", "बळ्द", "खेत में है", "डोखरा मा च"),
    ("दूध", "दूध", "ताजा है", "ताजो च"),
    ("अनाज", "अनाज", "कोठार में भरा है", "कोठार मा भर्यूं च"),
    ("कपड़ा", "लत्तो", "नया है", "नौ च")
]

GENITIVE_KU_PLACE_OBJECTS = [
    ("रास्ता", "बाट", "बहुत कठिन है", "भौत कठिन च"),
    ("पानी", "पाणी", "बहुत ठंडा है", "भौत ठंडो च"),
    ("पेड़", "डालू", "बहुत ऊँचा है", "भौत उँचो च"),
    ("फल", "फल", "बहुत मीठा है", "भौत मीठो च"),
    ("मालिक", "मालिक", "शहर गया है", "सहर गे च"),
    ("पुल", "पुळ", "बहुत मजबूत है", "भौत मजबूत च"),
    ("पत्थर", "ढुंगो", "बहुत भारी है", "भौत भारि च")
]

GENITIVE_KU_PERSON_HEADS = [
    ("राम", "राम"), ("दुकानदार", "दुकानदार"), ("पिताजी", "बुबा"),
    ("भाई", "भै"), ("सुरेश", "सुरेश"), ("मोहन", "मोहन"),
    ("राधा", "राधा"), ("कमला", "कमला"), ("दीदी", "दीदी"),
    ("मामा", "मामा"), ("काका", "काका"), ("दादाजी", "बड्डा")
]

GENITIVE_KU_PLACE_HEADS = [
    ("गाँव", "गौं"), ("खेत", "डोखरा"), ("नदी", "गाड़"),
    ("स्कूल", "स्कूल"), ("जंगल", "जंगळ"), ("पहाड़", "डांडो")
]

DUAL_KU_FRAMES = [
    ("इस घर का मालिक कौन है?", "ई घर कु मालिक कु च?"),
    ("गाँव के रास्ते का हाल कौन जाने?", "गौं का बाटा कु हाल कु जाणलू?"),
    ("राम की दुकान का नौकर कौन है?", "राम कि दुकान कु नौकर कु च?"),
    ("खेत के काम का साथी कौन बनेगा?", "डोखरा का काम कु साथी कु बणलू?"),
    ("इस किताब का लेखक कौन है?", "या किताब कु लेखक कु च?"),
    ("दूध का बर्तन कौन लाया?", "दूध कु बासन कु ल्याई?"),
    ("स्कूल का पहला लड़का कौन है?", "स्कूल कु पैलो नौना कु च?"),
    ("पेड़ का फल कौन तोड़ेगा?", "डालू कु फल कु तोड़लू?"),
    ("इस रास्ते का पथिक कौन है?", "ई बाटा कु बटोई कु च?"),
    ("नदी के पानी का स्वाद कौन जाने?", "गाड़ का पाणी कु स्वाद कु जाणलू?"),
    ("घर का दरवाजा कौन खोलेगा?", "घर कु द्वाड़ कु खोललू?"),
    ("गाँव का मुखिया कौन बना?", "गौं कु मुख्या कु बणि?"),
    ("इस खेत का मालिक कौन है?", "ई डोखरा कु मालिक कु च?"),
    ("दुकान का सामान कौन बेचेगा?", "दुकान कु सामान कु बेचलू?"),
    ("पिताजी का छाता कौन लाया?", "बुबा कु छातो कु ल्याई?")
]

def generate_ku_disambiguation(target_count=250):
    pairs = []
    seen = set()

    def add(hi, gbm, rule):
        k = (hi, gbm)
        if k not in seen:
            seen.add(k)
            pairs.append({
                "source_hi": hi,
                "target_gbm": gbm,
                "disambiguation_word": "कु",
                "category": "srinagariya_disambiguation",
                "rule": rule
            })

    # 1. Dual contrastive (50 pairs)
    for hi, gbm in DUAL_KU_FRAMES:
        add(hi, gbm, "disambig_ku_dual_contrastive")

    for head_hi, head_gbm in GENITIVE_KU_PERSON_HEADS:
        add(f"{head_hi} के घर का मालिक कौन है?", f"{head_gbm} का घर कु मालिक कु च?", "disambig_ku_dual_contrastive")
        add(f"{head_hi} के खेत का काम कौन करेगा?", f"{head_gbm} का डोखरा कु काम कु करलू?", "disambig_ku_dual_contrastive")
        add(f"{head_hi} का सामान कौन लाया?", f"{head_gbm} कु सामान कु ल्याई?", "disambig_ku_dual_contrastive")
        add(f"{head_hi} की बात कौन सुनेगा?", f"{head_gbm} कि बात कु सुणलू?", "disambig_ku_dual_contrastive")
        if len([p for p in pairs if p["rule"] == "disambig_ku_dual_contrastive"]) >= 50:
            break

    # 2. Interrogative pronoun (100 pairs)
    for loc_hi, loc_gbm in INTERROGATIVE_KU_LOCS:
        for act_hi, act_gbm in INTERROGATIVE_KU_ACTIONS:
            add(f"{loc_hi} कौन {act_hi}?", f"{loc_gbm} कु {act_gbm}?", "disambig_ku_interrogative")
            add(f"आज {loc_hi} कौन {act_hi}?", f"आज {loc_gbm} कु {act_gbm}?", "disambig_ku_interrogative")
            if len([p for p in pairs if p["rule"] == "disambig_ku_interrogative"]) >= 100:
                break
        if len([p for p in pairs if p["rule"] == "disambig_ku_interrogative"]) >= 100:
            break

    # 3. Genitive postposition (100 pairs)
    for head_hi, head_gbm in GENITIVE_KU_PERSON_HEADS:
        for obj_hi, obj_gbm, pred_hi, pred_gbm in GENITIVE_KU_PERSON_OBJECTS:
            add(f"{head_hi} का {obj_hi} {pred_hi}।", f"{head_gbm} कु {obj_gbm} {pred_gbm}।", "disambig_ku_genitive")
            if len([p for p in pairs if p["rule"] == "disambig_ku_genitive"]) >= 60:
                break
        if len([p for p in pairs if p["rule"] == "disambig_ku_genitive"]) >= 60:
            break

    for head_hi, head_gbm in GENITIVE_KU_PLACE_HEADS:
        for obj_hi, obj_gbm, pred_hi, pred_gbm in GENITIVE_KU_PLACE_OBJECTS:
            add(f"{head_hi} का {obj_hi} {pred_hi}।", f"{head_gbm} कु {obj_gbm} {pred_gbm}।", "disambig_ku_genitive")
            if len([p for p in pairs if p["rule"] == "disambig_ku_genitive"]) >= 100:
                break
        if len([p for p in pairs if p["rule"] == "disambig_ku_genitive"]) >= 100:
            break

    random.shuffle(pairs)
    return pairs[:target_count]


# ==============================================================================
# 3. 'बात' DISAMBIGUATION: SPEECH vs CITRON FRUIT (250 pairs)
# ==============================================================================
BAAT_SUBJECTS = [
    ("मैंने", "मैन"), ("तूने", "तैन"), ("उसने", "व्वैन"), ("हमने", "हमन"),
    ("तुमने", "तुमन"), ("उन्होंने", "उन"), ("राम ने", "रामन"), ("सुरेश ने", "सुरेशन"),
    ("मोहन ने", "मोहनन"), ("राधा ने", "राधान"), ("कमला ने", "कमलान"),
    ("पिताजी ने", "बुबान"), ("माँ ने", "ब्वैन"), ("भाई ने", "भैन"), ("दीदी ने", "दीदीन")
]

BAAT_SPEECH_PREDICATES = [
    ("सच बात कही।", "सांच बात बोलि।"),
    ("झूठी बात नहीं कही।", "कूड बात नि बोलि।"),
    ("जरूरी बात बताई।", "जरूरी बात बतै।"),
    ("अच्छी बात समझाई।", "अच्छि बात समझै।"),
    ("पुरानी बात याद दिलाई।", "पुराणि बात याद दिलै।"),
    ("मन की बात कही।", "मन कि बात बोलि।"),
    ("सीधी बात कही।", "सीधी बात बोलि काम कैरि।"),
    ("पते की बात बताई।", "काम कि बात बतै।"),
    ("अपनी बात पूरी की।", "अपणि बात पूरी कैरि।"),
    ("कल शाम को बात की।", "ब्याळि ब्याखुलि बात कैरि।")
]

BAAT_CITRON_PREDICATES = [
    ("पेड़ से पहाड़ी नीबू तोड़ा।", "डालू बटि बात तोड़ि।"),
    ("खट्टा पहाड़ी नीबू खाया।", "खट्टो बात खै।"),
    ("बाजार से पहाड़ी नीबू खरीदा।", "बजार बटि बात मोळ लि।"),
    ("पहाड़ी नीबू का अचार बनाया।", "बात कु अंचार बणै।"),
    ("पहाड़ी नीबू का रस निकाला।", "बात कु रस निकाळि।"),
    ("पहाड़ी नीबू में नमक मिलाया।", "बात मा लूण मिलै।"),
    ("पका हुआ पहाड़ी नीबू चखा।", "पाको बात चाखि।"),
    ("टोकरी में पहाड़ी नीबू रखा।", "टोकरि मा बात धरि।"),
    ("पहाड़ी नीबू चाकू से काटा।", "बात चाकू न काटि।"),
    ("पहाड़ी नीबू पानी से धोया।", "बात पाणी से धुये।")
]

DUAL_BAAT_TEMPLATES = [
    ("{S} पहाड़ी नीबू खाते हुए अपनी बात कही।", "{S_GBM} बात खांदै अपणि बात बोलि।"),
    ("{S} पहाड़ी नीबू के बारे में कोई बात नहीं की।", "{S_GBM} बात का बारा मा कोइ बात नि कैरि।"),
    ("{S} पहाड़ी नीबू का अचार बनाते हुए बात कर रहा है।", "{S_GBM} बात कु अंचार बणौंदै बात कनु च।"),
    ("{S} धूप में पहाड़ी नीबू खाते हुए जरूरी बात बताई।", "{S_GBM} घाम मा बात खांदै जरूरी बात बतै।"),
    ("{S} पहाड़ी नीबू के दाम की बात मत करो।", "{S_GBM} बात का मोल कि बात जन करा।"),
    ("{S} पहाड़ी नीबू तोड़ते समय सच बात बोली।", "{S_GBM} बात तोड़दा बखत सांच बात बोलि।"),
    ("{S} पहाड़ी नीबू चखते हुए अच्छी बात कही।", "{S_GBM} बात चाखदै अच्छि बात बोलि।"),
    ("{S} पहाड़ी नीबू खाते-खाते पुरानी बात याद करने लगा।", "{S_GBM} बात खांद-खांद पुराणि बात याद कन लगि।")
]

def generate_baat_disambiguation(target_count=250):
    pairs = []
    seen = set()

    def add(hi, gbm, rule):
        k = (hi, gbm)
        if k not in seen:
            seen.add(k)
            pairs.append({
                "source_hi": hi,
                "target_gbm": gbm,
                "disambiguation_word": "बात",
                "category": "srinagariya_disambiguation",
                "rule": rule
            })

    # 1. Dual contrastive (50 pairs)
    for tmpl_hi, tmpl_gbm in DUAL_BAAT_TEMPLATES:
        for s_hi, s_gbm in BAAT_SUBJECTS:
            hi = tmpl_hi.format(S=s_hi)
            gbm = tmpl_gbm.format(S_GBM=s_gbm)
            add(hi, gbm, "disambig_baat_dual_contrastive")
            if len([p for p in pairs if p["rule"] == "disambig_baat_dual_contrastive"]) >= 50:
                break
        if len([p for p in pairs if p["rule"] == "disambig_baat_dual_contrastive"]) >= 50:
            break

    # 2. Speech / Discourse (100 pairs)
    for s_hi, s_gbm in BAAT_SUBJECTS:
        for pred_hi, pred_gbm in BAAT_SPEECH_PREDICATES:
            add(f"{s_hi} {pred_hi}", f"{s_gbm} {pred_gbm}", "disambig_baat_speech")
            if len([p for p in pairs if p["rule"] == "disambig_baat_speech"]) >= 100:
                break
        if len([p for p in pairs if p["rule"] == "disambig_baat_speech"]) >= 100:
            break

    # 3. Citron / Galgal fruit (100 pairs)
    for s_hi, s_gbm in BAAT_SUBJECTS:
        for pred_hi, pred_gbm in BAAT_CITRON_PREDICATES:
            add(f"{s_hi} {pred_hi}", f"{s_gbm} {pred_gbm}", "disambig_baat_citron_fruit")
            if len([p for p in pairs if p["rule"] == "disambig_baat_citron_fruit"]) >= 100:
                break
        if len([p for p in pairs if p["rule"] == "disambig_baat_citron_fruit"]) >= 100:
            break

    random.shuffle(pairs)
    return pairs[:target_count]


# ==============================================================================
# 4. 'दिन' DISAMBIGUATION: DAY NOUN vs GAVE VERB (250 pairs)
# ==============================================================================
DIN_CARDINALS = [
    (1, "एक", "एक"), (2, "दो", "दुई"), (3, "तीन", "तीन"), (4, "चार", "चार"),
    (5, "पाँच", "पांच"), (6, "छह", "छव"), (7, "सात", "सात"), (8, "आठ", "आठ"),
    (9, "नौ", "नौ"), (10, "दस", "दस"), (12, "बारह", "बार"), (15, "पंद्रह", "पनर"),
    (20, "बीस", "बीस"), (30, "तीस", "तीस")
]

DIN_DAY_TEMPLATES = [
    ("वह {N} दिन यहाँ रहेगा।", "उ {N_GBM} दिन यख रौलू।"),
    ("हम {N} दिन बाद गाँव जाएंगे।", "हाम {N_GBM} दिन बाद गौं जाला।"),
    ("{N} दिन से लगातार बारिश हो रही है।", "{N_GBM} दिन बटि लगातार बरखा हुणी च।"),
    ("{N} दिन में यह काम पूरा होगा।", "{N_GBM} दिन मा यो काम पुरो होलु।"),
    ("{N} दिन तक धूप नहीं निकली।", "{N_GBM} दिन तक घाम नि निकळि।"),
    ("{N} दिन पहले वह आया था।", "{N_GBM} दिन पैलि उ ऐ छौ।"),
    ("रास्ते में {N} दिन लगे।", "बाटा मा {N_GBM} दिन लगिन।"),
    ("{N} दिन बाद मेला लगेगा।", "{N_GBM} दिन बाद कौथिक लगलू।")
]

DIN_GAVE_SUBJECTS = [
    ("उसने", "व्वैन"), ("राम ने", "रामन"), ("पिताजी ने", "बुबान"),
    ("माँ ने", "ब्वैन"), ("भाई ने", "भैन"), ("दीदी ने", "दीदीन"),
    ("सुरेश ने", "सुरेशन"), ("मोहन ने", "मोहनन"), ("दुकानदार ने", "दुकानदारन"),
    ("शिक्षक ने", "गुरुजीन"), ("चाचाजी ने", "काकान"), ("दादी ने", "बड्डीन")
]

DIN_GAVE_ITEMS = [
    ("दस रुपये", "दस टका"), ("बीस रुपये", "बीस टका"), ("पचास रुपये", "पचास टका"),
    ("सौ रुपये", "सै टका"), ("नए कपड़े", "नौ लत्ता"), ("ताजे फल", "ताजा फल"),
    ("सुंदर उपहार", "सुघड़ उपहार"), ("पुराने बर्तन", "पुराना बासन"),
    ("जरूरी कागजात", "जरूरी कागज"), ("चांदी के सिक्के", "चांदी का सिक्का"),
    ("मीठे सेब", "मीठा स्यो"), ("बचे हुए पैसे", "बाकि टका"),
    ("पाँच आम", "पांच आम"), ("दो कंबल", "दुई कंबल")
]

DUAL_DIN_TEMPLATES = [
    ("{S} मुझे उसी दिन पैसे दिए।", "{S_GBM} म्यतैं वी दिन टका दिन।"),
    ("{S} दो दिन पहले मुझे किताबें दीं।", "{S_GBM} दुई दिन पैलि म्यतैं किताब दिनि।"),
    ("{S} त्योहार के दिन सबको नए कपड़े दिए।", "{S_GBM} त्यौहार का दिन सबुतैं नौ लत्ता दिन।"),
    ("{S} तीसरे दिन मुझे बचे हुए रुपये दिए।", "{S_GBM} तीजा दिन म्यतैं बाकि टका दिन।"),
    ("{S} हर दिन मुझे समय दिया।", "{S_GBM} हर दिन म्यतैं बखत दिन।"),
    ("{S} मेले के दिन मुझे पैसे दिए।", "{S_GBM} कौथिक का दिन म्यतैं टका दिन।"),
    ("{S} पहले दिन विद्यार्थियों को किताबें दीं।", "{S_GBM} पैला दिन नौनों तैं किताब दिनि।"),
    ("{S} चार दिन बाद मेरी चिट्ठी का जवाब दिया।", "{S_GBM} चार दिन बाद म्यरि चिट्ठी कु जबाब दिन।"),
    ("{S} सर्दियों के दिन गरीबों को कंबल दिए।", "{S_GBM} ह्यूंद का दिन गरीबो तैं कंबल दिन।"),
    ("{S} शादी के दिन सबको दावत दी।", "{S_GBM} ब्यो का दिन सबुतैं दावत दिन।")
]

def generate_din_disambiguation(target_count=250):
    pairs = []
    seen = set()

    def add(hi, gbm, rule):
        k = (hi, gbm)
        if k not in seen:
            seen.add(k)
            pairs.append({
                "source_hi": hi,
                "target_gbm": gbm,
                "disambiguation_word": "दिन",
                "category": "srinagariya_disambiguation",
                "rule": rule
            })

    # 1. Dual contrastive (50 pairs)
    for tmpl_hi, tmpl_gbm in DUAL_DIN_TEMPLATES:
        for s_hi, s_gbm in DIN_GAVE_SUBJECTS:
            hi = tmpl_hi.format(S=s_hi)
            gbm = tmpl_gbm.format(S_GBM=s_gbm)
            add(hi, gbm, "disambig_din_dual_contrastive")
            if len([p for p in pairs if p["rule"] == "disambig_din_dual_contrastive"]) >= 50:
                break
        if len([p for p in pairs if p["rule"] == "disambig_din_dual_contrastive"]) >= 50:
            break

    # 2. Day noun (100 pairs)
    for tmpl_hi, tmpl_gbm in DIN_DAY_TEMPLATES:
        for _, n_hi, n_gbm in DIN_CARDINALS:
            hi = tmpl_hi.format(N=n_hi)
            gbm = tmpl_gbm.format(N_GBM=n_gbm)
            add(hi, gbm, "disambig_din_day_noun")
            if len([p for p in pairs if p["rule"] == "disambig_din_day_noun"]) >= 100:
                break
        if len([p for p in pairs if p["rule"] == "disambig_din_day_noun"]) >= 100:
            break

    # 3. Gave verb (100 pairs)
    for s_hi, s_gbm in DIN_GAVE_SUBJECTS:
        for it_hi, it_gbm in DIN_GAVE_ITEMS:
            add(f"{s_hi} मुझे {it_hi} दिए।", f"{s_gbm} म्यतैं {it_gbm} दिन।", "disambig_din_gave_verb")
            add(f"{s_hi} उसे {it_hi} दिए।", f"{s_gbm} वैतैं {it_gbm} दिन।", "disambig_din_gave_verb")
            if len([p for p in pairs if p["rule"] == "disambig_din_gave_verb"]) >= 100:
                break
        if len([p for p in pairs if p["rule"] == "disambig_din_gave_verb"]) >= 100:
            break

    random.shuffle(pairs)
    return pairs[:target_count]


# ==============================================================================
# 5. 'पर' DISAMBIGUATION: CONJUNCTION vs LOCATIVE (250 pairs)
# ==============================================================================
PAR_SUBJECTS = [
    ("मैंने", "मैन"), ("तूने", "तैन"), ("उसने", "व्वैन"), ("हमने", "हमन"),
    ("तुमने", "तुमन"), ("राम ने", "रामन"), ("सुरेश ने", "सुरेशन"),
    ("मोहन ने", "मोहनन"), ("पिताजी ने", "बुबान"), ("भाई ने", "भैन")
]

PAR_CONJUNCTION_TEMPLATES = [
    ("{S} बुलाया, पर वह नहीं आया।", "{S_GBM} बुलै, पर उ नि ऐ।"),
    ("{S} कोशिश की, पर काम नहीं हुआ।", "{S_GBM} कोसिस कैरि, पर काम नि ह्वे।"),
    ("{S} आवाज दी, पर उसने नहीं सुना।", "{S_GBM} धै लगै, पर व्वैन नि सुणि।"),
    ("{S} दरवाजा खटखटाया, पर किसी ने नहीं खोला।", "{S_GBM} द्वाड़ खटखटै, पर कैनि नि खोळि।"),
    ("{S} सच कहा, पर किसी ने नहीं माना।", "{S_GBM} सांच बोलि, पर कैनि नि मानी।"),
    ("{S} खाना बनाया, पर किसी ने नहीं खाया।", "{S_GBM} खाणा बणै, पर कैनि नि खै।"),
    ("{S} चाय बनाई, पर मीठी नहीं थी।", "{S_GBM} चा बणै, पर मीठि नि छै।"),
    ("{S} खोजा, पर रास्ता नहीं मिला।", "{S_GBM} खोजी, पर बाट नि मिलि।"),
    ("{S} तेज भागा, पर बस छूट गई।", "{S_GBM} तेज भागी, पर बस छूटि गे।"),
    ("{S} चिट्ठी भेजी, पर जवाब नहीं आया।", "{S_GBM} चिट्ठी भेजि, पर जबाब नि ऐ।"),
    ("{S} पैसे दिए, पर सामान नहीं मिला।", "{S_GBM} टका दिन, पर सामान नि मिलि।"),
    ("{S} दवा ली, पर दर्द कम नहीं हुआ।", "{S_GBM} ओखद लीनि, पर पीड़ा कम नि ह्वे।")
]

PAR_LOCATIVE_SURFACES = [
    ("मेज पर", "मेज पर"), ("छाजे पर", "छाजा पर"), ("जमीन पर", "जमीन पर"),
    ("पत्थर पर", "ढुंगा पर"), ("रास्ते पर", "बाटा पर"), ("दीवार पर", "भीत पर"),
    ("पेड़ पर", "डालू पर"), ("पुल पर", "पुळ पर"), ("चढ़ाई पर", "उकाल पर"),
    ("सिर पर", "मूंड पर"), ("दरवाजे पर", "द्वाड़ पर"), ("पहाड़ पर", "डांडा पर")
]

PAR_LOCATIVE_ITEMS = [
    ("किताब", "किताब"), ("रोटी", "रोटी"), ("लोटा", "लोटो"),
    ("कपड़े", "लत्ता"), ("फल", "फल"), ("बर्फ", "ह्युं"),
    ("बंदर", "बान्दर"), ("चिड़िया", "चिड़ि"), ("ताला", "ताळो")
]

DUAL_PAR_FRAMES = [
    ("किताब मेज पर थी, पर मुझे नहीं मिली।", "किताब मेज पर छै, पर म्यतैं नि मिलि।"),
    ("चिड़िया पेड़ पर बैठी, पर गाई नहीं।", "चिड़ि डालू पर बैठी, पर गै नि।"),
    ("वह रास्ते पर खड़ा था, पर बोला नहीं।", "उ बाटा पर खड़ो छौ, पर बोलि नि।"),
    ("चढ़ाई पर बर्फ थी, पर हम चढ़ गए।", "उकाल पर ह्युं छै, पर हाम चड़ि ग्यां।"),
    ("छत पर कपड़े रखे थे, पर भीग गए।", "छाजा पर लत्ता धर्या छा, पर भीजि गेनी।"),
    ("दीवार पर लिखा था, पर साफ नहीं दिखा।", "भीत पर लिख्युं छौ, पर साफ नि दिखी।"),
    ("पुल पर भीड़ थी, पर गाड़ी निकल गई।", "पुळ पर भीड़ छै, पर गाड़ी निकळि गे।"),
    ("पेड़ पर फल लगे थे, पर पके नहीं थे।", "डालू पर फल लग्यां छा, पर पाक्यां नि छा।"),
    ("सिर पर भारी बोझ था, पर वह रुका नहीं।", "मूंड पर भारी बोझ छौ, पर उ रुकि नि।"),
    ("रास्ते पर कांटे थे, पर वह चलता रहा।", "बाटा पर कांटा छा, पर उ हिंडदो रै।")
]

def generate_par_disambiguation(target_count=250):
    pairs = []
    seen = set()

    def add(hi, gbm, rule):
        k = (hi, gbm)
        if k not in seen:
            seen.add(k)
            pairs.append({
                "source_hi": hi,
                "target_gbm": gbm,
                "disambiguation_word": "पर",
                "category": "srinagariya_disambiguation",
                "rule": rule
            })

    # 1. Dual contrastive (50 pairs)
    for hi, gbm in DUAL_PAR_FRAMES:
        add(hi, gbm, "disambig_par_dual_contrastive")

    for s_hi, s_gbm in [("राम", "राम"), ("सुरेश", "सुरेश"), ("मोहन", "मोहन"), ("वह", "उ")]:
        for l_hi, l_gbm in PAR_LOCATIVE_SURFACES[:10]:
            add(f"{s_hi} {l_hi} गया, पर कोई नहीं मिला।", f"{s_gbm} {l_gbm} गे, पर कोइ नि मिलि।", "disambig_par_dual_contrastive")
            add(f"{s_hi} {l_hi} बैठा, पर उठा नहीं।", f"{s_gbm} {l_gbm} बैठि, पर उठि नि।", "disambig_par_dual_contrastive")
            if len([p for p in pairs if p["rule"] == "disambig_par_dual_contrastive"]) >= 50:
                break
        if len([p for p in pairs if p["rule"] == "disambig_par_dual_contrastive"]) >= 50:
            break

    # 2. Conjunction 'लेकिन / परन्तु' (100 pairs)
    for tmpl_hi, tmpl_gbm in PAR_CONJUNCTION_TEMPLATES:
        for s_hi, s_gbm in PAR_SUBJECTS:
            hi = tmpl_hi.format(S=s_hi)
            gbm = tmpl_gbm.format(S_GBM=s_gbm)
            add(hi, gbm, "disambig_par_conjunction")
            if len([p for p in pairs if p["rule"] == "disambig_par_conjunction"]) >= 100:
                break
        if len([p for p in pairs if p["rule"] == "disambig_par_conjunction"]) >= 100:
            break

    # 3. Locative postposition (100 pairs)
    for surf_hi, surf_gbm in PAR_LOCATIVE_SURFACES:
        for it_hi, it_gbm in PAR_LOCATIVE_ITEMS:
            add(f"{surf_hi} {it_hi} रखी है।", f"{surf_gbm} {it_gbm} धर्युं च।", "disambig_par_locative")
            add(f"{surf_hi} {it_hi} मत रखो।", f"{surf_gbm} {it_gbm} जन धरा।", "disambig_par_locative")
            if len([p for p in pairs if p["rule"] == "disambig_par_locative"]) >= 100:
                break
        if len([p for p in pairs if p["rule"] == "disambig_par_locative"]) >= 100:
            break

    random.shuffle(pairs)
    return pairs[:target_count]


# ==============================================================================
# 6. 'खुद' DISAMBIGUATION: EMOTIONAL LONGING vs REFLEXIVE (250 pairs)
# ==============================================================================
KHUD_EXPERIENCERS = [
    ("मुझे", "म्यतैं"), ("उसे", "वैतैं"), ("हमें", "हमुतैं"),
    ("तुम्हें", "तुमतैं"), ("उन्हें", "उतैं"), ("राम को", "रामतैं"),
    ("मोहन को", "मोहनतैं"), ("सुरेश को", "सुरेशतैं"), ("माँ को", "ब्वै तैं"),
    ("बहन को", "भैणि तैं"), ("पिताजी को", "बुबा तैं"), ("दादी को", "बड्डी तैं"),
    ("भाई को", "भै तैं")
]

KHUD_TARGETS_MISSED = [
    ("गाँव की", "गौं कि"), ("घर की", "घर कि"), ("माँ की", "ब्वै कि"),
    ("बच्चों की", "नौनों कि"), ("दोस्तों की", "संगियों कि"), ("पहाड़ की", "डांडा कि"),
    ("मायके की", "मैत कि"), ("बचपन की", "नान्तिण कि"), ("पुरानी बातों की", "पुराणि बातों कि"),
    ("खेत-खलिहान की", "डोखरा-खळ्यान कि")
]

KHUD_REFLEXIVE_SUBJECTS = [
    ("मैंने खुद", "मैन अफी"), ("तूने खुद", "तैन अफी"), ("उसने खुद", "व्वैन अफी"),
    ("हमने खुद", "हमन अफी"), ("तुमने खुद", "तुमन अफी"), ("उन्होंने खुद", "उन अफी"),
    ("राम ने खुद", "रामन अफी"), ("मोहन ने खुद", "मोहनन अफी"), ("सुरेश ने खुद", "सुरेशन अफी"),
    ("पिताजी ने खुद", "बुबान अफी"), ("माँ ने खुद", "ब्वैन अफी"), ("भाई ने खुद", "भैन अफी"),
    ("दीदी ने खुद", "दीदीन अफी")
]

KHUD_REFLEXIVE_ACTIONS = [
    ("खाना बनाया।", "खाणा बणै।"), ("पानी भरा।", "पाणी भरि।"),
    ("किताब पढ़ी।", "किताब पढ़ी।"), ("घर साफ किया।", "घर साफ कैरि।"),
    ("चाय बनाई।", "चा बणै।"), ("रास्ता खोजा।", "बाट खोजी।"),
    ("कपड़े धोए।", "लत्ता धुये।"), ("पेड़ लगाया।", "डालू लगै।"),
    ("चिट्ठी लिखी।", "चिट्ठी लिखि।"), ("दरवाजा खोला।", "द्वाड़ खोळि।"),
    ("सामान उठाया।", "सामान उठै।"), ("खेत जोता।", "डोखरा जोति।")
]

DUAL_KHUD_TEMPLATES = [
    ("{S} खुद बोला कि मुझे गाँव की याद आ रही है।", "{S_GBM} अफी बोलि कि म्यतैं गौं कि खुद आणि च।"),
    ("{S} ने खुद कहा कि मुझे घर की याद सताती है।", "{S_GBM}न अफी बोलि कि म्यतैं घर कि खुद सतांदि।"),
    ("मुझे खुद {S} की बहुत याद आती है।", "म्यतैं अफी {S_GBM} कि भौत खुद आंदि।"),
    ("{S} खुद परदेस गया पर उसे गाँव की याद सताती है।", "{S_GBM} अफी परदेस गे पर वैतैं गौं कि खुद सतांदि।"),
    ("{S} ने खुद माँ की याद में चिट्ठी लिखी।", "{S_GBM}न अफी ब्वै कि खुद मा चिट्ठी लिखि।"),
    ("तुम खुद बताओ तुम्हें {S} की याद आ रही है या नहीं।", "तुम अफी बोला तुमतैं {S_GBM} कि खुद आणि च कि नि।"),
    ("{S} खुद चलकर आया क्योंकि उसे घर की याद आई।", "{S_GBM} अफी हिंडिकै ऐ किलैकि वैतैं घर कि खुद ऐ।"),
    ("{S} ने खुद स्वीकार किया कि परदेस में याद सताती है।", "{S_GBM}न अफी मानी कि परदेस मा खुद सतांदि।"),
    ("हमने खुद देखा कि {S} को अपनी मिट्टी की याद है।", "हमन अफी देखि कि {S_GBM} तैं अपणि माटि कि खुद च।"),
    ("{S} खुद रो पड़ा जब उसे पुराने दिनों की याद आई।", "{S_GBM} अफी रोइ गे जब वैतैं पुराना दिनों कि खुद ऐ।")
]

def generate_khud_disambiguation(target_count=250):
    pairs = []
    seen = set()

    def add(hi, gbm, rule):
        k = (hi, gbm)
        if k not in seen:
            seen.add(k)
            pairs.append({
                "source_hi": hi,
                "target_gbm": gbm,
                "disambiguation_word": "खुद",
                "category": "srinagariya_disambiguation",
                "rule": rule
            })

    # 1. Dual contrastive (50 pairs)
    for tmpl_hi, tmpl_gbm in DUAL_KHUD_TEMPLATES:
        for p_hi, p_gbm in [("राम", "राम"), ("सुरेश", "सुरेश"), ("मोहन", "मोहन"), ("भाई", "भै"), ("बहन", "भैणि"), ("दोस्त", "संगी"), ("काका", "काका"), ("मामा", "मामा")]:
            hi = tmpl_hi.format(S=p_hi)
            gbm = tmpl_gbm.format(S_GBM=p_gbm)
            add(hi, gbm, "disambig_khud_dual_contrastive")
            if len([p for p in pairs if p["rule"] == "disambig_khud_dual_contrastive"]) >= 50:
                break
        if len([p for p in pairs if p["rule"] == "disambig_khud_dual_contrastive"]) >= 50:
            break

    # 2. Emotional longing noun ('याद' -> 'खुद') (100 pairs)
    for exp_hi, exp_gbm in KHUD_EXPERIENCERS:
        for tgt_hi, tgt_gbm in KHUD_TARGETS_MISSED:
            add(f"{exp_hi} {tgt_hi} बहुत याद आती है।", f"{exp_gbm} {tgt_gbm} भौत खुद आंदि।", "disambig_khud_longing_noun")
            add(f"{exp_hi} {tgt_hi} याद आ रही है।", f"{exp_gbm} {tgt_gbm} खुद आणि च।", "disambig_khud_longing_noun")
            if len([p for p in pairs if p["rule"] == "disambig_khud_longing_noun"]) >= 100:
                break
        if len([p for p in pairs if p["rule"] == "disambig_khud_longing_noun"]) >= 100:
            break

    # 3. Reflexive pronoun ('खुद' -> 'अफी') (100 pairs)
    for s_hi, s_gbm in KHUD_REFLEXIVE_SUBJECTS:
        for v_hi, v_gbm in KHUD_REFLEXIVE_ACTIONS:
            add(f"{s_hi} {v_hi}", f"{s_gbm} {v_gbm}", "disambig_khud_reflexive_afi")
            if len([p for p in pairs if p["rule"] == "disambig_khud_reflexive_afi"]) >= 100:
                break
        if len([p for p in pairs if p["rule"] == "disambig_khud_reflexive_afi"]) >= 100:
            break

    random.shuffle(pairs)
    return pairs[:target_count]


# ==============================================================================
# MAIN ENGINE
# ==============================================================================
def main():
    print("=" * 70)
    print("SRINAGARIYA LEXICAL DISAMBIGUATION GENERATOR (1,500 PAIRS)")
    print("Targeting: जन, कु, बात, दिन, पर, खुद")
    print("=" * 70)

    jan_pairs = generate_jan_disambiguation(target_count=250)
    print(f"[1/6] 'जन' (Prohibitive vs Simile): {len(jan_pairs)} pairs")

    ku_pairs = generate_ku_disambiguation(target_count=250)
    print(f"[2/6] 'कु' (Interrogative vs Genitive): {len(ku_pairs)} pairs")

    baat_pairs = generate_baat_disambiguation(target_count=250)
    print(f"[3/6] 'बात' (Speech vs Citron fruit): {len(baat_pairs)} pairs")

    din_pairs = generate_din_disambiguation(target_count=250)
    print(f"[4/6] 'दिन' (Day noun vs Gave verb): {len(din_pairs)} pairs")

    par_pairs = generate_par_disambiguation(target_count=250)
    print(f"[5/6] 'पर' (Conjunction vs Locative): {len(par_pairs)} pairs")

    khud_pairs = generate_khud_disambiguation(target_count=250)
    print(f"[6/6] 'खुद' (Longing noun vs Reflexive 'अफी'): {len(khud_pairs)} pairs")

    all_pairs = jan_pairs + ku_pairs + baat_pairs + din_pairs + par_pairs + khud_pairs

    # Deduplicate strictly
    unique_pairs = []
    seen = set()
    for r in all_pairs:
        k = (r["source_hi"], r["target_gbm"])
        if k not in seen:
            seen.add(k)
            unique_pairs.append(r)

    print(f"\nTotal unique pairs: {len(unique_pairs)}")

    # Verification: Ensure no Hindi 'खुद' leaked into Garhwali reflexive!
    reflexive_leaks = [
        p for p in unique_pairs
        if p.get("disambiguation_word") == "खुद" and p["rule"] == "disambig_khud_reflexive_afi" and "खुद" in p["target_gbm"]
    ]
    if reflexive_leaks:
        print(f"[WARNING] Leaked 'खुद' in reflexive Garhwali: {len(reflexive_leaks)}")
        for leak in reflexive_leaks[:3]:
            print(f"  HI: {leak['source_hi']} | GBM: {leak['target_gbm']}")
        raise ValueError("Reflexive 'खुद' leakage detected!")

    out_file = Path("v4_preparation/grammar_matrices/srinagariya_disambiguation_pairs.jsonl")
    out_file.parent.mkdir(parents=True, exist_ok=True)

    with open(out_file, "w", encoding="utf-8") as f:
        for r in unique_pairs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"\nSuccessfully saved disambiguation matrix pairs to: {out_file}")

    # Statistics
    by_word = Counter(r["disambiguation_word"] for r in unique_pairs)
    by_rule = Counter(r["rule"] for r in unique_pairs)

    print("\n" + "=" * 70)
    print("DISAMBIGUATION STATISTICS BY TARGET WORD:")
    print("=" * 70)
    for word, count in sorted(by_word.items()):
        print(f"  Word '{word}': {count:4d} pairs")

    print("\nDISAMBIGUATION STATISTICS BY RULE:")
    print("=" * 70)
    for rule, count in sorted(by_rule.items(), key=lambda x: -x[1]):
        print(f"  {rule:35s}: {count:4d} pairs")

    print("=" * 70)
    print(f"GRAND TOTAL: {len(unique_pairs)} pairs")
    print("=" * 70)


if __name__ == "__main__":
    main()
