---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-c1C3Source-20261208-174549
version: "1"
priority: Medium
created_date: "2026-12-08"
---

# Let the relay scan certify a short session, and make the next paid-run failure explain itself (issue 1142, second follow-up)

Source: ./source.md
Goal: The question first (source section 1): C1 and C3 of the paid rerun are one product defect, not a harness bug and not a wrong expectation. The sweep reads only the last 256 KiB of a transcript, and every current Claude Code session starts with about a megabyte of fixed records (one `instructions` attachment alone is 685,827 bytes), so a short session with no human reply in that tail reads as "ask coverage unknown", the relay scan is `coverage-unknown`, and `store.observe` never closes an ask (`reply_observed` needs a complete scan). This plan widens the window in a bounded, measured way, makes a failing relay pass name its cause, and prepares one gated paid run that shows whether the scan is now `complete`.

## Constraints

- Scope: `src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/models.py` (a comment), `src/superclaude/cli/asks/relay.py` (one additive summary key), `tests/sweep/`, `tests/asks/`, `tests/paid/`, `docs/user-guide/commands.md` and this package. `src/superclaude/core/WORKER-CONTRACT.md` stays as it is (its S14 rule, "a cut tail is known only when a person's reply is in it", is unchanged). No `.claude/` path is edited or staged; the one permitted `.claude/` write is `make sync-dev`, which rewrites only gitignored `.claude/` copies and stages nothing, and only when `make test` fails on the stale-copy check (Task 5).
- Tasks 1 to 5 are free: no model call, no spend. Task 6 is the only spend and starts only on the go of the coordinator (COORD-IronClaude), as its stop rule says. The owner's standing rule (relayed 2026-12-08) is that live runs are approved; the repo default caps of `tests/paid/budget.py` apply (25 USD, 22 USD admission, 600 calls, 540 admission, at most 2 failed cases) and no `IRONCLAUDE_PAID_*` cap variable is set.
- Task 6 runs C0 to C6 once and is never repeated: no second run to chase a green result, and a failed case is a finding.
- The work goes on branch `ironbelly/issue-1142-c1c3` (from `origin/integration`). The executor commits nothing and opens no pull request. After Task 6, outside the executor, the pull request is opened with `/sc:pr-submit --monitor 3` into `integration` on IronbellyOrg/IronClaude; its commit also holds the untracked evidence folders `.dev/issues/1142/` and `.dev/reflect/pre-briefFixSource-20261208152948/` and this plan's own review output; `.dev/tasks` is staged; no merge, no issue close, no tag.
- This changes a documented product limit (the 256 KiB window is a value "proposed (DESIGN 17 open item 19)"), so the owner may prefer another design; the plan is implemented only on the coordinator's go.
- UNVERIFIED until settled: that a 4 MiB window keeps one sweep inside its 90 s budget (Task 3); that C1's own relay pass was `coverage-unknown` for the same reason (its summary was never saved; Task 5 saves it); that with a complete scan C1 reaches `reply_observed` and C3 passes (Task 6); and whether the wider-than-asks coverage scope, recorded in the source and not fixed here, hits a real coordinator.
- Tests to change are named, never given by line number, because earlier tasks move the lines; re-grep before editing.

## Phase 1: The cut-tail window

## Task 1: Read transcripts up to 4 MiB whole, with the fixture that reproduces the evidence

Source requirements R1 and R2. In `src/superclaude/cli/sweep/probes.py` change `TRANSCRIPT_TAIL = 256 * 1024` to `4 * 1024 * 1024` (same name, same rule over the window: a larger file is cut at the window, the first partial line is dropped and `tail_complete` is False); update the comment of that constant and the docstring of `read_transcript_tail` ("The last 256 KiB ...") so they state the new value, and the comment on `TranscriptTail.first_record_ts` in `src/superclaude/cli/sweep/models.py` ("for a file over 256 KiB") so it says "over the window". Nothing else in the sweep changes.

