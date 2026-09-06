#!/usr/bin/env python3
"""Read-only corpus dashboard: where does annotation stand, and is it on track?

Counts staging candidates, gold (reviewed/adjudicated) pairs, and rejects, broken
down by quality_status, direction, domain, dialect and annotator, and shows
progress against the milestone ladder in docs/specifications/00_MASTER_ROADMAP.md
(M1 = 2,000 gold pairs, M2 = 5,000, M3 = 10,000).

Run:
    PYTHONPATH=src .venv/bin/python scripts/corpus_status.py
"""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path

from garhwali_mt.io import read_jsonl

_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_STAGING = _ROOT / "data" / "staging" / "annotations.jsonl"
DEFAULT_GOLD = _ROOT / "data" / "gold" / "corpus.jsonl"
DEFAULT_REJECTED = _ROOT / "data" / "staging" / "rejected.jsonl"

GOLD_STATUSES = {"reviewed", "adjudicated"}
MILESTONES = [("M1", 2_000), ("M2", 5_000), ("M3", 10_000)]
BAR_WIDTH = 40


def _load(path: Path) -> list[dict]:
    return list(read_jsonl(path)) if Path(path).exists() else []


def _bar(value: int, total: int, width: int = 28) -> str:
    if total <= 0:
        return ""
    filled = round(width * min(value, total) / total)
    return "#" * filled + "." * (width - filled)


def _table(title: str, counter: Counter, print_fn, limit: int | None = None) -> None:
    print_fn(f"\n{title}")
    if not counter:
        print_fn("  (none)")
        return
    total = sum(counter.values())
    items = counter.most_common(limit)
    label_w = max(len(str(k)) for k, _ in items)
    for key, n in items:
        print_fn(f"  {str(key):<{label_w}}  {n:>6}  {_bar(n, total)}")
    if limit and len(counter) > limit:
        print_fn(f"  ... and {len(counter) - limit} more")


def run(args: argparse.Namespace, *, print_fn=print) -> int:
    staging = _load(args.staging)
    gold = _load(args.gold)
    rejected = _load(args.rejected)

    all_records = staging + gold + rejected
    gold_pairs = [r for r in gold if r.get("quality_status") in GOLD_STATUSES]
    n_candidates = sum(1 for r in staging if r.get("quality_status") == "candidate")

    print_fn("=" * 72)
    print_fn("  GARHWALI <-> HINDI CORPUS STATUS")
    print_fn("=" * 72)
    print_fn(f"  staging candidates : {n_candidates:>6}   (awaiting review)")
    print_fn(f"  gold pairs         : {len(gold_pairs):>6}   (reviewed / adjudicated)")
    print_fn(f"  rejected           : {len(rejected):>6}   (kept with reasons, never trained on)")
    accept_pool = len(gold_pairs) + len(rejected)
    if accept_pool:
        rate = 100 * len(gold_pairs) / accept_pool
        print_fn(f"  acceptance rate    : {rate:>5.1f}%  (gold / (gold + rejected))")

    print_fn("\n" + "-" * 72)
    print_fn("  MILESTONE LADDER (gold pairs -- docs/specifications/00_MASTER_ROADMAP.md)")
    print_fn("-" * 72)
    have = len(gold_pairs)
    for name, target in MILESTONES:
        pct = 100 * have / target
        status = "DONE" if have >= target else f"{pct:4.1f}%"
        print_fn(f"  {name}  {have:>6} / {target:<6}  [{_bar(have, target, BAR_WIDTH)}]  {status}")
    nxt = next((t for _, t in MILESTONES if have < t), None)
    if nxt:
        print_fn(f"  -> {nxt - have} more gold pairs to reach the next milestone")
    else:
        print_fn("  -> all listed milestones reached")

    _table("BY quality_status (all layers)", Counter(r.get("quality_status") for r in all_records), print_fn)
    _table("BY direction (all layers)", Counter(r.get("direction") for r in all_records), print_fn)
    _table("GOLD by domain", Counter(r.get("domain") for r in gold_pairs), print_fn)
    _table("GOLD by dialect (verbatim labels)", Counter(r.get("dialect") for r in gold_pairs), print_fn)
    _table("BY annotator / translator_id (all layers)",
           Counter(r.get("translator_id") for r in all_records if r.get("translator_id")),
           print_fn, limit=args.top)

    if rejected:
        reasons = Counter()
        for r in rejected:
            notes = r.get("notes")
            reason = None
            if isinstance(notes, str):
                import json
                try:
                    reason = json.loads(notes).get("review", {}).get("reject_reason")
                except (ValueError, AttributeError):
                    reason = None
            reasons[reason or "unspecified"] += 1
        _table("REJECTIONS by reason", reasons, print_fn)

    print_fn("\n" + "=" * 72)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--staging", type=Path, default=DEFAULT_STAGING)
    parser.add_argument("--gold", type=Path, default=DEFAULT_GOLD)
    parser.add_argument("--rejected", type=Path, default=DEFAULT_REJECTED)
    parser.add_argument("--top", type=int, default=15, help="max annotators to list")
    return parser


def main(argv=None, *, print_fn=print) -> int:
    return run(build_parser().parse_args(argv), print_fn=print_fn)


if __name__ == "__main__":
    raise SystemExit(main())
