ef8f0483d6b3bc271205a255951c5a9f5bae1142
Review one task for spec compliance.

Task brief: (task id T4; AC ids T4.AC1.. in the order of the Acceptance criteria bullets)
## Task 4: Record the coordinator's tool calls in the case evidence and run the free gates

Depends on: Task 3

Source requirement R4 and acceptance A4, A5. In `tests/paid/timing.py` add `tool_names(path: Path) -> list[str]`: the names of the `tool_use` blocks of the assistant records of a transcript in file order (for example `["Bash", "AskUserQuestion"]`), the empty list for a missing or unreadable file, never raising; reuse `records(path)` and the record shape that `check_scan` already reads. Record the list where every case ends (F1), not in `delivered_within_limit`: Task 3 makes `wait_relay` raise on the menu before any line after it runs, and C0 and C3 never call that function. In the `finally` of `case` (`tests/paid/test_terminal_asks_real.py`), just before `suite.save(name, suite.notes)`, set `suite.notes["coordinator_tools"] = timing.tool_names(suite.coordinator.transcript)` only when `suite.coordinator` is not None and its `transcript` is already set, and leave the key out otherwise (F1, N1). Do not call `suite.coordinator_transcript()` there: when the path is not resolved yet it waits up to 120 s and raises `HarnessError`, which would replace the case's own error and skip `suite.save` (N1). `delivered_within_limit` is not changed.

Acceptance criteria:
- A free test in `tests/paid/test_harness.py` shows `tool_names` giving `["Bash", "AskUserQuestion"]` for a small transcript file built like the one in the existing `check_file` helper with one `Bash` and one `AskUserQuestion` call, `[]` for a missing path and `[]` for a file that is not JSON.
- A free test (F1) enters the real `case` context with a suite whose coordinator transcript holds one `Bash` and one `AskUserQuestion` call, raises the Task 3 menu `HarnessError` inside it, and shows that the error propagates, `suite.halted` is set, and the saved `<case>.json` holds `coordinator_tools == ["Bash", "AskUserQuestion"]`; a second run with `suite.coordinator` None saves the case without that key and without a new error. A third run with `suite.coordinator` set but its `transcript` None (N1) enters the real `case` and raises a plain `AssertionError` inside it, and a fourth does the same with `BudgetStop`: each time the original error propagates unchanged, the case JSON is still written, the key is absent, and no wait happens (`Suite.transcript` and `time.sleep` patched to fail the test if called).
- `uv run pytest tests/paid -q`, `make lint` and `make test` pass; `uv run ruff format --check src/ tests/` is clean.
- `git status --short` shows no changed path outside `tests/paid/` and this package, and no `.claude/` path.
Global constraints: - Scope is `tests/paid/` and this package. No file under `src/superclaude/` changes: `src/superclaude/cli/asks/`, `src/superclaude/cli/sweep/` and `src/superclaude/core/WORKER-CONTRACT.md` stay as they are. No `.claude/` path is edited or staged.
- Tasks 1 to 4 are free: no model call, no spend. Task 5 is the only spend and starts only on the go of the coordinator (COORD-IronClaude), as its stop rule says. The owner's standing rule (relayed 2026-12-08) is that live runs are approved; the caps in `tests/paid/budget.py` (25 USD, 600 calls) still apply.
- Task 5 runs C0 to C6 once. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- The work goes on branch `ironbelly/issue-1142-brief` (from `origin/integration`); the executor commits nothing and opens no pull request.
- The worker, sender and C2 sessions keep `AskUserQuestion`: the case C2 needs it, and the isolated HOME `settings.json` is shared by every session, so the deny goes on the coordinator's launch command only.
- UNVERIFIED until settled: whether the new brief wording alone is enough for every model run, and whether the deny flag parses as intended when it follows the prompt; the paid run in Task 5 settles both.
- Tests to change are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
Start sha: ef8f0483d6b3bc271205a255951c5a9f5bae1142
Diff against the start snapshot: diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index bfd288f25..9c142cb2f 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -1308,6 +1308,99 @@ def test_a_question_menu_stops_the_suite_through_case(tmp_path, monkeypatch):
             raise AssertionError("a halted suite must skip the next case")
 
 
