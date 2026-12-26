# Codegraph grounding: TASK-WF-plan08JobIdentit-20261225-235526

## Run state

- checked_at: 2026-12-25T23:53Z (one check, `codegraph_status`, access mcp)
- worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1775
- index_state: stale. The status answer listed eight files as "pending sync, indexing in progress" right after the coordinator fast-forwarded the checkout to ccba5a81e.
- Token: `graph:stale`. Every lookup of this run used Grep, Glob and Read.
- The index holds Python, YAML and a few other languages; the script this plan changes is bash with an embedded Python text, so its symbols are not in the graph in any state.

## Resolved symbols

- `src/superclaude/hooks/scripts/launch-job-identity.sh` (590 lines, read in full). Lines 20-24: hook mode with no launch store exits 0. Lines 25-54: the branch for a missing `uv`; in hook mode it reads standard input with `jq` (lines 31-36) and exits 0 or 2. Lines 55-589: the Python text in a quoted here-document that starts with `<<'PY'`. Line 590: `exec uv run --no-project python -I -c "$launch_identity_code" "$0" "$@"`.
- Python `hook()` at lines 438-513. Lines 441-461 are the early returns: more than 1 MiB read, not JSON, not an object, a named tool other than `Bash`, an invalid session id, a `HOME` that is not absolute, and no entry at `sessions/<id>` (`os.path.lexists`, line 460).
- `plugins/superclaude/hooks/scripts/launch-job-identity.sh`: byte-identical to the source today (`cmp` exit 0).
- `src/superclaude/hooks/hooks.json:156-162`: the registration, matcher `Bash`, timeout 5 seconds, no arguments (hook mode).
- `tests/hooks/test_launch_job_identity.py` (read: lines 1-120, 660-830, 960-1243): `Harness` (31-108), `hook_event` (663), `adapt` (676), `rewritten` (687), `jq_only_path` (1162).

## Dependents

Found with Grep for `launch-job-identity` and `launch_job_identity` under `src/`, `plugins/` and `tests/`.

- Runs the source script: `tests/hooks/test_launch_job_identity.py`, `tests/hooks/test_launch_level_guard_with_identity.py:31`, `tests/hooks/test_launch_level_pre_push.py:31`, `tests/hooks/test_launch_level_pre_push_records.py:20`, `tests/skills/test_issue_l2_install.py:25`, `tests/hooks/test_launch_level_guard.py:1048` (speed row `test_speed_identity_hook_with_pending_only_store`, lines 1412-1441, which runs hook mode with a program search path that holds only `awk` and `uv`, so no `jq` and no `cat`).
- Reads the script text: `tests/hooks/test_launch_job_identity.py:1026` and `:1124` cut the Python text at the first `<<'PY'` line and the last `PY` line; `tests/skills/test_decide_pipeline_suite.py:605-606` looks for `read((1 << 20) + 1)` and `len(raw) > 1 << 20`.
- Compares source and plugin copy: `tests/cli/test_install_hooks.py:1030-1039` (`test_launch_identity_script_is_packaged_listed_executable_and_mirrored`); line 1113 compares an installed copy in a temporary home with the source.
- Names the installed path only (no change needed): `src/superclaude/hooks/hooks.json:160`, `plugins/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py:88`, `src/superclaude/hooks/scripts/launch-level-pre-push.sh:80` (calls the installed script with `identify`, a direct mode), `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1021`, `tests/hooks/fixtures/launch_level/ob_ctx_check.py:67`, `tests/hooks/test_ob_ctx_check.py`, `tests/hooks/test_launch_level_guard_registration.py:110`, `tests/hooks/test_block_detached_background.py:265`, `tests/hooks/test_freshness_subagent_start_policy.py:117`.

## Pre-check

Done 2026-12-26 with Grep and Read (no new readiness check; `graph:stale`).

- Files named by tasks exist: `src/superclaude/hooks/scripts/launch-job-identity.sh`, its plugin copy, `tests/hooks/test_launch_job_identity.py`, `src/superclaude/hooks/hooks.json` (line 160 is the hook command, line 161 the timeout 5), and every test file of the Task 4 acceptance set (Grep for `launch-job-identity` under `tests/` lists each of them).
- Symbols resolve: `Harness`, `hook_event`, `adapt`, `jq_only_path` in the test file; the line ranges 20-24, 25-54, 31-36, 441-461 and 590 of the script.
- Dependents no task names by file, covered only by the full run before the commit: `tests/hooks/test_launch_level_observations.py`, `tests/hooks/test_block_detached_background.py`, `tests/hooks/test_freshness_subagent_start_policy.py`, `tests/skills/test_issue_orca_worktree.py` (each names the installed path once and does not run the changed front), and the rest of `tests/hooks/test_launch_level_guard.py` beyond the one speed test.
- Count: 4 tasks checked, 0 missing files, 0 unresolved symbols, 4 dependent test files left to the full run.
