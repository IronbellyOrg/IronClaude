"""The committed manifest of the raw pages, which are kept only on the host that read them.

``dataset/4af79006e845/raw/`` is ignored by git; ``raw-manifest.json`` lists every file
under it with its size and sha256. Regenerate the manifest with
an independently reviewed acquisition process, not this read-only check.
"""

import hashlib
import json
from pathlib import Path

from acceptance.estimate.inputs import evidence_root

REPO_ROOT = Path(__file__).resolve().parents[2]
SNAPSHOT = evidence_root() / "dataset" / "4af79006e845"
RAW = SNAPSHOT / "raw"
MANIFEST = SNAPSHOT / "raw-manifest.json"


def build_manifest(raw):
    """The manifest text of a raw folder: sorted keys, 2-space indent, final newline."""
    files = [
        {
            "path": p.relative_to(raw).as_posix(),
            "size": p.stat().st_size,
            "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
        }
        for p in raw.rglob("*")
        if p.is_file()
    ]
    files.sort(key=lambda entry: entry["path"])
    return json.dumps({"files": files}, indent=2, sort_keys=True) + "\n"


def test_the_manifest_is_deterministic_and_sorted_by_path():
    text = MANIFEST.read_text(encoding="utf-8")
    files = json.loads(text)["files"]
    assert files, "the manifest lists no file"
    paths = [entry["path"] for entry in files]
    assert paths == sorted(paths) and len(set(paths)) == len(paths)
    assert all(set(entry) == {"path", "size", "sha256"} for entry in files)
    assert json.dumps(json.loads(text), indent=2, sort_keys=True) + "\n" == text


def test_the_manifest_lists_exactly_the_raw_files_with_their_sizes_and_hashes():
    listed = {e["path"]: e for e in json.loads(MANIFEST.read_text("utf-8"))["files"]}
    present = {e["path"]: e for e in json.loads(build_manifest(RAW))["files"]}
    assert sorted(set(listed) - set(present)) == [], "listed but not present"
    assert sorted(set(present) - set(listed)) == [], "present but not listed"
    assert [p for p in present if listed[p] != present[p]] == [], "size or hash differs"
    assert MANIFEST.read_text(encoding="utf-8") == build_manifest(RAW)
