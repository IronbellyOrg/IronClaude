# Codegraph grounding (revision 5, issue 1399)

## Run state

- index_state: fresh (codegraph_status: 5894 files, changes since index 0 added, 0 modified, 0 removed)
- access: mcp
- checked_at: 2026-12-16T01:08Z
- worktree_root: the issue-1399 worktree of IronClaude
- projectPath: the same worktree (absolute path passed on each call)
- tokens: none

## Resolved symbols

- `src/superclaude/cli/asks/module.py`: `AsksRelayModule` (gather, ingest, process, output), `Prepared`, `AsksModule`, `run_check`, `MODULE`, `ASK_ORCA`, `ASK_GIT`, `SPEC`; used by `asks/commands.py` and the engine tests `test_allowlist_isolation.py`, `test_allowlist_asks.py`, `test_callsite_inventory.py`, `test_registry_modules.py`.
- `find_coordinator_run` (`src/superclaude/cli/coord_watch/target.py`) is called by `coord_watch/module.py` `process` and by `asks/module.py` `process`; tests: `tests/coord_watch/test_target.py`, `tests/engine/test_callsite_inventory.py`.
- `retire_net` (`src/superclaude/cli/asks/net.py`) is called by `retire_net_command` in `asks/commands.py`; tests in `tests/asks/test_asks.py` and `tests/engine/test_callsite_inventory.py`.
- A text search for the old wording (`install-net`, `install_net`, `migrate_net`, `create_args`, `reuse-session`, `session_model`, `MODEL_NOTE`, `ask-net`) finds files in `src/superclaude/cli/asks/`, `src/superclaude/core/WORKER-CONTRACT.md` and tests: `tests/asks/`, `tests/engine/`, `tests/lifecycle/jobs.py`, `tests/paid/`, `tests/skills/test_worker_contract.py`, `tests/cli/test_coordinator_standing_*.py`. `tests/issue_pipeline/test_handoff_cli.py` matches only its own `_create_args` helper and is unrelated.

## Dependents

- `ASK_CONTROL` (`asks/policy.py`): `asks/commands.py` `control_runner`; `tests/engine/test_allowlist_asks.py`, `test_allowlist_isolation.py`, `test_callsite_inventory.py`, `test_zero_invocation.py`.
- `ASK_SEND` and the `--from ask-relay` literal: `asks/relay.py` `orca_send`; `tests/lifecycle/fake_orca.py`; `tests/engine/test_allowlist_asks.py`, `test_zero_invocation.py`.
- `relay.send` (new keywords `run_id`, `ready`): `asks/commands.py` `relay_command`, `asks/module.py` `AsksRelayModule.output`; `tests/asks/test_asks.py`.
- `SPEC` of the asks module: `engine/registry.py` `MODULES`; `tests/engine/test_registry_modules.py`, `test_cli.py`.

## Pre-check

(filled by the Wave 4 pre-check)
