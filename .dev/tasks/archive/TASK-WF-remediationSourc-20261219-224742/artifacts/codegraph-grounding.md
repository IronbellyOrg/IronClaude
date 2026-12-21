# Codegraph grounding

## Run state

index_state: fresh
checked_at: 2026-12-19T22:48:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1552
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1552
access: mcp (codegraph_status listed; files indexed 5381; changes since index 0)
tokens: none

## Resolved symbols

The source names files and data, not new symbols; resolved by direct Read and by the troubleshoot run (callers query done earlier this session, index fresh):
- `.claude/settings.json` lines 10 and 15-25 (JSON data, not indexed as symbols)
- `src/superclaude/hooks/hooks.json` PreToolUse entries lines 84-145 (ask-format-check 115-124, launch-level-guard from 125)
- `src/superclaude/cli/install_hooks.py`: `_FRESHNESS_SCRIPTS` (list, entries at lines 65 and 78), `install_hooks` (line 167), `_merge_settings` (line 312), `_owns_command` (137), `_copy_scripts` (265)
- `tests/cli/test_install_hooks.py`: `test_real_hooks_json_registers_ccsession` (693), `test_install_hooks_installs_and_registers_block_bare_python` (811), helper `_assert_block_bare_python_installed` (799)

## Dependents

Callers of `install_hooks` (codegraph, 20 of 30 shown, rows are leads): `src/superclaude/cli/main.py:46` (install) and `:356` (update), `src/superclaude/cli/eval/hook_adapter.py:183` (`deploy_hooks_to`), `tests/unit/test_cli_install.py:962`, many tests in `tests/cli/test_install_hooks.py`. Real-hooks.json readers that pin PreToolUse order or content: `tests/hooks/test_launch_level_guard_registration.py:112-118`, `tests/cli/test_install_hooks.py:957` and `:1335`, `tests/hooks/test_freshness_subagent_start_policy.py:106-116` (filters matcher Bash), `tests/hooks/test_ask_format_check_registration.py:38-41` (by command), `tests/cli/eval/test_hook_adapter.py:106-164`.

## Pre-check

Checked 2026-12-19T22:49Z after the Wave 3 gate (grep and Read; no second readiness check). Files named by the tasks exist: `.claude/settings.json`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`, `tests/hooks/test_worker_stop_guard_registration.py`, `src/superclaude/hooks/scripts/sc-recommend-phase0.sh`, `src/superclaude/hooks/scripts/reject-workspace-writes.sh`. Test anchors resolve in `tests/cli/test_install_hooks.py`: `test_real_hooks_json_registers_ccsession` at line 693, `test_real_hooks_json_registers_block_bare_python` at 771, `_assert_block_bare_python_installed` at 799, `test_install_hooks_installs_and_registers_block_bare_python` at 811. Task 5 and Task 4 land after line 811 and near line 729. Dependents of the touched registration not named by any task (read-only, no change needed): `tests/skills/test_issue_orca_worktree.py:1461` and `:2458` write the real hooks.json as fake user settings and match the guard by command and matcher only; `tests/cli/eval/test_hook_adapter.py:106-164` copies the real hooks.json into per-eval homes (the recommend hook now runs there, fail-open). Plan has 3 phases for standard depth (cap 8), 5 tasks.
