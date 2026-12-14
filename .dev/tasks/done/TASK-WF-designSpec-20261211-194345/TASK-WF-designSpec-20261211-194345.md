---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261211-194345
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Implementation workflow: issue-watch status shows the last discovery count and skip-reason counts

Source: ./source.md
Goal: `superclaude issue-watch status` and `status --json` show the last recorded discovery count (warning at 80 or more) and counts of skipped decisions grouped by reason. Both come from one read of the bounded audit log tail, stay read-only, and carry an evidence label so that missing, damaged, torn or cut evidence is never shown as a complete zero.

## Constraints

- Status stays read-only: no lock, no file write, no GitHub call and no Orca call. Exit codes, health rule, the three-bad-cycles alert and retry text keep their current behaviour. No label code is added and the trigger label stays on claimed issues.
- The reader changes in one way only: a defaulted `torn` field. The 256 KiB budget, the `audit.jsonl.1` boundary, rotation, `REASON_TABLE`, `read_history` and `slo_report` are not touched.
- The skip set is read from `audit.REASON_TABLE` entries of kind `skip` at call time. No list, set or tuple of reason names appears in production code or in the new tests, except the one synthetic reason that a test registers with `monkeypatch.setitem`.
- The runbook lines that tell operators to remove the trigger label from claimed issues (`docs/designs/issue-watcher-setup.md` section 10.1 exit 4 bullet, section 13 label rule and the command under it) wait for an owner ruling and are not edited by this plan.
- New logic is module-level in `src/superclaude/cli/issue_watch/cycle.py` with no parameter named `audit`, because `status_report` and `_streak_for` bind that name to the log and hide the imported module `audit`.
- Work in four revertible steps in this order: share the read, reader field and reducers, output, docs. Run `uv run pytest tests/issue_watch -v` after each phase.

## Phase 1: Share one audit read

## Task 1: Add `_status_tail` and give the three status helpers the captured tail

Edit `src/superclaude/cli/issue_watch/cycle.py` (design sections 3.2 and 3.3 of `./source.md`).

Add module-level `_status_tail(log)` just before `_streak_for`. For `log is None` it returns `audit.AuditTail((), 0, (), False, None)`. Otherwise it returns `log.read_tail()`; an `OSError`, `ValueError` or `RecursionError` gives `audit.AuditTail((), 0, (), False, "audit_unreadable")`; any other exception propagates; the read is never retried.

Change `_streak_for` (line 2293), `_last_skip_reasons` (line 2315) and `_roles_warning` (line 2338) to take a parameter named `tail` (an `audit.AuditTail`) instead of a log, and remove their `None` checks and try/except blocks. `_streak_for` passes `tail.lines`, `tail.skipped`, `tail.files_read`, `tail.exhausted` and `tail.read_error` to `cycle_streak` exactly as today. `_last_skip_reasons` gains `type(reason) is str` before the `audit.REASON_TABLE.get(reason, ...)` lookup (line 2332) and otherwise keeps its rules (newest skip per issue, dry runs included). `_roles_warning` keeps its settle logic.

In `status_report` (line 2366) insert `tail = _status_tail(audit)` after `kept = read_prompts(...)` (line 2402) and before `stale: list[dict] = []` (line 2403). Replace `_last_skip_reasons(audit)` (line 2456), `_streak_for(audit)` (line 2468) and `_roles_warning(audit)` (line 2469) with calls on `tail`. Keep the signature and the parameter name `audit`. Add no new report key in this task.

Update the one other caller, `tests/issue_watch/test_cycle.py` line 9143, from `cycle._roles_warning(log)` to `cycle._roles_warning(log.read_tail())` with the same expected value.

Covers: REQ-1105006

Acceptance criteria:
- `status_report` calls `AuditLog.read_tail` once per call when an audit log is given, with or without a pending retry, and not at all when `audit` is None or when the store read raises `StoreError` (the existing `test_status_report_reads_the_store_first_so_a_store_error_wins` at `tests/issue_watch/test_cycle.py` line 7333 passes unedited).
- The existing status tests pass unedited: the error tests at `tests/issue_watch/test_cycle.py` lines 7345, 7362 and 7378 (injected open error and read error give `cycle_streak.evidence` `error`, a `RuntimeError` still propagates), the streak tests at lines 7294, 7300 and 7311, and the status tests of `tests/issue_watch/test_cli.py`.
- The report has the same ten keys and values as before; the existing read budget and rotation boundary are unchanged because `read_tail()` is still called without arguments.
- `_streak_for`, `_last_skip_reasons` and `_roles_warning` do no I/O and none has a parameter named `audit`; `status_report` is their only production caller, and a Grep for the three names across `src/` and `tests/` finds no other caller than the test updated here.

