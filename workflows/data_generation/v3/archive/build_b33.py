#!/usr/bin/env python3
"""
Master assembler for Batch B-33 (160 pairs).
"""
import json, sys
from pathlib import Path

sys.path.append("scripts")
from b33_c1 import DATA_C1
from b33_c2 import DATA_C2

def main():
    records = []
    seq = 1

    # 1. C-DISCOURSE-MULTI-SENTENCE-01 (80 pairs, family)
    for hi, gbm, rom, pron, gloss, ents in DATA_C1:
        rec = {
            "id": f"V3-B33-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["discourse_multi_sentence", "conjunctive_participle", "copula_present"],
            "domain": "family",
            "register": "casual_peer",
            "honorific_tier": "aap" if "जी" in hi or "आप" in hi else ("tum" if "तुम" in hi else "none"),
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "discourse_multi",
            "difficulty": "medium",
            "source_rule": "discourse_multi_sentence",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-DISCOURSE-MULTI-SENTENCE-01",
            "batch_id": "B-33",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    # 2. C-DISCOURSE-MULTI-SENTENCE-02 (80 pairs, agriculture_livestock)
    for hi, gbm, rom, pron, gloss, ents in DATA_C2:
        rec = {
            "id": f"V3-B33-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["discourse_multi_sentence", "conjunctive_participle", "copula_present"],
            "domain": "agriculture_livestock",
            "register": "casual_peer",
            "honorific_tier": "aap" if "जी" in hi or "आप" in hi else ("tum" if "तुम" in hi else "none"),
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "discourse_multi",
            "difficulty": "medium",
            "source_rule": "discourse_multi_sentence",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-DISCOURSE-MULTI-SENTENCE-02",
            "batch_id": "B-33",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    out_path = Path("data/staging/v3_candidates/B-33.raw.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    print(f"Wrote {len(records)} records to {out_path}")

if __name__ == "__main__":
    main()
