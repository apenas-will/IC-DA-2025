"""Every model of the benchmark, its fixed hyperparameter grid and its score function.

Grids are pre-specified (no adaptive search) and ordered from the most to the least
regularized configuration; ties in the inner CV go to the earliest one. Paired
models have grids of the same size:
  kernel SVMs (quantum iqp/product/projected, classical rbf/laplacian): 6 bandwidth
    factors x 5 C = 30 configurations;
  gradient-trained models (vqc, vqc_noent, mlp_matched) and the Fourier surrogate: 4.

Every model returns a per-epoch score on the logit scale: `decision_function` when
it exists, otherwise log-odds of the predicted probability. Subject scores are the
mean of epoch scores; the decision threshold is fixed at 0.
"""

from __future__ import annotations

from itertools import product
from typing import Any

import numpy as np
from lightgbm import LGBMClassifier
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier

from adeeg.models.kernels import KernelSVC
from adeeg.models.neural import TorchBinaryClassifier
from adeeg.models.riemann import TangentSpaceLR
from adeeg.models.surrogate import FourierSurrogate

BANDWIDTH_FACTORS = [0.25, 0.5, 1.0, 2.0, 4.0, 8.0]
C_VALUES = [0.1, 0.3, 1.0, 3.0, 10.0]
KERNEL_GRID = [{"C": c, "scale": s} for c, s in product(C_VALUES, BANDWIDTH_FACTORS)]
NEURAL_GRID = [{"lr": lr, "epochs": ep} for ep, lr in product([100, 300], [0.01, 0.05])]

MODELS: dict[str, dict[str, Any]] = {
    # name: family (classical / quantum), principle, grid
    "dummy": {"family": "classical", "principle": "baseline", "grid": [{}]},
    "logreg": {
        "family": "classical",
        "principle": "linear discriminative",
        "grid": [{"C": c} for c in [0.01, 0.1, 1.0, 10.0]],
    },
    "lda": {"family": "classical", "principle": "linear generative", "grid": [{}]},
    "gnb": {
        "family": "classical",
        "principle": "probabilistic",
        "grid": [{"var_smoothing": v} for v in [1e-3, 1e-6, 1e-9]],
    },
    "knn": {
        "family": "classical",
        "principle": "instance-based",
        "grid": [{"n_neighbors": k} for k in [101, 51, 25, 11]],
    },
    "svm_rbf": {"family": "classical", "principle": "kernel", "grid": KERNEL_GRID},
    "svm_laplacian": {"family": "classical", "principle": "kernel", "grid": KERNEL_GRID},
    "rf": {
        "family": "classical",
        "principle": "bagged trees",
        "grid": [
            {"min_samples_leaf": leaf, "max_features": mf}
            for leaf, mf in product([20, 5], ["sqrt", 0.3])
        ],
    },
    "lgbm": {
        "family": "classical",
        "principle": "boosted trees",
        "grid": [
            {"num_leaves": nl, "learning_rate": lr} for nl, lr in product([7, 31], [0.03, 0.1])
        ],
    },
    "mlp": {"family": "classical", "principle": "neural network", "grid": NEURAL_GRID},
    "mlp_matched": {"family": "classical", "principle": "neural network", "grid": NEURAL_GRID},
    "fourier_surrogate": {
        "family": "classical",
        "principle": "Fourier surrogate",
        "grid": [{"scale": s, "C": c} for c, s in product([0.1, 1.0], [0.5, 1.0])],
    },
    "riemann_ts": {
        "family": "classical",
        "principle": "Riemannian tangent space (EEG-specific)",
        "grid": [{"C": c} for c in [0.01, 0.1, 1.0, 10.0]],
    },
    "qsvm_iqp": {"family": "quantum", "principle": "kernel", "grid": KERNEL_GRID},
    "qsvm_product": {
        "family": "quantum",
        "principle": "kernel (no entanglement)",
        "grid": KERNEL_GRID,
    },
    "qsvm_projected": {"family": "quantum", "principle": "kernel", "grid": KERNEL_GRID},
    "vqc": {"family": "quantum", "principle": "variational", "grid": NEURAL_GRID},
    "vqc_noent": {
        "family": "quantum",
        "principle": "variational (no entanglement)",
        "grid": NEURAL_GRID,
    },
}
N_LAYERS = 3  # VQC re-uploading layers (fixed, not tuned); also sets the matched MLP and surrogate


def build(name: str, params: dict[str, Any], seed: int, device: str = "auto"):
    if name == "dummy":
        return DummyClassifier(strategy="prior")
    if name == "logreg":
        return LogisticRegression(max_iter=5000, **params)
    if name == "lda":
        return LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto")
    if name == "gnb":
        return GaussianNB(**params)
    if name == "knn":
        return KNeighborsClassifier(**params)
    if name in {"svm_rbf", "svm_laplacian", "qsvm_iqp", "qsvm_product", "qsvm_projected"}:
        kernel = {
            "svm_rbf": "rbf",
            "svm_laplacian": "laplacian",
            "qsvm_iqp": "iqp",
            "qsvm_product": "product",
            "qsvm_projected": "projected",
        }[name]
        return KernelSVC(kernel=kernel, seed=seed, **params)
    if name == "rf":
        return RandomForestClassifier(n_estimators=300, n_jobs=1, random_state=seed, **params)
    if name == "lgbm":
        return LGBMClassifier(
            n_estimators=200,
            min_child_samples=20,
            deterministic=True,
            force_row_wise=True,
            n_jobs=1,
            verbose=-1,
            random_state=seed,
            **params,
        )
    if name in {"mlp", "mlp_matched", "vqc", "vqc_noent"}:
        return TorchBinaryClassifier(
            model=name, n_layers=N_LAYERS, hidden=32, seed=seed, device=device, **params
        )
    if name == "riemann_ts":
        return TangentSpaceLR(**params)
    if name == "fourier_surrogate":
        return FourierSurrogate(n_layers=N_LAYERS, seed=seed, **params)
    raise KeyError(f"unknown model {name!r}")


def scores(estimator, X: np.ndarray) -> np.ndarray:
    """Per-epoch score on the logit scale (positive class = classes_[1])."""
    if hasattr(estimator, "decision_function") and not isinstance(estimator, DummyClassifier):
        return np.asarray(estimator.decision_function(X), dtype=np.float64)
    p = np.clip(estimator.predict_proba(X)[:, 1], 1e-4, 1 - 1e-4)
    return np.log(p / (1 - p))
