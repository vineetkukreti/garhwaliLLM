#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate V3 candidate batches against plans/V3_DATASET_PLAN.json rejection rules.

Usage: PYTHONPATH=src python scripts/validate_v3_batches.py data/staging/v3_candidates/*.raw.json
"""
from __future__ import annotations
import json, re, sys, glob, collections, itertools, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GL = os.path.join(ROOT, "grammar_and_lexicon")
DEVA = r"ऀ-ॿ"
NB = rf"(?<![{DEVA}\w])"   # left boundary
NA = rf"(?![{DEVA}\w])"    # right boundary

def w(tok): return re.compile(NB + re.escape(tok) + NA)

# --- HARD-LEAK rules from the plan -------------------------------------------
UNAMBIGUOUS = {
  "HARD-LEAK-COPULA": ["है", "हैं", "हूँ", "हो", "था", "थी", "थे", "थीं"],
  "HARD-LEAK-NEG":    ["नहीं"],
  "HARD-LEAK-LOC":    ["में"],
  "HARD-LEAK-PROG":   ["रहा", "रही", "रहे"],
  "HARD-LEAK-COM":    ["के साथ"],
}
# ambiguous: also legitimate Garhwali interrogatives (MORPH-PRON-INTERR)
AMBIGUOUS = {"HARD-LEAK-DAT": ["को"], "HARD-LEAK-GEN": ["के"]}
SUFFIX_LEAK = {
  "HARD-LEAK-FUT": re.compile(rf"[{DEVA}]+(ूँगा|ूंगा|एगा|ेगा|एँगे|ेंगे|ेगी|ोगे){NA}"),
  "HARD-LEAK-HAB": re.compile(rf"[{DEVA}]+(ता|ती|ते)\s+(है|हैं|हूँ|हो)"),
}
ERG_NE = re.compile(NB + "ने" + NA)

def load_lexicon():
    forms = set()
    def add(s):
        if isinstance(s, str):
            for t in re.findall(rf"[{DEVA}]+", s): forms.add(t)
    for fn, keys in [
        ("lexicon_master_expanded.jsonl", ("lemma_gbm_deva", "example_gbm")),
        ("lexicon_core_117.jsonl", ("lemma_gbm_deva", "example_gbm")),
        ("sensory_and_sound_lexicon.jsonl", ("lemma_gbm_deva",)),
        ("lexical_relations_source_backed.jsonl", ()),
        ("sentence_pairs_reference_enriched.jsonl", ("gbm",)),
        ("controlled_generation_templates.jsonl", ("gbm_pattern",)),
    ]:
        p = os.path.join(GL, fn)
        if not os.path.exists(p): continue
        for line in open(p, encoding="utf-8"):
            d = json.loads(line)
            for k in keys: add(d.get(k))
            for v in d.get("gbm_forms", []) or []: add(v)
    # every surface form appearing in the grammar rules / paradigms counts as attested
    for fn in ("grammar_rules_expanded_conservative.jsonl", "morphology_paradigms.jsonl", "dialect_variants.jsonl"):
        p = os.path.join(GL, fn)
        if os.path.exists(p):
            for line in open(p, encoding="utf-8"): add(line)
    return forms

ENUMS = {
 "domain": {"daily_conversation","family","agriculture_livestock","weather_mountains","travel_transport",
   "health_clinic","school_education","market_money","government_public","festivals_religion",
   "migration_city","folk_proverbs","modern_tech","emergency"},
 "register": {"casual_peer","respectful_elder","child_directed","formal_written","question","command","exclamation","idiom"},
 "honorific_tier": {"tu","tum","aap","none"},
 "length_bucket": {"short_3_6","medium_7_14","long_15_25","discourse_multi"},
 "difficulty": {"easy","medium","hard"},
 "confidence": {"high","medium","low"},
}
BUCKET = {"short_3_6": (3,6), "medium_7_14": (7,14), "long_15_25": (15,25), "discourse_multi": (1,999)}
REQUIRED = ["id","hindi_devanagari","garhwali_devanagari","garhwali_roman","pronunciation","gloss",
  "grammar_tags","domain","register","honorific_tier","dialect","dialect_variant_note","entities",
  "length_bucket","difficulty","source_rule","confidence","needs_native_review","code_mixed",
  "cell_id","batch_id","provenance_type","human_verified","training_ready_gold"]

def ngrams(s, n=5):
    s = re.sub(r"\s+", " ", s)
    return {s[i:i+n] for i in range(max(len(s)-n+1, 1))}

def main(paths):
    plan = json.load(open(os.path.join(ROOT, "plans", "V3_DATASET_PLAN.json"), encoding="utf-8"))
    targets = {c["cell_id"]: c["target_count"] for c in plan["coverage_matrix"]}
    lex = load_lexicon()
    findings = collections.defaultdict(list)
    all_rows, seen_ids, pool_ngrams, gbm_types = [], set(), [], collections.Counter()
    per_batch = collections.OrderedDict()

    for p in sorted(paths):
        rows = json.load(open(p, encoding="utf-8"))
        bid = os.path.basename(p).split(".")[0]
        per_batch[bid] = rows
        all_rows += [(bid, r) for r in rows]

    for bid, r in all_rows:
        rid = r.get("id", "<no-id>")
        g = r.get("garhwali_devanagari", "") or ""
        h = r.get("hindi_devanagari", "") or ""
        tag = lambda code, msg: findings[code].append((bid, rid, msg))

        for k in REQUIRED:
            if k not in r: tag("SCHEMA-VALID", f"missing key '{k}'")
        for k, allowed in ENUMS.items():
            if k in r and r[k] not in allowed: tag("SCHEMA-VALID", f"{k}={r[k]!r} not in enum")
        if rid in seen_ids: tag("SCHEMA-VALID", "duplicate id")
        seen_ids.add(rid)

        for code, toks in UNAMBIGUOUS.items():
            for t in toks:
                if w(t).search(g): tag(code, f"'{t}' in target: {g}")
        for code, toks in AMBIGUOUS.items():
            for t in toks:
                if w(t).search(g):
                    q = "?" in h or r.get("register") == "question"
                    tag(code + ("-AMBIG" if q else ""), f"'{t}' in target: {g}")
        for code, rx in SUFFIX_LEAK.items():
            if rx.search(g): tag(code, f"Hindi inflection in target: {g}")
        if ERG_NE.search(g): tag("HARD-LEAK-ERG", f"Hindi 'ne' in target: {g}")

        if re.search(r"[A-Za-z]", g) or re.search(r"[A-Za-z]", h):
            tag("SCRIPT-PURITY", f"Latin chars in Devanagari field: {g}")

        n = len(re.findall(rf"[{DEVA}]+", h))
        lo, hi = BUCKET.get(r.get("length_bucket"), (1, 999))
        if not (lo <= n <= hi): tag("LENGTH-HONESTY", f"{n} tokens but bucket={r.get('length_bucket')}")

        for e in r.get("entities") or []:
            if e.get("copied_verbatim") and e.get("surface"):
                if e["surface"] not in g or e["surface"] not in h:
                    tag("ENTITY-VERBATIM", f"entity {e['surface']!r} not identical on both sides")

        unattested = [t for t in re.findall(rf"[{DEVA}]+", g) if t not in lex]
        if unattested and not r.get("needs_native_review"):
            tag("NO-INVENTION", f"unattested {unattested} but needs_native_review=false: {g}")
        elif unattested:
            tag("NO-INVENTION-FLAGGED", f"unattested {unattested} (correctly flagged)")

        if r.get("dialect") != "srinagariya_central": tag("DIALECT-PURITY", f"dialect={r.get('dialect')}")
        if r.get("human_verified") is not False or r.get("training_ready_gold") is not False:
            tag("SCHEMA-VALID", "human_verified/training_ready_gold must be false")

        ng = ngrams(g)
        for prev_id, prev_ng in pool_ngrams:
            j = len(ng & prev_ng) / max(len(ng | prev_ng), 1)
            if j >= 0.80: tag("NO-NEAR-DUP", f"Jaccard {j:.2f} vs {prev_id}: {g}"); break
        pool_ngrams.append((rid, ng))
        gbm_types.update(re.findall(rf"[{DEVA}]+", g))

    # ---- metrics
    total = len(all_rows)
    hard = sum(len(v) for k, v in findings.items()
               if k.startswith("HARD-LEAK") and not k.endswith("-AMBIG"))
    rejected = {rid for k, v in findings.items() if k.startswith("HARD-LEAK") and not k.endswith("-AMBIG")
                for _, rid, _ in v}
    tokens = sum(len(re.findall(rf"[{DEVA}]+", r.get("garhwali_devanagari",""))) for _, r in all_rows)

    print(f"\n{'='*72}\nV3 CANDIDATE VALIDATION — {total} rows across {len(per_batch)} batches\n{'='*72}")
    print(f"batches: " + ", ".join(f"{k}({len(v)})" for k, v in per_batch.items()))
    print(f"\ngbm tokens={tokens}  TYPES={len(gbm_types)}  TTR={len(gbm_types)/max(tokens,1):.4f}")
    print(f"new types per 100 rows = {len(gbm_types)/max(total,1)*100:.1f}   (accept threshold >= 25)")
    print(f"grammar_rule_compliance = {1-len(rejected)/max(total,1):.4f}   (accept >= 0.98)")
    print(f"needs_native_review rate = {sum(1 for _,r in all_rows if r.get('needs_native_review'))/max(total,1):.3f}   (escalate > 0.35)")

    print(f"\n--- FINDINGS BY RULE ---")
    for code in sorted(findings, key=lambda c: -len(findings[c])):
        v = findings[code]
        print(f"\n[{code}]  {len(v)} hit(s)")
        for bid, rid, msg in v[:6]:
            print(f"   {bid} {rid}: {msg[:150]}")
        if len(v) > 6: print(f"   ... and {len(v)-6} more")

    # cell fill
    got = collections.Counter(r.get("cell_id") for _, r in all_rows)
    print(f"\n--- CELL FILL ---")
    for cid, cnt in sorted(got.items()):
        t = targets.get(cid)
        flag = "" if t is not None and abs(cnt - t) <= 2 else "  <-- OFF TARGET" if t else "  <-- UNKNOWN CELL"
        print(f"   {cid}: {cnt} / {t}{flag}")
    if not findings: print("\nNo findings.")
    return 1 if rejected else 0

if __name__ == "__main__":
    args = sys.argv[1:] or glob.glob(os.path.join(ROOT, "data/staging/v3_candidates/*.raw.json"))
    sys.exit(main(args))
