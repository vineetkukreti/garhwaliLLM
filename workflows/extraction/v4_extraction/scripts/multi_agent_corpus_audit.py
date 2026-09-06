#!/usr/bin/env python3
"""
multi_agent_corpus_audit.py

Simulates the 5-member Srinagariya Linguistic Inspection Board:
1. Pandit Srinath Shastri (Dialect Purist & Srinagariya Authenticity Lead)
2. Dr. Vidyadhar Joshi (Morphosyntax & Structural Grammar Guardian)
3. Savitri Devi Dhyani (Cultural Lexicon & Material Culture Verifier)
4. Prof. Anand Uniyal (Polysemy & Disambiguation Specialist)
5. Vikram Negi (Lead ML Corpus Quality & Verification Engineer)

Audits every single pair across:
- data/staging/v4_splits/train.jsonl
- data/staging/v4_splits/validation.jsonl
- data/staging/v4_splits/test.jsonl

Outputs detailed reports per agent to:
- reports/multi_agent_audit/
"""

import json
import re
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

# Paths
WORKSPACE = Path("/home/vineet/Desktop/Garhwali MT model")
SPLITS_DIR = WORKSPACE / "data/staging/v4_splits"
REPORT_DIR = WORKSPACE / "reports/multi_agent_audit"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Word boundary pattern for Devanagari
_L = r"(?:(?<=[\s\u0964\u0965।,!?\"\'\(\)\[\]{}«»])|^)"
_R = r"(?:(?=[\s\u0964\u0965।,!?\"\'\(\)\[\]{}«»])|$)"

def dev_word(*words):
    escaped = [re.escape(w) for w in words]
    return re.compile(rf"{_L}(?:{'|'.join(escaped)}){_R}")

# ==============================================================================
# AGENT 1: PANDIT SRINATH SHASTRI (Dialect Purist)
# ==============================================================================
# Kumaoni & Non-Srinagariya Leaks
RE_KUMAONI_POSTPOSITIONS = dev_word("कणी", "लिजी", "लगे", "कणि")
RE_KUMAONI_COPULAS = dev_word("छ्या", "छ्यो", "छीं", "छौ")
RE_KUMAONI_ISOLATED_LE = dev_word("ले")
RE_KUMAONI_LEXICON = dev_word("नानतिन", "कैल", "ओगल", "बूबू", "दगड़े", "कैलै", "नातिन", "झिक्क", "बौ")

def audit_dialect_shastri(hi: str, gbm: str, meta: dict) -> list:
    flags = []
    # 1. Kumaoni postpositions
    if RE_KUMAONI_POSTPOSITIONS.search(gbm):
        match = RE_KUMAONI_POSTPOSITIONS.search(gbm).group()
        flags.append(f"SHASTRI_FLAG: Kumaoni postposition '{match}' detected in Garhwali target")
    # 2. Kumaoni copulas
    if RE_KUMAONI_COPULAS.search(gbm):
        match = RE_KUMAONI_COPULAS.search(gbm).group()
        flags.append(f"SHASTRI_FLAG: Kumaoni past copula '{match}' detected in Garhwali target")
    # 3. Kumaoni isolated 'ले'
    if RE_KUMAONI_ISOLATED_LE.search(gbm):
        flags.append("SHASTRI_FLAG: Kumaoni isolated agentive/emphatic marker 'ले' detected (Srinagariya uses fused '-न' or 'भी')")
    # 4. Kumaoni exclusive lexicon
    if RE_KUMAONI_LEXICON.search(gbm):
        match = RE_KUMAONI_LEXICON.search(gbm).group()
        flags.append(f"SHASTRI_FLAG: Kumaoni lexical word '{match}' detected (not standard Srinagariya)")
    return flags


# ==============================================================================
# AGENT 2: DR. VIDYADHAR JOSHI (Morphosyntax & Grammar Guardian)
# ==============================================================================
RE_HIN_PROHIBITIVE = dev_word("मत")
RE_GBM_PROHIBITIVE_LEAK = dev_word("मत")
RE_GBM_PROHIBITIVE_VALID = dev_word("जन", "झनि", "जौ", "झन्")

