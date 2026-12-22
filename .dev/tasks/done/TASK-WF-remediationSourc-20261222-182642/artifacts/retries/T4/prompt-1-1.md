ceaf9f6f1abd7157108b4f9db7be23d1a5cb5e73
Review one task for spec compliance.

Task brief: ## Task 4: Bound the coordinator-run lookup by the Budget in src/superclaude/cli/sweep/inbox_source.py

Depends on: Task 3

Write the tests first in tests/sweep/test_inbox_source.py and run them on the unfixed code, saving the failing output to ./artifacts/t4-red.log. Add the 25 s slow-Orca test: a Budget with total_s 25 and a fake Orca that takes the real 30 s on the fake clock; the lookup must not start a process that can outlive the Budget, and the Budget must not end overrun. Add a parametrized test with 35 s left (no process starts and the reason is the time budget reached) and 45 s left (the lookup and the peek run and the Budget is not spent). Change the test near line 678 to Budget(total_s=50.0, per_call_s=1.0). Rewrite the test near line 390 so its fake run-list hook advances the Budget clock (start at total_s=45 and add about 38 s) and the cut-peek branch near lines 142 and 143 of inbox_source.py stays covered.

Then in src/superclaude/cli/sweep/inbox_source.py add the imports dataclasses and time, and make _coordinator_run (line 110) take the budget; the read function (line 125, call at line 131) passes it. Inside, compute room as time.monotonic() plus budget.left() minus budget.per_call_s and call find_coordinator_run with dataclasses.replace(ctx, deadline=min(ctx.deadline, room)). When the answer is unreadable with message equal to NO_TIME (imported inside the function from src/superclaude/cli/coord_watch/target.py) and room is below ctx.deadline, return the Budget reason from the existing _budget_reason helper; otherwise return the module's own text. Add a line to the inbox_source.py header saying the Budget reason shows the whole total. In docs/developer-guide/sweep-engine.md, beside line 58, add one sentence with the arithmetic: git read 10 s plus Orca read 30 s, the peek keeps per_call_s, so the Budget must hold 30 s plus per_call_s at the re-check.

Acceptance criteria:
- _coordinator_run in src/superclaude/cli/sweep/inbox_source.py takes the Budget and passes find_coordinator_run a context whose deadline is the smaller of the module deadline and the Budget room; src/superclaude/cli/coord_watch/target.py, src/superclaude/cli/engine/orca.py, src/superclaude/cli/asks/module.py and src/superclaude/cli/coord_watch/module.py are unchanged.
- The 25 s test and the 35 s case failed on the unfixed code (./artifacts/t4-red.log); the 45 s case is a guard that passes before and after (F1); all pass after the change (./artifacts/t4-green.log); the rewritten tests near lines 390 and 678 pass and the cut-peek branch is still exercised.
- uv run pytest tests/sweep tests/coord_watch/test_target.py tests/engine/test_callsite_inventory.py tests/engine/test_callsite_static.py -q passes, so the other callers of find_coordinator_run (src/superclaude/cli/asks/module.py and src/superclaude/cli/coord_watch/module.py) keep their 30 s rule.
- docs/developer-guide/sweep-engine.md holds the one-sentence arithmetic beside line 58.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/inbox_source.py:131


AC ids: the bullets under "Acceptance criteria:" in order are T4.AC1, T4.AC2, T4.AC3, T4.AC4, T4.AC5 (the Start state bullet).
Global constraints: - Change only the files named in the tasks; src/superclaude/cli/coord_watch/target.py, src/superclaude/cli/engine/orca.py, src/superclaude/cli/asks/module.py and src/superclaude/cli/coord_watch/module.py stay unchanged.
- Edit installed primitives only under src/superclaude/ and run make sync-dev afterwards; never stage anything under .claude/ and never stage .dev/issues/.
- Every new regression test is first run on the unfixed code and its failing output is saved under ./artifacts/ as negative evidence; after the fix the same test is run again and its passing output is saved beside it.
- The closure of the escape class stays unproven until an independent reviewer who did not write the change has reviewed it; that review is the executor's final review, not a task here.
Start sha: ceaf9f6f1abd7157108b4f9db7be23d1a5cb5e73
Diff against the start snapshot: diff --git a/docs/developer-guide/sweep-engine.md b/docs/developer-guide/sweep-engine.md
index 09be5ef54..8e9b6ffa6 100644
--- a/docs/developer-guide/sweep-engine.md
+++ b/docs/developer-guide/sweep-engine.md
@@ -55,7 +55,7 @@ Stage 3 (issue 1399) moves the ask relay onto the tick as the `asks` module: it
 
 `engine/registry.py` `validate` rejects a set of tick modules unless each has `timeout_s < cadence_s` and the timeouts plus 30 s fit in 240 s (Stage 1: 100 + 30 = 130; with `coord_watch`: 100 + 60 + 30 = 190; with `asks` too: 100 + 45 + 60 + 30 = 235, which is `TICK_OVERHEAD_S` plus the three `timeout_s` values). It also rejects a `needs` entry that names the module itself, an unknown module, a module that is not `engine-tick`, or one that comes later in `MODULES`.
 