Write the new test first, run it against the old value, and save that failing output to `./artifacts/t1-before.log`: in `tests/sweep/test_asks.py` add a test (name it for the shape, for example `test_a_short_session_behind_a_huge_fixed_record_is_known`) that builds a transcript whose first record is an `attachment` record of type `instructions` padded to 300 KiB (over the old window, under the new one), then one human `user` record and two `assistant` text records (no human record after them), and asserts `tail_complete is True` and `ask_coverage_unknown is False`; a second case of the same test pads that first record to `TRANSCRIPT_TAIL + 1` bytes and asserts `tail_complete is False` and `ask_coverage_unknown is True`, so the rule over the window is shown unchanged.

Tests that state or build around the old value change as named (re-grep for `256` and `TRANSCRIPT_TAIL` first): in `tests/sweep/test_probes_allowlist.py`, `test_byte_limits_are_pinned` (asserts `probes.TRANSCRIPT_TAIL == 4 * MIB`), `test_transcript_tail_boundary` (builds `256 * KIB + delta`: build it from `probes.TRANSCRIPT_TAIL + delta`), and `test_read_transcript_tail_first_record_ts_over_256k` (its records must exceed the window: build them from `probes.TRANSCRIPT_TAIL` and drop "256k" from its name); in `tests/sweep/test_asks.py`, `test_a_cut_tail_is_known_only_when_a_person_replied_in_it` (its 120 records of 4000 bytes are no longer over the window: size them from `TRANSCRIPT_TAIL`) and `test_ask_cut_off_by_the_first_line_drop_yields_no_ask_and_keeps_tail_incomplete` (it already scales with `TRANSCRIPT_TAIL`: keep it passing). Dependents that must keep working: `_read_transcripts` and `_transcript` in `probes.py`; `_join_path_b` in `src/superclaude/cli/sweep/classify.py`, which reads `tail_complete` and `first_record_ts` (a transcript between 256 KiB and the window now joins on its true first record time); the copies of `ask_coverage_unknown` in `classify.py` and the unknown-row lists in `src/superclaude/cli/sweep/report.py`; and the tests that call `read_transcript_tail`, namely the truncated and unreadable ones in `tests/sweep/test_classify.py` and `tests/sweep/test_terminal_ask.py`.

Acceptance criteria:
- `./artifacts/t1-before.log` shows the new test failing on the old 256 KiB value, with the assertion on `tail_complete` or `ask_coverage_unknown`.
- `TRANSCRIPT_TAIL` in `src/superclaude/cli/sweep/probes.py` is `4 * 1024 * 1024`, `test_byte_limits_are_pinned` asserts it, and the new test passes for both of its cases.
- The tests named above are changed to follow the constant, none is deleted, and `uv run pytest tests/sweep -q` passes.
- No other behaviour of `read_transcript_tail` changed: the file under the window is read whole, the file over it is cut with the first partial line dropped (`test_transcript_tail_boundary` shows both sides of the new boundary).

## Task 2: State the new limit in the user guide

Depends on: Task 1

Source requirement R2. In `docs/user-guide/commands.md`, the bullet that says "The size limits (1 MiB for a contract, 256 KiB of a transcript tail, 8 MiB of command output) are proposed values" now says 4 MiB for the transcript tail and keeps the words "proposed values". Do not touch the design documents under `docs/designs/`, which record the original proposal.

Acceptance criteria:
- The bullet in `docs/user-guide/commands.md` names 4 MiB of a transcript tail and still calls the limits proposed values; `grep -n '256 KiB of a transcript tail' docs/user-guide/commands.md` finds nothing.
- No other line of that file changed and no file under `docs/designs/` changed.

## Phase 2: Cost and side effects

## Task 3: Measure the sweep with the new window and keep it inside its budget

Depends on: Task 1

Source requirement R3. Run one read-only `superclaude sweep run --output <this checkout>/.dev/sweeps/probe-1142-c1c3-after` (it writes only that folder, which git ignores) and save the facts to `./artifacts/t3-sweep-cost.md`: the wall time, `ask_coverage.complete`, the number of `unknown_rows`, the `summary.counts` of the report and the unscanned rows whose reason is the time budget. Put them next to the values measured before the change and quoted in the source (wall time 86 s, `complete` false, 73 unknown rows of 151 transcript rows, counts 1 waiting on a person, 1 finished, 674 could not determine, total 676). The host changes between runs, so say which differences come from the host (a different number of sessions) and which from the window; do not claim more than the two runs show. Describe any change in the classification counts, without hiding it (the join of `_join_path_b` in `src/superclaude/cli/sweep/classify.py` now sees the first record time of transcripts between 256 KiB and the window).