## Task 2: Add tests for the single read, behaviour parity and the reason guard

Depends on: Task 1

Edit `tests/issue_watch/test_cycle.py`, next to the existing status tests (lines 7294 to 7388), reusing the helpers `_status_store` and `_bad_audit_line` that those tests use. Every case with a pending retry opens the retry gate for that test only through the existing `gate_open` fixture in the same file (it uses monkeypatch, so the shipped false value of the gate is restored after the test) and seeds the pending entry with the existing helper `_seed_unknown(tmp_state, world, n)`, with a `world` from the `gh_world` fixture; `_status_store` may still stamp the last completed cycle but creates no entry. The `now` passed to `status_report` is less than 24 hours after `_PENDING_AT`, the decision lines use the seeded issue number, and each such test first asserts that the issue's `retry_state` is `pending`, so a closed gate or an incomplete entry turns the test red instead of passing without reaching `_last_skip_reasons`. A test that loops over the four counting cases resets its counter between cases. (review finding M1)

Add `test_status_report_reads_the_tail_once`: a counting wrapper on `audit.AuditLog.read_tail` shows 1 call with a pending retry, 1 call without, 0 with `audit=None` and 0 when the store raises.

Add a spy test whose `read_tail` returns a different tail on each call: it must be called exactly once, and the streak, retry reason and roles warning of the report all come from the first tail.

Add a parity test over one hand-built tail that holds a three-bad-cycle streak, a skip decision for the issue of a pending retry (including a dry-run skip for that issue, which still counts for `retry_reason`), a pending and a settled `approver_roles_unreadable` warning and a dry-run cycle line; it asserts the legacy values literally.

Add a test with decision lines whose `reason` is `["x"]` and `{"a": 1}` (int `issue`) and a pending retry: `status_report` does not raise and `retry_reason` is null for that issue.

Covers: REQ-1105006, REQ-1105004

Acceptance criteria:
- The counting wrapper test shows one `read_tail` call with a pending retry, one call without, no call with `audit=None` and no call when the store read raises, and fails if a second read is added. (review finding M2)
- The different-tails spy test fails if any consumer reads the tail again.
- The parity test pins the unchanged streak, `retry_reason`, roles-warning values and the dry-run asymmetry (dry-run skips still reach `retry_reason`).
- The list and dict reason test shows that an unhashable reason no longer raises `TypeError` out of `status_report`, so unknown reasons cannot crash status.
- `uv run pytest tests/issue_watch/test_cycle.py -v` passes.

## Phase 2: Reader field and pure reducers

## Task 3: Add the `torn` field to the audit reader

Depends on: Task 2

Edit `src/superclaude/cli/issue_watch/audit.py` (design section 3.1 of `./source.md`).

Append `torn: bool = False` as the last field of the frozen dataclass `AuditTail` (line 166, after `read_error`) and extend its docstring by one sentence (torn: the last byte read of a file was not a newline, so a final record may be missing). Append `torn: bool = False` as the last field of the NamedTuple `_Slice` (line 186). In `_tail_raw_lines` (line 193) compute `torn` from the bytes as read, right after `handle.read(n)` and before the first-fragment strip: `data` is non-empty and its last byte is not a newline. Return it as the fifth `_Slice` field. Nothing else in that function changes (`pieces.pop()` stays; a torn piece is still dropped and never counted in `skipped`). In `_read_chain` (line 302) keep a local `torn = False`, set `torn = torn or sl.torn` after `seen.add(identity)` so only slices actually read count, and pass it as the sixth argument of the final `AuditTail(...)`. The two early `AuditTail((), 0, (), False, "audit_unreadable")` returns keep the default. Adding the field makes `test_audit_tail_has_exactly_the_designed_fields` fail until Task 4 updates it, so Phase 2 is committed as one unit (review finding M6).

Covers: REQ-1105005, REQ-1105006

