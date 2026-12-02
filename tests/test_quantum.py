"""The vectorized simulator against PennyLane, plus kernel identities."""

import numpy as np
import pennylane as qml
import pytest

from adeeg.models.kernels import KernelSVC
from adeeg.models.quantum.statevector import (
    fidelity_kernel,
    iqp_states,
    product_ry_kernel,
    product_ry_states,
    single_qubit_expectations,
    walsh_hadamard,
)

rng = np.random.default_rng(0)


def _pl_state(circuit, n_qubits):
    dev = qml.device("default.qubit", wires=n_qubits)
    return np.asarray(qml.QNode(circuit, dev)())


@pytest.mark.parametrize("n_qubits,reps", [(1, 1), (3, 2), (4, 2), (5, 3)])
def test_iqp_matches_pennylane(n_qubits, reps):
    x = rng.uniform(-3, 3, n_qubits)
    lam = 0.7

    def circuit():
        qml.IQPEmbedding(lam * x, wires=range(n_qubits), n_repeats=reps)
        return qml.state()

    np.testing.assert_allclose(
        iqp_states(x[None], lam, reps)[0], _pl_state(circuit, n_qubits), atol=1e-10
    )


def test_product_ry_matches_pennylane_and_closed_form():
    X = rng.uniform(-3, 3, (5, 4))
    lam = 0.9

    def circuit():
        for k in range(4):
            qml.RY(lam * X[0, k], wires=k)
        return qml.state()

    psi = product_ry_states(X, lam)
    np.testing.assert_allclose(psi[0], _pl_state(circuit, 4), atol=1e-12)
    np.testing.assert_allclose(fidelity_kernel(psi, psi), product_ry_kernel(X, X, lam), atol=1e-12)


def test_single_qubit_expectations_match_pennylane():
    x = rng.uniform(-2, 2, 3)

    dev = qml.device("default.qubit", wires=3)

    @qml.qnode(dev)
    def circuit():
        qml.IQPEmbedding(0.8 * x, wires=range(3), n_repeats=2)
        ops = []
        for k in range(3):
            ops += [qml.expval(qml.PauliX(k)), qml.expval(qml.PauliY(k)), qml.expval(qml.PauliZ(k))]
        return ops

    ours = single_qubit_expectations(iqp_states(x[None], 0.8, 2))[0]
    np.testing.assert_allclose(ours, np.asarray(circuit()), atol=1e-10)


def test_walsh_hadamard_is_tensor_power_of_h():
    h = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    H3 = np.kron(np.kron(h, h), h)
    v = rng.normal(size=(2, 8)) + 1j * rng.normal(size=(2, 8))
    np.testing.assert_allclose(walsh_hadamard(v), v @ H3.T, atol=1e-12)


def test_fidelity_kernel_is_psd_with_unit_diagonal():
    psi = iqp_states(rng.normal(size=(20, 4)), 0.5, 2)
    K = fidelity_kernel(psi, psi)
    np.testing.assert_allclose(np.diag(K), 1.0, atol=1e-12)
    assert np.linalg.eigvalsh(K).min() > -1e-10


@pytest.mark.parametrize("kernel", ["iqp", "product", "projected", "rbf", "laplacian"])
def test_kernel_svc_anchor_and_separable_toy(kernel):
    X = np.vstack([rng.normal(-1, 0.4, (30, 3)), rng.normal(1, 0.4, (30, 3))])
    y = np.r_[np.zeros(30), np.ones(30)].astype(int)
    model = KernelSVC(kernel=kernel, scale=1.0, C=1.0, seed=0).fit(X, y)
    K = model.gram_train()
    if kernel != "projected":  # anchored on its own representation
        assert 0.3 < np.median(K[~np.eye(len(K), dtype=bool)]) < 0.7
    assert (model.predict(X) == y).mean() > 0.9
    assert model.decision_function(X[:5]).shape == (5,)


# ---- robustness (noise) ---------------------------------------------------------------
from adeeg.models.quantum.noise import (  # noqa: E402
    density_kernel,
    iqp_density_matrices,
    psd_clip,
    readout_kernel,
    shot_noise_kernel,
)


def test_noiseless_density_matches_pure_states_and_kernel():
    X = rng.normal(size=(6, 3))
    rho = iqp_density_matrices(X, 0.6, 2, p=0.0)
    psi = iqp_states(X, 0.6, 2)
    np.testing.assert_allclose(rho, psi[:, :, None] * psi.conj()[:, None, :], atol=1e-12)
    np.testing.assert_allclose(density_kernel(rho, rho), fidelity_kernel(psi, psi), atol=1e-12)


def test_depolarized_iqp_matches_pennylane_default_mixed():
    x = rng.uniform(-2, 2, 3)
    lam, p, reps = 0.7, 0.05, 2
    dev = qml.device("default.mixed", wires=3)

    @qml.qnode(dev)
    def circuit():
        for _ in range(reps):
            for w in range(3):
                qml.Hadamard(wires=w)
            for w in range(3):
                qml.DepolarizingChannel(p, wires=w)
            for w in range(3):
                qml.RZ(lam * x[w], wires=w)
            for i in range(3):
                for j in range(i + 1, 3):
                    qml.MultiRZ(lam**2 * x[i] * x[j], wires=[i, j])
            for w in range(3):
                qml.DepolarizingChannel(p, wires=w)
        return qml.density_matrix(wires=range(3))

    ours = iqp_density_matrices(x[None], lam, reps, p)[0]
    np.testing.assert_allclose(ours, np.asarray(circuit()), atol=1e-10)


def test_noise_shrinks_kernel_toward_flat_and_shots_are_unbiased():
    X = rng.normal(size=(8, 3))
    clean = density_kernel(*(2 * [iqp_density_matrices(X, 0.6, 2, 0.0)]))
    noisy = density_kernel(*(2 * [iqp_density_matrices(X, 0.6, 2, 0.05)]))
    assert np.all(np.diag(noisy) < 1.0)  # purity drops
    off = ~np.eye(8, dtype=bool)
    assert np.abs(noisy[off] - 1 / 8).mean() < np.abs(clean[off] - 1 / 8).mean()
    est = np.mean(
        [shot_noise_kernel(clean, 2000, np.random.default_rng(i)) for i in range(50)], axis=0
    )
    np.testing.assert_allclose(est, clean, atol=0.01)
    assert np.linalg.eigvalsh(psd_clip(shot_noise_kernel(clean, 10, rng))).min() > -1e-10
    np.testing.assert_allclose(readout_kernel(np.ones((2, 2)), 0.0, 3), 1.0)
