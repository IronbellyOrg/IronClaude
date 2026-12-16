"""Task 6 of issue 1399: the waiting state and the 24-hour alert."""

from __future__ import annotations

import importlib
import json
import os
from datetime import datetime, timedelta, timezone

import pytest

from superclaude.cli.coord_standing import decide, store, waiting
from superclaude.cli.coord_standing.decide import Answer

REPO = "IronClaude"
T0 = datetime(2026, 12, 15, 8, 0, 0, tzinfo=timezone.utc)
HOUR = timedelta(hours=1)
WAIT = Answer("wait", "record-no-terminal")
AMBIGUOUS = Answer("ambiguous", "saved-evidence-blocks-create")
KEEP = Answer("keep", "standing-connected", "s1")
CREATE = Answer("create", "no-prior-session")
UNKNOWN = Answer("unknown", "unreadable-input")


def step(answer, state, when, env=None):
    return waiting.apply_alert(answer, REPO, state, when, env or {})


@pytest.mark.parametrize("held", [WAIT, AMBIGUOUS])
def test_the_alert_follows_the_bound_and_repeats_once_per_24_hours(tmp_path, held):
    assert step(held, tmp_path, T0).alert is False  # first run: waiting_since written
    assert step(held, tmp_path, T0 + 23 * HOUR).alert is False  # before the bound
    assert (
        step(held, tmp_path, T0 + 24 * HOUR).alert is False
    )  # at the bound: not yet exceeded
    first = step(held, tmp_path, T0 + 25 * HOUR)
    assert first.alert is True  # the first run after the bound
    assert (first.answer, first.reason) == (held.answer, held.reason)
    assert (
        step(held, tmp_path, T0 + 30 * HOUR).alert is False
    )  # within 24 h of last_alert
    assert step(held, tmp_path, T0 + 48 * HOUR).alert is False  # 23 h after the alert
    assert step(held, tmp_path, T0 + 49 * HOUR).alert is True  # 24 h after last_alert


def test_the_times_persist_across_a_new_process(tmp_path):
    step(WAIT, tmp_path, T0)
    since, last = store.read_times(REPO, tmp_path)
    assert (since, last) == (T0, None)
    importlib.reload(
        waiting
    )  # a re-created module object holds nothing: the file is the state
    assert waiting.apply_alert(WAIT, REPO, tmp_path, T0 + 25 * HOUR, {}).alert is True
    since, last = store.read_times(REPO, tmp_path)
    assert (since, last) == (T0, T0 + 25 * HOUR)
    on_disk = json.loads(store.state_path(REPO, tmp_path).read_text())
    assert on_disk["waiting_since"] == "2026-12-15T08:00:00Z"
    assert on_disk["last_alert"] == "2026-12-16T09:00:00Z"


@pytest.mark.parametrize("done", [KEEP, CREATE])
def test_keep_and_create_clear_both_times(tmp_path, done):
    step(WAIT, tmp_path, T0)
    step(WAIT, tmp_path, T0 + 25 * HOUR)
    assert store.read_times(REPO, tmp_path)[1] is not None
    got = step(done, tmp_path, T0 + 26 * HOUR)
    assert got.alert is False
    assert store.read_times(REPO, tmp_path) == (None, None)
    # waiting again starts a new count
    assert step(WAIT, tmp_path, T0 + 27 * HOUR).alert is False
    assert store.read_times(REPO, tmp_path) == (T0 + 27 * HOUR, None)


def test_keep_with_no_state_file_creates_none(tmp_path):
    step(KEEP, tmp_path, T0)
    assert list(tmp_path.iterdir()) == []


def test_unknown_neither_sets_nor_clears(tmp_path):
    assert step(UNKNOWN, tmp_path, T0).alert is False
    assert list(tmp_path.iterdir()) == []
    step(WAIT, tmp_path, T0)
    before = store.state_path(REPO, tmp_path).read_bytes()
    assert step(UNKNOWN, tmp_path, T0 + 99 * HOUR).alert is False
    assert store.state_path(REPO, tmp_path).read_bytes() == before


