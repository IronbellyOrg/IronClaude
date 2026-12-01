# Codegraph grounding for TASK-WF-planWorkPackageW-20261201-045225

## Run state

- index_state: fresh (codegraph_status: "Changes since index: 0 added, 0 modified, 0 removed", 4482 files)
- checked_at: 2026-12-01T04:53:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-950
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-950
- access: mcp (lookup tools listed)
- tokens: none (no init or index running)
- Note: shell, JSON and Markdown files are not indexed; facts about them come from Read. Codegraph covers the Python installer and tests only.

## Resolved symbols

| Name | Where | How resolved |
|---|---|---|
| `_FRESHNESS_SCRIPTS` (list, ends at line 99; last entry `run-ledger-record.sh` at line 98) | `src/superclaude/cli/install_hooks.py:42-99` | `codegraph_impact`, Read |
| `_copy_scripts` (iterates the list at line 269; copies and `chmod 0o755`) | `src/superclaude/cli/install_hooks.py:256-295` | `codegraph_impact`, Read |
| `_merge_settings` (loops every event key of the source `hooks.json`, line 386; owned registration skipped without `--force`, lines 422-424) | `src/superclaude/cli/install_hooks.py:303` | `codegraph_search`, Read |
| `install_hooks` (public installer) | `src/superclaude/cli/install_hooks.py:158` | `codegraph_search`, `codegraph_callers` |
| `deploy_hooks_to` (per-eval HOME deploy; calls `install_hooks`, then copies `hooks.json` verbatim) | `src/superclaude/cli/eval/hook_adapter.py:183` | `codegraph_callers`, Read |
| Hook registrations (no `Stop` event today; last event `SubagentStop` at lines 179-190) | `src/superclaude/hooks/hooks.json` | Read (JSON, not indexed) |
| Launch guard (layout and fail-open style to copy: settings block lines 12-16, `set -u -o pipefail`, `set -f`, `umask 077`; exit 0 allows) | `src/superclaude/hooks/scripts/launch-level-guard.sh:1-30` | Read (shell, not indexed) |
| `test_launch_identity_real_install_preserves_policies_and_is_idempotent` (asserts `settings["hooks"]["Stop"] == [user_stop]` at line 999; breaks once `Stop` is registered) | `tests/cli/test_install_hooks.py:961-1029` | `codegraph_search`, Read |
| `test_launch_level_guard_real_install_registers_both_events_and_is_idempotent` (asserts `hooks["Stop"][0] == user_stop` at line 1184, and `reg in hooks[event]` for every real source event at line 1189) | `tests/cli/test_install_hooks.py:1145-1203` | Read |
| `test_case_3_unrelated_events_preserved` (asserts only the user `Stop` entry at index 0, line 217, against the fake source) | `tests/cli/test_install_hooks.py:188-222` | Read |
| `_run`, `_bin`, `_env` (hook-test harness: real script, JSON on stdin, HOME in tmp_path, PATH of symlinked tools only) | `tests/hooks/test_launch_level_guard.py:112-145` | Read |
| `test_verify_sync_hooks.py` (V1 to V7 run `make verify-sync` against the real tree; mutate real files in place; no xdist) | `tests/cli/test_verify_sync_hooks.py:1-190` | Read |

## Dependents

| Symbol | Dependents |
|---|---|
| `_FRESHNESS_SCRIPTS` | `_copy_scripts` only (`codegraph_impact` depth 1); `Makefile` verify-sync section "Installer Registration" (lines about 307-326) reads it by import and compares it with `src/superclaude/hooks/scripts/*.sh` and `*.js` |
| `install_hooks` | `install` (defined at `src/superclaude/cli/main.py:46`), `update` (`main.py:356`), `deploy_hooks_to` (`hook_adapter.py:183`), and about 25 tests in `tests/cli/test_install_hooks.py` |
| `deploy_hooks_to` | `src/superclaude/cli/eval/runner.py` (import), `tests/cli/eval/test_hook_adapter.py` (11 tests), `tests/cli/eval/test_symlink_attacks.py` (callback registration) |
| `src/superclaude/hooks/hooks.json` | `_merge_settings`; `deploy_hooks_to` (verbatim copy, SHA256 test at `tests/cli/eval/test_hook_adapter.py:129`); `tests/hooks/test_launch_level_guard_registration.py` (reads the guard entries of the `src` file and of `plugins/superclaude/hooks/hooks.json`; no test there lists every event, so a new `Stop` event does not break it); `Makefile` verify-sync "Hooks Cross-Consistency" (reads `PostToolUse` only) |
| `plugins/superclaude/hooks/` (checked-in subset mirror: `hooks.json` plus 15 scripts; it lacks `reject-workspace-writes.sh`, `pragmatic-subagent.js` and `sc-recommend-phase0.sh`) | No task here edits it; the design's file list (report section 7.1) does not name it; whether the new hook belongs in it is an owner point (UNVERIFIED which check, if any, requires it) |
| Eval HOME inheritance | `deploy_hooks_to` installs the new `Stop` hook into every per-eval HOME; `src/superclaude/cli/eval` has no `ORCA_` reference, so an eval started from an Orca terminal may inherit `ORCA_TERMINAL_HANDLE`; the hook would then write its log under the per-eval HOME (not the real HOME). UNVERIFIED |
| Code indexed twice | `.dev/experiments/346-validation/phase2/S3/inputs/repo-at-8b4858f7/` holds an old copy of `install_hooks.py`; codegraph rows from it are ignored |

