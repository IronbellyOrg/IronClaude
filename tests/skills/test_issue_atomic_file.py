"""``atomic_file.write_text`` and the writers that use it (issue 1777, part 4)."""

from __future__ import annotations

import importlib.util
import json
import os
import sys
from pathlib import Path

import pytest

SCRIPTS = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/skills/sc-issue-protocol/scripts"
)
sys.path.insert(0, str(SCRIPTS))

import atomic_file  # noqa: E402


def load(name: str):
    spec = importlib.util.spec_from_file_location(
        f"_atomic_{name}", SCRIPTS / f"{name}.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses look their module up
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def umask_022():
    previous = os.umask(0o022)
    yield
    os.umask(previous)


@pytest.fixture
def written(monkeypatch):
    """The paths handed to the helper, which still writes them."""
    paths: list[Path] = []
    real = atomic_file.write_text

    def record(path, text):
        paths.append(Path(path))
        real(path, text)

    monkeypatch.setattr(atomic_file, "write_text", record)
    return paths


def mode(path: Path) -> int:
    return path.stat().st_mode & 0o777


# --- the helper -------------------------------------------------------------------


def test_new_and_existing_files(tmp_path, umask_022):
    target = tmp_path / "out"
    atomic_file.write_text(target, "one\n")
    assert (target.read_text(), mode(target)) == ("one\n", 0o644)
    target.chmod(0o640)
    atomic_file.write_text(target, "two\n")
    assert (target.read_text(), mode(target)) == ("two\n", 0o640)
    assert list(tmp_path.iterdir()) == [target]


def test_a_failed_replace_keeps_the_old_file_and_leaves_nothing(tmp_path, monkeypatch):
    target = tmp_path / "out"
    target.write_text("old")

    def fail(self, other):
        raise OSError("no replace")

    monkeypatch.setattr(Path, "replace", fail)
    with pytest.raises(OSError, match="no replace"):
        atomic_file.write_text(target, "new")
    assert target.read_text() == "old"
    assert list(tmp_path.iterdir()) == [target]


def test_a_link_to_a_file_is_replaced_and_its_mode_is_not_copied(tmp_path, umask_022):
    other = tmp_path / "other"
    other.write_text("untouched")
    other.chmod(0o600)
    link = tmp_path / "link"
    link.symlink_to(other)
    atomic_file.write_text(link, "new")
    assert not link.is_symlink() and link.read_text() == "new"
    assert mode(link) == 0o644
    assert other.read_text() == "untouched"


def test_a_link_pointing_to_nothing_is_replaced(tmp_path, umask_022):
    link = tmp_path / "link"
    link.symlink_to(tmp_path / "missing")
    atomic_file.write_text(link, "new")
    assert not link.is_symlink() and link.read_text() == "new"
    assert mode(link) == 0o644
    assert not (tmp_path / "missing").exists()


def test_a_read_only_file_is_left_as_it_was(tmp_path):
    target = tmp_path / "out"
    target.write_text("old")
    target.chmod(0o444)
    with pytest.raises(PermissionError):
        atomic_file.write_text(target, "new")
    assert (target.read_text(), mode(target)) == ("old", 0o444)


def test_a_pipe_is_written_in_place(tmp_path):
    pipe = tmp_path / "pipe"
    os.mkfifo(pipe)
    reader = os.open(pipe, os.O_RDONLY | os.O_NONBLOCK)
    try:
        atomic_file.write_text(pipe, "through")
        assert os.read(reader, 100) == b"through"
    finally:
        os.close(reader)
    assert pipe.is_fifo()


@pytest.mark.skipif(not Path("/proc/self/fd").is_dir(), reason="Linux only")
def test_a_path_under_proc_is_written_in_place(tmp_path):
    target = tmp_path / "open"
    with target.open("w+b") as stream:
        atomic_file.write_text(f"/proc/self/fd/{stream.fileno()}", "seen")
        assert stream.read() == b"seen"
    assert list(tmp_path.iterdir()) == [target]


# --- every writer uses it ---------------------------------------------------------


def test_the_estimate_input_and_pointer(tmp_path, written):
    module = load("estimate_filter")
    (tmp_path / "issue.json").write_text(json.dumps({"title": "t", "body": "b"}))
    (tmp_path / "scout.md").write_text("# scout\n")
    argv = ["--issue", str(tmp_path / "issue.json"), "--run", "r1"]
    argv += ["--scout", str(tmp_path / "scout.md"), "--root", str(tmp_path)]
    argv += ["--claim-folder", str(tmp_path / "claim")]
    assert module.main(argv) == 0
    assert [p.name for p in written] == ["input.md", Path(module.POINTER_NAME).name]

    input_path = tmp_path / "claim/estimate/r1/input.md"
    old = input_path.read_bytes()
    (tmp_path / "issue.json").write_text(json.dumps({"title": "changed", "body": "b"}))
    written.clear()

    def fail(path, text):
        raise OSError(28, "no space", str(path))

    module.atomic_file.write_text = fail  # undone by the ``written`` fixture
    module.main(argv)
    assert input_path.read_bytes() == old


def test_the_merge_output(tmp_path, written):
    module = load("merge_related_issues")
    (tmp_path / "shortlist.json").write_text("[]")
    out = tmp_path / "related-issues.md"
    argv = ["--shortlist", str(tmp_path / "shortlist.json"), "--out", str(out)]
    assert module.main(argv) == 0
    assert written == [out]


def test_the_shortlist_and_group_files(tmp_path, written):
    module = load("build_shortlist")
    record = {"number": 1, "id": "I_1", "state": "OPEN"}
    record.update(title="t", url="u", body="b")
    (tmp_path / "candidates.json").write_text(json.dumps([record]))
    (tmp_path / "index-1.txt").write_text("#1 [OPEN] t :: b\n")
    (tmp_path / "screen-1.md").write_text("#1\n")
    problems, _ = module.build(tmp_path)
    assert problems == []
    assert [p.name for p in written] == ["shortlist.json", "group-1.json", "group-1.md"]

    (tmp_path / "candidates.json").write_text("[]")
    with pytest.raises(KeyError):
        module.build(tmp_path)
    assert (tmp_path / "group-1.json").is_file()


def test_the_index_files_and_candidates(tmp_path, written, monkeypatch):
    module = load("fetch_candidates")
    record = {"number": 1, "state": "OPEN", "title": "t", "body": "b"}
    monkeypatch.setattr(module, "read_issues", lambda repo: ([record], 0))
    assert module.main(["--repo", "Acme/widgets", "--out", str(tmp_path)]) == 0
    assert [p.name for p in written] == ["candidates.json", "index-1.txt"]


def test_the_prepare_json_out(tmp_path, written):
    module = load("issue_prepare")
    module.write_out(str(tmp_path / "out.json"), module.Report(), "Acme/widgets", 1)
    assert written == [tmp_path / "out.json"]


def test_the_eval_json_writer(tmp_path, written):
    module = load("eval_allowed_files")
    module.write_json(tmp_path / "gold.json", {"a": 1})
    assert written == [tmp_path / "gold.json"]
    assert "scripts/atomic_file.py" in module.SKILL_FILES
