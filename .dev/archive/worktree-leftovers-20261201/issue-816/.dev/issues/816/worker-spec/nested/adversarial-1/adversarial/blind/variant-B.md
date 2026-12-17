# Requirements Specification: issue watcher W8 (alert after three bad cycles) with W6 and W9 to W15

- Issue: 816 (FU-4), with sub-issue 814 (W6) merged in
- Status: draft requirements; no code is written by this document
- Base: worktree HEAD 2ca358630

## 1. Scope and split

All paths below are under `src/superclaude/cli/issue_watch/` unless they start with `docs/` or `tests/`.

### 1.1 Finding that shapes the scope

The stamp `last_completed_cycle_at` is written only by an exit-0 cycle that is not `disabled`, `not_enabled`, `disabled_mid_cycle` or dry-run (design table row 14, `docs/designs/issue-watcher.md:364`). `status` is unhealthy when that stamp is older than `HEALTH_AGE_S = 900` (`cycle.py:45`). At the 5-minute cadence, three bad cycles in a row already push the stamp past 900 s, so exit 1 fires today without any audit-log read. What W8 adds is the reason (which kind of failure), independence from the cron cadence, and an alert that does not wait for the stamp to age. So W8 stays small: one reader, one pure rule, five additive JSON fields, no new exit code.

### 1.2 Split of W6, W8, W9 to W15

| Item | Class | Why |
|---|---|---|
| Shared audit-log reader | build now | W6, W8 and W12 all need it; it has no dependency |
| W8 three-in-a-row rule, `status` fields and exit | build now | Issue core; no live test needed |
| W6 acceptance check (wording from the 814 comment, reader reuse) | build now, as a doc change plus a test over the reader | No new verb (see Q5) |
| W15 runbook part: section 12 and FU table for FU-4 | build now | Must change in the same PR as W8 |
| W15 full runbook rewrite | needs live test | Waits on the S17 live tests and their captured steps |
| W12 SLO caller (`status` field or command) | build later, trigger: 7 days live | FU-10; `slo_numbers` stays pure; the reader output shape already fits it |
| W9 ETag conditional reads | build later, trigger: call budget under pressure (FU-5) | Needs live call numbers first |
| W13 size bound for `dispatch.json` | build later, trigger: store above 1 MiB (FU-11) | No pruning exists; entries counting toward the in-flight cap must survive |
| W14 allow-list for `state_dir` | build later, trigger: per-host facts gathered (FU-12) | A deny-list already exists at `cycle.py:51` |
| W10 permission mode of launched sessions | needs live test | Needs a live Orca session; no second approver before FU-6 |
| W11 one retry of an unknown launch | needs live test | `launch.py:76` still marks the operation-id key paths `[PROPOSAL, UNVERIFIED]`; a retry must never create a second session (FR-21) |

The rows not marked build now are not designed here beyond this table. Each becomes its own issue with its trigger on the first line.

## 2. Functional requirements

### Shared reader

- FR-1. Add one pure function that returns the parsed audit lines as a list of dicts, oldest first, for a `state_dir`. It takes `rotations` (how many rotated files to include, 0 to 4) and `max_bytes` (tail bytes per file). It is the single reader for W6, W8 and W12; `slo_numbers(lines, doc, now)` (`cycle.py:1659`) accepts its output unchanged.
- FR-2. The reader opens every file read-only (`open(..., "rb")`), takes no lock and writes nothing. Files are read oldest rotation first: `audit.jsonl.<rotations>` down to `audit.jsonl.1`, then `audit.jsonl`.
- FR-3. For each file the reader seeks to `max(0, size - max_bytes)`. When the offset is above 0 it drops everything up to and including the first newline, because that first line may be cut.
- FR-4. A line that is not valid ASCII JSON, not an object, or an unterminated final line is skipped silently. A missing file is skipped. An `OSError` other than "not found" skips that file and sets a flag in the return value (`readable=False`) instead of raising.
- FR-5. `status` calls the reader with `rotations=1` and `max_bytes=262144` (256 KiB). Both files are always read; the cost is at most 512 KiB per call.

### Three-in-a-row rule

