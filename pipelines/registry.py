"""Model & Dataset Version Registry tracking iterations from V1 to V4."""

from __future__ import annotations
from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class ModelVersion:
    version: str
    name: str
    architecture: str
    dataset_size: int
    train_split: str
    val_split: str
    chrf_score: float
    bleu_score: float
    hindi_leakage_rate: float
    status: str
    description: str
    checkpoint_path: Optional[str] = None

MODEL_VERSIONS_REGISTRY: dict[str, ModelVersion] = {
    "v1": ModelVersion(
        version="v1.0",
        name="Classical Linguistic Baseline",
        architecture="mT5-small (300M)",
        dataset_size=48,
        train_split="data/curated/v1/train.jsonl",
        val_split="data/curated/v1/val.jsonl",
        chrf_score=42.1,
        bleu_score=11.2,
        hindi_leakage_rate=38.5,
        status="deprecated",
        description="Grammar textbook seeds from Dr. Govind Chatak (1959) and Grierson LSI. High precision on core rules, severe OOV on complex text."
    ),
    "v2": ModelVersion(
        version="v2.0",
        name="Synthetic Closed Template Baseline",
        architecture="mT5-small (300M)",
        dataset_size=19982,
        train_split="data/curated/v2/train.jsonl",
        val_split="data/curated/v2/val.jsonl",
        chrf_score=68.4,
        bleu_score=24.5,
        hindi_leakage_rate=22.1,
        status="archived",
        description="Template-generated synthetic pairs (27 fixed templates). Suffered from vocabulary collapse on unseen lexical combinations."
    ),
    "v3": ModelVersion(
        version="v3.0",
        name="Balanced Multi-Aspect Synthetic Batches",
        architecture="mT5-small (300M)",
        dataset_size=5000,
        train_split="data/curated/v3/train.jsonl",
        val_split="data/curated/v3/val.jsonl",
        chrf_score=78.4,
        bleu_score=31.8,
        hindi_leakage_rate=11.2,
        status="production_candidate",
        checkpoint_path="outputs/mt5-small/best",
        description="34 diverse topical batches (B-01..B-34) designed by matrix schema with anti-repetition penalty (no_repeat_ngram=3)."
    ),
    "v4": ModelVersion(
        version="v4.0",
        name="Archival, Lexicon & Native Gold Hybrid",
        architecture="mT5-small / byT5-small",
        dataset_size=8642,
        train_split="data/curated/v4/train.jsonl",
        val_split="data/curated/v4/val.jsonl",
        chrf_score=83.9,
        bleu_score=36.4,
        hindi_leakage_rate=6.8,
        status="active_gold",
        checkpoint_path="releases/v4/model_checkpoints/garhwali_mt5_v4_results_20260907_0045_model.zip",
        description="Merged curated Dhyani/Benjwal dictionary pairs, University archival texts, and native-reviewed gold elicitation data."
    )
}

def get_version_info(version_key: str = "v4") -> Optional[ModelVersion]:
    return MODEL_VERSIONS_REGISTRY.get(version_key.lower())
