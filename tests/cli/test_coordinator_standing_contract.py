"""Task 7 of issue 1399: the ``decide`` and ``begin-create`` commands, their output and exit codes."""

from __future__ import annotations

import ast
import json
import os
from datetime import datetime, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.coord_standing import commands, decide, store

REPO = "IronClaude"
COORD = "/home/coder/workspaces/worktrees/IronClaude/Coordinator"
WID = f"repo1::{COORD}"
FOLDER = "-home-coder-workspaces-worktrees-IronClaude-Coordinator"
NOW = datetime(2026, 12, 15, 12, 0, 0, tzinfo=timezone.utc)
needs_user = pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file modes")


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

    def record(self, session="sess-r"):
        store.write_record(REPO, session, "person", self.state, NOW)

    def decide_args(self, *extra, missing=False):
        args = ["decide", "--repo", REPO, "--worktree-path", COORD]
        args += (
            ["--worktree-missing"]
            if missing
            else ["--worktree-id", WID, "--terminals-json", str(self.terminals)]
        )
        args += ["--state-dir", str(self.state), "--tab-records-dir", str(self.tabs)]
        args += ["--projects-dir", str(self.projects)]
        return [*args, *extra]

    def run(self, *args):
        return CliRunner().invoke(commands.coordinator_standing_group, list(args))

    def decide(self, *extra, missing=False):
        result = self.run(*self.decide_args(*extra, missing=missing))
        return result, (json.loads(result.stdout) if result.exit_code == 0 else None)


@pytest.fixture
def lab(tmp_path):
    return Lab(tmp_path)


# one scenario for every reason code the answer functions can give
def _standing(lab):
    lab.terminal("t1"), lab.tab("sess-r", "t1"), lab.record()


def _first_seen(lab):
    lab.terminal("t1"), lab.tab("s1", "t1")


def _record_idle(lab):
    lab.record()


def _unmatched_with_record(lab):
    lab.terminal("t1"), lab.record()


def _marker_spent(lab):
    store.try_create_marker(REPO, lab.state, NOW)


def _evidence(lab):
    (lab.projects / FOLDER / "old.jsonl").write_text("{}")


def _wrong_identity(lab):
    lab.terminal("t1", title="claim issue-1399"), lab.tab("s1", "t1")


def _no_match(lab):
    lab.terminal("t1")


def _id_changed(lab):
    lab.terminal("t1"), lab.tab("sess-new", "t1"), lab.record("sess-old")


def _garbage(lab):
    lab.terminals.write_text("{broken")


def _nothing(lab):
    pass


def _several(lab):
    lab.terminal("t1"), lab.tab("s1", "t1"), lab.terminal("t2"), lab.tab("s2", "t2")


def _missing_with_record(lab):
    lab.record()


SCENARIOS = [
    (_standing, False, ("keep", "standing-connected")),
    (_first_seen, False, ("keep", "first-seen-recorded")),
    (_record_idle, False, ("wait", "record-no-terminal")),
    (_unmatched_with_record, False, ("wait", "unmatched-terminals")),
    (_marker_spent, False, ("wait", "marker-spent")),
    (_evidence, False, ("ambiguous", "saved-evidence-blocks-create")),
    (_wrong_identity, False, ("ambiguous", "identity-check-failed")),
    (_no_match, False, ("unknown", "no-match-for-connected-terminal")),
    (_missing_with_record, True, ("wait", "worktree-missing")),
    (_id_changed, False, ("wait", "session-id-changed")),
    (_garbage, False, ("unknown", "unreadable-input")),
    (_nothing, False, ("create", "no-prior-session")),
    (_several, False, ("ambiguous", "several-connected-terminals")),
]


@pytest.mark.parametrize(
    "setup, missing, expected", SCENARIOS, ids=[s[2][1] for s in SCENARIOS]
)
def test_every_answer_exits_0_with_the_frozen_object(lab, setup, missing, expected):
    setup(lab)
    result, out = lab.decide(missing=missing)
    assert result.exit_code == 0, result.output
    assert out["schema"] == "coordinator-standing/1"
    assert out["repo"] == REPO
    assert (out["answer"], out["reason"]) == expected
    assert set(out) == {
        "schema",
        "repo",
        "answer",
        "session",
        "extras",
        "candidates",
        "reason",
        "alert",
    }
    assert out["answer"] in ("keep", "wait", "ambiguous", "unknown", "create")
    assert isinstance(out["extras"], list) and isinstance(out["candidates"], list)
    assert out["alert"] is False
    assert len(result.stdout.strip().splitlines()) == 1  # exactly one JSON object


def test_the_scenarios_reach_every_reason_code():
    assert {s[2][1] for s in SCENARIOS} == set(decide.REASONS)
    assert {s[2][0] for s in SCENARIOS} == set(decide.ANSWERS)


