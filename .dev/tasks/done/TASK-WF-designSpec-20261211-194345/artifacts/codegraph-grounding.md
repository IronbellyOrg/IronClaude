# Codegraph grounding for TASK-WF-designSpec-20261211-185353

## Run state

- index_state: fresh (codegraph_status: 5295 files, "Changes since index: 0 added, 0 modified, 0 removed", latest file indexed 2026-12-11T18:50:28Z)
- checked_at: 2026-12-11T18:55:11Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1105
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1105
- access: mcp (lookup tools listed: codegraph_search, codegraph_node, codegraph_callers, codegraph_callees, codegraph_impact, codegraph_files)
- switch SUPERCLAUDE_CODEGRAPH_PRIMITIVES: unset; no codegraph init or index running
- tokens: none

## Resolved symbols

Each was Read at the line range shown before a task names it (graph rows are leads only).

- `src/superclaude/cli/issue_watch/cycle.py`: `DISCOVERY_WARN` line 47; `_streak_for` 2293-2312; `_last_skip_reasons` 2315-2335; `_roles_warning` 2338-2363; `status_report` 2366-2470 (read of prompts at 2402, entry loop from 2406, retry reason fill 2455-2458, return dict 2459-2470); `classify_cycle` 2483-2502; `CycleStreak` 2506; `cycle_streak` 2533-2593; `slo_report` 2667.
- `src/superclaude/cli/issue_watch/audit.py`: `STATUS_TAIL_BYTES` 143; `AuditTail` 166-183; `_Slice` 186-190; `_tail_raw_lines` 193-217; `_parse_tail_lines` 220-234; `AuditLog.read_tail` 272-283; `AuditLog.read_history` 285-300; `AuditLog._read_chain` 302-365; `_MAX_ISSUE` 464; `_RULES` 490.
- `src/superclaude/cli/issue_watch/predicates.py`: `valid_issue_number` 63-65.
- `src/superclaude/cli/issue_watch/cli.py`: `_print_status` 160-209; `status_command` 215-234.
- Tests: `tests/issue_watch/test_cycle.py` lines 7294-7388 (status streak and error tests) and 9130-9143 (roles warning test); `tests/issue_watch/test_cli.py` 1189-1261 and 1264-1290; `tests/issue_watch/test_audit_reader.py` 163, 306, 706-713.
- Docs: `docs/designs/issue-watcher-setup.md` 10.1 (line 541, exit 4 bullet 564), 10.3 (657), 10.4 (679, table row `cycle_streak` 693), 12 (836), 13 (876, label rule 881); `docs/designs/issue-watcher.md` 10.2 (742, `cycle_streak` row 758).

## Dependents

- `_streak_for`: one caller, `status_report` (codegraph_callers, 1 row).
- `_last_skip_reasons`: one caller, `status_report` (1 row).
- `_roles_warning`: two callers, `status_report` and test `test_status_roster_warning_pending_cycle_in_progress__t_status` (`tests/issue_watch/test_cycle.py:9130`, call at 9143) (2 rows).
- `status_report`: 15 callers: `status_command` (`cli.py:215`) and tests in `test_cycle.py` and `test_cli.py` (shown/total 15/15).
- `_print_status`: one caller, `status_command`.
- `AuditTail` (impact, depth 2): `AuditLog.read_tail`, `read_history`, `_read_chain`, and tests `test_both_files_missing_gives_no_evidence` (`test_audit_reader.py:299`), `test_history_with_no_file_gives_no_evidence` (`:598`), `test_the_walk_goes_on_to_the_next_name_after_a_duplicate_is_skipped` (`:483`); positional constructions at `audit.py:331`, `:342`, `:359`, and equality asserts at `test_audit_reader.py:302` and `:599`.
- Call sites of the three helpers were confirmed by Read of `status_report` (`cycle.py:2456`, `2468`, `2469`).

## Pre-check

Run after the plan was gated (read-only; no new readiness check). Result: 13 tasks checked, 0 unresolved names, 0 unnamed dependents.

- Files named by tasks exist: `src/superclaude/cli/issue_watch/{cycle,audit,cli,predicates}.py`; `tests/issue_watch/{test_cycle,test_audit_reader,test_cli,test_no_text,test_slo_helper,test_security_invariants,test_audit}.py`; `docs/designs/{issue-watcher,issue-watcher-setup}.md`.
- Symbols resolve: `_status_tail` is new; `_streak_for`, `_last_skip_reasons`, `_roles_warning`, `status_report`, `classify_cycle`, `cycle_streak`, `DISCOVERY_WARN`, `shadow_acceptance` (with `stderr_fallback_seen`) exist in `cycle.py`; `AuditTail`, `_Slice`, `_tail_raw_lines`, `_read_chain`, `REASON_TABLE`, `STATUS_TAIL_BYTES` exist in `audit.py`; `valid_issue_number` and `MAX_ISSUE_NUMBER` exist in `predicates.py`; `_print_status`, `status_command` exist in `cli.py`.
- Test names and lines named by tasks exist: `test_cycle.py` 7294, 7300, 7311, 7333, 7345, 7362, 7378, 9130/9143, helpers `_status_store` (7274) and `_bad_audit_line` (7280); `test_cli.py` 1189, 1264, 1622, 2018, 2088, 2099; `test_audit_reader.py` 163, 306, 706; `test_no_text.py` 659 with `Run` (`status`, `command`, `outputs`).
- Dependents of touched symbols not named by any task: none. `_print_status` has one caller (`status_command`). The only test that pins the full key set of the report is `test_cli.py:1197` (Task 9); the other tests of `status_report` read single keys. Docs outside the two named files only list the command (`docs/user-guide/cli-groups.md:75`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1090`) and need no change.
- Caveat: `test_no_text.py` `Run.status()` also runs `slo`; Task 11 calls `run.command(...)` for `status` directly to stay clear of it.
