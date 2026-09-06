#!/usr/bin/env python3
"""
Master assembler for Batch B-29 (135 pairs).
"""
import json, sys
from pathlib import Path

sys.path.append("scripts")
from b29_c1 import DATA_C1
from b29_c2 import DATA_C2
from b29_c3 import DATA_C3

def main():
    records = []
    seq = 1

    # 1. C-TEMPORAL-ADVERBS-02 (45 pairs)
    for hi, gbm, rom, pron, gloss, ents in DATA_C1:
        rec = {
            "id": f"V3-B29-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["temporal_adverbs_core", "copula_present"],
            "domain": "school_education",
            "register": "question",
            "honorific_tier": "tum" if "तुम" in hi else ("aap" if "आप" in hi or "जी" in hi else "none"),
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "medium",
            "source_rule": "temporal_adverbs_core",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-TEMPORAL-ADVERBS-02",
            "batch_id": "B-29",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    # 2. C-SPATIAL-TERRAIN-ADVERBS-01 (45 pairs)
    for hi, gbm, rom, pron, gloss, ents in DATA_C2:
        rec = {
            "id": f"V3-B29-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["spatial_terrain_adverbs", "copula_present"],
            "domain": "market_money",
            "register": "casual_peer",
            "honorific_tier": "aap" if "जी" in hi or "आप" in hi else "none",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "medium",
            "source_rule": "spatial_terrain_adverbs",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-SPATIAL-TERRAIN-ADVERBS-01",
            "batch_id": "B-29",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    # 3. C-SPATIAL-TERRAIN-ADVERBS-02 (45 pairs)
    for hi, gbm, rom, pron, gloss, ents in DATA_C3:
        rec = {
            "id": f"V3-B29-{seq:05d}",
            "hindi_devanagari": hi,
            "garhwali_devanagari": gbm,
            "garhwali_roman": rom,
            "pronunciation": pron,
            "gloss": gloss,
            "grammar_tags": ["spatial_terrain_adverbs", "copula_present"],
            "domain": "government_public",
            "register": "formal_written",
            "honorific_tier": "aap" if "जी" in hi or "आप" in hi else "none",
            "dialect": "srinagariya_central",
            "dialect_variant_note": None,
            "entities": ents,
            "length_bucket": "medium_7_14",
            "difficulty": "hard",
            "source_rule": "spatial_terrain_adverbs",
            "confidence": "high",
            "needs_native_review": False,
            "code_mixed": False,
            "cell_id": "C-SPATIAL-TERRAIN-ADVERBS-02",
            "batch_id": "B-29",
            "provenance_type": "synthetic_grammar_constrained_v3",
            "human_verified": False,
            "training_ready_gold": False
        }
        records.append(rec)
        seq += 1

    out_path = Path("data/staging/v3_candidates/B-29.raw.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    print(f"Wrote {len(records)} records to {out_path}")

if __name__ == "__main__":
    main()
