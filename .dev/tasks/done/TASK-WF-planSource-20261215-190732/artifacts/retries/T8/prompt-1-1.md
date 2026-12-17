6c82d6de9da54854dd070f7cd83d1506f5b54bf4
Review one task for spec compliance.

Task brief: ## Task 8: Add the person-run `record` and `clear` commands with the shared lock

Depends on: Task 7

In `src/superclaude/cli/coord_standing/commands.py` add `record --repo <Repo> --session <id> [--force]` and `clear --repo <Repo> [--record] [--marker]`. `record` sets the standing record and refuses a session id that has no saved conversation for the Coordinator folder unless `--force` is given; the refusal exits 2 and the message names `--force`. `clear --record` removes only the record, `clear --marker` removes only the spent marker, `clear` with neither option is a usage error (exit 2) and removes nothing, and neither option removes anything it was not named for. Both commands take the same lock the cron and boot runs hold, `${HOME}/.aidev/coordinator-ensure.lock`, through `locked(path, lock_name, timeout)` of `src/superclaude/cli/engine/state.py` (:33; its lock file is `path.parent / lock_name`, so pass a path inside `${HOME}/.aidev` and the name `coordinator-ensure.lock`) with a short timeout; when the lock is held they exit 5 and print "busy, retry". Neither command ever closes a tab or launches a session.

Covers: REQ-1399003

Acceptance criteria:
- `tests/cli/test_coordinator_standing_commands.py` passes: `record` without a saved conversation exits 2 and writes nothing unless `--force`; `record` with a saved conversation writes the record; `clear --record` leaves the marker and `clear --marker` leaves the record (file existence asserted); `clear` with neither option exits 2 and removes nothing.
- With the lock file held by another process (flock in the test), `record` and `clear` exit 5 and change nothing.
- After a spent marker (a failed launch) `clear --marker` makes the next `decide` answer `create` again, and without it the answer stays `wait` with reason `marker-spent` (a person clears the marker; the script never does).
- After a matched terminal runs a new session id (the `/clear` case) the answer is `wait` with reason `session-id-changed`, and `record` with the new id then makes the next `decide` answer `keep`.
- The restart owner step `record --repo IronClaude --session <id>` works against a fixture where the saved conversation exists, which is the path the owner takes to name the standing coordinator before the restart.

AC ids (source order): T8.AC1, T8.AC2, T8.AC3, T8.AC4, T8.AC5
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: 6c82d6de9da54854dd070f7cd83d1506f5b54bf4
Diff against the start snapshot: --- a/src/superclaude/cli/coord_standing/commands.py
+++ b/src/superclaude/cli/coord_standing/commands.py
@@ -11,19 +11,43 @@
 
 from __future__ import annotations
 
+import contextlib
 import json
+import re
 import sys
+from collections.abc import Iterator
+from pathlib import Path
 
 import click
 
+from superclaude.cli.engine.state import LockTimeout, locked
+
 from . import decide as decide_mod
 from . import store, waiting
+from .evidence import read_conversations
 
 EXIT_USAGE = 2
 EXIT_INTERNAL = 3
 EXIT_SPENT = 4
 EXIT_BUSY = 5
 
+# The person-run commands take the lock the cron and boot runs hold. The wait is short: a busy lock
+# means a run is in progress, and the person retries.
+LOCK_NAME = "coordinator-ensure.lock"
+LOCK_TIMEOUT_SECONDS = 3.0
+_SESSION_RE = re.compile(r"[A-Za-z0-9_-]+")
+
+
+@contextlib.contextmanager
+def _script_lock() -> Iterator[None]:
+    """``${HOME}/.aidev/coordinator-ensure.lock``; exit 5 with "busy, retry" when it is not free in time."""
+    path = Path.home() / ".aidev" / LOCK_NAME
+    try:
+        with locked(path, LOCK_NAME, LOCK_TIMEOUT_SECONDS):
+            yield
+    except LockTimeout:
+        _fail(EXIT_BUSY, "busy, retry")
+
 
 def _fail(code: int, message: str) -> None:
     click.echo(message, err=True)
@@ -168,3 +192,113 @@
         )
     )
     sys.exit(0 if wrote else EXIT_SPENT)
