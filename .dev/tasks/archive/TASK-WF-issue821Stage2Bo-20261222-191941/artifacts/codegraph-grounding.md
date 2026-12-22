# Codegraph grounding (one readiness check per run; regenerated package, the check of the first package of this run is reused)

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-22T18:12:28Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-821
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-821
- status answer: 5779 files, 0 added, 0 modified, 0 removed since the index
- degraded tokens: none

## Resolved symbols

Outlined with `codegraph_node {file, symbolsOnly:true}` in the first package of this run and read with Read before any line number was used; the new lines of this package were read with Read in the regeneration.

- `src/superclaude/cli/issue_watch/record.py`: `SCHEMA_VERSION` (33), `STORE_SIZE_LIMIT` (36), `Entry` (77-98, `approval_event_id` at 86), `StoreDoc` (101-113), `_STORE_KEYS` (134), `validate` (245), `MIGRATIONS` (320), `_to_raw` (373), `serialize_store` (391), `FileStore` (424), `MAX_ATTEMPTS` (523), `_with_entry` (569), `fail` (614), `mark_retry_closed` (776, entry check at 787), `mark_claimed` (871), `prune_consumed_log` (910), `day_cap_count` (916), `trim_eligible` (923), `trim_store` (948), `reset_entry` (977), `rearm` (994), `init_state` (1084).
- `src/superclaude/cli/issue_watch/cycle.py`: `_set` (1041), `_candidates` (1341, `_Cand` at 1348), `_reclaim` (1473), `_rearm` (1527), `_undo_rearm` (1578), `_examine` (1605), `_launch` (1864), replay (1997-2007), `_commit_store` (2150), `_commit_shadow` (2181), `status_report` (2512; store read at 2544, counts at 2547-2549, stale and retry loop at 2558-2606), `slo` `stale_count` (2818).
- `src/superclaude/cli/issue_watch/audit.py`: `store_size_limit` registry row (127), warning keys (407-408), types (440-441), rules (521-522), `warning_line` parameters (663-684).
- `src/superclaude/cli/issue_watch/cli.py`: `_reset_locked` (409).
- `src/superclaude/cli/issue_pipeline/discover.py`: `claim_file` (65), `_read_next_steps` (91), `_resolve` (121), `_classify` (150), `claims` (201, loop at 216-228), `build` (370; store read at 396, `claimed` set at 402, `scan_files` call at 403, counts at 410-418).

## Dependents

Caller rows give the caller's definition line, not the call site; call sites below were confirmed with Grep and Read.

- `StoreDoc` direct keyword constructions: record.py:272, record.py:1093, tests/issue_pipeline/test_discover.py:60, tests/issue_watch/test_slo_helper.py:118; all keep working with a defaulted last field.
- Readers of `doc.entries` in the source (Grep over `src/superclaude/cli`): `discover.py:216-217` and `:402` (changed by Task 8 through `expand_completed`), `dispatch.py:237` (open states only; a row is never open, unchanged), `cycle.py:1348` (Task 5), `:1599`, `:1774`, `:1999`, `:2007` (after Task 5 the entry exists, or the issue is `unknown`; unchanged), `:2548` and `:2558` (Task 7), `:2818` (unchanged), and `record.py` internals (`_with_entry`, `trim_store`, `reset_entry`, `rearm`, `day_cap_count`).
- `reset_entry` callers: `_reset_locked` (cli.py:409, call at cli.py:423) and tests in `tests/issue_watch/test_record.py` and `tests/issue_watch/test_cycle.py`.
- `trim_store` callers: `_commit_store` (cycle.py:2150, call at cycle.py:2172) and the 12 test functions of pull request 1611.
- `_with_entry` callers inside record.py: `mark_claimed`, `mark_pending`, `_pending_to`, `mark_retry_outcome`, `fail`, `mark_retry_closed`; the table tests `test_every_allowed_pair_runs_without_transition_error__nfr005` (test_record.py:1401) and `test_every_transition_returns_a_new_document_and_leaves_its_input__nfr005` (test_record.py:1493) walk the transitions.
- Modules that import `record`: `src/superclaude/cli/issue_pipeline/approval_record.py`, `issue_pipeline/cli.py` (reads `created_at` only, cli.py:938), `issue_pipeline/discover.py`, `issue_watch/cli.py`, `issue_watch/dispatch.py`, `issue_watch/first_run.py`, plus tests.
- Tests that pin schema version 3 or the old key list and must change with the bump: `tests/issue_watch/test_record.py:45-55`, `:136`, `:185`, `:205`, `:424`, `:459`, `:467`, `:482-483`, `:516`, `:566`, `:1827`, `:1832`, `:2464`, `:2469`, `:2475`, `:2499`; `tests/issue_watch/test_cycle.py:5974-5986`, `:6000`, `:6044-6057`.

## Pre-check

Checked before the reflect call, read-only, on the floor (Grep and Read); no new readiness check.

- Files named by the 12 tasks exist: `record.py`, `cycle.py`, `audit.py`, `cli.py` (issue_watch), `discover.py`, `test_record.py`, `test_cycle.py`, `test_audit.py`, `test_cli.py`, `test_discover.py`, `test_slo_helper.py`, `test_approval_record.py`, `test_dispatch.py`, and the two design documents. No task creates a source file.
- Symbols named as existing resolve at the cited lines (each range was read in this run or in the first package's pre-check, and the lines did not change in between: no commit touched them).
- Symbols the tasks create do not exist yet, as intended: `Completed`, `COMPLETED_KINDS`, `completed` (field), `rehydrate`, `expand_completed`, `compact_eligible`, `compact_store`, `COMPACT_CLAIMED_AGE`, `_migrate_3_to_4`, and the audit key `compacted_entries`. There is no `evict_eligible`, no retention constant and no `evicted_rows`: the first plan's eviction was removed by the regeneration (review finding B-3).
- Test names the tasks cite exist: `test_ac22_migrate_refuses_unusable_input__nfr011` (test_record.py:539), `test_a_version_4_store_is_still_refused` (:2474), `test_ac17_init_state_writes_an_empty_store_stamped_with_now__fr026` (:1823), `test_schema_key_lists_match_the_module` (:203), `test_migrations_ship_the_v1_step_and_default_has_no_step_for_v0` (:482), `FailingStore` (tests/issue_watch/conftest.py:194), `_w13_seed` with `claimed`, `exhausted`, `in_backoff` and `over` (test_cycle.py:10559).
- Dependents of touched symbols that no task changes, by design: `src/superclaude/cli/issue_watch/dispatch.py:231-238`, `cli.py` (`reset`), `approval_record.py`, `first_run.py`.