- FR-6. A pure function `consecutive_bad(lines)` walks the list from the newest line backwards and returns the run length of bad cycles, stopping at the first clearing cycle. Only lines with `kind == "cycle"` and `dry_run` not true are considered. A line whose `exit` is not an int (a `bool` is not an int here) is ignored.
- FR-7. Exit rule per code, written as constants beside the function:

| Exit | Meaning in the log | Effect on the run |
|---|---|---|
| 0 with reason `cycle_complete` | a finished cycle, including one that found no repo due | clears (run = 0) |
| 0 with reason `disabled`, `disabled_mid_cycle` or `not_enabled` | a planned stop, not a result | leaves the run unchanged |
| 1 (`cycle_crashed`) | crash | bad |
| 2 | config invalid | bad |
| 3, 4, 5, 6, 7 | the named set | bad |
| 75 (`lock_held`) | overlap skipped; no work tried | leaves the run unchanged |

  The bad set is one constant, `ALERT_EXITS = frozenset({1, 2, 3, 4, 5, 6, 7})`, so the owner's answer to Q2 is a one-token change.
- FR-8. Alert when the run length is 3 or more. The count is of consecutive log lines, not of distinct reasons: three different bad reasons in a row alert.
- FR-9. Rotation: the window is `.1` followed by the current file. If it holds fewer than three qualifying cycle lines, the run is shorter than three and no alert comes from the log. The reader never goes past `.1`; the runbook states this as a known limit.
- FR-10. Lines written only to stderr (a crash, exit 2 before `state_dir` is known, exit 6 `state_dir_unwritable`; `audit.stderr_fallback`, `audit.py:389`) are invisible to the rule. This is a documented blind spot. An unreadable store already makes `status` exit 6 on its own.

### Status output

- FR-11. `status_report` adds five additive fields: `consecutive_bad_cycles` (int), `alert` (bool, run >= 3), `alert_reason` (reason string of the newest bad cycle, or null), `last_cycle_exit` (int or null, exit of the newest considered cycle line) and `audit_readable` (bool, the reader flag of FR-4).
- FR-12. `status` exits 1 when `healthy` is false or `alert` is true. No new exit code is added; 2 (config) and 6 (store) keep their meaning. `--json` and the text form both show the new fields.
- FR-13. When `audit` is None (tests pass None today) the five fields take the values 0, false, null, null and true, and the reader is not called.

### Alert sink

- FR-14. The sink is the `status` exit code, run by cron mail or by a monitor that polls `status`. This needs no new infrastructure and matches section 12 of the runbook. No marker file (`status` must write nothing, FR-021), no GitHub comment (`status` makes no `gh` call), no chat post.

## 3. Non-functional requirements

- NFR-1. Read-only: no write, no `fsync`, no mtime change on any file under `state_dir` (design FR-021, `docs/designs/issue-watcher.md:121`).
- NFR-2. Lock-free: no `fcntl` call; the reader never contends with a running cycle. A cycle may rotate while `status` reads; a file that vanishes between `stat` and `open` is skipped by FR-4.
- NFR-3. Bounded: at most `(rotations + 1) * max_bytes` bytes are read and parsed per call; memory is of the same order. The whole log is never read.
- NFR-4. Tolerant: no input line, however malformed, raises out of the reader or the rule. Unknown `kind` values and unknown reasons are ignored, so a reason added to `REASON_TABLE` later cannot break `status`.
- NFR-5. Import boundary: the reader lives in `audit.py`, which may import only the standard library (`tests/issue_watch/test_module_boundaries.py`, rule `"audit": Rule()`); `cycle.py` already imports `audit`.
- NFR-6. No `gh` call and no Orca call; the added cost stays small next to the existing store read.

## 4. Smallest-diff implementation path

Reuse:
- `audit.AuditLog` (`audit.py:131`): add one method `read_lines(rotations, max_bytes)` using `self.path`. The class already owns the file naming (`.1` to `.4`). No new module. A method also avoids a trap: inside `status_report` the parameter named `audit` shadows the module `audit` (`cycle.py:1564`), so a module-level function could not be called there by that name.
- `status_report(store, audit, now, ...)` (`cycle.py:1562`): the `audit` parameter already exists and is unused; use it. The signature does not change, so `status_command` (`cli.py:179-197`) needs only its exit line changed.
- `cli.py:197`: `sys.exit(0 if report["healthy"] else _EXIT_UNHEALTHY)` becomes a test of `healthy and not alert`. `_EXIT_UNHEALTHY` is reused.
- `_print_status` (`cli.py:152`): add two lines for `consecutive_bad_cycles` and `alert`.
- `consecutive_bad` is a small pure function in `cycle.py`, next to `slo_numbers`, and shares its input shape.

