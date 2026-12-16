"""Task 8 of issue 1399: the person-run ``record`` and ``clear`` commands and the shared lock."""

from __future__ import annotations

import fcntl
import json
from datetime import datetime, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.coord_standing import commands, store

REPO = "IronClaude"
COORD = "/home/coder/workspaces/worktrees/IronClaude/Coordinator"
WID = f"repo1::{COORD}"
FOLDER = "-home-coder-workspaces-worktrees-IronClaude-Coordinator"
NOW = datetime(2026, 12, 15, 12, 0, 0, tzinfo=timezone.utc)


class Lab:
    def __init__(self, root: Path):
        self.root = root
        self.tabs, self.projects, self.state = (
            root / "tabs",
            root / "projects",
            root / "state",
        )
        self.terminals = root / "terminals.json"
        for p in (self.tabs, self.projects / FOLDER, self.state):
            p.mkdir(parents=True)
        self.rows: list[dict] = []
        self.flush()

    def flush(self):
        self.terminals.write_text(
            json.dumps({"ok": True, "result": {"terminals": self.rows}})
        )

    def terminal(self, handle, title="COORD-IronClaude"):
        self.rows.append(
            {
                "handle": handle,
                "title": title,
                "connected": True,
                "agentIdentity": "claude",
                "worktreeId": WID,
                "worktreePath": COORD,
            }
        )
        self.flush()

    def tab(self, session, handle):
        (self.tabs / f"p-{session}").write_text(f"{session}\n{COORD}\n{handle}\n")

    def conversation(self, session):
        (self.projects / FOLDER / f"{session}.jsonl").write_text("{}\n")

    def run(self, *args):
        return CliRunner().invoke(
            commands.coordinator_standing_group, [str(a) for a in args]
        )

    def record(self, *extra):
        return self.run(
            "record",
            "--repo",
            REPO,
            "--state-dir",
            self.state,
            "--projects-dir",
            self.projects,
            *extra,
        )

    def clear(self, *extra):
        return self.run("clear", "--repo", REPO, "--state-dir", self.state, *extra)

    def decide(self):
        out = self.run(
            "decide",
            "--repo",
            REPO,
            "--worktree-path",
            COORD,
            "--worktree-id",
            WID,
            "--terminals-json",
            self.terminals,
            "--state-dir",
            self.state,
            "--tab-records-dir",
            self.tabs,
            "--projects-dir",
            self.projects,
        )
        assert out.exit_code == 0, out.output
        return json.loads(out.stdout)

    def files(self):
        return sorted(p.name for p in self.state.iterdir())


@pytest.fixture
def lab(tmp_path, monkeypatch):
    monkeypatch.setenv(
        "HOME", str(tmp_path / "home")
    )  # the lock file lives under $HOME/.aidev
    return Lab(tmp_path)


def hold_script_lock(tmp_path):
    lock = tmp_path / "home" / ".aidev" / "coordinator-ensure.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    handle = open(lock, "a")
    fcntl.flock(handle, fcntl.LOCK_EX)
    return handle


def test_record_without_a_saved_conversation_exits_2_and_writes_nothing(lab):
    result = lab.record("--session", "sess-x")
    assert result.exit_code == 2
    assert "--force" in result.output
    assert lab.files() == []


def test_record_with_force_writes_even_without_a_conversation(lab):
    assert lab.record("--session", "sess-x", "--force").exit_code == 0
    assert store.read_record(REPO, lab.state)["session_id"] == "sess-x"
    assert store.read_record(REPO, lab.state)["started_by"] == "person"


def test_record_with_a_saved_conversation_writes_the_record(lab):
    lab.conversation("sess-x")
    result = lab.record("--session", "sess-x")
    assert result.exit_code == 0, result.output
    assert json.loads(result.stdout)["recorded"] == "sess-x"
    assert store.read_record(REPO, lab.state)["session_id"] == "sess-x"


def test_record_with_an_unreadable_projects_folder_refuses_unless_forced(lab):
    (lab.root / "projects" / FOLDER / "sess-x.jsonl").write_text("{}")
    broken = lab.root / "projects-file"
    broken.write_text("not a folder")
    refused = lab.run(
        "record",
        "--repo",
        REPO,
        "--session",
        "sess-x",
        "--state-dir",
        lab.state,
        "--projects-dir",
        broken,
    )
    assert refused.exit_code == 2 and lab.files() == []


