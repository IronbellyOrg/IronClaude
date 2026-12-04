---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-issueSummary-20261203-225003
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Issue watcher W12: a reader for the four service-level numbers, ready for the seven-day review (issue 820, FU-10)

Source: ./source.md
Goal: After this plan, an operator can run one read-only command that reads every audit file (`audit.jsonl` and `audit.jsonl.1` to `.4`) with a budget large enough for all of them, guarded against a rotation that happens mid-read, and prints the four numbers (p95 approval-to-launch, exit-0 share, claimed share, stale count) with a statement of how complete the evidence was; the design and the setup runbook describe it and the review procedure.

## Constraints

- The seven-day review itself is not part of this plan: it needs the first live enable, and `docs/designs/issue-watcher-live-test.md` still records U5, U9 and U11 as NOT RUN. No task sets an enable date, changes `enabled`, or edits that live-test record (the agent that runs the live test writes it).
- Three owner decisions are still open: who posts the numbers, where the reader lives, and the first live enable date. This plan builds the reader as a new read-only verb `issue-watch slo` over a function `cycle.slo_report`, so the owner's later choice of a `status` field instead changes only the CLI wrapper of Task 7. Documents say these decisions are open; no document states them as decided.
- `AuditLog.read_tail` keeps its current default behavior (budget `STATUS_TAIL_BYTES`, only `audit.jsonl` and `audit.jsonl.1` opened) for `status`, which a poller runs every cycle: the larger budget and the older files are reached only through the new entry point of Task 3.
- Output of the new code carries typed scalars only (counts, shares, seconds, file names of the audit set, closed words), never issue text, as `tests/issue_watch/test_no_text.py` requires.
- The review result is recorded by a person as an issue comment or a ledger line; no code in this plan writes to GitHub, and the keep-or-switch-off decision is given by the owner in chat.
- No path under `.claude/` is changed, and the gate `launch.AUTO_RETRY_ALLOWED` stays as it is.

## Phase 1: Guard the audit reader against a rotation mid-read (DC-1)

## Task 1: Add the handle-identity guard to the shared reader in audit.py

Change `src/superclaude/cli/issue_watch/audit.py`. `AuditLog.read_tail` (line 260) opens `audit.jsonl`, then `audit.jsonl.1`, and its race argument holds only while the budget stays below `ROTATE_BYTES` (comment at lines 134 to 138; design `docs/designs/issue-watcher.md` section 10.3, constraint DC-1). Move the file-chain walk of `read_tail` into one private method that takes the ordered list of file names and the budget, so Task 3 can reuse it, and add the guard to that method: every file it opens is identified by `(st_dev, st_ino)` from `os.fstat` on the open handle, and a file whose identity equals that of a handle already open in this read is skipped (a rotation between the two `open` calls made the same inode answer to two names) and the walk continues with the next name, so the lines are never counted twice. Keep `_tail_raw_lines` and `_parse_tail_lines` as they are. Update the comment above `STATUS_TAIL_BYTES` so it no longer says the race argument depends on the budget staying below `ROTATE_BYTES`, and says the guard now makes a larger budget safe.

Acceptance criteria:
- `AuditLog.read_tail()` with no argument returns the same `AuditTail` as before for every case in `tests/issue_watch/test_audit_reader.py` (all existing tests in that file pass unchanged), and still opens only `audit.jsonl` and `audit.jsonl.1`.
- When the file opened as `audit.jsonl.1` has the same `(st_dev, st_ino)` as the already open current file, its lines appear once in `AuditTail.lines`, and `AuditTail.files_read` names it once.
- `audit.py` still imports nothing from the `issue_watch` package (the rule enforced by `tests/issue_watch/test_module_boundaries.py`).
- `cycle._streak_for` (cycle.py line 2019), `cycle._last_skip_reasons` (line 2041) and `cycle._roles_warning` (line 2064) keep calling `read_tail()` with no argument and need no edit.

## Task 2: Test the guard in test_audit_reader.py

Depends on: Task 1

