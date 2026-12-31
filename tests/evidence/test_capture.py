"""``superclaude evidence capture``."""

from __future__ import annotations

import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

from superclaude.cli.evidence import cli
from superclaude.cli.evidence.spool import Capture

from .cli_repo import CLI

PKG = ".dev/tasks/to-do/pkg"
OUT = f"{PKG}/artifacts/t1.md"


def _capture(repo, *argv, kind="command", out=OUT, extra=()):
    return repo.run(
        "capture",
        "--kind",
        kind,
        "--out",
        out,
        "--owner",
        "pkg",
        *extra,
        *(("--", *argv) if argv else ()),
    )


def _nothing_written(repo, out=OUT):
    assert not (repo.path / out).exists()
    assert not repo.spooled() and not repo.staging()


def test_a_failing_command_exits_with_its_code_and_is_recorded(repo):
    result = _capture(repo, "false")
    assert result.exit_code == 1, result.output
    text = (repo.path / OUT).read_text()
    assert "argv: false\nexit code: 1\nresult: fail\n" in text
    (raw,) = repo.spooled()
    assert f"raw: {raw.relative_to(repo.path)} sha256=" in text


def test_both_streams_reach_the_spool_and_the_code_is_passed_on(repo):
    result = _capture(repo, "sh", "-c", "echo one; echo two >&2; exit 3")
    assert result.exit_code == 3, result.output
    (raw,) = repo.spooled()
    assert raw.read_bytes() == b"one\ntwo\n"
    assert not repo.staging()


def test_paths_with_spaces_and_odd_bytes(repo):
    out = os.fsdecode(b".dev/tasks/to-do/pkg/artifacts/a b\xff.md")
    result = _capture(repo, "echo", "a b", out=out)
    assert result.exit_code == 0, result.output
    assert b"argv: echo 'a b'\n" in (repo.path / out).read_bytes()


def test_the_folder_of_out_is_made_and_out_may_not_be_a_folder(repo):
    assert _capture(repo, "true", out="new/deep/s.md").exit_code == 0
    assert (repo.path / "new/deep/s.md").is_file()
    result = _capture(repo, "touch", "ran", out="new")
    assert result.exit_code == 1
    assert result.output.startswith("E-EVIDENCE-CAPTURE --out is a folder")
    assert not (repo.path / "ran").exists()


def test_no_token_reaches_the_summary_the_spool_or_the_argv_line(repo):
    token = "gh" + "p_" + "a1B2" * 8
    result = _capture(repo, "echo", token)
    assert result.exit_code == 0, result.output
    (raw,) = repo.spooled()
    text = (repo.path / OUT).read_text()
    assert token not in raw.read_text() + text + result.output
    assert "argv: echo '[redacted:github-token]'" in text


def test_a_spool_write_failure_writes_no_summary(repo, monkeypatch):
    monkeypatch.setattr(
        Capture, "open_staging", lambda self: open("/dev/full", "wb", buffering=0)
    )
    result = _capture(repo, "echo", "ran")  # the command itself exits zero
    assert result.exit_code == 1
    assert result.output.startswith("E-EVIDENCE-CAPTURE ")
    assert "No space left" in result.output
    _nothing_written(repo)


@pytest.mark.parametrize("name", ["missing-program-xyz", "./plain-file"])
def test_a_command_that_cannot_start_writes_nothing(repo, name):
    repo.write("plain-file", "not a program\n")
    result = _capture(repo, name)
    assert result.exit_code in (126, 127)
    assert result.output.startswith(f"E-EVIDENCE-CAPTURE cannot start {name}")
    _nothing_written(repo)


def test_a_command_killed_by_a_signal_is_interrupted(repo):
    result = _capture(repo, "sh", "-c", "echo part; kill -TERM $$")
    assert result.exit_code == 128 + signal.SIGTERM
    text = (repo.path / OUT).read_text()
    assert "exit code: -15\nresult: interrupted\ncomplete: no\n" in text


