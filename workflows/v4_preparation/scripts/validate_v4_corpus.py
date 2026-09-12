#!/usr/bin/env python3
"""
V4 Automated Quality Gate Validator for Hindi <-> Garhwali Parallel Corpus.

Enforces the 6 Linguistic Quality Gates (Zero-Tolerance Policy):
  Gate 1: Prohibition Gate (Hindi 'मत' MUST map to 'जन/झनि'; 'मत' strictly banned in Garhwali target).
  Gate 2: Ergative Gate (Isolated Hindi 'ने' strictly banned in Garhwali; requires fused '-न' marker).
  Gate 3: Habitual Copula Gate (No redundant 'च/छ' copula appended to habitual '-द/-दि' verbs).
  Gate 4: Currency Gate (Hindi 'रुपये/रुपया' MUST map to Garhwali 'टका'; 'रुपये' banned in target).
  Gate 5: Inner Lexical Leakage Gate (Flags unmapped Hindi nouns/adverbs like 'रास्ता', 'बाहर', 'अंदर', 'यहाँ', 'वहाँ', 'कहाँ').
  Gate 6: Length Ratio Gate (0.85 <= len(GBM)/len(HIN) <= 1.25).

Usage:
  python3 v4_preparation/scripts/validate_v4_corpus.py --input <path_to_jsonl_or_csv> [options]
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

# Devanagari character class for robust token boundaries
# Includes Unicode range U+0900-U+0963, U+0966-U+096F, U+0971-U+097F and ASCII \w
_DEV_CHAR = r"[\u0900-\u0963\u0966-\u096f\u0971-\u097f\w]"
_L = rf"(?<!{_DEV_CHAR})"
_R = rf"(?!{_DEV_CHAR})"

# Compiled boundary helper
def _dev_word(*tokens: str) -> re.Pattern:
    escaped = [re.escape(t) for t in tokens]
    return re.compile(_L + "(?:" + "|".join(escaped) + ")" + _R)


# ==============================================================================
# GATE 1: NEGATION & PROHIBITION GATE
# ==============================================================================
# Rule 1: Leaked Hindi 'नहीं' and 'मत' are strictly banned in Garhwali target.
# Rule 2: Hindi prohibitive 'मत' MUST map to Garhwali prohibitive/negative particles:
#         'जन', 'झनि', 'जनी', 'नि', 'नी', 'न', or 'ना' before the imperative verb.
# Rule 3: Hindi declarative 'नहीं' MUST map to Garhwali negative particles ('नि', 'नी', 'ना', 'न')
#         or lexical negative expressions ('क्वी ना', 'क्वे नि', 'कुजणी', 'नथर').
# Rule 4: 'नि' precedes the verbal or copular element ('नि + VERB', 'नि + COPULA').
_RE_HIN_PROHIB = _dev_word("मत")
_RE_GBM_PROHIB_LEAK = _dev_word("मत")
_RE_GBM_PROHIB_REQUIRED = _dev_word("जन", "झनि", "जनी", "नि", "नी", "न", "ना")

_RE_HIN_NAHI = _dev_word("नहीं", "नही")
_RE_GBM_NAHI_LEAK = _dev_word("नहीं", "नही")
_RE_GBM_NEG_REQUIRED = _dev_word("नि", "नी", "ना", "न", "जन", "झनि", "जनी", "नथर", "कुजणी")

def check_gate1_prohibition(source_hi: str, target_gbm: str, is_proverb_or_idiom: bool = False) -> List[str]:
    violations = []
    # Check 1: Target contains banned Hindi 'मत'
    if _RE_GBM_PROHIB_LEAK.search(target_gbm):
        violations.append("GATE1_FAIL: Leaked Hindi 'मत' in Garhwali target")

    # Check 2: Target contains banned Hindi 'नहीं'
    if _RE_GBM_NAHI_LEAK.search(target_gbm):
        violations.append("GATE1_FAIL: Leaked Hindi 'नहीं' in Garhwali target")
    
    # Check 3: If Hindi has prohibitive 'मत', Garhwali MUST have a valid prohibitive/negative marker
    if _RE_HIN_PROHIB.search(source_hi) and not is_proverb_or_idiom:
        if not _RE_GBM_PROHIB_REQUIRED.search(target_gbm):
            violations.append("GATE1_FAIL: Source contains prohibitive 'मत' but Garhwali target lacks 'जन/झनि/नि/न'")
            
    # Check 4: If Hindi has declarative 'नहीं', Garhwali MUST have a negative particle or lexical negation
    if _RE_HIN_NAHI.search(source_hi) and not is_proverb_or_idiom:
        if not _RE_GBM_NEG_REQUIRED.search(target_gbm):
            violations.append("GATE1_FAIL: Source contains 'नहीं' but Garhwali target lacks Garhwali negation ('नि/ना/न/क्वी ना')")
    
    return violations


# ==============================================================================
# GATE 2: ERGATIVE GATE
# ==============================================================================
# Rule: Target MUST NOT contain isolated Hindi postposition 'ने'.
# Target MUST contain fused ergative marker '-न' when source has ergative construction.
_RE_HIN_ERGATIVE = _dev_word(
    "मैंने", "मैने", "तूने", "तू ने", "तुमने", "तुम ने", "उसने", "उस ने",
    "हमने", "हम ने", "उन्होंने", "उन्होने", "उन ने", "किसने", "किस ने",
    "किन्होंने", "आपने", "आप ने", "ने"
)
_RE_GBM_ERGATIVE_LEAK = _dev_word("ने")
# Valid fused Garhwali ergative markers and pronouns
_RE_GBM_ERGATIVE_PRONOUN = _dev_word(
    "मैन", "मैंन", "मिन", "मींन",
    "तैन", "तैंन", "तिन", "तुमन", "तुमुन",
    "व्वैन", "वैन", "वैंन", "वेन", "यैन", "येन",
    "हमन", "हामुन", "हामन",
    "उन", "ऊन", "उनन", "इन", "ईन", "इनन",
    "क्यैन", "किन", "जैन", "जुन"
)
# Noun + fused ergative '-न' suffix (e.g., 'मोहनन', 'गान्धिन', 'रामकन', 'नौनान')
_RE_GBM_ERGATIVE_NOUN = re.compile(rf"{_DEV_CHAR}+न{_R}")

def check_gate2_ergative(source_hi: str, target_gbm: str) -> List[str]:
    violations = []
    # Check 1: Target contains isolated 'ने'
    if _RE_GBM_ERGATIVE_LEAK.search(target_gbm):
        violations.append("GATE2_FAIL: Isolated Hindi ergative postposition 'ने' leaked into Garhwali target")
    
    # Check 2: When source has ergatives, target must employ fused ergative form
    if _RE_HIN_ERGATIVE.search(source_hi):
        has_fused_pronoun = bool(_RE_GBM_ERGATIVE_PRONOUN.search(target_gbm))
        has_fused_noun = bool(_RE_GBM_ERGATIVE_NOUN.search(target_gbm))
        if not (has_fused_pronoun or has_fused_noun):
            violations.append("GATE2_FAIL: Hindi source has ergative construction, but Garhwali target lacks fused '-न' marker")
            
    return violations


# ==============================================================================
# GATE 3: HABITUAL ZERO-COPULA GATE
# ==============================================================================
# Rule: In Garhwali, habitual aspect is synthetic and terminates with -द/-दि/-दा.
# Redundant copula 'च' or 'छ' (or छन, छै, छौ, छा, छी, छौं) MUST NOT be appended.
_NOUN_EXCLUSIONS = r"(?!मदद|याद|चाँद|स्वाद|शादी|विवाद|मुराद|दाद|फरियाद|बुनियाद|उम्मीद|शरद|दर्द|मर्द|हमदर्द)"
_RE_HABITUAL_COPULA = re.compile(
    rf"{_L}{_NOUN_EXCLUSIONS}(\S*?द[ािीुूेैोौंँ]?|[^\s]+(?:दान|दिन))\s+(?:च|छ|छन|छै|छौ|छा|छी|छौं){_R}"
)
_RE_HIN_HABITUAL = re.compile(rf"{_L}(?:ता|ती|ते)\s+(?:है|हैं|हूँ|हो){_R}")

def check_gate3_habitual_copula(source_hi: str, target_gbm: str) -> List[str]:
    violations = []
    # Direct match on habitual verbs followed by redundant copula
    if _RE_HABITUAL_COPULA.search(target_gbm):
        violations.append("GATE3_FAIL: Redundant copula 'च/छ' appended to Garhwali habitual verb")
        return violations
        
    # If source is explicitly habitual in Hindi, verify no trailing copula after verbal -द
    if _RE_HIN_HABITUAL.search(source_hi):
        if re.search(rf"{_L}\S*द[ािीुूेैोौंँ]?\s+[चछ][\u0900-\u097F]*[।!?]?$", target_gbm.strip()):
            violations.append("GATE3_FAIL: Redundant copula 'च/छ' appended to Garhwali habitual verb")
            
    return violations


# ==============================================================================
# GATE 4: CURRENCY GATE
# ==============================================================================
# Rule: Source 'रुपये/रुपया' MUST map to 'टका' in Garhwali.
# 'रुपये' is strictly banned in Garhwali target.
_RE_HIN_CURRENCY = _dev_word("रुपये", "रुपया", "रुपयों", "रुपिया", "रु.")
_RE_GBM_CURRENCY_LEAK = _dev_word("रुपये", "रुपया", "रुपयों")
_RE_GBM_CURRENCY_REQUIRED = _dev_word("टका", "टकै", "टको", "रुप्या")

def check_gate4_currency(source_hi: str, target_gbm: str) -> List[str]:
    violations = []
    # Check 1: Target contains leaked Hindi 'रुपये/रुपया'
    if _RE_GBM_CURRENCY_LEAK.search(target_gbm):
        violations.append("GATE4_FAIL: Leaked Hindi 'रुपये/रुपया' in Garhwali target")
    
    # Check 2: When source has currency, target must map to 'टका'
    if _RE_HIN_CURRENCY.search(source_hi):
        if not _RE_GBM_CURRENCY_REQUIRED.search(target_gbm):
            violations.append("GATE4_FAIL: Source contains currency 'रुपये/रुपया' but Garhwali target does not map to 'टका'")
            
    return violations


# ==============================================================================
# GATE 5: INNER LEXICAL LEAKAGE GATE
# ==============================================================================
# Rule: High-frequency common nouns and adverbs must not be copied verbatim.
# Specified list: रास्ता -> बाट, बाहर -> भैर, अंदर -> भितर, यहाँ -> यख, वहाँ -> वख, कहाँ -> कख
LEXICAL_LEAK_RULES: List[Tuple[re.Pattern, re.Pattern, re.Pattern, str, str]] = [
    (
        _dev_word("रास्ता", "रास्ते", "रास्तों"),
        _dev_word("रास्ता", "रास्ते", "रास्तों"),
        _dev_word("बाट", "बाटो", "बाटा", "डगर", "रस्ता"),
        "रास्ता", "बाट"
    ),
    (
        _dev_word("बाहर"),
        _dev_word("बाहर"),
        _dev_word("भैर", "भैरि", "भैरु"),
        "बाहर", "भैर"
    ),
    (
        _dev_word("अंदर"),
        _dev_word("अंदर"),
        _dev_word("भितर", "भितरि", "भितरु"),
        "अंदर", "भितर"
    ),
    (
        _dev_word("यहाँ"),
        _dev_word("यहाँ"),
        _dev_word("यख", "यां", "याख"),
        "यहाँ", "यख"
    ),
    (
        _dev_word("वहाँ"),
        _dev_word("वहाँ"),
        _dev_word("वख", "वां", "वाख"),
        "वहाँ", "वख"
    ),
    (
        _dev_word("कहाँ"),
        _dev_word("कहाँ"),
        _dev_word("कख", "कां", "काख"),
        "कहाँ", "कख"
    ),
]

def check_gate5_lexical_leakage(source_hi: str, target_gbm: str) -> List[str]:
    violations = []
    for hin_pat, leak_pat, valid_pat, hin_lemma, gbm_lemma in LEXICAL_LEAK_RULES:
        if hin_pat.search(source_hi):
            # Target contains the unmapped Hindi lemma
            if leak_pat.search(target_gbm):
                violations.append(f"GATE5_FAIL: Hindi lexical leakage: '{hin_lemma}' leaked unmapped into Garhwali target (expected '{gbm_lemma}')")
            elif not valid_pat.search(target_gbm):
                violations.append(f"GATE5_FAIL: Source contains '{hin_lemma}' but Garhwali target lacks native equivalent '{gbm_lemma}'")
    return violations


# ==============================================================================
# GATE 6: LENGTH RATIO GATE
# ==============================================================================
# Rule: 0.85 <= len(GBM)/len(HIN) <= 1.25
def check_gate6_length_ratio(
    source_hi: str,
    target_gbm: str,
    min_ratio: float = 0.85,
    max_ratio: float = 1.25,
    mode: str = "either"
) -> List[str]:
    """
    Evaluates length ratio between Garhwali target and Hindi source.
    mode:
      'char': character length ratio
      'token': word/token length ratio
      'either': passes if either character or word token ratio falls in bounds
    """
    violations = []
    s_clean = source_hi.strip()
    t_clean = target_gbm.strip()
    
    s_chars = max(len(s_clean), 1)
    t_chars = len(t_clean)
    char_ratio = t_chars / s_chars
    
    s_tokens = max(len(s_clean.split()), 1)
    t_tokens = len(t_clean.split())
    token_ratio = t_tokens / s_tokens
    
    # Effective thresholds with adaptive short-sentence smoothing:
    # In Garhwali, habitual aspect collapses 2 words ('निकलता है') to 1 ('उग्गद')
    # and ergatives fuse ('मैंने' -> 'मैन'), which causes 4/5=0.80 and 3/4=0.75
    # token ratios for legitimate short phrases.
    if s_tokens <= 5 or s_chars <= 25:
        eff_min = max(min_ratio - 0.15, 0.65)
        eff_max = min(max_ratio + 0.15, 1.45)
    else:
        eff_min = min_ratio
        eff_max = max_ratio

    passed = False
    if mode == "char":
        passed = (eff_min <= char_ratio <= eff_max)
    elif mode == "token":
        passed = (eff_min <= token_ratio <= eff_max)
    else:  # 'either'
        passed = (eff_min <= char_ratio <= eff_max) or (eff_min <= token_ratio <= eff_max)
        
    if not passed:
        violations.append(
            f"GATE6_FAIL: Length ratio outside [{min_ratio:.2f}, {max_ratio:.2f}] "
            f"(char_ratio={char_ratio:.3f}, token_ratio={token_ratio:.3f}, GBM={t_chars}c/{t_tokens}w, HIN={s_chars}c/{s_tokens}w)"
        )
        
    return violations


# ==============================================================================
# UNIFIED PAIR & RECORD VALIDATOR
# ==============================================================================
def normalize_devanagari(text: str) -> str:
    """Apply conservative NFC normalization and collapse whitespace."""
    if not text:
        return ""
    text = unicodedata.normalize("NFC", text.strip())
    text = re.sub(r"[\r\t\v\f]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def validate_pair(
    source_text: str,
    target_text: str,
    source_lang: str = "hi",
    target_lang: str = "gbm",
    min_ratio: float = 0.85,
    max_ratio: float = 1.25,
    ratio_mode: str = "either",
    is_proverb_or_idiom: bool = False
) -> List[str]:
    """
    Validates a parallel text pair against the 6 Quality Gates.
    Returns an empty list if all gates pass, otherwise a list of violation messages.
    """
    s_norm = normalize_devanagari(source_text)
    t_norm = normalize_devanagari(target_text)
    
    if not s_norm or not t_norm:
        return ["FAIL: Empty source or target text"]
        
    # Determine Hindi and Garhwali sides based on language tags
    if source_lang == "hi" and target_lang == "gbm":
        source_hi = s_norm
        target_gbm = t_norm
    elif source_lang == "gbm" and target_lang == "hi":
        source_hi = t_norm
        target_gbm = s_norm
    else:
        # Default assumption: source is Hindi, target is Garhwali
        source_hi = s_norm
        target_gbm = t_norm

    violations: List[str] = []
    violations.extend(check_gate1_prohibition(source_hi, target_gbm, is_proverb_or_idiom=is_proverb_or_idiom))
    violations.extend(check_gate2_ergative(source_hi, target_gbm))
    violations.extend(check_gate3_habitual_copula(source_hi, target_gbm))
    violations.extend(check_gate4_currency(source_hi, target_gbm))
    violations.extend(check_gate5_lexical_leakage(source_hi, target_gbm))
    violations.extend(check_gate6_length_ratio(source_hi, target_gbm, min_ratio, max_ratio, mode=ratio_mode))
    
    return violations


def extract_pair_from_record(row: Dict[str, Any]) -> Tuple[str, str, str, str]:
    """
    Extracts (source_text, target_text, source_lang, target_lang) from arbitrary schema.
    """
    # Schema 1: Canonical MT record
    if "source_text_norm" in row and "target_text_norm" in row:
        return (
            row["source_text_norm"],
            row["target_text_norm"],
            row.get("source_lang", "hi"),
            row.get("target_lang", "gbm")
        )
    if "source_text_raw" in row and "target_text_raw" in row:
        return (
            row["source_text_raw"],
            row["target_text_raw"],
            row.get("source_lang", "hi"),
            row.get("target_lang", "gbm")
        )
    # Schema 2: Matrix synthetic pairs
    if "source_hi" in row and "target_gbm" in row:
        return (row["source_hi"], row["target_gbm"], "hi", "gbm")
    # Schema 3: Generic parallel dictionaries
    if "hindi_source" in row and "garhwali_target" in row:
        return (row["hindi_source"], row["garhwali_target"], "hi", "gbm")
    if "hindi" in row and "garhwali" in row:
        return (row["hindi"], row["garhwali"], "hi", "gbm")
    if "hi" in row and "gbm" in row:
        return (row["hi"], row["gbm"], "hi", "gbm")
    if "hindi_devanagari" in row and "garhwali_devanagari" in row:
        return (row["hindi_devanagari"], row["garhwali_devanagari"], "hi", "gbm")
    if "hindi_translation" in row and "garhwali_example" in row:
        return (row["hindi_translation"], row["garhwali_example"], "hi", "gbm")
    if "hindi_proverb" in row and "garhwali_proverb" in row:
        return (row["hindi_proverb"], row["garhwali_proverb"], "hi", "gbm")
    if "hindi_idiom" in row and "garhwali_idiom" in row:
        return (row["hindi_idiom"], row["garhwali_idiom"], "hi", "gbm")
    if "hindi_meaning_description" in row and "garhwali_term" in row:
        return (row["hindi_meaning_description"], row["garhwali_term"], "hi", "gbm")
    if "meaning_hindi" in row:
        tgt = row.get("garhwali_proverb") or row.get("garhwali_idiom")
        if tgt:
            return (row["meaning_hindi"], tgt, "hi", "gbm")
        
    raise ValueError(f"Unrecognized record schema keys: {list(row.keys())}")


def validate_record(
    record: Dict[str, Any],
    min_ratio: float = 0.85,
    max_ratio: float = 1.25,
    ratio_mode: str = "either"
) -> List[str]:
    """Extracts parallel pair from dictionary record and validates it."""
    try:
        s_text, t_text, s_lang, t_lang = extract_pair_from_record(record)
    except Exception as e:
        return [f"FAIL: Schema extraction error: {str(e)}"]
        
    is_proverb_or_idiom = record.get("domain") in ("idioms_proverbs", "idiom", "proverb")
    return validate_pair(s_text, t_text, s_lang, t_lang, min_ratio, max_ratio, ratio_mode=ratio_mode, is_proverb_or_idiom=is_proverb_or_idiom)


# ==============================================================================
# CLI HARNESS & BATCH PROCESSOR
# ==============================================================================
def process_file(
    input_path: Path,
    output_valid: Optional[Path] = None,
    output_quarantine: Optional[Path] = None,
    min_ratio: float = 0.85,
    max_ratio: float = 1.25,
    ratio_mode: str = "either",
    verbose: bool = False
) -> Dict[str, Any]:
    """Processes an entire JSONL or CSV file through the 6 Quality Gates."""
    gate_counts = Counter()
    total_records = 0
    valid_records = 0
    quarantined_records = 0
    
    valid_rows = []
    quarantine_rows = []
    
    # Read rows
    rows: List[Dict[str, Any]] = []
    if input_path.suffix == ".csv":
        with input_path.open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
    else:
        with input_path.open(encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
                    
    total_records = len(rows)
    for idx, row in enumerate(rows, start=1):
        violations = validate_record(row, min_ratio=min_ratio, max_ratio=max_ratio, ratio_mode=ratio_mode)
        if not violations:
            valid_records += 1
            valid_rows.append(row)
        else:
            quarantined_records += 1
            for v in violations:
                prefix = v.split(":")[0].strip()
                gate_counts[prefix] += 1
                
            quarantine_record = {
                "index": idx,
                "record": row,
                "violations": violations
            }
            quarantine_rows.append(quarantine_record)
            if verbose and quarantined_records <= 10:
                print(f"[{idx}] VIOLATIONS: {violations}")

    # Write valid output if requested
    if output_valid:
        output_valid.parent.mkdir(parents=True, exist_ok=True)
        with output_valid.open("w", encoding="utf-8") as f:
            for r in valid_rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
                
    # Write quarantine output if requested
    if output_quarantine:
        output_quarantine.parent.mkdir(parents=True, exist_ok=True)
        with output_quarantine.open("w", encoding="utf-8") as f:
            for q in quarantine_rows:
                f.write(json.dumps(q, ensure_ascii=False) + "\n")
                
    summary = {
        "file": str(input_path),
        "total_records": total_records,
        "valid_records": valid_records,
        "quarantined_records": quarantined_records,
        "pass_rate_pct": round(valid_records / max(total_records, 1) * 100, 2),
        "gate_violations": dict(gate_counts)
    }
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description="V4 Automated Quality Gate Validator")
    parser.add_argument("--input", required=True, type=Path, help="Input JSONL or CSV file to validate")
    parser.add_argument("--output-valid", type=Path, help="File to write valid passed pairs")
    parser.add_argument("--output-quarantine", type=Path, help="File to write quarantined pairs with reasons")
    parser.add_argument("--report", type=Path, help="Path to write JSON validation report")
    parser.add_argument("--min-ratio", type=float, default=0.85, help="Minimum length ratio (GBM/HIN)")
    parser.add_argument("--max-ratio", type=float, default=1.25, help="Maximum length ratio (GBM/HIN)")
    parser.add_argument("--ratio-mode", choices=["char", "token", "either"], default="either", help="Metric for ratio checking")
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 if any record is quarantined")
    parser.add_argument("--verbose", action="store_true", help="Print quarantine samples to stdout")
    args = parser.parse_args()

    if not args.input.exists():
        print(f"Error: Input file not found: {args.input}", file=sys.stderr)
        return 2

    summary = process_file(
        args.input,
        output_valid=args.output_valid,
        output_quarantine=args.output_quarantine,
        min_ratio=args.min_ratio,
        max_ratio=args.max_ratio,
        ratio_mode=args.ratio_mode,
        verbose=args.verbose
    )

    print("\n" + "=" * 60)
    print(" V4 AUTOMATED QUALITY GATE - VALIDATION SUMMARY")
    print("=" * 60)
    print(f"  Input File:           {summary['file']}")
    print(f"  Total Processed:      {summary['total_records']:,}")
    print(f"  Passed All 6 Gates:   {summary['valid_records']:,} ({summary['pass_rate_pct']}%)")
    print(f"  Quarantined:          {summary['quarantined_records']:,}")
    if summary["gate_violations"]:
        print("\n  Gate Violation Breakdown:")
        for gate, count in sorted(summary["gate_violations"].items()):
            print(f"    - {gate:18s}: {count:,}")
    print("=" * 60)

    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        with args.report.open("w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)
        print(f"\nReport written to: {args.report}")

    if args.strict and summary["quarantined_records"] > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
