285c83343c4b40dd24023b7c922c839e7e0d49b3
Review one task for spec compliance.

Task brief: ## Task 7: Add the `decide` and `begin-create` commands with the frozen output and exit codes

Depends on: Task 6

Add `src/superclaude/cli/coord_standing/commands.py` with the click group `coordinator_standing_group` (name `coordinator-standing`) and export it from `src/superclaude/cli/coord_standing/__init__.py`. `decide` takes `--repo`, `--worktree-path` (optional when `--worktree-missing` is given), `--worktree-id` or `--worktree-missing`, `--terminals-json`, `--worktrees-json`, `--state-dir`, `--tab-records-dir` and `--projects-dir`, runs Tasks 2 to 6 (the answer, then the alert step), and prints exactly one JSON object `{"schema": "coordinator-standing/1", "repo": ..., "answer": "keep|wait|ambiguous|unknown|create", "session": ..., "extras": [...], "candidates": [...], "reason": ..., "alert": false}` with exit 0 for every answer including `unknown`. The reason codes are `standing-connected`, `first-seen-recorded`, `record-no-terminal`, `unmatched-terminals`, `marker-spent`, `saved-evidence-blocks-create`, `identity-check-failed`, `no-match-for-connected-terminal`, `worktree-missing`, `session-id-changed`, `unreadable-input`, `no-prior-session`. `begin-create --repo <Repo> [--state-dir <dir>]` writes the marker and exits 0 when it wrote it, exit 4 when the marker already exists. A click usage error exits 2; an internal error or a state directory that cannot be written exits 3 with no answer. `decide` and `begin-create` are called by the cron script, which already holds the lock `${HOME}/.aidev/coordinator-ensure.lock`, so they must not take that lock.

Covers: REQ-1399004

Acceptance criteria:
- `tests/cli/test_coordinator_standing_contract.py` passes: it runs the commands through click's test runner and asserts the schema string, the closed set of answers and reason codes, exit 0 for each answer, exit 2 for a missing `--repo`, exit 3 for a state directory that cannot be written, and exit 4 for a second `begin-create`.
- The create-once flow runs end to end in a test: `decide` answers `create`, `begin-create` exits 0, the next `decide` answers `wait` with reason `marker-spent`, a second `begin-create` exits 4.
- An answer value outside the five listed never appears in output (the test enumerates every path of the answer function).
- `decide` run with `--worktree-missing` and no `--worktree-path` is accepted.

AC ids (source order): T7.AC1, T7.AC2, T7.AC3, T7.AC4
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: 285c83343c4b40dd24023b7c922c839e7e0d49b3
Diff against the start snapshot: --- a/src/superclaude/cli/coord_standing/__init__.py
+++ b/src/superclaude/cli/coord_standing/__init__.py
@@ -1 +1,5 @@
 """``superclaude coordinator-standing``: which coordinator session is the standing one (issue 1399)."""
+
+from .commands import coordinator_standing_group
+
+__all__ = ["coordinator_standing_group"]

--- a/src/superclaude/cli/coord_standing/decide.py
+++ b/src/superclaude/cli/coord_standing/decide.py
@@ -30,6 +30,23 @@
 )
 
 ANSWERS = ("keep", "wait", "ambiguous", "unknown", "create")
+# The closed set of reason codes of interface version 1. ``several-connected-terminals`` is the one the
+# plan's list leaves out: two matched connected terminals and no record need a code of their own.
+REASONS = (
+    "standing-connected",
+    "first-seen-recorded",
+    "record-no-terminal",
+    "unmatched-terminals",
+    "marker-spent",
+    "saved-evidence-blocks-create",
+    "identity-check-failed",
+    "no-match-for-connected-terminal",
+    "worktree-missing",
+    "session-id-changed",
+    "unreadable-input",
+    "no-prior-session",
+    "several-connected-terminals",
+)
 SCHEMA = "coordinator-standing/1"
 
 