## Pre-check

Run 2026-12-01 after the plan was gated. Read-only; the plan was not edited by this step. Result: 7 tasks checked, 0 missing existing files, 0 unresolved symbols, 0 unnamed dependents found; three items stay UNVERIFIED (listed last).

| Check | Result |
|---|---|
| Existing files named by tasks | `src/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`, `tests/cli/test_verify_sync_hooks.py`, `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_registration.py`, `tests/cli/eval/test_hook_adapter.py`, `plugins/superclaude/hooks/hooks.json`, `Makefile`, design report and requirements: all exist |
| New files absent today | `src/superclaude/hooks/scripts/worker-stop-guard.sh`, `tests/hooks/test_worker_stop_guard.py`, `tests/hooks/test_worker_stop_guard_registration.py`: none exists; `worker-stop-guard` occurs 0 times in `install_hooks.py` and `hooks.json` |
| Anchors Tasks 3, 6 and 7 rely on | `"SubagentStop": [` occurs once and its list closes at `hooks.json:190`; no `"Stop"` key in `hooks.json`; `"run-ledger-record.sh",` once, at `install_hooks.py:98`; the assertion `settings["hooks"]["Stop"] == [user_stop]` once, at `tests/cli/test_install_hooks.py:999`; `test_launch_level_guard_real_install_registers_both_events_and_is_idempotent` at `:1145`; `test_V3_missing_from_freshness_scripts` once, at `tests/cli/test_verify_sync_hooks.py:155`; `_faulty_copy` once, at `tests/hooks/test_launch_level_guard.py:248`; `test_hooks_json_is_byte_identical_to_source` at `tests/cli/eval/test_hook_adapter.py:129` |
| Tools the script and the harness need | `jq` and `stat` are at `/usr/bin`; bash is 5.2.37 and sets `EPOCHREALTIME`; `compgen` is a shell builtin; all sibling hook scripts are git mode 100755 |
| Baseline | `uv run pytest tests/cli/test_install_hooks.py tests/cli/eval/test_hook_adapter.py` gives 62 passed (about 17 s); `uv run ruff check` and `ruff format --check` pass for `install_hooks.py`, `tests/cli/test_install_hooks.py`, `tests/cli/test_verify_sync_hooks.py` and `tests/hooks` (24 files). Per-file durations of `tests/hooks` are in `baseline.log`; one earlier attempt to run `tests/hooks` and `make verify-sync` together did not finish in 300 s, so the folder run in Task 7 needs a generous timeout |
| Dependents of the touched symbols that no task names | None found. `_FRESHNESS_SCRIPTS` has one reader (`_copy_scripts`) plus the Makefile check; `install_hooks` callers (`install`, `update`, `deploy_hooks_to`) are covered by Task 3's installer tests and the eval adapter tests it names. Not read: `tests/unit/test_cli_install.py` (it calls an `_install_hooks` helper at line 963 and has no `Stop` or event-key assertion by grep), and the other eval tests that import the installer; Task 7 runs the whole `tests/cli` folder |
| UNVERIFIED | (1) `make verify-sync` at baseline: `.claude/hooks/` does not exist in this worktree, so it was not run (the plan says to run `make sync-dev` first); (2) whether a check requires the new hook in `plugins/superclaude/hooks/` (owner point in Constraints); (3) whether an eval HOME inherits `ORCA_TERMINAL_HANDLE` (owner point in Constraints) |
| Plan edits by this step | None |
