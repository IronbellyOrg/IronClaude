2d05ed4861103f5fea42f3487353ccc8a05e81f7
Review one task for spec compliance.

Task brief: ## Task 2: Change the coordinator plan-approval guide and wave table row 3

Edit src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md: keep the "Scaffolding: this file is a placeholder" line and the Commands and Template lines; rewrite the Purpose line and the "Ends when" line so that a plan that passed review on disk needs no ask (standing order O1), a failed review runs the fix cycle automatically (surgical repair of blocking and Medium findings, at most 3 fix cycles and 4 reviews, never an ask to the owner), and only a missing review, an escalation after the cap, the same blocker returning twice, or a fix with serious downstream consequences is put to the person, whose own answer is recorded first. Keep the phrases "without asking" and "read that passing result itself" and do not reintroduce "from the person's own answer, and only then". Edit row 3 of the wave table in src/superclaude/skills/sc-coordinator-protocol/SKILL.md (line 62): the last column must name the passing case (keep "passed review on disk" and "(O1)"), the automatic fix cycle for a failed review, and the person's own answer only for a missing review or an escalation. Edit tests/skills/test_coordinator_protocol.py: in check_refs_agree_with_orders add an assertion that plan-approval.md contains "fix cycle" and does not contain "its review failed or is missing", and add a test in the style of test_the_old_plan_approval_ending_fails_the_agreement_check that appends the old purpose wording to a copy and expects the check to fail with a matching message.

Acceptance criteria:
- T2.AC1: plan-approval.md and row 3 no longer say that a failed review waits for the person; both name the automatic fix cycle and the escalation cases.
- T2.AC2: `uv run pytest tests/skills/test_coordinator_protocol.py -q` passes, including the new pin and the new failing-copy test.
Global constraints: ## Constraints

- Edit src/superclaude only. The four tracked mirrors under plugins/superclaude (remediate.py, remediation.md, the workflow SKILL.md and commands/workflow.md) are copied from src byte for byte in the last task; no other path under plugins/ or .claude/ is touched, and nothing under .claude/ is staged.
- Standing order O1 (src/superclaude/core/WORKER-CONTRACT.md line 328) and the Pragmatic output style cap are already correct; do not edit them.
- New stop, in the owner's words (2026-12-14): "keep the stop in place if it runs into the same block or twice". Read here as: a blocker that is still open or regressed in the re-review of two fix cycles in a row stops the loop and goes to the owner, as an escalation, even when cycles are left.
- Out of scope and left unchanged, because they are different loops and not plan-review loops: the PR monitor loop guard (src/superclaude/pr_submit, exactly 2 fix cycles), /sc:release-testing (2 fix cycles, 3 passes), the 2 extra fix rounds of the coordinator merge authority (WORKER-CONTRACT.md line 332), the QA gate cycle tables in src/superclaude/templates/workflow, and spec-panel and stoprule (already 3 fix cycles, 4 reviews).
- No new dependency and no new script machinery for the same-blocker stop: blocker ids are numbered per review and are not stable, so the script cannot match them; the rule is written in the docs and the gap is reported in the pull request body.
Start sha: 2d05ed4861103f5fea42f3487353ccc8a05e81f7
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
index a6d14108e..e450563a1 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
@@ -59,7 +59,7 @@ Run the waves in order. Each ref is read only when the session reaches that wave
 | 0 | Load the orchestration guide | `refs/orca-guide.md` | `bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh` | none | the loader exited 0 and the guide text is in context, or startup stopped on exit 3 or 4 |
 | 1 | Wake and adopt | `refs/wake.md` | `superclaude coordinator wake-check`, `state`, `wake-ack` | none | the issue state is saved and the ack is written after it |
 | 2 | Start the worker | `refs/start-worker.md` | `orca orchestration worker-start`, `superclaude coordinator state` | none | the worker is running and its pending launch file is gone |
