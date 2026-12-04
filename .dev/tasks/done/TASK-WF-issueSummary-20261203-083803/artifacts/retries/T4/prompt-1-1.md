eed694bab6788f1b4551d219529ff25594155337
Review one task for spec compliance.

Task brief: Task T4 (Task 4). Section of the plan:

## Task 4: Take the budget window start before the automation is created

In `tests/paid/harness.py`, `install_real_net` sets `self.net_installed_at = time.time()` after `self.orca.call(*argv)` returns (about line 454), and `adopt_automation_sessions` drops every transcript whose `st_mtime` is before that value (about line 470). The automation's first run can write before the reply returns, so its spend escapes the budget. Take the start time before the create call, minus a small skew margin of 30 seconds held in a named module constant, and keep it in `net_installed_at`.

Add a test in `tests/paid/test_harness.py` next to `test_automation_sessions_join_the_budget_once` (about line 358): a fake projects folder with a transcript whose `st_mtime` lies between the start taken before create and the time the create call returns is adopted, and one older than the margin is not. The existing test, which sets `net_installed_at` by hand, keeps passing.

Acceptance criteria:
T4.AC1: `uv run pytest tests/paid/test_harness.py tests/paid/test_budget.py -v` passes, including the new between-the-two-times test, which fails on the old code.
T4.AC2: A transcript older than the start minus the margin is still left out, so unrelated old sessions in the scratch worktree folder are not billed to the suite.
Global constraints: ## Constraints

- Start from origin/integration (PR 1117 is merged, commit 806810a3a); this worktree already has it.
- The owner lifted the budget cap for this issue's paid runs, and live model runs that are part of this plan are approved. Any flip of a setting still needs its own card.
- Work only on the four findings, the `[ASK-RELAY]` line, the cap overrides the lifted budget needs and the paid rerun. The four findings are fixed and unit-tested without paid spend before any paid run.
- Decision on how the `[ASK-RELAY]` line is produced (the source says it must be taken before any paid rerun): the owner's approval of this plan, given by running its implement command, is that decision. It is option a (keep the model coordinator and harden its brief) plus option c (a missing line fails with the coordinator's reply attached). Having the harness print the line itself (option b) changes what case C1 proves and is not used without the owner's approval in chat. The relay body needs no change: its first line already is the `[ASK-RELAY]` line (`tests/asks/test_asks.py:288`).
- Paid cases C0 to C6 run under the suite's existing rules: `--paid-run` and `IRONCLAUDE_PAID_RUN=1`, no Opus model id, a skipped case is never a pass.
- Python is run with `uv run` only.
Start sha: eed694bab6788f1b4551d219529ff25594155337
Diff against the start snapshot: diff --git a/tests/paid/harness.py b/tests/paid/harness.py
index cb13df221..fe32ec5ff 100644
--- a/tests/paid/harness.py
+++ b/tests/paid/harness.py
@@ -52,6 +52,10 @@ DELIVERY_LIMIT_S = (
 )
 GRACE_S = 120  # extra waiting time so a late relay is measured, not missed
 RELAY_EVERY_S = 300
+# the automation's budget window starts this long BEFORE the create call, so a first run that
+# writes before the reply returns is still counted (issue 1118, finding 4); the margin covers the
+# clock skew between this process and the files' modification times
+NET_START_SKEW_S = 30
 CONTRACT = "WORKER-CONTRACT.md"
 EXPECTED_USD = {
     "C0": 0.5,
@@ -445,13 +449,16 @@ class Suite:
             f"Run this command once and report its output, nothing else: {self.net_command('send')}"
         )
         argv.remove("--json")
+        # taken BEFORE the create call: the automation's first run can start and write its
+        # transcript before the reply returns, and that spend must still be counted
+        started_at = time.time() - NET_START_SKEW_S
         reply = self.orca.call(*argv)
         net_id = find_key(reply, "id")
         if not isinstance(net_id, str):
             raise HarnessError("no automation id in the automations create reply")
         self.net_id = net_id
         self.net_name = name
-        self.net_installed_at = time.time()
+        self.net_installed_at = started_at
         return net_id
 
     def adopt_automation_sessions(self) -> list[Session]:
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 0486d73e8..3e57d98eb 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -3,6 +3,7 @@
 from __future__ import annotations
 
 import json
+import os
 import subprocess
 from datetime import datetime, timedelta, timezone
 from pathlib import Path
@@ -377,6 +378,43 @@ def test_automation_sessions_join_the_budget_once(tmp_path, monkeypatch):
     assert suite.adopt_automation_sessions() == []  # never twice
 
 
+def test_the_budget_window_starts_before_the_automation_is_created(
+    tmp_path, monkeypatch
+):
+    """Issue 1118 finding 4: a first run that writes before the create reply returns still counts."""
+    clock = [1000.0]
+    home = tmp_path / "home"
+    folder = home / ".claude" / "projects" / "-scratch"
+    folder.mkdir(parents=True)
+
+    def runner(args):
+        if args[:2] == ["automations", "create"]:
+            clock[0] = (
+                1005.0  # the create call takes 5 s; the first run writes during it
+            )
+            for name, mtime in (("between", 1002.0), ("old", 900.0)):
+                (folder / f"{name}.jsonl").write_text("{}")
+                os.utime(folder / f"{name}.jsonl", (mtime, mtime))
+            return 0, json.dumps(
+                {"ok": True, "result": {"automation": {"id": "auto_1"}}}
+            )
+        return 0, json.dumps({"ok": True, "result": {}})
+
+    monkeypatch.setattr(harness.time, "time", lambda: clock[0])
+    monkeypatch.setattr(harness.Path, "home", classmethod(lambda cls: home))
+    suite = harness.Suite(
+        repo=Path("/repo"), work=tmp_path, evidence=tmp_path / "ev", orca=Orca(runner)
+    )
+    suite.run_id, suite.worktree = "run_0123456789ab", Path("/scratch")
+    suite.install_real_net()
+    assert harness.NET_START_SKEW_S == 30
+    assert suite.net_installed_at == 1000.0 - harness.NET_START_SKEW_S  # not 1005.0
+    adopted = [s.session_id for s in suite.adopt_automation_sessions()]
+    # the transcript written during the create call is adopted (the old code, which took the time
+    # after create, would have dropped it); one older than the start minus the margin is not
+    assert adopted == ["between"]
+
+
 def test_an_outstanding_bash_call_needs_its_tool_use_and_no_result(tmp_path):
     def tool_use(tid, cmd):
         return {

Codegraph context
index_state: fresh
checked_at: 2026-12-03T08:53:38Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1118
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1118
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor, `\bnet_installed_at\b` and `\binstall_real_net\b` over the repo): `net_installed_at` is read only in `adopt_automation_sessions` (tests/paid/harness.py, in the file of the diff) and set by hand in tests/paid/test_harness.py; `install_real_net` is called by the C5 case (tests/paid/test_terminal_asks_real.py, outside the diff, unchanged: it needs only the returned id) and by tests/paid/test_harness.py.

Task-owned evidence file that the AC name (package folder /home/coder/workspaces/worktrees/IronClaude/issue-1118/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-083803, cite as ./artifacts/<file>:<line>): ./artifacts/t4-tests.log (pytest of tests/paid/test_harness.py and tests/paid/test_budget.py). Read it yourself; it is task output, not a verdict.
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
