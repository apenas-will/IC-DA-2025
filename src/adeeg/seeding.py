"""Seed control (adapted from IC-QTD-2026).

Two mechanisms:

* `set_global_seed` seeds every global RNG at the start of a run, as a
  safety net for library code that draws from global state.
* `derive_seed` gives each unit of work (subject, repetition, fold, model)
  its own seed computed from its identity, never from execution order. A
  result therefore does not depend on how many workers ran, in which order
  the units finished, or which units were skipped because they already
  existed (resumed runs).
"""

from __future__ import annotations

import hashlib
import os
import random

import numpy as np

from adeeg.logging_utils import get_logger

logger = get_logger(__name__)


def set_global_seed(seed: int) -> int:
    """Seed every RNG we know about. Returns the seed itself."""
    os.environ["PYTHONHASHSEED"] = str(seed)
    random.seed(seed)
    np.random.seed(seed)  # noqa: NPY002 - safety net for libraries using global state

    try:
        import torch

        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
    except ImportError:
        pass

    logger.debug("Global seed set to %d", seed)
    return seed


def derive_seed(base_seed: int, *keys: object) -> int:
    """Deterministic 32-bit seed from a base seed and any identifying keys.

    `derive_seed(42, "sub-001", 3)` is the same on every machine and every
    Python process (unlike `hash()`, which is salted per process).
    """
    payload = "|".join([str(base_seed), *map(str, keys)]).encode("utf-8")
    return int.from_bytes(hashlib.sha256(payload).digest()[:4], "little")


def rng_for(base_seed: int, *keys: object) -> np.random.Generator:
    """A numpy Generator seeded by `derive_seed(base_seed, *keys)`."""
    return np.random.default_rng(derive_seed(base_seed, *keys))
