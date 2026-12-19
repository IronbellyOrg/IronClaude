# Review 3 of refactor-plan.md (revision r3)

Folder F = `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/brainstorms/20261201-review-panel-unify-issues/adversarial/adversarial/`. Line numbers are those of `F/refactor-plan.md` r3.

## Verdict: PASS

R2-1 is resolved. The edits introduce no new blocking defect (Decision, Missing or Safety).

## R2-1: resolved

The stall was: an unanswered D8 (or D7-b) stopped RP-13, so under the strict chain RP-14 and the parent close could never happen. r3 breaks it in three places that agree with each other:

- Line 40 (RP-13): depends on D7 and D8 only when RP-3 finds a proven design. If RP-3 finds none, RP-13 closes "none proven" without waiting for either card. If D7 is b or c, or D8 is unanswered when RP-13 is claimed, RP-13 closes as not planned with the re-test not run, naming the owner's answer or "D8 unanswered on <date>", and the re-test is carried to #487.
- Line 71 (close rule (a)): lists those same closes as allowed, and adds RP-10 under D3-b with D8 unanswered (default stays `legacy`, no flip, G-Q1 not run). Rule (c) still exempts D8, and the rule says #487 and D8 are not required.
- Line 59 (D8 row): "carried to #487 when RP-13 (or RP-10 under D3-b) closes as not planned". This no longer points at RP-14, which could not close in that case.

The fix-map row for R2-1 is on line 184 and matches these edits.

## New blocking defects: none

Checked against the r3 edits:

- Chain: RP-14 (line 41) is blocked only by RP-13. RP-13 can now always close: none proven, not planned, or completed. So RP-14, the #549 close under D9-b, and rule (a) can be met in every case of D7 and D8.
- Consistency: line 40, line 71 and line 59 use the same conditions and the same wording ("D8 unanswered on <date>"). Change 7 (line 87) still requires D8 answered before any G-Q run, which agrees with the not-planned route when it is not answered.
- Write limit: no new write target appears. The "carried to #487" step is a line in the #487 comment already planned in Change 9 (line 100), not a new write.
- #550: RP-13 still posts results on RP-13 and the parent, never on #550; D10-a still needs an owner grant.

## Notes (not blocking)

- Under D3-b together with D7-b or D7-c, G-Q1 has no host, so RP-10 cannot show the "G-Q1 passes" condition. Line 71 names only "D8 unanswered" for the RP-10 not-flipping close. Suggest adding "or D7 is b or c" there. The owner would have given both answers, so it is a wording gap, not a deadlock.
- Rule (c) still requires card D7 to be answered. D7 is owner-gated like D9 and D10, which is the intended design.

## What I checked

- Re-read `refactor-plan.md` r3 lines 37 to 41, 59, 69 to 72, 87 and 184 (the lines changed for R2-1 and the lines they depend on); grep'd every mention of RP-13, RP-10, D7 and D8 to find any other place that still makes the close wait on them (lines 27, 55, 58, 61, 65, 100, 117 checked; none stalls).
- Followed the strict chain and the close rule through each combination of D7, D8 and "none proven" to confirm RP-13, RP-14 and rule (a) can always be satisfied.
- Not re-checked: Medium and Note findings, and parts of the plan not touched by the R2-1 edits (they were verified in `refactor-plan-review-r2.md`).
- No file other than this one was written. No GitHub call was made.
