# Review 2 of TASK-WF-remediationPropo-20261204-174212 (reflect --mode pre re-review)

Counts: blocking 2, medium 4, note 1. Only the two blocking findings are to be repaired.

## F1 (Blocking, Decision). Tasks 4, 10 and 13: renumbering the submit block breaks a pinned test the plan never lists.

Task 4 inserts a step after the commit step and says "Renumber the later steps", so the push step becomes step 6. `tests/skills/test_worker_contract.py` line 4074 pins the exact line "5. Push the current feature branch..." as a registry key; the commit line at 4058 ("4. Commit with...") stays valid. Task 4 lists only `tests/skills/test_launch_prompt_handoff.py` and `tests/skills/test_issue_orca_worktree.py`. Consequence: Task 4's commit leaves `tests/skills/test_worker_contract.py` failing, and the acceptance runs in Task 10 and Task 13 fail as written. Fix: Task 4 names the line 4074 registry entry (and re-checks 4058) and adds `tests/skills/test_worker_contract.py` to its test list and its pytest acceptance line.

## F2 (Blocking, Decision). Task 16: the record-pass witness cannot pass with the fixture as described.

The throwaway package has `review_verdict: FAIL` and open blockers and no digest. Task 1 refuses "verdict present and no digest" with `E-PLAN-CONTRACT`, and Task 8 says a record never lifts `E-PLAN-CONTRACT`, so the acceptance line "`witness-record-pass.txt` shows `approved_by_record: true`" cannot be met. Fix: the fixture package carries a `reviewed_plan_sha256` that matches the sha256 of its plan file, so only `E-PLAN-REVIEW-FAIL` fires; say so in Task 16 for all three witness files.

## Medium and note findings (do not repair): F3 stop definition omits head sha in Task 5 text; F4 resume path unwritten; F5 pre-push spike should ask whether the hook can honour the record; F6 default base ref origin/integration fails closed in other repositories.
