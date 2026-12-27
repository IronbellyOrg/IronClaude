# Codegraph grounding

## Run state

index_state: fresh
access: mcp
checked_at: 2026-12-27T16:28Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1671
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1671

## Resolved symbols

Read with sed and Grep after the fresh check, under `src/superclaude/cli/review/decide/eval/`: `Unit`, `UnitKey`, `Outcome`, `Supervisor` (`__init__`, `acquire`, `_run_unit`, `_launch`, `_commit`, `_finalize`, `_outputs`) in `runner_supervisor.py`; `Deps`, `InputGuard`, `gateway_credentials`, `build_call_env`, `CALL_TIMEOUT_S`, `RETRY_DELAYS` in `runner_env.py`; `Stream`, `read_stream`, `capture`, `read_log`, `_attribute` in `evidence.py`; `open_proxy`, `start` in `proxy.py`; `ROLES` in `calls.py`. In the experiment folder: `_CALL`, `_ROW` in `ftd/formats.py`; `parse_review`, `parse_find`, `parse_disprove` in `ftd/reply.py`.

## Dependents

The plan changes no existing symbol. It adds one module that imports the call layer above.

## Pre-check

Named files exist and the named symbols were found by Grep; no dependents to list, since no existing symbol changes.
