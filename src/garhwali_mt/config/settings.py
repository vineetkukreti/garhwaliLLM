"""Small YAML configuration loader with optional composition."""

from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from typing import Any, Iterable

import yaml

from garhwali_mt.exceptions import ConfigurationError
from garhwali_mt.utils.paths import project_root, resolve_project_path

REQUIRED_TRAINING_KEYS = (
    "model_name_or_path",
    "train_file",
    "validation_file",
    "output_dir",
)
PATH_KEYS = {
    "train_file",
    "validation_file",
    "test_file",
    "output_dir",
    "resume_from_checkpoint",
}


def _deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _deep_merge(merged[key], value)
        else:
            merged[key] = deepcopy(value)
    return merged


def _parents(value: str | Path | Iterable[str | Path] | None) -> list[str | Path]:
    if value is None:
        return []
    if isinstance(value, (str, Path)):
        return [value]
    return list(value)


def _load_composed(path: Path, stack: tuple[Path, ...] = ()) -> dict[str, Any]:
    path = path.resolve()
    if path in stack:
        chain = " -> ".join(str(item) for item in (*stack, path))
        raise ConfigurationError(f"Circular config inheritance: {chain}")
    if not path.is_file():
        raise ConfigurationError(f"Configuration file does not exist: {path}")
    try:
        payload = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as exc:
        raise ConfigurationError(f"Invalid YAML in {path}: {exc}") from exc
    if not isinstance(payload, dict):
        raise ConfigurationError(f"Configuration root must be a mapping: {path}")

    merged: dict[str, Any] = {}
    for parent in _parents(payload.pop("extends", None)):
        parent_path = Path(parent)
        if not parent_path.is_absolute():
            parent_path = (path.parent / parent_path).resolve()
        merged = _deep_merge(merged, _load_composed(parent_path, (*stack, path)))
    return _deep_merge(merged, payload)


def _source_paths(path: Path, seen: set[Path] | None = None) -> list[Path]:
    """Return inheritance sources in deterministic parent-first order."""

    resolved = path.resolve()
    visited = seen if seen is not None else set()
    if resolved in visited:
        return []
    visited.add(resolved)
    payload = yaml.safe_load(resolved.read_text(encoding="utf-8")) or {}
    sources: list[Path] = []
    for parent in _parents(payload.get("extends")):
        parent_path = Path(parent)
        if not parent_path.is_absolute():
            parent_path = (resolved.parent / parent_path).resolve()
        sources.extend(_source_paths(parent_path, visited))
    sources.append(resolved)
    return sources


def apply_overrides(config: dict[str, Any], overrides: Iterable[str]) -> dict[str, Any]:
    """Apply repeatable ``--set key=value`` CLI overrides onto a loaded config.

    Values are parsed as YAML scalars, so ``num_beams=4`` becomes an ``int`` and
    ``fp16=true`` becomes a ``bool``. Dotted keys address nested mappings, e.g.
    ``--set model.dropout=0.1`` sets ``config["model"]["dropout"]``.
    """

    result = deepcopy(config)
    for item in overrides:
        if "=" not in item:
            raise ConfigurationError(f"Invalid override (expected key=value): {item!r}")
        key, raw_value = item.split("=", 1)
        parts = key.strip().split(".")
        if not key.strip() or any(not part for part in parts):
            raise ConfigurationError(f"Invalid override key: {item!r}")
        value = yaml.safe_load(raw_value)
        target = result
        for part in parts[:-1]:
            nested = target.get(part)
            if not isinstance(nested, dict):
                nested = {}
                target[part] = nested
            target = nested
        target[parts[-1]] = value
    return result


def load_config(
    path: str | Path,
    *,
    required_keys: Iterable[str] = REQUIRED_TRAINING_KEYS,
    resolve_paths: bool = True,
) -> dict[str, Any]:
    """Load, compose, validate, and optionally resolve a YAML configuration.

    Relative data/artifact paths are interpreted from the repository root, not
    the caller's current working directory. ``extends`` entries are interpreted
    relative to the YAML file that declares them.
    """

    config_path = Path(path).expanduser()
    if not config_path.is_absolute():
        cwd_candidate = (Path.cwd() / config_path).resolve()
        config_path = cwd_candidate if cwd_candidate.exists() else resolve_project_path(config_path)
    config = _load_composed(config_path)
    missing = [key for key in required_keys if config.get(key) in (None, "")]
    if missing:
        raise ConfigurationError(f"Missing config keys: {missing}")

    if resolve_paths:
        for key in PATH_KEYS:
            value = config.get(key)
            if value not in (None, ""):
                config[key] = str(resolve_project_path(value))
    config["_config_path"] = str(config_path.resolve())
    config["_config_sources"] = [str(source) for source in _source_paths(config_path)]
    config["_project_root"] = str(project_root())
    return config
