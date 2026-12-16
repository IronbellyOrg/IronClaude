"""Task 1 of issue 1399: the standing record, creation marker and state file store."""

from __future__ import annotations

import os
import stat
import threading
from datetime import datetime, timezone

import pytest

from superclaude.cli.coord_standing import store

NOW = datetime(2026, 12, 15, 12, 0, 0, tzinfo=timezone.utc)
LATER = datetime(2026, 12, 16, 13, 0, 0, tzinfo=timezone.utc)
needs_user = pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file modes")


def _snapshot(path):
    return {p.name: p.read_bytes() for p in path.iterdir() if p.is_file()}


def test_file_names_are_pinned(tmp_path):
    assert store.record_path("Repo", tmp_path) == tmp_path / "standing-Repo.record.json"
    assert store.marker_path("Repo", tmp_path) == tmp_path / "standing-Repo.marker"
    assert store.state_path("Repo", tmp_path) == tmp_path / "standing-Repo.state.json"


@pytest.mark.parametrize("bad", ["", "../x", "a/b", ".hidden", "a b", "x" * 80])
def test_a_repo_name_that_could_leave_the_folder_is_refused(tmp_path, bad):
    with pytest.raises(store.StandingUsageError):
        store.record_path(bad, tmp_path)


def test_default_state_dir_is_under_home(monkeypatch, tmp_path):
    monkeypatch.setenv("HOME", str(tmp_path))
    assert store.default_state_dir() == tmp_path / ".aidev" / "coordinator-ensure"


def test_first_marker_succeeds_and_second_reports_spent(tmp_path):
    assert store.marker_spent("Repo", tmp_path) is False
    assert store.try_create_marker("Repo", tmp_path, NOW) is True
    assert store.marker_spent("Repo", tmp_path) is True
    assert store.try_create_marker("Repo", tmp_path, NOW) is False


