# Summary: #1147 Workers pushed plan packages with review_verdict FAIL into pull requests that were merged; more than six blockers must force a full regenerate

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1147
- Type: bug
- Complexity: complex (rubric: `refs/claim.md`; crosses workflow routing, claim handoff and publication gates)
- Effort estimate: 24 hours
- spec-route: brainstorm - Complex cross-system bug; establish the cause through the explicitly requested troubleshooting investigation before settling the design.

## What the issue asks for

Stop finished plans with failed reviews or unresolved blocking findings from being committed, pushed or submitted as finished plans, unless the owner explicitly orders that exception in chat. More than six blocking findings must always require a full regeneration, even after an earlier regeneration or a forced surgical request. The issue first requires `/sc:troubleshoot` to explain how two workers submitted three failed plans, with its final report and remediation proposal written as Markdown for the coordinator to add to the issue. Preserve the existing implementation refusal and test that passing replacements can proceed even when failed predecessors remain archived.

The incident remains valid, but the accuracy verdict is out_of_date for one current-code explanation: fetched integration now continues a full-level plan chain to implementation, with a locator that skips FAIL packages. The older stop-at-plan behavior still applies at worktree level; actual incident prompts and installed versions must be recovered rather than inferred from today's instructions. The estimate allocates about 6 hours to troubleshooting and evidence, 10 to coordinated gate and routing changes, and 8 to focused tests and regression checks; it is an estimate, not work already performed.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` | Forced routes precede thresholds; a second regenerate becomes escalate. Both conflict with the new absolute rule above six blockers. |
| `src/superclaude/skills/sc-workflow-protocol/SKILL.md` and `refs/remediation.md` | Workflow rules and regeneration limits must agree with the route helper and preserve final review evidence. |
| `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` | Full-submit instructions currently reach commit and push without a final plan-review check. Integration also has a separate full-level plan continuation block. |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md` and `scripts/orca_worktree.py` | Generated chains, tasklist selection and level-dependent prompt rendering; current integration differs from the older installed and Coordinator versions. |
| `src/superclaude/skills/sc-pr-submit-protocol/` | Direct submission entry point needs consideration, not only claim-generated instructions. No review_verdict or open_blockers check was found in the checked revision. |
| `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` | Already refuses managed FAIL plans before writes or ledger creation; retain this protection. |
| `/home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/archive/` | Retains failed packages ending 095536, 121217, 124916 and 130342 with final blocker ids. Stored finding_counts can describe a prior review. |
| `/home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/to-do/TASK-WF-regenerateSource-20261203-133034/return-contract.yaml` | Later successful focused review does not erase earlier failed submissions. |
| `/home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/archive/TASK-WF-designSpec-20261203-123603/return-contract.yaml` | Second worker's retained FAIL contract with M2-01 to M2-06. |
| PRs [1129](https://github.com/IronbellyOrg/IronClaude/pull/1129), [1132](https://github.com/IronbellyOrg/IronClaude/pull/1132), [1137](https://github.com/IronbellyOrg/IronClaude/pull/1137) | All merged into integration with failed-review disclosures and live failed package paths in their file lists. |
| `tests/skills/test_workflow_remediation.py` | Routing boundary, forced-route, repeated-regenerate and existing implement-refusal coverage. |
| `tests/skills/test_issue_orca_worktree.py` and `tests/pr_submit/test_pre_pr_checks.py` | Prompt rendering and publication preflight regression surfaces. |

## Analysis

- [Current routing and publication-boundary analysis](analysis/analyze-remediate.py.md), checked against fetched `origin/integration` at `27e91dc2d3e70d3da4e1c62e165f54983313793e`.
- [Accuracy check](accuracy-check.md) records the changed chain claim and verified incident evidence.

The analysis is static, not the requested troubleshooting diagnosis. No tests or live worker replay ran. Codegraph access was CLI only and Auggie was unavailable; inspection used Git revision reads, Grep, Glob and Read. Exact incident runtime errors, full session transcripts and affected installed versions: Not known yet.
