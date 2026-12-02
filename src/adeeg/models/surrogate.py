"""Classical Fourier surrogate of the re-uploading VQC (Schuld, Sweke & Meyer 2021;
Landman et al. 2022).

A circuit with L re-uploading layers of Pauli-rotation encodings computes a
truncated Fourier series in x with integer frequencies in [-L, L] per input
(scaled by the input weights). The surrogate is a linear model over random
Fourier features cos(s w.x), sin(s w.x) with w drawn from that integer lattice,
i.e. the same function class, trained by regularized logistic regression.
"""

from __future__ import annotations

import numpy as np
from sklearn.base import BaseEstimator, ClassifierMixin
from sklearn.linear_model import LogisticRegression


class FourierSurrogate(BaseEstimator, ClassifierMixin):
    def __init__(
        self,
        n_layers: int = 3,
        n_features: int = 200,
        scale: float = 1.0,
        C: float = 1.0,
        seed: int = 0,
    ):
        self.n_layers = n_layers
        self.n_features = n_features
        self.scale = scale
        self.C = C
        self.seed = seed

    def _phi(self, X: np.ndarray) -> np.ndarray:
        proj = self.scale * np.asarray(X) @ self.freqs_.T
        return np.hstack([np.cos(proj), np.sin(proj)])

    def fit(self, X, y):
        rng = np.random.default_rng(self.seed)
        d = np.asarray(X).shape[1]
        freqs = rng.integers(-self.n_layers, self.n_layers + 1, size=(self.n_features * 2, d))
        freqs = freqs[np.abs(freqs).sum(axis=1) > 0][: self.n_features]  # drop the zero vector
        self.freqs_ = freqs.astype(float)
        self.lr_ = LogisticRegression(C=self.C, max_iter=5000).fit(self._phi(X), y)
        self.classes_ = self.lr_.classes_
        return self

    def decision_function(self, X) -> np.ndarray:
        return self.lr_.decision_function(self._phi(X))

    def predict(self, X):
        return self.lr_.predict(self._phi(X))