diff --git a/src/superclaude/cli/coord_standing/commands.py b/src/superclaude/cli/coord_standing/commands.py
new file mode 100644
index 000000000..bb833fd32
--- /dev/null
+++ b/src/superclaude/cli/coord_standing/commands.py
@@ -0,0 +1,170 @@
+"""``superclaude coordinator-standing``: which coordinator session is the standing one (issue 1399).
+
+``decide`` and ``begin-create`` are called by the cron script of the Coder repository, which already holds
+the lock ``${HOME}/.aidev/coordinator-ensure.lock``; they never take it. The verb never launches a session,
+never resumes a session by id and never closes a tab.
+
+Exit codes (interface version 1): 0 an answer was printed, 2 usage error or refused argument, 3 internal
+error or state directory not writable (no answer is printed), 4 ``begin-create`` found the marker already
+spent, 5 a person-run command found the lock busy.
+"""
+
+from __future__ import annotations
+
+import json
+import sys
+
+import click
+
+from . import decide as decide_mod
+from . import store, waiting
+
+EXIT_USAGE = 2
+EXIT_INTERNAL = 3
+EXIT_SPENT = 4
+EXIT_BUSY = 5
+
+
+def _fail(code: int, message: str) -> None:
+    click.echo(message, err=True)
+    sys.exit(code)
+
+
+def _checked_repo(repo: str, state_dir: str | None) -> None:
+    """A repo name that is not a plain name is a refused argument (exit 2)."""
+    try:
+        store.marker_path(repo, state_dir)
+    except store.StandingUsageError as exc:
+        raise click.UsageError(str(exc)) from exc
+
+
+@click.group("coordinator-standing")
+def coordinator_standing_group() -> None:
+    """Decide which coordinator session is the standing one after a restart (interface version 1)."""
+
+
+@coordinator_standing_group.command("decide")
+@click.option("--repo", required=True, help="Repo name, for example IronClaude.")
+@click.option(
+    "--worktree-path",
+    default=None,
+    help="Path of the Coordinator worktree. Required unless --worktree-missing is given.",
+)
+@click.option(
+    "--worktree-id",
+    default=None,
+    help="Orca id of the Coordinator worktree (rows of the terminal list carry it as worktreeId).",
+)
+@click.option(
+    "--worktree-missing",
+    is_flag=True,
+    help="The Coordinator worktree does not exist; no terminal list is read.",
+)
+@click.option(
+    "--terminals-json",
+    default=None,
+    help="Reply file of `orca terminal list --json` (needed unless --worktree-missing).",
+)
+@click.option(
+    "--worktrees-json",
+    default=None,
+    help="Reply file of `orca worktree list --json`; finds the worktree id when --worktree-id is absent.",
+)
+@click.option(
+    "--state-dir",
+    default=None,
+    help="Folder of the record, marker and state files (default ~/.aidev/coordinator-ensure).",
+)
+@click.option(
+    "--tab-records-dir",
+    default=None,
+    help="ccsession tab records (default $XDG_STATE_HOME/ccsession/orca-tabs).",
+)
+@click.option(
+    "--projects-dir",
+    default=None,
+    help="Saved conversations (default ~/.claude/projects).",
+)
+def decide_command(
+    repo: str,
+    worktree_path: str | None,
+    worktree_id: str | None,
+    worktree_missing: bool,
+    terminals_json: str | None,
+    worktrees_json: str | None,
+    state_dir: str | None,
+    tab_records_dir: str | None,
+    projects_dir: str | None,
+) -> None:
+    """Print one JSON object: keep, wait, ambiguous, unknown or create (schema coordinator-standing/1).
+
+    Exit 0 for every answer, including unknown. The answer ``create`` is the only one that lets the script
+    launch a session, and only after `begin-create` exits 0.
+    """
+    _checked_repo(repo, state_dir)
+    if worktree_missing and worktree_id:
+        raise click.UsageError(
+            "--worktree-id and --worktree-missing exclude each other"
+        )
+    if not worktree_missing:
+        if not worktree_path:
+            raise click.UsageError(
+                "--worktree-path is required unless --worktree-missing is given"
+            )
+        if not terminals_json:
+            raise click.UsageError(
+                "--terminals-json is required unless --worktree-missing is given"
+            )
+        if not (worktree_id or worktrees_json):
+            raise click.UsageError(
+                "pass --worktree-id or --worktrees-json (or --worktree-missing)"
+            )
+    try:
+        answer = decide_mod.answer(
+            repo,
+            worktree_path=worktree_path,
+            worktree_id=worktree_id,
+            worktree_missing=worktree_missing,
+            terminals_json=terminals_json,
+            worktrees_json=worktrees_json,
+            state_dir=state_dir,
+            tab_records_dir=tab_records_dir,
+            projects_dir=projects_dir,
+        )
+        answer = waiting.apply_alert(answer, repo, state_dir)
+    except store.StandingWriteError as exc:
+        _fail(EXIT_INTERNAL, f"state folder not writable: {exc}")
+    except Exception as exc:  # noqa: BLE001 - no answer may be printed after an internal error
+        _fail(EXIT_INTERNAL, f"internal error: {type(exc).__name__}")
+    click.echo(json.dumps(answer.as_dict(repo)))
+    sys.exit(0)
+
+
+@coordinator_standing_group.command("begin-create")
+@click.option("--repo", required=True, help="Repo name, for example IronClaude.")
+@click.option(
+    "--state-dir",
+    default=None,
+    help="Folder of the marker (default ~/.aidev/coordinator-ensure).",
+)
+def begin_create_command(repo: str, state_dir: str | None) -> None:
+    """Write the creation marker. Exit 0 when this call wrote it, 4 when it already exists.
+
+    The script launches a session only after this exits 0. A failed launch keeps the marker spent; a
+    person clears it with `clear --marker`.
+    """
+    _checked_repo(repo, state_dir)
+    try:
+        wrote = store.try_create_marker(repo, state_dir)
+    except store.StandingStateError as exc:
+        _fail(EXIT_INTERNAL, f"state folder not writable: {exc}")
+    click.echo(
+        json.dumps(
+            {
+                "schema": decide_mod.SCHEMA,
+                "repo": repo,
+                "marker": "written" if wrote else "already-spent",
+            }
+        )
+    )
+    sys.exit(0 if wrote else EXIT_SPENT)

