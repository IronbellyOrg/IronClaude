---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-issueSummary-20261203-072255
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Issue 1118: close the four open review findings of PR 1117 and run the paid relay cases C1 to C6

Source: ./source.md
Goal: The sweep detector compares marker and Bash questions as whole questions, the paid suite's C5 busy check is exact and holds at relay time, the automation's spend is inside the budget window, the test coordinator reliably prints the `[ASK-RELAY]` line, and the paid cases C0 to C6 have a recorded PASS or FAIL.

## Constraints

- Start from origin/integration (PR 1117 is merged, commit 806810a3a); this worktree already has it.
- The owner lifted the budget cap for this issue's paid runs, and live model runs that are part of this plan are approved. Any flip of a setting still needs its own card.
- Work only on the four findings, the `[ASK-RELAY]` line and the paid rerun. Findings 1 to 4 are fixed and unit-tested without paid spend before any paid run.
- Planned default for the open `[ASK-RELAY]` decision: keep the model coordinator and harden its brief (option a), and make a missing line fail fast with the transcript tail attached (option c). Having the harness print the line itself (option b) changes what case C1 proves and is not used without the owner's approval in chat.
- Paid cases C0 to C6 run under the suite's existing rules: `--paid-run` and `IRONCLAUDE_PAID_RUN=1`, no Opus model id, a skipped case is never a pass.
- Python is run with `uv run` only.

## Phase 1: Sweep detector compares whole questions

## Task 1: Replace the substring marker comparison in `is_copy` with a whole-question comparison

In `src/superclaude/cli/sweep/asks.py`, `detect_asks` defines the inner function `is_copy` (about line 341) that treats a marker ask as a copy of a Bash ask when `q in ask.question or ask.question in q`. Replace that test with equality of the two whole questions after `strip`, whitespace collapse and case fold, so a short Bash question no longer hides a longer marker that contains it. Keep the same-exchange rule (no human reply between the two records) and keep `_strip_marker` (about line 234) as the only prefix handling: a `DECISION NEEDED:` prefix is the only difference allowed.

Add a test in `tests/sweep/test_asks.py`, next to `test_a_marker_line_that_repeats_the_bash_question_is_the_same_ask` (about line 209): a marker "DECISION NEEDED: Use A or B?" and a Bash ask whose question is "Use A", in the same exchange, give two asks (the `tu:` ask and the `rec:` marker ask). Keep `test_a_marker_copy_of_an_answered_bash_ask_does_not_come_back` and `test_a_later_independent_marker_with_the_same_words_is_still_an_ask` passing unchanged.

Acceptance criteria:
- `uv run pytest tests/sweep/test_asks.py -v` passes, including the new "Use A" versus "Use A or B?" test, which fails on the old substring code.
- A marker that repeats the Bash question word for word (differing only in case, surrounding space or the `DECISION NEEDED:` prefix) is still one ask, the `tu:` one.
- `uv run pytest tests/sweep -v` passes, so the only production caller of `detect_asks` (`src/superclaude/cli/sweep/probes.py`, about line 898) and its tests (`tests/sweep/test_terminal_ask.py`, `tests/sweep/test_asks.py`) keep working.
- `uv run pytest tests/asks/test_asks.py tests/skills/test_api_error_recovery_run.py -v` passes, so the other tests touched by PR 1117 stay green.

## Phase 2: C5 sleep check matches the command exactly

## Task 2: Make `outstanding_bash` match the command exactly instead of by substring

In `tests/paid/timing.py`, `outstanding_bash(path, needle)` (about line 205) returns the first Bash tool use whose command satisfies `needle in c` and has no tool result. Change the match to the whole command after `strip` (so `echo sleep 240`, `sleep 2400` and a command that only mentions the words do not match). Keep the signature, so the caller in `tests/paid/test_terminal_asks_real.py` (C5, about line 371) needs no change.

