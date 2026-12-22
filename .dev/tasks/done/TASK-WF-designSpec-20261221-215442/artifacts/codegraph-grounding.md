# Codegraph grounding: TASK-WF-designSpec-20261221-215442

Carried forward from `.dev/tasks/archive/TASK-WF-designSpec-20261221-210348/artifacts/codegraph-grounding.md` (the regenerated package it grew with). The two surgical passes and the Medium pass since then edited only plan text and the symbols below were not re-resolved; the one readiness check of the run is the first one recorded here, and no second check was made.

## Run state

- index_state: fresh (`codegraph_status`: 0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-21T20:02:58Z (the one readiness check of this run; no file under `src/` or `tests/` changed since: only `.dev/` files and one `docs/memory/` file were added)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2
- access: mcp (lookup tools listed)
- tokens: none

## Resolved symbols

Each row was located with codegraph or text search and its range was Read in this session before a task names it.

| Symbol | Location | Read |
|---|---|---|
| `_unread_rows` | `src/superclaude/cli/coord_watch/observation.py:203-262` | yes |
| `observe`, `_parse_row` | `src/superclaude/cli/coord_watch/observation.py:265`, `:146` (class required, `:154-170`) | `_parse_row` yes; `observe` start only (Task 3 reads it) |
| `Row`, `FINGERPRINT_FIELDS`, `CLEANUP_FIELDS`, `CUT_SHOW_REASONS` | `src/superclaude/cli/coord_watch/observation.py:62-112` | yes |
| `detect`, `_seed`, `HYSTERESIS_S`, `KIND_ORDER`, `DetectorState`, `_sorted` | `src/superclaude/cli/coord_watch/changes.py:42-62, :128, :173, :225` | yes |
| `build_event`, `_wire`, `_lines`, `tick`, `deliver`, `_accept`, `NOT_SEEDED` | `src/superclaude/cli/coord_watch/pending.py:39, :81, :108, :163, :202, :329, :436` | yes except `_lines` body |
| `_TYPES`, `_from_json`, `with_detector` | `src/superclaude/cli/coord_watch/state.py:60-174` | yes (Task 4 and Task 6 read `_slot_ok`) |
| `_worker_env` | `src/superclaude/cli/engine/worker.py:384-428` | yes |
| `ORCA_IDENTITY`, `_launch_env`, `_isolated_orca` | `src/superclaude/cli/engine/workspace.py:57, :117-143, :267-270` | yes |
| `discover` | `src/superclaude/cli/engine/discover.py:118-123, :189-212` | yes |
| `_status`, `_health`, `status_command` | `src/superclaude/cli/engine/cli.py:134-199` | yes |
| `Allowlist`, `ModuleSpec` | `src/superclaude/cli/engine/contract.py:29-51` | yes |
| `Policy`, `check`, `ArgvRejected`, `FORBIDDEN_TOKENS` | `src/superclaude/cli/engine/allowlist.py:20-61` | yes |
| `ALLOWED_GIT`, `_origin_repo`, `_filter_blocks_status` | `src/superclaude/cli/sweep/probes.py:99-111, :1225-1255` | yes |
| `quiet_step`, `QUIET_MAX_AGE_S`, sweep `SPEC` | `src/superclaude/cli/sweep/module.py:153, :212, :388` | names and ranges |
| `CLASSES` | `src/superclaude/cli/sweep/models.py:117-126` | yes |
| `_WC16_SENTENCES`, `_check_wc16_parity` | `tests/skills/test_worker_contract.py:2220-2240` | yes |

## Dependents

Codegraph rows are leads: call sites were not individually confirmed, so these are named as dependents, not as "calls X".

| Symbol | Dependents found | Tests that exercise it (existing files) |
|---|---|---|
| `_unread_rows` | `observe` (`observation.py:265`) only | `tests/coord_watch/test_observation.py`, `tests/coord_watch/test_module.py` |
| `_parse_row` (coord_watch) | `observe` (`observation.py:265`) only; a different `_parse_row` exists in `src/superclaude/cli/observe/parse.py:325` and is not touched | `tests/coord_watch/test_observation.py` |
| `detect` | `tick` (`pending.py:436`); the rest are tests in `tests/coord_watch/test_changes.py` | `tests/coord_watch/test_changes.py` |
| `build_event` | `deliver` (`pending.py:329`), `_without_muted` (`pending.py:295`), the test helper `_plant` (`tests/coord_watch/test_pending.py:1182`) | `tests/coord_watch/test_pending.py` |
| `_accept` | `deliver` (`pending.py:329`) and one test (`tests/coord_watch/test_pending.py:1131`) | `tests/coord_watch/test_pending.py` |
| `_worker_env` | `run_tick` (`engine/worker.py:529`), `_launch_env` (`engine/workspace.py:123`); the other callers shown are tests | `tests/engine/test_worker.py`, `tests/engine/test_workspace.py:407` |
| `_isolated_orca` | `run_workspace` (`engine/workspace.py:242`) and three tests (`tests/engine/test_workspace.py:297, :332, :356`) | `tests/engine/test_workspace.py` |
| `_origin_repo` | `_filter_blocks_status` (`sweep/probes.py:1242`) only | `tests/sweep/` |
| `_status` | `status_command` (`engine/cli.py:181`) | `tests/engine/test_cli.py` (the module-row pin at line 471) |

An empty or short list is not proof of no other caller. Tasks that change these symbols name the dependents above in their acceptance criteria and run the listed test files.

## Pre-check

Run on 2026-12-21 after the plan passed the gate; read-only; the plan was edited once by it (Task 9 now names the existing planted-orca tests).

- Files: 51 repo paths named by the plan; 48 exist, 3 are new by design (`src/superclaude/cli/sweep/pr_source.py`, `src/superclaude/cli/sweep/inbox_source.py` on the built branch of Task 12, `tests/sweep/test_pr_source.py`).
- Symbols: every definition named by the plan resolves by text search (33 names, among them `_isolated_orca`, `_origin_repo`, `_slot_ok`, `_parse_row`, `_accept`, `_sorted`, `_from_json`, `discover`, `ALLOWED_GIT`; `PR_LIST_LIMIT` is new and defined by Task 10).
- Dependents no task named, found by this pre-check: none beyond those listed above; `_origin_repo` has a single caller, so Task 11's helper in `probes.py` adds a second caller and `_filter_blocks_status` keeps working unchanged.
- Added by the review passes (read in the code by the reviewers, not by the pre-check): `OBLIGATION_KINDS` (`pending.py:48-55`) and the `row_gone` removal in `_combined_snapshot` (`pending.py:289-291`); Task 5 now names both.
- Not checked: the contents of `tests/engine/callsites.py`, `tests/engine/test_runbook.py` and the `check --peek` scope (Tasks 10, 12, 14 and 15 read them first).
- Count: 51 files, 33 symbols, 1 plan edit, 0 failures.
