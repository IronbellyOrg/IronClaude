# Codegraph grounding: TASK-WF-plan02StopGuardN-20261226-192729

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed)
- checked_at: 2026-12-26T19:24Z (status tool; latest file indexed 2026-12-26T19:21:11Z)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1775
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1775
- access: mcp
- tokens: none for the readiness check. The index holds no shell language (languages listed: python, yaml, javascript, typescript, liquid, xml), so the one changed product file, a Bash script, was resolved with Read and Grep (the floor); the test files are Python and were read directly.

## Resolved symbols

| Named by the source | Resolved to | How |
|---|---|---|
| `worker-stop-guard.sh` line 10 | `src/superclaude/hooks/scripts/worker-stop-guard.sh:10`, `# worker-stop-guard-version: 3` | Read |
| line 177 (the call) | `:177`, `timeout -k 0.5 ... orca "${args[@]}" \| head -c 262144`, inside `wsg_worker_list` (`:165-198`) | Read |
| line 203 (program-present check) | `:203`, `command -v orca && command -v timeout && command -v head`, inside `wsg_resolve_identity` (`:200-238`) | Read |
| lines 303-304 (on path field) | `:303-304`, `WSG_ORCA_ON_PATH=no` then `command -v orca ... && WSG_ORCA_ON_PATH=yes`; written at `:367-368` and `:389`, `:416` | Read |
| time budget | `:167` (4000 ms deadline), `:168` (no call under 1000 ms), `:172-173` (call limit), `:207` (3 pages) | Read |
| log row fields | `identity_reason` `:405`, `orca_exit` `:411`, `orca_on_path` `:416` | Read |
| `tests/hooks/test_worker_stop_guard.py` line 104 | `:104`, `assert "# worker-stop-guard-version: 3" in lines[:10]` | Read |
| `tests/hooks/test_worker_stop_guard_identity.py` | helpers `FAKE` `:36-55`, `_run_raw` `:75-133` (fake written at `:96-99` under the name `orca`), `_run`, `_one`, `_pages`; enforce test `:347-364` | Read |

## Dependents

- Version line: pinned only at `tests/hooks/test_worker_stop_guard.py:104` (Grep for `worker-stop-guard-version` over `src`, `plugins`, `tests`, `scripts`, and over `docs/architecture`, `docs/designs`, `docs/developer-guide`, `docs/user-guide`, `docs/testing/release`: no other hit).
- Plugin copy: none (Glob `plugins/superclaude/hooks/scripts/*stop-guard*`: no file).
- Tests that start the script with a fake `orca` and must keep passing unchanged: `tests/hooks/test_worker_stop_guard_block.py` (fake at `:82`), `tests/hooks/test_worker_stop_guard_cap.py` (fake at `:72`), `tests/hooks/test_worker_stop_guard.py` (`orca_on_path` test at `:342-353`, script text test at `:108-123`).
- Script text test `tests/hooks/test_worker_stop_guard.py:108-123`: the only verb after the words `orca orchestration` in the script text may be `worker-list`; a new comment or call must keep that.
- Documents that name the script (not changed by this plan; the source names no extra file): `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:217`, `docs/designs/worktree-write-boundary.md:61,222`, `docs/developer-guide/technical-architecture.md:87,344`, `docs/testing/release/G16-guard-hooks.md:3,122,127,130`. None pins the version line or a line number of the script.

## Pre-check

Advisory, read with Read, Grep and Glob (no new readiness check).

- Task 1: `tests/hooks/test_worker_stop_guard_identity.py` exists; `FAKE` (36-55), `_run_raw` (75-133), `_run`, `_one`, `_pages`, `ARGS_FIRST`, `OPEN` resolve.
- Task 2: `src/superclaude/hooks/scripts/worker-stop-guard.sh` lines 10, 167-173, 177, 203, 207-237, 303-304 hold what the task says; `tests/hooks/test_worker_stop_guard.py:104` pins version 3; `:108-123` is the script text test; `:42` of the script reads `ORCA_TERMINAL_HANDLE`. The two dependent test files exist.
- Task 3: `test_a_missing_tool_makes_no_call` exists (`tests/hooks/test_worker_stop_guard_identity.py:251`); fake behaviours `sleep`, `sleep_ignore_term`, `exit`, `garbage`, `pages` exist in `FAKE`.
- Task 4: names only package artifacts.
- Dependents no task names: the four documents listed under Dependents describe the script but are outside the files the source allows; none pins a value this plan changes.
- Result: 4 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents that pin a changed value.