RE_HIN_ERGATIVE = dev_word(
    "मैंने", "मैने", "तूने", "तू ने", "तुमने", "तुम ने", "उसने", "उस ने",
    "हमने", "हम ने", "उन्होंने", "उन्होने", "उन ने", "किसने", "किस ने",
    "किन्होंने", "आपने", "आप ने", "ने"
)
RE_GBM_ERGATIVE_LEAK = dev_word("ने")
RE_GBM_ERGATIVE_VALID = dev_word(
    "मैन", "मैंन", "मिन", "मींन", "तैन", "तैंन", "तिन", "तुमन", "तुमुन",
    "व्वैन", "वैन", "वैंन", "वेन", "यैन", "येन", "हमन", "हामुन", "हामन",
    "उन", "ऊन", "उनन", "इन", "ईन", "इनन", "क्यैन", "किन", "जैन", "जुन"
)
RE_GBM_NOUN_ERGATIVE = re.compile(r"[\u0900-\u097F]+न" + _R)

RE_HABITUAL_COPULA = re.compile(
    rf"{_L}(?!मदद|याद|चाँद|स्वाद|शादी|विवाद|मुराद|दाद|फरियाद|बुनियाद|उम्मीद|शरद|दर्द|मर्द|हमदर्द)"
    rf"(\S*?द[ािीुूेैोौंँ]?|[^\s]+(?:दान|दिन))\s+(?:च|छ|छन|छै|छौ|छा|छी|छौं){_R}"
)

def audit_grammar_joshi(hi: str, gbm: str, meta: dict) -> list:
    flags = []
    # 1. Prohibitive Gate
    if RE_GBM_PROHIBITIVE_LEAK.search(gbm):
        flags.append("JOSHI_FLAG: Hindi prohibitive 'मत' leaked unmapped into Garhwali target")
    if RE_HIN_PROHIBITIVE.search(hi) and not RE_GBM_PROHIBITIVE_VALID.search(gbm):
        flags.append("JOSHI_FLAG: Hindi source has prohibitive 'मत' but Garhwali target lacks 'जन/झनि'")
    
    # 2. Ergative Gate
    if RE_GBM_ERGATIVE_LEAK.search(gbm):
        flags.append("JOSHI_FLAG: Hindi isolated ergative 'ने' leaked into Garhwali target")
    if RE_HIN_ERGATIVE.search(hi):
        has_pronoun = bool(RE_GBM_ERGATIVE_VALID.search(gbm))
        has_noun_suffix = bool(RE_GBM_NOUN_ERGATIVE.search(gbm))
        if not (has_pronoun or has_noun_suffix):
            flags.append("JOSHI_FLAG: Hindi source has ergative 'ने', but Garhwali target lacks fused '-न' marker")
            
    # 3. Habitual Zero-Copula Gate
    if RE_HABITUAL_COPULA.search(gbm):
        match = RE_HABITUAL_COPULA.search(gbm).group()
        flags.append(f"JOSHI_FLAG: Redundant copula appended to habitual verb: '{match}'")
        
    return flags


# ==============================================================================
# AGENT 3: SAVITRI DEVI DHYANI (Cultural Lexicon & Material Culture)
# ==============================================================================
RE_HIN_CURRENCY = dev_word("रुपये", "रुपया", "रुपयों", "रुपिया", "रु.")
RE_GBM_CURRENCY_LEAK = dev_word("रुपये", "रुपया", "रुपयों")
RE_GBM_CURRENCY_VALID = dev_word("टका", "टकै", "टको", "रुप्या")

