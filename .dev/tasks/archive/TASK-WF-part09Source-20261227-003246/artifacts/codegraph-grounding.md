# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed)
- checked_at: 2026-12-27T00:33Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1775
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1775
- access: mcp
- graph tokens: none

## Resolved symbols

- `tests/hooks/test_launch_level_pre_push.py`: `HOOK` (line 30), `q` (line 78), fixture `make` (line 415), fixture `repo` (line 430), `HOOK_HAS_SEAM` (lines 1361 to 1363), `needs_seam` (lines 1364 to 1367), `install_fake_git` (line 1456, assert at line 1463), `fake_git` (line 1671), `git_stub` (line 2547), `test_install_fake_git_replaces_only_the_seam_line` (line 1534), `test_allowed_ordinary_actor_no_git` (line 1806), `test_order_protected_beats_ignored` (line 1971), `test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual` (line 3472). Read with Read and Grep.
- `@needs_seam` lines: 31 (Grep), at lines 1476, 2626, 2635, 2644, 2653, 2670, 2681, 2701, 2719, 2737, 2753, 2770, 2791, 2806, 2947, 2958, 3467, 3488, 3514, 3543, 3641, 3652, 3664, 3688, 3703, 3715, 3724, 3742, 3757, 3781, 3798.
- `src/superclaude/hooks/scripts/block-bare-python.sh`: `AWK` markers at lines 76 and 329. `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`: lines 76 and 342. Shell text, not in the graph; read with Grep and a plain diff (eight differing places).
- `src/superclaude/hooks/scripts/launch-level-pre-push.sh` line 29: `L2_GIT=/usr/bin/git`.
- `tests/hooks/test_shell_scanner_copies.py`: does not exist (Glob).

## Dependents

- Callers of `install_fake_git` (codegraph_callers, 4 found, each call site in the same file): `fake_git` (1671), `git_stub` (2547), `test_install_fake_git_replaces_only_the_seam_line` (1534), `test_pathcheck_git_missing` (2627).
- `tests/hooks/test_launch_level_guard_l2_tokens.py` line 13 imports the module as `l2`. Grep of that file for `needs_seam` and `HOOK_HAS_SEAM`: no use, so removing both names breaks nothing there.
- No other file under `tests/`, `scripts/`, `.github/` or `src/` names `needs_seam` or `HOOK_HAS_SEAM` (Grep).
- `tests/ci_support/timings.json` and `tests/ci_support/trials/S-08.txt` name the test file by path; a new test and a new test file need no entry there (the only reader that reports a missing entry is a notice in `scripts/ci_selection.py` line 1329 for slow files).

## Pre-check

- Task 1: both scripts exist and hold their markers at the lines above; the new test file does not exist yet. OK.
- Task 2: every symbol and line it names resolves in `tests/hooks/test_launch_level_pre_push.py` (see Resolved symbols); the importing file `tests/hooks/test_launch_level_guard_l2_tokens.py` is named in the task and in its test command. OK.
- Task 3: `Makefile` targets `sync-dev`, `verify-sync` and `lint` exist (named in the project CLAUDE.md). OK.
- Dependents of the touched symbols that no task names: 0.
- Simple plan (REM complexity): no.