Extend `test_an_outstanding_bash_call_needs_its_tool_use_and_no_result` in `tests/paid/test_harness.py` (about line 380): `echo sleep 240` has no match for `sleep 240`, `sleep 240` with surrounding blank space matches, and the existing tool-use, tool-result and typed-prompt cases keep their results.

Acceptance criteria:
- `uv run pytest tests/paid/test_harness.py -v` passes, including the new `echo sleep 240` and `sleep 2400` no-match asserts, which fail on the old code.
- `outstanding_bash` has exactly two callers, `tests/paid/test_terminal_asks_real.py` and `tests/paid/test_harness.py`, and both still import and call it with the same arguments.

## Phase 3: C5 proves the coordinator was busy when the relay arrived

## Task 3: Check the busy window at relay time, not once before the worker starts

Depends on: Task 2

In `tests/paid/timing.py` add a helper that returns the coordinator's Bash window for a command: the time of the tool use and the time of its tool result (open-ended when the result has not arrived), using the same `parse_time` import the module already has. In `tests/paid/test_terminal_asks_real.py`, `test_c5_real_automation_with_coordinator_busy` (about lines 347-397) currently checks `busy` once (lines 371-381) and then starts `marker_worker`. After `delivered_within_limit`, read the mailbox arrival time of the ask with `timing.mailbox_arrival` and assert it lies inside the sleep window. Record the window and the arrival in `notes`. If the arrival is outside the window the case FAILS with a message saying the coordinator was not busy at relay time; it is never recorded as a pass. Keep the existing 90-second wait and the single-relay assert.

Add unit tests in `tests/paid/test_harness.py` with a built transcript: an arrival inside the window, an arrival after the tool result, an arrival before the tool use, and a window whose result has not arrived.

Acceptance criteria:
- `uv run pytest tests/paid/test_harness.py -v` passes with the four window tests; the after-result and before-tool-use cases are reported as not busy.
- `uv run pytest tests/paid -v --collect-only` still lists all seven cases C0 to C6 (collection needs no paid switch).
- C5's notes carry the sleep start, the sleep end (or open) and the mailbox arrival, so a recorded run shows the evidence.

## Phase 4: Automation spend stays inside the budget window

## Task 4: Take the budget window start before the automation is created

In `tests/paid/harness.py`, `install_real_net` sets `self.net_installed_at = time.time()` after `self.orca.call(*argv)` returns (about line 454), and `adopt_automation_sessions` drops every transcript whose `st_mtime` is before that value (about line 470). The automation's first run can write before the reply returns, so its spend escapes the budget. Take the start time before the create call, minus a small skew margin of 30 seconds held in a named module constant, and keep it in `net_installed_at`.

Add a test in `tests/paid/test_harness.py` next to `test_automation_sessions_join_the_budget_once` (about line 358): a fake projects folder with a transcript whose `st_mtime` lies between the start taken before create and the time the create call returns is adopted, and one older than the margin is not. The existing test, which sets `net_installed_at` by hand, keeps passing.

Acceptance criteria:
- `uv run pytest tests/paid/test_harness.py tests/paid/test_budget.py -v` passes, including the new between-the-two-times test, which fails on the old code.
- A transcript older than the start minus the margin is still left out, so unrelated old sessions in the scratch worktree folder are not billed to the suite.

## Phase 5: The test coordinator prints the `[ASK-RELAY]` line

## Task 5: Harden the coordinator brief so its reply starts with the relay line

In `tests/paid/harness.py`, `COORDINATOR_BRIEF` (about lines 66-79) asks the model coordinator to start its reply with the body's first line, which begins `[ASK-RELAY] ask1:`. C1 failed because the message reached the mailbox but the model did not print that line. Rewrite the brief's relay rule as an explicit procedure: the check output is read, the first line of the body for a message whose subject is Ask relay is copied exactly as the first characters of the very next reply text before any other text or tool call, and the rest of the body follows. Keep the loop, the 600000 ms Bash timeout, the `--ack` rule and the `[PUSH-SEEN]` rule for other messages. This is option a of the open decision; the harness itself never prints the line.