CRITICAL_LEXICAL_MAPPINGS = [
    ("रास्ता", "बाट", ["बाट", "बाटो", "बाटा", "डगर"]),
    ("बाहर", "भैर", ["भैर", "भित्ते"]),
    ("अंदर", "भितर", ["भितर", "भीतर"]),
    ("बकरी", "बाखरि", ["बाखरि", "बाखरो", "बाखरा", "बाखरियों"]),
    ("गाय", "गौ", ["गौ", "गो", "गौ माता"]),
    ("दीवार", "भीत", ["भीत", "भीता"]),
    ("बूढ़ा", "डोखरा", ["डोखरा", "डोखरी", "बुजुर्ग", "बूढा"]),
    ("दुकानदार", "पंस्यारी", ["पंस्यारी", "दुकानदार"]),
]

CULTURAL_JEWELS = [
    "पोलिया", "धगुलि", "नथुली", "सिराणी", "उरख्याळो", "कांगलो", "कामळो",
    "पाळिंगा", "काफली", "मंडुवा", "झंगोरा", "हंसुलि", "झांपि", "घासीला", "बुआरी"
]

def audit_lexicon_dhyani(hi: str, gbm: str, meta: dict) -> tuple:
    flags = []
    jewels_found = []
    
    # 1. Currency
    if RE_GBM_CURRENCY_LEAK.search(gbm):
        flags.append("DHYANI_FLAG: Leaked Hindi 'रुपये/रुपया' into Garhwali target (expected 'टका')")
    elif RE_HIN_CURRENCY.search(hi) and not RE_GBM_CURRENCY_VALID.search(gbm):
        flags.append("DHYANI_FLAG: Hindi source has currency 'रुपये' but Garhwali target lacks 'टका'")
        
    # 2. Inner Lexical Leakage
    for hin_w, gbm_w, valids in CRITICAL_LEXICAL_MAPPINGS:
        if dev_word(hin_w).search(hi):
            if dev_word(hin_w).search(gbm):
                flags.append(f"DHYANI_FLAG: Hindi word '{hin_w}' leaked unmapped into Garhwali (expected '{gbm_w}')")
            elif not any(dev_word(v).search(gbm) for v in valids):
                flags.append(f"DHYANI_FLAG: Hindi word '{hin_w}' lacks native Srinagariya equivalent '{gbm_w}' in target")
                
    # 3. Cultural jewels detection
    for j in CULTURAL_JEWELS:
        if j in gbm:
            jewels_found.append(j)
            
    return flags, jewels_found


# ==============================================================================
# AGENT 4: PROF. ANAND UNIYAL (Semantic Polysemy & Disambiguation)
# ==============================================================================
RE_KHUD_LONGING = dev_word("याद", "स्मरण", "यादें")
RE_KHUD_REFLEXIVE = dev_word("खुद", "स्वयं", "अपने आप")
RE_GBM_KHUD = dev_word("खुद")
RE_GBM_AFEE = dev_word("अफी", "आपु", "अपी")

def audit_polysemy_uniyal(hi: str, gbm: str, meta: dict) -> list:
    flags = []
    
    # 1. Check 'खुद': Longing vs Reflexive
    # Rule: If Hindi source has reflexive 'खुद/स्वयं', Garhwali MUST use 'अफी/आपु', NOT 'खुद'!
    if RE_KHUD_REFLEXIVE.search(hi):
        if RE_GBM_KHUD.search(gbm):
            flags.append("UNIYAL_FLAG: Fatal Polysemy Error! Hindi reflexive 'खुद' translated as Garhwali 'खुद' (which means homesick longing). Must be 'अफी/आपु'!")
        elif not RE_GBM_AFEE.search(gbm):
            # Check if it has reflexive
            pass
            
    # 2. Check 'जन': Prohibitive vs Simile
    # Prohibitive in Garhwali is 'जन' + verb (जन जावा, जन करा).
    # Simile in Garhwali is noun + 'जन' / 'जसो' (फूल जन, हिम जसो).
    # Ensure 'जन' is not used as negative statement 'नहीं'
    if dev_word("जन").search(gbm):
        if dev_word("नहीं", "ना").search(hi) and not dev_word("मत").search(hi):
            # Check if this was regular negative rather than imperative
            if re.search(r"(?:है|था|थी|थे|हूँ|हो)\s*$", hi.strip()):
                flags.append("UNIYAL_FLAG: Suspicious 'जन' usage for indicative negative statement (expected 'नि'/'ना', not prohibitive 'जन')")

    return flags