If the run takes 90 s or more, or shows an unscanned row with the time-budget reason that the "before" run did not have, lower `TRANSCRIPT_TAIL` in `src/superclaude/cli/sweep/probes.py` to 2 MiB, then to 1 MiB if needed, update `test_byte_limits_are_pinned` and the user-guide bullet of Task 2 to the final value, re-run the sweep, and record the final value and its run in the same file.

Acceptance criteria:
- `./artifacts/t3-sweep-cost.md` holds the before and after values listed above, with the command and the time of each run.
- The recorded final run took under 90 s and shows no new time-budget unscanned row; the final window value in `probes.py`, `test_byte_limits_are_pinned` and `docs/user-guide/commands.md` agree.
- If the window was lowered, `uv run pytest tests/sweep -q` passes again with the lowered value.

## Phase 3: The next failure explains itself

## Task 4: Add the unknown-row count to the relay summary

Depends on: Task 3

Source requirement R4(a). In `src/superclaude/cli/asks/relay.py`, function `send`: when the scan is `coverage-unknown` and the sweep payload's `ask_coverage` is a dict whose `unknown_rows` is a list, add the key `unknown_rows` (the length of that list) to the summary; add nothing when the scan is complete, when the payload has no `ask_coverage` (an older sweep) or when `unknown_rows` is not a list. The keys `scan`, `relayed`, `failed`, `skipped` and their values do not change. In `tests/asks/test_asks.py` add tests beside the existing `send` tests (for example `test_send_relays_each_ask_once_with_the_question_and_options_in_order`): an incomplete payload with two unknown rows gives `scan: coverage-unknown` and `unknown_rows: 2`; a complete payload has no `unknown_rows` key; a payload without `ask_coverage` has none. In `tests/paid/test_harness.py` add one case to the `parse_relay_summary` tests showing that a summary with the extra `unknown_rows` key still parses to the same four keys plus that key.

Dependents that must keep working: `relay_command` in `src/superclaude/cli/asks/commands.py` (it prints the summary), `parse_relay_summary` in `tests/paid/harness.py` (read by `Suite.relay_pass_summary` and `sender_summary`), and the existing `send` tests in `tests/asks/test_asks.py`.

Acceptance criteria:
- The three new `send` tests pass and show the key present only for the incomplete case; the existing `send` tests pass unchanged.
- The new `parse_relay_summary` case passes, and `uv run pytest tests/asks tests/paid -q` passes.

## Task 5: Save the relay pass summaries in the case evidence and name the cause in the failure, then run the free gates

Depends on: Task 4

Source requirement R4(b). In `tests/paid/test_terminal_asks_real.py`, in the C1 case, replace the two `suite.relay_pass()` calls that come before the `resolution` assertions (the pass after the `continue` nudge and the pass after "Use format A.") with `suite.relay_pass_summary()`, append each returned summary (or `None`) to a list `notes["relay_pass_summaries"]` before the assertion, and put the pass's `scan` value and `unknown_rows` in the messages of the two `resolution` assertions ("closed by an injected nudge", "not closed by a real answer"). In the C3 case, append each pass summary to the same note and in `c3_pass_clean` add `unknown_rows` to the message of the `scan` assertion; the string `code, summary = suite.relay_pass_summary()` stays in the C3 case, because `test_c3_accepts_a_complete_scan_that_relayed_nothing_and_the_old_check_is_gone` in `tests/paid/test_harness.py` pins it. The C0 sender summary is already stored by the C0 case; leave it.

Dependents: the fake suites in `tests/paid/test_harness.py` that define `relay_pass` for the C1 flow (re-grep for `def relay_pass` and `suite.relay_pass =`) must also define `relay_pass_summary`; `test_relay_pass_summary_is_cut_under_the_terminal_lock` and `test_relay_pass_summary_is_the_summary_of_that_pass_alone` must keep passing. Add free tests: a C1 run with a stub suite whose `relay_pass_summary` returns `{"scan": "coverage-unknown", "unknown_rows": 3, ...}` fails with an `AssertionError` whose text names `coverage-unknown` and 3 and leaves both summaries in the saved case notes; `c3_pass_clean` with that summary fails with a text that names 3.