+
+
+@coordinator_standing_group.command("record")
+@click.option("--repo", required=True, help="Repo name, for example IronClaude.")
+@click.option(
+    "--session", required=True, help="Session id of the standing coordinator."
+)
+@click.option(
+    "--force",
+    is_flag=True,
+    help="Record the session even though no saved conversation of the Coordinator folder has that id.",
+)
+@click.option(
+    "--worktree-path",
+    default=None,
+    help="Path of the Coordinator worktree (default: found by repo name).",
+)
+@click.option(
+    "--state-dir",
+    default=None,
+    help="Folder of the record (default ~/.aidev/coordinator-ensure).",
+)
+@click.option(
+    "--projects-dir",
+    default=None,
+    help="Saved conversations (default ~/.claude/projects).",
+)
+def record_command(
+    repo: str,
+    session: str,
+    force: bool,
+    worktree_path: str | None,
+    state_dir: str | None,
+    projects_dir: str | None,
+) -> None:
+    """Name the standing coordinator session (a person runs this, for example before a restart).
+
+    Refuses (exit 2) a session id that has no saved conversation for the Coordinator folder unless --force
+    is given. Takes the lock of the cron script; exit 5 when it is busy. Never closes a tab or launches a
+    session.
+    """
+    _checked_repo(repo, state_dir)
+    if _SESSION_RE.fullmatch(session) is None:
+        raise click.UsageError("a session id holds only letters, digits, - and _")
+    with _script_lock():
+        if not force:
+            try:
+                known = {
+                    c.session_id
+                    for c in read_conversations(projects_dir, repo, worktree_path)
+                }
+            except store.StandingStateError:
+                known = set()
+            if session not in known:
+                raise click.UsageError(
+                    f"no saved conversation of the Coordinator folder has session {session}; "
+                    "check the id, or pass --force to record it anyway"
+                )
+        try:
+            store.write_record(repo, session, "person", state_dir)
+        except store.StandingStateError as exc:
+            _fail(EXIT_INTERNAL, f"state folder not writable: {exc}")
+    click.echo(
+        json.dumps({"schema": decide_mod.SCHEMA, "repo": repo, "recorded": session})
+    )
+    sys.exit(0)
+
+
+@coordinator_standing_group.command("clear")
+@click.option("--repo", required=True, help="Repo name, for example IronClaude.")
+@click.option(
+    "--record", "what_record", is_flag=True, help="Remove only the standing record."
+)
+@click.option(
+    "--marker",
+    "what_marker",
+    is_flag=True,
+    help="Remove only the spent creation marker.",
+)
+@click.option(
+    "--state-dir",
+    default=None,
+    help="Folder of the record and marker (default ~/.aidev/coordinator-ensure).",
+)
+def clear_command(
+    repo: str, what_record: bool, what_marker: bool, state_dir: str | None
+) -> None:
+    """Remove the record, the marker, or both when both options are named; with neither it is a usage error.
+
+    A failed launch leaves the marker spent: after the person has looked at it, `clear --marker` allows
+    one more automatic creation. Takes the lock of the cron script; exit 5 when it is busy.
+    """
+    _checked_repo(repo, state_dir)
+    if not (what_record or what_marker):
+        raise click.UsageError(
+            "pass --record, --marker or both: nothing is removed by default"
+        )
+    removed = {"record": False, "marker": False}
+    with _script_lock():
+        try:
+            if what_record:
+                removed["record"] = store.remove_record(repo, state_dir)
+            if what_marker:
+                removed["marker"] = store.remove_marker(repo, state_dir)
+        except store.StandingStateError as exc:
+            _fail(EXIT_INTERNAL, f"state folder not writable: {exc}")
+    click.echo(
+        json.dumps({"schema": decide_mod.SCHEMA, "repo": repo, "removed": removed})
+    )
+    sys.exit(0)

