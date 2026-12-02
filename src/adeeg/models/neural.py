"""Gradient-trained parametric models: the VQC and its neural-network counterparts.

Both are trained by the same routine (full-batch Adam on BCE-with-logits, same
epochs and learning-rate grid, same seed handling), so within the VQC-vs-MLP pair
only the model differs.

VQC (data re-uploading, Perez-Salinas et al. 2020): L layers of
    RY(w_lk * x_k) on every qubit   (trainable input scaling)
    RY(theta_lk0) RZ(theta_lk1)     (trainable rotations)
    CNOT ring                       (removed in the no-entanglement ablation)
read out as the mean of <Z_k> over all qubits (so the ablation still sees every
input), mapped to a logit by a trainable affine a * m + b. Simulated exactly as a
batched statevector in torch (CPU, CUDA or MPS).
"""

from __future__ import annotations

import numpy as np
import torch
from sklearn.base import BaseEstimator, ClassifierMixin
from torch import nn


def resolve_device(device: str = "auto") -> torch.device:
    if device == "auto":
        if torch.cuda.is_available():
            return torch.device("cuda")
        return torch.device("cpu")  # MPS lacks complex support for some ops; CPU is safe
    return torch.device(device)


def _apply_1q(psi: torch.Tensor, gate: torch.Tensor, wire: int) -> torch.Tensor:
    """psi (n, 2, ..., 2); gate (n, 2, 2) or (2, 2) on `wire`."""
    moved = torch.movedim(psi, wire + 1, 1)
    shape = moved.shape
    flat = moved.reshape(shape[0], 2, -1)
    out = torch.einsum("nij,njr->nir", gate.expand(shape[0], 2, 2), flat)
    return torch.movedim(out.reshape(shape), 1, wire + 1)


def _cnot(psi: torch.Tensor, control: int, target: int) -> torch.Tensor:
    moved = torch.movedim(psi, (control + 1, target + 1), (1, 2))
    flipped = torch.cat([moved[:, 0:1], moved[:, 1:2].flip(2)], dim=1)
    return torch.movedim(flipped, (1, 2), (control + 1, target + 1))


def _ry(angle: torch.Tensor) -> torch.Tensor:
    c, s = torch.cos(angle / 2), torch.sin(angle / 2)
    return torch.stack([torch.stack([c, -s], -1), torch.stack([s, c], -1)], -2).to(torch.complex64)


def _rz(angle: torch.Tensor) -> torch.Tensor:
    e = torch.exp(-0.5j * angle.to(torch.complex64))
    zero = torch.zeros_like(e)
    return torch.stack([torch.stack([e, zero], -1), torch.stack([zero, e.conj()], -1)], -2)


def cnot_ring_permutation(n_qubits: int) -> np.ndarray:
    """Gather index equivalent to CNOT(0,1) CNOT(1,2) ... CNOT(q-1,0) (applied in order;
    a single CNOT(0,1) for two qubits). psi_out = psi_in[:, perm]."""
    size = 2**n_qubits
    perm = np.arange(size)
    if n_qubits < 2:
        return perm
    pairs = [(0, 1)] if n_qubits == 2 else [(k, (k + 1) % n_qubits) for k in range(n_qubits)]
    y = np.arange(size)
    for c, t in pairs:
        f = y ^ (((y >> (n_qubits - 1 - c)) & 1) << (n_qubits - 1 - t))
        perm = perm[f]
    return perm


