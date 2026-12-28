# Reflection report: plan to freeze and run check 1 (issue 1672, part 09)

## In plain words

Background: this is a review, before any work, of the plan that freezes and runs check 1 (remove a past fix and see whether its tests then fail). Once frozen, the runner cannot change without running every case again.
What each answer does: No answer needed. The plan should be fixed for the three blocking points before it is run.
Risks: as written, blind readers often will not see the tests they are asked to judge; required repository checks are skipped; the check can end with no PASS or FAIL.

## Verdict: FAIL as written (3 blocking, 3 notes)

Mode: pre-execution. Tier 2: two reviewers, then a debate and merge. Audit status: success.
Plan: /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-runCheckOne-20261228-083806/TASK-WF-runCheckOne-20261228-083806.md
Spec: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md
Worker spec: /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-runCheckOne-20261228-083806/source.md

## Blocking findings

**M1. Readers may never see the tests (blocking: acceptance check and what readers decide from).**
Plan line 32 says the shown diff holds code and tests, and line 41 checks the diff of the flag path. Readers get only its first 20,000 characters (/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/items.py:88). Over the 40 scored cases, 27 diffs are longer: 15 then show no file under tests/ and 12 show tests only partly. These counts cover all cases, not only those that will be flagged; counted with `git diff <case>^1 <case> -- ':(exclude).dev'` over the 40 scored cases. Plan line 36 and source.md line 17 state the limit but not its effect.
Fix, before the freeze and with the coordinator's approval: in fix_removed/check.py, replace items._shown on import for this check so that code and tests each get a share of the 20,000 characters, and test the text readers actually receive. items.py stays unedited.

**M2. Required repository checks are missing (blocking: missing step).**
/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md line 161 requires make test, make lint and make verify-sync for every part. Plan line 45 asks only for the experiment folder's tests and ruff. Fix: add the three commands to a Task 1 acceptance line.

**M3. The check can end with no PASS or FAIL (blocking: required outcome).**
/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md line 152 requires PASS or FAIL. Plan lines 15 and 69 accept "incomplete" and stop at asking the coordinator. Fix: if a second round is refused or unaffordable, run score and report with --rerun, which gives FAIL (not shown) (/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/score.py lines 83-84). Whether that flag may be used when no second round ran is for the coordinator to confirm.

## Notes (do not block)

- **M4.** source.md line 8 orders plan and fingerprint, then the coordinator's approval, then build. No plan line says to wait. One reviewer held that citing source.md is enough.
- **M5.** Nothing checks that the hand-written known-answer items are unmistakable (plan line 36). Check 4 was never read because reader models failed such items (/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/results-3-4.md lines 49-53).
- **M6.** results-1.md would not list left-out or broken cases with reasons, or token counts; they stay in git-ignored files (plan line 64). The last part of the issue writes the full report, so keep those files until then.

## Coverage

13 of 15 requirements are mapped to the plan (0.87, floor 0.90). The spec has no labelled requirements, so all rows are inferred.

## Inferred requirements (Pass 2)

| Id | Quote | Spec line | Match |
|---|---|---|---|
| INF-001 | "Every case has a result" | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:152 | Task 3 |
| INF-002 | "fingerprints still match at the end" | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:152 | Task 3 |
| INF-003 | "check 1 ends in PASS or FAIL" | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:152 | Task 3, defective (M3) |
| INF-004 | "A result line from another freeze is refused." | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:155 | Task 1 |
| INF-005 | "part 08 and the coordinator's word for the paid reader calls" | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:157 | constraints, partial (M4) |
| INF-006 | "yes, reader calls only" | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:159 | constraints |
| INF-007 | "Every part also passes the experiment's own tests" | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:161 | Task 1 |
| INF-008 | "`make test`, `make lint` and `make verify-sync`" | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:161 | unmapped (M2) |
| INF-009 | "Freeze on four ways of weakening a test" | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:165 | Task 1 |
| INF-010 | "A change to merged part 08 code is in scope only where the run needs it, and the plan names it." | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:167 | Task 1, effect defective (M1) |
| INF-011 | "are saved with a hash before the first scored run" | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:50 | Task 2 |
| INF-012 | "Every line of the pass rule above is measured and reported" | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:69 | Task 3 |
| INF-013 | "A reader who does not know the arm confirms every flag." | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:48 | Task 3 (M1) |
| INF-014 | "A result file gives every number per case and per arm" | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:67 | unmapped here, left to the last part (M6) |
| INF-015 | "nothing in the live workflow has changed" | /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1672-o1/issue.md:68 | constraints |

## Checked and found sound

A figures.py that fails to import before the freeze is now caught (plan line 44). The figures file name matches what the scorer reads (/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/proof.py:186). The removed location() function has one caller (/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/fix_removed/check.py:262). The reader-call budget covers the minimum for 40 flags (18 calls needed, 18 left); ties or repeats could exceed it, and the plan says to stop and ask.

## Grounding gaps

None.

## How sure, and limits

- Blind grades: first pass 0.64, reviewer cards 0.79 and 0.78.
- The plan's author model is unknown, so reviewer independence from the author is not verified. One reviewer asked for as Claude Haiku 5.5 was served by gpt-6.1-sol. The graders' model and the reviewers' routing go through the gateway.
- The debate's hidden-assumption step was skipped (quick depth). No project tests were run.
