# Codegraph grounding for TASK-WF-designSpecRev1-20261217-215617

## Run state

- index_state: fresh (`codegraph_status`: 0 added, 0 modified, 0 removed; 5974 files indexed)
- checked_at: 2026-12-17T20:50:47Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
- access: mcp (`codegraph_search`, `codegraph_node`, `codegraph_callers`, `codegraph_impact` listed)
- degraded tokens: none new. This package regenerates the superseded plan `TASK-WF-designSpec-20261217-204916` inside the same `/sc:workflow` run, so the run's one readiness check (above, copied from that package's grounding note) is not repeated; no file under `src/` changed since (the working tree holds only `.dev/` artifacts).
- lookups for the revision use Read and Grep, the permanent floor, because the revision touches a script and tests that need their lines read.

## Resolved symbols

Rows of the superseded package still hold (see `.dev/tasks/archive/TASK-WF-designSpec-20261217-204916/artifacts/codegraph-grounding.md` once that package is archived). New rows for Revision 1, each confirmed by Read or Grep in this worktree:

| Symbol or file | Location | How confirmed |
|---|---|---|
| `RefusedCommand`, `Runner.check_allowed` | `scripts/worktree_cleanup.py:134`, `:427-454` | Read `:395-465` |
| `_apply_removal` (calls `remove_worktree`) | `scripts/worktree_cleanup.py:4843-4870`; callers at `:4962` (`prune`) and `:5094` (`retire`) | Read `:4838-4878`, Grep |
| `default_landed_paths` (self-location pattern) | `scripts/worktree_cleanup.py:121` | Grep |
| script runs under `uv run --no-project`, standard-library imports | `scripts/worktree_cleanup.py:32`, `:37-56` | Read |
| git literal pin | `tests/engine/test_callsite_static.py:101-111` | Read |
| `READ, GIT` alias to the asks policies | `tests/engine/test_callsite_inventory.py:38` | Read |
| git allowlist pin | `tests/engine/test_registry_modules.py:56-59` | Read |
| `ASK_READ_GIT`, `ASK_ROOT_GIT` and the `-C` comment | `src/superclaude/cli/asks/policy.py:23-30` | Read `:22-36` |
| command-list pins | `tests/asks/test_asks.py:747-748`, `:751-760` | Read |
| `superclaude asks` command table | `docs/user-guide/cli-groups.md:133-137` | Grep |
| `locked` creates the lock folder | `src/superclaude/cli/engine/state.py:45-46` | Read |
| `_STYLE_LEADS` | `tests/commands/test_sweep_command.py:40-47` | Read |

## Dependents

| Changed symbol | Dependents found | Task that owns them |
|---|---|---|
| `asks_group` command set | `tests/asks/test_asks.py:747-748` and `:751-760`; `docs/user-guide/cli-groups.md:133-137` | Tasks 17, 19, 20 and 21, each in the same task as its registration |
| `_apply_removal` | `retire` (`:5094`) and `prune --apply` (`:4962`) in `scripts/worktree_cleanup.py`; tests under `tests/worktree_cleanup/` | Task 17 |
| asks git allowlist (`ASK_GIT`) | `tests/engine/test_callsite_static.py`, `test_callsite_inventory.py`, `test_registry_modules.py`, `test_allowlist_asks.py`, `test_allowlist_isolation.py` | Task 3 |
| module `reason` slot (`ModuleOutput`) | `tests/asks/test_module_relay.py` (old reason assertions) | Task 12 |

## Pre-check

Run after the revised plan passed the gate (Wave 3), read-only, with Grep, Read and `test -e` (no new readiness check).

- Every file the revision adds to a task exists now or is created by a task: `scripts/worktree_cleanup.py`, `docs/user-guide/cli-groups.md`, `tests/engine/test_callsite_static.py`, `tests/asks/test_module_relay.py`, `src/superclaude/cli/observe/questions.py`, `src/superclaude/cli/observe/adapter.py` exist; `tests/worktree_cleanup/test_retire_copy.py` and `src/superclaude/cli/asks/decision_commands.py` are created by Task 17.
- Open (UNVERIFIED, each marked in its task): the sweep row field that joins an ask to its worktree; the cap value of the sweep transcript read; the Orca notice header text; the successful `AskUserQuestion` result shape; the asks module state folder name; the live line numbers of `WORKER-CONTRACT.md` edits; the fields `cwd` and `sessionId` of a live transcript record (Task 20).
- Count: 26 tasks, 7 phases, 6 of 6 issue acceptance criteria covered on `Covers:` lines; 17 of 17 reflect findings addressed in the plan text (8 blocking, 3 medium, 6 note).
