"""Classification tasks: which groups take part and which one is positive."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class Task:
    name: str
    positive: tuple[str, ...]
    negative: tuple[str, ...]

    @property
    def groups(self) -> tuple[str, ...]:
        return self.positive + self.negative

    def labels(self, groups: pd.Series) -> np.ndarray:
        """1 for positive, 0 for negative; rows outside the task must be filtered first."""
        if not groups.isin(self.groups).all():
            raise ValueError(f"{self.name}: groups outside the task present")
        return groups.isin(self.positive).to_numpy().astype(int)


TASKS: dict[str, Task] = {
    "AD_CN": Task("AD_CN", ("AD",), ("CN",)),
    "FTD_CN": Task("FTD_CN", ("FTD",), ("CN",)),
    "AD_FTD": Task("AD_FTD", ("AD",), ("FTD",)),
    "DEM_CN": Task("DEM_CN", ("AD", "FTD"), ("CN",)),
}


def get_task(name: str) -> Task:
    if name not in TASKS:
        raise KeyError(f"unknown task {name!r}; available: {sorted(TASKS)}")
    return TASKS[name]