-**The hand-off (issue 1347).** A module with `needs` is due exactly in a tick where every need was due, and `--module NAME` also runs the modules `NAME` needs. The worker keeps each module's `ModuleOutput` in memory for the rest of the tick and gives it to the dependent as `ctx.upstream`; a dependent whose need did not end `success` or `degraded` is skipped and its record stays as it was. The sweep module puts its parsed scan in `payload["sweep"]`; `coord_watch` reads that and writes nothing under the checkout. The watcher's own data is `watch.json` in its state folder. Its reason tokens, shown by `superclaude engine status`, are `state_invalid`, `send_refused`, `send_uncertain`, `not_seeded` (a first scan that was read but is not complete, so no `watch.json` exists yet), `run_mismatch`, `input_unusable`, `watch_degraded` and `stuck_partial` (a row left unread for 6 scans in a row, so the watcher's coverage has stalled). `run_mismatch` means the coordinator Run named `COORD-<RepoName>` was not found, was ambiguous (two or more), could not be read, or there was no time to look for it (under 30 s of the module's time left), so nothing is sent and no state changes; the payload `detail` says which. The watcher finds that Run itself, with `orchestration run-list --json` and `git -C <root> remote get-url origin` (`target.py`, once per tick that has a usable scan), so the number of Runs in the scan no longer matters; the lookup also finds a coordinator Run that has been idle for more than 7 days, which the sweep's own ledger fallback would leave out. An unusable scan still ends `input_unusable` before any lookup, and a pending wake is resent to the Run it was first addressed to. A damaged `watch.json` (an unreadable file, an unknown version, or an entry the detector could not read) is left untouched and ends as `state_invalid` until the owner runs the recovery entry of the runbook; a `watch.json.invalid-*` file is renamed to `watch.json.recovered-*` by the first tick that finds a valid state with no recovery bootstrap waiting, so a run that died after the bootstrap was accepted does not leave it behind.
+**The hand-off (issue 1347).** A module with `needs` is due exactly in a tick where every need was due, and `--module NAME` also runs the modules `NAME` needs. The worker keeps each module's `ModuleOutput` in memory for the rest of the tick and gives it to the dependent as `ctx.upstream`; a dependent whose need did not end `success` or `degraded` is skipped and its record stays as it was. The sweep module puts its parsed scan in `payload["sweep"]`; `coord_watch` reads that and writes nothing under the checkout. The watcher's own data is `watch.json` in its state folder. Its reason tokens, shown by `superclaude engine status`, are `state_invalid`, `send_refused`, `send_uncertain`, `not_seeded` (a first scan that was read but is not complete, so no `watch.json` exists yet), `run_mismatch`, `input_unusable`, `watch_degraded` and `stuck_partial` (a row left unread for 6 scans in a row, so the watcher's coverage has stalled). `run_mismatch` means the coordinator Run named `COORD-<RepoName>` was not found, was ambiguous (two or more), could not be read, or there was no time to look for it (under 30 s of the module's time left), so nothing is sent and no state changes; the payload `detail` says which. The watcher finds that Run itself, with `orchestration run-list --json` and `git -C <root> remote get-url origin` (`target.py`, once per tick that has a usable scan), so the number of Runs in the scan no longer matters (the sweep's inbox source, `sweep/inbox_source.py`, runs the same lookup inside the sweep Budget: the git read takes up to 10 s and the Orca read up to 30 s, and the peek after it keeps `per_call_s`, so the Budget must hold 30 s plus `per_call_s` when the lookup starts, and a Budget that does not is reported as unscanned with the Budget reason); the lookup also finds a coordinator Run that has been idle for more than 7 days, which the sweep's own ledger fallback would leave out. An unusable scan still ends `input_unusable` before any lookup, and a pending wake is resent to the Run it was first addressed to. A damaged `watch.json` (an unreadable file, an unknown version, or an entry the detector could not read) is left untouched and ends as `state_invalid` until the owner runs the recovery entry of the runbook; a `watch.json.invalid-*` file is renamed to `watch.json.recovered-*` by the first tick that finds a valid state with no recovery bootstrap waiting, so a run that died after the bootstrap was accepted does not leave it behind.
 
 **How an output becomes a status** (applied by `engine/worker.py`): `ok` false, an exception, or an exception past the module's deadline is `failed`; `ok` true with a `reason` is `degraded` and the reason is the `reason_code`; anything else is `success`. Only `success` moves `last_success_at` and `last_complete_scan_at`. A kill writes nothing: the record stays `running` and the next tick marks it `interrupted`. For the sweep module `degraded` means the published payload's `ask_coverage.complete` is not the boolean `true`, or `latest.json` was not written (the owner kept this rule on 2026-12-13, see the open items).
 
diff --git a/src/superclaude/cli/sweep/inbox_source.py b/src/superclaude/cli/sweep/inbox_source.py
index 6caf65080..d64ec22d0 100644
--- a/src/superclaude/cli/sweep/inbox_source.py
+++ b/src/superclaude/cli/sweep/inbox_source.py
@@ -11,6 +11,9 @@ before the process starts; a consuming read has no template.
 The coordinator Run is found as the watcher finds it (``coord_watch.target.find_coordinator_run``: the one
 Run whose objective starts with ``COORD-<RepoName>``). A message whose sender is the watcher's wake
 (``coord-watch``) or the ask relay (``ask-relay``) is left out: the wake is itself an inbox message.
+The lookup is bounded by the sweep Budget as well as the module deadline (it needs 30 s plus the peek's
+``per_call_s``); when the Budget cannot hold it, the source is unscanned with the Budget reason, which
+shows the whole Budget total, not the seconds left.
 
 A Run that cannot be found, a failed call, a timeout, an unusable reply or a spent time budget records the
 source as unscanned with a reason (unknown coverage), never as messages disappearing, and never blocks the
@@ -20,8 +23,10 @@ the inbox was read, which is not a change.
 
 from __future__ import annotations
 
+import dataclasses
 import json
 import re
+import time
 
 from superclaude.cli.engine.allowlist import ArgvRejected
 from superclaude.cli.engine.contract import ModuleContext
@@ -107,15 +112,28 @@ def parse(text: str, run: str) -> tuple[InboxMessage, ...] | None:
     return tuple(found[i] for i in sorted(found))
 
 
-def _coordinator_run(ctx: ModuleContext) -> tuple[str | None, str]:
-    """The id of the coordinator Run, or ``(None, why not)``."""
+def _coordinator_run(
+    ctx: ModuleContext, budget: probes.Budget
+) -> tuple[str | None, str]:
+    """The id of the coordinator Run, or ``(None, why not)``.
+
+    The lookup (git 10 s, then Orca 30 s) is bounded by the module deadline and by the sweep Budget:
+    its deadline is the earlier of the two, the Budget's side leaving ``per_call_s`` for the peek.
+    So no lookup starts that the Budget cannot hold together with the peek, and a lookup stopped
+    for that reason is reported as the Budget (issue 1618, G2).
+    """
     # imported here, not at module level: ``target`` imports the ask relay, which imports this package
-    from superclaude.cli.coord_watch.target import find_coordinator_run
+    from superclaude.cli.coord_watch.target import NO_TIME, find_coordinator_run
 
+    room = time.monotonic() + budget.left() - budget.per_call_s
     try:
-        found = find_coordinator_run(ctx)
+        found = find_coordinator_run(
+            dataclasses.replace(ctx, deadline=min(ctx.deadline, room))
+        )
     except ArgvRejected as exc:
         return None, str(exc)
+    if found.kind == "unreadable" and found.message == NO_TIME and room < ctx.deadline:
+        return None, _budget_reason(budget)
     if found.kind != "found" or found.run_id is None:
         detail = f": {found.message}" if found.kind == "unreadable" else ""
         return None, f"coordinator Run is {found.kind}{detail}"
@@ -128,7 +146,7 @@ def read(
     """The unread inbox messages and the coverage row of the source; never raises."""
     if budget.call_timeout() is None:
         return _unscanned(_budget_reason(budget))
-    run, why = _coordinator_run(ctx)
+    run, why = _coordinator_run(ctx, budget)
     if run is None:
         return _unscanned(why)
     timeout = budget.call_timeout()
diff --git a/tests/sweep/test_inbox_source.py b/tests/sweep/test_inbox_source.py
index 69e3679b6..13ed7d0f6 100644
--- a/tests/sweep/test_inbox_source.py
+++ b/tests/sweep/test_inbox_source.py
@@ -89,6 +89,9 @@ class FakeProcs:
             0.0  # how long the fake peek "takes"; longer than the timeout raises
         )
         self.check_error: Exception | None = None
+        # called when the run-list runs: a test advances its Budget clock here, as the real
+        # 30 s Orca call would
+        self.run_list_hook = None
 
     @property
     def checks(self) -> list[list[str]]:
@@ -107,6 +110,8 @@ class FakeProcs:
             "run-list",
             "--json",
         ]:
+            if self.run_list_hook is not None:
+                self.run_list_hook()
             out = self.runs
         elif argv[0] == self.orca and argv[1:3] == ["orchestration", "check"]:
             if self.check_error is not None:
@@ -390,14 +395,50 @@ def test_a_slow_peek_ends_at_its_own_deadline_and_the_sweep_budget_survives(
 def test_a_timeout_that_the_budget_cut_is_reported_as_the_budget(procs, root):
     procs.check_sleep = 3600.0
     clock = Clock()
-    budget = probes.Budget(total_s=10.0, per_call_s=10.0, clock=clock)
-    clock.now = 5.0  # 5 s left: less than the 10 s per call, so the deadline is cut
+    budget = probes.Budget(total_s=45.0, per_call_s=10.0, clock=clock)
+    # the lookup runs (45 s left holds its 30 s) and takes about 38 s: 7 s are left for the
+    # peek, less than the 10 s per call, so the peek's deadline is cut
+    procs.run_list_hook = lambda: setattr(clock, "now", clock.now + 38.0)
 
     _, source = read(root, budget)
 
+    assert len(procs.checks) == 1  # the peek ran, and the cut-peek branch reported it
     assert "time budget reached" in source.unscanned
 
 
+def test_a_lookup_that_cannot_finish_inside_the_budget_starts_no_process(procs, root):
+    """G2 (issue 1618): the lookup (git 10 s, Orca 30 s) is bounded by the sweep Budget too."""
+    clock = Clock()
+    budget = probes.Budget(total_s=25.0, per_call_s=10.0, clock=clock)
+    procs.run_list_hook = lambda: setattr(clock, "now", clock.now + 30.0)  # a slow Orca
+
+    messages, source = read(root, budget)
+
+    assert messages == () and "time budget reached" in source.unscanned
+    assert procs.calls == []  # no process that could outlive the Budget was started
+    assert not budget.spent()
+
+
+@pytest.mark.parametrize(
+    ("left", "runs_lookup"), [(35.0, False), (45.0, True)], ids=["35s-left", "45s-left"]
+)
+def test_the_lookup_starts_only_when_the_budget_holds_its_time_and_the_peek(
+    procs, root, left, runs_lookup
+):
+    """The Budget must hold the lookup's 30 s plus the peek's ``per_call_s`` (10 s here)."""
+    clock = Clock()
+    budget = probes.Budget(total_s=left, per_call_s=10.0, clock=clock)
+    procs.run_list_hook = lambda: setattr(clock, "now", clock.now + 30.0)
+
+    messages, source = read(root, budget)
+
+    if runs_lookup:  # a guard: the lookup and the peek run and the Budget is not spent
+        assert len(procs.checks) == 1 and source.unscanned is None
+        assert not budget.spent()
+    else:
+        assert procs.calls == [] and "time budget reached" in source.unscanned
+
+
 def test_a_spent_budget_starts_no_process(procs, root):
     clock = Clock()
     budget = probes.Budget(total_s=10.0, clock=clock)
@@ -686,7 +727,7 @@ def test_a_hung_peek_is_stopped_inside_the_budget(tmp_path, monkeypatch):
     )
     monkeypatch.setenv("ORCA_CLI_COMMAND", str(script))
     checkout = git_checkout(tmp_path / "checkout", FORK)
-    budget = probes.Budget(total_s=20.0, per_call_s=1.0)
+    budget = probes.Budget(total_s=50.0, per_call_s=1.0)  # the lookup needs 30 s of it
 
     started = time.monotonic()
     messages, source = read(checkout, budget)

=== Codegraph context ===
index_state=fresh checked_at=2026-12-22T18:29:52Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1618 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1618
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: _coordinator_run has one caller, read (inbox_source.py); find_coordinator_run (src/superclaude/cli/coord_watch/target.py:66) is called by src/superclaude/cli/asks/module.py:196 and src/superclaude/cli/coord_watch/module.py:106, both untouched; target.py, engine/orca.py and both modules are unchanged. Budget.left() was added by task T3 (already complete). Logs of this task: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-182642/artifacts/t4-red.log and t4-green.log.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