@pytest.mark.parametrize("number", [signal.SIGINT, signal.SIGTERM, signal.SIGHUP])
def test_a_signal_during_the_run_leaves_nothing_behind(repo, number):
    old = repo.write(OUT, "old summary\n")
    process = subprocess.Popen(
        [*CLI, "evidence", "capture", "--kind", "command", "--out", OUT]
        + ["--owner", "pkg", "--", "sh", "-c", "echo part; exec sleep 30"],
        stderr=subprocess.PIPE,
    )
    deadline = time.monotonic() + 20
    while not repo.staging() and time.monotonic() < deadline:
        time.sleep(0.02)
    time.sleep(0.2)  # the command has started
    process.send_signal(number)
    _, error = process.communicate(timeout=20)
    assert process.returncode == 128 + number, error
    assert error.startswith(b"E-EVIDENCE-CAPTURE stopped by signal")
    assert old.read_text() == "old summary\n"
    assert not repo.spooled() and not repo.staging()
    assert [p.name for p in old.parent.iterdir()] == ["t1.md"]


@pytest.mark.parametrize("when", ["before", "after"])
def test_out_is_the_old_file_or_the_whole_new_one(repo, monkeypatch, when):
    out = repo.write(OUT, "old summary\n")
    real = os.replace

    def replace(source, target):
        if Path(target) != out:
            return real(source, target)
        if when == "after":
            real(source, target)
        raise OSError("stopped")

    monkeypatch.setattr(os, "replace", replace)
    result = _capture(repo, "echo", "new")
    assert result.exit_code == 1
    assert "stopped; the sanitized raw copy is at .dev/evidence/pkg/" in result.output
    text = out.read_text()
    if when == "before":
        assert text == "old summary\n"
    else:
        assert text.startswith("argv: echo new\n") and "\nraw: .dev/evidence/" in text
        assert text.endswith("\nnew\n")  # down to the last kept line
    assert [p.name for p in out.parent.iterdir()] == ["t1.md"]
    assert len(repo.spooled()) == 1


def test_keep_first_keeps_the_launch_lines_above_the_header(repo):
    repo.write(OUT, "LC-1 result: works\nargv: make x\nold line three\n")
    result = _capture(repo, "true", extra=("--keep-first", "2"))
    assert result.exit_code == 0, result.output
    lines = (repo.path / OUT).read_text().splitlines()
    assert lines[:4] == ["LC-1 result: works", "argv: make x", "argv: true"] + [
        "exit code: 0"
    ]
    assert "old line three" not in lines


def test_keep_first_without_those_lines_runs_nothing(repo):
    repo.write(OUT, "only one\n")
    result = _capture(repo, "touch", "ran", extra=("--keep-first", "2"))
    assert result.exit_code == 1
    assert "has 1 lines" in result.output
    assert not (repo.path / "ran").exists() and not repo.spooled()


def test_an_unknown_kind_exits_2_and_writes_nothing(repo):
    result = _capture(repo, "touch", "ran", kind="nope")
    assert result.exit_code == 2
    assert result.output == "E-EVIDENCE-CAPTURE unknown kind nope\n"
    assert not (repo.path / ".dev").exists() and not (repo.path / "ran").exists()


@pytest.mark.parametrize("extra, argv", [((), ()), (("--from", "x"), ("true",))])
def test_from_and_a_command_exclude_each_other(repo, extra, argv):
    result = _capture(repo, *argv, extra=extra)
    assert result.exit_code == 2
    assert not (repo.path / ".dev").exists()


# --- identity -------------------------------------------------------------------


def test_every_run_is_a_new_one_unless_an_attempt_is_named(repo):
    assert _capture(repo, "echo", "a").exit_code == 0
    assert _capture(repo, "echo", "b").exit_code == 0
    assert len(repo.spooled()) == 2


def test_a_named_attempt_reuses_the_first_record_or_conflicts(repo):
    named = ("--task-start", "abc", "--attempt", "1")
    assert _capture(repo, "cat", "data", extra=named).exit_code == 1  # no such file
    repo.write("data", "one\n")
    other = ".dev/tasks/to-do/pkg/artifacts/t2.md"
    assert _capture(repo, "cat", "data", out=other, extra=named).exit_code == 0
    first = (repo.path / other).read_bytes()
    assert _capture(repo, "cat", "data", out=other, extra=named).exit_code == 0
    assert (repo.path / other).read_bytes() == first
    repo.write("data", "two\n")
    result = _capture(repo, "cat", "data", out=other, extra=named)
    assert result.exit_code == 1 and "E-EVIDENCE-CONFLICT" in result.output
    assert (repo.path / other).read_bytes() == first


