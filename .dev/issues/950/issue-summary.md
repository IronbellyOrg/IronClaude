# Summary: #950 [FEATURE] A Stop hook for workers that blocks ending a turn without worker_done or ask, so every worker works through its coordinator

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/950
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — Complex is always brainstorm; the open question (a trustworthy worker identity and delivery-state source) spans hooks, installer, the worker contract and live Orca verification.

## What the issue asks for

Add a Stop hook that applies only to a positively identified, active, dispatched top-level worker. When such a worker tries to end its turn without `worker_done` or a pending `ask`, the hook blocks the stop with a short instruction to continue or report to its coordinator. It must allow the contract's exceptions (S6 handoff, `consumer_fenced`, settled worker, pending ask), fail open whenever identity or state is uncertain, avoid loops and message spam, keep the existing launch-level guard and the user-level Orca Stop hook working, and roll out log-only first with a kill switch. The issue states five acceptance criteria. How to identify a worker safely is left open, and the accuracy check confirms the contract has no machine-readable worker identity today.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/hooks.json` | Framework registrations; has no `Stop` key today (events at lines 3, 44, 84, 136, 159). |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/launch-level-guard.sh` | Existing guard (UserPromptSubmit and PreToolUse, fail-closed for bound sessions); the only session-id binding store found, and the pattern to copy or avoid. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/install_hooks.py` | Script list and additive settings merge; the new script and Stop registration go here. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md` | WC-14 (line 64), S3 to S12 table (lines 121-133), nudge ladder; defines the allowed exceptions and the coordinator-side sweep. |
| `/home/coder/.claude/settings.json` | Existing user-level Orca Stop hook (line 99) that must keep running. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/cli/test_install_hooks.py` | Installer coexistence and idempotence tests to extend. |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/cli/test_verify_sync_hooks.py` | Sync regression coverage for hook scripts. |
| Claude Code Stop hook (https://code.claude.com/docs/en/hooks) | Input has `stop_hook_active`; block by `decision: "block"` plus `reason`, or exit code 2; 8-consecutive-continuation cap. |

## Analysis

None: the accuracy check found the issue current, so no analysis ran. Two evidence citations in the issue's risk table (`install_hooks.py:82-88` and `:14-15`) have drifted and should be re-pointed when the issue is planned.
