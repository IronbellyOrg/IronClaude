0573ce9c02868063a2de2e5b83c6cd4b81522482
Review one task for spec compliance.

Task brief: (task id T3; AC ids T3.AC1.. in the order of the Acceptance criteria bullets)
## Task 3: Fail the case at once when the coordinator sits on a question menu

Depends on: Task 2

Source requirement R3 and acceptance A3. In `tests/paid/harness.py` add `Suite.coordinator_on_menu(self) -> bool`: it reads the screen of `self.coordinator.handle` with `Suite.screen` and returns True when the screen holds both "Enter to select" and "Esc to cancel" (the footer of the `AskUserQuestion` menu in the captured screen `.dev/tasks/done/TASK-WF-designSpec-20261204-231345/artifacts/evidence/screens/C1-coordinator.txt`); it returns False when `self.coordinator` is None or has no handle, and when reading the screen raises `HarnessError` or `OSError`; it makes no model call. Change the probe inside `Suite.wait_relay` so that it still returns the message of the ask when one is found (a found message always wins), and otherwise raises `HarnessError` with a text that names the cause ("the coordinator opened a question menu instead of reading the relay messages") when `coordinator_on_menu()` is True. `HarnessError` is the stop signal of the suite: the `case` context manager in `tests/paid/test_terminal_asks_real.py` sets `suite.halted`, so every later case is skipped with its existing "OPEN BLOCKER" message and no further wait is spent. `Suite.wait_relay` has one caller, `delivered_within_limit` in `tests/paid/test_terminal_asks_real.py`, which needs no change.

Tests that run the real `wait_relay` must stay green: `test_wait_relay_returns_the_earliest_relay_message_or_none` in `tests/paid/test_harness.py` builds a `Session` with the handle "h", so its `Suite.screen` must be patched to a normal screen (the other tests stub `wait_relay` and are unaffected).

Acceptance criteria:
- A free test in `tests/paid/test_harness.py` holds, as a constant, a trimmed copy of the captured menu screen (its last lines, from the "Report format" question to "Esc to cancel") and a normal coordinator screen (a running Bash call); `coordinator_on_menu()` is True for the first and False for the second, False with no coordinator, and False when `Suite.screen` raises `HarnessError`.
- A free test shows that `wait_relay` raises `HarnessError` whose text names the question menu when the transcript holds no relay message for the ask and the screen is the menu, without sleeping (`time.sleep` patched to fail the test if called), and that it returns the message when the transcript holds one even though the screen is the menu.
- A free test shows that the suite stops as for any harness error: a case whose `wait_relay` raises `HarnessError` sets `suite.halted` through `case`, and the next `case` is skipped with the "OPEN BLOCKER" message.
- `test_wait_relay_returns_the_earliest_relay_message_or_none` and the other `wait_relay` tests of `tests/paid/test_harness.py` pass, and `uv run pytest tests/paid -q` passes.
Global constraints: - Scope is `tests/paid/` and this package. No file under `src/superclaude/` changes: `src/superclaude/cli/asks/`, `src/superclaude/cli/sweep/` and `src/superclaude/core/WORKER-CONTRACT.md` stay as they are. No `.claude/` path is edited or staged.
- Tasks 1 to 4 are free: no model call, no spend. Task 5 is the only spend and starts only on the go of the coordinator (COORD-IronClaude), as its stop rule says. The owner's standing rule (relayed 2026-12-08) is that live runs are approved; the caps in `tests/paid/budget.py` (25 USD, 600 calls) still apply.
- Task 5 runs C0 to C6 once. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- The work goes on branch `ironbelly/issue-1142-brief` (from `origin/integration`); the executor commits nothing and opens no pull request.
- The worker, sender and C2 sessions keep `AskUserQuestion`: the case C2 needs it, and the isolated HOME `settings.json` is shared by every session, so the deny goes on the coordinator's launch command only.
- UNVERIFIED until settled: whether the new brief wording alone is enough for every model run, and whether the deny flag parses as intended when it follows the prompt; the paid run in Task 5 settles both.
- Tests to change are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
Start sha: 0573ce9c02868063a2de2e5b83c6cd4b81522482
Diff against the start snapshot: diff --git a/tests/paid/harness.py b/tests/paid/harness.py
index 64f3260b5..0a3887d08 100644
--- a/tests/paid/harness.py
+++ b/tests/paid/harness.py
@@ -646,15 +646,37 @@ class Suite:
         assert self.coordinator is not None
         return self.coordinator.transcript or self.transcript(self.coordinator)
 
