import hashlib

from adeeg.io_utils import (
    atomic_write_bytes,
    read_json,
    read_yaml,
    sha256_of_file,
    stable_hash,
    write_json,
    write_yaml,
)


def test_json_yaml_roundtrip(tmp_path):
    data = {"a": 1, "b": [1, 2], "c": {"d": "é"}}
    write_json(data, tmp_path / "x" / "f.json")
    write_yaml(data, tmp_path / "y" / "f.yaml")
    assert read_json(tmp_path / "x" / "f.json") == data
    assert read_yaml(tmp_path / "y" / "f.yaml") == data


def test_sha256_matches_hashlib(tmp_path):
    payload = b"abc" * 100_000
    path = tmp_path / "blob.bin"
    path.write_bytes(payload)
    assert sha256_of_file(path) == hashlib.sha256(payload).hexdigest()


def test_stable_hash_ignores_key_order():
    assert stable_hash({"a": 1, "b": 2}) == stable_hash({"b": 2, "a": 1})
    assert stable_hash({"a": 1}) != stable_hash({"a": 2})
    assert len(stable_hash([1, 2, 3], length=8)) == 8


def test_atomic_write_replaces_and_leaves_no_temp(tmp_path):
    path = tmp_path / "out" / "shard.bin"
    atomic_write_bytes(b"first", path)
    atomic_write_bytes(b"second", path)
    assert path.read_bytes() == b"second"
    assert [p.name for p in path.parent.iterdir()] == ["shard.bin"]