Acceptance criteria:
- `AuditTail` has the fields `lines`, `skipped`, `files_read`, `exhausted`, `read_error` and `torn`, with `torn` defaulting to false; `lines`, `skipped`, `files_read`, `exhausted` and `read_error` keep their meaning and values for every input.
- The bytes read, `STATUS_TAIL_BYTES`, the budget arithmetic, the `.1` joining rule, the identity guard and `read_history` behave as before: no extra open, stat, seek or read is added.
- A file whose final byte is not a newline gives `torn` true, including a window cut mid-line that holds no newline at all; a file ending with a newline and a cut first fragment gives `torn` false.
- The positional constructions at `audit.py` lines 331, 342 and 359 and the equality asserts at `tests/issue_watch/test_audit_reader.py` lines 302 and 599 stay valid without edits, and `tests/issue_watch/test_slo_helper.py` passes unedited.

## Task 4: Add reader tests for `torn`

Depends on: Task 3

Edit `tests/issue_watch/test_audit_reader.py`. Update `test_audit_tail_has_exactly_the_designed_fields` (line 706) so the expected field set includes `torn`. In `test_torn_final_line_is_not_returned_and_not_counted` (line 163) keep `skipped == 0` and add `torn is True`. Add rows, each asserting unchanged `lines`, `skipped`, `files_read` and `exhausted`: a clean final newline with a cut first fragment (`torn` false, `exhausted` true); a torn-only file within the budget (`files_read` not empty, `lines == ()`, `torn` true); good lines then a torn current ending; a valid current file with a torn end of `audit.jsonl.1`; a budget-cut window with no newline at all (`torn` true, `exhausted` true); and a missing file or an unreadable first file (`torn` false).

Covers: REQ-1105005

Acceptance criteria:
- The new rows pass and show that a torn ending is reported through `torn` while `skipped` stays 0, so a torn line is visible without being counted as a damaged complete line.
- `test_empty_current_file_counts_as_no_evidence` (line 306), the byte-budget, first-fragment, `.1` boundary and concurrent-rotation tests pass unedited, which shows the read budget and rotation boundary are intact.
- `uv run pytest tests/issue_watch/test_audit_reader.py tests/issue_watch/test_slo_helper.py -v` passes.

## Task 5: Add the evidence, discovery and skip-count reducers to `cycle.py`

Depends on: Task 4

Edit `src/superclaude/cli/issue_watch/cycle.py`; add these module-level private functions after `_roles_warning` and before `status_report`. They are pure (no I/O), take `tail` and are not wired into the report yet (design sections 3.2, 4.1, 4.2 and 4.3 of `./source.md`).

`_tail_evidence(tail, ignored_lines)` returns the first match of: `error` when `tail.read_error` is set; `missing` when `tail.files_read == ()`; `partial` when `tail.torn` or `ignored_lines > 0`; `limited` when `tail.exhausted`; else `complete`.

`_discovery_sample(tail)` returns `(count, sample, rejected_cycle_lines)` from one pass over `tail.lines` (oldest first, physical order) over lines with `kind == "cycle"`, first match wins: `classify_cycle(line)` is None adds 1 to rejected; `dry_run` true is ignored; `discovery_count` absent or null marks the sample aged; a present value that fails the test `type(v) is int and v >= 0` (a bool, a string, a list and a negative int all fail it) adds 1 to rejected and marks the sample aged (review finding M7); otherwise it becomes the new sample and clears the aged flag. `sample` is `unknown` when there is none, `previous` when aged, else `latest`. Warning lines are never a source.

`_skip_counts(tail)` returns `(counts, rejected_decision_lines)` from one pass, first match wins: `kind != "decision"` is skipped; `dry_run` not exactly a bool adds 1 to rejected; `dry_run` true is skipped; `predicates.valid_issue_number(line.get("issue"))` false adds 1 to rejected; `reason` not a `str` or not a key of `audit.REASON_TABLE` adds 1 to rejected and the text is never kept; `audit.REASON_TABLE[reason][0] == "skip"` (string equality, so `skip/warning` does not match) increments `counts[reason]`; any other kind is skipped. `counts` is ordered by reason name.

