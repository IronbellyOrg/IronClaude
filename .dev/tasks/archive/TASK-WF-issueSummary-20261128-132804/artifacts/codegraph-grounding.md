# Codegraph grounding

## Run state

- index_state: not clean-fresh. `codegraph_status` (2026-11-28, after Wave 0) reports 3689 files indexed, "420 added" since the index, and "218047 references from an interrupted index run" (caller and impact edges incomplete).
- Token: graph:stale (interrupted index; lookups not trusted). Lookup tools were therefore not used; Grep and Read did the work (permanent floor).
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-766

## Resolved symbols

All read directly (file:line from Read this run):

- src/superclaude/cli/sweep/probes.py: `ALLOWED_ORCA` (49-60, ten templates), `WORKER_LIST_PAGE = 100` (89), `Budget` (124, `shows=50` default at 129), `_CONTRACT_PATH_RE` (1087), `_QUOTED_CONTRACT_RE` (1089), `_contract_candidates` (1092), `_orca_reads` (1114), `_show_demand` (1195), `_run_rows` (1205), `_read_contracts` (1399).
- src/superclaude/cli/sweep/classify.py: `NOTE_TAIL_ONLY` (58), `NOTE_WINDOW_NOT_OBSERVABLE` (54), `_force_unknown` (358), `_contract_for` (570), `_join_path_b` (609, forced notes at 624-627), `classify_all` (880, forced applied at 960-961).
- src/superclaude/cli/sweep/models.py: `report_folders`.
- Tests: tests/sweep/test_probes_allowlist.py (`test_60_rows_give_50_worker_show_and_bound_reached_10` 1137, `test_two_runs_of_40_rows_get_25_shows_each` 1170, `test_collect_worker_list_source_rows_and_truncated` 1247, `test_relative_report_dir_resolves_against_the_worker_worktree` 1747); tests/sweep/test_classify.py (`test_path_b_incomplete_tail_has_no_session_start` 1405, `test_relative_report_dir_names_the_contract_under_the_worker_worktree` 1698).

## Dependents

- `_contract_candidates` is read by `_read_contracts` (probes.py); its output feeds `ContractRecord` rows that `_contract_for` (classify.py) matches by path text or report folder.
- `_force_unknown` consumers: `classify_all` only (grep); `joins.forced` is filled by `_join_path_b`.
- `Budget.share_shows` and `_show_demand` are used by `_orca_reads`; `_run_rows` calls `_show`.
- Not named by any task and not checked: callers outside the sweep package (none expected; sweep.md and the sc-sweep-protocol skill call the CLI only).

## Pre-check

Floor (Grep/Read), read-only. Files named by the plan that exist: probes.py, classify.py, models.py, report.py, ledger.py and the listed tests (each seen in Grep output this run). Symbols resolved: every symbol the plan names was seen at the lines in Resolved symbols, except `Budget.share_shows` and `_show` (call sites seen at probes.py 1187 and 1247; definitions not read). Dependents no task names: none found by Grep inside the sweep package; callers outside it were not searched.