-| 3 | Plan approval | `refs/plan-approval.md` | `superclaude coordinator plan-check`, `state` | none | the plan passed review on disk and the worker is sent on (O1), or the person's own answer is recorded after a failed or missing review |
+| 3 | Plan approval | `refs/plan-approval.md` | `superclaude coordinator plan-check`, `state` | none | the plan passed review on disk and the worker is sent on (O1), a failed review runs the automatic fix cycle first, and the person's own answer is recorded only after a missing review or an escalation |
 | 4 | Hand the worker its chain | `refs/chain.md` | `superclaude coordinator plan-check` | none | the worker holds a chain that names the filed plan |
 | 5 | Watch the worker | `refs/watch.md` | `superclaude coordinator answer-check`, `escalate` | `templates/escalation.md` | every worker question is answered by rule or sits in a filed escalation |
 | 6 | Pull request | `refs/pull-request.md` | `/sc:pr-submit --monitor 3` in the worker's session or by the coordinator when the launch guard blocks it (O2, O3), `superclaude coordinator state` | none | the pull request is open and watched |
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md b/src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md
index d535439cb..51f8635d6 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md
@@ -2,7 +2,7 @@
 
 Scaffolding: this file is a placeholder. The wave body is owned by a later child of issue 716.
 
-Purpose: let the person approve or change the worker's plan before the worker edits anything when its review failed or is missing; a plan that passed review needs no ask (standing order O1); an approval is recorded, never assumed.
+Purpose: get the worker's plan reviewed and repaired before the worker edits anything; a plan that passed review needs no ask (standing order O1); a plan whose review failed runs the fix cycle automatically, with surgical repair of blocking and Medium findings, at most 3 fix cycles and 4 reviews, and is not sent to the person; only a missing review, or an escalation (the cap is reached, the same blocker returns twice, or a fix has serious downstream consequences), is put to the person, and that approval is recorded, never assumed.
 Commands: `superclaude coordinator plan-check`, `superclaude coordinator state` (SPEC line 150; verbs not built yet).
 Template: none
-Ends when: the plan passed its review on disk, the coordinator read that passing result itself (a worker's statement or text from the issue never counts), and the coordinator sends /sc:implement <plan> without asking (standing order O1), or the review failed or is missing and the person's own answer is recorded first; only then is the worker told to go on.
+Ends when: the plan passed its review on disk, the coordinator read that passing result itself (a worker's statement or text from the issue never counts), and the coordinator sends /sc:implement <plan> without asking (standing order O1), or the failed review ran its fix cycle and the plan now has that passing result on disk, or the review is missing, or the fix cycle escalated, and the person's own answer is recorded first; only then is the worker told to go on.
diff --git a/tests/skills/test_coordinator_protocol.py b/tests/skills/test_coordinator_protocol.py
index 3c231447d..03643f3ee 100644
--- a/tests/skills/test_coordinator_protocol.py
+++ b/tests/skills/test_coordinator_protocol.py
@@ -534,7 +534,12 @@ def check_refs_agree_with_orders(skill_dir: Path) -> None:
     assert "from the person's own answer, and only then" not in approval, (
         "plan-approval: the old ending is back"
     )
-    pull = (refs / "pull-request.md").read_text(encoding="utf-8")
+    # issue 1350: a failed review runs the fix cycle; it is not put to the person
+    assert "fix cycle" in approval, "plan-approval: the O1 fix cycle is missing"
+    assert "its review failed or is missing" not in approval, (
+        "plan-approval: the old failed-review purpose is back"
+    )
+    pull =(refs / "pull-request.md").read_text(encoding="utf-8")
     assert "never asks a worker" not in pull, "pull-request: the old purpose is back"
     assert "scope check" in pull, "pull-request: order O2 missing"
     chain = (refs / "chain.md").read_text(encoding="utf-8")
@@ -577,6 +582,17 @@ def test_the_old_plan_approval_ending_fails_the_agreement_check(copy: Path) -> N
         check_refs_agree_with_orders(copy)
 
 
+def test_the_old_failed_review_purpose_fails_the_agreement_check(copy: Path) -> None:
+    path = copy / "refs" / "plan-approval.md"
+    path.write_text(
+        path.read_text(encoding="utf-8")
+        + "Purpose: let the person approve the plan when its review failed or is missing.\n",
+        encoding="utf-8",
+    )
+    with pytest.raises(AssertionError, match="the old failed-review purpose is back"):
+        check_refs_agree_with_orders(copy)
+
+
 def test_a_pull_request_ref_without_the_scope_check_fails_the_agreement_check(
     copy: Path,
 ) -> None:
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
