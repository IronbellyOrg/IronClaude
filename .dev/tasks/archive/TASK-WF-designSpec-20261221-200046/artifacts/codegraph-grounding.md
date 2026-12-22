# Codegraph grounding: TASK-WF-designSpec-20261221-200046

## Run state

- index_state: fresh (`codegraph_status`: 0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-21T20:02:58Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2
- access: mcp (lookup tools listed)
- tokens: none
- Note: one readiness check for this run; the `/sc:design` run before it made its own (checked 2026-12-21T19:49:05Z).

## Resolved symbols

Each row was located with codegraph and its range was Read in this session (the design run or this run) before a task names it.

| Symbol | Location | Read |
|---|---|---|
| `_unread_rows` | `src/superclaude/cli/coord_watch/observation.py:203-262` | yes |
| `observe` | `src/superclaude/cli/coord_watch/observation.py:265` | start only; body UNVERIFIED (task 1 reads it) |
| `Row`, `FINGERPRINT_FIELDS`, `CLEANUP_FIELDS`, `CUT_SHOW_REASONS` | `src/superclaude/cli/coord_watch/observation.py:62-112` | yes |
| `detect`, `_seed`, `HYSTERESIS_S`, `KIND_ORDER`, `DetectorState` | `src/superclaude/cli/coord_watch/changes.py:42-62, :173, :225` | yes |
| `build_event`, `_wire`, `_lines`, `tick`, `deliver`, `NOT_SEEDED`, `HEADER` | `src/superclaude/cli/coord_watch/pending.py:39, :56, :81, :108, :202, :329, :436` | yes except `_lines` body (UNVERIFIED) |
| `_worker_env` | `src/superclaude/cli/engine/worker.py:384-428` | yes |
| `ORCA_IDENTITY`, `_launch_env` | `src/superclaude/cli/engine/workspace.py:57, :123-143` | yes |
| `_status`, `_health`, `status_command` | `src/superclaude/cli/engine/cli.py:134-199` | yes |
| `Allowlist`, `ModuleSpec` | `src/superclaude/cli/engine/contract.py:29-51` | yes |
| `Policy`, `check`, `ArgvRejected`, `FORBIDDEN_TOKENS` | `src/superclaude/cli/engine/allowlist.py:20-47` | names only |
| `MODULES` | `src/superclaude/cli/engine/registry.py:13-17` | yes |
| `quiet_step`, `QUIET_MAX_AGE_S` | `src/superclaude/cli/sweep/module.py:153, :212` | names only |
| `CLASSES` | `src/superclaude/cli/sweep/models.py:117-126` | yes |
| `_WC16_SENTENCES`, `_check_wc16_parity` | `tests/skills/test_worker_contract.py:2220-2240` | yes |

## Dependents

Production callers (codegraph rows, call sites not individually confirmed, so these are named as dependents, not as "calls X"):

| Symbol | Dependents found | Tests that exercise it (existing files) |
|---|---|---|
| `_unread_rows` | `observe` (`observation.py:265`) only | `tests/coord_watch/test_observation.py`, `tests/coord_watch/test_module.py` |
| `detect` | `tick` (`pending.py:436`); 33 callers in all, the rest tests in `tests/coord_watch/test_changes.py` | `tests/coord_watch/test_changes.py` |
| `build_event` | `deliver` (`pending.py:329`), `_without_muted` (`pending.py:295`), the test helper `_plant` (`tests/coord_watch/test_pending.py:1182`) | `tests/coord_watch/test_pending.py` |
| `_worker_env` | `run_tick` (`engine/worker.py:529`), `_launch_env` (`engine/workspace.py:123`); 18 of the 20 callers shown are tests | `tests/engine/test_worker.py`, `tests/engine/test_workspace.py:407` |
| `_status` | `status_command` (`engine/cli.py:181`) | `tests/engine/test_cli.py` |

An empty or short list is not proof of no other caller. Tasks that change these symbols name the dependents above in their acceptance criteria and run the listed test files.

## Pre-check

Run at 2026-12-21 after the plan was gated; read-only; the plan was not changed by it except where a row says so.

- Files: every path the plan names exists (43 files by `test -e` plus the folder `tests/sweep`). Two new files are named as new: `src/superclaude/cli/sweep/pr_source.py` and `src/superclaude/cli/sweep/inbox_source.py` (the second only on the built branch of task 12).
- Symbols: 21 of 21 named definitions resolve by text search (`_unread_rows`, `observe`, `Row`, `Observation`, `DetectorState`, `detect`, `_seed`, `build_event`, `_wire`, `_lines`, `tick`, `_worker_env`, `run_tick`, `_launch_env`, `run_workspace`, `_status`, `status_command`, `Allowlist`, `check`, `quiet_step`, the sweep `SPEC`).
- Dependents no task named, found by this pre-check:
  - `_sorted` in `src/superclaude/cli/coord_watch/changes.py:128` applies `KIND_ORDER` (the only users of `KIND_ORDER` are `changes.py` and `tests/coord_watch/test_changes.py`): now named in task 6's acceptance criteria (plan changed).
  - `Observation(` is constructed in `tests/coord_watch/test_changes.py` (2), `tests/coord_watch/test_pending.py` (1) and `src/superclaude/cli/coord_watch/observation.py`; task 4 adds a field with a default, so those construction sites need no edit. The other `Observation(` hits (`src/superclaude/cli/sweep/probes.py`, `classify.py`, `tests/sweep/*`, `tests/asks/test_asks.py`) are a different class in the sweep and are not touched.
- Not checked: whether any other module reads `Row` fields positionally (task 3 adds a defaulted field last), and the content of `tests/engine/test_runbook.py`, `tests/engine/callsites.py` and `src/superclaude/cli/coord_watch/state.py` (tasks 4, 10, 14 and 15 read them first).
- Count: 43 files and 1 folder, 21 symbols, 1 dependent added to the plan (`_sorted`), 1 construction site group checked and needing no edit, 0 failures.
