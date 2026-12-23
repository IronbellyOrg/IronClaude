# Codegraph grounding (one readiness check per run)

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-22T18:12:28Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-821
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-821
- status answer: 5779 files, 0 added, 0 modified, 0 removed since the index
- degraded tokens: none

## Resolved symbols

Outlined with `codegraph_node {file, symbolsOnly:true}` and then read with Read before any line number was used in the plan.

- `src/superclaude/cli/issue_watch/record.py`: `SCHEMA_VERSION` (33), `STORE_SIZE_LIMIT` (36), `Entry` (77), `StoreDoc` (102), `_STORE_KEYS` (134), `validate` (245), `MIGRATIONS` (320), `_to_raw` (373), `serialize_store` (391), `FileStore` (424), `MAX_ATTEMPTS` (523), `_with_entry` (569), `fail` (614), `mark_claimed` (871), `prune_consumed_log` (910), `day_cap_count` (916), `trim_eligible` (923), `trim_store` (948), `reset_entry` (977), `rearm` (994), `init_state` (1084).
- `src/superclaude/cli/issue_watch/cycle.py` (read by line, not outlined): `_set` (1041), `_candidates` (1341), `_reclaim` (1473), `_rearm` (1527), `_undo_rearm` (1578), `_examine` (1605), `_launch` (1864), `_commit_store` (2150), `_commit_shadow` (2181).
- `src/superclaude/cli/issue_watch/audit.py`: `store_size_limit` registry row (127), warning keys (407-408), types (440-441), rules (521-522), `warning_line` parameters (663-684).
- `src/superclaude/cli/issue_watch/cli.py`: `_reset_locked` (409).
- `src/superclaude/cli/issue_pipeline/discover.py`: `claims` (201), `build` (370).

## Dependents

Caller rows give the caller's definition line (`def-line`), not the call site; call sites below were confirmed with Grep and Read.

- `StoreDoc` impact (depth 1): `validate` (record.py:245), `init_state` (record.py:1084), `cycle.py`, `tests/issue_watch/conftest.py`, `tests/issue_watch/test_record.py`, `tests/issue_pipeline/test_discover.py` (`doc_of`, line 59), `tests/issue_watch/test_slo_helper.py` (`_doc`, line 117). Direct `StoreDoc(` constructions found by Grep: record.py:272, record.py:1093, tests/issue_pipeline/test_discover.py:60, tests/issue_watch/test_slo_helper.py:118.
- `reset_entry` callers: `_reset_locked` (cli.py:409, call at cli.py:423) and tests in `tests/issue_watch/test_record.py` (1333, 1623, 1639, 1644, 1676, 1685) and `tests/issue_watch/test_cycle.py` (6800, 6860). Not truncated (10 of 10).
- `trim_store` callers: `_commit_store` (cycle.py:2150, call at cycle.py:2172) and 12 test functions of pull request 1611. Not truncated (13 of 13).
- `_with_entry` callers inside record.py: `mark_claimed`, `mark_pending`, `_pending_to`, `mark_retry_outcome`, `fail`, `mark_retry_closed`; table tests `test_every_allowed_pair_runs_without_transition_error__nfr005` (test_record.py:1401) and `test_every_transition_returns_a_new_document_and_leaves_its_input__nfr005` (test_record.py:1493) walk the transitions.
- Readers of `doc.entries` outside the cycle: `src/superclaude/cli/issue_pipeline/discover.py:216-217` and `:402`, `src/superclaude/cli/issue_watch/dispatch.py:231-238`; in the cycle `cycle.py:1348`, `:1599`, `:1774`, `:1999`, `:2007`, `:2548`, `:2558`, `:2818`.
- Modules that import `record` (index list): `src/superclaude/cli/issue_pipeline/approval_record.py`, `issue_pipeline/cli.py`, `issue_pipeline/discover.py`, `issue_watch/cli.py`, `issue_watch/dispatch.py`, `issue_watch/first_run.py`, plus tests.
- Tests that pin the schema version 3 and must change with the bump: `tests/issue_watch/test_record.py:136`, `:483`, `:1827`, `:1832`; `tests/issue_watch/test_cycle.py:5979-5986`, `:6000`, `:6051-6059`.

## Pre-check

Checked before the reflect call, read-only, on the floor (Grep and Read) after the first graph rows; no new readiness check.

- Files named by the 12 tasks exist: `record.py`, `cycle.py`, `audit.py`, `cli.py` (issue_watch), `discover.py`, `test_record.py`, `test_cycle.py`, `test_audit.py`, `test_cli.py`, `test_discover.py`, `test_slo_helper.py`, `test_approval_record.py`, and the two design documents. No task creates a source file.
- Symbols named as existing resolve at the cited lines (each range was read): `StoreDoc` 101-113, `_STORE_KEYS` 134-146, `validate` 245-282, `MIGRATIONS` 320-323, `_to_raw` 373-388, `_with_entry` 569-572, `_in_window` 906, `day_cap_count` 916-920, `trim_eligible` 923-945, `trim_store` 948-974, `reset_entry` 977-991, `init_state` construction 1093-1103; `_candidates` 1341-1365, `_examine` 1605-1692, `_commit_store` 2150-2179, `_commit_shadow` 2181, `_set` 1041-1043; audit.py 127, 407-408, 440-441, 521-522, 663-684; cli.py `_reset_locked` 409-427; discover.py 216-228 and 402.
- Symbols the tasks create do not exist yet, as intended: `Completed`, `COMPLETED_KINDS`, `completed` (field), `rehydrate`, `compact_eligible`, `compact_store`, `evict_eligible`, `COMPACT_CLAIMED_AGE`, `COMPLETED_RETENTION`, `_migrate_3_to_4`, and the audit keys `compacted_entries` and `evicted_rows`.
- Listed dependents are real: the readers of `doc.entries` in `discover.py`, `dispatch.py` and `cycle.py` (see Dependents); the table tests `test_every_allowed_pair_runs_without_transition_error__nfr005` and `test_every_transition_returns_a_new_document_and_leaves_its_input__nfr005`; the schema-version pins in `test_record.py` (136, 483, 1827, 1832) and `test_cycle.py` (5979-5986, 6000, 6051-6059).
- Dependents of the touched symbols that no task names as a code change, by design: `src/superclaude/cli/issue_watch/dispatch.py:231-238` (reads open states only, so a compact row cannot hide an open entry), `src/superclaude/cli/issue_pipeline/discover.py:216-228` and `:402` (covered by Task 10 as tests only), `cycle.py:2548-2558` and `:2818` (status counts and stale count: a compact row is not counted, which the documentation task does not change), `src/superclaude/cli/issue_pipeline/approval_record.py` and `first_run.py` (import `record`, construct no `StoreDoc`).
- One caught while reading the cycle: the unknown-outcome replay (`cycle.py:1997-2007`) reads `entries` only, and only an `unknown` entry is ever replayed, so it is unaffected by rows.
