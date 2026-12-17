# Reviewer brief 2 (qa lens)

## T1 card excerpt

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

### Recommendation (T1)
Escalate to Tier 2 as the rubric requires; have the reviewers audit (a) the three matcher misses against the plan text, (b) the dependency on the untracked requirements file, (c) whether Tasks 6 and 7 name every sentence the change makes false.

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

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

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:1-4

````markdown
# Architecture design: issue watcher W8 (alert after three bad cycles), the shared audit-log reader and W6

Grounding: index_state: fresh (checked_at 2026-12-01T09:29:25Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-816, access mcp); codegraph tools used: codegraph_status, codegraph_callers, codegraph_impact, codegraph_node (symbolsOnly). Every `file:line` below was re-read in this worktree at HEAD 2ca358630 on 2026-12-01 unless it is marked UNVERIFIED.
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:5-16

````markdown
## 0. Document control

| Field | Value |
|---|---|
| Command | `/sc:design .dev/issues/816/worker-spec/merged-requirements.md --type architecture --format spec --unattended --report-dir .dev/issues/816/worker-spec-design` |
| Input | `.dev/issues/816/worker-spec/merged-requirements.md` (the "requirements", 726 lines: FR-1 to FR-19, NFR-1 to NFR-7, AC-1 to AC-23, OQ-1 to OQ-9, OQ-I1 to I4, OQ-D1 to D5) |
| Status | Draft for owner review. Produced unattended: nothing here is approved, and no owner question is answered by it. |
| What this document is | An architecture and interface design. It names modules, signatures, data contracts, algorithms in prose and tables, failure behaviour, rollout order and test architecture. It contains no implementation code. |
| What it does not do | It changes no existing architecture. The existing exit-code precedence (`resolve_exit`), the closed reason table (`REASON_TABLE`) and the line builders (`cycle_line`) stay exactly as they are (requirements section 1.2). Where it proposes a change to existing text or tests, the change is listed in section 10 for a human to approve. |
| Nested work | None (the command has no nested invocations). |
| Independent review | Two reviews by a fresh `evidence-validator` agent that did not write the design (at most 3 are allowed). Review 1: FAIL, 2 blocking findings (an unreachable exit-1 rule, a miscounted budget cut) and 8 notes, all fixed. Review 2: PASS, 0 blocking findings, 2 notes, both fixed. Reports: `.dev/issues/816/worker-spec-design/review/citation-review.md`. Not covered by either review: the codegraph figures and the doc line numbers marked UNVERIFIED in section 14. |
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:17-28

````markdown
## 1. Summary of the design

`superclaude issue-watch status` gains one thing: it reads the tail of the audit log and tells whether the last three counted cycles all ended badly. The design adds three small pieces and changes two lines.

1. A **bounded tail reader** `AuditLog.read_tail(...)` in `audit.py`, next to the writer and the rotation constants that define the format. It reads at most 256 KiB, current file first and `audit.jsonl.1` second, read-only and lock-free, and returns parsed lines oldest first. It is the one place that knows how the log is laid out on disk.
2. **Pure reducers** in `cycle.py`, next to `status_report` and `slo_numbers`: `classify_cycle` and `cycle_streak` (W8), and `shadow_acceptance` (W6). They take lines and return values; they open nothing.
3. **One new key** `cycle_streak` in the `status_report` result, and **one changed line** in `status_command` so that exit 1 also means "three bad cycles in a row".

No new module, no new verb, no new exit code, no new lock, no state written. The alert sink is the existing exit code of `status`, consumed by the one-liner the runbook already shows (`docs/designs/issue-watcher-setup.md:550-552`).

Seven facts found while grounding the design are not in the requirements, or contradict them; they change tests, text or the basis of an owner question, and are carried in section 2 (G-1 to G-7).
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:29-40

````markdown
## 2. Findings from grounding (new facts the requirements do not state)

| # | Finding | Evidence | Consequence |
|---|---|---|---|
| G-1 | Two existing tests pin the exact text of `status`. `test_status_text_lists_stale_entries_and_the_retry_commands` compares the whole output to a literal (`tests/issue_watch/test_cli.py:950-973`), and `test_status_is_unhealthy_when_no_cycle_ever_completed` pins the first three lines with `startswith` (`:1090-1098`). The requirements' regression list (section 7) names only the JSON field test. | `test_cli.py:958-973`, `:1096-1098` | The mandatory text line (FR-7) breaks the first test wherever it goes, and breaks the second if it is placed among the first three lines. The design places the line after `day cap used` (section 6.4) so only the first test changes, and that change is one inserted line. Both tests belong in the regression list. |
| G-2 | `status_report` has exactly one production caller, `status_command`, and `slo_numbers` has none (tests only). | codegraph_callers `status_report`: `status_command` (def `cli.py:182`, call `cli.py:187-189`) plus two tests (defs `test_cli.py:995` and `:1023`); Grep of `src/` for `slo_numbers(` finds only the definition at `cycle.py:1659` | The new key and the new reader have a blast radius of one function and two test files; W12 can be wired later without touching `status`. A graph answer is a lead; the Grep confirms it for `src/`. |
| G-3 | Requirement FR-10 says the cron log is read "through the private helper" of `audit.py`. A runbook snippet (OQ-9) cannot call a private function cleanly. | requirements FR-10 and OQ-9; the helper is private by design (section 5.1) | The design keeps the helper private and has the W6 snippet read the cron log with plain stdlib (last N lines). Section 7.2 states it; section 10 (A-1) lists the one-sentence amendment to FR-10. |
| G-4 | The requirements' classification table lists exit 0 `cycle_complete` as good and the three planned-stop reasons as neutral, but says nothing about an exit-0 line whose reason is some other string. | requirements FR-4 table; `REASON_TABLE` cycle-kind exit-0 reasons are exactly `disabled`, `disabled_mid_cycle`, `not_enabled`, `cycle_complete` (`audit.py:26-110`); `_cycle_reason` returns only `stop_reason` or `cycle_complete` for exit 0 (`cycle.py:1421-1431`) | The set is closed for lines the writer produces, so an unknown exit-0 reason can only come from a damaged or foreign line. Design decision DD-4: such a line is neutral, so it can never clear an alert. |
| G-5 | A read error on one file does not say what happens when the other file already decides the window. The requirements' FR-8 covers only "undecided". | requirements FR-8, AC-12 | Design decision DD-7: a decided window wins (three intact bad lines are real evidence); `read_error` is still reported as a diagnostic. |
| G-6 | The requirements reject `cycle_id` de-duplication because "decision lines and `stderr_fallback` lines carry none" (FR-3, INV-006). That is false for decision lines: `cycle_id` is a required key of every line kind the writer produces (`_COMMON` is part of the required set of `cycle`, `decision` and `warning`), it is a non-null string, and it has the shape of 32 lowercase hex digits. Only `stderr_fallback` lines lack it, and they go to stderr, never into `audit.jsonl`. The writer produces three line kinds only: `cycle`, `decision`, `warning`; the kinds `entry` and `note` named in edge case E8 are reason kinds, not line kinds. | `audit.py:167-183` (`_COMMON`, `_KEYS`), `:191` (`cycle_id` is `str`, null not allowed), `:210` (`_CYCLE_ID_SHAPE`), `cycle.py:580` (`self.cycle_id = uuid4().hex`, one per cycle run), `audit.py:389-412` (`stderr_fallback` writes to stderr) | One of the three options of owner questions OQ-D1 and OQ-D2 was rejected on a false premise. Every `cycle` line carries a `cycle_id` that is unique to its cycle, so de-duplicating `cycle` lines by `cycle_id` is possible, needs no handle comparison and holds at any budget (switch S-3, section 9). The choice stays the owner's; the evidence changes. Also, exit-75 `cycle` lines do exist (the cycle runner writes one when another process holds the lock: `cycle.py:733-737`, ending in `_conclude(locked=False)`), so the neutral rule for 75 applies to real lines. |
| G-7 | Observation outside this change: the runbook says the audit log "accepts only the 59 names below", while the code's pin test counts 65 names. | `issue-watcher-setup.md:346`; `tests/issue_watch/test_audit.py` `test_reasons_pin_65_names__ac14_fr020_nfr006` (the test the requirements cite at line 226); `REASON_TABLE` read in full above | No effect on the design. The runbook section 10 is edited by this change anyway; the owner may want the count fixed in the same edit or filed separately. Not done here. |
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:41-48

