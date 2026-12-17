# Tier 1 reflect card: UC-1 pre-execution audit of TASK-WF-remediationPropo-20261204-172720

Reviewer: reflect-reviewer agent (read-only), persisted by the orchestrator on receipt. coverage_pct 43/45 = 0.956 (unmapped R-33 falsification run; partial R-34 positive witness). Citations checked 27: 22 held, 4 did not hold, 1 off by one. Reviewer confidence 0.72.

## Findings

B1 (Blocking, Missing; Task 9, same pattern in Task 15). Task 9 bumps the guard header to version 4 and lists only tests/hooks pins. src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1015 holds GUARD_VERSION_LINE = "# launch-level-guard-version: 3"; the launcher check at orca_worktree.py:1162-1163 rejects a guard script without that line. Pins also at tests/skills/test_issue_orca_worktree.py:1426, 2190-2198, 2353-2356. Task 15 has the same miss for L2_VERSION_LINE (orca_worktree.py:1016) and tests/cli/test_install_hooks.py:1151.

B2 (Blocking, Decision; Tasks 4, 6, 7, 8, 10). The head-bound record binds to the head at record time (Task 7) and Task 8 lifts a refusal only if the head still equals it, but the launch-prompt gate (Task 4) runs before the worker's own commit and the Wave 0 gate (Task 6) runs after the commit and push. The worker's own commit moves the head, so Wave 0 refuses after the push. WORKER-CONTRACT.md line 301 says the go ends when the head moves to "a commit the run did not make".

B3 (Blocking, Missing; Tasks 1, 4, 6). Source lines 124-125 (falsification run on the issue-706 checkout and the hardening proof, including a positive witness from both the launch-prompt step and Wave 0) are not covered. Task 6 saves only a Wave 0 refusal artifact.

B4 (Blocking, Missing; Tasks 12, 13). remediation.md:28 holds the route usage line `REM route --blocking ... [--regenerated-already] [--forced ...]`. No task adds `--regenerations <n>` or `--owner-order` to that usage line or to the Wave 4R instructions (remediation.md lines 76-91 and 31 and 84, SKILL.md:101 only). An agent following the text omits the counter and the cap never fires.

M-1 (Task 1): `--base` default origin/integration; behaviour on a missing ref or git failure is unstated; must be fail-closed.
M-2 (Task 2): place does not copy the digest, which deviates silently from source 6d "carried forward by place"; state it in Constraints.
M-3 (Tasks 2, 12): plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md is a sixth mirrored file, edited without a mirror copy step.
M-4 (Task 7): existing row machinery does not fit: _locked needs an initialised directory (approval_record.py:101-105), _row_is_valid accepts only adoption and approval kinds, CHANNELS is label/comment/reply (approval_record.py:43). State storage, lock, channel and schema.
M-5 (Task 8): "every refused package id listed" would also lift E-PLAN-CONTRACT refusals (symlink, duplicate key, digest mismatch); say which refusals a record may lift.
M-6 (Task 9): guard version bump forces re-claim in claimed repositories (design doc section 19); state the cost in Task 9.

Notes: N-1 Task 6 pin lines are wrong (pins sit at test_static_grep.py:633-653 and test_merge_guard_protocol.py:347-381; test_worker_contract.py:2938 also matches "BEFORE creating anything"). N-2 tests/cli/test_issue_pipeline_registered.py:10-15 checks only the group and plan-hash, not a list of commands. N-3 881 push line L1543 vs L1544. N-4 Task 12 drops the source's mark --regenerations flag (equivalent). N-5 pre-push spike: hook cannot call git, honouring a head-bound record is likely not feasible. N-6 Task 11: behaviour of --owner-order with no --forced, and owner-ordered regenerate bypassing the cap, unstated.

Ordering: O-1 Task 4 points at Task 5's stop definition without depending on it; O-2 Task 8 edits the Task 4 and Task 6 texts without depending on them; O-3 Task 9 leaves tests/skills failing until Task 13 (see B1); O-4 Phase 4 revertability holds, residual overlap of Tasks 2/5/12/13 on remediation.md lines 84-91.

finding_counts: {blocking: 4, medium: 6, note: 6}. Verdict FAIL.
