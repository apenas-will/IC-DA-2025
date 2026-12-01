from adeeg.data.download import (
    MANIFEST_NAME,
    compare_manifests,
    compute_manifest,
    read_manifest,
    write_manifest,
)


def _make_tree(root):
    (root / "derivatives" / "sub-001" / "eeg").mkdir(parents=True)
    (root / "participants.tsv").write_text("participant_id\tGroup\nsub-001\tA\n")
    (root / "derivatives" / "sub-001" / "eeg" / "x.set").write_bytes(b"\x00\x01" * 1000)
    (root / ".openneuro").mkdir()
    (root / ".openneuro" / "state").write_text("ignored")


def test_manifest_roundtrip_and_ignores_bookkeeping(tmp_path):
    _make_tree(tmp_path)
    manifest = compute_manifest(tmp_path, n_jobs=1)
    assert set(manifest) == {"participants.tsv", "derivatives/sub-001/eeg/x.set"}
    write_manifest(manifest, tmp_path / MANIFEST_NAME)
    assert read_manifest(tmp_path / MANIFEST_NAME) == manifest
    # The manifest file itself is not part of the dataset.
    assert compute_manifest(tmp_path, n_jobs=1) == manifest


def test_compare_detects_missing_unexpected_and_mismatched(tmp_path):
    _make_tree(tmp_path)
    expected = compute_manifest(tmp_path, n_jobs=1)
    (tmp_path / "participants.tsv").write_text("changed")
    (tmp_path / "derivatives" / "sub-001" / "eeg" / "x.set").unlink()
    (tmp_path / "extra.txt").write_text("new")
    diff = compare_manifests(expected, compute_manifest(tmp_path, n_jobs=1))
    assert diff == {
        "missing": ["derivatives/sub-001/eeg/x.set"],
        "unexpected": ["extra.txt"],
        "mismatched": ["participants.tsv"],
    }