`_tail_facts(tail)` calls both reducers once, adds `tail.skipped` and both rejected counts to get `ignored_lines`, calls `_tail_evidence` once, and returns the two objects: `last_discovery = {count, sample, warning, evidence}` with `warning = count >= DISCOVERY_WARN` (the constant at line 47) or None when `count` is None, and `skip_counts = {by_reason, evidence, ignored_lines}`. When `tail.files_read == ()`, `count` is None, `sample` is `unknown`, `warning` is None and `by_reason` is None; when files were read `by_reason` is an object (possibly empty) even without a sample.

Covers: REQ-1105001, REQ-1105002, REQ-1105003, REQ-1105004, REQ-1105005

Acceptance criteria:
- A discovery count of 79 gives warning false and 80 gives warning true; a later valid count of 70 gives warning false (the warning clears with the displayed count); a count of 0 on the newest cycle is count 0 with sample `latest`.
- A later cycle without a count (for example a `truncated` cycle) keeps the older count labelled `previous`, never a new count; with no valid sample the count and warning are null and the sample is `unknown`.
- Two `not_approved` decisions and one `assigned_other` decision give `by_reason` `{assigned_other: 1, not_approved: 2}` in that order, independent of the cycle's exit code; the same issue skipped in three cycles counts 3.
- Dry-run decisions and cycle lines, decisions of any other kind (including `launch_unknown` and `operator_reset`), warning lines, unknown or unhashable reasons and malformed records add nothing to `by_reason`; rejected records raise `ignored_lines` and the evidence to `partial`, and no audit text reaches the result.
- Damage and a budget cut together give `partial`; a zero-byte or missing file gives `missing` with null values, never a zero; a torn ending gives `partial`; an error after data keeps the numbers read and tags them `error`.
- No function has a parameter named `audit`, no list of reason names appears in the code, and `tests/issue_watch` still passes because nothing is wired into the report yet.

## Task 6: Add unit tests for the reducers

Depends on: Task 5

Edit `tests/issue_watch/test_cycle.py`. Add tests over hand-built `audit.AuditTail` values (no files): a `_tail_evidence` table with one row per rule and the combined cases (damage plus a cut gives `partial`, an error after data gives `error` with numbers, a streak that is `complete` while the tail evidence is `limited`); a `_discovery_sample` table (no sample, explicit 0, 79, 80, above 80, 80 then 79, 80 then 0, a newer `truncated` line with and without an earlier sample, a newer line whose count is `true`, `"85"`, `-1` or a list, a newer cycle line whose `exit` is a string, a malformed cycle line older than the sample, a present null count, dry-run cycles only, a newer dry-run cycle, a warning-only count, reversed timestamps so physical order wins); a `_skip_counts` table with one parametrised row per rule of the ladder in Task 5 (issue values `0`, `-5`, `predicates.MAX_ISSUE_NUMBER + 1`, `true` and `"7"`), the 2-and-1 example, three cycles of one issue, skips inside an exit-0 cycle and decisions with no following `cycle` line, and list and dict reasons; one counted decision per reason of the derived set `{r for r, (k, _) in audit.REASON_TABLE.items() if k == "skip"}`; and `monkeypatch.setitem(audit.REASON_TABLE, "zz_new_skip", ("skip", 0))` with a raw dict appended through `AuditLog.append`, counted, and the same with kind `entry`, not counted. Add one fixture where `tail.skipped`, decision rejections and cycle rejections add up in `ignored_lines`, and a decisions-only fixture (non-null `by_reason`, null discovery, sample `unknown`).

Covers: REQ-1105001, REQ-1105002, REQ-1105003, REQ-1105004, REQ-1105005

Acceptance criteria:
- Every row of the tables passes and each row names its expected count, sample, warning, evidence and rejected count exactly.
- The derived-set test counts one decision per skip reason without naming any reason, and the synthetic-reason test shows a new kind-`skip` reason is counted with no edit to code or tests.
- No test pins the members or the size of the live skip set: the new tests contain no list, set or tuple of reason names other than the derived expression `{r for r, (k, _) in audit.REASON_TABLE.items() if k == "skip"}` and the one synthetic reason; single reason names used as fixture data (for example `not_approved` and `assigned_other` in the 2-and-1 example) are allowed.
- `uv run pytest tests/issue_watch/test_cycle.py -v` passes.

## Phase 3: Report and text output

## Task 7: Add `last_discovery` and `skip_counts` to `status_report`

Depends on: Task 6

