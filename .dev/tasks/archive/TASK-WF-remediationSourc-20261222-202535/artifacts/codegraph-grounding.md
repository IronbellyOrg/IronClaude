# Codegraph grounding

## Run state

- index_state: fresh (MCP `codegraph_status`: 0 added, 0 modified, 0 removed; 5818 files, 239378 edges)
- checked_at: 2026-12-22T20:25:35Z (taken from the `date -u` run issued in the same step as the status call)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1636
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1636
- access: mcp
- tokens: graph:empty for `src/superclaude/hooks/scripts/launch-level-guard.sh` and its plugin mirror (shell is not in the indexed language list); those files were grounded with Grep and Read

## Resolved symbols

- `src/superclaude/hooks/scripts/launch-level-guard.sh:623-627` (Read live): the closed read-only Orca pair list and its glob-rule body; line 625 is the edit point.
- `plugins/superclaude/hooks/scripts/launch-level-guard.sh`: byte-identical to the source hook (`cmp` printed no difference during the diagnosis run).
- `tests/hooks/test_launch_level_guard.py`: `ESCAPE_BASH` (line 3292), `NONE_BASH` (line 3321), `_oracle_params` (line 3353), `test_tamper_escape_bash_oracle` (line 3378), `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` (line 4929).
- `tests/hooks/test_launch_level_guard_worker.py`: `_bind_worker` (line 42), the refused-list test (parametrize at line 283) and the allowed-list test (parametrize at line 309).
- `tests/hooks/test_launch_level_guard_l2_tokens.py`: `test_guard_and_plugin_mirror_are_byte_identical` (line 149).

## Dependents

- `_oracle_params` (codegraph_callers: 1 row, file-level, `resolution: def-line`): Grep confirms the uses at `tests/hooks/test_launch_level_guard.py` lines 3373-3375 (the three bash lists), 3426-3427 and 3498; all are in the same file, so appending rows to `NONE_BASH` and `ESCAPE_BASH` reaches only `test_tamper_escape_bash_oracle`.
- The guard script: registered in `src/superclaude/hooks/hooks.json` (PreToolUse matcher and UserPromptSubmit), mirrored in `plugins/superclaude/hooks/hooks.json`, listed in `src/superclaude/cli/install_hooks.py:85`; its first-10-lines stamp is read by `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`. None of these changes, because the stamp stays at 6.

## Pre-check

(Filled after the plan was written; see the next section.)

Result: all files named by the five tasks exist; every named symbol and line resolved against the live files (task 3 appends after `"ls ~/.claude/skills"`, task 4 after `"/usr/local/bin/ccsession -h"`, task 5 extends the two existing parametrize lists at lines 283-301 and 309-318); every listed dependent is real. Dependents of the touched symbols that no task names: none beyond the stamp readers above, which the plan deliberately leaves alone. Count line: 5 tasks checked, 0 unresolved names, 0 unnamed dependents.
