# Codegraph grounding for TASK-WF-issueBody-20261211-182839

## Run state

- index_state: stale (token `graph:stale`). `codegraph_status` reported 0 changes since the index, but it also listed 50 files with "indexing in progress" (the rebase of this worktree onto origin/integration ran about 55 s earlier) and a "pending resolution" warning for 3477 references from an interrupted index run. Caller and impact edges may be incomplete, so every lookup of this run uses the floor (Grep, Glob, Read), which is normal evidence.
- checked_at: 2026-12-11T18:29:00Z
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-950-wp
- access: mcp (status tool listed; lookup tools listed but not used because of the state above)
- switch `SUPERCLAUDE_CODEGRAPH_PRIMITIVES`: unset; no init or index build running (`pgrep` empty); `codegraph --version` 1.6.2 equals the pin.
- degraded: graph:stale

## Resolved symbols

All resolved by Read and Grep on the rebased tree (HEAD 07f379055, equal to origin/integration).

| Name the source uses | Resolved to | How |
|---|---|---|
| worker Stop hook | `src/superclaude/hooks/scripts/worker-stop-guard.sh` (371 lines, `# worker-stop-guard-version: 2` on line 10; sha256 starts 463f1726f53ba06f4ddf, identical to the copy installed in ~/.claude/hooks on the author's host). Functions: `wsg_on_exit`, `wsg_read_mode_file`, `wsg_resolve_mode`, `wsg_elapsed_ms`, `wsg_worker_list`, `wsg_resolve_identity`, `wsg_env_names`, `wsg_append`. Decision literal `"allow"` at the `jq -nc` row builder and at the `jq_missing` printf row. | Read, whole file |
| tests of the hook | `tests/hooks/test_worker_stop_guard.py` (503 lines), `tests/hooks/test_worker_stop_guard_identity.py` (342 lines), `tests/hooks/test_worker_stop_guard_registration.py` (54 lines); fixture `tests/hooks/fixtures/worker_stop/orca-worker-list.json` and `README.md` | Read (first 260 lines of the first, first 150 of the second), Grep |
| registration | `src/superclaude/hooks/hooks.json` Stop entry (lines about 191-200) and `src/superclaude/cli/install_hooks.py` `_FRESHNESS_SCRIPTS` entry `worker-stop-guard.sh` (line 104) | Read |
| installer tests | `tests/cli/test_install_hooks.py` (lines 109, 1027, 1240-1295), `tests/cli/test_verify_sync_hooks.py` (line 164) | Grep |
| contract rows | `src/superclaude/core/WORKER-CONTRACT.md` WC-14 (line 72), WC-15 (line 77), S6 (line 168), S13 (line 176) | Read |
| docs that describe the hook | `docs/user-guide/freshness-hooks.md` (lines 22, 66-78, 112), `docs/developer-guide/technical-architecture.md` (lines 82, 337), `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (line 217) | Grep |
| Claude Code Stop output | stdout `{"decision":"block","reason":"..."}` with exit 0 blocks the stop; `stop_hook_active` is true when Claude already continues because of a Stop hook; never add `"continue": false` | WebFetch https://code.claude.com/docs/en/hooks, 2026-12-11 |
| Orca resume command | `orca orchestration ask --resume <message_id>` exists | `orca orchestration ask --help` |

## Dependents

Floor results (Grep, word-boundary), not graph rows.

- Files that name `worker-stop-guard` outside `.dev`, `.claude`, `.venv`: the three test files above, `tests/cli/test_verify_sync_hooks.py`, `tests/cli/test_install_hooks.py`, `src/superclaude/hooks/hooks.json`, the script, `src/superclaude/cli/install_hooks.py`, and the docs listed above (plus archived `docs/testing/master-51f0c9a1/*`, which are dated test reports and out of scope).
- `.claude/hooks/worker-stop-guard.sh` is the `make sync-dev` mirror (gitignored, never staged).
- No file under `plugins/` names the hook (Grep found none).
- Existing assertions the change breaks: `test_script_is_executable_with_version_line_and_passes_bash_n` (pins version 2), `FIELDS` and `test_row_has_every_field_and_decision_allow_with_unknown_signals` (exact field set), `test_enforce_mode_never_blocks`, every `_run` helper that asserts `stdout == b""` in both hook test files, and `test_enforce_mode_still_prints_nothing_and_allows` in the identity tests. The helper tool list in both files is `cat stat mkdir rm jq timeout head` plus a fake `orca`, so the script may use only those tools and bash builtins.
- Contract test `tests/skills/test_worker_contract.py` (lines 266 and 1969) already expects the hook to spend 2 blocks; the contract text is consistent with the change and is not edited.

## Pre-check

Read-only check on 2026-12-11 with Grep, Glob and Read (floor; index_state stale). Result: 6 tasks, 0 failures.

- Every file named by a task exists: the script, `tests/hooks/test_worker_stop_guard.py`, `tests/hooks/test_worker_stop_guard_identity.py`, the fixture, the three documents. New files (`test_worker_stop_guard_block.py`, `test_worker_stop_guard_cap.py`, `.dev/issues/1305/rollout.md`) are created by their tasks.
- Symbols and lines resolve: `test_enforce_mode_never_blocks` (test_worker_stop_guard.py:199), `test_enforce_mode_still_prints_nothing_and_allows` (identity tests:308), `_one` (137), handles `OPEN`, `DONE`, `NOBODY` (28 to 31); Makefile targets `sync-dev` (109), `verify-sync` (166), `lint` (48).
- Dependents the tasks did not name at first, now named: `tests/core/test_project_claude_md_absolute_rules.py` (the only test that names one of the three documents; added to Task 5); line 89 of `docs/user-guide/freshness-hooks.md` describes `run-ledger-record.sh`, so it stays.
- Unnamed dependents left out on purpose: `docs/testing/master-51f0c9a1/*` (dated post-release reports), `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py` and their tests, because the script's path, name and registration do not change.
- Limit found: the literal text `orca orchestration ask` must stay out of the script, because `test_script_text_names_only_the_worker_list_verb_and_no_transcript` forbids it; Task 2 words the block reason around that.