Edit `src/superclaude/cli/issue_watch/cycle.py`. In `status_report` (line 2366) unpack `last_discovery, skip_counts = _tail_facts(tail)` after the entry loop and add both to the returned dict, so the report has twelve keys. `status_report` must not mention the module name `audit` in its body beyond passing its own parameter to `_status_tail`. Update the docstring: one read through `_status_tail`, the two new keys, and the evidence tokens. The signature and the parameter name `audit` do not change.

Covers: REQ-1105001, REQ-1105002, REQ-1105003, REQ-1105006

Acceptance criteria:
- `status_report` returns the ten existing keys unchanged plus `last_discovery` and `skip_counts`; with the two new keys removed, the dictionary equals what the code returned before this plan for every existing status test.
- With no audit file or `audit=None` the objects are `{"count": null, "evidence": "missing", "sample": "unknown", "warning": null}` and `{"by_reason": null, "evidence": "missing", "ignored_lines": 0}`; with a real log holding a skip decision and a cycle line with a sample both objects are filled (no `AttributeError` from the name `audit`).
- Health, `cycle_streak` and exit selection in `status_command` (`cli.py` line 230) are unchanged: a count of 85, many skips and `limited` or `partial` evidence on a healthy store still exits 0.
- Reading status creates no audit file and writes nothing.

## Task 8: Print the two new lines in `_print_status`

Depends on: Task 7

Edit `src/superclaude/cli/issue_watch/cli.py` (design sections 3.4 and 5.2 of `./source.md`). Add private `_evidence_tag(evidence, ignored=0)` returning an empty string for `complete`, else ` [evidence: <token>]`, or ` [evidence: <token>; ignored lines: <n>]` when `ignored > 0`. In `_print_status` (line 160), after the `approver roles unreadable` block (lines 175 to 180) and before `counts:` (line 181), print `last discovery: ` followed by `unknown` when the count is null else the count, then `, previous sample` when the sample is `previous`, then ` (warning: <cycle.DISCOVERY_WARN> or more)` when the warning is true, then the evidence tag (no ignored count); and `skips in audit tail: ` followed by `unknown` when `by_reason` is null, `none` when it is empty, else `reason=n` pairs in ascending reason order joined by `, `, then the evidence tag with the ignored count. Read only keys of the report dict; print the threshold from the constant, never a literal 80.

Covers: REQ-1105001, REQ-1105003

Acceptance criteria:
- With no audit file the output holds exactly `last discovery: unknown [evidence: missing]` and `skips in audit tail: unknown [evidence: missing]` between `bad cycles in a row: 0 [evidence: missing]` and `counts:`.
- The example of two `not_approved` and one `assigned_other` prints `skips in audit tail: assigned_other=1, not_approved=2` with no tag when the evidence is `complete`; a retained earlier sample prints `last discovery: 85, previous sample (warning: 80 or more)`.
- An empty `by_reason` with evidence `partial` prints `none [evidence: partial]` and with ignored lines prints `[evidence: partial; ignored lines: 1]`, so a qualified observation is never shown as a verified zero.
- `status_command` and the exit rule are unchanged, and no text from an audit file is printed.

## Task 9: Update the CLI tests for the new keys and lines

Depends on: Task 8

Edit `tests/issue_watch/test_cli.py`. In `test_status_json_has_exactly_the_design_fields` (line 1189) add `last_discovery` and `skip_counts` to the expected key set and to the full equality with the no-audit-file shapes of Task 7. In `test_status_text_lists_stale_entries_and_the_retry_commands` (line 1264) add the two lines of Task 8 between the streak line and `counts:`. Add a test that pins the paired example exactly in both formats. Fixture: a healthy store (last completed cycle 120 seconds before the fixed clock, no entries, no retry) and an audit tail, oldest first, of real-run lines written with the helpers of `audit.py`: decision for issue 11 with reason `not_approved`, decision for issue 12 with reason `not_approved`, decision for issue 13 with reason `assigned_other`, a `cycle` line (exit 0, reason `cycle_complete`) with `discovery_count` 85, then a `cycle` line (exit 4, reason `truncated`) without a count. Expected `status --json`: `last_discovery` is `{"count": 85, "evidence": "complete", "sample": "previous", "warning": true}`; `skip_counts` is `{"by_reason": {"assigned_other": 1, "not_approved": 2}, "evidence": "complete", "ignored_lines": 0}`; `cycle_streak` has count 1, alert false, last_bad_reason `truncated`, window_complete true, skipped_lines 0, unknown_exits 0 and evidence `complete`. Expected text lines, in this order: `bad cycles in a row: 1`, `last discovery: 85, previous sample (warning: 80 or more)`, `skips in audit tail: assigned_other=1, not_approved=2`, then `counts: none`. Add tests that text and JSON rendered from one fixture agree on count, warning, breakdown and evidence; that the four printed evidence tokens `error`, `missing`, `partial` and `limited` appear on both lines and that evidence `complete` prints no tag on either line (keep this set apart from the five tokens of the JSON; review finding M4); that the `; ignored lines: <n>` tag appears on the skips line only; and that a healthy store with count 85, skips and `limited` or `partial` evidence exits 0. New cases with an audit file present, in both formats, assert unchanged file mtimes and `runner_calls == []`.

