"""Download a Synapse folder tree (BrainLat) and pin it with a version manifest.

Synapse has no dataset snapshots like OpenNeuro tags, so the pin is per file: the first
download writes `<root>/SYNAPSE_VERSIONS.tsv` (relative path, Synapse id, entity version,
md5 of the file handle). A later run downloads those exact versions and refuses files whose
md5 differs; the sha256 manifest (`MANIFEST.sha256`, adeeg.data.download) is then written and
verified exactly as for OpenNeuro data. The client reads SYNAPSE_AUTH_TOKEN (repo .env).
"""

from __future__ import annotations

import hashlib
import os
from pathlib import Path

import pandas as pd

from adeeg.logging_utils import get_logger

logger = get_logger(__name__)

VERSIONS_NAME = "SYNAPSE_VERSIONS.tsv"


def _md5(path: Path) -> str:
    h = hashlib.md5()  # noqa: S324 - Synapse file handles carry md5
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def login():
    import synapseclient

    token = os.environ.get("SYNAPSE_AUTH_TOKEN")
    if not token:
        raise RuntimeError("SYNAPSE_AUTH_TOKEN is not set (put it in the repo's .env)")
    syn = synapseclient.Synapse(silent=True, skip_checks=True)
    syn.login(authToken=token, silent=True)
    return syn


def list_files(syn, folder_id: str, include: list[str], prefix: str = "") -> list[dict]:
    """Files under `folder_id` whose top-level child name is in `include` (all if empty)."""
    out = []
    for child in syn.getChildren(folder_id, includeTypes=["folder", "file"]):
        if not prefix and include and child["name"] not in include:
            continue
        rel = f"{prefix}{child['name']}"
        if child["type"].endswith("Folder"):
            out += list_files(syn, child["id"], include, prefix=f"{rel}/")
        else:
            out.append({"path": rel, "synapse_id": child["id"], "version": child["versionNumber"]})
    return out


def download_folder(
    folder_id: str, include: list[str], target: Path, pinned: Path | None = None
) -> pd.DataFrame:
    """Mirror the folder tree under `target`; returns the version table that was used."""
    syn = login()
    target.mkdir(parents=True, exist_ok=True)
    if pinned is not None and pinned.exists():
        files = pd.read_csv(pinned, sep="\t").to_dict("records")
        logger.info("downloading %d pinned file versions from %s", len(files), pinned.name)
    else:
        files = list_files(syn, folder_id, include)
        logger.info("listed %d files under %s (include=%s)", len(files), folder_id, include)
    rows = []
    for i, f in enumerate(files):
        dest = target / f["path"]
        entity = syn.get(f["synapse_id"], version=int(f["version"]), downloadFile=False)
        md5 = entity._file_handle["contentMd5"]
        if f.get("md5") and f["md5"] != md5:
            raise RuntimeError(f"{f['path']}: Synapse md5 changed for the pinned version")
        if not (dest.exists() and _md5(dest) == md5):
            dest.parent.mkdir(parents=True, exist_ok=True)
            syn.get(
                f["synapse_id"],
                version=int(f["version"]),
                downloadLocation=str(dest.parent),
                ifcollision="overwrite.local",
            )
            if _md5(dest) != md5:
                raise RuntimeError(f"{f['path']}: md5 mismatch after download")
        rows.append({**f, "md5": md5})
        if (i + 1) % 25 == 0:
            logger.info("  %d/%d files", i + 1, len(files))
    table = pd.DataFrame(rows, columns=["path", "synapse_id", "version", "md5"])
    table.to_csv(target / VERSIONS_NAME, sep="\t", index=False)
    return table


# Site of a CSV row from its `path` ("1_AD/AR") or local id ("PIB00061"): BrainLat's own
# records map PIB ids to the AR folders and PSL ids to the CL folders.
_SITE_MARKERS = {"AR": ("/AR", "PIB"), "CL": ("/CL", "PSL")}


def _row_site(row: pd.Series) -> str | None:
    text = " ".join(str(row.get(c, "")) for c in ("path", "id"))
    for site, markers in _SITE_MARKERS.items():
        if any(m in text for m in markers):
            return site
    return None


def _pick(table: pd.DataFrame, id_col: str, subject: str, site: str) -> pd.Series | None:
    """The single row of `subject`; with duplicates, the one whose path/id names `site`."""
    rows = table[table[id_col] == subject]
    if len(rows) > 1:
        rows = rows[rows.apply(_row_site, axis=1) == site]
    return rows.iloc[0] if len(rows) == 1 else None


def eeglab_data_available(path: Path) -> bool:
    """True if the EEGLAB file carries its data or its referenced .fdt file exists.

    BrainLat released 14 HC (CL) recordings as a .set header without the .fdt data file.
    """
    import scipy.io as sio

    m = sio.loadmat(path, squeeze_me=True, struct_as_record=False, variable_names=["EEG", "data"])
    data = m["EEG"].data if "EEG" in m else m.get("data")
    if isinstance(data, str):
        return (path.parent / data).exists() or path.with_suffix(".fdt").exists()
    return data is not None


def brainlat_participants(
    root: Path, groups: dict[str, str], unavailable: list[str] | None = None
) -> pd.DataFrame:
    """Build a BIDS-like participants.tsv for the BrainLat recordings on disk.

    Group and site come from the folder of each recording (<group>/<site>/sub-*/eeg), which
    is unambiguous; age, sex, education and MoCA from the per-group CSVs. The CSVs have known
    inconsistencies (bvFTD: sub-20009 listed twice with different values, sub-20011 not
    listed; the bvFTD cognition CSV has `id` instead of `path`): a subject with several rows
    keeps the row whose path/id names its site, otherwise its values are left missing.
    Recordings without data (`eeglab_data_available`) are left out and their ids appended
    to `unavailable`.
    """
    rows = []
    for code in groups:
        name = code.split("_", 1)[1]
        demo = pd.read_csv(root / code / f"Demographics_{name}_EEG_data.csv")
        cog = pd.read_csv(root / code / f"Cognition_{name}_EEG_data.csv")
        id_demo = next(c for c in demo.columns if c.replace("_", " ").lower() == "id eeg")
        id_cog = next(c for c in cog.columns if c.replace("_", " ").lower() == "id eeg")
        for f in sorted((root / code).glob("*/sub-*/eeg/*_eeg.set")):
            subject, site = f.parent.parent.name, f.parents[2].name
            if not eeglab_data_available(f):
                logger.warning("%s (%s/%s): no EEG data in the release", subject, code, site)
                if unavailable is not None:
                    unavailable.append(subject)
                continue
            row = {"participant_id": subject, "Group": code, "site": site}
            d = _pick(demo, id_demo, subject, site)
            if d is not None:
                row |= {
                    "Age": d["Age"],
                    "Gender": {0: "F", 1: "M"}.get(d["sex"]),
                    "years_education": d["years_education"],
                }
            else:
                logger.warning("%s (%s/%s): no unambiguous demographics row", subject, code, site)
            c = _pick(cog, id_cog, subject, site)
            row["moca_total"] = c["moca_total"] if c is not None else None
            rows.append(row)
    cols = ["participant_id", "Group", "site", "Age", "Gender", "years_education", "moca_total"]
    return pd.DataFrame(rows, columns=cols).sort_values("participant_id").reset_index(drop=True)
