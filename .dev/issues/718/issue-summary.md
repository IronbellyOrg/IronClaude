# Summary: #718 [FEATURE] TUI dashboard and report views: the features of issue 655 that our current plan does not cover

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/718
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — Complex: four items (D1 to D4) across a parked skill restore, entry rendering, state-path and server security, and an external-repo copy, all gated on owner decisions and on #716, #719 and #720; a stated acceptance criterion does not make it Simple or Medium.

## What the issue asks for

It collects four report-view features from the closed design in #655 that the current plan does not cover. D1: the daily report skips issues that already have a living-report entry. D2: each entry shows the human assignee and links to the coordinator and worker sessions, or "no live session" with a reason. D3: the owner picks where the report session and its state live. D4: keep the IronFlow copy of the report skill in step. Owner comments say the work-report tool is parked, D1 and D2 are on hold with it, D3 and D4 are not pursued, and nothing is closed. Nothing is built today, so there is nothing to do until the owner un-parks it.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` (line 1037 area) | Calls `superclaude orchestrator report-entry`; escalates `surface_absent` because the command does not exist. |
| `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` (line 99, U1) | States the missing `report-entry` first-word contract. |
| `src/superclaude/cli/observe/` | Live observer code from the #409 line; the display side for any D2 links. |
| archive tag `archive/pr-684-agent-work-report` | Only copy of the removed report skill (daily pipeline, `exclude.py`, page server). |
| `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` (FR-46 line 257, Appendix B) | The plan: stages S0 to S17, D1 to D4 extend S16; FR-46 removes person-specific config. |
| `.dev/brainstorms/20261120-pr686-unify/techref/OBSERVER-SWEEP-DASHBOARD-TECHNICAL-REFERENCE.md` | Describes the daily pipeline, `exclude.py` and the state-folder server (lines near 799, 809, 823). |
| Issues #716 (C14 report-entry content, C8), #719 (page-server safety), #720 (restore), #409 and #706 (observer) | Dependencies and neighbours; #716, #719, #720, #409, #706, #717 are open. |
| IronFlow repo copy of the skill | External; never read; D4 only. |

## Analysis

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/718/analysis/analyze-sc-closeout-protocol.md`
- Accuracy check: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/718/accuracy-check.md` (verdict out_of_date: status changes only; the core "nothing is built" still holds).