````markdown
## 3. Context, goals and non-goals

**Goals (from the requirements, section 1).** (1) `status` exits non-zero after three counted cycles in a row ending in exit 3, 4, 5, 6 or 7, and exits clean after a later good cycle. (2) One reader serves W8, W6 and, later, W12. (3) The rule is defined for every exit in `REASON_TABLE` and for a log cut by rotation. (4) No state is written and no lock is taken (design rule FR-021: `status` changes no file's mtime).

**Non-goals.** An alert transport (mail, Slack, GitHub comment), a daemon, a scheduler, a marker file, a new exit code, a new verb, per-reason weighting or a time window, a change to `resolve_exit` / `REASON_TABLE` / `cycle_line`, and any W9 to W15 code except where the same reader seam serves them (W12 later). W9, W10, W11, W13, W14 and the full W15 rewrite are scheduled, not designed, here (section 11).

**Quality attributes, in priority order.** Correctness of the alert over cleverness; read-only and lock-free behaviour (a `status` call must never disturb the writer); bounded cost (bytes and memory fixed by one constant); tolerance of damaged input (no input can raise out of `status`); testability without a `state_dir` (pure reducers).
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:49-109

````markdown
## 4. Architecture overview

### 4.1 Components and boundaries

```
                          cron / monitor / operator
                                     |
                                     v
  cli.py   status_command  ---------------------------------------------+
     |        (exit decision, text and JSON printing)                    |
     | FileStore(state_dir), AuditLog(state_dir), now                    |
     v                                                                   |
  cycle.py status_report(store, audit, now)                              |
     |   1. _read_store_doc(store)      -> StoreError -> exit 6 (first)  |
     |   2. age, counts, stale, retry   (unchanged)                      |
     |   3. _streak_for(audit)          (new, contains every exception)  |
     |         |                                                         |
     |         |  audit.read_tail()  ---------> audit.py                 |
     |         |                                AuditLog.read_tail       |
     |         |                                  -> _tail_raw_lines     |
     |         |                                  -> AuditTail(lines,    |
     |         |                                     skipped, files_read,|
     |         |                                     exhausted,          |
     |         |                                     read_error)         |
     |         v                                                         |
     |      cycle_streak(lines, skipped=..., ...) -> CycleStreak          |
     |            uses classify_cycle (table + ALERT_EXITS)              |
     |   4. report["cycle_streak"] = streak.as_json()                    |
     v                                                                   |
  report dict  ----------------------------------------------------------+
     exit 1 if (not healthy) or cycle_streak.alert, else 0
```

| Component | Owns | Must not |
|---|---|---|
| `audit.py` (`AuditLog`, `AuditTail`, `STATUS_TAIL_BYTES`) | The on-disk format of the log and its rotation, and the only code that opens the log for reading | Take a lock, create, rename or truncate a file, call `append` or `rotate_if_needed`, import anything but the stdlib (`tests/issue_watch/test_module_boundaries.py:55` gives `audit` an empty rule; stdlib is allowed, `:197`) |
| `cycle.py` (`classify_cycle`, `cycle_streak`, `shadow_acceptance`, `status_report`) | Meaning: which line is good, bad or neutral, when the window is decided, what the report says | Do I/O in a reducer (NFR-5), read a clock, hold global state beyond constant tables |
| `cli.py` (`status_command`, `_print_status`) | The exit decision and the text form | Compute the streak or look inside the log |

The split follows the existing seams: the format owner is the writer's module, the meaning lives next to `status_report` and `slo_numbers`, and `cycle` already may import `audit` (`test_module_boundaries.py:67-71`), so no import rule changes (NFR-6).

### 4.2 Data flow of one `status` call

1. `status_command` loads the config (`cli.py:184`) and calls `status_report` with a real `AuditLog` (`cli.py:187-189`).
2. `status_report` reads the store first. A `StoreError` leaves the function before the log is touched, so exit 6 wins over the alert with no extra branch (FR-7; `cli.py:190-192` catches only `StoreError`).
3. It then calls `audit.read_tail()` on the instance. In `status_report` the parameter named `audit` shadows the module (`cycle.py:1562-1564`), so the call must be the instance method and not a module function.
4. The reducer walks the lines newest to oldest and returns a `CycleStreak`; `status_report` puts `streak.as_json()` under `cycle_streak`.
5. `status_command` exits 1 when `not healthy or cycle_streak.alert`.

### 4.3 Writer-side facts the reader relies on (invariants W1 to W5)

| ID | Invariant | Source |
|---|---|---|
| W1 | One audit line is written by one `os.write` on an `O_APPEND` fd, ASCII, newline-terminated (`_encode`) | `audit.py:126-147` |
| W2 | A `cycle` line always has a bool `dry_run`, an int `exit` and a `reason` that is a key of `REASONS` (the builder validates it) | `audit.py:269-293`, `:300-327` |
| W3 | Within one cycle, decision and other lines are appended first and the `cycle` line last | `cycle.py:1433` (`_conclude`: "decision lines, then the cycle line"), `cycle.py:1454-1459` |
| W4 | Rotation runs only with the lock held and only at 5 MiB or more: `.3`→`.4`, `.2`→`.3`, `.1`→`.2`, current→`.1` | `audit.py:114`, `:149-164` |
| W5 | The store stamp `last_completed` is saved before the audit lines are appended | `cycle.py:1395-1400` before `:1454-1459` |

W1 and W3 give "file order is time order" and "a torn line is normally the last line" (a short write followed by a later append can glue one mid-file, `audit.py:146-147`; the skip logic counts and passes over it). W4 gives "the log never holds a window older than five files of 5 MiB". W5 is the reason the age rule cannot stand in for the audit evidence (requirements R-1).
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:110-155

````markdown
## 5. The tail reader (`audit.py`)

### 5.1 Interface

Names and shapes follow requirements section 4. The helper is private on purpose (G-3).

| Item | Shape | Notes |
|---|---|---|
| `STATUS_TAIL_BYTES` | `256 * 1024`, module constant | A pin test asserts it is below `ROTATE_BYTES` (`audit.py:114`, 5 MiB). Unmeasured; tuned after the FU-1 live numbers |
| `AuditTail` | frozen dataclass: `lines: tuple[dict, ...]` (oldest first), `skipped: int`, `files_read: tuple[str, ...]`, `exhausted: bool`, `read_error: str \| None` | `files_read` lists the basenames of files from which at least one byte was read, oldest file first (for example `("audit.jsonl.1", "audit.jsonl")`). So `files_read == ()` means "no audit evidence at all" (absent or empty). `skipped` counts damaged complete lines only, never the partial first line of a budget cut (DD-13) |
| `AuditLog.read_tail` | `(self, *, budget_bytes: int = STATUS_TAIL_BYTES) -> AuditTail` | A method on the instance, because `status_report`'s parameter `audit` shadows the module. Uses `self.path`; the constructor creates nothing (`audit.py:134-136`) |
| `_tail_raw_lines` | private `(handle, size, budget) -> _Slice` | `_Slice` is a private named tuple: `(lines: list[bytes], consumed: int, reached_start: bool, dropped_first: bool)`. No JSON here, so the same helper can serve raw text files in tests. The name is illustrative |

### 5.2 Algorithm (prose, one call)

1. Open `audit.jsonl` for binary read. `FileNotFoundError` means "no current file" and is not an error. Any other `OSError` sets `read_error = "audit_unreadable"` and ends the call with no lines (the older file is never read without its newer neighbour, see the contiguity rule below).
2. Take the size from the open handle (`os.fstat` on its descriptor), never from the path.
3. Let `R` be the remaining budget (initially `budget_bytes`). Read the last `n = min(size, R)` bytes: seek to `start = size - n`, read `n` bytes. `consumed = len(data)`.
4. If `start > 0`, the first byte of the window is the one look-behind byte, and it is charged to the budget. If it is `\n`, the first line starts at the second byte and nothing is dropped. If it is not, the first line is partial: drop it up to and including the first `\n` in the window and set `dropped_first`. The drop is not counted as skipped: it is an effect of the budget, already visible as `exhausted`, and counting it would put a non-zero `skipped` on every log larger than the budget (DD-13). A window with no `\n` at all is one partial line: it yields no lines and is not counted either (this is the "single line longer than the budget" case, skipped without buffering more than the budget).
5. Split the remaining bytes on `\n`. Every piece followed by a newline is a complete line. A last piece with no trailing newline is skipped and not counted: it may be an append in flight (invariant W1).
6. For each complete line: decode as ASCII (a `UnicodeError` counts one skipped line), parse JSON (`ValueError` and `RecursionError` count one skipped line), require a JSON object with a string `kind` (else one skipped line). Lines with any `kind` are returned, including kinds this feature does not use; the reducer ignores what it does not know.
7. **Contiguity rule.** Only when the current file was read from its start (`reached_start`; a missing current file counts as read from its start, because nothing newer exists) and budget remains (`R - consumed > 0`) open `audit.jsonl.1` while the first handle is still open, and repeat steps 2 to 6 with the remaining budget. `FileNotFoundError` is "no older file". Another `OSError` keeps the lines already read, sets `read_error`, and stops. A current file that was not read from its start must never be joined with `.1`: that would create a gap, and a streak across a gap would be wrong.
8. The lines of `.1` come first, then the lines of the current file. Files `.2` to `.4` are never opened for W8 (requirements OQ-6; with a 5 MiB rotation, three cycles cannot span three files).
9. `exhausted` is true when the budget stopped the reader before the start of a file it was allowed to read: the current file was not read from its start; or the current file was read from its start but no budget was left to try `.1` (a conservative answer that costs one rare "limited" instead of "short"); or `.1` was not read from its start. It is false when both files were read to their start, or when `.1` does not exist.

Memory is bounded by `budget_bytes` plus the parsed lines. Total bytes read are bounded by `budget_bytes` across both files, and at most two files are opened and no call retries.

### 5.3 What the reader is not allowed to do (NFR-1, NFR-2)

It opens with plain read-only open and never `O_CREAT`, never `append`, never `rotate_if_needed` (documented "call only with the lock held", `audit.py:150`), never a lock, never a `stat` on a path for sizing, and never any write or `utime`. `AuditLog.append` opens with `O_CREAT` (`audit.py:141`), which is why a reader built on it would create `audit.jsonl` as a side effect of `status`; that is the reason the reader is a separate method and not a mode of `append`.

### 5.4 Race analysis (one reader, one writer, no lock)

| Case | What happens | Why it is safe |
|---|---|---|
| Append in flight | The last line has no newline yet, or the file grew after `fstat` | A final line without a newline is skipped uncounted; bytes after `fstat` are not read because the window ends at `size` |
| Rotation before the first open | The reader sees a new small current file (or none) and the old file as `.1` | The two files are still contiguous in time; a missing current file is "no newer file" and `.1` is read with the whole budget |
| Rotation after the current file was opened | The open handle now refers to the file that is also named `.1` | Rotation renames a file that was already 5 MiB or more when the next locked cycle started (W4), and the budget is below 5 MiB. A handle that sized the file before the rename therefore saw at least 5 MiB, filled the whole budget and left none for `.1`. The path is never re-read. The exception is a file that grew past 5 MiB between the size read and the rename (next row) |
| A reader paused so long that the file grows past 5 MiB and rotates after it sized a small file (counterexample of the dissenting advocate, requirements OQ-D1) | The reader may then open the same inode as `.1` and join old and new lines | Residual. The design keeps both handles open at once so that one comparison of `(st_dev, st_ino)` is a three-line addition (section 9, switches S-1 and S-3). Whether to add either is the owner's answer to OQ-D1 and OQ-D2 |
| Two rotations during one call | Not possible: rotation needs a whole cycle holding the lock | n/a |
| A directory, FIFO or device at the path | A directory raises `IsADirectoryError` (an `OSError`, contained). A FIFO would block `open` | Accepted: `state_dir` is owner-controlled and created 0600; noted in section 14 as a ceiling, not handled |

### 5.5 Failure containment

The reader contains `OSError` on open and read (becomes `read_error`), and `UnicodeError`, `ValueError` and `RecursionError` per line (become `skipped`). It adds no blanket `except Exception`: an unexpected programming error should surface as a traceback and exit 1 (loud, caught by tests), not be turned into a silent "evidence: error" that hides the bug.
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:156-216

````markdown
## 6. The reducers and the integration (`cycle.py`, `cli.py`)

### 6.1 Classification

`classify_cycle(line) -> "bad" | "good" | "neutral" | None` takes only lines whose `kind` is `cycle`. It returns `None` when the line is malformed: `exit` is not exactly an `int` (a `bool` is rejected, E18), or `dry_run` is not exactly a `bool` (a string `"false"` is rejected, E20). The reducer counts each `None` into `skipped_lines`. Rules, in order:

| Order | Condition | Class |
|---|---|---|
| 1 | `dry_run is True` | neutral (a dry run neither raises nor clears; OQ-3) |
| 2 | `exit` is in `ALERT_EXITS` | bad |
| 3 | `exit == 0` and `reason == "cycle_complete"` | good |
| 4 | `exit == 0` and any other reason | neutral (DD-4) |
| 5 | `exit` is 1, 2 or 75 | neutral |
| 6 | any other integer | neutral, and counted in `unknown_exits` |

`ALERT_EXITS = frozenset({3, 4, 5, 6, 7})` is the default bad set (requirements FR-4). Pin tests assert that `ALERT_EXITS` is a subset of `{1, 2, 3, 4, 5, 6, 7}` and that every exit value found in `audit.REASON_TABLE` is one of `{0, 1, 2, 3, 4, 5, 6, 7, 75}` (AC-13), so adding a reason with a new exit fails a test until it is classified. Exit 1 never appears on an `audit.jsonl` line: `cycle_crashed` is written by `stderr_fallback` only (`cli.py:134`) and `resolve_exit` never returns 1 (`cycle.py:493-504`). Rule 5 keeps the row so that the pin test covers every exit value of `REASON_TABLE`; for audit lines it is unreachable. A run of crashed `once` cycles is therefore invisible to W8, and only the 900 s age rule can catch it, because the stamp is written only on exit 0 (`cycle.py:1395-1396`). The rule keys on `exit`, because `resolve_exit` folds all conditions of a cycle into one exit by the precedence 2, 6, 7, 5, 3, 4, and 75 only when it stands alone (`cycle.py:493-504`). It reads `reason` only to split exit 0.

### 6.2 The walk and the evidence code

`cycle_streak(lines, *, tail facts) -> CycleStreak` is a pure function. One pass classifies every `cycle` line (and counts malformed and unknown-exit lines); a second pass walks the classified lines from newest to oldest:

- a neutral line is passed over;
- a good line ends the walk (decided);
- a bad line adds one to `run`; the first bad line met supplies `last_bad_reason`; at `run == 3` the walk ends (decided).

`count = min(run, 3)` ("3 means 3 or more": an uncapped count would depend on how much log the budget covered). `alert = count >= STREAK_THRESHOLD` with `STREAK_THRESHOLD = 3`. There is no time window: "in a row" means "with no completed cycle in between"; the age rule (900 s) is the only time guard.

`evidence` is chosen in this order, and `window_complete` equals `evidence == "complete"`:

| Order | Condition | evidence |
|---|---|---|
| 1 | The walk was decided | `complete` (also when `read_error` is set: DD-7) |
| 2 | `read_error` is set | `error` |
| 3 | `files_read` is empty (no file, or only empty files) | `missing` |
| 4 | `exhausted` is true | `limited` |
| 5 | otherwise | `short` (everything the reader is allowed to read was read, and it was not enough) |

An undecided window never raises the alert. A log cut by rotation therefore never invents an alert and never hides one that the visible lines already prove.

### 6.3 Integration into `status_report`

`status_report` keeps its order: read the store first (so `StoreError`, exit 6, wins), compute age, counts, stale and retry exactly as today, then compute the streak, then add one key. A small private function (`_streak_for`) does three things: returns the default streak when `audit is None` (existing tests pass `None`, for example the call at `test_cli.py:1031`); calls `audit.read_tail()`; and calls the reducer. It contains `OSError`, `ValueError` and `RecursionError` and, on one of them, returns a streak with `evidence: "error"` and `read_error: "audit_unreadable"`. The `healthy` computation at `cycle.py:1627` is untouched.

The docstring of `status_report` ("Reads `dispatch.json` and the `DISABLED` mtime and nothing else ... `audit` is accepted for the fixed signature and not read") is rewritten in the same change; it is false afterwards.

### 6.4 The exit decision, the JSON and the text

**JSON.** One additive key, `cycle_streak`, an object with `count` (0 to 3), `alert` (bool, never null), `last_bad_reason` (a key of `audit.REASONS`, else the fixed token `unknown_reason`, else null when `count == 0`), `window_complete` (bool), `skipped_lines` (int), `unknown_exits` (int), `evidence` (one of the five codes) and, only when an error occurred, `read_error` (`"audit_unreadable"`). Only ints, bools and closed tokens: no issue text ever enters the report (NFR-7; the existing promise at `cycle.py:1580`). The default for `audit is None` is `{count 0, alert false, last_bad_reason null, window_complete false, skipped_lines 0, unknown_exits 0, evidence "missing"}`.

**Exit.** `status_command` changes one line, `cli.py:197`: exit `_EXIT_UNHEALTHY` (1, `cli.py:36`) when `not healthy or cycle_streak.alert`, else 0. Exit 2 (config) and exit 6 (store, `cli.py:39`, `:190-192`) are untouched, and 6 keeps precedence by call order.

| healthy | alert | store readable | exit |
|---|---|---|---|
| true | false | yes | 0 |
| false | false | yes | 1 |
| true | true | yes | 1 |
| false | true | yes | 1 |
| any | any | no | 6 |

**Text.** `_print_status` (`cli.py:152`) always prints `bad cycles in a row: <count>`, followed by ` (alert)` when set and ` [evidence: <code>]` when the evidence is not `complete`. The line is mandatory because the first line of the text says `healthy: yes` while the exit can be 1. It goes **after the `day cap used` line**, so the existing `startswith` test (G-1, `test_cli.py:1096-1098`) keeps passing and the exact-text test needs exactly one inserted line (`bad cycles in a row: 0 [evidence: missing]` in its fixture, which has no audit file).
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:217-243

````markdown
## 7. W6 shadow-run acceptance reducer

### 7.1 Interface and verdict logic

`shadow_acceptance(lines, cron_lines, *, complete=True) -> ShadowVerdict`, pure, in `cycle.py` beside `slo_numbers`. Two small additions to the requirements' signature are needed (listed in section 10, A-5): `cron_lines` may be `None` (no cron log was supplied) and `complete` says whether every audit source was read to the point the caller needs (the caller derives it as `not tail.exhausted and tail.read_error is None` for each source).

`ShadowVerdict` (frozen): `result` (`pass`, `fail` or `inconclusive`), `coverage` (counts: audit lines, cycle lines, dry-run cycle lines, cron lines, cron fallback lines, other cron lines), `mismatches` (counts: unknown reason, stderr fallback), `codes` (a tuple drawn from a closed list: `unknown_reason`, `stderr_fallback_seen`, `no_cron_log`, `empty_selection`, `truncated_coverage`).

| Order | Condition | Result and code |
|---|---|---|
| 1 | A `cycle` line has a `reason` that is not a key of `audit.REASONS`, or one that is not a string | `fail`, `unknown_reason` |
| 2 | A cron line parses as a JSON object with exactly the keys `kind`, `ts`, `host`, `exit`, `reason` (the shape written by `stderr_fallback`, `audit.py:389-412`) | `fail`, `stderr_fallback_seen` |
| 3 | `cron_lines is None` | `inconclusive`, `no_cron_log` |
| 4 | No `cycle` line at all | `inconclusive`, `empty_selection` |
| 5 | `complete` is false | `inconclusive`, `truncated_coverage` |
| 6 | otherwise | `pass` |

A fail outranks an inconclusive, and an inconclusive is never turned into a pass. "Named reason" has the one meaning of requirements FR-10: every `cycle` line in the window carries a reason that is a key of `audit.REASONS` (`audit.py:112`).

**W6 deliberately differs from W8 on dry runs.** The shadow run consists of dry-run cycles, so the W6 reducer counts `cycle` lines whatever their `dry_run` value and only reports the number of dry-run cycles in `coverage`. W8 treats dry-run lines as neutral (section 6.1). The two reducers share the reader and nothing else.

Other cron text is counted and never echoed. The output holds counts and closed codes only (NFR-7, AC-17). There is no 24-hour minimum and no switch-on action: the wording rule of the #814 comment. UNVERIFIED: that comment was not read by the requirements' authors, and was not read here either; the wording comes from the requirements.

### 7.2 The cron log stays outside the reader

The audit log is the watcher's own format; the cron log is an operator's mixed-text file whose name the watcher does not know. The design therefore keeps the private raw-line helper private (G-3) and has the runbook snippet of section 7 of the runbook (OQ-9) read the cron log and its `.1` file with plain stdlib text reading and a fixed cap on lines, then call `shadow_acceptance`. The snippet is documentation, not shipped code, like the SLO snippet at runbook section 10 (the `print(cycle.slo_numbers(...))` line, `issue-watcher-setup.md:468`). If the owner prefers one reader for both, promoting the helper to a public `tail_lines(path, budget)` is a rename with no change in behaviour.
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:244-263

````markdown
## 8. Design decisions

| ID | Decision | Alternatives rejected, and why |
|---|---|---|
| DD-1 | The reader is a method of `AuditLog` in `audit.py`; reducers go in `cycle.py`. No new module. | A new `status_log.py`: `test_package_has_exactly_the_designed_modules` (`test_module_boundaries.py:263-269`) fails until section 5.3 of the watcher design (`docs/designs/issue-watcher.md`) changes, and every extra module needs a new import rule. |
| DD-2 | The reader returns parsed dicts (oldest first), the input shape of `slo_numbers(lines, doc, now)` (`cycle.py:1659`). | Returning raw bytes: every consumer would parse and tolerate damage itself. |
| DD-3 | `.1` is read on every call while budget remains, not "only when needed". | A conditional second read needs the reader to know the answer of the reducer; it makes the reader depend on W8's rule and breaks the sharing with W6 and W12. |
| DD-4 | An exit-0 line whose reason is not `cycle_complete` is neutral. | Good by default: a damaged or foreign exit-0 line could clear a real alert. |
| DD-5 | The rule keys on `exit`, with `reason` read only to split exit 0. | Keying on `reason`: a cycle logs only the winner of `resolve_exit`, so reasons that lost the precedence are not on the line; recovering them needs decision lines and a second reader. Consequence: exit 2 can mask a 3 or 4 (requirements FR-15), which owner question OQ-2 settles through one constant. |
| DD-6 | The alert is level-triggered and stateless: rebuilt from the log on every call, nothing stored. | A store latch: a new field in `dispatch.json`, a writer change and a clear command; it also ends the read-only property of `status` (FR-021). A marker file: the same. |
| DD-7 | A decided window wins over a read error on the other file. | Error wins: three intact bad lines would be hidden by an unrelated unreadable `.1`. |
| DD-8 | No blanket `except Exception` in the reader or in `_streak_for`. | A silent catch-all would hide programming errors as "evidence: error". |
| DD-9 | `count` is capped at 3. | Uncapped: the number would depend on how much log the budget covered, so two hosts would disagree. |
| DD-10 | One nested key `cycle_streak` in the report. | Flat keys: five new top-level keys in the exact-field-set test. |
| DD-11 | One byte budget, one constant, no configuration. | A config knob: the config schema and its validation grow for a number nobody has measured yet. |
| DD-12 | Both file handles stay open together. | Closing the first before opening `.1`: the identity comparison of switch S-1 would then need a restructure. |
| DD-13 | The partial first line of a budget cut is dropped and not counted in `skipped`. | Counting it (requirements FR-2, AC-8): `skipped_lines` would be at least 1 on every call once the log exceeds 256 KiB, which destroys its meaning as a damage diagnostic and breaks the switch point of OQ-I4 (b) (`skipped_lines > 0` in the exit predicate). The same fact is already reported by `exhausted` and the `limited` evidence code. |

**Design constraint DC-1 (for W12).** The race analysis of section 5.4 relies on `budget_bytes < ROTATE_BYTES`. W12 will call `read_tail` with a larger budget for a seven-day window, and then that argument no longer holds. Whoever builds W12 must add the handle-identity comparison (switch S-1) first. This is a real cost of answering OQ-D1 with (a) and is an input to that question, not an answer to it. G-6 shows a second way to remove it for W8: de-duplicating `cycle` lines by `cycle_id` (switch S-3) holds at any budget. `slo_numbers` also reads decision lines, so W12 would still need S-1 or a different guard.
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:264-285

````markdown
## 9. Owner decisions mapped to the smallest change (switch points)

Nothing here is decided. Each row shows where an answer lands in the design, so that no answer needs a redesign. "Interim default" is the form the requirements carry.

| Question | Interim default | Switch point (smallest change) | Also changes |
|---|---|---|---|
| OQ-1 alert sink | exit code only | None. Any later sink wraps `status --json` outside the package | Runbook text only |
| OQ-2 exits 1 and 2 | neutral | S-2: add 2 to `ALERT_EXITS` (one constant, classification rule 2 precedes rule 5). Adding 1 would change nothing: no exit-1 line reaches `audit.jsonl` (section 6.1) | AC-5, FR-4 table row, runbook |
| OQ-3 dry runs | excluded | Delete classification rule 1 (section 6.1) | AC-20, E16, E17 |
| OQ-4, OQ-5 | 75 neutral; idle cycle good | Rows of the classification table | Tests E9, E10 |
| OQ-6 rotation window | `.1` only | A loop over `.1` to `.N` in `read_tail` (contiguity rule unchanged) | NFR-3 wording |
| OQ-7, OQ-8, OQ-9 | one change; W12 later; snippet | Scheduling and docs (section 11) | None in code |
| OQ-I1 recent run stays visible | (a) document only | (b): one more pure function over the classified list, giving `recent_run_cycles_ago`; no reader change, no write. (c): an extra term in the exit line and a count. (d): outside this design (new state and a new verb) | AC-21 for (b) |
| OQ-I2 N repositories | (a) runbook loop | (a): none in code. (b): a new `status --config-dir` mode that loops `_load_config` and `status_report` per generated config (a separate issue) | Runbook section 12 |
| OQ-I3 dispatcher-level non-runs | (a) document | (b): a new reducer over dispatcher evidence, reusing the private raw-line helper | Runbook |
| OQ-I4 damaged lines | (a) never change exit | (b): add `skipped_lines > 0` to the exit predicate | FR-18, AC-8 |
| OQ-D1 identity check (S-1) | (a) none | (b): after opening `.1`, compare `(st_dev, st_ino)` of the two fstat results; on a match do not read `.1` and set `exhausted`. With a decided window the evidence stays `complete`, so AC-7 (b) must use an undecided fixture | FR-3, AC-7; and DC-1 |
| OQ-D2 duplicate lines | none | S-3: de-duplicate `cycle` lines by `cycle_id` in the reducer (one set of strings, at most one entry per cycle line in the window; every `cycle` line carries one, G-6), or S-1. The requirements rejected `cycle_id` on a premise that G-6 shows to be false | FR-3, AC-7 |
| OQ-D3 exit predicate | `not healthy or alert` | An extra term in the one exit line | AC-12 |
| OQ-D4 unreadable log | exit by `healthy` and `alert` | (b): exit predicate gains `or evidence == "error"` | FR-8, AC-12, E23 |
| OQ-D5 field name of the unreadable state | `read_error` inside `cycle_streak` | One key name in `as_json` | AC-12 |
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:286-312

````markdown
## 10. Changes that need a human's approval

This design changes nothing itself. Applying it means editing the following; none of it is done.

**Code (by the order of work in requirements section 1.2).**

1. `audit.py`: `STATUS_TAIL_BYTES`, `AuditTail`, `AuditLog.read_tail`, the private slice helper.
2. `cycle.py`: `STREAK_THRESHOLD`, `ALERT_EXITS`, `classify_cycle`, `CycleStreak`, `cycle_streak`, `ShadowVerdict`, `shadow_acceptance`, `_streak_for`, the added key and the rewritten docstring of `status_report`.
3. `cli.py`: the exit line at `cli.py:197` and one line in `_print_status` (`cli.py:152`).

**Existing tests that must change on purpose.** `test_status_json_has_exactly_the_design_fields` (`test_cli.py:893`; the key set at `:901` and the dict at `:911`) and `test_status_text_lists_stale_entries_and_the_retry_commands` (`test_cli.py:950-973`, one inserted line; this one is missing from the requirements' regression list). Tests that must keep passing unchanged: `test_status_is_unhealthy_when_no_cycle_ever_completed` (`:1090`), the three exit-6 tests (`:1104`, `:1111`, `:1120`), `test_status_leaves_every_mtime_unchanged_and_creates_no_audit_file__fr021` (`:1140`), `test_reasons_pin_65_names__ac14_fr020_nfr006` in `test_audit.py`, and `test_module_boundaries.py`.

**Documentation (same change).** As requirements section 5: `issue-watcher.md` (the status row at 121, 10.2 at 733, the FU-4 row at 863, line 127, 10.3), `issue-watcher-setup.md` (section 12 at 546 to 558, the FU-4 row at 672, section 7 at 186, line 554, section 10's exit list at 434).

**Amendments to the requirements that this design needs** (for the requirements' owner to accept or refuse):

| ID | Amendment |
|---|---|
| A-1 | FR-10: the cron log is read by the runbook snippet, not through the private helper (G-3) |
| A-2 | FR-4: add the row "exit 0, any other reason: neutral" (G-4, DD-4) |
| A-3 | FR-8: add "a decided window wins over a read error" (G-5, DD-7) |
| A-4 | Section 7 regression surface: add `test_cli.py:950` (G-1) |
| A-5 | FR-10 signature: `cron_lines` may be `None`, and a keyword `complete` (section 7.1) |
| A-6 | NFR-3 and OQ-D1: record DC-1 (W12 needs the identity comparison or an equivalent guard) |
| A-7 | FR-3, OQ-D2 and edge case E8: correct the `cycle_id` premise and the line kinds (G-6) |
| A-8 | FR-2 and AC-8: the partial first line of a budget cut is dropped but not counted in `skipped_lines` (DD-13) |
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:313-340

````markdown
## 11. Rollout, order of work and follow-up scheduling

### 11.1 Order of work (each step leaves `uv run pytest tests/issue_watch/ -v` green)

| Step | Content | Gate before the next step |
|---|---|---|
| 1 | `audit.py`: `AuditTail`, `read_tail`, private slice helper, `STATUS_TAIL_BYTES`; `test_audit_reader.py` | reader tests and the 65-name pin pass; no existing test changes |
| 2 | `cycle.py`: `classify_cycle`, `cycle_streak`, `CycleStreak`; the table-driven tests | the exit pin test (AC-13) and the E1 to E28 table pass |
| 3 | `status_report` key and docstring; `cli.py` exit line and text line; update `test_cli.py:893` and `:950` on purpose | AC-1, AC-2, AC-10, AC-11 and the exit-6 tests pass; FR-021 test passes |
| 4 | W6: `shadow_acceptance`, `ShadowVerdict`, `test_shadow_acceptance.py`, the runbook snippet text | AC-15 and AC-17 pass |
| 5 | Documentation of requirements section 5, including runbook section 12 (the per-repository loop of FR-14 and the cadence sentence of FR-12) | AC-16, AC-22, AC-23 |

Gates before any merge: `uv run pytest tests/issue_watch/ -v`, `make test`, `make lint`, `uv run ruff format --check src/ tests/`. The code, docs and tests ship in one change (requirements OQ-7); pull requests go through `/sc:pr-submit --monitor 3` as the repository rules say. Nothing in this design pushes, comments or posts.

### 11.2 Items not built by this design (scheduled, with how each trigger is observed)

`status` exposes neither call counts nor the store size, so each follow-up issue must say how its own trigger is observed (requirements A-011).

| Item | Trigger | How the trigger can be observed today | Seam it uses |
|---|---|---|---|
| W9 ETag reads (FU-5) | call budget under pressure, with live numbers | `gh_calls` is a required key of every `cycle` line (`audit.py:172`) and exit 5 marks rate limiting; a reducer over `read_tail` lines can report both | The reader |
| W10 permission mode (FU-6) | a live Orca session; before a second approver | live test only | none |
| W11 one launch retry (FU-8) | FU-1 confirms the retry command | `launch.py:76` marks the operation-id key paths `[PROPOSAL, UNVERIFIED]`; `retry_argv` is at `launch.py:169`; the unknown-launch entries are in `status`'s `retry` list | none; a retry must never create a second session |
| W12 SLO caller (FU-10) | seven days live | `slo_numbers` (`cycle.py:1659`) has no production caller (G-2) | `read_tail` with a larger budget; see DC-1 |
| W13 store size bound (FU-11) | `dispatch.json` above 1 MiB | an operator `stat` of the file; no field exists. `reset_entry` (`record.py:741`; the analysis file's line 706 is stale) is the operator reset, and `rearm` (`record.py:758`, called at `cycle.py:1061`) also changes entries, so a pruning rule must be checked against both | none |
| W14 local-disk allow-list (FU-12) | per-host facts gathered | the deny-list `NETWORK_FS_TYPES` already exists (`cycle.py:50`) | none |
| W15 full runbook rewrite | after the live tests | live tests | the section-12 part ships here |
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:341-357

````markdown
## 12. Test architecture

**Fixtures.** Lines are built with the writer's own builders (`audit.cycle_line`, `decision_line`, `warning_line`, `audit.py:300`, `:330`, `:362`), so tests follow the writer's format and fail if it changes. A tiny helper writes lines through `AuditLog.append` into a temporary `state_dir`; a second helper writes raw bytes for torn, junk and non-ASCII cases.

**Design for testability (constraints on the implementation).** (1) The reader opens files with the builtin name `open` looked up in the module namespace, so a test can wrap it with `monkeypatch.setattr(audit, "open", wrapper, raising=False)` to count bytes (AC-9), record which files were opened (the `.1` contiguity rule) and inject `PermissionError`. Injection is needed because a file mode of 000 does not stop a test that runs as root. (2) The reducers take plain lines, so most tests need no `state_dir`. (3) No clock inside the reducers.

| Layer | File | What it proves |
|---|---|---|
| Reader | `tests/issue_watch/test_audit_reader.py` (new) | Tail slicing; the look-behind byte (window starting exactly at a newline, mid-line, and with no newline in the window; each case asserts that a budget cut adds nothing to `skipped`); `.1` read on every call while budget remains; `.1` never opened when the current file was not read from its start; missing current file with `.1` present; both missing; budget counted across both handles; torn and junk lines (parametrized); a seeded random-cut property test (a fixed `random.Random` seed, 200 cut points over a real 50-cycle stream built with the builders: no exception, and the returned lines are always the last complete lines of the cut prefix; no new dependency); the pin `STATUS_TAIL_BYTES < ROTATE_BYTES` |
| Reducer | `tests/issue_watch/test_cycle.py` (changed) | One parametrized table: the exit-by-reason cases of section 6.1, E1 to E28, AC-3, AC-4, AC-6, AC-19, AC-20; the AC-13 pin; `status_report` with `None` and with a real `AuditLog` |
| CLI | `tests/issue_watch/test_cli.py` (changed) | Through `run_readonly` (`test_cli.py:153`): AC-1, AC-2, AC-12, AC-18, the new text line, the exit truth table of section 6.4, two configs with separate `state_dir`s (AC-22); the existing FR-021 test (`:1140`) extended to run with an audit file present and to prove that no file is created or touched |
| SLO shape | `tests/issue_watch/test_slo_helper.py` (changed) | AC-14: `slo_numbers` over `read_tail(...).lines` equals `slo_numbers` over the same lines parsed by hand |
| W6 | `tests/issue_watch/test_shadow_acceptance.py` (new) | The verdict table of section 7.1, AC-15, AC-17 |
| Boundaries | `test_module_boundaries.py`, `test_audit.py` | Unchanged and still green (NFR-6; no new reason) |

The lock-free claim (AC-10, "`status` succeeds while another process holds the `once` lock") needs the same lock helper the `once` tests use. UNVERIFIED: which helper that is; it was not read for this design.
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:358-388

````markdown
## 13. Validation against the code and traceability

### 13.1 Checks made while designing (all re-read, not recalled)

| Check | Result |
|---|---|
| Who calls `status_report` | `status_command` only in `src/` (codegraph, confirmed by the call site at `cli.py:187-189`); two tests |
| Who calls `slo_numbers` | Nobody in `src/` (Grep: only the definition, `cycle.py:1659`); tests in `test_slo_helper.py` only (codegraph) |
| Impact of changing `status_report` | 4 symbols: itself, `status_command`, two tests (codegraph_impact, depth 2) |
| `audit` shadows the module inside `status_report` | Yes, `cycle.py:1562-1564` |
| The constructor of `AuditLog` creates nothing; `append` creates with `O_CREAT` | Yes, `audit.py:134-136`, `:141` |
| `resolve_exit` precedence; `_cycle_reason` | `cycle.py:493-504` (2, 6, 7, 5, 3, 4; 75 only alone); `cycle.py:1421-1431` |
| Exit values present in `REASON_TABLE` | 0, 1, 2, 3, 4, 5, 6, 7, 75 (table read in full) |
| Line kinds and required keys | `cycle`, `decision`, `warning`; `cycle_id` required on all (G-6) |
| Import boundary | `audit` empty rule, stdlib allowed; a new module fails the module-list test (`test_module_boundaries.py:55`, `:197`, `:263`) |
| Existing tests named in this design | `test_cli.py:893`, `:950`, `:1090`, `:1104`, `:1111`, `:1120`, `:1140`: present with those names |
| Default config and per-repository `state_dir` | `cli.py:33`; `generate.py:249`, `:258` |
| Doc anchors | `issue-watcher.md:121`, `:127`, `:733`, `:863`; `issue-watcher-setup.md:434`, `:468`, `:546-558` |

### 13.2 Requirement to component to test

| Requirement | Component | Test or criterion |
|---|---|---|
| FR-1, FR-2, FR-3, NFR-1 to NFR-4 | `audit.py` reader (section 5) | AC-7, AC-8, AC-9, AC-10, AC-18; `test_audit_reader.py` |
| FR-4, FR-5, FR-6 | `classify_cycle`, `cycle_streak` (section 6.1, 6.2) | AC-1 to AC-6, AC-13, AC-19, AC-20; E1 to E28 |
| FR-7, FR-8, NFR-7 | `status_report`, `status_command`, `_print_status` (section 6.3, 6.4) | AC-1, AC-2, AC-11, AC-12 |
| FR-9, FR-12, FR-14, FR-17, FR-19 | Runbook section 12 (documentation only) | AC-16, AC-22, AC-23 |
| FR-10 | `shadow_acceptance` (section 7) | AC-15, AC-17 |
| FR-11, FR-13, FR-15, FR-16, FR-18 | Rules stated in section 6 and the runbook; the owner questions of section 9 | AC-21 (only under OQ-I1 (b)), AC-22, AC-23 |
| NFR-5, NFR-6 | Pure reducers; no new module | `test_module_boundaries.py`, reducer tests |
````

### .dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md:389-402

````markdown
## 14. Assumptions, risks and what is not verified

**Assumptions the design depends on.**

1. 256 KiB holds at least three cycles most of the time. Unmeasured (requirements A-006); when it does not, the evidence code says `limited` and no alert is raised from an undecided window. Nothing is unsafe, but the alert can then be late.
2. Somebody polls `status` at least once per cycle period, and not from inside the watched workspace. Nothing in this repository runs `status` on a schedule (the requirements' INV-024; not re-checked here). Without a poller the design adds an exit code that nobody reads. The runbook text of FR-9 and FR-12 is the only mitigation.
3. The cron log of W6 is an operator file whose name the watcher does not know (section 7.2).

**Residual risks.** A reader paused for a very long time can join old and new lines (section 5.4, S-1 or S-3); a FIFO at the audit path would block `open` (accepted: the directory is owner-controlled); a level-triggered alert can be missed by a slow poller (OQ-I1); a run of `once` crashes is invisible to W8 (section 6.1); the cycles the rule cannot see are listed in requirements R-1 and stay documented blind spots.

**UNVERIFIED (not re-read for this design).** The #814 comment that defines the W6 wording; the name `S17` (no match under `docs/designs/` according to the requirements); `issue-watcher.md:364` and `:406`; the `dispatch.py` line numbers and the zero-setup handoff document cited by requirements FR-17; the claim that the current cron entry runs only `run-all`; which lock helper the existing `once` tests use; the behaviour of Orca's launch reply that `launch.py:76` marks as proposal.

**Approval state.** This design is a proposal. It was produced without a person present. It changes no existing architecture, answers no owner question and approves nothing; the requirements' two HIGH invariant findings (INV-001, INV-025) are carried here as owner questions OQ-I1 and OQ-I2 with a stated switch point each. The next step after the owner's answers is a task plan from the amended requirements, then `/sc:implement`; neither is started here.
````

## Coverage slice

| Requirement | Quote or source | Matched task | Method (ratio) |
|---|---|---|---|
| R-1 (source.md:108) | parsed id R-1 (cited at source.md:108 and :397) | none | none () |
| INF-001 (source.md:21) | It reads at most 256 KiB, current file first and `audit.jsonl.1` second, read-only and lock-free, and returns parsed lines oldest first. | Task 1 | containment (0.889) |
| INF-002 (source.md:22) | `classify_cycle` and `cycle_streak` (W8), and `shadow_acceptance` (W6). They take lines and return values; they open nothing. | none | none (0.545) |
| INF-003 (source.md:23) | so that exit 1 also means "three bad cycles in a row". | Task 6 | containment (1.0) |
| INF-004 (source.md:25) | No new module, no new verb, no new exit code, no new lock, no state written. | Task 4 | containment (0.667) |
| INF-005 (source.md:43) | (4) No state is written and no lock is taken (design rule FR-021: `status` changes no file's mtime). | Task 4 | containment (0.6) |
| INF-006 (source.md:126) | Take the size from the open handle (`os.fstat` on its descriptor), never from the path. | Task 1 | containment (0.889) |
| INF-007 (source.md:128) | The drop is not counted as skipped: it is an effect of the budget | Task 1 | containment (0.833) |
| INF-008 (source.md:129) | A last piece with no trailing newline is skipped and not counted: it may be an append in flight (invariant W1). | Task 1 | containment (0.667) |
| INF-009 (source.md:131) | A current file that was not read from its start must never be joined with `.1`: that would create a gap, and a streak across a gap would be wrong. | none | none (0.538) |
| INF-010 (source.md:132) | Files `.2` to `.4` are never opened for W8 | Task 1 | containment (0.833) |
| INF-011 (source.md:139) | It opens with plain read-only open and never `O_CREAT`, never `append`, never `rotate_if_needed` | Task 1 | containment (0.875) |
| INF-012 (source.md:154) | It adds no blanket `except Exception` | Task 1 | containment (1.0) |
| INF-013 (source.md:171) | `ALERT_EXITS = frozenset({3, 4, 5, 6, 7})` is the default bad set (requirements FR-4). | Task 2 | containment (0.833) |
| INF-014 (source.md:171) | Pin tests assert that `ALERT_EXITS` is a subset of `{1, 2, 3, 4, 5, 6, 7}` | Task 2 | containment (0.917) |
| INF-015 (source.md:181) | `alert = count >= STREAK_THRESHOLD` with `STREAK_THRESHOLD = 3`. | Task 2 | containment (1.0) |
| INF-016 (source.md:193) | An undecided window never raises the alert. | Task 2 | containment (1.0) |
| INF-017 (source.md:197) | `status_report` keeps its order: read the store first (so `StoreError`, exit 6, wins) | Task 3 | containment (0.9) |
| INF-018 (source.md:199) | is rewritten in the same change; it is false afterwards. | Task 1 | containment (0.6) |
| INF-019 (source.md:205) | `status_command` changes one line, `cli.py:197` | Task 3 | containment (0.833) |
| INF-020 (source.md:215) | always prints `bad cycles in a row: <count>` | Task 4 | containment (0.833) |
| INF-021 (source.md:215) | It goes **after the `day cap used` line** | Task 4 | containment (1.0) |
| INF-022 (source.md:221) | `shadow_acceptance(lines, cron_lines, *, complete=True) -> ShadowVerdict`, pure, in `cycle.py` beside `slo_numbers`. | Task 5 | containment (1.0) |
| INF-023 (source.md:236) | so the W6 reducer counts `cycle` lines whatever their `dry_run` value | Task 5 | containment (1.0) |
| INF-024 (source.md:242) | read the cron log and its `.1` file with plain stdlib text reading and a fixed cap on lines, then call `shadow_acceptance` | Task 7 | containment (1.0) |
| INF-025 (source.md:251) | An exit-0 line whose reason is not `cycle_complete` is neutral. | Task 2 | containment (1.0) |
| INF-026 (source.md:254) | A decided window wins over a read error on the other file. | Task 2 | containment (1.0) |
| INF-027 (source.md:260) | The partial first line of a budget cut is dropped and not counted in `skipped`. | Task 1 | containment (0.889) |
| INF-028 (source.md:262) | Whoever builds W12 must add the handle-identity comparison (switch S-1) first. | Task 6 | containment (0.727) |
| INF-029 (source.md:296) | `test_status_json_has_exactly_the_design_fields` (`test_cli.py:893`; the key set at `:901` and the dict at `:911`) | Task 3 | containment (1.0) |
| INF-030 (source.md:296) | the three exit-6 tests (`:1104`, `:1111`, `:1120`) | none | none (0.571) |
| INF-031 (source.md:298) | `issue-watcher.md` (the status row at 121, 10.2 at 733, the FU-4 row at 863, line 127, 10.3) | Task 6 | containment (1.0) |
| INF-032 (source.md:321) | update `test_cli.py:893` and `:950` on purpose | Task 3 | containment (0.667) |
| INF-033 (source.md:322) | W6: `shadow_acceptance`, `ShadowVerdict`, `test_shadow_acceptance.py`, the runbook snippet text | Task 5 | containment (1.0) |
| INF-034 (source.md:325) | Gates before any merge: `uv run pytest tests/issue_watch/ -v`, `make test`, `make lint`, `uv run ruff format --check src/ tests/`. | Task 4 | containment (0.875) |
| INF-035 (source.md:345) | The reader opens files with the builtin name `open` looked up in the module namespace | Task 1 | containment (1.0) |
| INF-036 (source.md:349) | a seeded random-cut property test (a fixed `random.Random` seed, 200 cut points over a real 50-cycle stream built with the builders | Task 1 | containment (0.933) |
| INF-037 (source.md:351) | the existing FR-021 test (`:1140`) extended to run with an audit file present | Task 4 | containment (0.9) |
| INF-038 (source.md:394) | Somebody polls `status` at least once per cycle period | Task 7 | containment (0.714) |
