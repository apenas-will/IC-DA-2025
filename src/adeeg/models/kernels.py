"""Kernel SVMs with a common interface for quantum kernels and their classical controls.

Every kernel has one bandwidth knob. Its scale is anchored on the *training* data
of each fit (median off-diagonal kernel value = 0.5), and the hyperparameter grid
multiplies that anchor, so every kernel family gets the same coverage from
nearly flat to nearly diagonal Gram matrices (Shaydulin & Wild, 2022). The SVC is
always `SVC(kernel="precomputed")` with the same C grid; within a classical-quantum
pair only the kernel differs.

kernel      bandwidth  formula
----------  ---------  --------------------------------------------------------
iqp         lam        |<psi_IQP(lam x)|psi_IQP(lam x')>|^2 (entangling, reps=2)
product     lam        prod cos^2(lam (x - x')/2)  (= product-RY fidelity kernel)
projected   gamma      exp(-gamma ||r(x) - r(x')||^2), r = 1-RDM features of IQP(lam0)
rbf         gamma      exp(-gamma ||x - x'||^2)
laplacian   gamma      exp(-gamma ||x - x'||_1)
"""

from __future__ import annotations

import hashlib
from collections import OrderedDict

import numpy as np
from scipy.spatial.distance import cdist
from sklearn.base import BaseEstimator, ClassifierMixin
from sklearn.svm import SVC

from adeeg.models.quantum.statevector import (
    fidelity_kernel,
    iqp_states,
    product_ry_kernel,
    single_qubit_expectations,
)

QUANTUM_KERNELS = {"iqp", "product", "projected"}
_ANCHOR_SAMPLE = 300
_CACHE: OrderedDict = OrderedDict()  # per process: anchors, embeddings and Gram matrices
_CACHE_MAX = 64


def _digest(X: np.ndarray) -> str:
    return hashlib.sha1(np.ascontiguousarray(X).tobytes()).hexdigest()


def _cached(key, compute):
    """Memoize within a worker. Every config of an inner fold reuses the same training
    data, so anchors and Gram matrices are shared across the C grid."""
    if key in _CACHE:
        _CACHE.move_to_end(key)
        return _CACHE[key]
    value = compute()
    _CACHE[key] = value
    if len(_CACHE) > _CACHE_MAX:
        _CACHE.popitem(last=False)
    return value


def _median_offdiag(K: np.ndarray) -> float:
    return float(np.median(K[~np.eye(len(K), dtype=bool)]))


def _anchor_lam(X: np.ndarray, kernel: str, reps: int, rng: np.random.Generator) -> float:
    """Smallest lam (log grid) at which the median off-diagonal kernel drops to 0.5."""
    sample = X[rng.choice(len(X), min(len(X), _ANCHOR_SAMPLE), replace=False)]
    for lam in np.logspace(-3, 1.5, 91):
        if kernel == "product":
            K = product_ry_kernel(sample, sample, lam)
        else:
            psi = iqp_states(sample, lam, reps)
            K = fidelity_kernel(psi, psi)
        if _median_offdiag(K) <= 0.5:
            return float(lam)
    return float(lam)


def _anchor_gamma(D: np.ndarray) -> float:
    """gamma with median exp(-gamma * D) = 0.5 over off-diagonal entries."""
    med = _median_offdiag(D)
    return float(np.log(2) / med) if med > 0 else 1.0


class KernelSVC(BaseEstimator, ClassifierMixin):
    def __init__(
        self, kernel: str = "rbf", scale: float = 1.0, C: float = 1.0, reps: int = 2, seed: int = 0
    ):
        self.kernel = kernel
        self.scale = scale
        self.C = C
        self.reps = reps
        self.seed = seed

    # -- representation of the training data ------------------------------------------
    def _embed(self, X: np.ndarray):
        if self.kernel == "iqp":
            return iqp_states(X, self.param_, self.reps)
        if self.kernel == "projected":
            return single_qubit_expectations(iqp_states(X, self.lam0_, self.reps))
        return X

    def _gram(self, A, B) -> np.ndarray:
        if self.kernel == "iqp":
            return fidelity_kernel(A, B)
        if self.kernel == "product":
            return product_ry_kernel(A, B, self.param_)
        if self.kernel in {"rbf", "projected"}:
            return np.exp(-self.param_ * cdist(A, B, "sqeuclidean"))
        if self.kernel == "laplacian":
            return np.exp(-self.param_ * cdist(A, B, "cityblock"))
        raise ValueError(f"unknown kernel {self.kernel!r}")

    def fit(self, X, y):
        X = np.asarray(X, dtype=np.float64)
        self.train_digest_ = _digest(X)
        base = (self.train_digest_, self.kernel, self.reps, self.seed)

        def anchor():
            rng = np.random.default_rng(self.seed)
            if self.kernel in {"iqp", "product"}:
                return _anchor_lam(X, self.kernel, self.reps, rng), None
            lam0 = None
            R = X
            if self.kernel == "projected":
                lam0 = _anchor_lam(X, "iqp", self.reps, rng)
                R = single_qubit_expectations(iqp_states(X, lam0, self.reps))
            sample = R[rng.choice(len(R), min(len(R), _ANCHOR_SAMPLE), replace=False)]
            metric = "cityblock" if self.kernel == "laplacian" else "sqeuclidean"
            return _anchor_gamma(cdist(sample, sample, metric)), lam0

        self.anchor_, self.lam0_ = _cached(base + ("anchor",), anchor)
        if self.kernel in {"iqp", "product"}:
            # lam enters the kernel ~quadratically at small angles: scale lam by sqrt(scale)
            self.param_ = self.anchor_ * np.sqrt(self.scale)
        else:
            self.param_ = self.anchor_ * self.scale
        self.train_repr_ = _cached(base + ("embed", self.param_), lambda: self._embed(X))
        gram = _cached(
            base + ("gram", self.param_), lambda: self._gram(self.train_repr_, self.train_repr_)
        )
        self.svc_ = SVC(kernel="precomputed", C=self.C)
        self.svc_.fit(gram, y)
        self.classes_ = self.svc_.classes_
        return self

    def gram_train(self) -> np.ndarray:
        return self._gram(self.train_repr_, self.train_repr_)

    def decision_function(self, X) -> np.ndarray:
        X = np.asarray(X, dtype=np.float64)
        key = (_digest(X), self.train_digest_, self.kernel, self.reps, self.seed, self.param_)
        K = _cached(key + ("cross",), lambda: self._gram(self._embed(X), self.train_repr_))
        return self.svc_.decision_function(K)

    def predict(self, X):
        return self.classes_[(self.decision_function(X) > 0).astype(int)]
