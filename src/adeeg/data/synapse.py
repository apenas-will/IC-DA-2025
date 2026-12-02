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
    """Build a BIDS-like participants.tsv for the BrainLat recordings on disk.

    Group and site come from the folder of each recording (<group>/<site>/sub-*/eeg), which
    is unambiguous; age, sex, education and MoCA from the per-group CSVs. The CSVs have known
    inconsistencies (e.g. bvFTD: sub-20009 listed twice with different values, sub-20011 not
    listed): a subject with several rows keeps the row whose `path` names its site folder,
    otherwise its demographics are left missing (logged).
    """
    recordings = pd.DataFrame(
        [
            {
                "participant_id": f.parent.parent.name,
                "Group": f.parents[3].name,
                "site": f.parents[2].name,
            }
            for code in groups
            for f in sorted((root / code).glob("*/sub-*/eeg/*_eeg.set"))
        ]  # fmt: skip
    )
    rows = []
    for code in groups:
        name = code.split("_", 1)[1]
        demo = pd.read_csv(root / code / f"Demographics_{name}_EEG_data.csv")
        cog = pd.read_csv(root / code / f"Cognition_{name}_EEG_data.csv")
        id_demo = next(c for c in demo.columns if c.replace("_", " ").lower() == "id eeg")
        id_cog = next(c for c in cog.columns if c.replace("_", " ").lower() == "id eeg")
        for rec in recordings[recordings["Group"] == code].itertuples():
            row = {"participant_id": rec.participant_id, "Group": code, "site": rec.site}
            match = demo[demo[id_demo] == rec.participant_id]
            if len(match) > 1:
                match = match[match["path"].astype(str).str.contains(f"/{rec.site}")]
            if len(match) == 1:
                m = match.iloc[0]
                row |= {
                    "Age": m["Age"],
                    "Gender": {0: "F", 1: "M"}.get(m["sex"]),
                    "years_education": m["years_education"],
                }
            else:
                logger.warning("%s: no unambiguous demographics row", rec.participant_id)
            moca = cog.loc[cog[id_cog] == rec.participant_id, "moca_total"]
            if len(moca) > 1 and len(match) == 1:
                moca = cog.loc[
                    (cog[id_cog] == rec.participant_id)
                    & cog["path"].astype(str).str.contains(f"/{rec.site}"),
                    "moca_total",
                ]
            row["moca_total"] = moca.iloc[0] if len(moca) == 1 else None
            rows.append(row)
    cols = ["participant_id", "Group", "site", "Age", "Gender", "years_education", "moca_total"]
    return pd.DataFrame(rows, columns=cols).sort_values("participant_id").reset_index(drop=True)
