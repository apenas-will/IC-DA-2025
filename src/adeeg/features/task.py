"""task=features: per-epoch features of the pool epochs, at channel and region level.

Output (cache keyed by the preprocessing cache, the feature config and the schema):

  data/features/<dataset>/feat-<key>/
    channel.parquet   one row per pool epoch: subject, group, epoch, pool_rank, onset_s,
                      then `<feature>__<channel>` columns
    region.parquet    same rows, `<feature>__<region>` / `__asym` / connectivity summaries
    features.csv      name, level, family of every feature column
    config.json, COMPLETE

QC copies (small, versioned) go to results/qc/feat-<key>/.
"""

from __future__ import annotations

import shutil
import time
from pathlib import Path
from typing import Any

import mne
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from omegaconf import DictConfig, OmegaConf

from adeeg.config import resolve_path
from adeeg.features.aggregate import channel_level, family_of, region_level
from adeeg.features.aperiodic import aperiodic_params
from adeeg.features.complexity import complexity_features
from adeeg.features.connectivity import aec_c_epochs, summarize
from adeeg.features.covariance import covariances, upper_triangle
from adeeg.features.spectral import alpha_frequency, ratios, relative_powers, welch_psd
from adeeg.io_utils import ensure_dir, read_json, stable_hash, write_json
from adeeg.logging_utils import get_logger
from adeeg.preprocess.epochs import extract
from adeeg.preprocess.task import interim_dir, selected_participants

logger = get_logger(__name__)
META = ["subject", "group", "epoch", "pool_rank", "onset_s"]


def features_dir(cfg: DictConfig, prep_dir: Path) -> Path:
    key = stable_hash(
        {"prep": prep_dir.name, "features": OmegaConf.to_container(cfg.features, resolve=True)}
    )
    return resolve_path(cfg.paths.features) / cfg.dataset.name / f"feat-{key}"


def extract_subject(
    subject: str,
    raw_path: Path,
    onsets: np.ndarray,
    epoch_s: float,
    fc: dict[str, Any],
    channels: list[str],
    regions: dict[str, list[str]],
    pairs: list[list[str]],
) -> dict[str, Any]:
    timings: dict[str, float] = {}
    raw = mne.io.read_raw_fif(raw_path, preload=True, verbose="error")
    sf = raw.info["sfreq"]
    epoch_len = int(round(epoch_s * sf))
    epochs = extract(raw.get_data() * 1e6, onsets, epoch_len)  # µV
    per_channel: dict[str, np.ndarray] = {}
    region_extra: dict[str, np.ndarray] = {}
    families = set(fc["families"])

    t0 = time.perf_counter()
    freqs, psd = welch_psd(epochs, sf, fc["welch"]["seg_s"], fc["welch"]["overlap"])
    if "spectral" in families:
        per_channel |= relative_powers(freqs, psd, fc["bands"], fc["total_band"])
        per_channel |= ratios(freqs, psd, fc["bands"], fc["ratios"])
        per_channel |= alpha_frequency(freqs, psd, *fc["iaf_range"])
    timings["spectral"] = time.perf_counter() - t0

    scale_free = bool(fc.get("scale_free", False))
    if "aperiodic" in families:
        t0 = time.perf_counter()
        per_channel |= aperiodic_params(freqs, psd, **fc["aperiodic"])
        if scale_free:  # the offset is log10 absolute power: device/pipeline dependent
            per_channel.pop("ap_offset")
        timings["aperiodic"] = time.perf_counter() - t0

    if "complexity" in families:
        t0 = time.perf_counter()
        per_channel |= complexity_features(epochs, **fc["complexity"])
        timings["complexity"] = time.perf_counter() - t0

    channel_extra: dict[str, np.ndarray] = {}
    cov: dict[str, np.ndarray] = {}
    if "covariance" in families:
        t0 = time.perf_counter()
        norm = "trace" if scale_free else None
        cov |= upper_triangle(covariances(epochs, norm), "cov_broad", channels)
        timings["covariance"] = time.perf_counter() - t0
    if "connectivity" in families or "covariance" in families:
        t0 = time.perf_counter()
        for band, (lo, hi) in fc["connectivity"]["aec_bands"].items():
            band_raw = raw.copy().filter(lo, hi, verbose="error")  # continuous, before epoching
            band_epochs = extract(band_raw.get_data() * 1e6, onsets, epoch_len)
            if "covariance" in families:
                cov |= upper_triangle(
                    covariances(band_epochs, "trace" if scale_free else None),
                    f"cov_{band}",
                    channels,
                )
            if "connectivity" in families:
                band_raw.apply_hilbert(envelope=False, verbose="error")
                analytic = extract(band_raw.get_data(), onsets, epoch_len)
                ch, reg = summarize(
                    aec_c_epochs(analytic), channels, regions, pairs, f"aecc_{band}"
                )
                channel_extra |= ch
                region_extra |= reg
        timings["connectivity"] = time.perf_counter() - t0

    return {
        "subject": subject,
        "channel": channel_level(per_channel | channel_extra, channels),
        "region": region_level(per_channel, channels, regions, pairs, fc["asymmetry_features"])
        | {
            f"{k}__{r}": v[:, [channels.index(c) for c in regions[r]]].mean(axis=1)
            for k, v in channel_extra.items()
            for r in regions
        }
        | region_extra,
        "cov": cov,
        "timings": timings,
    }


