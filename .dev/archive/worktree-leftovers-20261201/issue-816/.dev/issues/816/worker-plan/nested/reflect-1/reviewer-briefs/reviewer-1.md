# Reviewer brief 1 (analyzer lens)

## T1 card excerpt

### Findings (Tier 1 view; every claim cites a file and line)
- **Grounded, Note:** every file the plan names exists, and every existing test and symbol it names resolves (pre-check in `.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/artifacts/codegraph-grounding.md`, section "Pre-check"; `tests/issue_watch/test_cli.py` defines `run_readonly`, `NOT_ROOT`, `LockHolder`, `holder`).
- **Grounded, Medium (weak):** the plan's Tasks 2, 4 and 7 cite `.dev/issues/816/worker-spec/merged-requirements.md` (plan lines 21, 56, 86 and 124; Task 2 at line 56, Task 4 at line 86, Task 7 at line 124, and the Constraints bullet at line 21) for the edge-case rows E1 to E28 and FR numbers. That file is under `.dev/issues/`, which git shows as untracked (`git status` at session start: `?? .dev/issues/816/`). An executor in a different checkout, or after the folder is cleaned, cannot read it. In this worktree it exists.
- **Grounded, Note:** Task 4 carries 7 acceptance bullets and Task 1 about 11 sentences of behaviour (plan lines 33 to 43, 80 to 89). Both are large for "one implementable change" but each stays one reviewable unit.
- **[INFERRED] Note:** the containment matcher can mis-assign a requirement to a neighbouring task (see `INF-018`), so `coverage_pct_union` is an upper bound on mapped-to-the-right-task coverage.
- **Grounded, no gap found:** the plan keeps the owner answers of 2026-12-01 (OQ-I1 document only, OQ-I2 runbook loop, all other interim defaults) in its Constraints (plan lines 21 and 22); no task builds `recent_run_cycles_ago` (`source.md:276`).