Add tests to `tests/issue_watch/test_audit_reader.py` using its helpers (`_cycle`, `_raw`, `_ids`, `AuditLog`). Simulate the rotation by wrapping `builtins.open` the way the existing tests in that file do (`test_older_file_is_read_while_budget_remains`, `test_budget_is_counted_across_both_handles`): after the current file is opened, rename `audit.jsonl` to `audit.jsonl.1` and create a new `audit.jsonl`, so that opening `audit.jsonl.1` returns the handle's own inode. Expected line ids are worked out by hand from the bytes, never from the reader, as the module docstring of the file requires.

Acceptance criteria:
- A test shows the duplicate case: with the rename injected between the two opens, each line id appears exactly once in `tail.lines` and in the right order.
- A test shows the no-race case is unchanged: with no rename, the same fixture returns the same lines as before the guard.
- A test shows that after the injected rotation the walk goes on to the next name (`audit.jsonl.2`, which then holds the older content) when the chain function is given the longer name list of Task 3.
- `uv run pytest tests/issue_watch/test_audit_reader.py -v` passes.

## Phase 2: Reach the older audit files with a larger budget

## Task 3: Add AuditLog.read_history and its budget constant

Depends on: Task 1

Change `src/superclaude/cli/issue_watch/audit.py`: add a constant for the history budget next to `STATUS_TAIL_BYTES` that covers all five files of the rotation set (`_ROTATIONS` is 4, so `audit.jsonl` plus `.1` to `.4`, each about `ROTATE_BYTES`, line 131) with a margin for the last append before a rotation, and add `AuditLog.read_history(*, budget_bytes=<that constant>) -> AuditTail` that runs the chain walk of Task 1 over `audit.jsonl`, `.1`, `.2`, `.3`, `.4` in that order and returns the lines oldest first (the order `slo_numbers` expects, per its docstring at cycle.py line 2344). The same rules as `read_tail` apply: plain `open(..., "rb")`, sizes from `fstat`, never `O_CREAT`, no lock, no write, `OSError` becomes `read_error`, a damaged line is counted in `skipped`, and an older file is joined only when every newer file was read from its start (no gap is bridged). The docstring of `read_tail` (line 266, "Files `.2` to `.4` are never opened") stays true for `read_tail` and points to `read_history`.

Acceptance criteria:
- `read_history` on a state directory holding five files returns the lines of all five, oldest first, with `files_read` listing `audit.jsonl.4` to `audit.jsonl` in that order and `exhausted` false.
- With a `budget_bytes` smaller than the set, the newest lines are returned, `exhausted` is true, and no gap is bridged (an older file is not read when a newer one was cut).
- Missing files in the middle of the set (for example no `.3`) do not raise; a missing current file is not an error.
- `read_history` creates, renames and touches no file (same check as `test_read_changes_nothing_and_creates_nothing` in `tests/issue_watch/test_audit_reader.py`).
- The history constant is documented in the comment beside it with the reason for its size.

## Task 4: Test read_history in test_audit_reader.py

Depends on: Task 3

Add tests to `tests/issue_watch/test_audit_reader.py`: the five-file case, the cut-by-budget case, a missing middle file, the read-only check, a damaged line in `.2` counted in `skipped`, a permission error on `.3` that keeps the lines already read and sets `read_error`, and the DC-1 case of Task 2 for a rotation that lands between the opening of `.1` and `.2`. Keep the existing pin tests (`test_status_tail_bytes_is_below_the_rotation_size`, `test_files_dot_2_to_dot_4_are_never_opened`) unchanged: they prove `read_tail` is untouched.

Acceptance criteria:
- Every new test works its expected ids out from the file bytes by a plain rule, in the style of that file.
- `uv run pytest tests/issue_watch/test_audit_reader.py -v` passes, including every test that existed before.
- A test fails if `read_history` bridges a gap (older file read after a newer one was cut).

## Phase 3: Build the SLO report reader

## Task 5: Add cycle.slo_report that reads the audit set and the store and reduces them

