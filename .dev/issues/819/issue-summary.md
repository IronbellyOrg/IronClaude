# Summary: #819 [FEATURE] Issue watcher W11: One retry of an unknown launch outcome through Orca's operation id (FU-8, owner question Q2)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/819
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`; it needs an owner decision and a live test, and touches the launcher, the cycle, the store and the design)
- Effort estimate: 20 hours
- spec-route: brainstorm — Complex, and the "done when" line depends on a live lost-reply test and an owner decision (Q2) that are not yet made, so it hands off to `/sc:design` after a brainstorm.

## What the issue asks for

When the issue watcher launches a claim session and Orca's reply is lost (outcome `unknown`), the watcher should retry once with Orca's operation id, so that exactly one session exists and the entry ends `claimed` or `failed`. Today it only records `unknown` and prints a retry command in `status` for a person to run. The retry form (Q2) must be chosen by the owner in chat and recorded, and the real Orca argv must first be confirmed by the live test (FU-1). "Never relaunches" must stay true, and it is not known whether Orca's retry cannot make a second session.

The accuracy check found the W11 claims still current. Facts that block the build: no live-test record exists, Q2 has no recorded answer, and the design says "no automatic retry" (NG-5, AC-9).

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/launch.py` | `launch_argv`, `retry_argv` (line 168), `OPERATION_ID_PATHS` and `OP_UNKNOWN_TEXT` (UNVERIFIED reply shapes) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/cycle.py` | launch step (lines 1192-1207) records `unknown`; `status_report` (line 1400) is the only user of `retry_argv` |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/record.py` | `mark_unknown`, entry states, `reset_entry`; the store that must never allow a second launch |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher.md` | C16 (line 103), C20 (107), NG-5 (76), AC-9 (889), FU-8 (867), Q2 (873) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher-setup.md` | runbook: live test (section 14.1), retry command (11.4), FU-8 (676) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_watch/test_launch.py` and `test_cycle.py`, `test_record.py` | existing retry and unknown-state tests; fixtures under `tests/issue_watch/fixtures/_assumed_shape/` |
| Orca CLI `agent launch --retry-launch` | external behaviour that must be verified live |
| Parent issue #717 (open) | umbrella with build order and owner decisions |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
