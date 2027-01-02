"""Originals go only after the copy and its index are flushed to disk (issue 1773)."""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from superclaude.cli.dev_archive import core
from superclaude.cli.engine import atomic

from .conftest import DONE, Repo
from .test_core import do_pack, rows


def _name(repo: Repo, fd: int) -> str:
    return os.path.relpath(os.readlink(f"/proc/self/fd/{fd}"), repo.root)


def _flush_spy(repo: Repo, monkeypatch, fail=lambda name: None) -> list[str]:
    """Record every flushed path; ``fail(name)`` may return an error to raise."""
    seen: list[str] = []
    real = os.fsync

    def fsync(fd):
        name = _name(repo, fd)
        seen.append(name)
        error = fail(name)
        if error is not None:
            raise error
        real(fd)

    monkeypatch.setattr(atomic.os, "fsync", fsync)
    return seen


def _files(repo: Repo, path: str) -> list[str]:
    return sorted(p.name for p in (repo.root / path).rglob("*") if p.is_file())


def _wanted(seen: list[str]) -> None:
    archive = core.ARCHIVE_DIR
    assert any(n.endswith(".zip") for n in seen)
    assert any(n.endswith(".index.tsv") for n in seen)
    assert archive in seen and str(Path(archive).parent) in seen


def test_everything_is_flushed_before_the_first_original_goes(repo: Repo, monkeypatch):
    repo.item("old-item")
    seen = _flush_spy(repo, monkeypatch)
    real_verify, real_remove = core.verify_members, core.remove_originals

    def verify(root, part, paths):
        assert any(n.endswith(core.TMP_SUFFIX) for n in seen)
        real_verify(root, part, paths)

    def remove(root, item):
        _wanted(seen)
        return real_remove(root, item)

    monkeypatch.setattr(core, "verify_members", verify)
    monkeypatch.setattr(core, "remove_originals", remove)
    assert do_pack(repo, remove=True).removed


def test_a_run_that_keeps_the_originals_flushes_too(repo: Repo, monkeypatch):
    repo.item("old-item")
    seen = _flush_spy(repo, monkeypatch)
    do_pack(repo)
    _wanted(seen)


TARGETS = {
    "part": lambda name: name.endswith(core.TMP_SUFFIX),
    "index": lambda name: name.endswith(".index.tsv"),
    "folder": lambda name: name == core.ARCHIVE_DIR,
    "parent": lambda name: name == str(Path(core.ARCHIVE_DIR).parent),
}


@pytest.mark.parametrize("target", TARGETS)
@pytest.mark.parametrize("error", [OSError("disk"), KeyboardInterrupt()])
def test_a_failed_or_interrupted_flush_removes_nothing(
    repo: Repo, monkeypatch, target: str, error: BaseException
):
    paths = [repo.item("one"), repo.item("two")]
    before = [_files(repo, p) for p in paths]
    _flush_spy(repo, monkeypatch, lambda n: error if TARGETS[target](n) else None)
    expected = core.PackError if isinstance(error, OSError) else KeyboardInterrupt
    with pytest.raises(expected):
        do_pack(repo, remove=True)
    assert [_files(repo, p) for p in paths] == before
    if target == "part" and isinstance(error, OSError):
        assert list(repo.archive.glob("*")) == []


def test_a_rerun_flushes_before_it_removes(repo: Repo, monkeypatch):
    path = repo.item("old-item")
    do_pack(repo)
    repo.git("add", "-A")
    before = _files(repo, path)
    _flush_spy(
        repo, monkeypatch, lambda n: OSError("disk") if n.endswith(".zip") else None
    )
    with pytest.raises(core.PackError, match="2026-W23.zip"):
        do_pack(repo, DONE, remove=True)
    assert _files(repo, path) == before and len(rows(repo)) == 1
    monkeypatch.undo()
    assert do_pack(repo, remove=True).finished == [path]
