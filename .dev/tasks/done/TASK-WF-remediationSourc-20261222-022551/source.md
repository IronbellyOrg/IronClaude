# Remediation: Troubleshoot Report (sweep flags a succeeded worker contract as invalid when reason and blocked_question are omitted)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1155/.dev/troubleshoot/bug-sweep-flags-succeeded-worker-contract-20261222013638/REPORT.md

## Summary

A worker_status succeeded contract that omits reason and blocked_question is reported by the sweep as "missing keys blocked_question, reason". The cause is one line in contract_problems (src/superclaude/cli/sweep/classify.py lines 154 to 156), which requires all seven worker-contract keys whatever the status. The reader in src/superclaude/cli/sweep/probes.py records key presence correctly and needs no change. The fix is a status-conditional exemption in classify.py: reason and blocked_question may be absent only when worker_status is succeeded, every other status keeps all seven keys required, and a blocked contract with an empty or absent blocked_question stays flagged. Table tests and the worker rule WC-4 are updated to match. Confidence is 0.92 and the diagnosis stopped at Tier 1.

## Files

- R-001: src/superclaude/cli/sweep/classify.py: in contract_problems, read the status before the key check and leave blocked_question and reason out of the missing list when the status is succeeded; add one module constant naming the two keys; update the contract_problems docstring (lines 142 to 150) to say the two keys may be absent on a succeeded contract only.
- R-002: tests/sweep/test_classify.py: rewrite _missing_key_cases (lines 967 to 975) so a succeeded contract is flagged only for the five always-required keys, while missing reason and missing blocked_question stay flagged for partial, failed and blocked contracts; add ok cases for a succeeded contract that omits reason, omits blocked_question, or omits both; keep the blocked-without-question cases (lines 1039 to 1056) and the outcome-mismatch cases.
- R-003: src/superclaude/core/WORKER-CONTRACT.md: add a sub-bullet under WC-4 after line 34 saying blocked_question and reason may be omitted when worker_status is succeeded, and that every other missing key and a blocked contract without blocked_question are still flagged by the sweep. Do not edit the sentence at line 34, because tests/skills/test_worker_contract.py line 186 pins a fragment of it.

## Acceptance

- A contract with worker_status succeeded that omits reason and blocked_question, either one or both, gives no problems from contract_problems (issue criterion REQ-1155001).
- Every other missing key on a succeeded contract, any missing key on a partial, failed or blocked contract, and a blocked contract without blocked_question are still flagged (issue criterion REQ-1155001).
- WC-4 in src/superclaude/core/WORKER-CONTRACT.md states that the two keys may be omitted on success (issue criterion REQ-1155002).
- Table tests in tests/sweep/test_classify.py cover both the allowed omissions and the still-flagged cases (issue criterion REQ-1155003).
- R-004: uv run pytest tests/sweep/test_classify.py tests/skills/test_worker_contract.py tests/skills/test_implement_unattended_report.py passes; the partial-contract check at tests/skills/test_implement_unattended_report.py lines 1648 to 1652 keeps passing because partial stays strict.
- R-005: src/superclaude/cli/sweep/probes.py and src/superclaude/cli/sweep/models.py are unchanged.
- R-006: The change is limited to the files listed under Files.
- R-007: No new lint or type errors introduced; make verify-sync is clean and nothing under .claude/ is staged.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1155/.dev/troubleshoot/bug-sweep-flags-succeeded-worker-contract-20261222013638/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1155/.dev/troubleshoot/bug-sweep-flags-succeeded-worker-contract-20261222013638/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1155/.dev/troubleshoot/bug-sweep-flags-succeeded-worker-contract-20261222013638/tier1-hypothesis.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1155/.dev/troubleshoot/bug-sweep-flags-succeeded-worker-contract-20261222013638/impact/impact.md

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261222-015042 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-015042/)
- Review report: .dev/reflect/pre-remediationsourc-20261222015248/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
