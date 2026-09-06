"""Configuration-to-training orchestration."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from garhwali_mt.config import load_config
from garhwali_mt.models.training import train


def run_training(config_path: str | Path) -> dict[str, Any]:
    return train(load_config(config_path))
