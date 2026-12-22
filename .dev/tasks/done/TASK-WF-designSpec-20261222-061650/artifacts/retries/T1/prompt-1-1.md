38c3420dd3191bc0f4482888670171f7c9b37533
Review one task for spec compliance.

Task brief: ## Task 1: Add the merged_read predicate and export it

Add `merged_read(read: GuardRead) -> bool` to `src/superclaude/pr_submit/merge_guard.py` next to `_open_gate` (about line 574), true only for `read.ok is True and read.state == "MERGED"`: exact string, no strip, no case fold, no I/O, no new import. Add it to `__all__` of `merge_guard.py` (alphabetical, between `held_cycle_published` and `next_cycle_number`), to the import list of `src/superclaude/pr_submit/__init__.py` (same position, list about lines 74-103) and to that file's `__all__` merge-guard group (about lines 190-216). Do not change any decision row, `GuardAction`, reason, `GuardDecision` field or run-log event. In `tests/pr_submit/test_merge_guard.py` write the tests first: `merged_read` over `(ok, state)` rows and a regression test that `engage_decision`, `checkpoint_decision`, `final_release_decision` and `post_ready_decision(outcome="clean")` still answer `HALT_PR_NOT_OPEN` with reason `pr_not_open` and no notes for `MERGED` and for `CLOSED`; add `"merged_read"` to `NEW_EXPORTS` (about line 2161). The rationale line in the docstring says the exact comparison matches the guard's own `read.state != "OPEN"` tests (about lines 515 and 578) and that `pr_open_ok` in `src/superclaude/pr_submit/fsm.py` strips the state word (about line 707) on purpose.

Covers: REQ-1593002, REQ-1593003

