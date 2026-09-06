"""Experiment lineage metadata."""

from __future__ import annotations

import importlib.metadata
import platform
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from garhwali_mt.io import sha256_file


def git_commit(root: Path) -> str | None:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    return result.stdout.strip() or None


def package_versions(
    names: tuple[str, ...] = ("torch", "transformers", "datasets", "sacrebleu"),
) -> dict[str, str]:
    versions: dict[str, str] = {}
    for name in names:
        try:
            versions[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            continue
    return versions


def _path_label(path: str | Path, root: Path) -> str:
    value = Path(path).resolve()
    try:
        return str(value.relative_to(root.resolve()))
    except ValueError:
        return str(value)


def build_run_manifest(config: dict[str, Any], *, root: Path) -> dict[str, Any]:
    """Build model/dataset/config lineage without mutating the configuration."""

    train_path = Path(config["train_file"])
    validation_path = Path(config["validation_file"])
    public_config = {key: value for key, value in config.items() if not key.startswith("_")}
    return {
        "schema_version": 1,
        "experiment_id": config.get("experiment_id") or config.get("run_name"),
        "model_version": config.get("model_version") or config.get("run_name"),
        "dataset_version": config.get("dataset_version", "unspecified"),
        "data_tier": config.get("data_tier", "unspecified"),
        "preprocessing_version": config.get("preprocessing_version", "task-prefix-nfc-v1"),
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": git_commit(root),
        "seed": int(config.get("seed", 42)),
        "model_name_or_path": config["model_name_or_path"],
        "model_revision": config.get("model_revision", "main"),
        "config": public_config,
        "hashes": {
            "configs": {
                _path_label(path, root): sha256_file(path)
                for path in config.get("_config_sources", [config["_config_path"]])
            },
            "train_sha256": sha256_file(train_path),
            "validation_sha256": sha256_file(validation_path),
        },
        "environment": {
            "python": platform.python_version(),
            "platform": platform.platform(),
            "packages": package_versions(),
        },
    }
