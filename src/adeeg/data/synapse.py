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


def brainlat_participants(root: Path, groups: dict[str, str]) -> pd.DataFrame:
    """Build a BIDS-like participants.tsv from BrainLat's per-group CSVs.

    Columns: participant_id, Group (folder code), site (AR/CL), Age, Gender (F/M),
    years_education, moca_total. Only subjects with an EEG recording on disk are kept.
    """
    frames = []
    for code in groups:
        folder = root / code
        name = code.split("_", 1)[1]
        demo = pd.read_csv(folder / f"Demographics_{name}_EEG_data.csv")
        cog = pd.read_csv(folder / f"Cognition_{name}_EEG_data.csv")
        id_col = next(c for c in demo.columns if c.replace("_", " ").lower() == "id eeg")
        cog_id = next(c for c in cog.columns if c.replace("_", " ").lower() == "id eeg")
        moca = next((c for c in cog.columns if c.lower() == "moca_total"), None)
        table = demo.rename(columns={id_col: "participant_id"})
        if moca:
            table = table.merge(
                cog[[cog_id, moca]].rename(columns={cog_id: "participant_id"}),
                on="participant_id",
                how="left",
            )
        table["Group"] = code
        table["site"] = table["path"].str.split("/").str[-1]
        frames.append(table)
    out = pd.concat(frames, ignore_index=True)
    out["Gender"] = out["sex"].map({0: "F", 1: "M"})
    recordings = {p.parent.parent.name for p in root.glob("*/*/sub-*/eeg/*_eeg.set")}
    missing = sorted(set(out["participant_id"]) - recordings)
    if missing:
        logger.warning("no EEG file for %d listed subjects: %s", len(missing), missing)
    out = out[out["participant_id"].isin(recordings)]
    cols = ["participant_id", "Group", "site", "Age", "Gender", "years_education"]
    cols += ["moca_total"] if "moca_total" in out else []
    return out[cols].sort_values("participant_id").reset_index(drop=True)