Acceptance criteria:
- (T1.AC1) `merged_read` returns True for a successful read whose state is exactly `MERGED` (a verified merge) and False for `OPEN`, `CLOSED`, `None`, `"merged"`, `" MERGED"` and for `ok=False` with state `MERGED`, so a not-open stop alone, an unreadable read and a missing branch are never treated as a merge; the test fails with an `AttributeError` before the function exists.
- (T1.AC2) `test_new_names_are_exported_from_the_module_and_the_package` passes for `merged_read`: it is in `merge_guard.__all__`, in `superclaude.pr_submit.__all__`, and both name the same object.
- (T1.AC3) The not-open regression test passes before and after the change, and `_read_gate` and `post_ready_decision` (the two callers of `_open_gate`) are unchanged.
- (T1.AC4) `uv run pytest tests/pr_submit/test_merge_guard.py -q` passes.
Global constraints: - Limited form decided by the owner on 2026-12-22: no longer wait, no new watcher, cron job, sweep step or message type, `pr_gone` stays dropped, `result.md` keeps exactly its three lines, and the coordinator still asks the owner before closeout.
- The wording of every changed rule is the "text of record" in `.dev/brainstorms/20261222-040335-pr-submit-merge-alert/merged-requirements.md` (requirements MON-1 to MON-7 and RCV-1 to RCV-9) as corrected by `./source.md` (the design spec, sections 3 and 5). Where the two differ, `./source.md` wins.
- Defaults taken by the design so the plan builds without the owner's answers: the branch read (RCV-8) is not built and its fall-back limit sentence goes into the coverage sentence; reopened pull requests stay a named limit; the run note has no code reader, so the restart limit is named.
- Edit only `src/superclaude/` sources and `tests/`; the copies that `make sync-dev` makes under `.claude/` are not part of the change. Edit the three test pins named in each task in the same step as their text, red first, then green.
- Every `branch-landed.sh` call in a test is a stub of the whole script, including its `git fetch`; no test merges, closes, releases or removes anything.
- Size: about 35 product lines and about 400 test lines, inside the 500-line plan budget.
Start sha: 38c3420dd3191bc0f4482888670171f7c9b37533
Diff against the start snapshot: diff --git a/src/superclaude/pr_submit/__init__.py b/src/superclaude/pr_submit/__init__.py
index deb8eee79..426da9e14 100644
--- a/src/superclaude/pr_submit/__init__.py
+++ b/src/superclaude/pr_submit/__init__.py
@@ -95,6 +95,7 @@ from .merge_guard import (
     fold_draft_guard,
     guard_status,
     held_cycle_published,
+    merged_read,
     next_cycle_number,
     pending_requests,
     post_ready_decision,
@@ -211,6 +212,7 @@ __all__ = [
     "fold_draft_guard",
     "guard_status",
     "held_cycle_published",
+    "merged_read",
     "next_cycle_number",
     "pending_requests",
     "post_ready_decision",
diff --git a/src/superclaude/pr_submit/merge_guard.py b/src/superclaude/pr_submit/merge_guard.py
index 7f36ad4ce..4f0fc1b6f 100644
--- a/src/superclaude/pr_submit/merge_guard.py
+++ b/src/superclaude/pr_submit/merge_guard.py
@@ -580,6 +580,17 @@ def _open_gate(read: GuardRead) -> GuardDecision | None:
     return None
 
 
+def merged_read(read: GuardRead) -> bool:
+    """True only for a successful read whose state word is exactly ``MERGED``.
+
+    The exit report names a merge only on this verified answer; the not-open halt
+    of :func:`_open_gate` (closed and merged alike) never does. The comparison is
+    exact on purpose, like the guard's own ``read.state != "OPEN"`` tests; the push
+    check ``pr_open_ok`` in ``fsm`` strips the state word.
+    """
+    return read.ok is True and read.state == "MERGED"
+
+
 def _read_gate(guard: dict | None, read: GuardRead) -> GuardDecision | None:
     """The read, open-state and foreign-toggle rows shared by the whole-run decisions."""
     gated = _open_gate(read)
@@ -890,6 +901,7 @@ __all__ = [
     "fold_draft_guard",
     "guard_status",
     "held_cycle_published",
+    "merged_read",
     "next_cycle_number",
     "pending_requests",
     "post_ready_decision",
diff --git a/tests/pr_submit/test_merge_guard.py b/tests/pr_submit/test_merge_guard.py
index 60cb74c46..eaea1f64c 100644
--- a/tests/pr_submit/test_merge_guard.py
+++ b/tests/pr_submit/test_merge_guard.py
@@ -2156,9 +2156,45 @@ def test_resume_rows_1_2_and_3_still_win_before_rows_3a_and_3b():
     assert decision.action is A.RECONCILE, decision
 
 
+# --- merged_read (issue 1593): a verified merge is an ok read of exactly MERGED -------
+
+
+@pytest.mark.parametrize(
+    ("overrides", "expected"),
+    [
+        ({"state": "MERGED"}, True),
+        ({"state": "MERGED", "is_draft": False, "transitions": 4}, True),
+        ({"state": "CLOSED"}, False),
+        ({"state": "OPEN"}, False),
+        ({"state": None}, False),
+        ({"state": "merged"}, False),
+        ({"state": " MERGED"}, False),
+        ({"state": "MERGED\n"}, False),
+        ({"ok": False, "state": "MERGED"}, False),
+        ({"ok": False, "state": None}, False),
+    ],
+)
+def test_merged_read_is_true_only_for_an_ok_read_of_exactly_merged(overrides, expected):
+    assert mg.merged_read(rd(**overrides)) is expected
+
+
+@pytest.mark.parametrize("state", ["MERGED", "CLOSED"])
+def test_a_merged_or_closed_read_still_halts_every_whole_run_decision(state):
+    # Regression fence (issue 1593): reporting a merge adds a predicate and changes no row.
+    read = rd(state=state, is_draft=False, transitions=4)
+    for decision in (
+        engage(read=read),
+        checkpoint(read=read),
+        final(read=read),
+        window(outcome="clean", guard=window_guard(), read=read),
+    ):
+        check(decision, A.HALT_PR_NOT_OPEN, "pr_not_open")
+
+
 # --- the package exports --------------------------------------------------------
 
 NEW_EXPORTS = (
+    "merged_read",
     "RUN_CYCLE",
     "FinalEvidence",
     "final_release_decision",


Codegraph context
index_state: fresh
checked_at: 2026-12-22T06:23:09Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1593
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1593
call codegraph only when index_state: fresh, never to widen scope
Q2b: merged_read is a new symbol: it has no dependents yet; its two consumers are the exit-report text (Task 3) and the scenario tests (Task 2). _open_gate keeps its two callers (_read_gate, post_ready_decision) unchanged.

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
