53f4febc884f31eeeb7e090efa5ab3534c43184f
Review one task for spec compliance.

Task brief: task T1; AC ids T1.AC1.. number the Acceptance criteria bullets in order
## Task 1: Report a changed plan when the ledger has records but no start line

Statement C-0739. In `measure_package` of `src/superclaude/contracts/progress.py` the pin is compared only `if ledger.started`, so a ledger with verdict lines and no `T<id>: start` line is measured against a changed plan or source without a conflict. Compare the pin whenever the ledger has any task record (`ledger.task_ids`); a ledger with only a header and a `PLAN:` line keeps today's answer, because a plan may still be re-pinned then. A ledger with task records and no pin is `ledger-nonconforming`, as a started one already is. Add the tests to `tests/test_progress.py`.

Covers: REQ-1776002

Acceptance criteria:
- A ledger with a verdict line, no start line and a `PLAN:` line for another plan text gives `conflict` with reason `plan-changed`; with another source text, `source-changed`. These tests fail before the change and pass after it.
- A ledger with only a header and an old `PLAN:` line is still `ok`.
- A ledger with a verdict line, no start line and no `PLAN:` line gives `unknown` with reason `ledger-nonconforming`; this test fails before the change and passes after it. (R1:F1)
- `uv run pytest tests/test_progress.py tests/observe tests/sweep -q` passes; the callers in `src/superclaude/cli/sweep/` and `src/superclaude/cli/observe/sweepfile.py` need no change.
Global constraints: ## Constraints

- The work is split into numbered parts inside issue 1776, one pull request per part, no sub-issues and no follow-up issues. This plan is part 4, the last one. Parts 1, 2 and 3 merged as pull requests 2035, 2042 and 2050.
- No guard or check is removed or made weaker: Makefile Check 11, every arch_lint rule and the `arch-lint: allow-duplicate` opt-out keep working, and no check is narrowed.
- Nothing under `src/superclaude/execution/` changes; its removal waits for the owner.
- No file is removed, moved or merged, and no name in `superclaude.contracts.__all__` changes.
- The pull request names issue 1776 with `Refs`, not `Fixes`, because statements C-1221, C-1222 and C-0870 stay open.
- Do not run `make test`; the hosted checks are the full gate. Run the commands named in each task.
- A file outside the source's allowed list may change only when the task records the file and the reason in one line.

Explicit task instructions from the coordinator, applying on top of the plan:
Coordinator additions with the approval of 2026-12-27 (wording only, plan unchanged):

- Correct the arch_lint name list and state its real scan scope (task 2).
- Give the new literal rule a message naming the roadmap entity patterns, and assert the "could not be checked" message in a test (task 2).
- Fill in the commit before opening the pull request (task 4).
- Carry part 3's sentence that explains the kept constant list (task 4).

Start sha: 53f4febc884f31eeeb7e090efa5ab3534c43184f
Diff against the start snapshot: 
diff --git a/src/superclaude/contracts/progress.py b/src/superclaude/contracts/progress.py
index b09c169d8c..74c894468d 100644
--- a/src/superclaude/contracts/progress.py
+++ b/src/superclaude/contracts/progress.py
@@ -449,7 +449,8 @@ def measure_package(
             return unknown("unknown", ledger.reason or "ledger-nonconforming")
         if not set(ledger.task_ids) <= set(ids):
             return unknown("conflict", "unknown-task-id")
-        if ledger.started:
+        # any task record counts, not only a start line: a lost start must not hide an edit
+        if ledger.task_ids:
             if ledger.pin is None:
                 return unknown("unknown", "ledger-nonconforming")
             if ledger.pin[0] != plan_sha:
diff --git a/tests/test_progress.py b/tests/test_progress.py
index 196359cbf9..46face7dfa 100644
--- a/tests/test_progress.py
+++ b/tests/test_progress.py
@@ -446,6 +446,18 @@ def test_pins_a_repin_before_the_first_start_and_a_conflict_after_it() -> None:
     assert ok.state == "ok"
 
 
+def test_task_records_without_a_start_line_are_still_held_to_the_pin() -> None:
+    plan = _plan(3)
+    for stale, reason in (
+        ("PLAN: sha256=" + "e" * 64 + " source_sha256=" + _sha(SOURCE), "plan-changed"),
+        ("PLAN: sha256=" + _sha(plan) + " source_sha256=" + "e" * 64, "source-changed"),
+    ):
+        facts = _measure(plan, _ledger(stale, _done("1")))
+        assert (facts.state, facts.reason) == ("conflict", reason)
+    unpinned = _measure(plan, _ledger(_done("1")))
+    assert (unpinned.state, unpinned.reason) == ("unknown", "ledger-nonconforming")
+
+
 def test_a_ledger_over_the_bound_is_unknown_and_never_read_from_its_tail() -> None:
     plan = _plan(2)
     big = (

checkout root: /home/coder/workspaces/worktrees/IronClaude/issue-1776
Codegraph context
index_state: stale; do not call codegraph, use Grep and Read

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
