"""BrainLat participants table built from the per-group CSVs (offline, synthetic files)."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import scipy.io as sio

from adeeg.data.synapse import _md5, brainlat_participants


def _group(
    root: Path, code: str, rows: list[tuple], with_eeg: list[str], no_data: tuple = ()
) -> None:
    name = code.split("_", 1)[1]
    folder = root / code
    folder.mkdir(parents=True)
    demo = pd.DataFrame(rows, columns=["path", "id EEG", "diagnosis", "sex", "Age"])
    demo["years_education"] = 12
    demo.to_csv(folder / f"Demographics_{name}_EEG_data.csv", index=False)
    cog = demo[["path", "id EEG", "diagnosis"]].assign(moca_total=range(20, 20 + len(demo)))
    cog.to_csv(folder / f"Cognition_{name}_EEG_data.csv", index=False)
    for sub in with_eeg:
        eeg = folder / "AR" / sub / "eeg"
        eeg.mkdir(parents=True)
        # A header-only .set (data in a missing .fdt) mimics BrainLat's 14 empty HC files.
        data = f"s6_{sub}_rs_eeg.fdt" if sub in no_data else np.zeros((2, 4))
        sio.savemat(eeg / f"s6_{sub}_rs_eeg.set", {"data": data})


def test_brainlat_participants(tmp_path):
    _group(
        tmp_path,
        "1_AD",
        [
            ("1-AD/AR", "sub-30001", "AD", 1, 81),
            ("1-AD/CL", "sub-30002", "AD", 0, 70),
            ("PSL00084", "sub-30001", "AD", 0, 99),  # duplicated id: the AR row must win
        ],
        ["sub-30001"],  # sub-30002 has no EEG file -> dropped
    )
    _group(
        tmp_path,
        "5_HC",
        [("HC/AR", "sub-10002", "CN", 0, 69), ("HC/AR", "sub-10003", "CN", 1, 70)],
        ["sub-10002", "sub-10003"],
        no_data=("sub-10003",),
    )
    unavailable: list[str] = []
    table = brainlat_participants(tmp_path, {"1_AD": "AD", "5_HC": "CN"}, unavailable)
    assert unavailable == ["sub-10003"]
    assert table["participant_id"].tolist() == ["sub-10002", "sub-30001"]
    assert table["Group"].tolist() == ["5_HC", "1_AD"]
    assert table["Gender"].tolist() == ["F", "M"]
    assert table["site"].tolist() == ["AR", "AR"]
    assert table["Age"].tolist() == [69, 81]
    assert table["moca_total"].tolist() == [20, 20]


def test_md5(tmp_path):
    p = tmp_path / "f.bin"
    p.write_bytes(b"abc")
    assert _md5(p) == "900150983cd24fb0d6963f7d28e17f72"
