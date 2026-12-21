ca4ae4fd12a57737ced04eb19ed19905594266c0
Review one task for spec compliance.

Task brief: T2 "Add pr_not_open to HALT_REASONS" (Depends on Task 1). Edit src/superclaude/pr_submit/conflicts.py: add the string pr_not_open to the frozenset HALT_REASONS (lines 151-178), whose comment says it lists every reason written to terminal_halted by a conflict path; the sync push now writes it at step 10(d). Add one test to tests/pr_submit/test_pre_pr_checks.py (add HALT_REASONS and REPORT_REASONS to its import from superclaude.pr_submit.conflicts), asserting that pr_not_open is in HALT_REASONS and not in REPORT_REASONS; the overlap test at lines 1304-1314 of tests/pr_submit/test_conflicts_core.py stays untouched.
Acceptance criteria:
- T2.AC1: HALT_REASONS in src/superclaude/pr_submit/conflicts.py contains pr_not_open and REPORT_REASONS does not
- T2.AC2: The existing test test_report_and_halt_reasons_overlap_in_exactly_eight in tests/pr_submit/test_conflicts_core.py is not edited and still passes, so the overlap stays at eight reasons
- T2.AC3: The new membership test in tests/pr_submit/test_pre_pr_checks.py passes and tests/pr_submit/test_pre_pr_checks.py passes
Global constraints: ## Constraints of the plan:
- Edit no sentence that tests pin: the Wave 6 line of src/superclaude/skills/sc-pr-submit-protocol/SKILL.md stays byte-identical (tests/pr_submit/test_merge_guard_protocol.py lines 682-687 and 849-857 and the key at tests/skills/test_worker_contract.py lines 3472-3475); the new SKILL.md text is a new bullet on its own line, and the step 10(a) read of src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md stays unchanged.
- The helper in src/superclaude/pr_submit/fsm.py and every new line of src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md contain no gh or git word (tests/pr_submit/test_static_grep.py lines 136-147); the reads live in protocol prose, the decision in the pure helper.
- Reuse the existing stop code pr_not_open; add no second code. Use neither the deprecated heads option nor the exit-code option of the remote branch read: the exit-code form was measured to report a deleted branch as present when a decoy ref refs/heads/refs/heads/branch exists.
- Every new gh command keeps --repo "$REPO" (tests/pr_submit/test_static_grep.py lines 107-133); a line of SKILL.md that contains merge-guard or merge_guard holds no gh pr or gh api text (tests/pr_submit/test_merge_guard_protocol.py lines 652-666).
- Never push, never merge, and never stage the project mirror folder that make sync-dev fills; no change touches the other readers of ls-remote output (release.sh and promote.sh), which are a follow-up.
- Review the finished change with a reviewer that did not write it (the per-task review of the executor and the post-execution reflect gate); no waiver is recorded.
Start sha: ca4ae4fd12a57737ced04eb19ed19905594266c0
Diff against the start snapshot:
diff --git a/src/superclaude/pr_submit/conflicts.py b/src/superclaude/pr_submit/conflicts.py
index 5849c07fc..81c35d999 100644
--- a/src/superclaude/pr_submit/conflicts.py
+++ b/src/superclaude/pr_submit/conflicts.py
@@ -171,4 +171,5 @@ HALT_REASONS: frozenset[str] = frozenset(
         "sync_tier3",
         "sync_validation_failed",
+        "pr_not_open",  # the open check before the sync push (step 10(d))
         "push_rejected",
         "push_failed",
diff --git a/tests/pr_submit/test_pre_pr_checks.py b/tests/pr_submit/test_pre_pr_checks.py
index 82e614c05..d9261f212 100644
--- a/tests/pr_submit/test_pre_pr_checks.py
+++ b/tests/pr_submit/test_pre_pr_checks.py
@@ -16,5 +16,9 @@ from __future__ import annotations
 import pytest
 
-from superclaude.pr_submit.conflicts import merge_parent_ok
+from superclaude.pr_submit.conflicts import (
+    HALT_REASONS,
+    REPORT_REASONS,
+    merge_parent_ok,
+)
 from superclaude.pr_submit.fsm import (
     needs_rebase,
@@ -280,4 +284,10 @@ def test_open_check_live_fixtures():
 
 
+def test_pr_not_open_is_a_halt_reason_and_not_a_report_reason():
+    """The open check at step 10(d) of the sync push writes it to terminal_halted."""
+    assert "pr_not_open" in HALT_REASONS
+    assert "pr_not_open" not in REPORT_REASONS
+
+
 def test_plan_gate_ok_accepts_only_an_ok_result():
     """Issue 1147: Wave 0 reads the workflow gate's JSON with this check."""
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