def run(cfg: DictConfig, out_dir: Path) -> Path:
    participants = selected_participants(cfg)
    subjects = participants["subject"].tolist()
    prep_dir = interim_dir(cfg, subjects)
    if not (prep_dir / "COMPLETE").exists():
        raise FileNotFoundError(f"preprocessing cache missing: {prep_dir}; run task=preprocess")
    target = features_dir(cfg, prep_dir)
    complete = target / "COMPLETE"
    if complete.exists() and not cfg.get("force", False):
        logger.info("cache hit: %s (use force=true to recompute)", target)
        report(cfg, target, out_dir)
        return target
    if target.exists():
        shutil.rmtree(target)
    ensure_dir(target)

    epochs_index = pd.read_parquet(prep_dir / "epochs.parquet")
    pool = epochs_index[epochs_index["in_pool"]].sort_values(["subject", "pool_rank"])
    fc = OmegaConf.to_container(cfg.features, resolve=True)
    if fc["epochs"] != "pool":
        raise ValueError("only features.epochs=pool is implemented")
    channels = list(cfg.dataset.channels)
    regions = {k: list(v) for k, v in cfg.dataset.regions.items()}
    pairs = [list(p) for p in cfg.dataset.homologous_pairs]
    sfreq = cfg.preprocess.sfreq

    logger.info(
        "features for %d subjects (%d pool epochs) with %d workers -> %s",
        len(subjects),
        len(pool),
        cfg.compute.n_jobs,
        target,
    )
    t0 = time.perf_counter()
    results = Parallel(n_jobs=cfg.compute.n_jobs)(
        delayed(extract_subject)(
            s,
            prep_dir / "raw" / f"{s}_raw.fif",
            pool.loc[pool["subject"] == s, "onset_sample"].to_numpy(),
            cfg.preprocess.epoch_s,
            fc,
            channels,
            regions,
            pairs,
        )
        for s in subjects
    )
    wall = time.perf_counter() - t0

    levels = ["channel", "region"] + (["cov"] if "covariance" in fc["families"] else [])
    for level in levels:
        frames = []
        for r in results:
            meta = pool[pool["subject"] == r["subject"]][META[:-1]].reset_index(drop=True)
            meta["onset_s"] = pool.loc[pool["subject"] == r["subject"], "onset_s"].to_numpy()
            frames.append(pd.concat([meta, pd.DataFrame(r[level])], axis=1))
        table = pd.concat(frames, ignore_index=True)
        table.to_parquet(target / f"{level}.parquet", index=False)
    names = []
    for level in levels:
        cols = pd.read_parquet(target / f"{level}.parquet").columns.difference(META)
        names += [{"feature": c, "level": level, "family": family_of(c)} for c in sorted(cols)]
    pd.DataFrame(names).to_csv(target / "features.csv", index=False)
    timing = pd.DataFrame([r["timings"] for r in results]).sum().to_dict()
    write_json(
        {
            "key": target.name,
            "prep": prep_dir.name,
            "subjects": subjects,
            "sfreq": sfreq,
            "features": fc,
            "cpu_seconds_by_family": timing,
            "wall_seconds": wall,
        },
        target / "config.json",
    )
    complete.touch()
    report(cfg, target, out_dir)
    return target


def report(cfg: DictConfig, target: Path, out_dir: Path) -> None:
    meta = read_json(target / "config.json")
    feats = pd.read_csv(target / "features.csv")
    qc_dir = ensure_dir(resolve_path(cfg.paths.results) / "qc" / target.name)
    rows = []
    for level in ("channel", "region"):
        table = pd.read_parquet(target / f"{level}.parquet")
        cols = [c for c in table.columns if c not in META]
        nan = table[cols].isna().mean().mul(100)
        rows.append(pd.DataFrame({"level": level, "feature": cols, "pct_nan": nan.round(3).values}))
        logger.info(
            "%s level: %d rows x %d features; features with NaN: %d (max %.2f%%)",
            level,
            len(table),
            len(cols),
            int((nan > 0).sum()),
            nan.max(),
        )
    nan_report = pd.concat(rows, ignore_index=True)
    region = pd.read_parquet(target / "region.parquet")
    key = [
        "relpow_theta__parietal",
        "relpow_alpha2__occipital",
        "iaf_peak__occipital",
        "ap_exponent__parietal",
        "sampen__temporal",
        "aecc_alpha__posterior",
    ]
    key = [k for k in key if k in region.columns]
    by_subject = region.groupby(["subject", "group"])[key].mean().reset_index()
    sanity = by_subject.groupby("group")[key].median().round(4)
    logger.info("subject-mean feature medians by group (sanity):\n%s", sanity.to_string())
    logger.info(
        "CPU seconds by family: %s; wall %.0f s",
        {k: round(v) for k, v in meta["cpu_seconds_by_family"].items()},
        meta["wall_seconds"],
    )
    for dest in (out_dir, qc_dir):
        nan_report.to_csv(dest / "nan_report.csv", index=False)
        feats.to_csv(dest / "features.csv", index=False)
        sanity.to_csv(dest / "sanity_group_medians.csv")
    write_json(
        {
            "features_dir": str(target),
            "n_features": feats.groupby("level").size().to_dict(),
            "cpu_seconds_by_family": meta["cpu_seconds_by_family"],
            "wall_seconds": meta["wall_seconds"],
        },
        qc_dir / "qc_meta.json",
    )