Depends on: Task 3

Change `src/superclaude/cli/issue_watch/cycle.py`, in the Part 3 block next to `slo_numbers` (line 2343) and `status_report` (line 2092). Add `slo_report(store: Store, audit: audit.AuditLog, now: datetime, *, budget_bytes: int | None = None) -> dict` following the pattern of `status_report`: read the store with `_read_store_doc` (raises `StoreError` first, so a store error wins before the audit log is touched), read `audit.read_history()` (passing `budget_bytes` through when it is not None, so a test can cut the read with a small budget; the verb of Task 7 never passes it), catch `OSError`, `ValueError` and `RecursionError` the way `_streak_for` does (line 2030) and turn them into `read_error: "audit_unreadable"`, then call `slo_numbers(tail.lines, doc, now)`. The dict holds the four fields of `SloNumbers` under their own names, `window_days` (from `_SLO_WINDOW`), `lines_read`, `skipped_lines`, `files_read`, `oldest_line_ts` (the earliest `ts` among the lines read, or null) and an `evidence` word with its own rule (B-1): `error` when the reader set `read_error`; else `missing` when no audit file was read; else `limited` when the reader reported `exhausted` (the budget cut a file before its start); else `complete`. The word `short` does not exist for this report. A reader thus knows when the budget cut the seven-day window. Only typed scalars and file names are returned. `slo_numbers` itself is not changed.

Acceptance criteria:
- `slo_report` returns the same four numbers as `slo_numbers` for the same lines (checked against the fixture of `tests/issue_watch/test_slo_helper.py`).
- With no audit file at all it returns the four fields as `None, None, None` plus the store's stale count, `evidence: "missing"`, and raises nothing; with an unreadable audit file it returns `evidence: "error"` and `read_error: "audit_unreadable"`.
- An unreadable or missing store raises `StoreError` before any audit file is opened.
- `cycle.py` does not import `click` or `cli` (the rule in `tests/issue_watch/test_module_boundaries.py`), and `slo_report` writes no file and takes no lock.
- The callers of `slo_numbers` named in `tests/issue_watch/test_slo_helper.py` (lines 159, 380 to 438) keep working without edits.

## Task 6: Test slo_report in test_slo_helper.py

Depends on: Task 5

Add tests to `tests/issue_watch/test_slo_helper.py` using its helpers (`_write_rotated`, `_cycle_lines`, `_doc`, `_stale_entries`, `NOW`). Write the five-file fixture to a temporary state directory with a real `FileStore` document, call `cycle.slo_report` with `audit.AuditLog(tmp_path)`, and compare with literals worked out by hand in a comment beside the fixture, as the module docstring requires. Update the module docstring and the test `test_read_tail_lines_feed_slo_numbers_like_hand_parsed_lines` only if their wording becomes false (the test itself stays).

Acceptance criteria:
- A fixture spread over all five files (the `_slo` spread of that file) gives the four hand-computed numbers through `slo_report`, and `evidence` is `complete` (B-1: every file read from its start, `exhausted` false).
- A fixture whose oldest file is cut by a small `budget_bytes` passed to `slo_report` gives `evidence: "limited"` (B-1: `exhausted` true), and the numbers are those of the lines that were read (hand-computed).
- The missing-audit, unreadable-audit, missing-store and unreadable-store cases of Task 5 each have a test; the two store cases assert that `StoreError` is raised and that no audit file was opened.
- The existing test `test_read_tail_lines_feed_slo_numbers_like_hand_parsed_lines` still passes unchanged.
- `uv run pytest tests/issue_watch/test_slo_helper.py -v` passes.

## Phase 4: Add the read-only slo command

## Task 7: Add the slo verb to cli.py

Depends on: Task 5

