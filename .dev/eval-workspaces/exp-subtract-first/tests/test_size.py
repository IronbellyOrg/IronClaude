"""Tests of size.py. Every folder and repository used here is a throwaway one under tmp_path."""

import hashlib
import shutil
import subprocess
from pathlib import Path

import pytest
import size

START = {"pkg/a.py": "a\n", "gone.txt": "x\n", "less.md": "1\n2\n", "tests/test_a.py": "t\n", "keep.txt": "k\n"}
FINAL = {"pkg/a.py": "a\nb\n", "less.md": "1\n", "tests/test_a.py": "t\nu\nv\n", "keep.txt": "k\n",
         "notes.md": "n1\nn2\n++ b/x\n"}
SIX = {"total": 6, "code": 1, "tests": 2, "chars": 13, "files": ["less.md", "notes.md", "pkg/a.py", "tests/test_a.py"]}


def put(root, files):
    for name, body in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(body if isinstance(body, bytes) else body.encode())
    return root


def state(root):
    """sha256 of every file under `root`: equal before and after a call means the call wrote nothing."""
    return {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(root.rglob("*")) if p.is_file()}


@pytest.fixture
def two(tmp_path):
    return put(tmp_path / "start", START), put(tmp_path / "final", FINAL)


def test_code_tests_and_total_are_counted_apart(two):
    assert size.added_lines(*two, []) == SIX  # 1 in pkg/a.py, 2 in tests/test_a.py, 3 in notes.md


def test_what_is_counted_and_what_is_left_out(two):
    start, final = two
    put(final, {".dev/issues/9/note.md": "d\n", "bin.dat": b"\0\1", "runs/r.jsonl": "r\n"})
    got = size.added_lines(start, final, ["runs/*"])
    assert got["files"] == [".dev/issues/9/note.md", *SIX["files"]]  # new file and delivered .dev file: counted;
    assert (got["total"], got["chars"]) == (7, 14)  # binary, run record and deleted file: not counted, not listed
    assert "less.md" in got["files"]  # only removed lines: listed, adds zero
    assert "runs/r.jsonl" in size.added_lines(start, final, ["*.jsonl"])["files"]  # `*` does not cross a slash
    assert "runs/r.jsonl" not in size.added_lines(start, final, ["**.jsonl"])["files"]  # `**` does