@pytest.mark.parametrize("bad", ["a b", "../x", "x;y", "é"])
def test_record_refuses_a_session_id_that_is_not_plain(lab, bad):
    assert lab.record("--session", bad, "--force").exit_code == 2
    assert lab.files() == []


def test_record_in_the_restart_owner_step(lab):
    lab.conversation("owner-chosen-session")
    result = lab.run(
        "record",
        "--repo",
        "IronClaude",
        "--session",
        "owner-chosen-session",
        "--state-dir",
        lab.state,
        "--projects-dir",
        lab.projects,
    )
    assert result.exit_code == 0, result.output


def test_clear_record_leaves_the_marker_and_clear_marker_leaves_the_record(lab):
    store.write_record(REPO, "s", "person", lab.state, NOW)
    store.try_create_marker(REPO, lab.state, NOW)
    assert json.loads(lab.clear("--record").stdout)["removed"] == {
        "record": True,
        "marker": False,
    }
    assert not store.record_path(REPO, lab.state).exists()
    assert store.marker_path(REPO, lab.state).exists()
    store.write_record(REPO, "s", "person", lab.state, NOW)
    assert json.loads(lab.clear("--marker").stdout)["removed"] == {
        "record": False,
        "marker": True,
    }
    assert store.record_path(REPO, lab.state).exists()
    assert not store.marker_path(REPO, lab.state).exists()


def test_clear_with_neither_option_is_a_usage_error_and_removes_nothing(lab):
    store.write_record(REPO, "s", "person", lab.state, NOW)
    store.try_create_marker(REPO, lab.state, NOW)
    before = lab.files()
    assert lab.clear().exit_code == 2
    assert lab.files() == before


def test_clear_never_removes_the_state_file(lab):
    store.write_times(REPO, NOW, None, lab.state)
    store.write_record(REPO, "s", "person", lab.state, NOW)
    lab.clear("--record", "--marker")
    assert lab.files() == [f"standing-{REPO}.state.json"]


def test_a_busy_lock_exits_5_and_changes_nothing(lab, tmp_path, monkeypatch):
    monkeypatch.setattr(commands, "LOCK_TIMEOUT_SECONDS", 0.2)
    store.write_record(REPO, "s", "person", lab.state, NOW)
    store.try_create_marker(REPO, lab.state, NOW)
    before = lab.files()
    handle = hold_script_lock(tmp_path)
    try:
        lab.conversation("sess-x")
        for result in (
            lab.record("--session", "sess-x"),
            lab.clear("--record", "--marker"),
        ):
            assert result.exit_code == 5
            assert "busy, retry" in result.output
    finally:
        handle.close()
    assert lab.files() == before
    assert store.read_record(REPO, lab.state)["session_id"] == "s"


def test_decide_and_begin_create_work_while_the_lock_is_held(lab, tmp_path):
    handle = hold_script_lock(tmp_path)
    try:
        assert lab.decide()["answer"] == "create"
        assert (
            lab.run("begin-create", "--repo", REPO, "--state-dir", lab.state).exit_code
            == 0
        )
    finally:
        handle.close()


def test_a_spent_marker_stays_until_a_person_clears_it(lab):
    store.try_create_marker(
        REPO, lab.state, NOW
    )  # begin-create ran and the launch failed
    assert (lab.decide()["answer"], lab.decide()["reason"]) == ("wait", "marker-spent")
    assert (lab.decide()["answer"], lab.decide()["reason"]) == ("wait", "marker-spent")
    assert lab.clear("--marker").exit_code == 0
    assert lab.decide()["answer"] == "create"


def test_the_clear_case_waits_until_the_new_session_id_is_recorded(lab):
    lab.terminal("t1")
    lab.tab("sess-new", "t1")  # /clear moved the standing tab to a new session id
    lab.conversation("sess-new")
    store.write_record(REPO, "sess-old", "person", lab.state, NOW)
    got = lab.decide()
    assert (got["answer"], got["reason"]) == ("wait", "session-id-changed")
    assert lab.record("--session", "sess-new").exit_code == 0
    got = lab.decide()
    assert (got["answer"], got["reason"], got["session"]) == (
        "keep",
        "standing-connected",
        "sess-new",
    )


def test_neither_command_closes_a_tab_or_launches_a_session():
    import inspect

    source = inspect.getsource(commands)
    for forbidden in ("subprocess", "os.system", "Popen", "terminal close"):
        assert forbidden not in source
