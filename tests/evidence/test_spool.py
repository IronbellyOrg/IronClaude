"""The spool writer: names, links, ignore check, import, publish, reuse and recovery."""

from __future__ import annotations

import errno
import os
import re
import subprocess
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path

import pytest

from superclaude.cli.evidence import spool
from superclaude.cli.evidence.spool import Capture, Identity, SpoolError

IDENTITY = Identity("TASK-1", "2026-12-23T00:00:00Z", "1", "command", "out.md")
ARGV = ("make", "test")
RAW = b"line one\nline two\n"


@pytest.fixture
def root(tmp_path: Path) -> Path:
    repo = tmp_path.resolve() / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    return repo


def _capture(root, identity=IDENTITY, *, stem="t1", out=None):
    return Capture(root, identity, stem=stem, out=out or root / "out.md")


def _run(root, data=RAW, identity=IDENTITY, *, exit_code=0, result="pass", argv=ARGV):
    with _capture(root, identity) as capture:
        with capture.open_staging() as sink:
            sink.write(data)
        return capture.publish(argv=argv, exit_code=exit_code, result=result)


def _summarize(root, record):
    (root / record.out).write_text(
        f"raw: {record.path} sha256={record.sha256} bytes={record.bytes} "
        f"lines={record.lines} redactions={record.redactions}\n"
    )


def _spooled(root, owner="TASK-1") -> list[Path]:
    """The published raw copies; hidden files and staging are not among them."""
    folder = root / ".dev/evidence" / owner
    return sorted(p for p in folder.glob("[!.]*") if p.is_file())