+# --- the coordinator's tool calls in the case evidence (issue 1142 follow-up, Task 4) -----------
+
+
+def ask_user_question_use(seconds: int, tool_id: str) -> dict:
+    block = {"type": "tool_use", "id": tool_id, "name": "AskUserQuestion", "input": {}}
+    return {
+        "type": "assistant",
+        "uuid": f"a-{tool_id}",
+        "timestamp": at(seconds),
+        "message": {"content": [block]},
+    }
+
+
+def test_tool_names_lists_the_tool_calls_in_file_order_and_never_raises(tmp_path):
+    path = write_transcript(
+        tmp_path / "c.jsonl",
+        [bash_use(1, "t1", "ls"), ask_user_question_use(2, "t2")],
+    )
+    assert timing.tool_names(path) == ["Bash", "AskUserQuestion"]
+    assert timing.tool_names(tmp_path / "missing.jsonl") == []
+    not_json = tmp_path / "bad.jsonl"
+    not_json.write_text("this is not json\n{oops", encoding="utf-8")
+    assert timing.tool_names(not_json) == []
+
+
+def case_suite(tmp_path, monkeypatch, coordinator_transcript=None, coordinator=True):
+    """A real Suite for the real `case` context: the budget check is off, the evidence dir exists."""
+    suite = suite_with_transcript(tmp_path, coordinator_transcript)
+    if (
+        coordinator and coordinator_transcript is None
+    ):  # a coordinator whose path is unresolved
+        suite.coordinator = harness.Session("coordinator", "sonnet", "sid", "h")
+    (tmp_path / "ev").mkdir(exist_ok=True)
+    suite.halted, suite.notes = "", {}
+    monkeypatch.setattr(suite, "check_budget", lambda case=None: None)
+    return suite
+
+
+def saved_case(tmp_path, name: str) -> dict:
+    return json.loads((tmp_path / "ev" / f"{name}.json").read_text(encoding="utf-8"))
+
+
+def test_case_saves_the_coordinators_tools_when_the_question_menu_stops_the_suite(
+    tmp_path, monkeypatch
+):
+    from tests.paid import test_terminal_asks_real as real
+
+    no_sleep_allowed(monkeypatch)
+    monkeypatch.setattr(harness.Suite, "screen", lambda self, handle: MENU_SCREEN)
+    path = write_transcript(
+        tmp_path / "c.jsonl",
+        [bash_use(1, "t1", "ls"), ask_user_question_use(2, "t2")],
+    )
+    suite = case_suite(tmp_path, monkeypatch, path)
+    with pytest.raises(HarnessError, match="question menu"):
+        with real.case(suite, "C1"):
+            suite.wait_relay(ASK)
+    assert "question menu" in suite.halted
+    assert saved_case(tmp_path, "C1")["coordinator_tools"] == [
+        "Bash",
+        "AskUserQuestion",
+    ]
+    # no coordinator: the case is saved without the key and without a new error
+    bare = case_suite(tmp_path, monkeypatch, coordinator=False)
+    with real.case(bare, "C2"):
+        pass
+    assert "coordinator_tools" not in saved_case(tmp_path, "C2")
+
+
+@pytest.mark.parametrize("error", ["assertion", "budget"])
+def test_case_keeps_its_own_error_and_saves_when_the_coordinator_path_is_unresolved(
+    tmp_path, monkeypatch, error
+):
+    from tests.paid import test_terminal_asks_real as real
+
+    def waited(*args, **kwargs):
+        raise AssertionError("the finally must not wait for the transcript")
+
+    no_sleep_allowed(monkeypatch)
+    monkeypatch.setattr(harness.Suite, "transcript", waited)
+    suite = case_suite(tmp_path, monkeypatch)  # a coordinator whose transcript is None
+    assert suite.coordinator is not None and suite.coordinator.transcript is None
+    raised = (
+        AssertionError("the case's own failure")
+        if error == "assertion"
+        else real.BudgetStop("cap")
+    )
+    with pytest.raises(type(raised), match=str(raised)):
+        with real.case(suite, "C3"):
+            raise raised
+    assert "coordinator_tools" not in saved_case(tmp_path, "C3")
+
+
 def test_wait_relay_returns_the_earliest_relay_message_or_none(tmp_path, monkeypatch):
     monkeypatch.setattr(harness, "DELIVERY_LIMIT_S", 0)  # one probe, no 720 s wait
     monkeypatch.setattr(harness, "GRACE_S", 0)
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index 2d786bcc0..741310be6 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -98,6 +98,12 @@ def case(suite: Suite, name: str):
             suite.halted = str(stop)
         raise
     finally:
+        # The tools the coordinator called, from the transcript path that is already known: never
+        # `suite.coordinator_transcript()`, which waits up to 120 s and raises when the path is
+        # not resolved yet, and would replace the case's own error and skip the save below.
+        coordinator = suite.coordinator
+        if coordinator is not None and coordinator.transcript is not None:
+            suite.notes["coordinator_tools"] = timing.tool_names(coordinator.transcript)
         suite.save(name, suite.notes)
 
 
diff --git a/tests/paid/timing.py b/tests/paid/timing.py
index 13637a5c6..604cf8e7f 100644
--- a/tests/paid/timing.py
+++ b/tests/paid/timing.py
@@ -88,6 +88,29 @@ def selection_ask(path: Path) -> tuple[datetime, str, list[str]] | None:
     return None
 
 
+def tool_names(path: Path) -> list[str]:
+    """The names of the ``tool_use`` blocks of the assistant records, in file order (for example
+    ``["Bash", "AskUserQuestion"]``). Empty for a missing or unreadable file; never raises."""
+    try:
+        recs = records(path)
+    except (OSError, ValueError):
+        return []
+    names: list[str] = []
+    for rec in recs:
+        message = rec.get("message")
+        content = message.get("content") if isinstance(message, dict) else None
+        if rec.get("type") != "assistant" or not isinstance(content, list):
+            continue
+        for block in content:
+            if (
+                isinstance(block, dict)
+                and block.get("type") == "tool_use"
+                and isinstance(block.get("name"), str)
+            ):
+                names.append(block["name"])
+    return names
+
+
 def marker_ask_id(session_id: str, uuid: str, n: int = 0) -> str:
     return f"ask1:{session_id}:rec:{uuid}#{n}"
 

Codegraph context
index_state: fresh
checked_at: 2026-12-08T16:02:58Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents of the changed symbols not in the touched set: the case context manager (tests/paid/test_terminal_asks_real.py, touched) is used by the seven cases C0 to C6 in the same file; timing.tool_names is new (no other caller); Suite.coordinator and Session.transcript (tests/paid/harness.py:324 and :308, unchanged) are the attributes the new lines read. delivered_within_limit is not changed (Read: tests/paid/test_terminal_asks_real.py, the function starts with message = suite.wait_relay(ask_id)).
Evidence files of this task (untracked, in the package, .dev/tasks/to-do/TASK-WF-briefFixSource-20261208-155926/artifacts/): t4-test.log (uv run pytest tests/paid -q: 157 passed, 8 skipped); t4-lint.log (make lint rc=0 and uv run ruff format --check src/ tests/ rc=0); t4-make-test.log (make test: 1 failed, 34685 passed, 70 skipped; the one failure is tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero, caused by a stale gitignored .claude/skills/sc-implement-protocol copy that predates this task, as shown by its DIFFERS lines for SKILL.md, refs/ledger.md and refs/qa.md); t4-sync-dev.log (make sync-dev rc=0, approved by the coordinator, which rewrites only gitignored .claude/ copies; nothing under .claude/ is staged or changed in git status); t4-verify-sync-rerun.log (uv run pytest tests/cli/test_verify_sync_hooks.py -q: 8 passed after the sync). git status --short for tracked changes shows only tests/paid/harness.py, tests/paid/test_harness.py, tests/paid/test_terminal_asks_real.py and tests/paid/timing.py, and nothing under src/superclaude/cli/asks/.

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