### Coverage map (deterministic, `artifacts/coverage-matrix.json`)
- Pass 1 (regex `R-|REQ-|SPEC-|T-` ids, fenced code skipped) found 1 id: `R-1`, cited at `source.md:108` and `source.md:397` as "requirements R-1" (the requirements document's risk row "cycles the rule cannot see"). It has no exact match in the tasklist, so `coverage_pct` = 0.0 (0 of 1). It is a cross-reference to another document's risk row, not a requirement this design defines.
- Pass 2 (inference) emitted 38 rows `INF-001` to `INF-038`, each with a verbatim quote that the script verified against its cited line of `source.md`; 0 rows were dropped at emission.
- `inferred_count` (38) is greater than `parsed_count` (1), so the Step 1B.2b guard sets `coverage_degraded: parsed-sparse`. That flag is a table-wide pre-filter: no Tier-1 stop may fire.
- Union coverage: 35 of 39 rows matched by containment (threshold 0.6), `coverage_pct_union` = 0.8974, `S_dev_density` = 0.1026.
- Unmapped by the matcher: `R-1`, `INF-002`, `INF-009`, `INF-030`. My reading of each, checked against the plan text:
  - `INF-002` (`source.md:22`, the three reducers): covered by Task 2 (`classify_cycle`, `cycle_streak`, plan line 51) and Task 5 (`shadow_acceptance`, plan line 97). Matcher miss, not a gap.
  - `INF-009` (`source.md:131`, never join `.1` to a current file not read from its start): covered in Task 1 (plan line 33, "only when the current file was read from its start ... and budget remains"). Matcher miss, not a gap.
  - `INF-030` (`source.md:296`, the three exit-6 tests stay unchanged): covered in Task 3 acceptance (plan lines 69 to 74, the three `test_status_exits_6_*` tests). Matcher miss, not a gap.
  - `R-1`: the unseen-cycles list is in Task 7 (plan line 124). Covered in substance.
- One matcher false positive: `INF-018` (`source.md:199`, rewrite the `status_report` docstring) matched Task 1 at ratio 0.6; the real owner is Task 3 (plan line 67, "Rewrite the docstring of `status_report`"). Coverage is real but the mapped task is wrong.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T11:56:13Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-816 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-816

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md:17-28

````markdown
## Constraints

- Scope: issue 816 items W8 (alert after three bad cycles), the shared audit-log reader (W8, W6 and later W12 all need it) and the W6 shadow-run acceptance reducer, with the documentation of all three. Not built by this plan: W9, W10, W11, the W12 caller of `slo_numbers`, W13, W14 and the full W15 runbook rewrite. Each waits on a trigger or a live test, and section 11.2 of ./source.md says how each trigger is observed. This plan creates no GitHub issue and posts nothing.
- No new module, no new verb, no new exit code, no new lock and no stored state. `resolve_exit`, `REASON_TABLE` and `cycle_line` stay unchanged, and the 65-name pin `test_reasons_pin_65_names__ac14_fr020_nfr006` in `tests/issue_watch/test_audit.py` stays green. `status` stays read-only and lock-free: it changes no file's mtime and creates no file (design rule FR-021).
- Owner answers of 2026-12-01 ("accept the defaults"), recorded in Appendix A of `.dev/issues/816/worker-spec/merged-requirements.md`: OQ-I1 is document only (no `recent_run_cycles_ago` field); OQ-I2 is the runbook loop over the per-repository configs (no `status --config-dir` mode). Every other open question keeps the interim default: exits 1 and 2 are neutral and `ALERT_EXITS` is the set 3, 4, 5, 6, 7 (OQ-2); dry-run lines are neutral (OQ-3); exit 75 is neutral and an idle `cycle_complete` cycle is good (OQ-4, OQ-5); only `audit.jsonl` and `audit.jsonl.1` are read (OQ-6); no file-identity check and no `cycle_id` de-duplication (OQ-D1, OQ-D2 option a); `status` exits 1 on `not healthy or alert` and on nothing else (OQ-D3, OQ-D4 option a); an unreadable log is shown as `cycle_streak.read_error` plus `evidence: "error"` (OQ-D5); dispatcher-level non-runs are documented, not counted (OQ-I3); damaged lines never change the exit (OQ-I4); the alert sink is the exit code only (OQ-1); reader, W8 and W6 ship as one change (OQ-7); W12 comes later (OQ-8); the W6 surface is a runbook snippet over the reducer (OQ-9).
- The amendments A-1 to A-8 of the same appendix are accepted. Each is built into the task named in its acceptance criteria: A-2 and A-3 in Task 2, A-4 in Task 4, A-5 in Task 5, A-8 in Task 1, A-1 in Task 7, A-6 in Task 6, and A-7 changes no code (the default needs no `cycle_id` logic).
- Observation G-7 of ./source.md is left alone: the runbook (`docs/designs/issue-watcher-setup.md`, line 346) says the audit log "accepts only the 59 names below" while the code and its pin test count 65. Tasks 6 and 7 do not edit that sentence; the owner decides whether to fix it in the same change or file it separately.
- Gates every task leaves green: `uv run pytest tests/issue_watch/ -v`, `make lint` and `uv run ruff format --check src/ tests/`; Task 7 also runs `make test`. Python runs through `uv` only.
- Line numbers in this plan were read at HEAD 2ca358630 on 2026-12-01; if they drift, find the code by the symbol named next to the number.
- UNVERIFIED, to be read by the executor before it cites them: the `dispatch.py` lines of the dispatcher-level non-runs (requirements FR-17), the #814 comment that defines the W6 wording, the name `S17`, and `docs/designs/issue-watcher.md` lines 364 and 406.
- No task commits or pushes.
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md:31-44

````markdown
## Task 1: Add the bounded tail reader to audit.py

Edit `src/superclaude/cli/issue_watch/audit.py` (stdlib imports only; the module docstring promises it imports nothing from the package, and `tests/issue_watch/test_module_boundaries.py` gives `audit` an empty import rule with the stdlib allowed). Add the constant `STATUS_TAIL_BYTES = 256 * 1024`, a frozen dataclass `AuditTail` with the fields `lines` (tuple of dicts, oldest first), `skipped` (int), `files_read` (tuple of basenames of files from which at least one byte was read, oldest file first), `exhausted` (bool) and `read_error` (str or None), a private `_Slice` named tuple and a private helper (the name `_tail_raw_lines` is illustrative) that returns the complete raw lines of one open file for a byte budget, and the method `AuditLog.read_tail(self, *, budget_bytes: int = STATUS_TAIL_BYTES) -> AuditTail`. It is a method on the instance because the parameter `audit` of `status_report` in `src/superclaude/cli/issue_watch/cycle.py` shadows the module. Behaviour is section 5 of ./source.md (5.1 interface, 5.2 algorithm steps 1 to 9, 5.3 what the reader must not do, 5.5 failure containment) as amended by the owner decisions in the Constraints: open `self.path` (`audit.jsonl`) first with the builtin `open(path, "rb")` looked up by name in the module namespace (so a test can wrap it), take the size from `os.fstat` on the open handle, read the last `min(size, remaining)` bytes, charge the one look-behind byte to the budget, drop a partial first line without counting it as skipped (amendment A-8: the budget cut is already visible as `exhausted`), skip a final piece without a newline without counting it, parse each complete line as ASCII JSON (a `UnicodeError`, `ValueError` or `RecursionError` counts one skipped line, as does a non-object or an object without a string `kind`), and return lines of every `kind`. Open `audit.jsonl.1` with the remaining budget, while the first handle is still open, only when the current file was read from its start (a missing current file counts as read from its start) and budget remains; the lines of `.1` come first. `FileNotFoundError` means no file and is not an error; any other `OSError` sets `read_error = "audit_unreadable"` and keeps the lines already read. Files `.2` to `.4` are never opened. The reader never creates, renames, truncates or touches a file, never calls `append` (it opens with `O_CREAT`) or `rotate_if_needed`, takes no lock, and has no blanket `except Exception`. Add the tests in the new file `tests/issue_watch/test_audit_reader.py`, building lines with `audit.cycle_line`, `decision_line` and `warning_line`, and add one shape test in `tests/issue_watch/test_slo_helper.py`. Dependents of `AuditLog`: `build_deps`, `reset_command` and `status_command` in `src/superclaude/cli/issue_watch/cli.py`, `make_deps` in `tests/issue_watch/conftest.py`, `factory` in `tests/issue_watch/test_first_run.py` and the tests of `tests/issue_watch/test_audit.py`; the change only adds names, so none of them is edited.

Acceptance criteria:
- With a 10 MiB `audit.jsonl`, one `read_tail()` reads at most `STATUS_TAIL_BYTES` bytes in total, measured by wrapping `open` in the `audit` module namespace with `monkeypatch.setattr(audit, "open", wrapper, raising=False)`, and returns the same lines as the last 256 KiB of the file.
- A torn final line without a newline is not counted; mid-file junk, non-ASCII bytes, `[]`, `"x"` and a line of NUL bytes are counted in `skipped` and raise nothing; a budget cut whose window starts exactly at a newline, mid-line, or contains no newline adds nothing to `skipped` (one parametrized case each).
- `audit.jsonl.1` is read on every call while budget remains and the current file was read from its start; it is never opened when the current file was not read from its start; `.2` to `.4` are never opened; a missing current file with a present `.1` reads `.1` with the whole budget; both missing gives no lines and `files_read == ()`.
- A `FileNotFoundError` is not an error. A `PermissionError` injected through the wrapped `open` (a file mode of 000 does not stop a test running as root; `NOT_ROOT` at `tests/issue_watch/test_cli.py:1223` shows the repository's convention) gives `read_error == "audit_unreadable"`, keeps lines already read and raises nothing.
- After a read, the sizes and mtimes of every file in the state directory are unchanged and no file was created; a test with a monkeypatched `AuditLog.append` and `AuditLog.rotate_if_needed` that raise fails if the reader calls either.
- A property test with a fixed `random.Random` seed cuts a real 50-cycle stream (built with the writer builders) at 200 points and asserts that no exception is raised and the returned lines are always the last complete lines of the cut prefix.
- The pin test asserts `audit.STATUS_TAIL_BYTES < audit.ROTATE_BYTES`; `slo_numbers(read_tail(...).lines, doc, now)` equals `slo_numbers` over the same lines parsed by hand (shape compatibility for W12).
- `uv run pytest tests/issue_watch/ -v` passes, including `test_audit.py` (65-name pin, rotation tests) and `test_module_boundaries.py`.
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md:47-60

````markdown
## Task 2: Add cycle classification and the streak reducer to cycle.py

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/cycle.py` beside `status_report` and `slo_numbers`: add `STREAK_THRESHOLD = 3`, `ALERT_EXITS = frozenset({3, 4, 5, 6, 7})`, the function `classify_cycle(line) -> "bad" | "good" | "neutral" | None`, a frozen dataclass `CycleStreak` (fields `count`, `alert`, `last_bad_reason`, `window_complete`, `skipped_lines`, `unknown_exits`, `evidence`, `read_error`, and a method `as_json`) and the pure function `cycle_streak(lines, ...)` that takes the lines and the facts of an `AuditTail` (`skipped`, `files_read`, `exhausted`, `read_error`). The rules are sections 6.1 and 6.2 of ./source.md. Classification applies only to lines whose `kind` is `cycle` and returns `None` for a line whose `exit` is not exactly an `int` (a bool is rejected) or whose `dry_run` is not exactly a `bool`; the reducer counts each `None` into `skipped_lines`. Rules in order: a dry-run line is neutral; an exit in `ALERT_EXITS` is bad; exit 0 with reason `cycle_complete` is good; exit 0 with any other reason is neutral (amendment A-2, so a damaged or foreign exit-0 line can never clear an alert); exits 1, 2 and 75 are neutral; any other integer is neutral and counted in `unknown_exits`. The walk goes newest to oldest, skips neutral lines, stops at the first good line or at the third bad line; `count = min(run, 3)`; `alert = count >= STREAK_THRESHOLD`; `last_bad_reason` is the reason of the newest bad line when it is a key of `audit.REASONS`, else the fixed token `unknown_reason`, and null when `count` is 0. Evidence is chosen in this order: `complete` when the walk was decided, also when `read_error` is set (amendment A-3: a decided window wins over a read error); else `error` when `read_error` is set; else `missing` when `files_read` is empty; else `limited` when `exhausted`; else `short`; `window_complete` equals `evidence == "complete"`; an undecided window never raises the alert. Reducers do no I/O, read no clock and hold no state beyond constant tables. Add the tests to `tests/issue_watch/test_cycle.py` as one parametrized table. Dependents: none beyond the callers added in Task 3; `cycle.py` is imported by 24 files, and the change only adds names.

Acceptance criteria:
- Table tests cover every exit value of `audit.REASON_TABLE` and each rule above, including one case per exit-0 reason (`cycle_complete` good; `disabled`, `disabled_mid_cycle`, `not_enabled` and an unknown reason neutral), exits 1, 2 and 75 neutral, exit 99 neutral and counted in `unknown_exits`, a bool `exit` and a string `dry_run` counted in `skipped_lines`.
- The pin test asserts that `ALERT_EXITS` is a subset of the integers 1 to 7 and that every exit value found in `audit.REASON_TABLE` is one of 0, 1, 2, 3, 4, 5, 6, 7 and 75, so a new reason with a new exit fails until it is classified.
- The reducer rows of the edge-case matrix in section 4a of `.dev/issues/816/worker-spec/merged-requirements.md` pass as parametrized cases: E1 to E5, E8 to E14, E16 to E20 and E26 to E28 (for example exits 3, 4, 5 give count 3, alert and evidence complete; bad, bad, `cycle_complete` gives count 0; bad, 75, bad, 75, bad gives count 3; exits 3, 4, 5 then `not_enabled` still alerts; `.1` ending 4, 5 and the current file holding 3, 75, 75 gives count 3 and the alert); the rows that need the reader (E6, E7, E15, E21, E23) are covered by Task 1 and Task 4.
- Three bad lines followed by one `cycle_complete` give `alert` false, and a decided window keeps `evidence` `complete` when `read_error` is also set; two bad lines with `exhausted` true give `evidence` `limited`, `alert` false.
- `last_bad_reason` never carries text that is not a key of `audit.REASONS`; `as_json` holds only ints, bools and closed tokens, and holds `read_error` only when it is set.
- `uv run pytest tests/issue_watch/ -v` passes, including `test_module_boundaries.py` (no new import in `cycle.py`).
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md:63-75

````markdown
## Task 3: Wire the streak into status_report and update the JSON field test

Depends on: Task 2

Edit `status_report` in `src/superclaude/cli/issue_watch/cycle.py` (section 6.3 of ./source.md): keep its order (read the store first through `_read_store_doc`, so `StoreError` and exit 6 still win; age, counts, stale and retry exactly as today; the `healthy` computation untouched), then add one private function `_streak_for(audit)` that returns the default streak when `audit is None`, calls `audit.read_tail()` on the instance, feeds the lines and tail facts to `cycle_streak`, contains `OSError`, `ValueError` and `RecursionError` (and on one of them returns a streak with `evidence: "error"` and `read_error: "audit_unreadable"`) and has no blanket `except Exception`. Add one key `cycle_streak` with `cycle_streak.as_json()` to the returned dict. Rewrite the docstring of `status_report`, whose sentences "Reads `dispatch.json` and the `DISABLED` mtime and nothing else" and "`audit` is accepted for the fixed signature and not read" become false. The default for `audit is None`, and for a real `AuditLog` over a state directory with no audit file, is count 0, alert false, `last_bad_reason` null, `window_complete` false, `skipped_lines` 0, `unknown_exits` 0, `evidence` `missing`, and no `read_error` key. Update the existing test `test_status_json_has_exactly_the_design_fields` in `tests/issue_watch/test_cli.py` (line 893): add the one key `cycle_streak` to the key set at line 901 and its default value to the dict at line 911; no other key or value changes. Dependents of `status_report`: `status_command` in `src/superclaude/cli/issue_watch/cli.py` (call at lines 187 to 189) and the tests `test_status_retry_command_is_valid_for_each_status_and_pipeline__r23` and `test_status_retry_has_no_command_when_no_valid_prompt_is_kept__r23` in `tests/issue_watch/test_cli.py`, which call it with `None` and must keep passing.

Acceptance criteria:
- `status_report(store, None, now)` returns the default `cycle_streak`; the two `__r23` tests pass unchanged.
- With a real `AuditLog` over three bad `cycle` lines (exits 3, 5, 7, built with `audit.cycle_line` and written with `append`), `status_report` returns `cycle_streak.count == 3`, `alert == True` and `last_bad_reason` equal to the reason of the newest line, while `healthy` keeps its current meaning (age at most 900 seconds).
- A store that cannot be read still raises `StoreError` before the audit log is touched: the three exit-6 tests (`test_status_exits_6_for_a_missing_store`, `..._for_an_invalid_store`, `..._for_an_unreadable_store`) pass unchanged.
- An injected `PermissionError` on the audit read gives `evidence == "error"`, `read_error == "audit_unreadable"`, `alert == False` and no traceback; no exception other than `StoreError` leaves `status_report`.
- The updated `test_status_json_has_exactly_the_design_fields` passes and `uv run pytest tests/issue_watch/ -v` passes.
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md:76-90

````markdown
## Task 4: Change the status exit rule and text, and add the CLI tests

Depends on: Task 3

Edit `src/superclaude/cli/issue_watch/cli.py` (section 6.4 of ./source.md): the one exit line of `status_command` (line 197, `sys.exit(0 if report["healthy"] else _EXIT_UNHEALTHY)`) becomes exit `_EXIT_UNHEALTHY` when `not report["healthy"] or report["cycle_streak"]["alert"]`, else 0; exit 2 (config) and exit 6 (store, `_EXIT_STORE`) are untouched. In `_print_status` (line 152) print, after the `day cap used` line, the always-present line `bad cycles in a row: <count>` followed by ` (alert)` when the alert is set and ` [evidence: <code>]` when the evidence is not `complete`; it goes after `day cap used` so that the `startswith` test of the first three lines stays valid. Update the exact-text test `test_status_text_lists_stale_entries_and_the_retry_commands` in `tests/issue_watch/test_cli.py` (lines 950 to 973; amendment A-4, it is missing from the requirements' regression list) by inserting the line `bad cycles in a row: 0 [evidence: missing]` after `day cap used: 2`. Add CLI tests to `tests/issue_watch/test_cli.py` through `run_readonly` (line 153), writing the audit lines with `audit.AuditLog(config.state_dir).append(audit.cycle_line(...))` before the call, and extend the FR-021 test `test_status_leaves_every_mtime_unchanged_and_creates_no_audit_file__fr021` (line 1140) so that it also runs with an audit file present. Use the existing `LockHolder` and the `holder` fixture (lines 1250 to 1272) for the lock-free test and the `NOT_ROOT` marker (line 1223) where a file mode is used. Dependents: `_print_status` has one caller, `status_command`; `tests/issue_watch/test_no_text.py` runs `status` and `status --json` after real cycles and scans the outputs for canary text, so it must stay green (the new fields hold only ints, bools and closed tokens).

Acceptance criteria:
- Three `cycle` lines with exits 3, 5, 7 make `status` exit 1 and `status --json` print `cycle_streak.count == 3` and `alert == true` while `healthy` may be true; appending one `cycle_complete` exit-0 line makes it exit 0 again; the exit truth table (healthy and alert, 0 or 1; store unreadable, 6) is covered case by case.
- The text output contains `bad cycles in a row: 3 (alert)` for the alert case and the inserted line of the exact-text test; `test_status_is_unhealthy_when_no_cycle_ever_completed` (line 1090) passes unchanged, and so do the age and exit tests (lines 1078 to 1101).
- An audit file with mode 000 (skipped when `NOT_ROOT` fails, and also exercised by an injected `PermissionError`) gives no traceback and an exit decided by `healthy` and `alert` alone; a deeply nested JSON line in the audit log gives no traceback.
- An empty audit log with a healthy store exits 0 with `evidence` `missing`; an audit log with three bad lines and a store that never completed a cycle exits 1; an unreadable store with a readable audit log exits 6 (matrix rows E22, E24, E25 of section 4a of `.dev/issues/816/worker-spec/merged-requirements.md`).
- With the `once` lock held through `LockHolder`, `status` still succeeds, and the mtimes and sizes of every file in the state directory are unchanged after `status` with an audit file present; with no audit file, none is created.
- Two configurations with separate `state_dir` values give independent `cycle_streak` results through two `status --config` calls (acceptance criterion AC-22).
- `tests/issue_watch/test_no_text.py` passes unchanged, and `uv run pytest tests/issue_watch/ -v`, `make lint` and `uv run ruff format --check src/ tests/` pass.
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md:93-105

````markdown
## Task 5: Add the W6 shadow-run acceptance reducer

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/cycle.py` beside `slo_numbers` (section 7.1 of ./source.md, with amendment A-5): add a frozen dataclass `ShadowVerdict` (fields `result` with the values `pass`, `fail` or `inconclusive`; `coverage` and `mismatches` as dicts of counts; `codes` as a tuple drawn from the closed list `unknown_reason`, `stderr_fallback_seen`, `no_cron_log`, `empty_selection`, `truncated_coverage`) and the pure function `shadow_acceptance(lines, cron_lines, *, complete=True) -> ShadowVerdict`. Verdict rules in order: a `cycle` line whose `reason` is not a string or not a key of `audit.REASONS` gives `fail` with `unknown_reason` ("named reason" means every `cycle` line in the window carries such a reason); a cron-log line that parses as a JSON object with exactly the keys `kind`, `ts`, `host`, `exit`, `reason` (the shape `stderr_fallback` writes) gives `fail` with `stderr_fallback_seen`; `cron_lines is None` gives `inconclusive` with `no_cron_log`; no `cycle` line at all gives `inconclusive` with `empty_selection`; `complete` false gives `inconclusive` with `truncated_coverage`; otherwise `pass`. A fail outranks an inconclusive and an inconclusive is never turned into a pass. The reducer counts `cycle` lines whatever their `dry_run` value (the shadow run consists of dry-run cycles) and only reports the number of dry-run cycles in `coverage`; this differs from the streak reducer on purpose. Counts cover the audit lines, cycle lines, dry-run cycle lines, cron lines, cron fallback lines and other cron lines; the key names are chosen once and pinned by the tests. Other cron text is counted and never echoed; the output holds only counts and closed codes. There is no 24-hour minimum and no switch-on action. Add the new test file `tests/issue_watch/test_shadow_acceptance.py`. No production code reads the cron log; the runbook snippet of Task 7 does.

Acceptance criteria:
- A clean fixture (cycle lines with known reasons, a cron log with plain text lines) gives `pass`; a cycle line with a reason outside `audit.REASONS` gives `fail` with `unknown_reason`; a stderr-fallback JSON line in the cron lines gives `fail` with `stderr_fallback_seen`.
- `cron_lines=None`, an empty selection, and `complete=False` each give `inconclusive` with the matching code and never `pass`; a fail and an inconclusive present together give `fail`.
- Titles, bodies and stderr strings planted in the audit lines and in the cron lines never appear in the verdict (acceptance criterion AC-17), checked by scanning the repr of the verdict for the planted strings.
- Dry-run `cycle` lines are counted in the `cycle` coverage and in the dry-run count, and do not turn a pass into anything else by themselves.
- `uv run pytest tests/issue_watch/ -v` passes.
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md:108-119

````markdown
## Task 6: Update the watcher design document for the new behaviour

Depends on: Task 4, Task 5

Edit `docs/designs/issue-watcher.md` (section 10 of ./source.md lists the edits; line numbers were read on 2026-12-01): in the verb table the `status` row at line 121, keep the side-effect column "None" and make the exit column "0 healthy, 1 unhealthy (age above 900 s, no qualifying cycle, or three bad cycles in a row), 2 config invalid, 6 store unreadable"; in section 10.2 at line 733, replace "and reads nothing else" with the statement that `status` reads the tail of `audit.jsonl` (and `audit.jsonl.1` with the remaining budget), at most 256 KiB, with a plain `open(..., "rb")`, add the `cycle_streak` row to the field table (lines 737 to 746) and the classification table of exits (the rule table of Task 2 with the poller-cadence and level-triggered notes of FR-11 and FR-12); rewrite the sentence at line 127 ("`status` exit 1 is this design's choice ... it lets the FU-4 alert run `status` directly") to match the new exit rule; in the FU table change the FU-4 row at line 863 to "built: exit-code sink; transport left to the operator"; in section 10.3 (line 750) add one sentence that the SLO helper's input comes from the shared reader `AuditLog.read_tail`, and one sentence recording design constraint DC-1 (amendment A-6): the race argument of the reader needs a budget below `ROTATE_BYTES`, so the W12 caller, which will use a larger budget, must first add a handle-identity comparison or an equivalent guard; in the module table at line 230 and line 231 list `AuditLog.read_tail` and `AuditTail` for `audit.py` and `classify_cycle`, `cycle_streak` and `shadow_acceptance` for `cycle.py`. Cite symbols rather than line numbers in new text.

Acceptance criteria:
- The `status` row, section 10.2, the FU-4 row, the module table rows and the sentence at line 127 all agree with the code of Tasks 1 to 5 (acceptance criterion AC-16); a Grep of `docs/designs/issue-watcher.md` for "reads nothing else" finds nothing.
- Section 10.2 holds the `cycle_streak` field row and the classification table, and states that exit 1 now also means three bad cycles in a row, that exits 2 and 6 are unchanged, and that the rule is level-triggered with a poller cadence of at most one cycle period.
- Section 10.3 holds the shared-reader sentence and the DC-1 sentence.
- No sentence in the file says the alert sink is chosen beyond the exit code, and no new line number citation is introduced for code that moved in pull request 946 without being re-read.
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md:120-132

````markdown
## Task 7: Update the runbook for alerting, the shadow check and the exit list

Depends on: Task 4, Task 5

Edit `docs/designs/issue-watcher-setup.md` (the documentation list of section 10 of ./source.md, which follows section 5 of `.dev/issues/816/worker-spec/merged-requirements.md`, with FR-9, FR-12, FR-14, FR-17 and FR-19 of that file and its Appendix A). Section 12 "Alerting" (heading at line 546, the FU-4 bullet at line 558): delete the sentence "that rule is not built"; state both rules (the age rule and the three-bad-cycles rule), the classification of exit 0 (only `cycle_complete` is good), 1, 2 and 75 (neutral by default; exit 2 can mask a 3 or 4 of the same cycle, and the owner may add 2 to `ALERT_EXITS`), the rotation blind spot (only `.1` is read), the sentence of FR-12 that the poller must run `status` at least once per cycle period because a run cleared by one good cycle is not remembered, and the list of cycles the rule cannot see: not in `audit.jsonl` are exit 1 `cycle_crashed`, exit 2 from loading the config, exit 6 `state_dir_unwritable`, any `OSError` on rotate or append and a cycle killed mid-run; the store stamp is saved before the audit lines are appended, so an audit-only append failure can leave the age fresh; and the dispatcher-level non-runs of requirements FR-17, each named with the guard that covers it (the age rule, and the exit 1 of `run-all` when a child fails, `src/superclaude/cli/issue_watch/cli.py` lines 414 to 423; re-read the `dispatch.py` lines before citing them). Add the per-repository check of FR-14: under zero-setup `run-all`, run `superclaude issue-watch status --config <file>` for every `*.json` file in `<config dir>/issue-watch.d/` (not the sibling `<name>-approvers.txt` files), alert when any call exits non-zero, and say that a bare `status` checks only `~/.config/superclaude/issue-watch.json` and exits 2 when that file does not exist. Keep the existing one-liner at lines 550 to 552 and add the second form of FR-19 that passes the `status` text into the alert. Change line 554 "`status` reads only the local store" to "reads only local files". Section 10.4 (the paragraph at line 434): the exit list gains the three-bad-cycles condition for exit 1 and says that `status` now reads the audit log tail. FU-4 row at line 672: mark built and keep the sink as the operator's choice. Section 7 (line 186): add the W6 check and the definition of "named reason" with a snippet like the SLO snippet of section 10.5 (line 468) that reads the cron log and its `.1` file with plain stdlib text reading and a fixed cap on lines (amendment A-1) and calls `cycle.shadow_acceptance`; the text states no 24-hour minimum and no switch-on blocker, and leaves the existing shadow-run sentences otherwise unchanged. The text also records the owner answers: documented only for a cleared run (OQ-I1) and the runbook loop for several repositories (OQ-I2).

Acceptance criteria:
- Section 12 contains the two rules, the exit classification, the poller-cadence sentence, the list of unseen cycles with their guards, the per-repository loop with its file pattern and the bare-`status` sentence, and both forms of the one-liner; a Grep for "that rule is not built" finds nothing in the file (acceptance criteria AC-16, AC-22 and AC-23).
- Section 10.4 and the FU-4 rows are consistent with Task 6 and with the code, and line 554 no longer says the local store only.
- Section 7 holds the W6 snippet and the "named reason" definition; a Grep of the added text finds no statement of a 24-hour minimum and no "blocks switch-on".
- Every `dispatch.py` line number or runbook line number added is one the executor re-read in this checkout, or is marked UNVERIFIED in the text.
- `make test`, `make lint` and `uv run ruff format --check src/ tests/` pass after the whole plan.
````

## Coverage slice

| Requirement | Quote or source | Matched task | Method (ratio) |
|---|---|---|---|
| R-1 (source.md:108) | parsed id R-1 (cited at source.md:108 and :397) | none | none () |
| INF-002 (source.md:22) | `classify_cycle` and `cycle_streak` (W8), and `shadow_acceptance` (W6). They take lines and return values; they open nothing. | none | none (0.545) |
| INF-004 (source.md:25) | No new module, no new verb, no new exit code, no new lock, no state written. | Task 4 | containment (0.667) |
| INF-005 (source.md:43) | (4) No state is written and no lock is taken (design rule FR-021: `status` changes no file's mtime). | Task 4 | containment (0.6) |
| INF-008 (source.md:129) | A last piece with no trailing newline is skipped and not counted: it may be an append in flight (invariant W1). | Task 1 | containment (0.667) |
| INF-009 (source.md:131) | A current file that was not read from its start must never be joined with `.1`: that would create a gap, and a streak across a gap would be wrong. | none | none (0.538) |
| INF-018 (source.md:199) | is rewritten in the same change; it is false afterwards. | Task 1 | containment (0.6) |
| INF-030 (source.md:296) | the three exit-6 tests (`:1104`, `:1111`, `:1120`) | none | none (0.571) |
| INF-032 (source.md:321) | update `test_cli.py:893` and `:950` on purpose | Task 3 | containment (0.667) |