def test_publishes_under_the_fixed_name_and_keeps_git_clean(root):
    record = _run(root)
    assert re.fullmatch(
        rf"\.dev/evidence/TASK-1/t1-\d{{8}}T\d{{6}}Z-{record.sha256[:8]}\.log",
        record.path,
    )
    assert (root / record.path).read_bytes() == RAW
    assert (record.bytes, record.lines, record.redactions) == (len(RAW), 2, 0)
    assert (root / ".dev/evidence/.gitignore").read_text() == "*\n"
    assert not list((root / ".dev/evidence/TASK-1/.staging").iterdir())
    status = subprocess.run(
        ["git", "-C", str(root), "status", "--porcelain"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert status.stdout == ""


@pytest.mark.parametrize(
    "bad", ["", ".", "..", ".hidden", "a/b", "../x", "-x", "a b", "x" * 65, "a\n"]
)
def test_bad_names_are_refused_before_anything_is_written(root, bad):
    for identity, stem in ((replace(IDENTITY, owner=bad), "t1"), (IDENTITY, bad)):
        with pytest.raises(SpoolError, match="bad-spool-name"):
            with _capture(root, identity, stem=stem):
                pass
    assert not (root / ".dev").exists()


@pytest.mark.parametrize(
    "link",
    [
        ".dev",
        ".dev/evidence",
        ".dev/evidence/TASK-1",
        ".dev/evidence/TASK-1/.staging",
        ".dev/evidence/.gitignore",
        "pkg/out.md",
        "pkg",
    ],
)
def test_symlink_in_spool_or_summary_path_is_refused(root, tmp_path, link):
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    (root / link).parent.mkdir(parents=True, exist_ok=True)
    (root / link).symlink_to(elsewhere)
    with pytest.raises(SpoolError, match="symlink"):
        with _capture(root, out=root / "pkg/out.md"):
            pass
    assert not list(elsewhere.iterdir())
    assert not (root / ".dev/evidence/.gitignore").is_file()


def test_symlinked_or_irregular_source_is_refused(root):
    (root / "real").mkdir()
    (root / "real/log").write_bytes(RAW)
    (root / "leaf").symlink_to(root / "real/log")
    (root / "parent").symlink_to(root / "real")
    os.mkfifo(root / "pipe")
    with _capture(root) as capture:
        for source, code in (
            ("leaf", "symlink"),
            ("parent/log", "symlink"),
            ("pipe", "not-regular"),
            ("real", "not-regular"),
        ):
            with pytest.raises(SpoolError, match=code):
                capture.import_file(root / source)
    assert (root / "real/log").read_bytes() == RAW
    record = _run(root)
    with _capture(root, replace(IDENTITY, attempt="2")) as capture:
        with pytest.raises(SpoolError, match="bad-source"):
            capture.import_file(root / record.path)


def test_refuses_a_spool_that_git_does_not_ignore(root):
    (root / ".dev/evidence").mkdir(parents=True)
    (root / ".dev/evidence/.gitignore").write_text("!*\n")
    with pytest.raises(SpoolError, match="spool-not-ignored"):
        _run(root)
    assert not _spooled(root)


def test_import_moves_the_file_and_an_abandoned_import_puts_it_back(root):
    source = root / "gate.log"
    source.write_bytes(RAW)
    with _capture(root) as capture:
        capture.import_file(source)
        capture.sanitize()
        assert not source.exists()
    assert source.read_bytes() == RAW
    with _capture(root) as capture:
        capture.import_file(source)
        record = capture.publish(argv=ARGV, exit_code=0, result="pass")
    assert not source.exists()
    assert (root / record.path).read_bytes() == RAW


def test_a_capture_that_does_not_publish_deletes_the_staged_output(root):
    staging = root / ".dev/evidence/TASK-1/.staging"
    for sanitized in (False, True):
        with _capture(root) as capture:
            with capture.open_staging() as sink:
                sink.write(RAW)
            if sanitized:
                capture.sanitize()
        assert not list(staging.iterdir())
    _summarize(root, _run(root))
    with pytest.raises(SpoolError, match="E-EVIDENCE-CONFLICT"):
        _run(root, b"other\n")
    assert not list(staging.iterdir())


def test_cross_filesystem_import_leaves_the_source_in_place(root, monkeypatch):
    source = root / "gate.log"
    source.write_bytes(RAW)

    def cross_device(*_):
        raise OSError(errno.EXDEV, "cross-device link")

    with _capture(root) as capture:
        monkeypatch.setattr(spool.os, "rename", cross_device)
        with pytest.raises(SpoolError, match="cross-filesystem"):
            capture.import_file(source)
    assert source.read_bytes() == RAW
    assert not _spooled(root)


@pytest.mark.parametrize("call", ["fsync", "link"])
def test_full_disk_is_an_error_and_keeps_the_source(root, monkeypatch, call):
    source = root / "gate.log"
    source.write_bytes(RAW)
    real = getattr(os, call)

    def full(*args, **kwargs):
        # Only the first call fails, so putting the source back still works.
        monkeypatch.setattr(spool.os, call, real)
        raise OSError(errno.ENOSPC, "no space left on device")

    with pytest.raises(OSError, match="no space"):
        with _capture(root) as capture:
            capture.import_file(source)
            monkeypatch.setattr(spool.os, call, full)
            capture.publish(argv=ARGV, exit_code=0, result="pass")
    assert source.read_bytes() == RAW
    assert not _spooled(root)
    assert not (root / "out.md").exists()


def test_a_spool_name_is_created_exclusively(root, monkeypatch):
    class Frozen(datetime):
        @classmethod
        def now(cls, tz=None):
            return datetime(2026, 12, 23, tzinfo=timezone.utc)

    monkeypatch.setattr(spool, "datetime", Frozen)
    first = _run(root)
    with pytest.raises(SpoolError, match="spool-name-taken"):
        _run(root, identity=replace(IDENTITY, attempt="2"))
    assert _spooled(root) == [root / first.path]
    assert (root / first.path).read_bytes() == RAW


def test_same_identity_bytes_and_facts_reuse_the_first_record(root):
    first = _run(root)
    _summarize(root, first)
    with _capture(root) as capture:
        assert capture.orphan is None
        with capture.open_staging() as sink:
            sink.write(RAW)
        second = capture.publish(argv=ARGV, exit_code=0, result="pass")
    assert second == replace(first, reused=True)
    assert _spooled(root) == [root / first.path]

    (root / first.path).unlink()  # the raw bytes are gone: the same bytes restore them
    assert _run(root) == second
    assert (root / first.path).read_bytes() == RAW


@pytest.mark.parametrize(
    "change",
    [
        {"data": b"other\n"},
        {"exit_code": 1},
        {"result": "fail"},
        {"argv": ("make", "lint")},
    ],
)
def test_same_identity_with_a_difference_conflicts(root, change):
    first = _run(root)
    _summarize(root, first)
    with pytest.raises(SpoolError, match="E-EVIDENCE-CONFLICT") as error:
        _run(root, **change)
    assert error.value.code == "E-EVIDENCE-CONFLICT"
    assert _spooled(root) == [root / first.path]
    assert (root / first.path).read_bytes() == RAW


def test_one_writer_per_identity(root):
    with _capture(root):
        with pytest.raises(SpoolError, match="spool-busy"):
            with _capture(root):
                pass
    _run(root)


class Stopped(Exception):
    pass


def _stop(*_):
    raise Stopped


@pytest.mark.parametrize("after", ["import", "sanitize"])
def test_stop_after_staging_leaves_no_raw_copy_and_no_summary(root, after):
    source = root / "gate.log"
    source.write_bytes(RAW)
    with pytest.raises(Stopped):
        with _capture(root) as capture:
            capture.import_file(source)
            if after == "sanitize":
                capture.sanitize()
            _stop()
    assert not _spooled(root)
    assert not (root / "out.md").exists()
    assert source.read_bytes() == RAW
    with _capture(root) as capture:
        assert capture.orphan is None


def test_stop_after_the_raw_copy_is_published_leaves_it_whole(root, monkeypatch):
    real = os.link

    def link_then_stop(*args):
        real(*args)
        _stop()

    monkeypatch.setattr(spool.os, "link", link_then_stop)
    with pytest.raises((Stopped, OSError)):
        _run(root)
    (copy,) = _spooled(root)
    assert copy.read_bytes() == RAW
    assert not (root / "out.md").exists()


def test_raw_copy_without_a_summary_is_recovered_as_interrupted(root):
    first = _run(root, exit_code=0, result="pass")
    with _capture(root) as capture:
        orphan = capture.orphan
    assert (orphan.path, orphan.sha256) == (first.path, first.sha256)
    assert (orphan.result, orphan.complete, orphan.exit_code) == (
        "interrupted",
        False,
        None,
    )
    _summarize(root, orphan)
    with _capture(root) as capture:
        assert capture.orphan is None
    with pytest.raises(SpoolError, match="E-EVIDENCE-CONFLICT"):
        _run(root)  # no rerun under this identity


def test_two_orphans_of_one_identity_conflict(root):
    first = _run(root)
    record = (root / first.path).parent / (
        f".{IDENTITY.key()}.{Path(first.path).name}.json"
    )
    other = first.path.replace("/t1-", "/t2-")
    (root / other).write_bytes(RAW)
    record.with_name(record.name.replace(".t1-", ".t2-")).write_text(
        record.read_text().replace(first.path, other)
    )
    with pytest.raises(SpoolError, match="E-EVIDENCE-CONFLICT"):
        with _capture(root):
            pass
    assert not (root / "out.md").exists()


def test_argv_is_redacted_in_the_record(root):
    token = "gh" + "p_" + "a" * 36
    record = _run(root, argv=("curl", "-H", token))
    assert record.argv == ("curl", "-H", "[redacted:github-token]")
    for path in (root / ".dev/evidence").rglob("*"):
        assert path.is_dir() or token.encode() not in path.read_bytes()


def _throwaway(root, identity=IDENTITY):
    return Capture(root, identity, stem="t1", out=root / "t1.md", throwaway=True)


def _hidden(root) -> list[str]:
    folder = root / ".dev/evidence/TASK-1"
    return sorted(p.name for p in folder.glob(".*") if p.is_file())


def test_a_throwaway_run_that_published_leaves_no_record_and_no_lock(root):
    with _throwaway(root) as spool:
        with spool.open_staging() as handle:
            handle.write(RAW)
        record = spool.publish(argv=ARGV, exit_code=0, result="pass")
        assert _hidden(root)  # both exist until the summary is written
        _summarize(root, record)
        spool.forget(record)
    assert _hidden(root) == []
    assert (root / record.path).exists()


def test_a_throwaway_run_that_published_nothing_leaves_no_lock(root):
    with pytest.raises(RuntimeError), _throwaway(root):
        raise RuntimeError("the command never ran")
    assert _hidden(root) == []


def test_a_throwaway_run_whose_summary_was_not_written_keeps_its_record(root):
    with _throwaway(root) as spool:
        with spool.open_staging() as handle:
            handle.write(RAW)
        spool.publish(argv=ARGV, exit_code=0, result="pass")
    assert any(name.endswith(".json") for name in _hidden(root))
