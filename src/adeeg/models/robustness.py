"""task=robustness: the primary quantum-kernel configuration under shots and noise (stage 6).

For each (task, rep, fold) of a finished benchmark run, the hyperparameters that the inner CV
chose for the primary pipeline (read from its shard JSON) are kept fixed; the fold's training
subsample and input chain are rebuilt exactly; the kernel is then evaluated
  - exactly (reference; must reproduce the run's own AUC),
  - with s shots (binomial estimator, train Gram PSD-clipped),
  - with local depolarizing noise p (density matrices) and readout error e.
The SVM is refitted on each training Gram; subject-level AUC per setting is reported, with
the difference from the exact kernel.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from omegaconf import DictConfig
from sklearn.metrics import roc_auc_score
from sklearn.svm import SVC

from adeeg.config import resolve_path
from adeeg.data.bids import load_participants
from adeeg.evaluation.runner import Pipeline, shard_paths
from adeeg.evaluation.task import load_level, task_labels
from adeeg.features.task import features_dir
from adeeg.io_utils import ensure_dir
from adeeg.logging_utils import get_logger
from adeeg.models.kernels import KernelSVC
from adeeg.models.quantum.noise import (
    density_kernel,
    iqp_density_matrices,
    psd_clip,
    readout_kernel,
    shot_noise_kernel,
)
from adeeg.models.quantum.statevector import fidelity_kernel, iqp_states
from adeeg.preprocess.task import interim_dir
from adeeg.protocol.inputs import input_chain
from adeeg.protocol.subsample import training_rows
from adeeg.seeding import derive_seed, rng_for

logger = get_logger(__name__)


def _subject_auc(subjects: np.ndarray, labels: np.ndarray, scores: np.ndarray) -> float:
    frame = pd.DataFrame({"s": subjects, "y": labels, "f": scores}).groupby("s").mean()
    return float(roc_auc_score(frame["y"], frame["f"]))


def evaluate_fold(info: dict, data, labels: dict[str, int], settings: dict, rc: dict) -> list:
    from threadpoolctl import threadpool_limits

    pipe = Pipeline(**info["pipeline"])
    split_train = info["train_subjects"]
    test_subjects = info["test_subjects"]
    with threadpool_limits(1):
        pool = pd.DataFrame({"subject": data.subjects, "pool_rank": data.pool_rank})
        rows_tr = training_rows(
            pool, {s: labels[s] for s in split_train}, settings["k"], info["rep"], settings["seed"]
        )
        rows_te = np.flatnonzero(np.isin(data.subjects, test_subjects))
        y_epoch = np.array([labels.get(s, -1) for s in data.subjects])
        unit_seed = derive_seed(
            settings["seed"], "unit", info["task"], info["pipeline_id"], info["rep"], info["fold"]
        )
        chain = input_chain(
            data.columns, tuple(settings["log_prefixes"]), pipe.d, settings["clip"], unit_seed
        )
        X_tr = chain.fit_transform(data.X[rows_tr])
        X_te = chain.transform(data.X[rows_te])
        params = info["best_params"]
        ref = KernelSVC(kernel="iqp", seed=unit_seed, **params).fit(X_tr, y_epoch[rows_tr])
        lam = ref.param_
        psi_tr, psi_te = iqp_states(X_tr, lam, 2), iqp_states(X_te, lam, 2)
        K_tr, K_te = fidelity_kernel(psi_tr, psi_tr), fidelity_kernel(psi_te, psi_tr)

        def score(Ktr, Kte) -> float:
            svc = SVC(kernel="precomputed", C=params["C"]).fit(Ktr, y_epoch[rows_tr])
            return _subject_auc(
                data.subjects[rows_te], y_epoch[rows_te], svc.decision_function(Kte)
            )

        out = []
        exact = score(K_tr, K_te)
        base = {"task": info["task"], "rep": info["rep"], "fold": info["fold"], "lam": lam}
        out.append(base | {"setting": "exact", "auc": exact, "delta": 0.0})
        for shots in rc["shots"]:
            rng = rng_for(settings["seed"], "shots", info["task"], info["rep"], info["fold"], shots)
            Ktr = psd_clip(shot_noise_kernel(K_tr, shots, rng))
            Kte = shot_noise_kernel(K_te, shots, rng, symmetric=False)
            auc = score(Ktr, Kte)
            out.append(base | {"setting": f"shots={shots}", "auc": auc, "delta": auc - exact})
        if info["rep"] < rc["noise_reps"]:
            q = X_tr.shape[1]
            for p in rc["depolarizing"]:
                rho_tr = iqp_density_matrices(X_tr, lam, 2, p)
                rho_te = iqp_density_matrices(X_te, lam, 2, p)
                Ktr = readout_kernel(density_kernel(rho_tr, rho_tr), rc["readout_error"], q)
                Kte = readout_kernel(density_kernel(rho_te, rho_tr), rc["readout_error"], q)
                del rho_tr, rho_te
                auc = score(Ktr, Kte)
                out.append(
                    base
                    | {
                        "setting": f"depol={p},readout={rc['readout_error']}",
                        "auc": auc,
                        "delta": auc - exact,
                    }
                )
    return out


def run(cfg: DictConfig, out_dir: Path) -> pd.DataFrame:
    rc = cfg.robustness
    run_dir = resolve_path(cfg.paths.results) / "benchmark" / rc.source_run
    manifest = json.loads((run_dir / "manifest.json").read_text())
    spec = rc.pipeline
    pipe = Pipeline(spec.model, spec.regime, spec.level, spec.get("d"))
    if pipe.id not in manifest["pipelines"]:
        raise KeyError(f"{pipe.id} not in {rc.source_run}")
    participants = load_participants(cfg.dataset)
    data = load_level(
        features_dir(cfg, interim_dir(cfg, participants["subject"].tolist())), pipe.level
    )
    settings = manifest["settings"]
    units = []
    for task in cfg.protocol.tasks:
        labels = task_labels(cfg, participants, task)
        splits_path = sorted((resolve_path(cfg.paths.results) / "splits").glob(f"{task}*.json"))
        splits = {
            (f["rep"], f["fold"]): f
            for p in splits_path
            for f in json.loads(p.read_text())["folds"]
        }
        for (rep, fold), split in sorted(splits.items()):
            _, json_path = shard_paths(run_dir / "shards", task, pipe, rep, fold)
            if not json_path.exists() or rep >= rc.max_reps:
                continue
            info = json.loads(json_path.read_text()) | {
                "train_subjects": split["train"],
                "test_subjects": split["test"],
            }
            units.append((info, labels))
    logger.info("robustness: %d folds of %s from %s", len(units), pipe.id, rc.source_run)
    rows = Parallel(n_jobs=rc.n_jobs)(
        delayed(evaluate_fold)(info, data, labels, settings, dict(rc)) for info, labels in units
    )
    table = pd.DataFrame([r for fold_rows in rows for r in fold_rows])
    dest = ensure_dir(resolve_path(cfg.paths.results) / "robustness" / rc.source_run)
    table.to_csv(dest / "robustness.csv", index=False)
    summary = (
        table.groupby(["task", "setting"])
        .agg(auc=("auc", "mean"), delta=("delta", "mean"), n=("auc", "size"))
        .reset_index()
    )
    summary.to_csv(dest / "robustness_summary.csv", index=False)
    summary.to_csv(out_dir / "robustness_summary.csv", index=False)
    logger.info("robustness summary:\n%s", summary.round(3).to_string(index=False))
    return summary
