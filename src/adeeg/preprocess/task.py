"""task=preprocess: derivatives -> cleaned continuous recordings + epoch index + QC.

Output (cache keyed by dataset, preprocessing config and subject set):

  data/interim/<dataset>/prep-<key>/
    raw/<subject>_raw.fif    cleaned continuous recording (19 ch, avg ref, resampled,
                             BAD_boundary annotations); features that need band
                             filtering of the continuous signal (AEC-c) start here
    epochs.parquet           one row per candidate epoch: onset, rejection reason,
                             validity, pool membership and rank
    qc_subjects.csv          per-subject QC
    qc_psd.npz               per-subject mean log10 PSD of valid epochs (QC only)
    config.json, COMPLETE

QC copies (small, versioned) go to results/qc/prep-<key>/.
"""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from omegaconf import DictConfig, OmegaConf
from scipy.signal import welch

from adeeg.config import resolve_path
from adeeg.data.bids import load_participants, recording_path, select_subjects
from adeeg.io_utils import ensure_dir, read_json, stable_hash, write_json
from adeeg.logging_utils import get_logger
from adeeg.preprocess.epochs import bad_intervals, candidate_onsets, extract, pool_indices, reject
from adeeg.preprocess.load import load_recording
from adeeg.preprocess.qc import group_summary, plot_group_psd

logger = get_logger(__name__)


def selected_participants(cfg: DictConfig) -> pd.DataFrame:
    max_per_group = OmegaConf.select(cfg, "experiment.max_subjects_per_group", default=None)
    return select_subjects(load_participants(cfg.dataset), max_per_group)


def interim_dir(cfg: DictConfig, subjects: list[str]) -> Path:
    """Cache directory of this preprocessing configuration and subject set."""
    key = stable_hash(
        {
            "dataset": cfg.dataset.name,
            "version": str(cfg.dataset.version),
            "channels": list(cfg.dataset.channels),
            "source_montage": cfg.dataset.get("source_montage"),
            "preprocess": OmegaConf.to_container(cfg.preprocess, resolve=True),
            "subjects": subjects,
        }
    )
    return resolve_path(cfg.paths.interim) / cfg.dataset.name / f"prep-{key}"


