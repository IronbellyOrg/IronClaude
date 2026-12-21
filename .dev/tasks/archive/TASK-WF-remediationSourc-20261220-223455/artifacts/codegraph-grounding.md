# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-20T22:35:53Z (the status call at 22:34:55Z answered "Changes since index: 0 added, 0 modified, 0 removed"; the timestamp is the next `date -u` result)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1278
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1278
- access: mcp (lookup tools listed)
- tokens: none

## Resolved symbols

- `_trim_history` - src/superclaude/cli/sweep/commands.py:476 (one exact match; `codegraph_search`)
- `_trim` - src/superclaude/cli/sweep/module.py:139
- `output_step` - src/superclaude/cli/sweep/module.py:93
- `quiet_step` - src/superclaude/cli/sweep/module.py:211
- `_git`, `check_git_args`, `ALLOWED_GIT`, `LS_FILES` - src/superclaude/cli/sweep/probes.py (Read: 99-112, 327-330, 401-444)

## Dependents

From the impact run of the same session (`.dev/troubleshoot/bug-sweep-run-deletes-git-tracked-20261220222052/impact/impact.md`): `_trim_history` has one production caller, `_trim` (module.py:139; call sites module.py:141 and :144, both read), reached from `output_step` (module.py:93) and `quiet_step` (module.py:211), and three direct test callers in tests/sweep/test_quiet_publication.py (lines 196, 211, 221). Tests that reach it only through `run` or the engine tick: the `env` and `world` fixtures of tests/sweep/test_cli_contract.py, tests/sweep/test_module_stages.py and tests/sweep/test_quiet_publication.py, which all fake `probes._git` through the `patch_git` fixture (tests/sweep/conftest.py:111-118), whose fake answers `ls-files` with empty bytes unless a test responds otherwise (conftest.py:78-108).

## Pre-check

Read-only check after the gate, no new readiness check (index_state fresh, as above):

- Files named by the tasks exist: src/superclaude/cli/sweep/commands.py, src/superclaude/cli/sweep/module.py, src/superclaude/cli/sweep/probes.py, tests/sweep/conftest.py, tests/sweep/test_quiet_publication.py, tests/sweep/test_project_scope.py, tests/sweep/test_git_config_hole.py, tests/sweep/test_cli_contract.py, tests/sweep/test_module_stages.py, tests/sweep/test_probes_allowlist.py (all read or grepped in this run). The files the tasks create (tests/sweep/test_trim_tracked.py, tests/sweep/test_trim_tracked_real_git.py) do not exist yet, by design. docs/developer-guide/sweep-engine.md exists (read by the documentation worker, line 69 holds the keep_newest sentence).
- Symbols resolve: `_trim_history` (commands.py:476), `probes._git` and `probes.LS_FILES` (probes.py:401, :112), `probes.GitCallFailed` (probes.py:156), `commands.sanitize` (imported at commands.py:37), `GitFake.respond_inspect` (conftest.py:75), `patch_git` (conftest.py:111).
- Dependents named by the tasks: `_trim` (Task 1), the three direct tests (Task 3). Dependents that no task edits and that were checked: `output_step` and `quiet_step` (module.py:93, :211), `tests/sweep/test_module_stages.py:143` (a three-argument stand-in that replaces `_trim_history`), the history tests of tests/sweep/test_cli_contract.py (lines 2137-2221; they run through the `env` fixture with the git fake, whose `ls-files` answer is empty), and tests/sweep/test_project_scope.py (no old report seeded). No dependent of `_trim_history` was found that no task names.
