# Codegraph grounding for TASK-WF-designReport-20261201-114648

## Run state

- index_state: fresh (`codegraph_status` once at the start of Wave 1: "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-01T11:49:34Z (taken by one `date -u` run after the status call; the status call itself ran about two minutes earlier)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-816
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-816
- access: mcp (lookup tools listed)
- graph tokens: none (no degraded lookup)
- switch `SUPERCLAUDE_CODEGRAPH_PRIMITIVES`: unset (not `off`)

## Resolved symbols

Every row was located by codegraph and the file range was then read before the plan names it.

| Symbol | Location (read) | Note |
|---|---|---|
| `AuditLog` (class), `__init__`, `append`, `rotate_if_needed` | `src/superclaude/cli/issue_watch/audit.py:131`, `:134`, `:138`, `:149` | `self.path` is set at `:136`; `append` opens with `O_CREAT` at `:141`; `ROTATE_BYTES` at `:114`; module imports are stdlib only (`:15-23`) and its docstring promises "imports nothing from the package" |
| `REASON_TABLE`, `REASONS`, `cycle_line`, `stderr_fallback` | `audit.py:26`, `:112`, `:300`, `:389` | closed reason table, cycle builder, stderr-only fallback |
| `status_report` | `src/superclaude/cli/issue_watch/cycle.py:1562` | parameter `audit: audit.AuditLog \| None` shadows the module; returns the eight-key dict |
| `HEALTH_AGE_S` | `cycle.py:45` | 900 |
| `resolve_exit`, `_cycle_reason` | `cycle.py:493`, `:1421` | exit precedence; the reason of a cycle line |
| `slo_numbers`, `SloNumbers` | `cycle.py:1659`, `:1639` | no production caller |
| `_read_store_doc` | `cycle.py:1489` | raises `StoreError` first in `status_report` |
| `status_command`, `_print_status` | `src/superclaude/cli/issue_watch/cli.py:182`, `:152` | exit line at `:197`; `_EXIT_UNHEALTHY = 1` at `:36` |
| Tests | `tests/issue_watch/test_cli.py` (`:153` `run_readonly`, `:893` JSON field test, `:950` exact status text test, `:1090` unhealthy-no-cycle test, `:1140` FR-021 test), `tests/issue_watch/test_audit.py` (`:226` 65-name pin), `tests/issue_watch/test_module_boundaries.py` (`:55` rule for `audit`, `:67-71` rule for `cycle`, `:197` stdlib test, `:263` module list), `tests/issue_watch/test_slo_helper.py` (`slo_numbers` callers) | |
| Docs | `docs/designs/issue-watcher.md` (`:121` status row, `:127`, `:733` section 10.2, `:750` section 10.3, `:863` FU-4 row), `docs/designs/issue-watcher-setup.md` (`:186` section 7, `:434` section 10.4, `:468` SLO snippet, `:546-558` section 12, `:672` FU-4 row) | |

## Dependents

Rows are codegraph answers confirmed by reading the call site or by Grep; a graph row alone is a lead.

| Symbol changed | Dependents (resolution) | What the plan does about them |
|---|---|---|
| `AuditLog` (new method and constants only; no existing signature changes) | 19 callers (`codegraph_callers`): `build_deps` (`cli.py:64`), `reset_command` (`cli.py:321`), `status_command` (`cli.py:182`), `conftest.py` `make_deps` (`:393`), `test_first_run.py` `factory` (`:110`), and the `test_audit.py` tests; all are additive-safe | no task edits them; Task 1 keeps `test_audit.py` green |
| `status_report` (new key, new docstring) | `status_command` (def-line row `cli.py:182`; the call at `cli.py:187-189` was read); tests `test_cli.py:995` and `:1023` (def lines; the calls with `None` are at `:1006` and `:1031`) | Task 3 names all three |
| `_print_status` | `status_command` only | Task 4 |
| the JSON key set of `status --json` | `tests/issue_watch/test_cli.py:893` (exact key set and dict); `tests/issue_watch/test_no_text.py` runs `status` and `status --json` in scenarios (`:310-311`, `:704-705`, `:793`) and scans the outputs for canary text | Task 3 updates `:893`; Task 4 keeps the canary scan green (the new fields carry only ints, bools and closed tokens) |
| the text of `status` | `tests/issue_watch/test_cli.py:950-973` (exact text), `:1090-1098` (first three lines, `startswith`); `test_no_text.py:596` (`"counts: unknown=1" in output`, unaffected) | Task 4 inserts one line after `day cap used` |
| the exit rule of `status` | `docs/designs/issue-watcher-setup.md:548-552` (the one-liner), `test_cli.py:1078-1101` (age and exit tests) | Tasks 4 and 7 |
| `slo_numbers` (shape check only, no change) | five tests in `test_slo_helper.py` | Task 1 adds one shape test |

## Pre-check

Run after Wave 3 passed (advisory; it edits no plan file and changes no status). Read-only checks on 2026-12-01 in this checkout.

| Check | Result |
|---|---|
| Files named by the tasks exist | All 12 exist: `audit.py`, `cycle.py`, `cli.py`, `test_audit.py`, `test_cli.py`, `test_cycle.py`, `test_slo_helper.py`, `test_no_text.py`, `test_module_boundaries.py`, `issue-watcher.md`, `issue-watcher-setup.md`, `.dev/issues/816/worker-spec/merged-requirements.md` |
| New files do not exist yet | `tests/issue_watch/test_audit_reader.py` and `tests/issue_watch/test_shadow_acceptance.py` are absent (Tasks 1 and 5 create them) |
| Symbols resolve (one definition each) | `_read_store_doc`, `status_report`, `slo_numbers`, `resolve_exit`, `HEALTH_AGE_S`; `AuditLog`, `append`, `rotate_if_needed`, `ROTATE_BYTES`, `cycle_line`, `stderr_fallback`; `_print_status`, `status_command`, `_EXIT_STORE`, `_EXIT_UNHEALTHY`; test helpers `run_readonly`, `NOT_ROOT`, `LockHolder`, `holder`; the seven named existing tests and the two `__r23` tests |
| Doc anchors resolve | `issue-watcher.md` sections 10.2 (731), 10.3 (750), the FU-4 row (863); `issue-watcher-setup.md` sections 7 (186), 10.4 (432), 10.5 (449), 12 (546), the FU-4 row (672) |
| Sentences made false by the change, and the task that fixes each | `status_report` docstring (Task 3); `issue-watcher.md:733` "reads nothing else" and `:121`, `:127` (Task 6); `issue-watcher-setup.md:434` "and nothing else", `:554` "reads only the local store", `:558` "that rule is not built", `:672` FU-4 row (Task 7) |
| Dependents of the touched symbols that no task names | `docs/user-guide/cli-groups.md:66` (the `status` row: "Reports health, counts, stale entries and retry commands (read-only)"; still true, left unchanged on purpose); `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1089` and `:1112` (describe `status` as read-only and printing retry commands; still true); `issue-watcher-setup.md:216`, `:278`, `:284` (describe `status` exit 0 and 1 after cycles; unaffected because the alert needs three bad lines); `tests/issue_watch/test_cli_e2e.py` does not run `status`; no other `src/` file calls `status_report` |
| Result | 0 failures; 0 unnamed dependents that become wrong; 3 dependents that stay true and are listed above so the executor does not edit them |
