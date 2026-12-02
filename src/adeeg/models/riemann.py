"""Riemannian tangent-space classifier (EEG-specific classical baseline, regime A only).

Input rows are concatenated upper triangles of one covariance matrix per band. Each band
is projected to the tangent space at its training-set Riemannian mean, the projections
are concatenated, standardized and fed to an L2 logistic regression.
"""

from __future__ import annotations

import numpy as np
from sklearn.base import BaseEstimator, ClassifierMixin
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

from adeeg.features.covariance import from_upper_triangle


class TangentSpaceLR(BaseEstimator, ClassifierMixin):
    def __init__(self, n_channels: int = 19, C: float = 1.0):
        self.n_channels = n_channels
        self.C = C

    def _split(self, X: np.ndarray) -> list[np.ndarray]:
        per_band = self.n_channels * (self.n_channels + 1) // 2
        if X.shape[1] % per_band:
            raise ValueError("columns are not a whole number of covariance triangles")
        return [
            from_upper_triangle(X[:, i : i + per_band], self.n_channels)
            for i in range(0, X.shape[1], per_band)
        ]

    def _project(self, X: np.ndarray, fit: bool) -> np.ndarray:
        from pyriemann.tangentspace import TangentSpace

        bands = self._split(np.asarray(X, dtype=np.float64))
        if fit:
            self.ts_ = [TangentSpace(metric="riemann").fit(b) for b in bands]
        return np.hstack([ts.transform(b) for ts, b in zip(self.ts_, bands, strict=True)])

    def fit(self, X, y):
        Z = self._project(X, fit=True)
        self.scaler_ = StandardScaler().fit(Z)
        self.lr_ = LogisticRegression(C=self.C, max_iter=5000).fit(self.scaler_.transform(Z), y)
        self.classes_ = self.lr_.classes_
        return self

    def decision_function(self, X) -> np.ndarray:
        return self.lr_.decision_function(self.scaler_.transform(self._project(X, fit=False)))

    def predict(self, X):
        return self.classes_[(self.decision_function(X) > 0).astype(int)]