def test_a_run_that_left_no_summary_is_not_run_again(repo, monkeypatch):
    named = ("--attempt", "1")
    monkeypatch.setattr(cli, "_swap", lambda *_: (_ for _ in ()).throw(OSError("x")))
    assert _capture(repo, "echo", "a", extra=named).exit_code == 1
    monkeypatch.undo()
    monkeypatch.chdir(repo.path)
    monkeypatch.setenv("HOME", str(repo.home))
    result = _capture(repo, "touch", "ran", extra=named)
    assert result.exit_code == 1 and "ran nothing" in result.output
    text = (repo.path / OUT).read_text()
    assert "argv: echo a\nexit code: none\nresult: interrupted\ncomplete: no\n" in text
    assert not (repo.path / "ran").exists()


# --- --from ---------------------------------------------------------------------


def _move(repo, source, out=OUT, kind="command"):
    return _capture(repo, kind=kind, out=out, extra=("--from", source))


def test_from_moves_the_file_in_and_says_no_command_ran(repo):
    source = repo.write(f"{PKG}/artifacts/t1.log", "a\nb\n")
    result = _move(repo, f"{PKG}/artifacts/t1.log")
    assert result.exit_code == 0, result.output
    assert not source.exists()
    (raw,) = repo.spooled()
    assert raw.read_bytes() == b"a\nb\n"
    text = (repo.path / OUT).read_text()
    assert "argv: (none)\nexit code: none\nresult: not-run\n" in text


def test_from_puts_the_file_back_when_the_capture_fails(repo, monkeypatch):
    source = repo.write(f"{PKG}/artifacts/t1.log", "a\n")

    def broken(*_args, **_kwargs):
        raise OSError("summarizer failed")

    monkeypatch.setattr(cli, "summarize", broken)
    assert _move(repo, str(source)).exit_code == 1
    assert source.read_text() == "a\n"
    _nothing_written(repo)


@pytest.mark.parametrize("made", ["missing", "link", "folder"])
def test_from_refuses_what_is_not_a_regular_file(repo, made):
    if made == "link":
        repo.write("real", "a\n")
        (repo.path / "source").symlink_to("real")
    elif made == "folder":
        (repo.path / "source").mkdir()
    result = _move(repo, "source")
    assert result.exit_code == 1 and result.output.startswith("E-EVIDENCE-CAPTURE ")
    _nothing_written(repo)


def test_from_refuses_a_path_through_a_symlinked_folder(repo):
    source = repo.write("real/t1.log", "a\n")
    (repo.path / "link").symlink_to("real")
    result = _move(repo, "link/t1.log")
    assert result.exit_code == 1 and "symlink" in result.output
    assert source.read_text() == "a\n"
    _nothing_written(repo)


LOG = f"{PKG}/artifacts/t1.log"


@pytest.mark.parametrize(
    "record, line",
    [
        ("progress.md", "T1: complete evidence=T1.AC1@./artifacts/t1.log:3 x=y"),
        ("progress.md", "T1: complete evidence=a.py:1,notes@artifacts/t1.log:1-3"),
        ("artifacts/retries/T1_brief-3.md", f"see `{LOG}:12`"),
        ("artifacts/retries/T1/review-1.md", "F1.1 t1.log:4 is wrong"),
        ("artifacts/retries/T1/advice-3-a.md", "(../../t1.log:4)"),
        ("artifacts/retries/T1/notes.md", "{root}/" + LOG + ":1"),
        ("artifacts/re-review-3.md", ".dev/tasks/done/pkg/artifacts/t1.log:1"),
    ],
)
def test_from_refuses_a_cited_file(repo, record, line):
    source = repo.write(LOG, "a\n")
    repo.write(f"{PKG}/{record}", "x\n" + line.replace("{root}", str(repo.path)) + "\n")
    result = _move(repo, LOG)
    assert result.exit_code == 1
    assert f"cited-evidence: {source} is cited at {PKG}/{record}:2" in result.output
    assert source.read_text() == "a\n"
    _nothing_written(repo)


