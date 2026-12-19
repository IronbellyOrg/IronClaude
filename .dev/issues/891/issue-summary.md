# Summary: #891 [FEATURE] Add Implement Status to the trigger and claim pipeline and move issues through the pipeline

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/891
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — Complex is always brainstorm: the work spans watcher, claim, coordinator and completion code, and the multi-step status transitions and the user-directed continuation need design choices first.

## What the issue asks for

Add Implement as a Project Status the issue watcher reacts to. An issue moved to Implement from Backlog, Ready or In Review, and approved, assigned and labelled, should run `/sc:implement` on its existing tasklist. The pipelines (Research, Spec, Plan, Implement, Full, Full + Submit, Worktree) should move the Status step by step and end in In Review. When a user moves a worktree issue out of In Review, the coordinator should instruct the worktree agent to continue. An in-session go-ahead from the user should update the Status to match. Approval, assignment, label safeguards and coordinator-only Project writes stay.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/issue_watch/predicates.py` | `ALLOWED_STATUSES` (line 300) lists the four accepted Statuses |
| `src/superclaude/cli/issue_watch/launch.py` | `PROMPT_PATTERN` (line 33), `STAGE_OF_STATUS` (line 40) and the governed-level gate `GOVERNED_LEVELS_ALLOWED = False` (line 48) |
| `src/superclaude/commands/issue.md` | `--stage` and `--pipeline` flags (lines 43 to 45), only four stages |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md` | Next-steps rules (line 80) that forbid `/sc:implement`, and the plan boundary (line 82) |
| `src/superclaude/core/WORKER-CONTRACT.md` | Coordinator "Issue pipeline duties" (lines 294 to 303): approval mirroring and completion |
| `src/superclaude/cli/issue_pipeline/complete.py` | `END_STATUS` (line 55) sends every stage straight to In review; `complete()` at line 346 |
| `docs/designs/issue-watcher-status-pipelines.md` | Design of the pipelines; section 9 covers the completion update |
| `tests/issue_watch/test_predicates.py`, `test_launch.py`, `test_cycle.py`, `tests/issue_pipeline/test_complete.py` | Existing regression surfaces to extend |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
