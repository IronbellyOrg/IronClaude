# Codegraph grounding for TASK-WF-designSpec-20261217-204916

## Run state

- index_state: fresh (`codegraph_status`: 0 added, 0 modified, 0 removed; 5974 files indexed)
- checked_at: 2026-12-17T20:50:47Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
- access: mcp (`codegraph_search`, `codegraph_node`, `codegraph_callers`, `codegraph_impact` listed)
- degraded tokens: graph:truncated (callers of `observe` listed 20 of 27 in the design run; the single production caller was confirmed by Grep, see below)
- note: the design step (`/sc:design`) ran its own readiness check at 2026-12-17T20:41:19Z, same result; this is the workflow run's one check.

## Resolved symbols

Each row was confirmed to exist in this worktree (Read, Grep or a codegraph definition row). A graph row is a lead, not a citation.

| Symbol or file | Location | How confirmed |
|---|---|---|
| `AsksRelayModule.process` / `output` | `src/superclaude/cli/asks/module.py:93` / `:108` | Read `:56-226` |
| `relay.send` call inside `output` | `src/superclaude/cli/asks/module.py:117` | Read |
| `ASK_GIT`, `SPEC` (`timeout_s=45.0`) | `src/superclaude/cli/asks/module.py:216`, `:220-225` | Read |
| `asks_group`, `relay_command`, `retire_net_command`, `net_status_command` | `src/superclaude/cli/asks/commands.py:72`, `:95`, `:139`, `:152` | codegraph definition rows |
| `read_store`, `observe`, `payload_hash`, `store_path` | `src/superclaude/cli/asks/store.py:48`, `:104`, `:63`, `:39` | Read `:1-70`, definition row for `observe` |
| `format_body`, `send`, `_scan`, `check` | `src/superclaude/cli/asks/relay.py:330`, `:424`, `:379`, `:403` | Read `:326-343`, definition rows |
| `_INJECTED_PREFIXES`, `_NUDGES`, `_is_human_reply`, `detect_asks`, `is_copy` | `src/superclaude/cli/sweep/asks.py:35`, `:44`, `:76`, `:338`, `:352` | Read `:28-47` |
| `locked`, `write_atomic`, `private_umask`, `root_key`, `state_base`, `engine_dir` | `src/superclaude/cli/engine/state.py:33`, `:65`, `:109`, `:124`, `:129`, `:139` | definition rows |
| `Policy` objects `ASK_READ_ORCA`, `ASK_READ_GIT`, `ASK_ROOT_GIT`, `ASK_CONTROL`, `ASK_SEND`, `checked_runner` | `src/superclaude/cli/asks/policy.py:22`, `:23`, `:27`, `:36`, `:51`, `:75` | Grep |
| `BOOTSTRAP_LINES`, `new_decision` emission | `src/superclaude/cli/coord_watch/changes.py:41`, `:259`, `:299`; `Row.decision` at `observation.py:81`; kind lists at `changes.py:45` and `pending.py:50`, `:260`, `:268` | Grep |
| style block of the sweep exception | `src/superclaude/output-styles/pragmatic.md:41-45` | Read |
| style pins | `tests/commands/test_sweep_command.py:38` (`_QUALIFIER`), `:73` (four-sub-bullet helper), `:562` (line-41 sentence), `:579-610` (qualifier uses), `:623` (count of 6) | Grep |
| `scripts/worktree_cleanup.py`, `docs/developer-guide/sweep-engine.md`, `docs/reference/` | exist | `test -e` |

## Dependents