def test_two_concurrent_creations_have_exactly_one_winner(tmp_path):
    results: list[bool] = []
    barrier = threading.Barrier(8)

    def go():
        barrier.wait()
        results.append(store.try_create_marker("Repo", tmp_path))

    threads = [threading.Thread(target=go) for _ in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert sorted(results) == [False] * 7 + [True]


def test_marker_is_private(tmp_path):
    store.try_create_marker("Repo", tmp_path)
    assert stat.S_IMODE(store.marker_path("Repo", tmp_path).stat().st_mode) == 0o600


def test_record_round_trip_and_private_mode(tmp_path):
    assert store.read_record("Repo", tmp_path) is None
    written = store.write_record("Repo", "sess-1", "person", tmp_path, NOW)
    got = store.read_record("Repo", tmp_path)
    assert got == written
    assert got["session_id"] == "sess-1" and got["started_by"] == "person"
    assert got["recorded_at"] == "2026-12-15T12:00:00Z"
    path = store.record_path("Repo", tmp_path)
    assert stat.S_IMODE(path.stat().st_mode) == 0o600


def test_state_times_round_trip_private_and_null(tmp_path):
    assert store.read_times("Repo", tmp_path) == (None, None)
    store.write_times("Repo", NOW, LATER, tmp_path)
    assert store.read_times("Repo", tmp_path) == (NOW, LATER)
    assert stat.S_IMODE(store.state_path("Repo", tmp_path).stat().st_mode) == 0o600
    store.write_times("Repo", None, None, tmp_path)
    assert store.read_times("Repo", tmp_path) == (None, None)


def test_state_dir_is_private_when_created(tmp_path):
    target = tmp_path / "new"
    store.write_record("Repo", "s", "p", target)
    assert stat.S_IMODE(target.stat().st_mode) == 0o700


@pytest.mark.parametrize(
    "body",
    [
        b"{not json",
        b"[]",
        b'{"schema": "other/9"}',
        b'{"schema": "coordinator-standing-record/1"}',
        b'{"schema": "coordinator-standing-record/1", "session_id": "s", "started_by": "p", "recorded_at": "x"}',
        b"\xff\xfe",
    ],
)
def test_a_corrupt_record_raises_and_changes_nothing(tmp_path, body):
    path = store.record_path("Repo", tmp_path)
    path.write_bytes(body)
    before = _snapshot(tmp_path)
    with pytest.raises(store.StandingStateError):
        store.read_record("Repo", tmp_path)
    assert _snapshot(tmp_path) == before


@pytest.mark.parametrize(
    "body",
    [
        b"nope",
        b"[1]",
        b'{"schema": "wrong"}',
        b'{"schema": "coordinator-standing-state/1", "waiting_since": "yesterday", "last_alert": null}',
    ],
)
def test_an_unparseable_state_file_raises_and_changes_nothing(tmp_path, body):
    store.state_path("Repo", tmp_path).write_bytes(body)
    before = _snapshot(tmp_path)
    with pytest.raises(store.StandingStateError):
        store.read_times("Repo", tmp_path)
    assert _snapshot(tmp_path) == before


def test_a_marker_that_is_a_directory_raises(tmp_path):
    store.marker_path("Repo", tmp_path).mkdir()
    with pytest.raises(store.StandingStateError):
        store.marker_spent("Repo", tmp_path)
    assert (
        store.try_create_marker("Repo", tmp_path) is False
    )  # exclusive create still never overwrites


@needs_user
def test_an_unreadable_state_directory_raises_and_changes_nothing(tmp_path):
    folder = tmp_path / "state"
    folder.mkdir()
    store.write_record("Repo", "s", "p", folder, NOW)
    store.write_times("Repo", NOW, None, folder)
    before = _snapshot(folder)
    folder.chmod(0)
    try:
        for call in (
            lambda: store.read_record("Repo", folder),
            lambda: store.read_times("Repo", folder),
            lambda: store.marker_spent("Repo", folder),
        ):
            with pytest.raises(store.StandingStateError):
                call()
    finally:
        folder.chmod(0o700)
    assert _snapshot(folder) == before


@needs_user
def test_an_unwritable_state_directory_raises(tmp_path):
    folder = tmp_path / "state"
    folder.mkdir()
    folder.chmod(0o500)
    try:
        with pytest.raises(store.StandingStateError):
            store.write_record("Repo", "s", "p", folder)
        with pytest.raises(store.StandingStateError):
            store.try_create_marker("Repo", folder)
        with pytest.raises(store.StandingStateError):
            store.write_times("Repo", NOW, None, folder)
    finally:
        folder.chmod(0o700)


def test_a_forced_failure_leaves_no_temp_file_and_the_old_file(tmp_path, monkeypatch):
    store.write_record("Repo", "old", "p", tmp_path, NOW)
    before = _snapshot(tmp_path)

    def boom(*_a, **_k):
        raise OSError("disk full")

    monkeypatch.setattr(os, "replace", boom)
    with pytest.raises(store.StandingStateError):
        store.write_record("Repo", "new", "p", tmp_path, LATER)
    with pytest.raises(store.StandingStateError):
        store.write_times("Repo", NOW, None, tmp_path)
    assert not [p for p in tmp_path.iterdir() if ".tmp" in p.name]
    assert _snapshot(tmp_path) == before


def test_removing_the_record_keeps_marker_and_state(tmp_path):
    store.write_record("Repo", "s", "p", tmp_path, NOW)
    store.try_create_marker("Repo", tmp_path)
    store.write_times("Repo", NOW, None, tmp_path)
    assert store.remove_record("Repo", tmp_path) is True
    assert store.read_record("Repo", tmp_path) is None
    assert store.marker_spent("Repo", tmp_path) is True
    assert store.read_times("Repo", tmp_path) == (NOW, None)
    assert store.remove_record("Repo", tmp_path) is False


def test_removing_the_marker_keeps_record_and_state(tmp_path):
    store.write_record("Repo", "s", "p", tmp_path, NOW)
    store.try_create_marker("Repo", tmp_path)
    store.write_times("Repo", NOW, None, tmp_path)
    assert store.remove_marker("Repo", tmp_path) is True
    assert store.marker_spent("Repo", tmp_path) is False
    assert store.read_record("Repo", tmp_path)["session_id"] == "s"
    assert store.read_times("Repo", tmp_path) == (NOW, None)
    assert store.remove_marker("Repo", tmp_path) is False


def test_repos_do_not_share_files(tmp_path):
    store.write_record("A", "sa", "p", tmp_path, NOW)
    store.try_create_marker("A", tmp_path)
    assert store.read_record("B", tmp_path) is None
    assert store.marker_spent("B", tmp_path) is False