+    def coordinator_on_menu(self) -> bool:
+        """True when the coordinator's screen shows the footer of an ``AskUserQuestion`` menu
+        ("Enter to select" and "Esc to cancel"). Never raises and makes no model call: an
+        unreadable screen, or no coordinator, is ``False``."""
+        if self.coordinator is None or not self.coordinator.handle:
+            return False
+        try:
+            screen = self.screen(self.coordinator.handle)
+        except (HarnessError, OSError):
+            return False
+        return "Enter to select" in screen and "Esc to cancel" in screen
+
     def wait_relay(self, ask_id: str) -> timing.CheckMessage | None:
         """Wait for the relay message of ``ask_id`` in the coordinator's ``orchestration check``
-        results, up to the limit plus the grace time; the earliest message, or ``None``."""
-        found = self.wait_for(
-            lambda: timing.first_relay(
+        results, up to the limit plus the grace time; the earliest message, or ``None``.
+
+        A message that was found always wins. With none found, a coordinator that sits on a
+        question menu will never read the message: stop at once with that reason (a
+        ``HarnessError`` halts the suite) instead of waiting out the limit."""
+
+        def probe() -> timing.CheckMessage | None:
+            found = timing.first_relay(
                 timing.check_scan(self.coordinator_transcript()), ask_id
-            ),
-            DELIVERY_LIMIT_S + GRACE_S,
-        )
+            )
+            if found is None and self.coordinator_on_menu():
+                raise HarnessError(
+                    "the coordinator opened a question menu instead of reading the relay messages"
+                )
+            return found
+
+        found = self.wait_for(probe, DELIVERY_LIMIT_S + GRACE_S)
         return found if isinstance(found, timing.CheckMessage) else None
 
     def print_relay(
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 46566dd4e..bfd288f25 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -1220,10 +1220,100 @@ def suite_with_transcript(tmp_path, path=None, **fields):
     return suite
 
 
+# The last lines of the coordinator screen captured at the first paid rerun (the AskUserQuestion
+# menu of case C1), and a coordinator that is simply running its Bash check.
+MENU_SCREEN = """\
+ ☐ Report format
+│ A worker session asks: should the report use format A (short) or
+│ format B (long)?
+❯ 1. Format A (short)
+     Short report
+  2. Format B (long)
+     Long report
+  3. Type something.
+──────────────────────────────────────────────────────────────────
+  4. Chat about this
+Enter to select · ↑/↓ to navigate · Esc to cancel
+"""
+RUNNING_SCREEN = """\
+● Bash(orca-ide orchestration check --wait --timeout-ms 500000
+      --json)
+  ⎿  (timeout 10m)
+"""
+
+
+def test_coordinator_on_menu_reads_the_menu_footer_and_never_raises(
+    tmp_path, monkeypatch
+):
+    suite = suite_with_transcript(tmp_path, tmp_path / "t.jsonl")
+    monkeypatch.setattr(harness.Suite, "screen", lambda self, handle: MENU_SCREEN)
+    assert suite.coordinator_on_menu() is True
+    monkeypatch.setattr(harness.Suite, "screen", lambda self, handle: RUNNING_SCREEN)
+    assert suite.coordinator_on_menu() is False
+    assert (
+        suite_with_transcript(tmp_path).coordinator_on_menu() is False
+    )  # no coordinator
+
+    def unreadable(self, handle):
+        raise HarnessError("terminal read failed")
+
+    monkeypatch.setattr(harness.Suite, "screen", unreadable)
+    assert suite.coordinator_on_menu() is False
+
+    def os_error(self, handle):
+        raise OSError("gone")
+
+    monkeypatch.setattr(harness.Suite, "screen", os_error)
+    assert suite.coordinator_on_menu() is False
+
+
+def no_sleep_allowed(monkeypatch):
+    def fail(seconds):
+        raise AssertionError(f"slept {seconds} s")
+
+    monkeypatch.setattr(harness.time, "sleep", fail)
+
+
+def test_wait_relay_names_the_question_menu_at_once_unless_a_message_was_found(
+    tmp_path, monkeypatch
+):
+    no_sleep_allowed(monkeypatch)
+    monkeypatch.setattr(harness.Suite, "screen", lambda self, handle: MENU_SCREEN)
+    empty = write_transcript(tmp_path / "empty.jsonl", [])
+    with pytest.raises(HarnessError, match="question menu"):
+        suite_with_transcript(tmp_path, empty).wait_relay(ASK)
+    # a message that was found always wins, even on a menu screen
+    path = check_file(tmp_path, (60, "t1", check_text([relay_message(msg_id="m1")])))
+    got = suite_with_transcript(tmp_path, path).wait_relay(ASK)
+    assert got is not None and got.message_id == "m1"
+
+
+def test_a_question_menu_stops_the_suite_through_case(tmp_path, monkeypatch):
+    from tests.paid import test_terminal_asks_real as real
+
+    no_sleep_allowed(monkeypatch)
+    monkeypatch.setattr(harness.Suite, "screen", lambda self, handle: MENU_SCREEN)
+    empty = write_transcript(tmp_path / "empty.jsonl", [])
+    suite = suite_with_transcript(tmp_path, empty)
+    (tmp_path / "ev").mkdir()
+    suite.halted, suite.notes = "", {}
+    monkeypatch.setattr(suite, "check_budget", lambda case=None: None)
+    with pytest.raises(HarnessError, match="question menu"):
+        with real.case(suite, "C1"):
+            suite.wait_relay(ASK)
+    assert "question menu" in suite.halted
+    assert (tmp_path / "ev" / "C1.json").is_file()
+    with pytest.raises(pytest.skip.Exception, match="OPEN BLOCKER"):
+        with real.case(suite, "C2"):
+            raise AssertionError("a halted suite must skip the next case")
+
+
 def test_wait_relay_returns_the_earliest_relay_message_or_none(tmp_path, monkeypatch):
     monkeypatch.setattr(harness, "DELIVERY_LIMIT_S", 0)  # one probe, no 720 s wait
     monkeypatch.setattr(harness, "GRACE_S", 0)
     monkeypatch.setattr(harness.time, "sleep", lambda s: None)
+    # the coordinator screen is a normal one: the probe also reads it when no message is found
+    monkeypatch.setattr(harness.Suite, "screen", lambda self, handle: RUNNING_SCREEN)
     path = check_file(
         tmp_path,
         (200, "t2", check_text([relay_message(msg_id="m2")], delivery="delivery_2")),

Codegraph context
index_state: fresh
checked_at: 2026-12-08T16:02:58Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents of the changed symbol Suite.wait_relay not in the touched set: its one production caller is delivered_within_limit at tests/paid/test_terminal_asks_real.py:125 (Read: message = suite.wait_relay(ask_id); unchanged, the plan says it needs no change); the case context manager (tests/paid/test_terminal_asks_real.py:82-101) turns a HarnessError into suite.halted and the next case is skipped with "OPEN BLOCKER" (Read, lines 84-93). Stubs of wait_relay in tests/paid/test_harness.py are in the touched file.
Evidence files of this task (untracked, in the package): .dev/tasks/to-do/TASK-WF-briefFixSource-20261208-155926/artifacts/t3-test.log (uv run pytest tests/paid -q: 153 passed, 8 skipped), artifacts/t3-lint.log (ruff check and format check pass). The captured menu screen the fixture is trimmed from: .dev/tasks/done/TASK-WF-designSpec-20261204-231345/artifacts/evidence/screens/C1-coordinator.txt.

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