Change `src/superclaude/cli/issue_watch/cli.py`: add `@issue_watch_group.command("slo")` after `status_command` (line 207), with `--json` and the shared `_config_option`, built like `status_command`: `_load_config(config_path, platform=False)`, `cycle.SystemClock().now()`, `cycle.slo_report(FileStore(config.state_dir), audit.AuditLog(config.state_dir), now)`, `StoreError` printed as `issue-watch: <reason>` on stderr with exit 6 (`_EXIT_STORE`), config errors exit 2 through `_load_config`. Add a text printer next to `_print_status` (line 152) that prints each of the four numbers on its own line (a missing share or p95 prints `none`), then the evidence line, the number of lines read, skipped lines, the files read and the oldest line time. The verb exits 0 whenever it could compute the report: it is an operator report and not an alert sink, so a poller's use of `status` exit codes is unaffected. Update the group docstring (line 103) and its example list to mention `slo`, and the module docstring (line 3) so it names the verb. Do not add business logic to `cli.py`.

Acceptance criteria:
- `superclaude issue-watch slo --config <file>` prints the four numbers and the evidence lines; `--json` prints the `slo_report` dict with sorted keys.
- Exit codes: 0 on a computed report, 2 for an invalid configuration (nothing else touched), 6 for a missing, invalid or unreadable store.
- The verb never takes the lock, never writes any file, and creates no audit file when none exists (same property `status` has, tested by `test_status_leaves_every_mtime_unchanged_and_creates_no_audit_file__fr021` in `tests/issue_watch/test_cli.py`).
- `src/superclaude/cli/main.py` (registration at lines 577 and 579) needs no edit, because the verb joins the existing group.
- `cli.py` still never imports `subprocess` (rule at the top of the module and `tests/issue_watch/test_no_shell.py`).

## Task 8: Test the slo verb and keep the verb list pin and the no-text pin true

Depends on: Task 7

Change `tests/issue_watch/test_cli.py`: add `"slo"` to `EXPECTED_COMMANDS` (line 56, kept sorted), rename `test_the_group_lists_exactly_the_six_commands__df06` (lines 290 to 294) to say seven commands and change its `len(_listed(result.output)) == 6` assertion to 7 (B-2), and add tests beside the status tests that run the verb through the file's `run` and `run_readonly` helpers: the text form and the `--json` form over a fixture state directory, exit 6 for a missing store, exit 6 for an unreadable store (the pattern of `test_status_exits_6_for_an_unreadable_store`, line 1494: `dispatch.json` set to mode 0), exit 2 for a config error, and a run over a read-only state directory that changes no mtime. Change `tests/issue_watch/test_no_text.py`: run the `slo` verb over the hostile-reply scenarios that already run `status` (see `test_status_after_an_unknown_launch_prints_no_canary`, line 589, and `test_rotated_audit_files_are_scanned_and_stay_clean`, line 608) and require that the canary `PWNED-TITLE` appears in none of its output.

Acceptance criteria:
- `uv run pytest tests/issue_watch/test_cli.py tests/issue_watch/test_no_text.py -v` passes, including the verb-list test that compares `EXPECTED_COMMANDS` with the group.
- The renamed seven-command test in `tests/issue_watch/test_cli.py` (lines 290 to 294) passes (B-2).
- A test fails if `slo` output carries any text key outside the closed set of `slo_report`.
- `uv run pytest tests/issue_watch -q` passes as a whole (the module-boundary, security-invariant and e2e files are dependents of the files changed in Tasks 1 to 7).

## Phase 5: Align the design with what was built

## Task 9: Update the watcher design for the reader, the verb and the open decisions

Depends on: Task 8

Change `docs/designs/issue-watcher.md`. In section 10.3 "SLO helper" (line 773) replace the sentences that say the W12 caller "when it is built" takes its input from `read_tail`, and that DC-1 "must first add" a guard: describe `AuditLog.read_history`, the identity guard and its constant, `cycle.slo_report`, and the `issue-watch slo` verb with its exit codes (0, 2, 6) and its `evidence` word. Say in one sentence that `status` keeps `read_tail`, and why (a poller runs it every cycle). Update the file table in section 11 (lines 787 to 789: `audit.py`, `cycle.py`, `cli.py` rows, and "the six verbs" becomes seven), the `audit.py` row in the component table (line 235), the `cli.py` row (line 237) and the "6 verbs" box at line 189. Mark the three owner decisions (who posts, where the reader lives, enable date) as open in the FU-10 row (line 892), with the verb as the plan's default for the second. Keep the status banner of line 3 true: it still says `enabled` ships as `false`.

