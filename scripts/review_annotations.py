#!/usr/bin/env python3
"""Reviewer CLI: promote candidate annotations to the gold corpus.

Reads ``data/staging/annotations.jsonl`` (``quality_status: "candidate"``),
shows the reviewer one record at a time, and lets them:

    [a]ccept   promote as-is                -> data/curated/gold/corpus.jsonl
    [e]dit     correct the target inline    -> data/curated/gold/corpus.jsonl
    [r]eject   with a reason                -> data/staging/rejected.jsonl
    [s]kip     decide later                 (re-presented next run)
    [q]uit

Accepted / edited records advance to ``quality_status: "reviewed"`` with
``reviewer_id`` and a review timestamp, have their ``*_norm`` and ``content_hash``
recomputed, and are validated against ``configs/corpus.schema.json`` before being
written. Rejected records are preserved with their reason.

Integrity guards (all enforced in ``garhwali_mt.review``, not here):
  * refuses to promote when the reviewer is the record's translator;
  * refuses to promote text that collides with the frozen benchmark
    (challenge pool + IndicGenBench);
  * preserves dialect / region labels verbatim.

Run:
    PYTHONPATH=src .venv/bin/python scripts/review_annotations.py --reviewer-id rv-001
"""

from __future__ import annotations

import argparse
import datetime as _dt
import textwrap
from pathlib import Path

from garhwali_mt.review import (
    BenchmarkLeakError,
    ReviewError,
    append_jsonl,
    apply_edit,
    benchmark_leak_fields,
    build_benchmark_index,
    load_candidates,
    load_notes,
    load_schema,
    processed_pair_ids,
    promote_record,
    reject_record,
)

_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = _ROOT / "data" / "staging" / "annotations.jsonl"
DEFAULT_GOLD = _ROOT / "data" / "gold" / "corpus.jsonl"
DEFAULT_REJECTED = _ROOT / "data" / "staging" / "rejected.jsonl"
DEFAULT_SCHEMA = _ROOT / "configs" / "corpus.schema.json"
DEFAULT_CHALLENGE = _ROOT / "data" / "benchmark" / "challenge" / "challenge_pool.jsonl"
DEFAULT_INDICGENBENCH = _ROOT / "data" / "benchmark" / "indicgenbench"

RULE = "=" * 72


def _now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).isoformat()


def _render(record: dict, index, print_fn) -> None:
    notes = load_notes(record)
    warnings = notes.get("pair_warnings") or []
    leaked = benchmark_leak_fields(record, index)
    def wrap(value: object) -> str:
        return textwrap.fill(str(value or ""), width=68, subsequent_indent="        ")

    print_fn(RULE)
    print_fn(f"pair_id   : {record.get('pair_id')}")
    print_fn(f"direction : {record.get('direction')}   "
             f"({record.get('source_lang')} -> {record.get('target_lang')})")
    print_fn(f"dialect   : {record.get('dialect')!r}    region: {record.get('region')!r}")
    print_fn(f"domain    : {record.get('domain')!r}    register: {record.get('register')!r}")
    print_fn(f"translator: {record.get('translator_id')}")
    if notes.get("elicitation_prompt"):
        print_fn(f"prompt    : {wrap(notes['elicitation_prompt'])}")
    if notes.get("authored_not_translated"):
        print_fn("note      : Garhwali was AUTHORED by the speaker, not translated")
    print_fn("-" * 72)
    print_fn(f"SOURCE ({record.get('source_lang')}):")
    print_fn(f"    {wrap(record.get('source_text_raw'))}")
    print_fn(f"TARGET ({record.get('target_lang')}):")
    print_fn(f"    {wrap(record.get('target_text_raw'))}")
    print_fn("-" * 72)
    if warnings:
        print_fn(f"!! pair_warnings: {', '.join(warnings)}")
    if notes.get("flag_note"):
        print_fn(f"!! annotator flag: {notes['flag_note']}")
    if leaked:
        print_fn(f"!! BENCHMARK LEAK on {leaked} - cannot be promoted")
    print_fn(RULE)


def _ask_int(prompt, input_fn, print_fn, lo=1, hi=5, default=5):
    while True:
        raw = input_fn(f"{prompt} [{lo}-{hi}, default {default}]: ").strip()
        if not raw:
            return default
        try:
            value = int(raw)
        except ValueError:
            print_fn("  please enter a number")
            continue
        if lo <= value <= hi:
            return value
        print_fn(f"  must be between {lo} and {hi}")


