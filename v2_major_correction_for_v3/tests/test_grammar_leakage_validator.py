"""Exhaustive tests for Devanagari grammar leakage validator.

Verifies:
1. Positive Hindi leakage triggers expected grammar rules with Devanagari boundaries.
2. Negative non-leakage controls do NOT produce false positives on substrings or valid Garhwali forms.
3. Quality module grammar_flags() functions correctly.
4. YAML and JSONL rule definitions stay 100% in parity.
"""

from __future__ import annotations

import json
from pathlib import Path
import re
import yaml

from garhwali_mt.quality import grammar_flags


def test_devanagari_copula_present_leakage():
    leakages = [
        "मि ठीक हूँ।",
        "तू कै हो?",
        "उ म्यर भाई है।",
        "वे ठीक हैं।",
        "हाँ, है।",
    ]
    for text in leakages:
        flags = [f["rule_id"] for f in grammar_flags(text, "gbm")]
        assert "copula_present" in flags, f"Expected copula_present in {text}, got {flags}"


def test_devanagari_copula_present_negatives():
    clean = [
        "मि ठीक छौं।",
        "तू कै छै?",
        "उ म्यर भाई च।",
        "वे ठीक छन।",
        "हैसियत",
        "होशियार",
        "हूँकार",
    ]
    for text in clean:
        flags = [f["rule_id"] for f in grammar_flags(text, "gbm")]
        assert "copula_present" not in flags, f"False positive copula_present in {text}"


def test_devanagari_copula_past_leakage():
    leakages = [
        "उ घौर पर था।",
        "ब्वै बिमार थी।",
        "सब खेत मा थे।",
        "महिलाएं थीं।",
    ]
    for text in leakages:
        flags = [f["rule_id"] for f in grammar_flags(text, "gbm")]
        assert "copula_past" in flags, f"Expected copula_past in {text}, got {flags}"


def test_devanagari_copula_past_negatives():
    clean = [
        "उ घौर पर छौ।",
        "ब्वै बिमार छी।",
        "सब खेत मा छा।",
        "थाली मा खाणु खा।",
        "हाथी आयो।",
        "साथी दगड़ चल।",
    ]
    for text in clean:
        flags = [f["rule_id"] for f in grammar_flags(text, "gbm")]
        assert "copula_past" not in flags, f"False positive copula_past in {text}"


def test_devanagari_ergative_ne_leakage():
    leakages = [
        "राम ने खाया।",
        "ब्वै ने कयो थो।",
        "दादाजी ने समझायो।",
    ]
    for text in leakages:
        flags = [f["rule_id"] for f in grammar_flags(text, "gbm")]
        assert "past_perfective_transitive" in flags, f"Expected ergative in {text}, got {flags}"


def test_devanagari_ergative_ne_negatives():
    clean = [
        "रामन खायो।",
        "ब्वैन कयो थो।",
        "दादाजीन समझायो।",
        "सामने डाळो च।",
        "अपणे काम मा ध्यान द्या।",
        "नेपाली आदिम।",
        "नेत्रदान।",
    ]
    for text in clean:
        flags = [f["rule_id"] for f in grammar_flags(text, "gbm")]
        assert "past_perfective_transitive" not in flags, f"False positive ergative in {text}"


def test_devanagari_future_leakage():
    leakages = [
        "मैं कल आऊँगा।",
        "मि आऊंगा।",
        "मि काम करूँगा।",
        "उ भोल करेगा।",
        "उ भोल करेगी।",
        "हम सब जाएँगे।",
        "तू क्या करोगे?",
        "वे खाएंगे।",
    ]
    for text in leakages:
        flags = [f["rule_id"] for f in grammar_flags(text, "gbm")]
        assert "future_hindi" in flags, f"Expected future_hindi in {text}, got {flags}"


def test_devanagari_future_negatives():
    clean = [
        "मि भोल औलो।",
        "उ भोल करलो।",
        "उ भोल औलि।",
        "हम भोल जौला।",
        "तू क्या करलै?",
        "गाड़ी ऐ गे।",
        "गंगा का किनारा।",
        "दरोगा आयो।",
        "सगा भाई।",
    ]
    for text in clean:
        flags = [f["rule_id"] for f in grammar_flags(text, "gbm")]
        assert "future_hindi" not in flags, f"False positive future_hindi in {text}"