def test_from_refuses_a_cited_file_outside_the_repository(repo):
    outside = repo.path.parent / "job.log"
    outside.write_text("a\n")
    repo.write(f"{PKG}/artifacts/notes.md", f"see {outside}:1\n")
    result = _move(repo, str(outside))
    assert result.exit_code == 1 and "cited-evidence" in result.output
    assert outside.read_text() == "a\n"


def test_from_knows_a_ledger_of_any_name_by_its_header(repo):
    repo.write(".dev/implement/slug/progress.md", "nothing\n")
    repo.write(
        ".dev/implement/slug/my-run.md",
        "# implement ledger: source\nT1: evidence=out/job.log:1\n",
    )
    repo.write("out/job.log", "a\n")
    result = repo.run(
        *("capture", "--kind", "command", "--from", "out/job.log"),
        *("--out", "s.md", "--owner", "slug"),
    )
    assert result.exit_code == 1 and "cited-evidence" in result.output


@pytest.mark.parametrize(
    "record, line",
    [
        (f"{PKG}/progress.md", "files=artifacts/t1.log"),
        (f"{PKG}/artifacts/report.md", "see t1.log:3"),
        (f"{PKG}/progress.md", "evidence=other/t1.log:3,tests/t1.log:2,at1.log:3"),
        (f"{PKG}/artifacts/t2.md", "t1.log:3"),  # a summary is not a record
        (".dev/tasks/to-do/another/progress.md", "t1.log:3"),  # another owner
    ],
)
def test_from_moves_a_file_no_record_of_the_owner_cites(repo, record, line):
    repo.write(LOG, "a\n")
    repo.write(record, line + "\n")
    assert _move(repo, LOG).exit_code == 0


@pytest.mark.parametrize("owner", ["slug-1", "issue-7"])
def test_from_reads_the_run_folder_of_the_owner(repo, owner):
    folder = {"slug-1": ".dev/implement/slug-1", "issue-7": ".dev/issues/7"}[owner]
    repo.write(f"{folder}/notes.md", "job.log:9\n")
    repo.write("out/job.log", "a\n")
    result = repo.run(
        *("capture", "--kind", "command", "--from", "out/job.log"),
        *("--out", "s.md", "--owner", owner),
    )
    assert result.exit_code == 1 and "cited-evidence" in result.output


def test_the_command_line_imports_without_the_linux_only_parts():
    code = (
        "import pexpect, signal, subprocess, sys\n"  # these need fcntl themselves
        "sys.modules['fcntl'] = None\n"
        "del signal.SIGHUP\n"
        "import superclaude.cli.main\n"
    )
    done = subprocess.run([sys.executable, "-c", code], capture_output=True)
    assert done.returncode == 0, done.stderr


def test_outside_a_repository(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path.parent))
    done = subprocess.run(
        [sys.executable, *CLI[1:], "evidence", "capture", "--kind", "command"]
        + ["--out", "s.md", "--owner", "pkg", "--", "true"],
        capture_output=True,
    )
    assert done.returncode == 1
    assert done.stderr.startswith(b"E-EVIDENCE-CAPTURE git rev-parse failed")
    assert list(tmp_path.iterdir()) == []


def _hidden(repo) -> list[str]:
    folder = repo.path / ".dev/evidence/pkg"
    return sorted(p.name for p in folder.glob(".*") if p.is_file())


def test_only_a_named_attempt_keeps_its_record_and_lock(repo):
    assert _capture(repo, "echo", "a").exit_code == 0
    assert _hidden(repo) == [] and len(repo.spooled()) == 1
    named = ("--attempt", "1")
    assert _capture(repo, "echo", "b", extra=named).exit_code == 0
    assert sorted(name.rsplit(".", 1)[1] for name in _hidden(repo)) == ["json", "lock"]


def test_an_unnamed_run_whose_summary_failed_keeps_its_record(repo, monkeypatch):
    monkeypatch.setattr(cli, "_swap", lambda *_: (_ for _ in ()).throw(OSError("x")))
    assert _capture(repo, "echo", "a").exit_code == 1
    assert sorted(n.rsplit(".", 1)[1] for n in _hidden(repo)) == ["json", "lock"]
