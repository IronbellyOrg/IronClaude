"""A path with a byte that is not UTF-8 must not crash the scope check (issue 1374, review round).

`git diff -z` prints raw names. The script reads git output as text, so a strict decode raised
UnicodeDecodeError for such a name. These cases run the real `_run` against a real repository.
"""

import os
import subprocess

from tests.release_prep.conftest import rp


def _repo_with(tmp_path, name: bytes):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    folder = os.fsencode(tmp_path)
    full = folder + b"/" + name
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "wb") as handle:
        handle.write(b"x\n")
    subprocess.run(["git", "-C", str(tmp_path), "add", "-A"], check=True)


def test_a_non_utf8_staged_name_is_listed_not_a_crash(tmp_path, monkeypatch):
    _repo_with(tmp_path, b"src/caf\xe9.py")
    monkeypatch.chdir(tmp_path)
    code, out = rp._run(
        ["git", "diff", "--cached", "--name-only", "-z", "--no-renames"]
    )
    assert code == 0
    paths = rp._nul_paths(out)
    assert len(paths) == 1 and paths[0].startswith("src/caf")


def test_a_non_utf8_name_in_a_protected_folder_is_still_refused(tmp_path, monkeypatch):
    _repo_with(tmp_path, b"src/caf\xe9.py")
    monkeypatch.chdir(tmp_path)
    _, out = rp._run(["git", "diff", "--cached", "--name-only", "-z", "--no-renames"])
    (path,) = rp._nul_paths(out)
    assert rp._docs_ok(path) is False