diff --git a/tests/cli/test_coordinator_standing_contract.py b/tests/cli/test_coordinator_standing_contract.py
new file mode 100644
index 000000000..3aa49b98d
--- /dev/null
+++ b/tests/cli/test_coordinator_standing_contract.py
@@ -0,0 +1,338 @@
+"""Task 7 of issue 1399: the ``decide`` and ``begin-create`` commands, their output and exit codes."""
+
+from __future__ import annotations
+
+import ast
+import json
+import os
+from datetime import datetime, timezone
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.coord_standing import commands, decide, store
+
+REPO = "IronClaude"
+COORD = "/home/coder/workspaces/worktrees/IronClaude/Coordinator"
+WID = f"repo1::{COORD}"
+FOLDER = "-home-coder-workspaces-worktrees-IronClaude-Coordinator"
+NOW = datetime(2026, 12, 15, 12, 0, 0, tzinfo=timezone.utc)
+needs_user = pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file modes")
+
+
+class Lab:
+    def __init__(self, root: Path):
+        self.root = root
+        self.tabs, self.projects, self.state = (
+            root / "tabs",
+            root / "projects",
+            root / "state",
+        )
+        self.terminals = root / "terminals.json"
+        for p in (self.tabs, self.projects / FOLDER, self.state):
+            p.mkdir(parents=True)
+        self.rows: list[dict] = []
+        self.flush()
+
+    def flush(self):
+        self.terminals.write_text(
+            json.dumps({"ok": True, "result": {"terminals": self.rows}})
+        )
+
+    def terminal(self, handle, title="COORD-IronClaude"):
+        self.rows.append(
+            {
+                "handle": handle,
+                "title": title,
+                "connected": True,
+                "agentIdentity": "claude",
+                "worktreeId": WID,
+                "worktreePath": COORD,
+            }
+        )
+        self.flush()
+
+    def tab(self, session, handle):
+        (self.tabs / f"p-{session}").write_text(f"{session}\n{COORD}\n{handle}\n")
+
+    def record(self, session="sess-r"):
+        store.write_record(REPO, session, "person", self.state, NOW)
+
+    def decide_args(self, *extra, missing=False):
+        args = ["decide", "--repo", REPO, "--worktree-path", COORD]
+        args += (
+            ["--worktree-missing"]
+            if missing
+            else ["--worktree-id", WID, "--terminals-json", str(self.terminals)]
+        )
+        args += ["--state-dir", str(self.state), "--tab-records-dir", str(self.tabs)]
+        args += ["--projects-dir", str(self.projects)]
+        return [*args, *extra]
+
+    def run(self, *args):
+        return CliRunner().invoke(commands.coordinator_standing_group, list(args))
+
+    def decide(self, *extra, missing=False):
+        result = self.run(*self.decide_args(*extra, missing=missing))
+        return result, (json.loads(result.stdout) if result.exit_code == 0 else None)
+
+
+@pytest.fixture
+def lab(tmp_path):
+    return Lab(tmp_path)
+
+
+# one scenario for every reason code the answer functions can give
+def _standing(lab):
+    lab.terminal("t1"), lab.tab("sess-r", "t1"), lab.record()
+
+
+def _first_seen(lab):
+    lab.terminal("t1"), lab.tab("s1", "t1")
+
+
+def _record_idle(lab):
+    lab.record()
+
+
+def _unmatched_with_record(lab):
+    lab.terminal("t1"), lab.record()
+
+
+def _marker_spent(lab):
+    store.try_create_marker(REPO, lab.state, NOW)
+
+
+def _evidence(lab):
+    (lab.projects / FOLDER / "old.jsonl").write_text("{}")
+
+
+def _wrong_identity(lab):
+    lab.terminal("t1", title="claim issue-1399"), lab.tab("s1", "t1")
+
+
+def _no_match(lab):
+    lab.terminal("t1")
+
+
+def _id_changed(lab):
+    lab.terminal("t1"), lab.tab("sess-new", "t1"), lab.record("sess-old")
+
+
+def _garbage(lab):
+    lab.terminals.write_text("{broken")
+
+
+def _nothing(lab):
+    pass
+
+
+def _several(lab):
+    lab.terminal("t1"), lab.tab("s1", "t1"), lab.terminal("t2"), lab.tab("s2", "t2")
+
+
+def _missing_with_record(lab):
+    lab.record()
+
+
+SCENARIOS = [
+    (_standing, False, ("keep", "standing-connected")),
+    (_first_seen, False, ("keep", "first-seen-recorded")),
+    (_record_idle, False, ("wait", "record-no-terminal")),
+    (_unmatched_with_record, False, ("wait", "unmatched-terminals")),
+    (_marker_spent, False, ("wait", "marker-spent")),
+    (_evidence, False, ("ambiguous", "saved-evidence-blocks-create")),
+    (_wrong_identity, False, ("ambiguous", "identity-check-failed")),
+    (_no_match, False, ("unknown", "no-match-for-connected-terminal")),
+    (_missing_with_record, True, ("wait", "worktree-missing")),
+    (_id_changed, False, ("wait", "session-id-changed")),
+    (_garbage, False, ("unknown", "unreadable-input")),
+    (_nothing, False, ("create", "no-prior-session")),
+    (_several, False, ("ambiguous", "several-connected-terminals")),
+]
+
+
+@pytest.mark.parametrize(
+    "setup, missing, expected", SCENARIOS, ids=[s[2][1] for s in SCENARIOS]
+)
+def test_every_answer_exits_0_with_the_frozen_object(lab, setup, missing, expected):
+    setup(lab)
+    result, out = lab.decide(missing=missing)
+    assert result.exit_code == 0, result.output
+    assert out["schema"] == "coordinator-standing/1"
+    assert out["repo"] == REPO
+    assert (out["answer"], out["reason"]) == expected
+    assert set(out) == {
+        "schema",
+        "repo",
+        "answer",
+        "session",
+        "extras",
+        "candidates",
+        "reason",
+        "alert",
+    }
+    assert out["answer"] in ("keep", "wait", "ambiguous", "unknown", "create")
+    assert isinstance(out["extras"], list) and isinstance(out["candidates"], list)
+    assert out["alert"] is False
+    assert len(result.stdout.strip().splitlines()) == 1  # exactly one JSON object
+
+
+def test_the_scenarios_reach_every_reason_code():
+    assert {s[2][1] for s in SCENARIOS} == set(decide.REASONS)
+    assert {s[2][0] for s in SCENARIOS} == set(decide.ANSWERS)
+
+
+def test_every_answer_in_the_source_is_one_of_the_closed_sets():
+    """Every path of the answer functions: each Answer(...) and unknown(...) call uses a listed value."""
+    tree = ast.parse(Path(decide.__file__).read_text())
+    answers, reasons = set(), set()
+    for node in ast.walk(tree):
+        if not isinstance(node, ast.Call):
+            continue
+        name = getattr(node.func, "id", None)
+        args = [a.value for a in node.args if isinstance(a, ast.Constant)]
+        if name == "Answer" and len(args) >= 2:
+            answers.add(args[0]), reasons.add(args[1])
+        elif name == "unknown" and args:
+            answers.add("unknown"), reasons.add(args[0])
+    assert answers <= set(decide.ANSWERS)
+    assert reasons <= set(decide.REASONS)
+    assert reasons | {"unreadable-input"} == set(
+        decide.REASONS
+    )  # unknown() defaults to unreadable-input
+
+
+def test_the_answer_object_has_the_schema_string():
+    assert decide.SCHEMA == "coordinator-standing/1"
+
+
+def test_a_missing_repo_exits_2(lab):
+    result = lab.run("decide", "--worktree-missing", "--worktree-path", COORD)
+    assert result.exit_code == 2
+
+
+@pytest.mark.parametrize("bad", ["../x", "a/b", "", ".hidden"])
+def test_a_repo_name_that_is_not_plain_exits_2(lab, bad):
+    assert lab.run("decide", "--repo", bad, "--worktree-missing").exit_code == 2
+    assert (
+        lab.run("begin-create", "--repo", bad, "--state-dir", str(lab.state)).exit_code
+        == 2
+    )
+
+
+@pytest.mark.parametrize(
+    "args",
+    [
+        ["--worktree-missing", "--worktree-id", WID],
+        ["--worktree-path", COORD],
+        ["--worktree-path", COORD, "--terminals-json", "x.json"],
+        ["--terminals-json", "x.json", "--worktree-id", WID],
+    ],
+)
+def test_inconsistent_arguments_exit_2(lab, args):
+    assert lab.run("decide", "--repo", REPO, *args).exit_code == 2
+
+
+def test_decide_with_worktree_missing_and_no_worktree_path_is_accepted(lab):
+    result = lab.run(
+        "decide",
+        "--repo",
+        REPO,
+        "--worktree-missing",
+        "--state-dir",
+        str(lab.state),
+        "--tab-records-dir",
+        str(lab.tabs),
+        "--projects-dir",
+        str(lab.projects),
+    )
+    assert result.exit_code == 0, result.output
+    assert json.loads(result.stdout)["answer"] == "create"
+
+
+def test_a_bad_option_is_exit_2(lab):
+    assert lab.run("decide", "--repo", REPO, "--no-such-option").exit_code == 2
+
+
+def test_an_internal_error_exits_3_with_no_answer(lab, monkeypatch):
+    def boom(*_a, **_k):
+        raise RuntimeError("boom")
+
+    monkeypatch.setattr(commands.decide_mod, "answer", boom)
+    result, _ = lab.decide()
+    assert result.exit_code == 3
+    assert result.stdout == ""
+
+
+def test_begin_create_on_a_path_under_a_file_exits_3(lab):
+    blocker = lab.root / "blocker"
+    blocker.write_text("x")
+    result = lab.run(
+        "begin-create", "--repo", REPO, "--state-dir", str(blocker / "sub")
+    )
+    assert result.exit_code == 3 and result.stdout == ""
+
+
+@needs_user
+def test_a_state_folder_that_cannot_be_written_exits_3_for_decide(lab):
+    lab.terminal("t1"), lab.tab("s1", "t1")  # the first-seen record must be written
+    lab.state.chmod(0o500)
+    try:
+        result, _ = lab.decide()
+    finally:
+        lab.state.chmod(0o700)
+    assert result.exit_code == 3 and result.stdout == ""
+
+
+def test_the_second_begin_create_exits_4(lab):
+    first = lab.run("begin-create", "--repo", REPO, "--state-dir", str(lab.state))
+    second = lab.run("begin-create", "--repo", REPO, "--state-dir", str(lab.state))
+    assert first.exit_code == 0 and json.loads(first.stdout)["marker"] == "written"
+    assert (
+        second.exit_code == 4 and json.loads(second.stdout)["marker"] == "already-spent"
+    )
+
+
+def test_the_create_once_flow_end_to_end(lab):
+    _, first = lab.decide()
+    assert (first["answer"], first["reason"]) == ("create", "no-prior-session")
+    assert (
+        lab.run("begin-create", "--repo", REPO, "--state-dir", str(lab.state)).exit_code
+        == 0
+    )
+    _, after = lab.decide()
+    assert (after["answer"], after["reason"]) == (
+        "wait",
+        "marker-spent",
+    )  # the launch failed or has not shown up
+    assert (
+        lab.run("begin-create", "--repo", REPO, "--state-dir", str(lab.state)).exit_code
+        == 4
+    )
+
+
+def test_the_commands_do_not_take_the_script_lock(lab, tmp_path):
+    import fcntl
+
+    lock = tmp_path / "coordinator-ensure.lock"
+    with open(lock, "w") as held:
+        fcntl.flock(
+            held, fcntl.LOCK_EX
+        )  # the cron script holds it while it calls the verb
+        result, out = lab.decide()
+        assert result.exit_code == 0 and out["answer"] == "create"
+        assert (
+            lab.run(
+                "begin-create", "--repo", REPO, "--state-dir", str(lab.state)
+            ).exit_code
+            == 0
+        )
+
+
+def test_the_group_is_named_coordinator_standing():
+    assert commands.coordinator_standing_group.name == "coordinator-standing"
+    assert {"decide", "begin-create"} <= set(
+        commands.coordinator_standing_group.commands
+    )

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
