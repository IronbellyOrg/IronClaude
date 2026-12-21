"""``_trim_history`` never removes a report that git tracks (issue 1278).

The sweep folder ``.dev/sweeps/`` can hold timestamped reports a person committed. The history
trim used to delete every old report by name and age. It now asks git, once, which names are
tracked and skips those; if git cannot answer, nothing more is removed. Git is faked here
(``patch_git``); ``test_trim_tracked_real_git.py`` repeats the main case with real git.
"""

from __future__ import annotations

import os
from pathlib import Path

from superclaude.cli.sweep import commands, probes

OLD = "20200101-000000"
OLDER_STILL = "20190101-000000"
NEWEST = "20200101-000200"
MIDDLE = "20200101-000100"
PREFIX = "[sweep publish] could not remove old report:"


def stamped(folder: Path, stamp: str, *extensions: str) -> list[Path]:
    paths = [folder / f"{stamp}-sweep.{ext}" for ext in extensions]
    for path in paths:
        path.write_text("{}")
    return paths


def listing(*paths: Path) -> bytes:
    """What ``git ls-files -z`` prints for these names, run inside their folder."""
    return b"".join(p.name.encode() + b"\0" for p in paths)


def trim(folder: Path, now, **kwargs):
    return commands._trim_history(
        folder, now, commands.HISTORY_RETENTION_SECONDS, **kwargs
    )


def test_an_old_tracked_report_survives_and_an_old_untracked_one_is_removed(
    tmp_path, patch_git, fixed_now
):
    tracked = stamped(tmp_path, OLD, "md", "json")
    untracked = stamped(tmp_path, OLDER_STILL, "md", "json")
    patch_git.respond_inspect(tmp_path, "ls-files", listing(*tracked))

    notes = trim(tmp_path, fixed_now)

    assert notes == ()
    assert all(p.exists() for p in tracked)
    assert not any(p.exists() for p in untracked)


def test_an_old_untracked_report_is_still_removed_when_git_tracks_nothing(
    tmp_path, patch_git, fixed_now
):
    pair = stamped(tmp_path, OLD, "md", "json")  # the fake answers an empty listing

    assert trim(tmp_path, fixed_now) == ()

    assert not any(p.exists() for p in pair)


def test_a_failed_tracked_list_removes_nothing_and_returns_one_line(
    tmp_path, patch_git, fixed_now
):
    old = stamped(tmp_path, OLD, "md", "json") + stamped(tmp_path, OLDER_STILL, "md")
    patch_git.respond_inspect(
        tmp_path, "ls-files", probes.GitCallFailed("git exited 128: not a repository")
    )

    notes = trim(tmp_path, fixed_now)

    assert len(notes) == 1
    assert notes[0].startswith(PREFIX)
    assert "not a repository" in notes[0]
    assert all(p.exists() for p in old)


def test_the_tracked_list_is_read_once_in_the_sweep_folder_with_the_allowed_call(
    tmp_path, patch_git, fixed_now
):
    stamped(tmp_path, OLD, "md", "json")
    stamped(tmp_path, OLDER_STILL, "md", "json")

    trim(tmp_path, fixed_now)

    (call,) = patch_git.precheck_calls
    assert call["args"] == ("ls-files", "-z")
    assert call["cwd"] == tmp_path
    assert patch_git.calls == []  # no status call


def test_no_git_call_is_made_when_nothing_is_old(tmp_path, patch_git, fixed_now):
    stamped(tmp_path, "20261108-115900", "md", "json")  # one minute before fixed_now
    (tmp_path / "latest.json").write_text("{}")
    (tmp_path / "notes.txt").write_text("not a report")

    assert trim(tmp_path, fixed_now) == ()

    assert patch_git.precheck_calls == []
    assert patch_git.calls == []


def test_no_git_call_is_made_for_an_empty_folder(tmp_path, patch_git, fixed_now):
    assert trim(tmp_path, fixed_now) == ()

    assert patch_git.precheck_calls == []


def test_keep_newest_and_a_tracked_name_work_together(tmp_path, patch_git, fixed_now):
    tracked = stamped(tmp_path, OLDER_STILL, "md", "json")
    middle = stamped(tmp_path, MIDDLE, "md", "json")
    newest = stamped(tmp_path, NEWEST, "md", "json")
    patch_git.respond_inspect(tmp_path, "ls-files", listing(*tracked))

    notes = trim(tmp_path, fixed_now, keep_newest=True)

    assert notes == ()
    assert all(p.exists() for p in tracked)  # tracked: kept
    assert not any(p.exists() for p in middle)  # old and untracked: removed
    assert all(p.exists() for p in newest)  # the newest pair: kept


def test_a_tracked_stale_latest_temp_file_is_not_removed(
    tmp_path, patch_git, fixed_now
):
    temp = tmp_path / ".latest.json.123.456.tmp"
    temp.write_text("{}")
    os.utime(temp, (1_000_000_000, 1_000_000_000))  # 2001: far older than the retention
    patch_git.respond_inspect(tmp_path, "ls-files", listing(temp))

    assert trim(tmp_path, fixed_now) == ()

    assert temp.exists()
