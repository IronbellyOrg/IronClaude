5d63d34ec4e7bc48b055f9b726433d258d83e2b0
Review one task for spec compliance.

Task brief: ## Task 6: Add the waiting state and the 24-hour alert as a separate step

Depends on: Task 5

Add a separate function (in `src/superclaude/cli/coord_standing/decide.py` or a small `waiting.py` it imports) that takes the finished answer and the state file of Task 1 and returns the answer with the `alert` flag set; the answer functions of Task 4 and Task 5 never call it, so they stay testable without a state file. Rules: the first run that answers `wait` or `ambiguous` writes `waiting_since`; the answer carries `alert: true` once `now - waiting_since` exceeds the bound (default 24 hours, taken from the environment variable `COORD_WAIT_ALERT_SECS`, default 86400) and then at most once per 24 hours, counted from `last_alert`, which is written when an alert is raised; `waiting_since` and `last_alert` are cleared when the answer is `keep` or `create`; an `unknown` answer neither sets nor clears them. The times use a clock parameter so tests can move time without sleeping. The alert only raises a flag in the answer: nothing is launched or changed because of it.

Covers: REQ-1399002

Acceptance criteria:
- `tests/cli/test_coordinator_standing_alert.py` passes and shows: `alert` is false before the bound, true on the first run after it, false again within the next 24 hours, true again after 24 hours from `last_alert`; the same holds for an `ambiguous` host (an `ambiguous` answer is not silent).
- The times persist across a new process or a re-created module object (the test reads them back from the state file) and are cleared by a `keep` or `create` answer.
- A failed launch (marker spent, nothing connected) gives `wait` with reason `marker-spent`, and the alert follows the same bound.
- Setting `COORD_WAIT_ALERT_SECS` to a smaller value moves the bound; an invalid value falls back to 86400 and does not crash.
- A test calls the answer functions of Task 4 and Task 5 with a state directory that does not exist and shows they still answer (the alert step is the only reader and writer of the state file).

AC ids (source order): T6.AC1, T6.AC2, T6.AC3, T6.AC4, T6.AC5
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: 5d63d34ec4e7bc48b055f9b726433d258d83e2b0
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_standing/waiting.py b/src/superclaude/cli/coord_standing/waiting.py
new file mode 100644
index 000000000..98c28bf09
--- /dev/null
+++ b/src/superclaude/cli/coord_standing/waiting.py
@@ -0,0 +1,72 @@
+"""The waiting state and the alert flag of ``decide`` (issue 1399, Task 6).
+
+The alert is a separate step run on the finished answer: ``apply_alert``. The answer functions of
+``decide.py`` never call it, so they stay testable without a state file. It is the only reader and writer
+of the state file (``waiting_since`` and ``last_alert``).
+
+* ``wait`` and ``ambiguous``: the first run writes ``waiting_since``. Once ``now - waiting_since`` exceeds
+  the bound the answer carries ``alert: true``, then at most once per 24 hours counted from ``last_alert``,
+  which is written when an alert is raised.
+* ``keep`` and ``create``: both times are cleared.
+* ``unknown``: nothing is read, set or cleared.
+
+The alert only raises a flag in the answer: nothing is launched or changed because of it. A state file that
+cannot be read gives no alert and no write (the answer stays as it is); a state file that cannot be written
+raises ``StandingWriteError`` (the command exits 3 with no answer).
+"""
+
+from __future__ import annotations
+
+import dataclasses
+import os
+from collections.abc import Mapping
+from datetime import datetime, timedelta
+
+from superclaude.cli.engine.clock import utc_now
+
+from . import store
+from .decide import Answer
+
+ENV_BOUND = "COORD_WAIT_ALERT_SECS"
+DEFAULT_BOUND_SECS = 86400
+REPEAT_SECS = 86400  # an alert is raised at most once in this time
+
+
+def alert_bound(env: Mapping[str, str] | None = None) -> timedelta:
+    """The bound in ``COORD_WAIT_ALERT_SECS`` (whole seconds above zero); anything else gives 86400."""
+    raw = (os.environ if env is None else env).get(ENV_BOUND, "")
+    try:
+        secs = int(raw.strip())
+    except (ValueError, AttributeError):
+        secs = 0
+    return timedelta(seconds=secs if secs > 0 else DEFAULT_BOUND_SECS)
+
+
+def apply_alert(
+    answer: Answer,
+    repo: str,
+    state_dir: str | os.PathLike | None = None,
+    now: datetime | None = None,
+    env: Mapping[str, str] | None = None,
+) -> Answer:
+    """``answer`` with ``alert`` set by the waiting state; see the module text."""
+    if answer.answer == "unknown":
+        return answer
+    now = now or utc_now()
+    try:
+        since, last = store.read_times(repo, state_dir)
+    except store.StandingStateError:
+        return answer  # an unreadable state file: no alert, nothing written
+    if answer.answer in ("keep", "create"):
+        if since is not None or last is not None:
+            store.write_times(repo, None, None, state_dir)
+        return answer
+    if since is None:
+        since = now
+        store.write_times(repo, since, last, state_dir)
+    if now - since <= alert_bound(env):
+        return answer
+    if last is not None and (now - last).total_seconds() < REPEAT_SECS:
+        return answer
+    store.write_times(repo, since, now, state_dir)
+    return dataclasses.replace(answer, alert=True)

