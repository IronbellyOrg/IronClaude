# Codegraph grounding: TASK-WF-design-20261204-054924

## Run state

- index_state: stale
- token: graph:stale
- checked_at: 2026-12-04T05:49:24Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1108
- access: none (no codegraph call was made)
- reason: `codegraph init --yes` for a worktree of this project (pid 1647350) was still running after the 60 s wait of the readiness check, so `codegraph_status` was skipped. Every lookup below used Glob, Grep and Read.

## Resolved symbols

| Symbol or file | Where (read this run) |
|---|---|
| `stale_prompt`, `route_floor_refusal`, `cmd_enforce`, `cmd_launch` | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (read lines 1910-1962, 2006-2083) |
| `stage_of_prompt`, `_STAGE_BLOCK`, `decide` | `src/superclaude/cli/issue_pipeline/route_floor.py` (read in full) |
| `_route_floor_gate`, `handoff_create_command` | `src/superclaude/cli/issue_pipeline/cli.py` (read lines 160-290) |
| `_REPO` (setup refusal `bad-repo`) | `src/superclaude/cli/issue_pipeline/handoff.py:96,158` |
| Step 2a, guarantee paragraph, step 4a | `src/superclaude/skills/sc-issue-protocol/refs/claim.md` lines 104, 106, 109 |
| H2, H6 | `src/superclaude/core/WORKER-CONTRACT.md` lines 427, 431 |
| `GUARANTEE_LIMITS`, step 2a and step 4a tests | `tests/skills/test_issue_protocol.py` lines 2543, 2593, 2606 |
| `run_enforce`, enforce tests, `launch_scene`, `run_launch`, `floor_files`, `REAL_FLOOR` | `tests/skills/test_issue_orca_worktree.py` lines 2089-2165, 1436, 1474, 3406-3418 |
| `_create_args`, `_floor_inputs`, `NO_BRAINSTORM`, `HELD`, network test | `tests/issue_pipeline/test_handoff_cli.py` lines 58, 290, 283-287, 443 |

## Dependents

- `stale_prompt`: called by `cmd_launch` (line 2077) and `cmd_enforce` (line 2021) only (Grep over `src`, `tests`, `plugins`, `docs`).
- `route_floor_refusal`: called by `cmd_launch` (line 2081) only; it becomes a callee of the new `start_refusal`.
- `run_enforce`: its callers are the `test_enforce_*` tests of `tests/skills/test_issue_orca_worktree.py`; adding `**env` keeps them working.
- H6 text is pinned by `tests/skills/test_issue_handoff_agreement.py` (`adopt-create` in H6, no `full-submit` in H6, H2 hash sentence): Task 3 keeps those.
- Guarantee words are pinned by `GUARANTEE_LIMITS` in `tests/skills/test_issue_protocol.py`: Task 4 keeps the old ones and adds one.
- No mirror of `refs/claim.md` or `WORKER-CONTRACT.md` is tracked outside `src/superclaude/` (git ls-files); the gitignored `.claude/` copy is refreshed by `make sync-dev` in Task 9.

## Pre-check

Run before the reflect call, read-only (Glob, Grep, Read).

- Files named by the tasks all exist: orca_worktree.py, route_floor.py, cli.py, claim.md, WORKER-CONTRACT.md, test_issue_protocol.py, test_issue_orca_worktree.py, test_handoff_cli.py, test_launch_prompt_handoff.py, test_issue_handoff_agreement.py, test_route_floor.py.
- Symbols named by the tasks resolve: every function and test name in the plan was read in its file this run.
- Dependents of the touched symbols that no task names: none found.
- `graph:stale`: nothing here is from the graph index.