# ==============================================================================
# AGENT 5: VIKRAM NEGI (Corpus Integrity & ML Data Quality Lead)
# ==============================================================================
def audit_integrity_negi(hi: str, gbm: str, meta: dict) -> list:
    flags = []
    
    s_tokens = len(hi.split())
    t_tokens = len(gbm.split())
    s_chars = len(hi.strip())
    t_chars = len(gbm.strip())
    
    if s_tokens == 0 or t_tokens == 0:
        flags.append("NEGI_FLAG: Empty source or target string")
        return flags
        
    token_ratio = t_tokens / s_tokens
    char_ratio = t_chars / s_chars if s_chars > 0 else 0
    
    # Length bounds: short phrase smoothing
    if s_tokens <= 5 or s_chars <= 25:
        eff_min, eff_max = 0.60, 1.50
    else:
        eff_min, eff_max = 0.75, 1.35
        
    if not (eff_min <= token_ratio <= eff_max or eff_min <= char_ratio <= eff_max):
        flags.append(f"NEGI_FLAG: Length ratio anomaly (token_ratio={token_ratio:.2f}, char_ratio={char_ratio:.2f})")
        
    # Copy leakage
    if hi.strip() == gbm.strip() and s_tokens > 2:
        flags.append("NEGI_FLAG: Exact copy leakage: Target is identical to Source")
        
    return flags