Change:
- The `status_report` docstring text "`audit` is accepted for the fixed signature and not read" (`cycle.py:1579`) becomes false and is rewritten; so is "Reads `dispatch.json` and the `DISABLED` mtime and nothing else".

Do NOT build:
- no daemon, scheduler, marker file, GitHub comment or chat sink;
- no new exit code and no new CLI verb;
- no second reader and no copy of `slo_numbers` logic;
- no reading of `.2` to `.4` for W8;
- no change to `resolve_exit` (`cycle.py:493`), to `REASON_TABLE` (pinned at 65 names by `tests/issue_watch/test_audit.py`) or to `cycle_line`;
- no per-reason weighting or time window; a count of lines is the whole rule;
- no W12 caller in this change.

Order of work, each step leaving the tree green: (1) reader and its tests; (2) rule function and its table tests; (3) `status_report` fields and the `cli.py` exit; (4) docs.

## 5. Documentation changes required

- D-1. `docs/designs/issue-watcher.md:121` (status row of the exit table): keep the "no file's mtime changes (FR-021)" cell, which stays true; change the exit cell to "0 healthy, 1 unhealthy or three bad cycles in a row, 2 config invalid, 6 store unreadable". Update the sentence at line 127 that says exit 1 lets the FU-4 alert run `status` directly.
- D-2. `docs/designs/issue-watcher.md:733` (section 10.2): replace "and reads nothing else" with "and reads the tail of `audit.jsonl` and `audit.jsonl.1` (read-only, no lock)". Add the five fields to the table at lines 737-746 and the rule of FR-7 as a paragraph. Section 10.3 (line 750, the SLO helper) gains one sentence that its input comes from the shared reader.
- D-3. FU table, `docs/designs/issue-watcher.md:863`: mark FU-4 built with the sink chosen as the `status` exit code; record the owner's answer once given (the question list is at line 873).
- D-4. Runbook `docs/designs/issue-watcher-setup.md:558` (section 12, third bullet): replace "so that rule is not built" with the built rule, FR-7 in short form, and the stderr-only blind spot of FR-10. Update the FU-4 row at line 672 (sink chosen).
- D-5. Runbook line 548 says `status` "reads only the local store"; change to "reads only local files".
- D-6. W6: reword the shadow-run acceptance text as the 814 comment requires: no "after the 24-hour shadow run", no "blocks switch-on", "named reason" defined as a reason in `REASON_TABLE`, both audit logs and the cron log with its `.1` file read. The names of the two audit logs are not in the files read for this spec; take them from the 814 comment.

## 6. Acceptance criteria

- AC-1. Three consecutive `cycle` lines with exits 3, 5, 7 give `alert` true, `consecutive_bad_cycles` 3 and `status` exit 1, even when `last_completed_cycle_at` is fresh.
- AC-2. The same log followed by one `cycle_complete` line gives `alert` false and, with a fresh stamp, `status` exit 0.
- AC-3. Two bad lines, one `lock_held` (75) line, one more bad line give run 3 (75 is neutral).
- AC-4. Two bad lines, one `not_enabled` line, one bad line give run 3; a `cycle_complete` line in place of the `not_enabled` line gives run 1.
- AC-5. A dry-run bad line is ignored; a non-cycle line (decision, entry, skip, warning, note) is ignored.
- AC-6. A torn final line (no newline, cut JSON) and a garbage line do not raise and do not change the run.
- AC-7. With 2 bad lines in the current file and 1 in `.1` the run is 3; with 2 and 0 the run is 2 and there is no alert.
- AC-8. For a log 100 times larger than `max_bytes`, the bytes read do not exceed `(rotations + 1) * max_bytes`.
- AC-9. After `status`, every file under `state_dir` has the same mtime and size as before (FR-021).
- AC-10. `status_report(store, None, NOW)` still works and returns the FR-13 values.
- AC-11. `status --json` contains the five new fields; the old fields are unchanged.
- AC-12. `slo_numbers` called on the reader output gives the same result as on the hand-built list in `tests/issue_watch/test_slo_helper.py`.

