# Reflect report (UC-1, pre-execution): issue 916 plan

Plan: .dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-041126/TASK-WF-issue916Ironbell-20261201-041126.md
Spec: .dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-041126/source.md
Tier reached: 2 (3 reviewers: sonnet, haiku, opus; blind-calibrated; adversarial merge). coverage_degraded: parsed-sparse (0 parsed ids, 12 inferred rows).
Status: partial (convergence blocked by one HIGH unaddressed invariant, INV-001; evidence validator dropped 1 citation).
Merged card: adversarial/merged-card.md. Citations re-read by the evidence validator: 32 checked, 31 hold, 1 dropped.

## Findings that survive (graded by consequence)

- M1 Blocking (Decision): Task 1 requires the inventory to say only merge-executor among the 32 can be overridden by a caller. False for implement-retry-adviser (src/superclaude/skills/sc-implement-protocol/refs/retry.md:187, :189: the Agent call always passes a model). troubleshoot-analyst can be overridden through --models (src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:414; src/superclaude/commands/troubleshoot.md:55); that half is an inferred, conditional override, applied only when a user passes --models. Fix: Task 1 lists all three agents with file and line, says the list may be incomplete, and requires a per-agent-name caller sweep.
- M2 Medium: Task 11 runs only tests/skills, tests/agents, tests/commands; other tests read the changed agents (tests/audit rf-* files, tests/troubleshoot/test_diagnostic_worker_contract.py:33-43). tests/unit/test_cli_install.py was DROPPED by the validator (it never reads agent content). No break was shown.
- M3 Medium: CI runs ruff format --check (.github/workflows/test.yml:106); the plan runs only make lint.
- M4 Note: Depends-on lines incomplete for Tasks 6, 8, 9.
- M5 Note: Task 9 says to read line 17 of docs/reference/model-aliases.md first; line 17 is unrelated.

## Dropped by the evidence validator

- tests/unit/test_cli_install.py as support for M2 (no line given; the file does not read agent content).

## Open probe notes (not findings)

INV-001 (HIGH): the three-agent list may still be incomplete (troubleshoot specialist lenses). INV-002, INV-006, INV-008 (MEDIUM). Full table: adversarial/adversarial/invariant-probe.md.

## Recommendation

Revise Task 1 (plan lines 28 and 32), add ruff format --check and a wider test run to Task 11, fix the three Depends-on lines and the line-17 pointer, then run /sc:implement.