def test_devanagari_conjunctive_participle():
    assert "conjunctive_participle" in [f["rule_id"] for f in grammar_flags("खा करके जाओ।", "gbm")]
    clean_participles = [
        "काम करिक घौर जै।",
        "देखिक खुशी ह्वे।",
        "खाइक जावा।",
        "जैइक देखा।",
        "नौकरिक तलाश मा।",
    ]
    for text in clean_participles:
        flags = [f["rule_id"] for f in grammar_flags(text, "gbm")]
        assert "conjunctive_participle" not in flags, f"False positive conjunctive_participle in {text}"


def test_devanagari_postposition_leakage_and_negatives():
    # Locative में vs मा
    assert "postposition_locative" in [f["rule_id"] for f in grammar_flags("घर में सब ठीक छन।", "gbm")]
    assert "postposition_locative" not in [f["rule_id"] for f in grammar_flags("घर मा सब ठीक छन।", "gbm")]
    assert "postposition_locative" not in [f["rule_id"] for f in grammar_flags("हमें बताओ।", "gbm")]

    # Dative को vs तै/तैं
    assert "postposition_dative" in [f["rule_id"] for f in grammar_flags("पिताजी को नमस्कार।", "gbm")]
    assert "postposition_dative" not in [f["rule_id"] for f in grammar_flags("बाबू तैं नमस्कार।", "gbm")]
    assert "postposition_dative" not in [f["rule_id"] for f in grammar_flags("कौतिक मा ग्या।", "gbm")]
    assert "postposition_dative" not in [f["rule_id"] for f in grammar_flags("कोयला खदान।", "gbm")]

    # Genitive के vs कु/की/का
    assert "postposition_genitive" in [f["rule_id"] for f in grammar_flags("मोहन के दो बेटे छन।", "gbm")]
    assert "postposition_genitive" not in [f["rule_id"] for f in grammar_flags("मोहन का दुई बेटा छन।", "gbm")]
    assert "postposition_genitive" not in [f["rule_id"] for f in grammar_flags("केले खावा।", "gbm")]
    assert "postposition_genitive" not in [f["rule_id"] for f in grammar_flags("केवल तुम।", "gbm")]


def test_devanagari_pronouns_negation_question_words():
    assert "pronouns_personal" in [f["rule_id"] for f in grammar_flags("मेरा नाम रमेश च।", "gbm")]
    assert "pronouns_personal" not in [f["rule_id"] for f in grammar_flags("म्यर नौं रमेश च।", "gbm")]
    assert "pronouns_personal" not in [f["rule_id"] for f in grammar_flags("मेरीगोल्ड फूल।", "gbm")]

    assert "negation" in [f["rule_id"] for f in grammar_flags("क्वे बात नहीं।", "gbm")]
    assert "negation" not in [f["rule_id"] for f in grammar_flags("क्वे बात नि।", "gbm")]

    assert "question_words" in [f["rule_id"] for f in grammar_flags("तू कहाँ जाणु छै?", "gbm")]
    assert "question_words" not in [f["rule_id"] for f in grammar_flags("तू कख जाणु छै?", "gbm")]


def test_v3_grammar_rules_yaml_jsonl_parity():
    bundle_root = Path(__file__).resolve().parent.parent
    if (bundle_root / "grammar_and_lexicon").exists():
        v3_root = bundle_root
    else:
        v3_root = bundle_root / "v2_major_correction_for_v3"

    yaml_path = v3_root / "configs" / "gbm_grammar_rules.yaml"
    jsonl_path = v3_root / "grammar_and_lexicon" / "grammar_rules_expanded_conservative.jsonl"

    assert yaml_path.exists(), f"Missing {yaml_path}"
    assert jsonl_path.exists(), f"Missing {jsonl_path}"

    with open(yaml_path, encoding="utf-8") as f:
        yaml_rules = yaml.safe_load(f)

    jsonl_rules = []
    with open(jsonl_path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                jsonl_rules.append(json.loads(line))

    assert len(yaml_rules) == 20
    assert len(jsonl_rules) == 20

    for yr, jr in zip(yaml_rules, jsonl_rules):
        assert yr["id"] == jr["id"]
        assert yr.get("violation_regex") == jr.get("violation_regex")
        if yr.get("violation_regex"):
            pat = re.compile(yr["violation_regex"])
            assert "" not in yr["violation_regex"]
            if yr["id"] in {"copula_present", "copula_past", "postposition_locative_ma", "negation_ni_na"}:
                assert r"" not in yr["violation_regex"]