# ==============================================================================
# MAIN MULTI-AGENT AUDIT ENGINE
# ==============================================================================
def run_audit():
    splits = ["train.jsonl", "validation.jsonl", "test.jsonl"]
    
    master_summary = {
        "total_records_screened": 0,
        "shastri_dialect_flags": 0,
        "joshi_grammar_flags": 0,
        "dhyani_lexicon_flags": 0,
        "uniyal_polysemy_flags": 0,
        "negi_integrity_flags": 0,
        "clean_records": 0,
        "cultural_jewels_distribution": Counter(),
        "violations_by_type": Counter(),
        "flagged_records_sample": []
    }
    
    per_agent_logs = {
        "shastri": [],
        "joshi": [],
        "dhyani": [],
        "uniyal": [],
        "negi": []
    }
    
    for split_name in splits:
        split_path = SPLITS_DIR / split_name
        if not split_path.exists():
            print(f"Skipping missing split: {split_path}")
            continue
            
        print(f"\nScanning {split_name}...")
        line_num = 0
        with split_path.open(encoding="utf-8") as f:
            for line in f:
                line_num += 1
                line = line.strip()
                if not line:
                    continue
                record = json.loads(line)
                master_summary["total_records_screened"] += 1
                
                direction = record.get("direction", "hi-gbm")
                s_norm = record.get("source_text_norm", "")
                t_norm = record.get("target_text_norm", "")
                
                # Standardize orientation to (hindi, garhwali)
                if direction == "gbm-hi":
                    hi_text, gbm_text = t_norm, s_norm
                else:
                    hi_text, gbm_text = s_norm, t_norm
                    
                pair_id = record.get("pair_id", f"{split_name}:{line_num}")
                
                # Run all 5 agents
                f_shastri = audit_dialect_shastri(hi_text, gbm_text, record)
                f_joshi = audit_grammar_joshi(hi_text, gbm_text, record)
                f_dhyani, jewels = audit_lexicon_dhyani(hi_text, gbm_text, record)
                f_uniyal = audit_polysemy_uniyal(hi_text, gbm_text, record)
                f_negi = audit_integrity_negi(hi_text, gbm_text, record)
                
                for j in jewels:
                    master_summary["cultural_jewels_distribution"][j] += 1
                    
                all_flags = f_shastri + f_joshi + f_dhyani + f_uniyal + f_negi
                
                if f_shastri:
                    master_summary["shastri_dialect_flags"] += len(f_shastri)
                    per_agent_logs["shastri"].append({"pair_id": pair_id, "split": split_name, "line": line_num, "hi": hi_text, "gbm": gbm_text, "flags": f_shastri})
                if f_joshi:
                    master_summary["joshi_grammar_flags"] += len(f_joshi)
                    per_agent_logs["joshi"].append({"pair_id": pair_id, "split": split_name, "line": line_num, "hi": hi_text, "gbm": gbm_text, "flags": f_joshi})
                if f_dhyani:
                    master_summary["dhyani_lexicon_flags"] += len(f_dhyani)
                    per_agent_logs["dhyani"].append({"pair_id": pair_id, "split": split_name, "line": line_num, "hi": hi_text, "gbm": gbm_text, "flags": f_dhyani})
                if f_uniyal:
                    master_summary["uniyal_polysemy_flags"] += len(f_uniyal)
                    per_agent_logs["uniyal"].append({"pair_id": pair_id, "split": split_name, "line": line_num, "hi": hi_text, "gbm": gbm_text, "flags": f_uniyal})
                if f_negi:
                    master_summary["negi_integrity_flags"] += len(f_negi)
                    per_agent_logs["negi"].append({"pair_id": pair_id, "split": split_name, "line": line_num, "hi": hi_text, "gbm": gbm_text, "flags": f_negi})
                    
                for flag in all_flags:
                    flag_prefix = flag.split(":")[0]
                    master_summary["violations_by_type"][flag_prefix] += 1
                    
                if not all_flags:
                    master_summary["clean_records"] += 1
                else:
                    if len(master_summary["flagged_records_sample"]) < 50:
                        master_summary["flagged_records_sample"].append({
                            "pair_id": pair_id,
                            "split": split_name,
                            "line": line_num,
                            "hi": hi_text,
                            "gbm": gbm_text,
                            "flags": all_flags
                        })

    # Export report per agent
    for agent_key, logs in per_agent_logs.items():
        agent_out = REPORT_DIR / f"{agent_key}_audit_log.json"
        with agent_out.open("w", encoding="utf-8") as f:
            json.dump({"total_flags": len(logs), "flags": logs}, f, ensure_ascii=False, indent=2)
            
    # Export master summary
    summary_out = REPORT_DIR / "master_council_audit_report.json"
    with summary_out.open("w", encoding="utf-8") as f:
        # Counter to dict for JSON serialization
        summary_copy = dict(master_summary)
        summary_copy["cultural_jewels_distribution"] = dict(master_summary["cultural_jewels_distribution"])
        summary_copy["violations_by_type"] = dict(master_summary["violations_by_type"])
        json.dump(summary_copy, f, ensure_ascii=False, indent=2)

    print("\n" + "="*70)
    print("SRINAGARIYA LINGUISTIC INSPECTION BOARD - AUDIT RESULTS")
    print("="*70)
    print(f"Total Records Audited:      {master_summary['total_records_screened']:,}")
    print(f"100% Clean Records:         {master_summary['clean_records']:,} ({master_summary['clean_records']/max(master_summary['total_records_screened'],1)*100:.2f}%)")
    print("\nAgent Flag Breakdown:")
    print(f"  1. Shastri (Dialect/Kumaoni):   {master_summary['shastri_dialect_flags']} flags")
    print(f"  2. Joshi (Morphosyntax/Grammar): {master_summary['joshi_grammar_flags']} flags")
    print(f"  3. Dhyani (Lexicon/Currency):    {master_summary['dhyani_lexicon_flags']} flags")
    print(f"  4. Uniyal (Polysemy/Semantic):   {master_summary['uniyal_polysemy_flags']} flags")
    print(f"  5. Negi (Corpus Integrity):      {master_summary['negi_integrity_flags']} flags")
    print("\nTop Cultural Lemmas Found in Active Dataset:")
    for k, v in master_summary["cultural_jewels_distribution"].most_common(15):
        print(f"  • {k}: {v} occurrences")
    print(f"\nDetailed logs written to: {REPORT_DIR}")
    print("="*70)

if __name__ == "__main__":
    run_audit()
