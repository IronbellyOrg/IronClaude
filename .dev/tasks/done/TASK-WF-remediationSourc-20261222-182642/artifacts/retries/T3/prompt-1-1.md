fada0c78f42f6df32f136c67b402fce0d0445d71
Review one task for spec compliance.

Task brief: ## Task 3: Add a public Budget.left() to src/superclaude/cli/sweep/probes.py

Depends on: Task 2

In src/superclaude/cli/sweep/probes.py add a public, non-mutating method left on the Budget class (class at line 190, private _remaining at line 289) that returns the value of _remaining() and changes no state. Add a small test in tests/sweep/test_inbox_source.py that builds a Budget with an injected clock, asserting that left() equals the total minus the clock time elapsed and does not advance the clock.

Acceptance criteria:
- Budget.left() exists in src/superclaude/cli/sweep/probes.py, returns the remaining seconds, and calling it twice returns the same value with the same clock.
- The new test failed before the method existed (./artifacts/t3-red.log) and passes after it (./artifacts/t3-green.log) (R2:F3, R2:F6); the existing Budget callers (src/superclaude/cli/asks/commands.py line 70, src/superclaude/cli/coord_standing/owned.py line 68, src/superclaude/cli/sweep/commands.py line 575 and the tests under tests/sweep) keep working: uv run pytest tests/sweep -q passes.


AC ids: the bullets under "Acceptance criteria:" in order are T3.AC1, T3.AC2.
Global constraints: - Change only the files named in the tasks; src/superclaude/cli/coord_watch/target.py, src/superclaude/cli/engine/orca.py, src/superclaude/cli/asks/module.py and src/superclaude/cli/coord_watch/module.py stay unchanged.
- Edit installed primitives only under src/superclaude/ and run make sync-dev afterwards; never stage anything under .claude/ and never stage .dev/issues/.
- Every new regression test is first run on the unfixed code and its failing output is saved under ./artifacts/ as negative evidence; after the fix the same test is run again and its passing output is saved beside it.
- The closure of the escape class stays unproven until an independent reviewer who did not write the change has reviewed it; that review is the executor's final review, not a task here.
Start sha: fada0c78f42f6df32f136c67b402fce0d0445d71
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 5473222fc..e8c73426e 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -289,6 +289,10 @@ class Budget:
     def _remaining(self) -> float:
         return self.total_s - (self._clock() - self._start)
 
+    def left(self) -> float:
+        """The seconds of the total still left; reads the clock and changes nothing."""
+        return self._remaining()
+
     def spent(self) -> bool:
         """True when under 1 s of the total is left: no call gets a timeout and no re-read runs."""
         return self._remaining() < 1.0
diff --git a/tests/sweep/test_inbox_source.py b/tests/sweep/test_inbox_source.py
index 45b498ce1..69e3679b6 100644
--- a/tests/sweep/test_inbox_source.py
+++ b/tests/sweep/test_inbox_source.py
@@ -416,6 +416,17 @@ def test_a_tick_with_too_little_time_left_looks_up_nothing(procs, root):
     assert procs.calls == []
 
 
+def test_budget_left_reports_the_remaining_seconds_and_changes_nothing():
+    """G2 (issue 1618): ``left()`` is the public read of the seconds the sweep still has."""
+    clock = Clock()
+    budget = probes.Budget(total_s=50.0, per_call_s=1.0, clock=clock)
+    clock.now = 20.0
+
+    assert budget.left() == 30.0
+    assert budget.left() == 30.0  # a second call changes nothing
+    assert clock.now == 20.0 and not budget.spent()
+
+
 # --- the read never marks a message read ---------------------------------------------------------
 
 

=== Codegraph context ===
index_state=fresh checked_at=2026-12-22T18:29:52Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1618 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1618
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: left() is a new method, so no existing caller changes; Budget( is instantiated in src/superclaude/cli/asks/commands.py:70, src/superclaude/cli/coord_standing/owned.py:68 and src/superclaude/cli/sweep/commands.py:575, none touched. Logs of this task: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-182642/artifacts/t3-red.log and t3-green.log.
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
