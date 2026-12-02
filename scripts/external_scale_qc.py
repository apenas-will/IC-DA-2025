"""Amplitude-scale QC of the external recordings against ds004504 (no model, no features).

For every recording: the 19 harmonized channels, common average reference and the common
40-Hz low-pass (exactly the preprocessing path), then the median over channels of the
signal SD (µV), the recording length, and the file layout (single .set or .set+.fdt,
filename tag). Scale-dependent features (aperiodic offset; covariance matrices) are only
comparable across datasets if this scale is; the table shows whether it varies with the
acquisition/processing layout.

    python scripts/external_scale_qc.py                    # writes results/qc/external_scale/
"""

from __future__ import annotations

import re
import sys

import numpy as np
import pandas as pd
from joblib import Parallel, delayed

from adeeg.config import compose_config, resolve_path
from adeeg.data.bids import load_participants, recording_path
from adeeg.io_utils import ensure_dir
from adeeg.preprocess.load import load_recording


def one(dataset_cfg, pp, subject: str) -> dict:
    path = recording_path(dataset_cfg, subject)
    raw = load_recording(
        path,
        list(dataset_cfg.channels),
        pp.sfreq,
        pp.reference,
        pp.boundary_pad_s,
        lowpass=dict(pp.lowpass),
        source_montage=dataset_cfg.get("source_montage"),
    )
    x = raw.get_data() * 1e6
    tag = re.sub(r"^(s\d+_)?sub-\w+?_|_eeg\.set$", "", path.name)
    return {
        "dataset": dataset_cfg.name,
        "subject": subject,
        "file_tag": tag,
        "fdt": path.with_suffix(".fdt").exists(),
        "site": path.parts[-4] if dataset_cfg.name == "brainlat" else "GR",
        "duration_min": round(raw.times[-1] / 60, 2),
        "median_sd_uv": float(np.median(x.std(axis=1))),
    }


def main(n_jobs: int = 6) -> None:
    rows = []
    for name in ("ds004504", "brainlat"):
        cfg = compose_config(f"dataset={name}")
        participants = load_participants(cfg.dataset)
        out = Parallel(n_jobs=n_jobs)(
            delayed(one)(cfg.dataset, cfg.preprocess, s) for s in participants["subject"]
        )
        table = pd.DataFrame(out).merge(participants[["subject", "group"]], on="subject")
        rows.append(table)
    table = pd.concat(rows, ignore_index=True)
    dest = ensure_dir(resolve_path("results/qc/external_scale"))
    table.to_csv(dest / "recording_scale.csv", index=False)
    summary = (
        table.groupby(["dataset", "file_tag", "fdt", "site", "group"])
        .agg(
            n=("subject", "size"),
            sd_median=("median_sd_uv", "median"),
            sd_q1=("median_sd_uv", lambda v: v.quantile(0.25)),
            sd_q3=("median_sd_uv", lambda v: v.quantile(0.75)),
            minutes=("duration_min", "median"),
        )
        .round(2)
        .reset_index()
    )
    summary.to_csv(dest / "recording_scale_summary.csv", index=False)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 6)