Add a test in `tests/paid/test_harness.py` that pins the brief's required parts as literal substrings (the `[ASK-RELAY] ask1:` first-line rule, the reply-text-first rule, the `--ack` rule and the `[PUSH-SEEN]` rule), so a later edit cannot drop them without a failing test.

Acceptance criteria:
- `uv run pytest tests/paid/test_harness.py -v` passes with the new brief test.
- The brief still names no model id and no absolute path, and `Suite` still passes it unchanged to the coordinator launch.

## Task 6: Fail fast on a missing `[ASK-RELAY]` line with the coordinator transcript tail attached

Depends on: Task 5

In `tests/paid/test_terminal_asks_real.py`, `delivered_within_limit` (about lines 108-121) already fails when `suite.wait_relay` finds no printed line and records the mailbox arrival separately. Add to its failure message, and to `notes`, the last assistant text lines of the coordinator transcript (a bounded tail of 20 lines through the existing `timing.records` and `timing._text` readers, held in a small helper in `tests/paid/timing.py`), so a failed C1 shows what the coordinator printed instead of the relay line. The pass rule does not change: the case passes only on the printed line.

Add a unit test in `tests/paid/test_harness.py` for the tail helper (fewer lines than the bound, more lines than the bound, no assistant text).

Acceptance criteria:
- `uv run pytest tests/paid/test_harness.py -v` passes with the three tail cases.
- A transcript with a mailbox arrival and no printed `[ASK-RELAY]` line still fails `delivered_within_limit`; the test shows the failure text holds the tail.

## Phase 6: Run the paid cases and record the result

## Task 7: Let the paid caps be raised by environment for this issue's runs

In `tests/paid/budget.py`, `CAP_USD = 25.0` and `CAP_CALLS = 600` (about lines 31-33) are fixed constants, and the owner lifted the budget for this issue's paid runs. Read optional overrides `IRONCLAUDE_PAID_CAP_USD` and `IRONCLAUDE_PAID_CAP_CALLS` from the environment; the defaults stay 25.0 and 600 when the variables are unset. Leave `MAX_FAILED_CASES`, `MAX_RETRIES` and the no-Opus rule unchanged. Add tests in `tests/paid/test_budget.py` for the default, an override of each cap and an invalid value (falls back with an error naming the variable, not a silent default).

Acceptance criteria:
- `uv run pytest tests/paid/test_budget.py -v` passes with the default, override and invalid-value tests.
- With no variables set the caps and the existing budget tests behave exactly as before.

## Task 8: Run the paid cases C0 to C6 and write the PASS or FAIL record

Depends on: Task 1, Task 3, Task 4, Task 6, Task 7

Run the paid suite once, with `IRONCLAUDE_PAID_EVIDENCE` pointing at `./artifacts/paid-run/` in this package and the cap overrides of Task 7 set high enough for the run: `uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -v` with `IRONCLAUDE_PAID_RUN=1`. The suite is C0 (pilot) then C1 to C6; C5 uses the throwaway `install-net` automation in the suite's scratch worktree, which the case removes at the end. If a case fails for a reason in the code of Tasks 1 to 7, fix that code and rerun only what the suite's own rules allow; a harness error, an Opus model id or an unknown cost stops the run and is recorded, not worked around. Write `./artifacts/paid-run/results.md` with one row per case C0 to C6: PASS, FAIL or OPEN BLOCKER, the evidence file, the delivery seconds for the relay cases, the cost and call totals, and for any non-PASS the reason and the transcript tail from Task 6.

Acceptance criteria:
- `./artifacts/paid-run/results.md` exists with seven rows, none left as skipped-without-reason, and the run's total cost and call count.
- C1 shows a printed `[ASK-RELAY]` line within `DELIVERY_LIMIT_S` (or FAIL with the transcript tail), and C5 shows its busy-window evidence and removed automation.
- The suite's cleanup left no throwaway automation behind: `orca automations list` in the scratch worktree shows none named `install-net-c5-*`.
