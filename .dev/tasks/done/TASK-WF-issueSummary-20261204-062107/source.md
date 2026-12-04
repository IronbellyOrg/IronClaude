# Summary: #1102 [FEATURE] pr-submit: raise the default Review Repair rounds from 2 to 4 and the hard cap from 5 to 6

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1102
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`; one pr-submit subsystem, including its protocol, documentation and tests)
- Effort estimate: 6 hours
- spec-route: design — Medium with explicit acceptance criteria for default four rounds, acceptance of six, rejection of seven, unchanged monitor levels and a live fourth repair round.

## What the issue asks for

Raise the number of automatic review repair rounds from two to four by default and allow an explicit budget up to six instead of five. Keep the monitor's existing permission levels unchanged, including its separate default level three. Update the implementation, agent instructions, current user guides and regression tests, and record a real PR run reaching a fourth repair round without a budget override. The issue explicitly asks for direct implementation followed by PR submission, without a workflow-planning pass; the spec-route classification above records issue readiness, not permission to discard that requested execution order.

The feature remains unimplemented on `origin/integration` at `6edf3355ef6b5769af343df9517d9745208374a4`. Correct one test-description detail: the one-round clamp is triggered by an oversized-PR decline, not reviewer silence. The live run still depends on obtaining sequential attributable reviewer findings; this check did not perform that run.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/pr_submit/fsm.py` | Default 2/cap 5, parser validation and error text; `SkillArgs`, `RunConfig` and context fallbacks use the default. |
| `src/superclaude/pr_submit/loop_guard.py` | Independently declared 2/5 constants, `RoundCounter` default, attributed monotonic counting and `>=` halt gate. |
| `src/superclaude/commands/pr-submit.md` | Agent-facing option default, cap, synopsis and examples; monitor levels must stay unchanged. |
| `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` | Real review/repair orchestration and its separately stated option bounds. |
| `src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md` | Documents the round budget and counting invariants. |
| `src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md` | Preserve the independent single-shot decline fallback and one-round clamp. |
| `tests/pr_submit/test_skill_parse.py` | New default and cap boundaries; retain zero-budget and monitor-choice tests. |
| `tests/pr_submit/test_loop_guard.py` | Four-round and six-round boundary coverage; preserve lower explicit budgets, clean exits and fallback invariants. |
| `tests/pr_submit/test_edge_cases.py` | Existing residual cap-5 case should cover cap 6. |
| `docs/user-guide/flags.md`, `docs/user-guide/commands.md` | Current public default/cap descriptions; the flags row has moved to line 182. |
| `docs/testing/v5.0.0/user/D07-pr-submit.md` | Historical release checks pin old values; assess without rewriting past results. |
| Disposable fork PR and configured reviewers | Required live evidence of a fourth default repair push, then clean/default-budget termination; reviewer availability is not known yet. |
| Issue #1047 | Related but distinct whole-run draft merge-guard bug, not a duplicate and not scope to bundle into this request. |

The 6-hour estimate includes approximately 1.5 hours for synchronized implementation/instruction changes, 1.5 hours for tests and documentation, and 3 hours for the required live review evidence and regression gates. Reviewer availability may add waiting time; the estimate assumes the sequential review test can be arranged. No security or data-migration change is required by this request.

## Analysis

- [Standard-depth pr-submit analysis](analysis/analyze-pr_submit.md): scope, findings, minimal fix approach, test plan and limits. Followed the installed analyze command without a depth override; codegraph/Auggie MCP lookups were unavailable, so source checks used revision-qualified git inspection.
- [Accuracy check](accuracy-check.md): substantive request is current; fallback terminology and one component line reference need correction. No source edits, automated tests or live review tests ran during this check.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261204-053833 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261204-053833/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1102/.dev/reflect/pre-issueSummary-20261204054333/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issueSummary-20261204-061509 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261204-061509/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1102/.dev/reflect/pre-issueSummary-20261204054333/rereview-1/report.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
