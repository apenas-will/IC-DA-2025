"""The in-fold input chain shared by classical and quantum models.

    impute (median) -> fixed transforms (log10) -> StandardScaler
      [matched regime] -> PCA(d) -> StandardScaler -> clip to [-clip, clip]

Fitted on training epochs only (and refitted inside every inner fold). In the
matched regime every model of a fold receives the very same X_d; clipping keeps
standardized inputs inside a range where angle encodings do not wrap around.
"""

from __future__ import annotations

import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.decomposition import PCA
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, StandardScaler


class Log10Columns(BaseEstimator, TransformerMixin):
    """log10 of the columns whose names start with any of `prefixes`."""

    def __init__(self, columns: list[str], prefixes: tuple[str, ...] = ()):
        self.columns = columns
        self.prefixes = prefixes

    def fit(self, X, y=None):
        self.mask_ = np.array([c.startswith(tuple(self.prefixes)) for c in self.columns])
        return self

    def transform(self, X):
        X = np.array(X, dtype=float, copy=True)
        X[:, self.mask_] = np.log10(np.clip(X[:, self.mask_], 1e-12, None))
        return X


def input_chain(
    columns: list[str],
    log_prefixes: tuple[str, ...],
    n_components: int | None,
    clip: float,
    seed: int,
    raw: bool = False,
) -> Pipeline:
    if raw:  # covariance triangles: no transform that would break positive definiteness
        return Pipeline([("impute", SimpleImputer(strategy="median"))])
    steps = [
        ("impute", SimpleImputer(strategy="median")),
        ("log", Log10Columns(columns, log_prefixes)),
        ("scale", StandardScaler()),
    ]
    if n_components is not None:
        steps += [
            ("pca", PCA(n_components=n_components, random_state=seed)),
            ("rescale", StandardScaler()),
            ("clip", FunctionTransformer(np.clip, kw_args={"a_min": -clip, "a_max": clip})),
        ]
    return Pipeline(steps)