def test_a_failed_launch_waits_and_the_alert_follows_the_same_bound(tmp_path):
    state, tabs, projects = tmp_path / "state", tmp_path / "tabs", tmp_path / "projects"
    for p in (state, tabs, projects):
        p.mkdir()
    store.try_create_marker(REPO, state, T0)  # begin-create ran, the launch failed
    terminals = tmp_path / "terminals.json"
    terminals.write_text(json.dumps({"ok": True, "result": {"terminals": []}}))
    inputs = dict(
        worktree_path="/w/IronClaude/Coordinator",
        worktree_id="r::/w/IronClaude/Coordinator",
        terminals_json=terminals,
        state_dir=state,
        tab_records_dir=tabs,
        projects_dir=projects,
    )
    first = decide.answer(REPO, **inputs)
    assert (first.answer, first.reason) == ("wait", "marker-spent")
    assert waiting.apply_alert(first, REPO, state, T0, {}).alert is False
    again = decide.answer(REPO, **inputs)
    assert waiting.apply_alert(again, REPO, state, T0 + 25 * HOUR, {}).alert is True


def test_the_env_bound_moves_the_bound(tmp_path):
    env = {"COORD_WAIT_ALERT_SECS": "600"}
    step(WAIT, tmp_path, T0, env)
    assert step(WAIT, tmp_path, T0 + timedelta(seconds=600), env).alert is False
    assert step(WAIT, tmp_path, T0 + timedelta(seconds=601), env).alert is True


@pytest.mark.parametrize("bad", ["", "abc", "0", "-5", "1.5", " ", "1e3"])
def test_an_invalid_bound_falls_back_to_86400_and_does_not_crash(tmp_path, bad):
    env = {"COORD_WAIT_ALERT_SECS": bad}
    assert waiting.alert_bound(env) == timedelta(seconds=86400)
    step(WAIT, tmp_path, T0, env)
    assert step(WAIT, tmp_path, T0 + 23 * HOUR, env).alert is False
    assert step(WAIT, tmp_path, T0 + 25 * HOUR, env).alert is True


def test_the_bound_is_read_from_the_process_environment(tmp_path, monkeypatch):
    monkeypatch.setenv("COORD_WAIT_ALERT_SECS", "120")
    assert waiting.alert_bound() == timedelta(seconds=120)
    monkeypatch.delenv("COORD_WAIT_ALERT_SECS")
    assert waiting.alert_bound() == timedelta(seconds=86400)


def test_the_answer_functions_do_not_need_the_state_folder(tmp_path):
    state = tmp_path / "does-not-exist"
    terminals = tmp_path / "terminals.json"
    terminals.write_text(json.dumps({"ok": True, "result": {"terminals": []}}))
    got = decide.answer(
        REPO,
        worktree_path="/w/IronClaude/Coordinator",
        worktree_id="r::/w/IronClaude/Coordinator",
        terminals_json=terminals,
        state_dir=state,
        tab_records_dir=tmp_path / "tabs-none",
        projects_dir=tmp_path / "projects-none",
    )
    assert (got.answer, got.reason) == ("create", "no-prior-session")
    assert not state.exists()  # the alert step is the only writer of the state file


def test_an_unreadable_state_file_gives_no_alert_and_no_write(tmp_path):
    store.state_path(REPO, tmp_path).write_text("not json")
    before = store.state_path(REPO, tmp_path).read_bytes()
    assert step(WAIT, tmp_path, T0 + 99 * HOUR).alert is False
    assert step(KEEP, tmp_path, T0 + 99 * HOUR).alert is False
    assert store.state_path(REPO, tmp_path).read_bytes() == before


@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file modes")
def test_a_state_file_that_cannot_be_written_raises(tmp_path):
    tmp_path.chmod(0o500)
    try:
        with pytest.raises(store.StandingWriteError):
            waiting.apply_alert(WAIT, REPO, tmp_path, T0, {})
    finally:
        tmp_path.chmod(0o700)