Run the free gates last and save their logs under `./artifacts/` (`t5-tests.log`, `t5-lint.log`, `t5-make-test.log`): `uv run pytest tests/sweep tests/asks tests/paid -q`, `make lint`, `uv run ruff format --check src/ tests/`, `make test`. If `make test` fails only on `tests/cli/test_verify_sync_hooks.py` because the gitignored `.claude/` copy is stale, run `make sync-dev` (the one permitted `.claude/` write), re-run that file only and record both results; any other failure is a failure of this task.

Acceptance criteria:
- In the C1 case both relay passes use `suite.relay_pass_summary()`, store their summaries in `notes["relay_pass_summaries"]`, and the two `resolution` assertion messages name the scan value and `unknown_rows`; the C3 case stores its three summaries and `c3_pass_clean` names `unknown_rows`.
- The new free tests pass, and the named existing tests still pass.
- `./artifacts/t5-tests.log`, `./artifacts/t5-lint.log` and `./artifacts/t5-make-test.log` show the four commands passing (or the single permitted `make sync-dev` repair with its re-run recorded).
- `git status --short` shows no changed path outside the scope listed in the Constraints and no `.claude/` path.

## Phase 4: One gated paid run

## Task 6: Run the paid suite once after the coordinator's go and report the result

Depends on: Task 5

Source requirement R5. Stop rule first: this task starts only when the coordinator (COORD-IronClaude) has sent the go for the paid run in this session; write its words and the time to `./artifacts/go.md`. Without that file, end this task as blocked with that reason, spend nothing and report to the coordinator.

Before any spend, record in `./artifacts/rerun-report.md` that these pass: `uv run pytest tests/paid -q`, `uv run pytest tests/paid/test_terminal_asks_real.py --collect-only -q` (seven cases), `make lint` and `make test` (cite the logs of Task 5). Create the folder `./artifacts/evidence`. Then run once, from the repository root, exactly: `IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE=<this package's ./artifacts/evidence folder as an absolute path> uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -s -rP`, under the repo default caps; run only that test file so `tests/paid/test_gate_canary.py` does not run. If the switches or credentials are not available, end the task as blocked with that reason and do not fake evidence. "Stop" means: do not start another run. A failed assertion only fails its case; the suite itself stops after two failed cases (`MAX_FAILED_CASES = 2` in `tests/paid/budget.py`), and the later cases are reported as skipped with that reason; a cap that refuses a case is recorded as that case's result.

`./artifacts/rerun-report.md` holds, in this order: the answer to the question first (did the relay scan become `complete`, from the `relay_pass_summaries` and the C0 sender summary of the case evidence; did C1 reach `reply_observed`; did C3 pass; if the scan is still `coverage-unknown`, the `unknown_rows` count and what the evidence says the cause is, without a second run); then the exact command, the spend from the case evidence, each case result with the body its relay message printed (from the `-s` or `-rP` output or `relay-messages.txt` in the evidence folder), the `coordinator_tools` list of each case (write "absent: transcript not resolved" where the key is missing), the first-time gates table (the gates `c1_nudge`, `c1_answer`, `c2_pending`, `c4_one_row`, `c5_find_runs`, `c6_settlement` with their notes, and "not reached" for a case that did not run), the value recorded for the type of C4's push message and the ledger `receipt` against the transport `msg_` id (no equality asserted), and, when C4 ran, the paths of the title and sweep captures with whether the `paid-test:` prefix survived in `terminal.title` at ask and at end. It states whether the coordinator opened a question menu in any case. Write `./artifacts/u3-gate-inputs.md` with those capture paths and the observation only; the gate decision itself belongs to the coordinator.

Acceptance criteria:
- `./artifacts/go.md` exists, or the task ended as blocked with the missing-go reason and no spend.
- When `./artifacts/go.md` exists: `./artifacts/rerun-report.md` and `./artifacts/u3-gate-inputs.md` exist, cite the evidence folder paths, open with the answer to the question, show the pre-spend results, the exact command, the first-time gates table and the result of each of C0 to C6 (a skipped case says why).
- The command ran once: the report shows one start time and no second run; a failed case is reported as a finding, not retried.
- `git status --short` shows no change under `src/superclaude/cli/asks/` made by this task.