Covers: REQ-1105001, REQ-1105003, REQ-1105006, REQ-1105007

Acceptance criteria:
- The updated exact-fields test and text test pass, and the JSON values and text lines of the paired example match the expected values above exactly.
- `test_status_leaves_every_mtime_unchanged_and_creates_no_audit_file__fr021` (line 1622), `test_status_runs_while_the_lock_is_held_and_changes_nothing` (line 2088), `test_status_with_the_lock_held_and_no_audit_file_creates_none` (line 2099) and `test_an_empty_audit_log_with_a_healthy_store_exits_0_with_missing_evidence` (line 2018) pass unedited; the new cases show status takes no lock, writes no file and makes no GitHub or Orca call.
- `tests/issue_watch/test_security_invariants.py` passes unedited, which shows the watcher still makes no GitHub write and adds no label code.
- `uv run pytest tests/issue_watch/test_cli.py -v` passes.

## Task 10: Add status-level tests over real audit files

Depends on: Task 9

Edit `tests/issue_watch/test_cycle.py`. Add tests that call `cycle.status_report` with a real `AuditLog` over files in the temporary state directory: an `audit.jsonl` larger than `STATUS_TAIL_BYTES` gives evidence `limited`; an `audit.jsonl` of exactly `STATUS_TAIL_BYTES` with no `.1` gives `limited` (the file is made of complete JSON object lines, each with a string `kind` and ending in a newline, totalling exactly `STATUS_TAIL_BYTES`, so that `torn` is false and `ignored_lines` is 0; review finding M5); a sample in `audit.jsonl.1` with a newer no-count cycle in `audit.jsonl` gives sample `previous`; a torn current ending gives `partial` and a verified-looking `{}` is never `complete`; a failure to open `audit.jsonl.1` after `audit.jsonl` was read gives `error` with the numbers read; a decision-only file gives non-null `by_reason` and `unknown` discovery; and the store-first rule still lets a store error win.

Covers: REQ-1105002, REQ-1105005

Acceptance criteria:
- Each case asserts the exact `last_discovery` and `skip_counts` objects, including evidence, so budget-limited, torn and unreadable evidence is never reported as a complete zero count.
- A retained sample older than a newer cycle without a count is labelled `previous`, never shown as a new count.
- `uv run pytest tests/issue_watch/test_cycle.py -v` passes.

## Task 11: Add the hostile-text canary test for both formats

Depends on: Task 10

Edit `tests/issue_watch/test_no_text.py`, modelled on `test_slo_prints_only_the_closed_key_set_over_audit_lines_that_carry_text` (line 659): build `run = Run(tmp_path, tmp_state, monkeypatch)`, write hand-built JSON lines to `run.state_dir / "audit.jsonl"`, and check every entry of `run.outputs` for the canary `STEM` as that test does. The lines are decision lines whose `reason`, `issue`, `note`, `approver_detail` and an extra key carry the canary `SENT`, decision lines whose `reason` is a list and a dict, one valid `not_approved` decision and one valid cycle line with `discovery_count`. Run `run.command("status", "status")` and `run.command("status --json", "status", "--json")` directly; do not call `run.status()`, because it also runs `slo`, which is outside this change.

Covers: REQ-1105004

Acceptance criteria:
- The canary string appears in neither the text nor the JSON output; the dropped lines show only as an increase of `skip_counts.ignored_lines`.
- Arbitrary audit text, unknown reason strings and malformed records cannot inflate `by_reason` or leak into either format.
- `uv run pytest tests/issue_watch/test_no_text.py -v` passes.