| Changed symbol | Dependents found | Task that owns them |
|---|---|---|
| `store.observe` | one production caller: `relay._scan` at `src/superclaude/cli/asks/relay.py:391` (Grep over `src/superclaude/cli/asks`); many tests in `tests/asks/test_asks.py` | the asks.json quarantine task |
| `relay.format_body` | `relay.py:478` (inside `send`); tests `tests/engine/test_allowlist_asks.py:205` and `tests/engine/test_callsite_inventory.py:236` call it with one argument, so a new parameter must be optional | the relay-body code line task |
| `relay.send` | `asks/module.py:108` (`output`), `asks/commands.py:95` (`relay_command`), and 12 test callers in `tests/asks/test_asks.py` and `tests/paid/test_terminal_asks_real.py` | the module hook task |
| `_INJECTED_PREFIXES` | `sweep/asks.py:83` only; `_NUDGES`: `sweep/asks.py:85` only (Grep over `src` and `tests`: no other use) | the shared marker-list task |
| `detect_asks` (unchanged) | reaches 36 symbols (`codegraph_impact`, depth 2), mostly tests: `tests/sweep/test_asks.py`, `tests/skills/test_turn_end_marker.py`, `tests/sweep/test_*`, `tests/engine/test_*` | regression only |
| `asks_group` | imported by `asks/__init__.py` and `cli/main.py`; `tests/asks/test_asks.py:747` `test_the_asks_group_has_the_relay_retire_and_status_commands_only` pins the command list and must change when commands are added | the command registration task |
| `AsksRelayModule.output` | `tests/asks/test_module_relay.py`, `tests/engine/test_allowlist_asks.py`, `tests/engine/test_allowlist_isolation.py`, `tests/engine/test_callsite_inventory.py`, `tests/engine/test_registry_modules.py` (codegraph "used by" list for `module.py`) | the module hook task |
| `new_decision` emission | `coord_watch/changes.py:186-191`, `:258-259`, `:298-299`; `pending.py:50`, `:248-268`; tests `tests/coord_watch/test_changes.py`, `tests/coord_watch/test_pending.py` | the watcher mute task |
| style sentence at `pragmatic.md:41` and six qualifiers | `tests/commands/test_sweep_command.py` (see pins above) | the output-style task |

## Pre-check

Run after the plan passed the gate (Wave 3), read-only, with Grep, Glob, `test -e` and the codegraph rows above (no new readiness check).

- Files the tasks name that exist now: every `src/`, `tests/`, `docs/` and `scripts/` path of tasks 3, 5, 12 to 14, 16, 19, 22 to 26 (checked: `asks/{module,commands,relay,store,net,policy}.py`, `sweep/asks.py`, `coord_watch/{changes,pending,observation}.py`, `engine/{state,registry}.py`, `observe/{parse,commands,collector}.py`, `scripts/worktree_cleanup.py`, `output-styles/pragmatic.md`, `core/WORKER-CONTRACT.md`, `docs/developer-guide/sweep-engine.md`, `docs/reference/`, `commands/worktrees.md`, and the tests `tests/asks/test_asks.py`, `test_module_relay.py`, `tests/engine/test_{allowlist_asks,allowlist_isolation,callsite_inventory,cli,registry_modules}.py`, `tests/commands/test_sweep_command.py`, `tests/coord_watch/test_{changes,pending}.py`, `tests/sweep/test_asks.py`, `tests/skills/test_turn_end_marker.py`, `tests/observe/`).
- New files the tasks create (absent now, as intended): `decision_{record,store,fold,match,ingest,view,commands}.py`, `observe/decision_adapter.py`, `docs/reference/decision-ledger.md`, `tests/asks/test_decision_{store,append,limits,matching,authority,rollup,cursor,view,consumers}.py`, `tests/asks/test_spec_examples.py`, `tests/observe/test_decision_adapter.py`.
- Symbols resolve: `own_project_asks` `relay.py:166`, `own_project_keys` `relay.py:138`, `origin_repo_name` `relay.py:209`, `format_body` `relay.py:330`, `observe` caller `relay.py:391`, `_INJECTED_PREFIXES` `sweep/asks.py:35`, `_NUDGES` `sweep/asks.py:44`, `locked` `engine/state.py:33`.
- Dependents that no task named before this pre-check, now named: the tests of `scripts/worktree_cleanup.py` (`tests/worktree_cleanup/test_runner.py`, `test_automation_definition.py`, `tests/commands/test_worktrees_command.py`, `tests/core/test_how_we_work_worktree_policy.py`), added to the retire task; `tests/asks/test_asks.py:747` (command-list pin) is named in the command registration task.
- Open (UNVERIFIED, each marked in its task): the sweep row field that joins an ask to its worktree; the cap value of the sweep transcript read; the Orca notice header text; the successful `AskUserQuestion` result shape; the asks module state folder name; the live line numbers of `WORKER-CONTRACT.md` edits.
- Count: 26 tasks, 7 phases, 6 of 6 issue acceptance criteria covered on `Covers:` lines.
