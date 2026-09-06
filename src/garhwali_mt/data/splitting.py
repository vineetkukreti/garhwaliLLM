"""Deterministic group-aware dataset splitting."""

from __future__ import annotations

import hashlib
from collections import Counter, defaultdict
from typing import Iterable


def group_score(group: str, seed: int) -> float:
    digest = hashlib.sha256(f"{seed}:{group}".encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "big") / 2**64


def assign_split(group: str, seed: int, train_ratio: float, validation_ratio: float) -> str:
    value = group_score(group, seed)
    if value < train_ratio:
        return "train"
    if value < train_ratio + validation_ratio:
        return "validation"
    return "test"


def split_records(
    records: Iterable[dict],
    *,
    seed: int = 42,
    train_ratio: float = 0.90,
    validation_ratio: float = 0.05,
) -> tuple[dict[str, list[dict]], dict]:
    """Assign every ``split_group`` atomically and return splits plus a report."""

    if not 0 < train_ratio < 1:
        raise ValueError("train ratio must be between 0 and 1")
    if validation_ratio <= 0 or train_ratio + validation_ratio >= 1:
        raise ValueError("ratios must leave a positive test portion")
    buckets: dict[str, list[dict]] = defaultdict(list)
    assignments: dict[str, str] = {}
    for record in records:
        group = record.get("split_group")
        if not group:
            raise ValueError("Every record must have a non-empty split_group")
        split = assignments.setdefault(
            group, assign_split(group, seed, train_ratio, validation_ratio)
        )
        output = dict(record)
        output["split"] = split
        buckets[split].append(output)
    for split in ("train", "validation", "test"):
        buckets.setdefault(split, [])
    report = {
        "seed": seed,
        "ratios": {
            "train": train_ratio,
            "validation": validation_ratio,
            "test": 1 - train_ratio - validation_ratio,
        },
        "records": {split: len(buckets[split]) for split in ("train", "validation", "test")},
        "groups": dict(Counter(assignments.values())),
    }
    return dict(buckets), report
