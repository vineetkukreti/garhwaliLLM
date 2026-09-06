#!/usr/bin/env python3
"""
Master assembler for Batch B-34 (100 pairs).
"""
import json, sys
from pathlib import Path

sys.path.append("scripts")
from b34_c1 import DATA_C1
from b34_c2 import DATA_C2

def main():
    records = []
    seq = 1

    # 1. C-IDIOMS-AND-PROVERBS-01 (50 pairs, folk_proverbs, register=idiom, short_3_6)
    for hi, gbm, rom, pron, gloss, ents in DATA_C1:
        rec = {
            "id": f"V3-B34-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["idioms_and_proverbs", "folk_proverbs", "copula_present"],
            "domain": "folk_proverbs",
            "register": "idiom",
            "honorific_tier": "aap" if "जी" in hi or "आप" in hi else ("tum" if "तुम" in hi else "none"),
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "short_3_6",
            "difficulty": "medium",
            "source_rule": "idioms_and_proverbs",
            "confidence": "medium",
            "needs_native_review": True,
            "code_mixed": False,
            "cell_id": "C-IDIOMS-AND-PROVERBS-01",
            "batch_id": "B-34",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    # 2. C-IDIOMS-AND-PROVERBS-02 (50 pairs, folk_proverbs, register=casual_peer, medium_7_14)
    for hi, gbm, rom, pron, gloss, ents in DATA_C2:
        rec = {
            "id": f"V3-B34-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["idioms_and_proverbs", "folk_proverbs", "copula_present"],
            "domain": "folk_proverbs",
            "register": "casual_peer",
            "honorific_tier": "aap" if "जी" in hi or "आप" in hi else ("tum" if "तुम" in hi else "none"),
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "medium",
            "source_rule": "idioms_and_proverbs",
            "confidence": "medium",
            "needs_native_review": True,
            "code_mixed": False,
            "cell_id": "C-IDIOMS-AND-PROVERBS-02",
            "batch_id": "B-34",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    out_path = Path("data/staging/v3_candidates/B-34.raw.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    print(f"Wrote {len(records)} records to {out_path}")

if __name__ == "__main__":
    main()