## 7. Test plan

All under `tests/issue_watch/`, run with `uv run pytest tests/issue_watch/ -v`.

| File | New tests |
|---|---|
| `tests/issue_watch/test_audit.py` | reader: order across rotations, tail cut drops the partial first line, torn and garbage lines skipped, missing file, `OSError` flag, byte bound (AC-6, AC-8) |
| `tests/issue_watch/test_cycle.py` | `consecutive_bad` table, parametrized with one row per exit 0, 1, 2, 3, 4, 5, 6, 7, 75 and the neutral 0 reasons; dry-run and non-cycle lines; rotation window (AC-3, AC-4, AC-5, AC-7); `status_report` fields and `audit=None` (AC-10) |
| `tests/issue_watch/test_cli.py` | `status` exit 1 on alert with a fresh stamp, exit 0 after a clearing line, `--json` field set, text form, mtimes unchanged (AC-1, AC-2, AC-9, AC-11) |
| `tests/issue_watch/test_slo_helper.py` | one test feeding the reader output to `slo_numbers` (AC-12) |
| `tests/issue_watch/test_module_boundaries.py` | no change expected; it must still pass (NFR-5) |

The 65-name pin in `test_audit.py` must stay green.

## 8. Risks

| Risk | Level | Mitigation |
|---|---|---|
| Line numbers drifted after PR #946; an edit lands in the wrong place | Medium | Re-read `status_report`, `AuditLog` and `status_command` before editing; cite by symbol |
| The rule overlaps the existing health exit and adds little | Low | State in D-4 that W8 adds the reason and cadence independence |
| Counting 1 and 2 as bad goes beyond the issue text | Low | One constant; Q2 |
| A bad run cut by rotation is missed | Low | Documented limit (FR-9); 256 KiB per file holds far more than three cycle lines |
| `status` slows on a large log | Low | Tail read only (NFR-3) |
| Cycles written only to stderr never alert | Medium | Documented blind spot (FR-10); the stale-stamp exit still fires |
| A new reason in `REASON_TABLE` carries an unexpected exit | Low | The rule keys on the written `exit`, except for the four 0-exit reasons named in FR-7 |
| Doc and code drift (design says `status` reads nothing else) | Medium | D-1 and D-2 go in the same PR as the code |
| The W11 retry creates a second session | High | Out of scope here; blocked until a live test fixes the operation-id keys |

## 9. Open questions for the owner, each with a recommended answer

1. Q1. Alert sink: only the `status` exit code, or also a marker file, GitHub comment or chat post? Recommended: exit code only. It needs nothing new and keeps `status` write-free. Add a second sink only after a real alert is missed.
2. Q2. Do exits 1 and 2 count as bad? Recommended: yes. A crash loop or a repeated config error deserves the alert, and "unchanged" would hide them. The issue named only 3 to 7; this widens it by one constant.
3. Q3. Does exit 75 clear, count or stay neutral? Recommended: neutral. It is a skipped overlap, not a result.
4. Q4. Does a cycle that did no work (`cycle_complete` with no repo due) clear? Recommended: yes, it is a successful cycle. `disabled`, `disabled_mid_cycle` and `not_enabled` stay neutral so a planned stop neither clears nor adds.
5. Q5. Ship W6 in this change or on its own? Recommended: the same change for the reader and the wording fix, with no new verb; a separate issue only if the owner wants a command.
6. Q6. Is W12 in scope? Recommended: no. Keep it as a follow-up with the trigger "7 days live"; the reader already fits its input.
7. Q7. Split W9 to W15 into separate issues? Recommended: yes, one issue each for W9, W10, W11, W12, W13 and W14, with the trigger or live test named on the first line; W15 closes last.
8. Q8. What window covers a log cut by rotation? Recommended: the current file plus `.1`, 256 KiB tail each; no alert when fewer than three cycle lines exist in that window.