diff --git a/tests/cli/test_coordinator_standing_alert.py b/tests/cli/test_coordinator_standing_alert.py
new file mode 100644
index 000000000..e08c4b3fa
--- /dev/null
+++ b/tests/cli/test_coordinator_standing_alert.py
@@ -0,0 +1,165 @@
+"""Task 6 of issue 1399: the waiting state and the 24-hour alert."""
+
+from __future__ import annotations
+
+import importlib
+import json
+import os
+from datetime import datetime, timedelta, timezone
+
+import pytest
+
+from superclaude.cli.coord_standing import decide, store, waiting
+from superclaude.cli.coord_standing.decide import Answer
+
+REPO = "IronClaude"
+T0 = datetime(2026, 12, 15, 8, 0, 0, tzinfo=timezone.utc)
+HOUR = timedelta(hours=1)
+WAIT = Answer("wait", "record-no-terminal")
+AMBIGUOUS = Answer("ambiguous", "saved-evidence-blocks-create")
+KEEP = Answer("keep", "standing-connected", "s1")
+CREATE = Answer("create", "no-prior-session")
+UNKNOWN = Answer("unknown", "unreadable-input")
+
+
+def step(answer, state, when, env=None):
+    return waiting.apply_alert(answer, REPO, state, when, env or {})
+
+
+@pytest.mark.parametrize("held", [WAIT, AMBIGUOUS])
+def test_the_alert_follows_the_bound_and_repeats_once_per_24_hours(tmp_path, held):
+    assert step(held, tmp_path, T0).alert is False  # first run: waiting_since written
+    assert step(held, tmp_path, T0 + 23 * HOUR).alert is False  # before the bound
+    assert (
+        step(held, tmp_path, T0 + 24 * HOUR).alert is False
+    )  # at the bound: not yet exceeded
+    first = step(held, tmp_path, T0 + 25 * HOUR)
+    assert first.alert is True  # the first run after the bound
+    assert (first.answer, first.reason) == (held.answer, held.reason)
+    assert (
+        step(held, tmp_path, T0 + 30 * HOUR).alert is False
+    )  # within 24 h of last_alert
+    assert step(held, tmp_path, T0 + 48 * HOUR).alert is False  # 23 h after the alert
+    assert step(held, tmp_path, T0 + 49 * HOUR).alert is True  # 24 h after last_alert
+
+
+def test_the_times_persist_across_a_new_process(tmp_path):
+    step(WAIT, tmp_path, T0)
+    since, last = store.read_times(REPO, tmp_path)
+    assert (since, last) == (T0, None)
+    importlib.reload(
+        waiting
+    )  # a re-created module object holds nothing: the file is the state
+    assert waiting.apply_alert(WAIT, REPO, tmp_path, T0 + 25 * HOUR, {}).alert is True
+    since, last = store.read_times(REPO, tmp_path)
+    assert (since, last) == (T0, T0 + 25 * HOUR)
+    on_disk = json.loads(store.state_path(REPO, tmp_path).read_text())
+    assert on_disk["waiting_since"] == "2026-12-15T08:00:00Z"
+    assert on_disk["last_alert"] == "2026-12-16T09:00:00Z"
+
+
+@pytest.mark.parametrize("done", [KEEP, CREATE])
+def test_keep_and_create_clear_both_times(tmp_path, done):
+    step(WAIT, tmp_path, T0)
+    step(WAIT, tmp_path, T0 + 25 * HOUR)
+    assert store.read_times(REPO, tmp_path)[1] is not None
+    got = step(done, tmp_path, T0 + 26 * HOUR)
+    assert got.alert is False
+    assert store.read_times(REPO, tmp_path) == (None, None)
+    # waiting again starts a new count
+    assert step(WAIT, tmp_path, T0 + 27 * HOUR).alert is False
+    assert store.read_times(REPO, tmp_path) == (T0 + 27 * HOUR, None)
+
+
+def test_keep_with_no_state_file_creates_none(tmp_path):
+    step(KEEP, tmp_path, T0)
+    assert list(tmp_path.iterdir()) == []
+
+
+def test_unknown_neither_sets_nor_clears(tmp_path):
+    assert step(UNKNOWN, tmp_path, T0).alert is False
+    assert list(tmp_path.iterdir()) == []
+    step(WAIT, tmp_path, T0)
+    before = store.state_path(REPO, tmp_path).read_bytes()
+    assert step(UNKNOWN, tmp_path, T0 + 99 * HOUR).alert is False
+    assert store.state_path(REPO, tmp_path).read_bytes() == before
+
+
+def test_a_failed_launch_waits_and_the_alert_follows_the_same_bound(tmp_path):
+    state, tabs, projects = tmp_path / "state", tmp_path / "tabs", tmp_path / "projects"
+    for p in (state, tabs, projects):
+        p.mkdir()
+    store.try_create_marker(REPO, state, T0)  # begin-create ran, the launch failed
+    terminals = tmp_path / "terminals.json"
+    terminals.write_text(json.dumps({"ok": True, "result": {"terminals": []}}))
+    inputs = dict(
+        worktree_path="/w/IronClaude/Coordinator",
+        worktree_id="r::/w/IronClaude/Coordinator",
+        terminals_json=terminals,
+        state_dir=state,
+        tab_records_dir=tabs,
+        projects_dir=projects,
+    )
+    first = decide.answer(REPO, **inputs)
+    assert (first.answer, first.reason) == ("wait", "marker-spent")
+    assert waiting.apply_alert(first, REPO, state, T0, {}).alert is False
+    again = decide.answer(REPO, **inputs)
+    assert waiting.apply_alert(again, REPO, state, T0 + 25 * HOUR, {}).alert is True
+
+
+def test_the_env_bound_moves_the_bound(tmp_path):
+    env = {"COORD_WAIT_ALERT_SECS": "600"}
+    step(WAIT, tmp_path, T0, env)
+    assert step(WAIT, tmp_path, T0 + timedelta(seconds=600), env).alert is False
+    assert step(WAIT, tmp_path, T0 + timedelta(seconds=601), env).alert is True
+
+
+@pytest.mark.parametrize("bad", ["", "abc", "0", "-5", "1.5", " ", "1e3"])
+def test_an_invalid_bound_falls_back_to_86400_and_does_not_crash(tmp_path, bad):
+    env = {"COORD_WAIT_ALERT_SECS": bad}
+    assert waiting.alert_bound(env) == timedelta(seconds=86400)
+    step(WAIT, tmp_path, T0, env)
+    assert step(WAIT, tmp_path, T0 + 23 * HOUR, env).alert is False
+    assert step(WAIT, tmp_path, T0 + 25 * HOUR, env).alert is True
+
+
+def test_the_bound_is_read_from_the_process_environment(tmp_path, monkeypatch):
+    monkeypatch.setenv("COORD_WAIT_ALERT_SECS", "120")
+    assert waiting.alert_bound() == timedelta(seconds=120)
+    monkeypatch.delenv("COORD_WAIT_ALERT_SECS")
+    assert waiting.alert_bound() == timedelta(seconds=86400)
+
+
+def test_the_answer_functions_do_not_need_the_state_folder(tmp_path):
+    state = tmp_path / "does-not-exist"
+    terminals = tmp_path / "terminals.json"
+    terminals.write_text(json.dumps({"ok": True, "result": {"terminals": []}}))
+    got = decide.answer(
+        REPO,
+        worktree_path="/w/IronClaude/Coordinator",
+        worktree_id="r::/w/IronClaude/Coordinator",
+        terminals_json=terminals,
+        state_dir=state,
+        tab_records_dir=tmp_path / "tabs-none",
+        projects_dir=tmp_path / "projects-none",
+    )
+    assert (got.answer, got.reason) == ("create", "no-prior-session")
+    assert not state.exists()  # the alert step is the only writer of the state file
+
+
+def test_an_unreadable_state_file_gives_no_alert_and_no_write(tmp_path):
+    store.state_path(REPO, tmp_path).write_text("not json")
+    before = store.state_path(REPO, tmp_path).read_bytes()
+    assert step(WAIT, tmp_path, T0 + 99 * HOUR).alert is False
+    assert step(KEEP, tmp_path, T0 + 99 * HOUR).alert is False
+    assert store.state_path(REPO, tmp_path).read_bytes() == before
+
+
+@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores file modes")
+def test_a_state_file_that_cannot_be_written_raises(tmp_path):
+    tmp_path.chmod(0o500)
+    try:
+        with pytest.raises(store.StandingWriteError):
+            waiting.apply_alert(WAIT, REPO, tmp_path, T0, {})
+    finally:
+        tmp_path.chmod(0o700)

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
