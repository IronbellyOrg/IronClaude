# Evidence Validation Report

Written by the orchestrator from the evidence-validator agent's reply (the agent had Read, Grep and Glob only and could not write the file).

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-950/.dev/issues/950/worker-plan-w9/nested/reflect-1/REPORT.md
**Total citations**: 16
**Verified**: 16
**Dropped**: 0
**Suggested report status**: success

| # | Citation | Verdict | Evidence |
|---|---|---|---|
| 1 | plan 19-25 | KEEP | Constraints bullets, including the S13-inert and out-of-scope bullets |
| 2 | plan 23 | KEEP | `retry_cap` row not written yet; S13 text inert until the sweep prints `cap_reached` (W8) |
| 3 | plan 40 | KEEP | Task 1 `git diff -U0` check "for this task"; baseline for M1, meetable on its own |
| 4 | plan 55 | KEEP | Task 2 check "exactly one modified line ... and no other line" |
| 5 | plan 100 | KEEP | `-k s13_placement`; plan names the helper, not the tests |
| 6 | plan 111 | KEEP | `-k cap_sentence`; tests not named |
| 7 | plan 121 | KEEP | "so that the same run proves the S13 edit left both rules intact" |
| 8 | plan 124 | KEEP | `-k s13_read_only`; tests not named |
| 9 | WORKER-CONTRACT.md:133 | KEEP | S12 row; line 134 blank |
| 10 | WORKER-CONTRACT.md:307 | KEEP | WC-16 paragraph with the "missing heartbeat" sentence |
| 11 | test_worker_contract.py:25 | KEEP | `RULE_PHRASES = {` |
| 12 | test_worker_contract.py:856-867 | KEEP | `_check_rule`: `phrase in text` and ident on the first phrase's line, nothing else |
| 13 | test_worker_contract.py:1012 | KEEP | parametrize decorator over `sorted(RULE_PHRASES)`; the test is on line 1013 |
| 14 | test_worker_contract.py:1241 | KEEP | same decorator for the removal test |
| 15 | S13 row equals addendum 3.1 | KEEP | plan line 34 matches addendum line 178 cell for cell |
| 16 | WC-16 paragraph is one line | KEEP | 306 blank, 307 whole paragraph, 308 blank |

Not checked: claims without a file:line (tree sha256, `source.md` length); the orchestrator verified the hash by recompute.
