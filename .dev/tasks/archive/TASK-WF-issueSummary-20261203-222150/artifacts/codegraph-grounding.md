# Codegraph grounding: TASK-WF-issueSummary-20261203-222150

## Run state

- index_state: stale
- token: graph:stale (a `codegraph init --yes` for this worktree was still running when the check ran: pid 3983553, started 2026-12-03T22:20Z; `codegraph_status` answered "Changes since index: unknown" and "216329 references from an interrupted index run")
- checked_at: 2026-12-03T22:21:50Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-820
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-820
- access: mcp listed, but not used for lookups because the index is not fresh
- floor used: Bash `grep` and Read (the Grep tool could not start `rg`: EACCES), recorded as normal evidence

## Resolved symbols

All rows read from the live files in this worktree (HEAD d06928211), not from the index.

| Symbol | File:line | Read |
|---|---|---|
| `SloNumbers` | `src/superclaude/cli/issue_watch/cycle.py:2323` | yes |
| `slo_numbers` | `src/superclaude/cli/issue_watch/cycle.py:2343` | yes |
| `_SLO_WINDOW`, `_SLO_EXCLUDED_REASONS` | `src/superclaude/cli/issue_watch/cycle.py:1942` | yes |
| `_is_stale` | `src/superclaude/cli/issue_watch/cycle.py:1966` | yes |
| `status_report` | `src/superclaude/cli/issue_watch/cycle.py:2092` | yes |
| `_streak_for`, `_last_skip_reasons`, `_roles_warning` (each calls `read_tail()` with the default budget) | `src/superclaude/cli/issue_watch/cycle.py:2019`, `2041`, `2064` | yes |
| `AuditLog.read_tail`, `AuditTail`, `_tail_raw_lines`, `_parse_tail_lines` | `src/superclaude/cli/issue_watch/audit.py:260`, `155`, `181`, `208` | yes |
| `ROTATE_BYTES`, `_ROTATIONS`, `STATUS_TAIL_BYTES` | `src/superclaude/cli/issue_watch/audit.py:131`, `132`, `138` | yes |
| `status_command`, `_print_status`, `build_deps`, `_load_config`, `issue_watch_group` | `src/superclaude/cli/issue_watch/cli.py:207`, `152`, `64`, `91`, `102` | yes |
| `EXPECTED_COMMANDS` (pins the verb list) | `tests/issue_watch/test_cli.py:56` | grep |
| setup-doc snippet that calls `cycle.slo_numbers` | `docs/designs/issue-watcher-setup.md` section 10.5 (line 587 on) | yes |
| design section 10.3 with DC-1 | `docs/designs/issue-watcher.md:773-775` | yes |

Difference from the issue text: the issue cheatsheet names paths in the `Coordinator` worktree; this worktree holds the same code at the same lines.

## Dependents

Dependents are found by `grep -rn` over `src`, `tests` and `docs` and each line was read from the grep output; no caller of `slo_numbers` exists in `src/`.

- `cycle.slo_numbers` / `cycle.SloNumbers`: callers are `tests/issue_watch/test_slo_helper.py` only (lines 159, 380-438); the manual snippet in `docs/designs/issue-watcher-setup.md:604`; design text at `docs/designs/issue-watcher.md:236, 775, 788, 892, 927`.
- `AuditLog.read_tail` default behavior must stay unchanged for: `cycle._streak_for` (2029), `cycle._last_skip_reasons` (2049), `cycle._roles_warning` (2075); tests that pin it: `tests/issue_watch/test_audit_reader.py` (`test_status_tail_bytes_is_below_the_rotation_size`, `test_files_dot_2_to_dot_4_are_never_opened`, `test_budget_is_counted_across_both_handles`, `test_ten_mib_log_reads_at_most_the_budget_in_total`), `tests/issue_watch/test_slo_helper.py:426`, `tests/issue_watch/test_cli.py` status tests (1081-1790), `tests/issue_watch/test_no_text.py:608`.
- `cli.issue_watch_group` verb list: `tests/issue_watch/test_cli.py:56` (`EXPECTED_COMMANDS`), `src/superclaude/cli/main.py:577-579` (registration, no change needed), docs "six verbs" at `docs/designs/issue-watcher.md:189` and `:789`.
- Import-graph rules: `tests/issue_watch/test_module_boundaries.py` (`cli` may import `audit`, `cycle`, `record`; `cycle` must not import `cli` or `click`; `audit` imports nothing from the package).

## Pre-check

Floor used (Grep/Read), index not fresh. Checked after Wave 3 passed (6 phases, 10 tasks, 10 acceptance blocks, no checkbox or numbered line, no absolute path).

- Files named by tasks exist: `audit.py`, `cycle.py`, `cli.py`, `tests/issue_watch/test_audit_reader.py`, `test_slo_helper.py`, `test_cli.py`, `test_no_text.py`, `test_no_shell.py`, `test_module_boundaries.py`, `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md`: all present in this worktree.
- Symbols named by tasks resolve: `read_tail`, `_tail_raw_lines`, `_parse_tail_lines`, `ROTATE_BYTES`, `_ROTATIONS`, `STATUS_TAIL_BYTES`, `slo_numbers`, `_SLO_WINDOW`, `_read_store_doc`, `_streak_for`, `status_report`, `status_command`, `_print_status`, `_EXIT_STORE`, `_load_config`, `EXPECTED_COMMANDS`, and the test helpers `_write_rotated`, `_cycle_lines`, `_doc`, `_stale_entries`, `run`, `run_readonly`.
- Not found: a symbol `read_history`, `slo_report` or the `slo` verb: they are new by design (Tasks 3, 5, 7).
- Dependents of touched symbols that no task names: `tests/issue_watch/test_audit.py` (imports `audit`; not expected to change) and `tests/issue_watch/test_security_invariants.py` (runs the CLI; covered by the whole-suite run in Task 8's acceptance). No task is missing.
- Note: the comment at `audit.py:136` cites "design section 5.4" for the reader race argument; section 5.4 of `docs/designs/issue-watcher.md` is "Protocols and seams" and holds no such argument. Task 1 rewrites that comment, so the plan removes the wrong citation.