def process_subject(
    subject: str,
    path: Path,
    channels: list[str],
    pp: dict[str, Any],
    raw_dir: Path,
    source_montage: str | None = None,
) -> dict[str, Any]:
    raw = load_recording(
        path,
        channels,
        pp["sfreq"],
        pp["reference"],
        pp["boundary_pad_s"],
        lowpass=pp.get("lowpass"),
        source_montage=source_montage,
    )
    raw.save(raw_dir / f"{subject}_raw.fif", overwrite=True, verbose="error")
    sf = raw.info["sfreq"]
    epoch_len = int(round(pp["epoch_s"] * sf))
    bad = bad_intervals(raw)
    onsets = candidate_onsets(raw.n_times, epoch_len, bad)
    data_uv = raw.get_data() * 1e6
    epochs = extract(data_uv, onsets, epoch_len)
    rej = pp["rejection"]
    reasons = reject(epochs, rej["k_mad"], rej["abs_ptp_max_uv"], rej["flat_ptp_min_uv"])
    valid = reasons == ""
    seg = int(round(pp["psd"]["seg_s"] * sf))
    freqs, psd = welch(epochs[valid], fs=sf, window="hann", nperseg=seg, noverlap=seg // 2, axis=-1)
    band = (freqs >= pp["psd"]["fmin"]) & (freqs <= pp["psd"]["fmax"])
    covered = np.zeros(raw.n_times, dtype=bool)  # union: padded intervals can overlap
    for a, b in bad:
        covered[max(a, 0) : min(b, raw.n_times)] = True
    bad_samples = int(covered.sum())
    return {
        "subject": subject,
        "sfreq": sf,
        "onsets": onsets,
        "reasons": reasons,
        "duration_min": raw.times[-1] / 60,
        "n_boundary": int(sum(d == "BAD_boundary" for d in raw.annotations.description)),
        "bad_s": bad_samples / sf,
        "freqs": freqs[band],
        "log_psd": np.log10(psd[..., band].mean(axis=0)),  # (channels, freqs)
    }


def build_tables(
    results: list[dict[str, Any]], participants: pd.DataFrame, pool_cfg: DictConfig
) -> tuple[pd.DataFrame, pd.DataFrame, int]:
    n_valid = {r["subject"]: int((r["reasons"] == "").sum()) for r in results}
    if pool_cfg.policy == "global_min":
        pool_size = int(min(pool_cfg.target, min(n_valid.values())))
    elif pool_cfg.policy == "fixed":
        pool_size = int(pool_cfg.target)
    else:
        raise ValueError(f"unknown pool policy {pool_cfg.policy!r}")

    info = participants.set_index("subject")
    epoch_rows, qc_rows = [], []
    for r in results:
        valid_idx = np.flatnonzero(r["reasons"] == "")
        chosen = valid_idx[pool_indices(len(valid_idx), pool_size)]
        rank = np.full(len(r["onsets"]), -1)
        rank[chosen] = np.arange(len(chosen))
        epoch_rows.append(
            pd.DataFrame(
                {
                    "subject": r["subject"],
                    "group": info.loc[r["subject"], "group"],
                    "epoch": np.arange(len(r["onsets"])),
                    "onset_sample": r["onsets"],
                    "onset_s": r["onsets"] / r["sfreq"],
                    "reject_reason": r["reasons"].astype(str),
                    "valid": r["reasons"] == "",
                    "in_pool": rank >= 0,
                    "pool_rank": rank,
                }
            )
        )
        reasons = pd.Series(r["reasons"])
        qc_rows.append(
            {
                "subject": r["subject"],
                "group": info.loc[r["subject"], "group"],
                "age": info.loc[r["subject"], "age"],
                "sex": info.loc[r["subject"], "sex"],
                "duration_min": round(r["duration_min"], 2),
                "n_boundary": r["n_boundary"],
                "bad_s": round(r["bad_s"], 1),
                "n_candidates": len(r["onsets"]),
                "n_rej_relative": int((reasons == "ptp_relative").sum()),
                "n_rej_absolute": int((reasons == "ptp_absolute").sum()),
                "n_rej_flat": int((reasons == "flat").sum()),
                "n_valid": n_valid[r["subject"]],
                "pct_rejected": round(
                    100 * (1 - n_valid[r["subject"]] / max(len(r["onsets"]), 1)), 2
                ),
                "n_pool": len(chosen),
            }
        )
    return pd.concat(epoch_rows, ignore_index=True), pd.DataFrame(qc_rows), pool_size


def run(cfg: DictConfig, out_dir: Path) -> Path:
    participants = selected_participants(cfg)
    subjects = participants["subject"].tolist()
    target = interim_dir(cfg, subjects)
    complete = target / "COMPLETE"
    if complete.exists() and not cfg.get("force", False):
        logger.info("cache hit: %s (use force=true to recompute)", target)
    else:
        if target.exists():
            shutil.rmtree(target)
        raw_dir = ensure_dir(target / "raw")
        pp = OmegaConf.to_container(cfg.preprocess, resolve=True)
        channels = list(cfg.dataset.channels)
        source_montage = cfg.dataset.get("source_montage")
        logger.info(
            "preprocessing %d subjects with %d workers -> %s",
            len(subjects),
            cfg.compute.n_jobs,
            target,
        )
        results = Parallel(n_jobs=cfg.compute.n_jobs)(
            delayed(process_subject)(
                s, recording_path(cfg.dataset, s), channels, pp, raw_dir, source_montage
            )
            for s in subjects
        )
        epochs, qc, pool_size = build_tables(results, participants, cfg.preprocess.pool)
        epochs.to_parquet(target / "epochs.parquet", index=False)
        qc.to_csv(target / "qc_subjects.csv", index=False)
        np.savez_compressed(
            target / "qc_psd.npz",
            subjects=np.array(subjects, dtype=str),
            groups=participants["group"].to_numpy(dtype=str),
            freqs=results[0]["freqs"],
            log_psd=np.stack([r["log_psd"] for r in results]),
            channels=np.array(channels, dtype=str),
        )
        write_json(
            {
                "key": target.name,
                "subjects": subjects,
                "pool_size": pool_size,
                "preprocess": pp,
                "dataset": {"name": cfg.dataset.name, "version": str(cfg.dataset.version)},
            },
            target / "config.json",
        )
        complete.touch()

    report(cfg, target, out_dir)
    return target


def report(cfg: DictConfig, target: Path, out_dir: Path) -> None:
    qc = pd.read_csv(target / "qc_subjects.csv")
    meta = read_json(target / "config.json")
    summary = group_summary(qc)
    p = summary.attrs.get("kruskal_pct_rejected_p")
    logger.info(
        "pool size M = %d epochs/subject (policy %s, target %d)",
        meta["pool_size"],
        cfg.preprocess.pool.policy,
        cfg.preprocess.pool.target,
    )
    logger.info("per-group QC:\n%s", summary.to_string())
    if p is not None:
        logger.info("Kruskal-Wallis on %% rejected across groups: p = %.3f", p)
    fewest = qc.nsmallest(5, "n_valid")[["subject", "group", "duration_min", "n_valid"]]
    logger.info("fewest valid epochs:\n%s", fewest.to_string(index=False))

    qc_dir = ensure_dir(resolve_path(cfg.paths.results) / "qc" / target.name)
    for dest in (out_dir, qc_dir):
        shutil.copy(target / "qc_subjects.csv", dest / "qc_subjects.csv")
        summary.to_csv(dest / "qc_group_summary.csv")
    write_json(
        {"pool_size": meta["pool_size"], "kruskal_pct_rejected_p": p, "interim_dir": str(target)},
        qc_dir / "qc_meta.json",
    )
    npz = np.load(target / "qc_psd.npz", allow_pickle=False)
    plot_group_psd(
        npz["freqs"],
        npz["log_psd"],
        npz["groups"],
        list(npz["channels"]),
        {k: list(v) for k, v in cfg.dataset.regions.items()},
        qc_dir / "group_psd",
    )