diff --git a/tests/cli/test_coordinator_standing_commands.py b/tests/cli/test_coordinator_standing_commands.py
new file mode 100644
index 000000000..74f4d56a4
--- /dev/null
+++ b/tests/cli/test_coordinator_standing_commands.py
@@ -0,0 +1,278 @@
+"""Task 8 of issue 1399: the person-run ``record`` and ``clear`` commands and the shared lock."""
+
+from __future__ import annotations
+
+import fcntl
+import json
+from datetime import datetime, timezone
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.coord_standing import commands, store
+
+REPO = "IronClaude"
+COORD = "/home/coder/workspaces/worktrees/IronClaude/Coordinator"
+WID = f"repo1::{COORD}"
+FOLDER = "-home-coder-workspaces-worktrees-IronClaude-Coordinator"
+NOW = datetime(2026, 12, 15, 12, 0, 0, tzinfo=timezone.utc)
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
+    def conversation(self, session):
+        (self.projects / FOLDER / f"{session}.jsonl").write_text("{}\n")
+
+    def run(self, *args):
+        return CliRunner().invoke(
+            commands.coordinator_standing_group, [str(a) for a in args]
+        )
+
+    def record(self, *extra):
+        return self.run(
+            "record",
+            "--repo",
+            REPO,
+            "--state-dir",
+            self.state,
+            "--projects-dir",
+            self.projects,
+            *extra,
+        )
+
+    def clear(self, *extra):
+        return self.run("clear", "--repo", REPO, "--state-dir", self.state, *extra)
+
+    def decide(self):
+        out = self.run(
+            "decide",
+            "--repo",
+            REPO,
+            "--worktree-path",
+            COORD,
+            "--worktree-id",
+            WID,
+            "--terminals-json",
+            self.terminals,
+            "--state-dir",
+            self.state,
+            "--tab-records-dir",
+            self.tabs,
+            "--projects-dir",
+            self.projects,
+        )
+        assert out.exit_code == 0, out.output
+        return json.loads(out.stdout)
+
+    def files(self):
+        return sorted(p.name for p in self.state.iterdir())
+
+
+@pytest.fixture
+def lab(tmp_path, monkeypatch):
+    monkeypatch.setenv(
+        "HOME", str(tmp_path / "home")
+    )  # the lock file lives under $HOME/.aidev
+    return Lab(tmp_path)
+
+
+def hold_script_lock(tmp_path):
+    lock = tmp_path / "home" / ".aidev" / "coordinator-ensure.lock"
+    lock.parent.mkdir(parents=True, exist_ok=True)
+    handle = open(lock, "a")
+    fcntl.flock(handle, fcntl.LOCK_EX)
+    return handle
+
+
+def test_record_without_a_saved_conversation_exits_2_and_writes_nothing(lab):
+    result = lab.record("--session", "sess-x")
+    assert result.exit_code == 2
+    assert "--force" in result.output
+    assert lab.files() == []
+
+
+def test_record_with_force_writes_even_without_a_conversation(lab):
+    assert lab.record("--session", "sess-x", "--force").exit_code == 0
+    assert store.read_record(REPO, lab.state)["session_id"] == "sess-x"
+    assert store.read_record(REPO, lab.state)["started_by"] == "person"
+
+
+def test_record_with_a_saved_conversation_writes_the_record(lab):
+    lab.conversation("sess-x")
+    result = lab.record("--session", "sess-x")
+    assert result.exit_code == 0, result.output
+    assert json.loads(result.stdout)["recorded"] == "sess-x"
+    assert store.read_record(REPO, lab.state)["session_id"] == "sess-x"
+
+
+def test_record_with_an_unreadable_projects_folder_refuses_unless_forced(lab):
+    (lab.root / "projects" / FOLDER / "sess-x.jsonl").write_text("{}")
+    broken = lab.root / "projects-file"
+    broken.write_text("not a folder")
+    refused = lab.run(
+        "record",
+        "--repo",
+        REPO,
+        "--session",
+        "sess-x",
+        "--state-dir",
+        lab.state,
+        "--projects-dir",
+        broken,
+    )
+    assert refused.exit_code == 2 and lab.files() == []
+
+
+@pytest.mark.parametrize("bad", ["a b", "../x", "x;y", "é"])
+def test_record_refuses_a_session_id_that_is_not_plain(lab, bad):
+    assert lab.record("--session", bad, "--force").exit_code == 2
+    assert lab.files() == []
+
+
+def test_record_in_the_restart_owner_step(lab):
+    lab.conversation("owner-chosen-session")
+    result = lab.run(
+        "record",
+        "--repo",
+        "IronClaude",
+        "--session",
+        "owner-chosen-session",
+        "--state-dir",
+        lab.state,
+        "--projects-dir",
+        lab.projects,
+    )
+    assert result.exit_code == 0, result.output
+
+
+def test_clear_record_leaves_the_marker_and_clear_marker_leaves_the_record(lab):
+    store.write_record(REPO, "s", "person", lab.state, NOW)
+    store.try_create_marker(REPO, lab.state, NOW)
+    assert json.loads(lab.clear("--record").stdout)["removed"] == {
+        "record": True,
+        "marker": False,
+    }
+    assert not store.record_path(REPO, lab.state).exists()
+    assert store.marker_path(REPO, lab.state).exists()
+    store.write_record(REPO, "s", "person", lab.state, NOW)
+    assert json.loads(lab.clear("--marker").stdout)["removed"] == {
+        "record": False,
+        "marker": True,
+    }
+    assert store.record_path(REPO, lab.state).exists()
+    assert not store.marker_path(REPO, lab.state).exists()
+
+
+def test_clear_with_neither_option_is_a_usage_error_and_removes_nothing(lab):
+    store.write_record(REPO, "s", "person", lab.state, NOW)
+    store.try_create_marker(REPO, lab.state, NOW)
+    before = lab.files()
+    assert lab.clear().exit_code == 2
+    assert lab.files() == before
+
+
+def test_clear_never_removes_the_state_file(lab):
+    store.write_times(REPO, NOW, None, lab.state)
+    store.write_record(REPO, "s", "person", lab.state, NOW)
+    lab.clear("--record", "--marker")
+    assert lab.files() == [f"standing-{REPO}.state.json"]
+
+
+def test_a_busy_lock_exits_5_and_changes_nothing(lab, tmp_path, monkeypatch):
+    monkeypatch.setattr(commands, "LOCK_TIMEOUT_SECONDS", 0.2)
+    store.write_record(REPO, "s", "person", lab.state, NOW)
+    store.try_create_marker(REPO, lab.state, NOW)
+    before = lab.files()
+    handle = hold_script_lock(tmp_path)
+    try:
+        lab.conversation("sess-x")
+        for result in (
+            lab.record("--session", "sess-x"),
+            lab.clear("--record", "--marker"),
+        ):
+            assert result.exit_code == 5
+            assert "busy, retry" in result.output
+    finally:
+        handle.close()
+    assert lab.files() == before
+    assert store.read_record(REPO, lab.state)["session_id"] == "s"
+
+
+def test_decide_and_begin_create_work_while_the_lock_is_held(lab, tmp_path):
+    handle = hold_script_lock(tmp_path)
+    try:
+        assert lab.decide()["answer"] == "create"
+        assert (
+            lab.run("begin-create", "--repo", REPO, "--state-dir", lab.state).exit_code
+            == 0
+        )
+    finally:
+        handle.close()
+
+
+def test_a_spent_marker_stays_until_a_person_clears_it(lab):
+    store.try_create_marker(
+        REPO, lab.state, NOW
+    )  # begin-create ran and the launch failed
+    assert (lab.decide()["answer"], lab.decide()["reason"]) == ("wait", "marker-spent")
+    assert (lab.decide()["answer"], lab.decide()["reason"]) == ("wait", "marker-spent")
+    assert lab.clear("--marker").exit_code == 0
+    assert lab.decide()["answer"] == "create"
+
+
+def test_the_clear_case_waits_until_the_new_session_id_is_recorded(lab):
+    lab.terminal("t1")
+    lab.tab("sess-new", "t1")  # /clear moved the standing tab to a new session id
+    lab.conversation("sess-new")
+    store.write_record(REPO, "sess-old", "person", lab.state, NOW)
+    got = lab.decide()
+    assert (got["answer"], got["reason"]) == ("wait", "session-id-changed")
+    assert lab.record("--session", "sess-new").exit_code == 0
+    got = lab.decide()
+    assert (got["answer"], got["reason"], got["session"]) == (
+        "keep",
+        "standing-connected",
+        "sess-new",
+    )
+
+
+def test_neither_command_closes_a_tab_or_launches_a_session():
+    import inspect
+
+    source = inspect.getsource(commands)
+    for forbidden in ("subprocess", "os.system", "Popen", "terminal close"):
+        assert forbidden not in source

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
