"""Exact, vectorized statevector simulation of the encodings used by the quantum kernels.

Conventions match PennyLane (checked in tests/test_quantum.py): wire 0 is the most
significant bit of the basis index, RZ(t) = exp(-i t Z / 2), MultiRZ(t) on two wires
= exp(-i t Z(x)Z / 2), RY(t) = exp(-i t Y / 2).

Encodings (one row of X per sample, d features = d qubits, bandwidth lam):
  IQP     (qml.IQPEmbedding, all-to-all, n_repeats=reps) on features lam * x, with the
          pairwise angles lam^2 * x_i * x_j (Shaydulin & Wild form, not Havlicek's
          (pi - x_i)(pi - x_j)). Each repeat = H on every wire, then a diagonal phase,
          so a state costs one Walsh-Hadamard transform per repeat.
  product RY(lam * x_i) on each wire from |0>: no entanglement. Its fidelity kernel is
          exactly prod_k cos^2(lam (x_k - x'_k) / 2), a classical kernel.

Kernels are computed from states computed once per sample: K = |Psi_a Psi_b^dagger|^2,
O(n) state preparations instead of O(n^2) circuit runs.
"""

from __future__ import annotations

from functools import lru_cache
from itertools import combinations

import numpy as np


@lru_cache(maxsize=16)
def basis_signs(n_qubits: int) -> np.ndarray:
    """(2^q, q) matrix of Z eigenvalues s = 1 - 2 b, wire 0 = most significant bit."""
    idx = np.arange(2**n_qubits)
    bits = (idx[:, None] >> np.arange(n_qubits - 1, -1, -1)[None, :]) & 1
    return (1 - 2 * bits).astype(np.float64)


@lru_cache(maxsize=16)
def pair_signs(n_qubits: int) -> tuple[np.ndarray, np.ndarray]:
    pairs = np.array(list(combinations(range(n_qubits), 2)), dtype=int).reshape(-1, 2)
    s = basis_signs(n_qubits)
    return pairs, s[:, pairs[:, 0]] * s[:, pairs[:, 1]]


def walsh_hadamard(psi: np.ndarray) -> np.ndarray:
    """H on every wire, applied along the last axis (normalized fast transform)."""
    n = psi.shape[-1]
    out = psi.reshape(-1, n).copy()
    h = 1
    while h < n:
        out = out.reshape(-1, n // (2 * h), 2, h)
        a, b = out[:, :, 0, :].copy(), out[:, :, 1, :].copy()
        out[:, :, 0, :], out[:, :, 1, :] = a + b, a - b
        out = out.reshape(-1, n)
        h *= 2
    return (out / np.sqrt(n)).reshape(psi.shape)


def iqp_states(X: np.ndarray, lam: float, reps: int = 2) -> np.ndarray:
    X = np.asarray(X, dtype=np.float64)
    n, q = X.shape
    s = basis_signs(q)
    pairs, ss = pair_signs(q)
    angles1 = lam * X  # RZ angles
    phase = angles1 @ s.T
    if len(pairs):
        angles2 = lam**2 * X[:, pairs[:, 0]] * X[:, pairs[:, 1]]  # MultiRZ angles
        phase = phase + angles2 @ ss.T
    diag = np.exp(-0.5j * phase)  # (n, 2^q)
    psi = np.full((n, 2**q), 1 / np.sqrt(2**q), dtype=np.complex128)  # H|0...0>
    psi = psi * diag
    for _ in range(reps - 1):
        psi = walsh_hadamard(psi) * diag
    return psi


def product_ry_states(X: np.ndarray, lam: float) -> np.ndarray:
    X = np.asarray(X, dtype=np.float64)
    half = lam * X / 2
    psi = np.ones((len(X), 1))
    for k in range(X.shape[1]):
        qubit = np.stack([np.cos(half[:, k]), np.sin(half[:, k])], axis=1)  # (n, 2)
        psi = (psi[:, :, None] * qubit[:, None, :]).reshape(len(X), -1)
    return psi.astype(np.complex128)


def product_ry_kernel(Xa: np.ndarray, Xb: np.ndarray, lam: float) -> np.ndarray:
    """Closed form of the product-RY fidelity kernel."""
    diff = np.asarray(Xa)[:, None, :] - np.asarray(Xb)[None, :, :]
    return np.prod(np.cos(lam * diff / 2) ** 2, axis=-1)


def fidelity_kernel(psi_a: np.ndarray, psi_b: np.ndarray) -> np.ndarray:
    return np.abs(psi_a.conj() @ psi_b.T) ** 2


def single_qubit_expectations(psi: np.ndarray) -> np.ndarray:
    """(n, 2^q) states -> (n, 3q) features [<X_k>, <Y_k>, <Z_k>] per qubit (1-RDMs)."""
    n, dim = psi.shape
    q = int(np.log2(dim))
    t = psi.reshape((n,) + (2,) * q)
    feats = []
    for k in range(q):
        moved = np.moveaxis(t, k + 1, 1).reshape(n, 2, -1)
        a, b = moved[:, 0], moved[:, 1]
        cross = (a.conj() * b).sum(axis=1)
        feats += [
            2 * cross.real,
            2 * cross.imag,
            (np.abs(a) ** 2).sum(axis=1) - (np.abs(b) ** 2).sum(axis=1),
        ]
    return np.stack(feats, axis=1)
