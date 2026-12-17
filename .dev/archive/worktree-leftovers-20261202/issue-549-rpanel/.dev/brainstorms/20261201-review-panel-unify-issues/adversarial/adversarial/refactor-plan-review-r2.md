# Re-review of refactor-plan.md revision r2

Folder F = `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel/.dev/brainstorms/20261201-review-panel-unify-issues/adversarial/adversarial/`. Line numbers are those of `F/refactor-plan.md` r2.

## Verdict: FAIL

One blocking defect remains: B-3 is only moved, not removed (new id R2-1). B-1, B-2 and B-4 are resolved.

## Old blocking findings

- B-1: resolved. Line 30 (RP-3 absorbs 550 ACs 1, 2, 6, "not AC3"); line 31 (RP-4 names the durable place and the incorporation route); line 40 (RP-13 records, folds in by RP-4's route).
- B-2: resolved. Line 38 (RP-11 closes as not planned under D2-b or D2-c); line 39 (RP-12 workflow leg only under D2-a, otherwise asserts the documented path and records 520 AC4 as not covered); line 71 (b) (same condition in the close rule).
- B-3: not resolved. Rule (c) on line 71 now exempts D8, but line 40 makes RP-13 depend on card D8, and line 59 says D8 blocks "any G-Q run (RP-13, G-Q1)". See R2-1.
- B-4: resolved. S-011 at line 115 to 117 (risk table); S-013 at line 140 to 143 (Change 17); S-001 at line 145 to 148 (Change 18); X-017 at line 40 (RP-13 cites D7); S-006 at line 77 (G-contract) and line 82.

## New blocking finding

### R2-1 (Decision): an unanswered D8 (or D7-b) still stops RP-13, so RP-14 and the parent close can never happen

- Evidence: the chain is strict (line 27: "each child blocked by the one before it"), so RP-14 (line 41) is blocked by RP-13 (line 40). RP-13 "depends on card D7 (host) and card D8 (headless rule)" (line 40). Close rule (a) (line 71) needs every child closed, and the only allowed early closes are the listed "not planned" cases: RP-8 under D6-b, RP-10 under D3-c, RP-11 under D2-b or D2-c, and RP-13 "none proven". Neither "D8 unanswered" nor "D7-b (wait for #487)" is a listed case. D8 has been unanswered since 2026-11-17 (`task2/src/issue-487.txt`). So if D8 stays open, RP-13 cannot start, RP-14 never starts, #549 never gets closed under D9-b, and the parent cannot close under (a). Line 59 says D8 is "carried to #487 if still open when RP-14 closes", but RP-14 cannot close in that case. The same stall hits RP-10 under D3-b (line 37 hosts G-Q1 there; Change 7, line 87, requires D8 answered first) and RP-13 under D7-b.
- Fix: (1) In line 40, change to "depends on card D7 and card D8 only when RP-3 finds a proven design; if RP-3 finds none, RP-13 closes 'none proven' without waiting for either card". (2) Add to rule (a) on line 71 these allowed closes: "RP-13 as not planned, re-test not run, when D7 is b or c or D8 is still unanswered, with the owner's answer (or 'unanswered on <date>') named and the re-test carried to #487; RP-10 under D3-b the same way (default stays `legacy`, no flip, G-Q1 not run)". (3) In line 59 replace "carried to #487 if still open when RP-14 closes" with "carried to #487 when RP-13 closes as not planned".

## What I checked

- Read `refactor-plan.md` r2 in full (204 lines), including the fix map. I did not re-read the other files; my r1 review (`refactor-plan-review.md`) is the baseline.
- B-1 to B-4: located each fix by line and read it against the r1 evidence.
- New defects: re-checked the strict chain against every "depends on card" and "blocks" entry (lines 27 to 41, 52 to 63), the close rule against each card option, the write order (line 103) and the "links only" lines (34, 102) against the owner's write limit (no write on #550, #733, #734, #877, #890), the old-to-new id map (line 66) against the base card order, the change count (19) and card count (12), and the Gate P rule against the card defaults (D4 and D5 defaults conflict only mildly with "a missing card answer stops RP-4"; that is owner-gated and not blocking).
- Not re-checked, as requested: Medium and Note findings.
- No file other than this one was written. No GitHub call was made.