class VQC(nn.Module):
    def __init__(self, n_qubits: int, n_layers: int, entangle: bool = True):
        super().__init__()
        self.n_qubits, self.n_layers, self.entangle = n_qubits, n_layers, entangle
        self.w_in = nn.Parameter(torch.ones(n_layers, n_qubits))
        self.theta = nn.Parameter(0.1 * torch.randn(n_layers, n_qubits, 2))
        self.a = nn.Parameter(torch.tensor(1.0))
        self.b = nn.Parameter(torch.tensor(0.0))
        signs = 1 - 2 * (
            (torch.arange(2**n_qubits)[:, None] >> torch.arange(n_qubits - 1, -1, -1)[None, :]) & 1
        )
        self.register_buffer("signs", signs.float())  # (2^q, q), wire 0 = MSB
        self.register_buffer("ring", torch.as_tensor(cnot_ring_permutation(n_qubits)))

    def expectations(self, x: torch.Tensor) -> torch.Tensor:
        n, q = x.shape
        psi = torch.zeros((n,) + (2,) * q, dtype=torch.complex64, device=x.device)
        psi[(slice(None),) + (0,) * q] = 1.0
        for layer in range(self.n_layers):
            for k in range(q):
                # RY(w x) then RY(theta0) share an axis: one RY(w x + theta0); then RZ(theta1).
                # The fused per-sample 2x2 gate is one tensor contraction instead of three.
                angle = self.w_in[layer, k] * x[:, k] + self.theta[layer, k, 0]
                gate = _rz(self.theta[layer, k, 1]) @ _ry(angle)
                psi = _apply_1q(psi, gate, k)
            if self.entangle and q > 1:
                # The CNOT ring is a permutation of basis states: one gather per layer.
                psi = psi.reshape(n, -1)[:, self.ring].reshape((n,) + (2,) * q)
        probs = (psi.abs() ** 2).reshape(n, -1)
        return probs @ self.signs  # (n, q) <Z_k>

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.a * self.expectations(x).mean(dim=1) + self.b


class MLP(nn.Module):
    def __init__(self, n_inputs: int, hidden: int):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(n_inputs, hidden), nn.Tanh(), nn.Linear(hidden, 1))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x).squeeze(-1)


def vqc_parameter_count(n_qubits: int, n_layers: int) -> int:
    return 3 * n_layers * n_qubits + 2


def matched_hidden_units(n_qubits: int, n_layers: int) -> int:
    """Hidden units of a one-layer MLP with about as many parameters as the VQC."""
    return max(1, round((vqc_parameter_count(n_qubits, n_layers) - 1) / (n_qubits + 2)))


class TorchBinaryClassifier(BaseEstimator, ClassifierMixin):
    """sklearn wrapper; `model` in {"vqc", "vqc_noent", "mlp_matched", "mlp"}."""

    def __init__(
        self,
        model: str = "vqc",
        n_layers: int = 3,
        hidden: int = 32,
        lr: float = 0.05,
        epochs: int = 200,
        weight_decay: float = 0.0,
        seed: int = 0,
        device: str = "auto",
    ):
        self.model = model
        self.n_layers = n_layers
        self.hidden = hidden
        self.lr = lr
        self.epochs = epochs
        self.weight_decay = weight_decay
        self.seed = seed
        self.device = device

    def _build(self, n_inputs: int) -> nn.Module:
        if self.model == "vqc":
            return VQC(n_inputs, self.n_layers, entangle=True)
        if self.model == "vqc_noent":
            return VQC(n_inputs, self.n_layers, entangle=False)
        if self.model == "mlp_matched":
            return MLP(n_inputs, matched_hidden_units(n_inputs, self.n_layers))
        if self.model == "mlp":
            return MLP(n_inputs, self.hidden)
        raise ValueError(f"unknown model {self.model!r}")

    def fit(self, X, y):
        torch.manual_seed(self.seed)
        dev = resolve_device(self.device)
        self.classes_ = np.unique(y)
        Xt = torch.as_tensor(np.asarray(X), dtype=torch.float32, device=dev)
        yt = torch.as_tensor(np.asarray(y) == self.classes_[1], dtype=torch.float32, device=dev)
        self.net_ = self._build(Xt.shape[1]).to(dev)
        opt = torch.optim.Adam(self.net_.parameters(), lr=self.lr, weight_decay=self.weight_decay)
        loss_fn = nn.BCEWithLogitsLoss()
        for _ in range(self.epochs):
            opt.zero_grad()
            loss = loss_fn(self.net_(Xt), yt)
            loss.backward()
            opt.step()
        self.n_parameters_ = sum(p.numel() for p in self.net_.parameters())
        self.final_loss_ = float(loss.detach())
        return self

    @torch.no_grad()
    def decision_function(self, X) -> np.ndarray:
        dev = next(self.net_.parameters()).device
        Xt = torch.as_tensor(np.asarray(X), dtype=torch.float32, device=dev)
        return self.net_(Xt).cpu().numpy().astype(np.float64)

    def predict(self, X):
        return self.classes_[(self.decision_function(X) > 0).astype(int)]