def test_every_answer_in_the_source_is_one_of_the_closed_sets():
    """Every path of the answer functions: each Answer(...) and unknown(...) call uses a listed value."""
    tree = ast.parse(Path(decide.__file__).read_text())
    answers, reasons = set(), set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        name = getattr(node.func, "id", None)
        args = [a.value for a in node.args if isinstance(a, ast.Constant)]
        if name == "Answer" and len(args) >= 2:
            answers.add(args[0]), reasons.add(args[1])
        elif name == "unknown" and args:
            answers.add("unknown"), reasons.add(args[0])
    assert answers <= set(decide.ANSWERS)
    assert reasons <= set(decide.REASONS)
    assert reasons | {"unreadable-input"} == set(
        decide.REASONS
    )  # unknown() defaults to unreadable-input


def test_the_answer_object_has_the_schema_string():
    assert decide.SCHEMA == "coordinator-standing/1"


def test_a_missing_repo_exits_2(lab):
    result = lab.run("decide", "--worktree-missing", "--worktree-path", COORD)
    assert result.exit_code == 2


@pytest.mark.parametrize("bad", ["../x", "a/b", "", ".hidden"])
def test_a_repo_name_that_is_not_plain_exits_2(lab, bad):
    assert lab.run("decide", "--repo", bad, "--worktree-missing").exit_code == 2
    assert (
        lab.run("begin-create", "--repo", bad, "--state-dir", str(lab.state)).exit_code
        == 2
    )


@pytest.mark.parametrize(
    "args",
    [
        ["--worktree-missing", "--worktree-id", WID],
        ["--worktree-path", COORD],
        ["--worktree-path", COORD, "--terminals-json", "x.json"],
        ["--terminals-json", "x.json", "--worktree-id", WID],
    ],
)
def test_inconsistent_arguments_exit_2(lab, args):
    assert lab.run("decide", "--repo", REPO, *args).exit_code == 2


def test_decide_with_worktree_missing_and_no_worktree_path_is_accepted(lab):
    result = lab.run(
        "decide",
        "--repo",
        REPO,
        "--worktree-missing",
        "--state-dir",
        str(lab.state),
        "--tab-records-dir",
        str(lab.tabs),
        "--projects-dir",
        str(lab.projects),
    )
    assert result.exit_code == 0, result.output
    assert json.loads(result.stdout)["answer"] == "create"


def test_a_bad_option_is_exit_2(lab):
    assert lab.run("decide", "--repo", REPO, "--no-such-option").exit_code == 2


def test_an_internal_error_exits_3_with_no_answer(lab, monkeypatch):
    def boom(*_a, **_k):
        raise RuntimeError("boom")

    monkeypatch.setattr(commands.decide_mod, "answer", boom)
    result, _ = lab.decide()
    assert result.exit_code == 3
    assert result.stdout == ""


def test_begin_create_on_a_path_under_a_file_exits_3(lab):
    blocker = lab.root / "blocker"
    blocker.write_text("x")
    result = lab.run(
        "begin-create", "--repo", REPO, "--state-dir", str(blocker / "sub")
    )
    assert result.exit_code == 3 and result.stdout == ""


@needs_user
def test_a_state_folder_that_cannot_be_written_exits_3_for_decide(lab):
    lab.terminal("t1"), lab.tab("s1", "t1")  # the first-seen record must be written
    lab.state.chmod(0o500)
    try:
        result, _ = lab.decide()
    finally:
        lab.state.chmod(0o700)
    assert result.exit_code == 3 and result.stdout == ""


def test_the_second_begin_create_exits_4(lab):
    first = lab.run("begin-create", "--repo", REPO, "--state-dir", str(lab.state))
    second = lab.run("begin-create", "--repo", REPO, "--state-dir", str(lab.state))
    assert first.exit_code == 0 and json.loads(first.stdout)["marker"] == "written"
    assert (
        second.exit_code == 4 and json.loads(second.stdout)["marker"] == "already-spent"
    )


def test_the_create_once_flow_end_to_end(lab):
    _, first = lab.decide()
    assert (first["answer"], first["reason"]) == ("create", "no-prior-session")
    assert (
        lab.run("begin-create", "--repo", REPO, "--state-dir", str(lab.state)).exit_code
        == 0
    )
    _, after = lab.decide()
    assert (after["answer"], after["reason"]) == (
        "wait",
        "marker-spent",
    )  # the launch failed or has not shown up
    assert (
        lab.run("begin-create", "--repo", REPO, "--state-dir", str(lab.state)).exit_code
        == 4
    )


def test_the_commands_do_not_take_the_script_lock(lab, tmp_path):
    import fcntl

    lock = tmp_path / "coordinator-ensure.lock"
    with open(lock, "w") as held:
        fcntl.flock(
            held, fcntl.LOCK_EX
        )  # the cron script holds it while it calls the verb
        result, out = lab.decide()
        assert result.exit_code == 0 and out["answer"] == "create"
        assert (
            lab.run(
                "begin-create", "--repo", REPO, "--state-dir", str(lab.state)
            ).exit_code
            == 0
        )


def test_the_group_is_named_coordinator_standing():
    assert commands.coordinator_standing_group.name == "coordinator-standing"
    assert {"decide", "begin-create"} <= set(
        commands.coordinator_standing_group.commands
    )