Acceptance criteria:
- No sentence of the design still says the SLO caller is future work or that `slo_numbers` is "not a verb".
- Every file and symbol named in the changed text exists in `src/superclaude/cli/issue_watch/` (names checked against the code of Tasks 1, 3, 5 and 7).
- The design does not state any enable date or any decision on who posts the numbers.

## Phase 6: Give the operator the review procedure

## Task 10: Replace the manual snippet in the setup runbook and add the review procedure

Depends on: Task 9

Change `docs/designs/issue-watcher-setup.md`. Section 10.5 "The SLO numbers" (line 585 on) tells the operator to run an inline Python snippet that reads `audit.jsonl.4` to `audit.jsonl` and calls `cycle.slo_numbers`: replace the snippet with the command `superclaude issue-watch slo` (and `--json`), say what each printed field means, what the `evidence` word means (B-1: `complete`: every audit file that exists was read from its start; `limited`: the budget cut the window, so the numbers cover only the newest lines; `missing`: no audit file was read; `error`: the audit files could not be read), and what the exit codes mean. Add a short "Seven-day review (FU-10)" procedure after it: wait until the watcher has been live for seven days, run the command, record the printed block as an issue comment on issue 820 or as a ledger line, and take the keep-or-switch-off decision from the owner in chat; state that who posts the numbers and the first live enable date are open owner decisions and name the live-test record `docs/designs/issue-watcher-live-test.md` as the place where the enable date will be known once U5, U9 and U11 have run. Update the FU-10 row of the follow-up table (line 888) to point at the command, and any other line of the runbook that mentions the snippet.

Acceptance criteria:
- No inline Python snippet that calls `cycle.slo_numbers` remains in the runbook, and the text no longer says the function "has no command".
- The documented fields, evidence words and exit codes match the output and the exit codes of the verb of Task 7 (checked by running it against a fixture state directory built the way `tests/issue_watch/test_cli.py` builds one).
- The runbook says that the review is a person's comment or ledger line and that the owner decides in chat, and does not claim that the watcher is live or that an enable date exists.

## Phase 7: Record the deferred seven-day review

## Task 11: Record that the seven-day review itself is deferred until the first live enable

Depends on: Task 10

Coordinator instruction for this task: the seven-day review itself (run the four numbers after seven days live, record them, take the owner's decision) is not done by this plan and waits for the first live enable, because U5, U9 and U11 are not run yet in `docs/designs/issue-watcher-live-test.md`. Change `docs/designs/issue-watcher-setup.md` and `docs/designs/issue-watcher.md`: in the FU-10 row of each follow-up table (setup line 888 on the pre-change file, design line 892) say `DEFERRED` with that reason, and in the setup runbook add, right after the "Seven-day review (FU-10)" procedure of Task 10, a short "Deferred" paragraph that names the live-test record as the place where the first live enable date will be written, and lists the three steps to take once seven days have passed from that date: run `superclaude issue-watch slo`, record the printed block as an issue comment or ledger line, and take the keep-or-switch-off decision from the owner in chat. The task writes no enable date and edits no live-test record.

Acceptance criteria:
- The FU-10 row of `docs/designs/issue-watcher-setup.md` and the FU-10 row of `docs/designs/issue-watcher.md` each contain the word `DEFERRED`, the reason that the review waits for the first live enable, and the names U5, U9 and U11.
- The "Deferred" paragraph in `docs/designs/issue-watcher-setup.md` names `docs/designs/issue-watcher-live-test.md` as the place where the first live enable date will appear and lists the three steps above.
- No file states an enable date or says that the review ran, and `docs/designs/issue-watcher-live-test.md` is unchanged by this task.