## Phase 4: Documentation

## Task 12: Document the new fields in the runbook

Depends on: Task 11

Edit `docs/designs/issue-watcher-setup.md` (design section 7 of `./source.md`). In section 10.4 (line 679; find each place in this task by its heading or the quoted sentence, because the rows it inserts move the later line numbers, review finding M8): add table rows `last_discovery` and `skip_counts` with the field meanings of design section 3.2 (count, `latest`/`previous`/`unknown` sample, warning at the `DISCOVERY_WARN` threshold of 80, `by_reason`, `evidence`, `ignored_lines`); add the missing `approver_roles_warning` row (the table has nine rows and omits it); replace the sentence "The text form prints the same facts, one per line" (line 695) with one that names the two new lines and shows the text sample. Also in 10.4 add short statements of: the counting window (the retained tail, at most 256 KiB across `audit.jsonl` and `audit.jsonl.1`, its time span varies with log volume, `.2` to `.4` are never read); occurrences, not unique issues; counts are recorded skip-decision occurrences; dry runs are excluded; which decision lines count (kind `skip` in the reason table; `operator_reset`, launch outcomes and warnings do not) and that a new skip reason is counted automatically; the five evidence tokens in order (`error`, `missing`, `partial`, `limited`, `complete`) with `limited` the usual reading once `audit.jsonl` passes 256 KiB, `partial` for damaged, rejected or torn input (one torn fragment at the end of `audit.jsonl.1` can keep it on until `audit.jsonl` grows past 256 KiB), `complete` meaning the read window only and not that every skip was recorded (to look for lost lines, check the stderr fallback lines as the `stderr_fallback_seen` check of `cycle.shadow_acceptance` does); a null count and null breakdown for `missing`, never 0; that `status` takes no lock, so during a cycle write the counts can include that cycle's decisions while `last_discovery` still shows the previous cycle's count; and that `retry[].retry_reason` still takes the newest skip including dry runs while the new counts exclude dry runs. In section 10.3 (line 657) add that the `cycle` line's `discovery_count` is the sample `status` shows, the `discovery_count` warning line is written only at 80 or more, and `status` counts `decision` lines from this log. In section 10.1 add one sentence that the discovery warning and the skip counts never change an exit code. In section 12 add one bullet beside the bullet at line 862 that the 80 warning and the skip counts are informational, never change the exit code and never remove the trigger label. Do not edit sections 10.5, 10.6, the approval material, the exit 4 bullet of 10.1 that tells operators to remove the trigger label, or the label rule and command in section 13.

Covers: REQ-1105008, REQ-1105007

Acceptance criteria:
- The runbook documents the added fields, the text output, the counting window and the missing-evidence behaviour exactly as built in Tasks 5 to 8, with no statement the code does not support.
- Section 10.4 lists all twelve `status --json` keys, including the previously missing `approver_roles_warning`.
- The lines about removing the trigger label from claimed issues (section 10.1 exit 4 bullet, section 13 label rule and its command) are unchanged, and the new text says the counts never remove the trigger label.
- No tracked file under `.claude/` is changed; the sync check is left to the last task. (review finding M3)

## Task 13: Document the new keys in the design document

Depends on: Task 12

Edit `docs/designs/issue-watcher.md` section 10.2 (line 742). In the `status --json` field table (rows at lines 750 to 758) add rows `last_discovery` and `skip_counts` with their object fields and the source (the one audit tail read through `cycle._status_tail`), and an `approver_roles_warning` row if the table lacks one. Update the sentence in the section's first paragraph that names the audit tail read so it says one read feeds the streak, the retry reasons, the roles warning and the two new objects. Do not edit the SLO sections.

Covers: REQ-1105008

Acceptance criteria:
- The field table lists all twelve keys and names the single shared audit tail read.
- The section still states that status reads local files only, takes no lock, writes nothing and calls neither GitHub nor Orca, and that the read budget is at most 256 KiB across the two files.
- The SLO sections of that document are unchanged.
- Before the pull request, `make sync-dev` is run (its output under `.claude/` is gitignored and never staged), then the full `uv run pytest`, `make lint` and `make verify-sync` all pass. (review finding M3)
