# Codegraph grounding: TASK-WF-designSpec-20261222-055936

## Run state

- index_state: fresh
- checked_at: 2026-12-22T06:01:07Z (one `codegraph_status` call at the start of Wave 1, then `date -u`)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1169
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1169
- access: mcp (lookup tools listed); `SUPERCLAUDE_CODEGRAPH_PRIMITIVES` not set (printenv exit 1)
- changes since index: 0 added, 0 modified, 0 removed
- tokens: none. Note: the hook `src/superclaude/hooks/scripts/launch-level-pre-push.sh` is a bash file and is not covered by the index (indexed languages: python, yaml, javascript, typescript, liquid, xml); facts about it come from direct Reads (`graph:empty` for every hook symbol).

## Resolved symbols

| Symbol or file | Location | Resolved by |
|---|---|---|
| `L2_VERSION_LINE` | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022` and `tests/cli/test_install_hooks.py:1209` | `codegraph_search` |
| `install_l2` | `orca_worktree.py:1569` (function); `tests/hooks/test_launch_level_pre_push.py:157` (method `Repo.install_l2`) | `codegraph_search` |
| `_l2_packaged` | `orca_worktree.py:1377` | `codegraph_callers` |
| `_l2_selftest` | `orca_worktree.py:1460` | `codegraph_callers` |
| `_l2_entry_verdict` | `orca_worktree.py:1431` | `codegraph_callers` |
| `l2_status` | `orca_worktree.py:1230` | `codegraph_callers` |
| `check_enforcement` | `orca_worktree.py:1975` | `codegraph_callers` |
| `Hook` (class), `Hook.run`, `OTHER`, `A`, `Z` | `tests/hooks/test_launch_level_pre_push_records.py:53, 86, 28, 21, 22` | `codegraph_node` symbols only |
| `test_t24_no_bypass_hint_in_any_refusal` | `tests/hooks/test_launch_level_pre_push.py:1117` | `codegraph_search` |
| `Repo` (class) | `tests/hooks/test_launch_level_pre_push.py:93` | direct Read in the design stage |
| hook functions `l2_actor`, `l2_level`, `l2_split`, `l2_check`, `l2_record`, `l2_read` | `src/superclaude/hooks/scripts/launch-level-pre-push.sh:59, 117, 150, 164, 191, 218` | direct Read (not indexed) |

## Dependents

Rows from the graph are `resolution: def-line` (the caller's definition line); the call sites below were read in the source files during the design stage.

- `L2_VERSION_LINE` (`orca_worktree.py:1022`): impact depth 2 gives 4 symbols, all in that file: `_l2_packaged:1377`, `install_l2:1569`, `l2_status:1230`. `_l2_packaged` is called by `install_l2` and `l2_status`. A second, separate definition sits in `tests/cli/test_install_hooks.py:1209`, together with `L2_HOOK_SHA256` (line 1210).
- `_l2_entry_verdict` has one caller, `l2_status`. `_l2_selftest` has one caller, `install_l2`. `install_l2` has one caller, `check_enforcement:1975`.
- Hook bytes: `_l2_entry_verdict` compares installed bytes with the packaged bytes, so any change to the hook marks every installed version 4 hook `stale` (needs the person's `rm` and a new claim).
- Tests that read the hook or the pins: `tests/hooks/test_launch_level_pre_push.py` (pins read from `test_install_hooks.py` at lines 1109-1114; `Repo` fixture line 93), `tests/hooks/test_launch_level_pre_push_records.py` (class `Hook`, governed synthetic-oid cases at lines 149-161 and 208-248), `tests/identity/test_staging_parity.py:415-429`, `tests/skills/test_issue_l2_install.py:184,196,417`, `tests/hooks/test_launch_level_guard_l2_tokens.py:98-151`.
- The plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` is a byte copy of the source hook and is checked by `tests/cli/test_install_hooks.py:1220-1233`.
- Empty graph answers are not read as "no dependents" (guide rule 3): the hook is outside the index.

## Pre-check

Run after the gate passed (18 tasks in 7 phases; read-only; no new readiness check).

- Files named by tasks that exist: `tests/skills/test_worker_contract.py`, `docs/designs/sc-issue-launch-level-hook.md`, `CHANGELOG.md`, `Makefile` (targets `sync-dev` line 110, `verify-sync` line 176, `lint` line 48), `tests/hooks/test_launch_level_guard_l2_tokens.py`, `tests/identity/test_staging_parity.py`, `tests/skills/test_issue_l2_install.py`, `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`, plus the files listed under Resolved symbols.
- File that does not exist yet and is created by a task: `tests/hooks/test_launch_level_pre_push_probes.py` (Task 2).
- Test names cited by tasks that resolve: `test_t11_sha256_repository` (`tests/hooks/test_launch_level_pre_push.py:594`), `test_t24_no_bypass_hint_in_any_refusal` (line 1117), `test_l2_full_submit_pushes_its_recorded_branch` (line 1228), `test_td5_hook_writes_no_file` (`tests/hooks/test_launch_level_pre_push_records.py:230`).
- Dependents of touched symbols that no task names: none found. `l2_status` and `check_enforcement` are named in Task 14; the guard files are named only as unchanged in the Constraints.
- Fallbacks: none used; the hook is outside the graph (`graph:empty` for its symbols), so its line numbers come from direct Reads.

## Revision note

Regenerated from the package TASK-WF-designSpec-20261222-055936 after its first review (five blocking findings); the grounding above was taken for that package and is unchanged by the regeneration. The review report is at .dev/reflect/pre-designSpec-20261222061500/REPORT.md.
