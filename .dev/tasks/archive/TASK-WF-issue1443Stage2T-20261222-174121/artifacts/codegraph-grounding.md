# Codegraph grounding: TASK-WF-issue1443Stage2T-20261222-174121

## Run state

- index_state: stale (graph:stale)
- checked_at: 2026-12-22T17:38Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1443
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1443
- access: mcp (codegraph_status, codegraph_node, codegraph_search, codegraph_callers, codegraph_callees, codegraph_impact, codegraph_files listed)
- reason: `codegraph_status` reported 435 files pending index sync after the branch took 375 commits from origin/integration, among them `src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/commands.py` and `tests/sweep/test_probes_allowlist.py`, and 233 references from an interrupted index run. Per the guide, a stale index is not used for grounding; Glob, Grep and Read did the lookups, and every cited range was read from the file on disk.

## Resolved symbols

Read from disk in this worktree (HEAD 8f6e5411d, after the merge of origin/integration):

- `src/superclaude/cli/sweep/probes.py`: `OUTPUT_LIMIT` (line 118), `ALLOWED_GIT` and `CONFIG_LIST`, `LS_FILES`, `CHECK_ATTR` (lines 101 to 114), `GitCallFailed` (line 158), `check_git_args` (line 337), `_git` (line 411, the output check at line 447), `read_origin_repo` (line 457), `parse_status` (line 710), `_filter_drivers`, `_origin_repo`, `_filter_blocks_status` (line 1373), `_read_worktree` (line 1402), `read_worktree` (line 1433), the `collect` call of `_read_worktree` (line 2116).
- `src/superclaude/cli/sweep/commands.py`: the history cleanup call `probes._git(output_dir, *probes.LS_FILES, timeout=10.0, binary=True)` (line 534) and its `GitCallFailed` handler (line 543).
- `src/superclaude/cli/sweep/pr_source.py`: `probes.read_origin_repo` (line 84) and its `GitCallFailed` handler (line 85).
- `src/superclaude/cli/sweep/classify.py` line 629 and `report.py` line 1122 read `WorktreeState.status_read`; `models.py` line 339 defines `WorktreeState` (fields `status_read`, `changed_paths`).
- `tests/sweep/conftest.py`: `GitFake` (line 53, replaces `probes._git`, records `precheck_calls` for config, ls-files and check-attr and `calls` for status) and the `patch_git` fixture (line 112).
- `tests/sweep/test_probes_allowlist.py`: `FakeRun` (line 183) and `fake_run` (line 242), `test_byte_limits_are_pinned` (line 1981), `test_subprocess_output_boundary_for_git` (line 2161), the filter tests from line 3160 on.
- `tests/sweep/test_git_config_hole.py`: real-git integration tests (`make_repo`, `assert_plant_works`, `sweep_read`).
- `tests/coord_watch/test_observation.py`: helpers `row`, `payload`, `source`, `settled`, `gone`, constant `GONE`.

## Dependents

Grep with word-boundary patterns, each site read:

- `_git`: `probes.py` (`read_origin_repo`, `_filter_blocks_status`, `_read_worktree`) and `commands.py` line 534. The other `_git` functions found by the search (`cli/reflect/config.py`, `cli/review/decide/eval/cases.py`, `leak.py`, `skills/sc-workflow-protocol/scripts/remediate.py`) are separate helpers and are not touched.
- `_filter_blocks_status`: one caller, `_read_worktree`. `_read_worktree`: `read_worktree` and `collect`.
- `OUTPUT_LIMIT` is also used by `_orca`, `gh_pr_list` and the inbox read; those keep the 8 MiB limit.
- Test doubles that must accept any new keyword of `_git`: `GitFake.__call__` in `tests/sweep/conftest.py`; `FakeRun` replaces `subprocess.run` and is unaffected.

## Pre-check

Grep, Glob and Read (index stale, no new readiness check). Files and symbols named by the five tasks all exist: `probes.py`, `tests/sweep/conftest.py`, `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_git_config_hole.py`, `tests/coord_watch/test_observation.py`; `test_allowed_git_is_unchanged_by_issue_706`, `test_tracked_paths_reach_check_attr_byte_for_byte`, `test_a_failed_or_unclear_inspection_is_refused_as_not_readable`, `test_subprocess_output_boundary_for_git`, `test_byte_limits_are_pinned`, `SELECTED`, `LFS_CONFIG`, `GIT_STATUS`, `BOUNDARY`, `hook`, `assert_plant_works`, `sweep_read`, `_isolated_git`, `settled`, `gone`, `source`, `payload`, `NOTE_CONTRACT_UNREADABLE`, `test_only_the_removed_worktree_exemption_marks_a_row_cleaned`. Dependents of the touched symbols that no task edits and that keep their behaviour through the default `limit`: `commands.py` line 534 (`_trim_history`), `pr_source.py` line 84 (`read_origin_repo`). Result: 0 missing files, 0 unresolved symbols, 0 unnamed dependents that change.
