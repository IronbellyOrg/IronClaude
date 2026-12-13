ae4bd397885aab0cce4ea341ef85da0c4f400934
Review one task for spec compliance.

Task brief: 
## Task 5: Count start-up time inside the precheck's 120-second limit (item e)

Covers: REQ-1324001

Orca kills `superclaude asks relay --check` at `net.PRECHECK_TIMEOUT_S` (120 s, `src/superclaude/cli/asks/net.py`) counted from process start, but `relay_command` in `src/superclaude/cli/asks/commands.py` starts its clock (`started = _monotonic()`) after the interpreter and imports are up. Design chosen: a fixed allowance, because a measured process age needs a platform-specific read, and an extra `_monotonic()` call would break `tests/asks/test_module_check.py` (it asserts exactly two clock calls). Add `STARTUP_ALLOWANCE_S = 10` to `commands.py` and define `CHECK_BUDGET_S = net.PRECHECK_TIMEOUT_S - STARTUP_ALLOWANCE_S - 2 * run_ledger.LOCK_TIMEOUT_SECONDS` (90 s). Extend the explanatory comment above it and mark the shortcut with a comment of the form `shortcut: fixed allowance, upgrade to a measured process age if start-up is seen to exceed it`. The value 10 is an assumption of this plan; the worst case the existing test checks (a fresh session's Run lookup, 50 s) still leaves the sweep more than `MIN_SWEEP_S` (30 s). `asks/module.py` `SPEC.timeout_s` stays 120.0.

Update the tests that pin 100: `tests/asks/test_module_check.py` (`test_the_check_budget_is_the_precheck_limit_less_two_lock_waits` asserts `CHECK_BUDGET_S == 100`) and the arithmetic tests in `tests/asks/test_run_discovery.py` (`test_check_gives_the_sweep_only_what_is_left_of_the_precheck_budget`, `test_the_worst_case_lookup_leaves_the_sweep_a_usable_budget`).

Acceptance criteria:
- T5.AC1: A new test fails before the change: `commands.STARTUP_ALLOWANCE_S + commands.CHECK_BUDGET_S + 2 * run_ledger.LOCK_TIMEOUT_SECONDS == net.PRECHECK_TIMEOUT_S`, and with a fake clock where the Run lookup took 50 s the sweep timeout is `commands.CHECK_BUDGET_S - 50` and the deadline handed to `ask_module.run_check` is `started + commands.CHECK_BUDGET_S`.
- T5.AC2: `test_the_worst_case_lookup_leaves_the_sweep_a_usable_budget` includes the start-up term and still holds, and `tests/engine/test_registry_modules.py` (`SPEC.timeout_s == net.PRECHECK_TIMEOUT_S`) passes unchanged.
- T5.AC3: `uv run pytest tests/asks tests/engine/test_registry_modules.py -q` passes.

Global constraints: 
- Issue 1330 is merged (PR 1335), so the checkout root rule it set is already in the code this plan reads: `src/superclaude/cli/asks/module.py` passes `root=Path(".")` and ignores it, and a sweep payload gets `scope.root` from `_find_root(Path.cwd())` in `src/superclaude/cli/sweep/commands.py`. Do not touch the per-variable environment cleaning in `src/superclaude/cli/engine/worker.py`.
- Do not switch on `engine tick` (no crontab line, no automation change) and do not switch the ask-net automation on. No task starts a paid or live Orca session; every test uses fakes.
- Never pass Orca link flags; any pull request goes only to IronbellyOrg/IronClaude.
- The seven fixes are independent; keep each one a separate commit-sized change. A change to the retry bound (D1) or to the degraded classification (D2) is out of scope: only the owner's answer is recorded here.
- Edit only `src/superclaude/`, `tests/` and `docs/`; never stage or edit `.claude/` copies.

Start sha: ae4bd397885aab0cce4ea341ef85da0c4f400934
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/asks/commands.py b/src/superclaude/cli/asks/commands.py
index b7b4cf726..b11bb56df 100644
--- a/src/superclaude/cli/asks/commands.py
+++ b/src/superclaude/cli/asks/commands.py
@@ -32,8 +32,14 @@ NO_BINDING_PREFIX = "no Run bound"
 # gets what is left of this budget, never less than ``MIN_SWEEP_S``. A sweep cut short is a failed
 # scan, and ``check`` fails open on it (exit 0, run the agent). After the sweep ``check`` can wait
 # on two separate locks in turn (the ask ledger, then the run ledger), each up to
-# ``LOCK_TIMEOUT_SECONDS``; the budget keeps room for both.
-CHECK_BUDGET_S = net.PRECHECK_TIMEOUT_S - 2 * run_ledger.LOCK_TIMEOUT_SECONDS
+# ``LOCK_TIMEOUT_SECONDS``; the budget keeps room for both. The automation counts its limit from
+# process start, but ``relay_command`` starts its clock after the interpreter and the imports are up
+# (issue 1324 item e), so the budget also keeps ``STARTUP_ALLOWANCE_S`` for that start-up.
+# shortcut: fixed allowance, upgrade to a measured process age if start-up is seen to exceed it
+STARTUP_ALLOWANCE_S = 10
+CHECK_BUDGET_S = (
+    net.PRECHECK_TIMEOUT_S - STARTUP_ALLOWANCE_S - 2 * run_ledger.LOCK_TIMEOUT_SECONDS
+)
 MIN_SWEEP_S = 30
 _monotonic = time.monotonic
 
diff --git a/tests/asks/test_module_check.py b/tests/asks/test_module_check.py
index 7ff34b8d0..fdc39dac4 100644
--- a/tests/asks/test_module_check.py
+++ b/tests/asks/test_module_check.py
@@ -117,11 +117,54 @@ def run_with_clock(state, monkeypatch, ticks):
     return result, timeouts, len(calls)
 
 
-def test_the_check_budget_is_the_precheck_limit_less_two_lock_waits():
-    assert commands.CHECK_BUDGET_S == net.PRECHECK_TIMEOUT_S - 2 * (
-        run_ledger.LOCK_TIMEOUT_SECONDS
+def test_the_check_budget_is_the_precheck_limit_less_startup_and_two_lock_waits():
+    # Issue 1324 item (e): the automation counts its limit from process start, but the command's
+    # clock starts after the interpreter and imports are up, so the budget keeps a start-up allowance.
+    assert commands.STARTUP_ALLOWANCE_S == 10
+    assert commands.CHECK_BUDGET_S == (
+        net.PRECHECK_TIMEOUT_S
+        - commands.STARTUP_ALLOWANCE_S
+        - 2 * run_ledger.LOCK_TIMEOUT_SECONDS
+    )
+    assert (
+        commands.STARTUP_ALLOWANCE_S
+        + commands.CHECK_BUDGET_S
+        + 2 * run_ledger.LOCK_TIMEOUT_SECONDS
+        == net.PRECHECK_TIMEOUT_S
+    )
+    assert commands.CHECK_BUDGET_S == 90 and commands.MIN_SWEEP_S == 30
+
+
+def test_the_deadline_for_the_module_and_the_sweep_timeout_follow_the_startup_budget(
+    state, monkeypatch
+):
+    ticks = iter([1000.0, 1050.0])  # the Run lookup took 50 s
+    monkeypatch.setattr(commands, "_monotonic", lambda: next(ticks))
+    seen = {}
+
+    def fake_run_check(
+        now, deadline, ledger_file, run_ledger_file, run_id, sweep_timeout_s
+    ):
+        seen["deadline"], seen["timeout"] = deadline, sweep_timeout_s
+        return 0
+
+    monkeypatch.setattr(commands.ask_module, "run_check", fake_run_check)
+
+    result = invoke(state, "--run", RUN)
+
+    assert result.exit_code == 0
+    assert seen == {
+        "deadline": 1000.0 + commands.CHECK_BUDGET_S,
+        "timeout": commands.CHECK_BUDGET_S - 50,
+    }
+    # start-up + lookup + sweep + the two lock waits after it end at the automation's limit
+    assert (
+        commands.STARTUP_ALLOWANCE_S
+        + 50
+        + seen["timeout"]
+        + 2 * run_ledger.LOCK_TIMEOUT_SECONDS
+        <= net.PRECHECK_TIMEOUT_S
     )
-    assert commands.CHECK_BUDGET_S == 100 and commands.MIN_SWEEP_S == 30
 
 
 def test_the_sweep_gets_what_is_left_of_the_budget(state, monkeypatch):
diff --git a/tests/asks/test_run_discovery.py b/tests/asks/test_run_discovery.py
index 53e8c2d9e..775422561 100644
--- a/tests/asks/test_run_discovery.py
+++ b/tests/asks/test_run_discovery.py
@@ -486,7 +486,11 @@ def test_check_gives_the_sweep_only_what_is_left_of_the_precheck_budget(
     (timeout,) = fakes.sweep_timeouts
     assert timeout == commands.CHECK_BUDGET_S - 50
     # what is left after the lookup and the sweep covers the two ledger lock waits after the sweep
-    assert 50 + timeout <= net.PRECHECK_TIMEOUT_S - 2 * run_ledger.LOCK_TIMEOUT_SECONDS
+    # and the start-up the automation counts before the command's own clock starts (item e)
+    assert (
+        commands.STARTUP_ALLOWANCE_S + 50 + timeout
+        <= net.PRECHECK_TIMEOUT_S - 2 * run_ledger.LOCK_TIMEOUT_SECONDS
+    )
 
 
 def test_check_never_gives_the_sweep_more_than_its_own_cap(tmp_path, monkeypatch):
@@ -515,5 +519,8 @@ def test_the_worst_case_lookup_leaves_the_sweep_a_usable_budget():
     worst_lookup = per_call + relay.ORIGIN_TIMEOUT_S + run_ledger.ORCA_TIMEOUT_SECONDS
     # After the sweep `check` can wait on the ask-ledger lock and then on the run-ledger lock.
     post_sweep = 2 * run_ledger.LOCK_TIMEOUT_SECONDS
-    assert commands.CHECK_BUDGET_S <= net.PRECHECK_TIMEOUT_S - post_sweep
+    assert (
+        commands.STARTUP_ALLOWANCE_S + commands.CHECK_BUDGET_S
+        <= net.PRECHECK_TIMEOUT_S - post_sweep
+    )
     assert commands.CHECK_BUDGET_S - worst_lookup >= commands.MIN_SWEEP_S


Codegraph context: index_state: fresh; checked_at: 2026-12-13T03:31:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1324; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1324. Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (context only): Readers of `commands.CHECK_BUDGET_S`: `relay_command` in src/superclaude/cli/asks/commands.py (deadline and sweep timeout), tests/asks/test_module_check.py and tests/asks/test_run_discovery.py (both updated and passing). `asks/module.py` `SPEC.timeout_s` stays 120.0 and tests/engine/test_registry_modules.py (`SPEC.timeout_s == net.PRECHECK_TIMEOUT_S`) passes unchanged. `net.PRECHECK_TIMEOUT_S` is unchanged, so `net.create_args` and the sentinel pins are not affected. `tests/asks` and tests/engine/test_registry_modules.py ran and pass (142 tests). No dependent outside the touched files was found whose behaviour the change breaks.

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
