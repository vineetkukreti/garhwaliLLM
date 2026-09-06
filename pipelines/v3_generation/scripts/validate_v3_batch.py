#!/usr/bin/env python3
"""
Comprehensive validator for V3 candidate batches.
Validates against all rules and metrics defined in docs/20_V3_SENTENCE_GENERATION_HANDBOOK.md
and docs/19_V3_PROCESSING_RUNBOOK.md.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

_DEV_CHAR = r"[\u0900-\u0963\u0966-\u096f\u0971-\u097f\w]"
_L = rf"(?<!{_DEV_CHAR})"
_R = rf"(?!{_DEV_CHAR})"

def _word(*alternatives: str) -> re.Pattern:
    return re.compile(_L + "(?:" + "|".join(alternatives) + ")" + _R)

HARD_LEAK_RULES = [
    ("HARD-LEAK-COPULA", _word("है", "हैं", "हूँ", "हो", "था", "थी", "थे", "थीं"),
     "Hindi copula leaked into Garhwali"),
    ("HARD-LEAK-NEG", re.compile(r"नहीं"),
     "Hindi negation 'नहीं' leaked into Garhwali (use नि / ना)"),
    ("HARD-LEAK-LOC", _word("में"),
     "Hindi locative 'में' leaked into Garhwali (use मा)"),
    ("HARD-LEAK-DAT", _word("को"),
     "Hindi dative 'को' leaked into Garhwali (use तै / तैं)"),
    ("HARD-LEAK-PROG", re.compile(rf"{_L}(रहा|रही|रहे){_R}"),
     "Hindi progressive 'रहा/रही/रहे' leaked into Garhwali (use -णु/-णि/-णा + copula)"),
    ("HARD-LEAK-HAB", re.compile(rf"(ता|ती|ते)\s+(है|हैं|हूँ|हो){_R}"),
     "Hindi habitual aspect 'ता है/ती है/ते हैं' leaked into Garhwali (use -दु/-दि/-दा + copula)"),
    ("HARD-LEAK-FUT", re.compile(rf"(?<!\u0928)([ऊू][ंँ]?ग[ाी]|[ओो]ग[ेी]|[एे]ग[ाी]|[एे][ंँ]?गे){_R}"),
     "Hindi future verbal inflection leaked into Garhwali (use -ल allomorphs)"),
    ("HARD-LEAK-ERG", _word("ने"),
     "Hindi ergative 'ने' leaked into Garhwali (use -न attached to subject)"),
    ("HARD-LEAK-GEN", _word("के"),
     "Hindi genitive 'के' leaked into Garhwali (use कु / की / का)"),
    ("HARD-LEAK-COM", re.compile(rf"{_L}के\s+साथ{_R}"),
     "Hindi comitative 'के साथ' leaked into Garhwali (use दगड़ / दगड़ि)"),
    ("HARD-LEAK-PRON", _word("मेरा", "मेरी", "मेरे", "मुझे", "तुम्हारा", "तुम्हारी", "तुम्हारे", "तुम्हें", "उसका", "उसकी", "उसके", "उसे"),
     "Hindi possessive/dative pronoun leaked into Garhwali"),
    ("HARD-LEAK-QUEST", _word("कहाँ", "क्यों", "कितना", "कितने", "कैसे"),
     "Hindi question word leaked into Garhwali (use कख/किलै/कति/कै/क्यन)"),
    ("HARD-LEAK-PART", _word("करके"),
     "Hindi conjunctive participle 'करके' leaked into Garhwali (use -इक/-क)"),
]

ALLOWED_DOMAINS = {
    "daily_conversation", "family", "agriculture_livestock", "weather_mountains",
    "travel_transport", "health_clinic", "school_education", "market_money",
    "government_public", "festivals_religion", "migration_city", "folk_proverbs",
    "modern_tech", "emergency"
}

ALLOWED_REGISTERS = {
    "casual_peer", "respectful_elder", "child_directed", "formal_written",
    "question", "command", "exclamation", "idiom"
}

ALLOWED_HONORIFICS = {"tu", "tum", "aap", "none"}
ALLOWED_LENGTHS = {"short_3_6", "medium_7_14", "long_15_25", "discourse_multi"}
ALLOWED_DIFFICULTY = {"easy", "medium", "hard"}
ALLOWED_CONFIDENCE = {"high", "medium", "low"}

FEMININE_INDICATORS = {"ब्वै", "माँ", "माता", "दिदी", "बैण", "बैणी", "भुली", "नौनी", "लड़की", "औरत", "महिला", "चाची", "दादी", "नानी", "काकी"}
MASCULINE_INDICATORS = {"बुबा", "बाबू", "पिता", "दाजु", "भाई", "भै", "नौनु", "लड़का", "आदमी", "पुरुष", "चाचा", "दादा", "नाना", "काका"}

def get_char_5grams(text: str) -> set[str]:
    clean = re.sub(r"\s+", "", text)
    if len(clean) < 5:
        return {clean}
    return {clean[i:i+5] for i in range(len(clean) - 4)}

def jaccard_similarity(set1: set[str], set2: set[str]) -> float:
    if not set1 or not set2:
        return 0.0
    intersection = len(set1 & set2)
    union = len(set1 | set2)
    return intersection / union if union > 0 else 0.0

def validate_row(row: dict, index: int) -> list[str]:
    errors = []
    
    # 1. Schema check
    req_keys = [
        "id", "hindi_devanagari", "garhwali_devanagari", "garhwali_roman", "pronunciation",
        "gloss", "grammar_tags", "domain", "register", "honorific_tier", "dialect",
        "dialect_variant_note", "entities", "length_bucket", "difficulty", "source_rule",
        "confidence", "needs_native_review", "code_mixed", "cell_id", "batch_id",
        "provenance_type", "human_verified", "training_ready_gold"
    ]
    for k in req_keys:
        if k not in row:
            errors.append(f"missing required key '{k}'")

    if errors:
        return errors

    # Check enums
    if row["domain"] not in ALLOWED_DOMAINS:
        errors.append(f"domain '{row['domain']}' not in allowed domains")
    if row["register"] not in ALLOWED_REGISTERS:
        errors.append(f"register '{row['register']}' not in allowed registers")
    if row["honorific_tier"] not in ALLOWED_HONORIFICS:
        errors.append(f"honorific_tier '{row['honorific_tier']}' not in allowed tiers")
    if row["dialect"] != "srinagariya_central":
        errors.append(f"dialect must be 'srinagariya_central', got '{row['dialect']}'")
    if row["length_bucket"] not in ALLOWED_LENGTHS:
        errors.append(f"length_bucket '{row['length_bucket']}' not in allowed buckets")
    if row["difficulty"] not in ALLOWED_DIFFICULTY:
        errors.append(f"difficulty '{row['difficulty']}' not in allowed difficulties")
    if row["confidence"] not in ALLOWED_CONFIDENCE:
        errors.append(f"confidence '{row['confidence']}' not in allowed confidences")
    if row["provenance_type"] != "synthetic_grammar_constrained_v3":
        errors.append(f"provenance_type must be 'synthetic_grammar_constrained_v3'")
    if row["human_verified"] is not False:
        errors.append(f"human_verified must be false at generation time")
    if row["training_ready_gold"] is not False:
        errors.append(f"training_ready_gold must be false at generation time")

    hi = row["hindi_devanagari"].strip()
    gbm = row["garhwali_devanagari"].strip()

    # 2. Punctuation
    if not (hi.endswith("।") or hi.endswith("?") or hi.endswith("!")):
        errors.append(f"hindi_devanagari must end with ।, ?, or !")
    if not (gbm.endswith("।") or gbm.endswith("?") or gbm.endswith("!")):
        errors.append(f"garhwali_devanagari must end with ।, ?, or !")

    # 3. Script purity: no Latin in Devanagari fields
    if re.search(r"[a-zA-Z]", hi):
        errors.append("hindi_devanagari contains Latin characters")
    if re.search(r"[a-zA-Z]", gbm):
        errors.append("garhwali_devanagari contains Latin characters")

    # 4. Hard leakage checks
    for rule_id, pattern, desc in HARD_LEAK_RULES:
        if pattern.search(gbm):
            match = pattern.search(gbm).group(0)
            errors.append(f"VIOLATION {rule_id}: '{match}' found in Garhwali: {desc}")

    # 5. Entity verbatim copy check
    entities = row.get("entities", [])
    if isinstance(entities, list):
        for ent in entities:
            if isinstance(ent, dict) and ent.get("copied_verbatim", False):
                surf = ent.get("surface", "")
                if surf:
                    if surf not in hi:
                        errors.append(f"ENTITY-VERBATIM: '{surf}' declared in entities but missing from Hindi sentence")
                    if surf not in gbm:
                        errors.append(f"ENTITY-VERBATIM: '{surf}' declared with copied_verbatim=true but missing from Garhwali sentence")

    # 6. Length honesty
    token_count_hi = len(hi.replace("।", " ").replace("?", " ").replace("!", " ").split())
    lb = row["length_bucket"]
    if lb == "short_3_6" and not (2 <= token_count_hi <= 7):
        errors.append(f"LENGTH-HONESTY: short_3_6 expected 3-6 tokens, got {token_count_hi} in '{hi}'")
    elif lb == "medium_7_14" and not (6 <= token_count_hi <= 15):
        errors.append(f"LENGTH-HONESTY: medium_7_14 expected 7-14 tokens, got {token_count_hi} in '{hi}'")
    elif lb == "long_15_25" and not (14 <= token_count_hi <= 28):
        errors.append(f"LENGTH-HONESTY: long_15_25 expected 15-25 tokens, got {token_count_hi} in '{hi}'")

    # 7. Copula agreement checks (Srinagariya canonical)
    tokens_gbm = gbm.split()
    if "तू" in tokens_gbm and "च" in tokens_gbm:
        errors.append("AGREEMENT-COP: 2sg 'तू' cannot take 3sg copula 'च' (must take 'छै')")

    return errors

def validate_batch_file(filepath: Path) -> dict:
    if not filepath.exists():
        return {"error": f"File not found: {filepath}"}

    with filepath.open(encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        return {"error": f"File content must be a JSON array, got {type(data)}"}

    total_rows = len(data)
    row_errors = []
    clean_rows = 0

    all_5grams = []
    duplicate_count = 0
    word_types_gbm = set()
    total_tokens_gbm = 0

    fem_count = 0
    masc_count = 0

    cells = Counter()

    for idx, row in enumerate(data):
        errs = validate_row(row, idx)
        if errs:
            row_errors.append({"index": idx, "id": row.get("id", f"row_{idx}"), "errors": errs})
        else:
            clean_rows += 1

        cell = row.get("cell_id", "unknown")
        cells[cell] += 1

        # Duplicate check
        hi_text = row.get("hindi_devanagari", "")
        gbm_text = row.get("garhwali_devanagari", "")
        fg = get_char_5grams(gbm_text)
        is_dup = False
        for prev in all_5grams:
            if jaccard_similarity(fg, prev) >= 0.80:
                is_dup = True
                break
        if is_dup:
            duplicate_count += 1
        all_5grams.append(fg)

        # Lexical stats
        words = re.findall(rf"{_DEV_CHAR}+", gbm_text)
        word_types_gbm.update(words)
        total_tokens_gbm += len(words)

        # Gender balance
        if any(w in words or w in hi_text for w in FEMININE_INDICATORS):
            fem_count += 1
        elif any(w in words or w in hi_text for w in MASCULINE_INDICATORS):
            masc_count += 1

    ttr = len(word_types_gbm) / total_tokens_gbm if total_tokens_gbm > 0 else 0.0
    human_total = fem_count + masc_count
    fem_ratio = fem_count / human_total if human_total > 0 else 0.5
    compliance = clean_rows / total_rows if total_rows > 0 else 0.0
    dup_rate = duplicate_count / total_rows if total_rows > 0 else 0.0

    return {
        "file": str(filepath),
        "total_rows": total_rows,
        "clean_rows": clean_rows,
        "flagged_rows": len(row_errors),
        "compliance_rate": round(compliance, 4),
        "duplicate_rate": round(dup_rate, 4),
        "unique_word_types": len(word_types_gbm),
        "total_tokens": total_tokens_gbm,
        "type_token_ratio": round(ttr, 4),
        "gender_ratio_fem": round(fem_ratio, 4),
        "cell_counts": dict(cells),
        "errors_sample": row_errors[:20],
        "passed": len(row_errors) == 0 and dup_rate <= 0.02 and ttr >= 0.35
    }

def main():
    parser = argparse.ArgumentParser(description="Validate V3 Garhwali Dataset Batch")
    parser.add_argument("file", type=Path, help="Path to raw JSON batch file")
    args = parser.parse_args()

    res = validate_batch_file(args.file)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    if not res.get("passed", False):
        sys.exit(1)
    print("\n✓ ALL VALIDATION CHECKS PASSED PERFECTLY!")

if __name__ == "__main__":
    main()
