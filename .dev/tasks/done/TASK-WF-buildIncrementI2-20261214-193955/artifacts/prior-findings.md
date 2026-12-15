# Re-review (review 4, the one extra round Clay allowed): plan TASK-WF-buildIncrementI2-20261214-174417

Verdict: FAIL, 2 blocking findings open. Scope: the changed lines plus the prior blocker R3-F1. One fresh read-only reviewer (opus). Shortened form as before (no calibration agent, no debate, no separate evidence-validator).

R3-F1 resolved: tasks 17 and 19 now expect outcome `partial` with exactly the two "wave 8 is not built" and "wave 12 is not built" items (closeout.py lines 153 to 164; vocabulary.json lists waves 8, 11, 12 unbuilt, task 17 removes 11).

Open blocking findings (both Decision, in the same acceptance text):
- R4-F1, task 17 (line 244 of the plan): "a clean apply ... exactly the two not-built items" is false for a result block read right after `apply` or after `ready-check`: closeout.py lines 129 to 142 add "wave 11 has not ended" or "wave 13 has not ended" while `next_wave` returns that wave, and `ends_13` only holds after `status --final` writes `result.md`. Fix: say the block is the one `status --final` writes after `apply --approved` and `ready-check`, or expect the extra wave item.
- R4-F2, tasks 16, 17, 19 (plan lines 225, 240, 266): task 17 adds an escalation for "each story that ready-check.md lists", but ready-check.md also lists the writer's own stories as "start left to a person" (the replay writer owns 60 of 129 stories), so task 19's "no other escalation" check fails. Fix: limit that escalation to stories listed with a skip word or `blocked`, or have task 19 expect the "start left to a person" items.

No Medium findings. Reviewer confidence 0.80.
