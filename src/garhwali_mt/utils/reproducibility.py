"""Reproducibility helpers for libraries used by this project."""

from __future__ import annotations

import random


def set_reproducible_seed(seed: int) -> None:
    """Seed Python, NumPy, and Transformers/PyTorch when installed."""

    random.seed(seed)
    try:
        import numpy as np

        np.random.seed(seed)
    except ImportError:  # NumPy is optional outside training.
        pass
    try:
        from transformers import set_seed

        set_seed(seed)
    except ImportError:  # Lightweight data tooling need not install Transformers.
        pass
