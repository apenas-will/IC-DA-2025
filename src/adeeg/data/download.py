"""Download a pinned dataset snapshot and freeze it with a sha256 manifest.

OpenNeuro datasets (`source: openneuro`) are pinned by their snapshot tag; Synapse datasets
(`source: synapse`, BrainLat) by per-file entity versions (adeeg.data.synapse).

    python -m adeeg task=download                      # dataset from conf/dataset
    python -m adeeg task=download download.verify_only=true

The snapshot tag is fixed in the dataset config (ds004504: 1.0.9), so every
machine analyses byte-identical recordings. After the download, every file
under the dataset root is hashed into `<root>/MANIFEST.sha256`. A later run
re-hashes and compares: a re-download, a second machine, or a partially
copied directory is accepted only when it matches the manifest exactly.

Idempotent: openneuro-py skips files already present, and an existing
manifest is verified rather than rewritten.
"""

from __future__ import annotations

from pathlib import Path

from joblib import Parallel, delayed
from omegaconf import DictConfig

from adeeg.config import resolve_path
from adeeg.io_utils import sha256_of_file, write_json
from adeeg.logging_utils import get_logger

logger = get_logger(__name__)

MANIFEST_NAME = "MANIFEST.sha256"
# Bookkeeping written by tools, not part of the dataset itself.
_IGNORED_PREFIXES = (MANIFEST_NAME, ".openneuro", ".git", ".datalad")


def _dataset_files(root: Path) -> list[Path]:
    return sorted(
        p
        for p in root.rglob("*")
        if p.is_file()
        and not p.relative_to(root).as_posix().startswith(_IGNORED_PREFIXES)
        and p.name != ".DS_Store"
    )


def compute_manifest(root: Path, n_jobs: int = 4) -> dict[str, str]:
    """Map relative path -> sha256 for every dataset file under `root`."""
    files = _dataset_files(root)
    digests = Parallel(n_jobs=n_jobs)(delayed(sha256_of_file)(p) for p in files)
    return {p.relative_to(root).as_posix(): d for p, d in zip(files, digests, strict=True)}


def write_manifest(manifest: dict[str, str], path: Path) -> None:
    lines = [f"{digest}  {rel}" for rel, digest in sorted(manifest.items())]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def read_manifest(path: Path) -> dict[str, str]:
    manifest: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            digest, rel = line.split("  ", 1)
            manifest[rel] = digest
    return manifest


def compare_manifests(expected: dict[str, str], actual: dict[str, str]) -> dict[str, list[str]]:
    """Files missing, unexpected, or with a different hash."""
    return {
        "missing": sorted(set(expected) - set(actual)),
        "unexpected": sorted(set(actual) - set(expected)),
        "mismatched": sorted(k for k in set(expected) & set(actual) if expected[k] != actual[k]),
    }


def download_snapshot(
    dataset: str, tag: str, target: Path, include: list[str], max_concurrent: int = 5
) -> None:
    import openneuro

    target.mkdir(parents=True, exist_ok=True)
    logger.info("downloading %s@%s into %s (include=%s)", dataset, tag, target, include)
    openneuro.download(
        dataset=dataset,
        tag=tag,
        target_dir=target,
        include=include,
        max_concurrent_downloads=max_concurrent,
        verify_hash=True,
    )


def run(cfg: DictConfig, out_dir: Path) -> dict[str, list[str]]:
    ds = cfg.dataset
    root = resolve_path(ds.root)
    opts = cfg.download

    source = ds.get("source", "openneuro")
    if not opts.verify_only and source == "openneuro":
        download_snapshot(
            ds.name, str(ds.version), root, list(ds.include), max_concurrent=opts.max_concurrent
        )
    elif not opts.verify_only and source == "synapse":
        from adeeg.data.synapse import brainlat_participants, download_folder

        pinned_versions = resolve_path("conf/manifests") / f"{ds.name}-{ds.version}.synapse.tsv"
        table = download_folder(ds.synapse_folder, list(ds.include), root, pinned_versions)
        if not pinned_versions.exists():
            table.to_csv(pinned_versions, sep="\t", index=False)
            logger.info("pinned %d Synapse file versions in %s", len(table), pinned_versions)
        unavailable: list[str] = []
        participants = brainlat_participants(root, dict(ds.groups), unavailable)
        participants.to_csv(root / ds.participants_file, sep="\t", index=False)
        (root / "unavailable_recordings.txt").write_text("".join(f"{s}\n" for s in unavailable))
        logger.info(
            "wrote %s (%d subjects; %d recordings without data)",
            ds.participants_file,
            len(participants),
            len(unavailable),
        )
    elif not opts.verify_only:
        raise ValueError(f"unknown dataset source {source!r}")

    manifest_path = root / MANIFEST_NAME
    actual = compute_manifest(root, n_jobs=cfg.compute.n_jobs)
    logger.info("hashed %d files under %s", len(actual), root)

    # A manifest versioned in the repository pins the exact bytes for every machine.
    pinned = resolve_path("conf/manifests") / f"{ds.name}-{ds.version}.sha256"
    if pinned.exists():
        diff = compare_manifests(read_manifest(pinned), actual)
        write_json({"manifest": str(pinned), **diff}, out_dir / "verification_pinned.json")
        if any(diff.values()):
            raise RuntimeError(
                f"{root} does not match the pinned {pinned.name}; see verification_pinned.json"
            )
        logger.info("dataset matches the pinned manifest %s", pinned.name)
        if not manifest_path.exists():
            write_manifest(actual, manifest_path)

    if manifest_path.exists():
        diff = compare_manifests(read_manifest(manifest_path), actual)
        write_json({"manifest": str(manifest_path), **diff}, out_dir / "verification.json")
        if any(diff.values()):
            for kind, files in diff.items():
                if files:
                    logger.error("%s (%d): %s", kind, len(files), files[:10])
            raise RuntimeError(f"{root} does not match {manifest_path}; see verification.json")
        logger.info("dataset matches %s (%d files)", manifest_path.name, len(actual))
        return diff

    if opts.verify_only:
        raise FileNotFoundError(f"no manifest at {manifest_path}; run task=download first")
    write_manifest(actual, manifest_path)
    write_json(
        {"manifest": str(manifest_path), "n_files": len(actual)}, out_dir / "verification.json"
    )
    logger.info("wrote %s (%d files)", manifest_path, len(actual))
    return {"missing": [], "unexpected": [], "mismatched": []}
