"""Robustness of the fidelity kernels to finite shots and hardware-like noise (stage 6).

Shots: the compute-uncompute estimator of K_ij measures the all-zero outcome with
probability K_ij, so with s shots the estimate is Binomial(s, K_ij) / s (diagonal exactly 1).
The noisy Gram matrix may lose positive semi-definiteness; `psd_clip` clips negative
eigenvalues of training Gram matrices (Hubregtsen et al., 2022).

Noise: the IQP circuit is simulated with density matrices. After every layer (the Hadamard
layer and the diagonal phase layer of each repeat) a local depolarizing channel with
PennyLane's convention, rho -> (1 - p) rho + p/3 (X rho X + Y rho Y + Z rho Z), acts on
every qubit. The kernel is K_ij = Tr(rho_i rho_j), computed from one density matrix per
sample (O(n) simulations, not O(n^2) compute-uncompute circuits).
Readout error: a symmetric bit-flip e on each qubit, to first order K -> (1-e)^q K
+ (1 - (1-e)^q) / 2^q (a stated approximation).
"""

from __future__ import annotations

import numpy as np

from adeeg.models.quantum.statevector import basis_signs, pair_signs, walsh_hadamard


def shot_noise_kernel(
    K: np.ndarray, shots: int, rng: np.random.Generator, symmetric: bool = True
) -> np.ndarray:
    est = rng.binomial(shots, np.clip(K, 0.0, 1.0)) / shots
    if symmetric:
        upper = np.triu(est, 1)
        est = upper + upper.T + np.eye(len(K))
    return est


def psd_clip(K: np.ndarray) -> np.ndarray:
    vals, vecs = np.linalg.eigh((K + K.T) / 2)
    return (vecs * np.clip(vals, 0.0, None)) @ vecs.T


def readout_kernel(K: np.ndarray, error: float, n_qubits: int) -> np.ndarray:
    keep = (1 - error) ** n_qubits
    return keep * K + (1 - keep) / 2**n_qubits


def _depolarize(rho: np.ndarray, p: float, n_qubits: int) -> np.ndarray:
    """Local depolarizing (PennyLane convention p) on every qubit; rho (n, D, D)."""
    if p == 0:
        return rho
    lam = 4 * p / 3  # replacement probability: (1 - lam) rho + lam * I/2 (x) Tr_k rho
    n, dim, _ = rho.shape
    for k in range(n_qubits):
        t = rho.reshape((n,) + (2,) * n_qubits * 2)
        row, col = 1 + k, 1 + n_qubits + k
        traced = np.trace(t, axis1=row, axis2=col)  # partial trace over qubit k
        mixed = np.expand_dims(np.expand_dims(traced, row), col)  # re-insert axes
        eye = (
            np.eye(2).reshape(
                [1] * (row) + [2] + [1] * (col - row - 1) + [2] + [1] * (t.ndim - col - 1)
            )
            / 2
        )
        t = (1 - lam) * t + lam * mixed * eye
        rho = t.reshape(n, dim, dim)
    return rho


def iqp_density_matrices(X: np.ndarray, lam: float, reps: int, p: float) -> np.ndarray:
    X = np.asarray(X, dtype=np.float64)
    n, q = X.shape
    dim = 2**q
    s = basis_signs(q)
    pairs, ss = pair_signs(q)
    phase = (lam * X) @ s.T
    if len(pairs):
        phase = phase + (lam**2 * X[:, pairs[:, 0]] * X[:, pairs[:, 1]]) @ ss.T
    d = np.exp(-0.5j * phase)  # (n, D) diagonal of the phase layer
    rho = np.zeros((n, dim, dim), dtype=np.complex128)
    rho[:, 0, 0] = 1.0
    for _ in range(reps):
        # Hadamard layer on both sides: W rho W (W = H^{(x)q}, real symmetric)
        rho = walsh_hadamard(rho)  # acts on the last axis: rho W
        rho = np.swapaxes(walsh_hadamard(np.swapaxes(rho, 1, 2)), 1, 2)  # W rho
        rho = _depolarize(rho, p, q)
        rho = rho * (d[:, :, None] * d.conj()[:, None, :])  # D rho D^dagger
        rho = _depolarize(rho, p, q)
    return rho


def density_kernel(rho_a: np.ndarray, rho_b: np.ndarray) -> np.ndarray:
    """K_ij = Tr(rho_a_i rho_b_j) = sum_xy rho_a_i[x,y] conj(rho_b_j[x,y]) (Hermitian)."""
    a = rho_a.reshape(len(rho_a), -1)
    b = rho_b.reshape(len(rho_b), -1)
    return np.real(a @ b.conj().T)
