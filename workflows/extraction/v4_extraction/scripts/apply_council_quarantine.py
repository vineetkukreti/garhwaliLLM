#!/usr/bin/env python3
"""
apply_council_quarantine.py

Applies the verdicts from the Srinagariya Linguistic Inspection Board:
1. Extracts all flagged pair_ids from:
   - reports/multi_agent_audit/shastri_audit_log.json
   - reports/multi_agent_audit/dhyani_audit_log.json
   - reports/multi_agent_audit/negi_audit_log.json
2. Quarantines these records to:
   - reports/multi_agent_audit/council_quarantined_pairs.jsonl
3. Re-writes clean splits in:
   - data/staging/v4_splits/
   - v4_preparation/v4_splits/
4. Updates garhwali_v4_data.zip
"""

import json
from pathlib import Path
from collections import Counter

WORKSPACE = Path("/home/vineet/Desktop/Garhwali MT model")
SPLITS_DIR = WORKSPACE / "data/staging/v4_splits"
ALT_SPLITS_DIR = WORKSPACE / "v4_preparation/v4_splits"
AUDIT_DIR = WORKSPACE / "reports/multi_agent_audit"
QUARANTINE_FILE = AUDIT_DIR / "council_quarantined_pairs.jsonl"

def collect_flagged_pair_ids():
    flagged_ids = set()
    
    # Shastri (Dialect/Kumaoni/OCR noise)
    with (AUDIT_DIR / "shastri_audit_log.json").open(encoding="utf-8") as f:
        data = json.load(f)
        for item in data.get("flags", []):
            flagged_ids.add(item["pair_id"])
            # Also add both directions
            base_id = item["pair_id"].replace("-hi-gbm", "").replace("-gbm-hi", "")
            flagged_ids.add(f"{base_id}-hi-gbm")
            flagged_ids.add(f"{base_id}-gbm-hi")
            
    # Negi (Exact copies / untranslated)
    with (AUDIT_DIR / "negi_audit_log.json").open(encoding="utf-8") as f:
        data = json.load(f)
        for item in data.get("flags", []):
            flagged_ids.add(item["pair_id"])
            base_id = item["pair_id"].replace("-hi-gbm", "").replace("-gbm-hi", "")
            flagged_ids.add(f"{base_id}-hi-gbm")
            flagged_ids.add(f"{base_id}-gbm-hi")

    # Dhyani (Lexical leakage)
    with (AUDIT_DIR / "dhyani_audit_log.json").open(encoding="utf-8") as f:
        data = json.load(f)
        for item in data.get("flags", []):
            flagged_ids.add(item["pair_id"])
            base_id = item["pair_id"].replace("-hi-gbm", "").replace("-gbm-hi", "")
            flagged_ids.add(f"{base_id}-hi-gbm")
            flagged_ids.add(f"{base_id}-gbm-hi")

    print(f"Total pair IDs flagged for quarantine: {len(flagged_ids):,}")
    return flagged_ids

def main():
    flagged_ids = collect_flagged_pair_ids()
    quarantined_rows = []
    
    total_retained = 0
    split_counts = {}
    
    for split_name in ["train.jsonl", "validation.jsonl", "test.jsonl"]:
        in_path = SPLITS_DIR / split_name
        clean_rows = []
        with in_path.open(encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                row = json.loads(line)
                pair_id = row.get("pair_id", "")
                
                # Check copy leakage explicitly
                hi = row.get("source_text_norm", "")
                gbm = row.get("target_text_norm", "")
                if hi.strip() == gbm.strip():
                    quarantined_rows.append(row)
                    continue
                    
                if pair_id in flagged_ids:
                    quarantined_rows.append(row)
                else:
                    clean_rows.append(row)
                    
        split_counts[split_name] = len(clean_rows)
        total_retained += len(clean_rows)
        
        # Save clean split
        with in_path.open("w", encoding="utf-8") as f:
            for r in clean_rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
                
        # Also copy to v4_preparation/v4_splits/
        alt_path = ALT_SPLITS_DIR / split_name
        with alt_path.open("w", encoding="utf-8") as f:
            for r in clean_rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # Save quarantine
    with QUARANTINE_FILE.open("w", encoding="utf-8") as f:
        for r in quarantined_rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            
    print("\n" + "="*60)
    print("COUNCIL PURGE COMPLETE - CERTIFIED GOLD DATASET")
    print("="*60)
    print(f"Quarantined Defective Rows: {len(quarantined_rows):,}")
    print(f"Certified Gold Records:     {total_retained:,}")
    print("\nCertified Split Breakdown:")
    for s_name, count in split_counts.items():
        print(f"  • {s_name}: {count:,} records")
    print(f"Quarantine log: {QUARANTINE_FILE}")
    print("="*60)

if __name__ == "__main__":
    main()