def run(args: argparse.Namespace, *, input_fn=input, print_fn=print) -> int:
    reviewer_id = args.reviewer_id.strip()
    if not reviewer_id:
        print_fn("error: --reviewer-id must not be empty")
        return 2

    schema = load_schema(args.schema)
    index = build_benchmark_index(args.challenge_pool, args.indicgenbench_dir)
    print_fn(f"benchmark guard: {len(index.exact)} reserved sentences indexed")

    done = processed_pair_ids(args.gold_out, args.rejected_out)
    candidates = load_candidates(args.input, direction=args.direction, exclude_ids=done)
    if args.limit is not None:
        candidates = candidates[: args.limit]

    if not candidates:
        print_fn("Nothing to review. (all candidates already accepted/rejected, "
                 "or no candidates match the filter)")
        return 0

    print_fn(f"{len(candidates)} record(s) to review as '{reviewer_id}'"
             + (f"  [direction={args.direction}]" if args.direction else "")
             + ("   -- DRY RUN, nothing will be written" if args.dry_run else ""))

    stats = {"accepted": 0, "edited": 0, "rejected": 0, "skipped": 0, "blocked": 0}

    for record in candidates:
        _render(record, index, print_fn)
        choice = input_fn("action [a]ccept / [e]dit / [r]eject / [s]kip / [q]uit: ").strip().lower()

        if choice in ("q", "quit"):
            print_fn("stopping; remaining records left for next run")
            break
        if choice in ("s", "skip", ""):
            stats["skipped"] += 1
            continue

        working = record
        action = "accept"
        if choice in ("e", "edit"):
            action = "edit"
            print_fn(f"current target: {record.get('target_text_raw')}")
            new_target = input_fn("corrected target text: ")
            try:
                working = apply_edit(record, new_target)
            except ReviewError as exc:
                print_fn(f"  edit rejected: {exc}  -> skipping")
                stats["skipped"] += 1
                continue
            print_fn(f"new target_norm : {working['target_text_norm']}")
            print_fn(f"new content_hash: {working['content_hash']}")

        if choice in ("r", "reject"):
            reason = input_fn("rejection reason: ")
            try:
                rejected = reject_record(
                    record, reviewer_id=reviewer_id, reason=reason, timestamp=_now()
                )
            except ReviewError as exc:
                print_fn(f"  {exc}  -> skipping")
                stats["skipped"] += 1
                continue
            if not args.dry_run:
                append_jsonl(args.rejected_out, rejected)
            print_fn(f"  rejected: {reason}")
            stats["rejected"] += 1
            continue

        if choice not in ("a", "accept", "e", "edit"):
            print_fn("  unrecognised action -> skipping")
            stats["skipped"] += 1
            continue

        adequacy = _ask_int("adequacy (meaning)", input_fn, print_fn)
        fluency = _ask_int("fluency (naturalness)", input_fn, print_fn)
        pii = (input_fn("pii_status [none/review_required/redacted/consented, default none]: ")
               .strip() or "none")

        try:
            promoted = promote_record(
                working,
                reviewer_id=reviewer_id,
                benchmark_index=index,
                schema=schema,
                adequacy=adequacy,
                fluency=fluency,
                pii_status=pii,
                orthography_status="accepted_variant",
                timestamp=_now(),
                action=action,
            )
        except BenchmarkLeakError as exc:
            print_fn(f"  BLOCKED: {exc}")
            stats["blocked"] += 1
            continue
        except ReviewError as exc:
            print_fn(f"  refused: {exc}")
            stats["blocked"] += 1
            continue

        if not args.dry_run:
            append_jsonl(args.gold_out, promoted)
        print_fn(f"  promoted -> {promoted['quality_status']} "
                 f"(adequacy={adequacy}, fluency={fluency})")
        stats["edited" if action == "edit" else "accepted"] += 1

    print_fn(RULE)
    print_fn("Summary: " + "  ".join(f"{k}={v}" for k, v in stats.items()))
    if args.dry_run:
        print_fn("(dry run -- no files were modified)")
    else:
        print_fn(f"gold     -> {args.gold_out}")
        print_fn(f"rejected -> {args.rejected_out}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--reviewer-id", required=True,
                        help="reviewer pseudonym; MUST differ from the record's translator_id")
    parser.add_argument("--limit", type=int, default=None, help="review at most N records")
    parser.add_argument("--direction", choices=["gbm-hi", "hi-gbm", "gbm-en", "en-gbm", "hi-en", "en-hi"],
                        default=None, help="only review records in this direction")
    parser.add_argument("--dry-run", action="store_true", help="show decisions but write nothing")
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--gold-out", type=Path, default=DEFAULT_GOLD)
    parser.add_argument("--rejected-out", type=Path, default=DEFAULT_REJECTED)
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA)
    parser.add_argument("--challenge-pool", type=Path, default=DEFAULT_CHALLENGE)
    parser.add_argument("--indicgenbench-dir", type=Path, default=DEFAULT_INDICGENBENCH)
    return parser


def main(argv=None, *, input_fn=input, print_fn=print) -> int:
    args = build_parser().parse_args(argv)
    try:
        return run(args, input_fn=input_fn, print_fn=print_fn)
    except (EOFError, KeyboardInterrupt):
        print_fn("\naborted; append-only outputs are intact")
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