def test_a_persons_color_setting_does_not_change_the_count(two, monkeypatch):
    for name, value in {"GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "color.ui", "GIT_CONFIG_VALUE_0": "always"}.items():
        monkeypatch.setenv(name, value)
    assert size.added_lines(*two, []) == SIX


def test_a_windows_line_end_is_not_a_character(tmp_path):
    start, final = put(tmp_path / "s", {"keep.txt": "k\n"}), put(tmp_path / "f", {"keep.txt": "k\n", "w.txt": "hi\r\nyo\r\n"})
    got = size.added_lines(start, final, [])
    assert (got["total"], got["chars"]) == (2, 4)


def test_a_file_that_becomes_a_link_is_one_changed_file(tmp_path):
    start, final = put(tmp_path / "s", {"a é.txt": "x\ny\n", "b.txt": "1\n"}), put(tmp_path / "f", {"b.txt": "1\n2\n"})
    (final / "a é.txt").symlink_to("b.txt")  # git shows this as a deletion and a creation, and quotes the name
    got = size.added_lines(start, final, [])
    assert (got["total"], got["chars"], got["files"]) == (2, 6, ["a é.txt", "b.txt"])  # the link adds its target
    (final / "c.txt").write_text("c\n")  # a deleted file next to a new one stays two files
    (start / "a0.txt").write_text("gone\n")
    folders = size.added_lines(start, final, [])
    assert folders["files"] == ["a é.txt", "b.txt", "c.txt"]
    git(final, "init", "-q")  # the same two versions as snapshots of one repository
    ids = [git(final, f"--work-tree={tree}", "add", "-A") or git(final, "write-tree") for tree in (start, final)]
    assert size.added_between(final, *ids, []) == folders


def test_identical_folders_add_nothing(tmp_path):
    one, other = put(tmp_path / "one", START), put(tmp_path / "other", START)
    assert size.added_lines(one, other, []) == {"total": 0, "code": 0, "tests": 0, "chars": 0, "files": []}


def test_chars_are_read_hunk_by_hunk(two):
    start, final = two
    pairs, text = size.compare(Path("."), "--no-index", str(start), str(final))
    assert text[str(final / "notes.md")] == ["n1", "n2", "++ b/x"]  # a line that looks like a file header
    assert sum(len(lines) for lines in text.values()) == sum(n for n, _ in pairs) == SIX["total"]
    assert sum(len(x) for lines in text.values() for x in lines) == SIX["chars"]


def test_files_under_a_git_folder_add_nothing(two):
    start, final = two
    put(start, {".git/config": "old\n"})
    put(final, {".git/config": "new\nmore\n", "sub/.git/info": "x\n"})
    assert size.added_lines(start, final, []) == SIX


def test_added_lines_writes_nothing(two, tmp_path):
    before = state(tmp_path)
    size.added_lines(*two, ["runs/*"])
    assert state(tmp_path) == before


def test_a_failed_comparison_is_an_error(tmp_path):
    with pytest.raises(ValueError, match="absent"):
        size.added_lines(tmp_path / "absent", put(tmp_path / "final", FINAL), [])


MORE = {**FINAL, "bin.dat": b"\0\1", "runs/r.jsonl": "r\n"}


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


@pytest.fixture
def trees(tmp_path):
    """A throwaway repository and the ids of two trees that hold START and MORE."""
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    ids = []
    for files in (START, MORE):
        for old in [p for p in repo.iterdir() if p.name != ".git"]:
            shutil.rmtree(old) if old.is_dir() else old.unlink()
        put(repo, files)
        git(repo, "add", "-A", "-f")
        ids.append(git(repo, "write-tree"))
    return repo, *ids


def test_two_snapshots_count_like_two_folders(trees, tmp_path):
    folders = put(tmp_path / "start", START), put(tmp_path / "final", MORE)
    assert size.added_between(*trees, ["runs/*"]) == size.added_lines(*folders, ["runs/*"]) == SIX


def test_an_exclude_pattern_works_the_same_for_snapshots(trees, tmp_path):
    folders = put(tmp_path / "start", START), put(tmp_path / "final", MORE)
    with_record = size.added_between(*trees, [])
    assert with_record == size.added_lines(*folders, []) and "runs/r.jsonl" in with_record["files"]
    assert "runs/r.jsonl" not in size.added_between(*trees, ["runs/**"])["files"]


def test_an_id_that_is_not_a_tree_is_refused(trees):
    repo, start, final = trees
    for bad in (git(repo, "rev-parse", f"{final}:notes.md"), "0" * 39 + "1"):  # a file object, an absent id
        with pytest.raises(ValueError, match=bad):
            size.added_between(repo, start, bad, [])


def test_a_persons_submodule_setting_does_not_change_the_count(trees, monkeypatch):
    repo, start, _ = trees
    git(repo, "update-index", "--add", "--cacheinfo", f"160000,{'1' * 40},sub")  # a submodule entry, no checkout
    final = git(repo, "write-tree")
    plain = size.added_between(repo, start, final, [])
    for key, value in (("COUNT", "1"), ("KEY_0", "diff.submodule"), ("VALUE_0", "log")):
        monkeypatch.setenv(f"GIT_CONFIG_{key}", value)  # this setting prints a submodule without a file header
    assert "sub" in plain["files"] and size.added_between(repo, start, final, []) == plain


def test_added_between_writes_nothing(trees, tmp_path):
    before = state(tmp_path)  # the repository and its .git folder are inside tmp_path
    size.added_between(*trees, ["runs/*"])
    assert state(tmp_path) == before


def test_a_persons_git_settings_do_not_change_the_count(tmp_path, monkeypatch):
    (tmp_path / "attributes").write_text("*.py diff=twice\n")
    # joined hunks, an outside diff program that prints nothing, and a text filter that shows every line twice
    settings = {"diff.interHunkContext": "5", "diff.external": "true", "diff.twice.textconv": "sed p",
                "core.attributesFile": str(tmp_path / "attributes")}
    monkeypatch.setenv("GIT_CONFIG_COUNT", str(len(settings)))
    for i, (key, value) in enumerate(settings.items()):
        monkeypatch.setenv(f"GIT_CONFIG_KEY_{i}", key)
        monkeypatch.setenv(f"GIT_CONFIG_VALUE_{i}", value)
    start = put(tmp_path / "s", {"a.py": "1\n2\n3\n", "b.py": "x\n"})
    final = put(tmp_path / "f", {"a.py": "0\n1\n2\n3\n4\n", "b.py": "x\ny\n"})
    got = size.added_lines(start, final, [])
    assert (got["total"], got["chars"]) == (3, 3)
