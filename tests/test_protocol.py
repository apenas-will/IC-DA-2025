import numpy as np
import pandas as pd
import pennylane as qml
import pytest
import torch

from adeeg.models.neural import (
    VQC,
    TorchBinaryClassifier,
    matched_hidden_units,
    vqc_parameter_count,
)
from adeeg.models.registry import MODELS, build, scores
from adeeg.models.surrogate import FourierSurrogate
from adeeg.protocol.inputs import input_chain
from adeeg.protocol.splits import load_splits, make_splits, save_splits
from adeeg.protocol.subsample import epochs_per_class, training_rows
from adeeg.protocol.tasks import get_task

rng = np.random.default_rng(0)


def test_task_labels():
    task = get_task("AD_FTD")
    assert task.labels(pd.Series(["AD", "FTD", "AD"])).tolist() == [1, 0, 1]
    with pytest.raises(ValueError):
        task.labels(pd.Series(["CN"]))


def test_splits_are_subject_disjoint_stratified_and_hashed(tmp_path):
    subjects = [f"s{i:02d}" for i in range(30)]
    labels = np.array([0] * 12 + [1] * 18)
    splits = make_splits(subjects, labels, n_splits=5, n_repeats=3, base_seed=1, task="T")
    for f in splits["folds"]:
        assert not set(f["train"]) & set(f["test"])
        assert sorted(f["train"] + f["test"]) == subjects
    for rep in range(3):
        tested = [s for f in splits["folds"] if f["rep"] == rep for s in f["test"]]
        assert sorted(tested) == subjects  # every subject tested once per repetition
    save_splits(splits, tmp_path / "s.json")
    assert load_splits(tmp_path / "s.json")["hash"] == splits["hash"]
    again = make_splits(subjects, labels, n_splits=5, n_repeats=3, base_seed=1, task="T")
    assert again["hash"] == splits["hash"]


def test_training_rows_balance_classes_and_do_not_depend_on_task_or_fold():
    pool = pd.DataFrame(
        {
            "subject": np.repeat([f"s{i}" for i in range(6)], 10),
            "pool_rank": np.tile(np.arange(10), 6),
        }
    )
    labels = {"s0": 0, "s1": 0, "s2": 1, "s3": 1, "s4": 1, "s5": 1}
    assert epochs_per_class(labels, 4) == {1: 4, 0: 8}
    rows = training_rows(pool, labels, k=4, rep=0, base_seed=3)
    counts = pool.iloc[rows]["subject"].value_counts().to_dict()
    assert counts == {"s0": 8, "s1": 8, "s2": 4, "s3": 4, "s4": 4, "s5": 4}
    # same subject, same repetition -> same epochs, whatever other subjects are in the fold
    sub = training_rows(pool, {"s2": 1, "s3": 0}, k=4, rep=0, base_seed=3)
    np.testing.assert_array_equal(
        np.intersect1d(rows, sub[pool.iloc[sub]["subject"] == "s2"]),
        sub[pool.iloc[sub]["subject"] == "s2"],
    )
    assert not np.array_equal(rows, training_rows(pool, labels, k=4, rep=1, base_seed=3))


def test_input_chain_fits_on_training_data_only():
    columns = ["relpow_a", "ratio_b", "x", "y", "z"]
    X_train = np.abs(rng.normal(size=(100, 5))) + 0.1
    X_test = X_train + 100.0  # shifted test set: a chain fitted on it would re-center it
    chain = input_chain(columns, ("relpow_", "ratio_"), n_components=3, clip=3.0, seed=0)
    Z = chain.fit_transform(X_train)
    assert Z.shape == (100, 3)
    np.testing.assert_allclose(Z.mean(axis=0), 0.0, atol=0.2)
    assert np.abs(chain.transform(X_test)).max() == pytest.approx(3.0)  # clipped, not re-centered


def test_vqc_matches_pennylane_circuit():
    q, layers = 3, 2
    torch.manual_seed(0)
    model = VQC(q, layers, entangle=True)
    x = torch.tensor([[0.3, -1.2, 0.8]])
    ours = model.expectations(x).detach().numpy()[0]
    w, th = model.w_in.detach().numpy(), model.theta.detach().numpy()
    dev = qml.device("default.qubit", wires=q)

    @qml.qnode(dev)
    def circuit():
        for layer in range(layers):
            for k in range(q):
                qml.RY(w[layer, k] * x[0, k].item(), wires=k)
                qml.RY(th[layer, k, 0], wires=k)
                qml.RZ(th[layer, k, 1], wires=k)
            for k in range(q):
                qml.CNOT(wires=[k, (k + 1) % q])
        return [qml.expval(qml.PauliZ(k)) for k in range(q)]

    np.testing.assert_allclose(ours, np.asarray(circuit()), atol=1e-5)


def test_parameter_matching_and_neural_training_learns():
    assert vqc_parameter_count(8, 3) == 74
    h = matched_hidden_units(8, 3)
    mlp_params = 8 * h + h + h + 1
    assert abs(mlp_params - 74) <= 10
    X = np.vstack([rng.normal(-1, 0.5, (40, 4)), rng.normal(1, 0.5, (40, 4))])
    y = np.r_[np.zeros(40), np.ones(40)].astype(int)
    for name in ("vqc", "vqc_noent", "mlp_matched"):
        model = TorchBinaryClassifier(model=name, n_layers=2, lr=0.05, epochs=150, seed=0).fit(X, y)
        assert (model.predict(X) == y).mean() > 0.85, name
    sur = FourierSurrogate(n_layers=2, n_features=100, scale=0.5, C=1.0).fit(X, y)
    assert (sur.predict(X) == y).mean() > 0.85


@pytest.mark.parametrize("name", sorted(MODELS))
def test_every_model_builds_fits_and_scores(name):
    X = np.vstack([rng.normal(-1, 0.6, (60, 4)), rng.normal(1, 0.6, (60, 4))])
    y = np.r_[np.zeros(60), np.ones(60)].astype(int)
    params = MODELS[name]["grid"][0]
    if name in {"mlp", "mlp_matched", "vqc", "vqc_noent"}:
        params = params | {"epochs": 30}
    if name == "riemann_ts":
        X, y = _covariance_toy()
        params = params | {"n_channels": 4}
    model = build(name, params, seed=0).fit(X, y)
    s = scores(model, X)
    assert s.shape == (len(X),) and np.isfinite(s).all()


def _covariance_toy():
    from adeeg.features.covariance import covariances, upper_triangle

    signals = rng.normal(size=(80, 4, 300))
    signals[40:, 0] *= 3.0  # class 1: more variance on channel 0
    y = np.r_[np.zeros(40), np.ones(40)].astype(int)
    tri = upper_triangle(covariances(signals), "cov_broad", ["a", "b", "c", "d"])
    return np.column_stack(list(tri.values())), y


def test_riemann_tangent_space_learns_and_triangles_round_trip():
    from adeeg.features.covariance import covariances, from_upper_triangle, upper_triangle
    from adeeg.models.riemann import TangentSpaceLR

    C = covariances(rng.normal(size=(3, 4, 200)))
    tri = np.column_stack(list(upper_triangle(C, "cov", ["a", "b", "c", "d"]).values()))
    np.testing.assert_allclose(from_upper_triangle(tri, 4), C)
    X, y = _covariance_toy()
    model = TangentSpaceLR(n_channels=4, C=1.0).fit(X, y)
    assert (model.predict(X) == y).mean() > 0.9
