"""Repository paths that do not depend on the process working directory."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=1)
def project_root() -> Path:
    """Return the checkout root containing ``pyproject.toml``."""

    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pyproject.toml").is_file():
            return candidate
    raise RuntimeError("Could not locate project root from installed package")


def resolve_project_path(path: str | Path) -> Path:
    """Resolve an absolute path or a path relative to the checkout root."""

    value = Path(path).expanduser()
    return value.resolve() if value.is_absolute() else (project_root() / value).resolve()


def ensure_directory(path: str | Path) -> Path:
    output = resolve_project_path(path)
    output.mkdir(parents=True, exist_ok=True)
    return output
