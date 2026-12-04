---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-issueSummary-20261203-083803
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Issue 1118: close the four open review findings of PR 1117 and run the paid relay cases C1 to C6

Source: ./source.md
Goal: The sweep detector compares marker and Bash questions by their first line, the paid suite's C5 busy check is exact, sized against the automation trigger and judged at relay time, the automation's spend is inside the budget window, the test coordinator reliably prints the `[ASK-RELAY]` line, the lifted budget really takes effect, and each of the paid cases C1 to C6 has a recorded PASS or FAIL.

## Constraints

- Start from origin/integration (PR 1117 is merged, commit 806810a3a); this worktree already has it.
- The owner lifted the budget cap for this issue's paid runs, and live model runs that are part of this plan are approved. Any flip of a setting still needs its own card.
- Work only on the four findings, the `[ASK-RELAY]` line, the cap overrides the lifted budget needs and the paid rerun. The four findings are fixed and unit-tested without paid spend before any paid run.
- Decision on how the `[ASK-RELAY]` line is produced (the source says it must be taken before any paid rerun): the owner's approval of this plan, given by running its implement command, is that decision. It is option a (keep the model coordinator and harden its brief) plus option c (a missing line fails with the coordinator's reply attached). Having the harness print the line itself (option b) changes what case C1 proves and is not used without the owner's approval in chat. The relay body needs no change: its first line already is the `[ASK-RELAY]` line (`tests/asks/test_asks.py:288`).
- Paid cases C0 to C6 run under the suite's existing rules: `--paid-run` and `IRONCLAUDE_PAID_RUN=1`, no Opus model id, a skipped case is never a pass.
- Python is run with `uv run` only.

## Phase 1: Sweep detector compares the first line of the question

## Task 1: Compare the first line of the marker with the first line of the Bash question in `is_copy`

In `src/superclaude/cli/sweep/asks.py`, `detect_asks` defines the inner function `is_copy` (about line 341) that treats a marker ask as a copy of a Bash ask when `q in ask.question or ask.question in q`. A marker ask's `question` is the whole body (line 136 builds it from the marker line plus the option lines after it, line 142 stores it), while the Bash `--question` is one line, so whole-question equality would turn a marker with option lines into a second `rec:` ask. Replace the substring test with equality of the two first lines: cut `ask.question` and the Bash question to their first line BEFORE the strip, whitespace collapse and case fold (the fold would turn the newlines into spaces). Keep `_strip_marker` (about line 234) as the only prefix handling and keep the same-exchange rule (no human reply between the two records).

Add tests in `tests/sweep/test_asks.py`, next to `test_a_marker_line_that_repeats_the_bash_question_is_the_same_ask` (about line 209): a marker "DECISION NEEDED: Use A or B?" and a Bash ask whose question is "Use A", in the same exchange, give two asks (the `tu:` ask and the `rec:` marker ask); a marker "DECISION NEEDED: use A or B?" followed by the option lines "- A: yes" and "- B: no" that copies a Bash ask "use A or B?" gives one ask, the `tu:` one; a decorated copy "Use A or B? (reply A/B)" against the Bash question "Use A or B?" gives two asks (stated as the intended behaviour). Keep `test_a_marker_copy_of_an_answered_bash_ask_does_not_come_back` and `test_a_later_independent_marker_with_the_same_words_is_still_an_ask` passing unchanged.

Acceptance criteria:
- `uv run pytest tests/sweep/test_asks.py -v` passes, including the three new tests; the "Use A" versus "Use A or B?" test fails on the old substring code.
- A marker that repeats the Bash question on its first line (differing only in case, surrounding space or the `DECISION NEEDED:` prefix, with or without option lines under it) is still one ask, the `tu:` one.
- `uv run pytest tests/sweep -v` passes, so the only production caller of `detect_asks` (`src/superclaude/cli/sweep/probes.py`, about line 898) and its tests (`tests/sweep/test_terminal_ask.py`, `tests/sweep/test_asks.py`) keep working.
- `uv run pytest tests/asks/test_asks.py tests/skills/test_api_error_recovery_run.py -v` passes, so the other tests touched by PR 1117 stay green.

## Phase 2: C5 sleep check matches the sleep command

## Task 2: Make `outstanding_bash` match the sleep command at a command boundary instead of by substring

In `tests/paid/timing.py`, `outstanding_bash(path, needle)` (about line 205) returns the first Bash tool use whose command satisfies `needle in c` and has no tool result. Change the match so the needle must start the command or follow `&&` or `;` (blank space allowed) and must end at the end of the command, at blank space, or at `&&` or `;`. So `echo sleep 240` and `sleep 2400` do not match `sleep 240`, while `sleep 240 && echo done` and `cd x && sleep 240` do (the coordinator is a model told to run the command and may add a suffix or a prefix). Keep the signature, so the caller in `tests/paid/test_terminal_asks_real.py` (C5, about line 371) needs no change.

Extend `test_an_outstanding_bash_call_needs_its_tool_use_and_no_result` in `tests/paid/test_harness.py` (about line 380): no match for `echo sleep 240` and for `sleep 2400`; matches for `sleep 240` with surrounding blank space, `sleep 240 && echo done` and `cd x && sleep 240`; the existing tool-use, tool-result and typed-prompt cases keep their results.

Acceptance criteria:
- `uv run pytest tests/paid/test_harness.py -v` passes, including the new no-match asserts for `echo sleep 240` and `sleep 2400`, which fail on the old code, and the new match asserts for the suffix and prefix forms.
- `outstanding_bash` has exactly two callers, `tests/paid/test_terminal_asks_real.py` and `tests/paid/test_harness.py`, and both still import and call it with the same arguments.

## Phase 3: C5 proves the coordinator was busy when the relay was sent

## Task 3: Size the busy step against the automation trigger and judge the relay by `delivered_at`

Depends on: Task 2

Two changes, both in the C5 case `test_c5_real_automation_with_coordinator_busy` (`tests/paid/test_terminal_asks_real.py`, about lines 347-397) and its helpers.

Sizing. The automation fires on a wall-clock five-minute tick (`src/superclaude/cli/asks/net.py:18`, `TRIGGER = "*/5 * * * *"`) that has nothing to do with the sleep, and the worker starts after the sleep (its marker can take up to about 231 s), so a 240 s sleep covers a relay in only a small share of working runs. Replace the 240 s sleep by a named constant `BUSY_SLEEP_S = 540` (longer than 300 s plus the worker lag plus the 120 s margin below), put it in the prompt text (about line 366) together with an explicit Bash timeout of 600000 ms (the most the tool allows; the 600000 ms instruction at `tests/paid/harness.py:68-69` covers only the check command), and use the same constant as the needle of `outstanding_bash` (about line 372). Do not assume the Bash tool's default timeout; it is not shown anywhere in the repo. The delivery check stays against `DELIVERY_LIMIT_S` (600) and the 720 s `wait_relay` (`tests/paid/harness.py:517-521`).

Judging. `timing.mailbox_arrival` (`tests/paid/timing.py:185-202`) is the time of the coordinator's tool result that held the relay message, that is when the coordinator READ it; a coordinator blocked in the sleep cannot read before the sleep returns, so an assert that it lies inside the sleep window fails every correct busy run. Add to `tests/paid/timing.py` a helper that returns the sleep's window: the time of its tool use and the time of its tool result (open-ended when the result has not arrived), paired by tool-use id, using the module's existing `parse_time` import. Add there too (F1) a pure verdict function that takes the window, `delivered_at`, the mailbox arrival and the margin and returns busy or not busy with a reason. In C5, after `delivered_within_limit`, read the ledger row with `.get`, never by `[]`, call the verdict function, assert it says busy and record the verdict in `notes` with the window. It decides two conditions: first, the ledger row's `delivered_at` (`ledger(suite).get(ask_id)`, `tests/paid/test_terminal_asks_real.py:100-101`; written by `src/superclaude/cli/asks/store.py:197` from the relay pass start of `src/superclaude/cli/asks/commands.py:52`, to the second) is at or after the sleep's tool-use time and, plus a margin of 120 s held in a named constant (the sweep timeout is 110 s, `src/superclaude/cli/asks/relay.py:27-28`), still before the sleep's tool-result time; second, `mailbox_arrival` is at or after the sleep's tool-result time. Any outcome that cannot be decided (no ledger row, a row with no `delivered_at`, no tool result time) is not busy with a stated reason (F1), so C5 FAILS and is never a pass. Do not use the worker's ask time; it precedes the relay. Keep the existing 90-second wait and the single-relay assert. As a C5-only step (F2), once the sleep is detected, run the rest of the C5 body in a try/finally whose finally block collects the sleep window, the ledger values (read with `.get`) and the mailbox arrival, whatever is available, into C5's `notes` through a small function in `tests/paid/timing.py`, without swallowing the failure; so a C5 FAIL raised by `delivered_within_limit` for a missing `[ASK-RELAY]` line still records the evidence. `delivered_within_limit` is shared by C1 to C4 and C6 and does not change for them. Add a unit test of that function for the mailbox-only failure (a transcript with the sleep and a mailbox arrival, no printed line, no ledger row): the window and the arrival are collected and `delivered_at` is absent.

Add unit tests of the verdict function (F1) in `tests/paid/test_harness.py` with a built transcript whose records carry timestamps (the existing fixture at about line 381 has none): both conditions hold; `delivered_at` before the tool use; the margin does not fit before the tool result; the arrival before the tool result; and an undecided input (a window whose result has not arrived, a missing ledger row, or a row with no `delivered_at`): not busy with a reason (F1).

Acceptance criteria:
- `uv run pytest tests/paid/test_harness.py -v` passes with the five window tests and the mailbox-only failure test (F2); the cases with `delivered_at` too early, the margin not fitting and the arrival before the result are reported as not busy by the verdict function (F1).
- `uv run pytest tests/paid -v --collect-only` still lists all seven cases C0 to C6 (collection needs no paid switch).
- C5's notes carry the sleep start, the sleep end (or open), `delivered_at` and the mailbox arrival, so a recorded run shows the evidence; the prompt text carries `BUSY_SLEEP_S` and the 600000 ms timeout.

## Phase 4: Automation spend stays inside the budget window

## Task 4: Take the budget window start before the automation is created

In `tests/paid/harness.py`, `install_real_net` sets `self.net_installed_at = time.time()` after `self.orca.call(*argv)` returns (about line 454), and `adopt_automation_sessions` drops every transcript whose `st_mtime` is before that value (about line 470). The automation's first run can write before the reply returns, so its spend escapes the budget. Take the start time before the create call, minus a small skew margin of 30 seconds held in a named module constant, and keep it in `net_installed_at`.

Add a test in `tests/paid/test_harness.py` next to `test_automation_sessions_join_the_budget_once` (about line 358): a fake projects folder with a transcript whose `st_mtime` lies between the start taken before create and the time the create call returns is adopted, and one older than the margin is not. The existing test, which sets `net_installed_at` by hand, keeps passing.

Acceptance criteria:
- `uv run pytest tests/paid/test_harness.py tests/paid/test_budget.py -v` passes, including the new between-the-two-times test, which fails on the old code.
- A transcript older than the start minus the margin is still left out, so unrelated old sessions in the scratch worktree folder are not billed to the suite.

## Phase 5: The test coordinator prints the `[ASK-RELAY]` line

## Task 5: Harden the coordinator brief so its reply starts with the relay line

In `tests/paid/harness.py`, `COORDINATOR_BRIEF` (about lines 66-79) asks the model coordinator to start its reply with the body's first line, which begins `[ASK-RELAY] ask1:`. C1 failed because the message reached the mailbox but the model did not print that line, although the brief already says the reply must start with it (lines 71-72). Rewrite the brief's relay rule as an explicit procedure: the check output is read, the first line of the body of a message whose subject is Ask relay is copied exactly as the first characters of the very next reply text before any other text or tool call, and the rest of the body follows. Keep the loop, the 600000 ms Bash timeout, the `--ack` rule and the `[PUSH-SEEN]` rule for other messages. This is option a of the decision in the Constraints; the harness itself never prints the line, and the relay body is not changed (its first line already is the `[ASK-RELAY]` line).

Add a test in `tests/paid/test_harness.py` that pins the brief's required parts as literal substrings (the `[ASK-RELAY] ask1:` first-line rule, the reply-text-first rule, the `--ack` rule and the `[PUSH-SEEN]` rule), so a later edit cannot drop them without a failing test.

Acceptance criteria:
- `uv run pytest tests/paid/test_harness.py -v` passes with the new brief test.
- The brief still names no model id and no absolute path, and `Suite` still passes it unchanged to the coordinator launch.

## Task 6: Show the coordinator's reply when the `[ASK-RELAY]` line is missing

Depends on: Task 5

In `tests/paid/test_terminal_asks_real.py`, `delivered_within_limit` (about lines 108-121) already fails when `suite.wait_relay` finds no printed line and records the mailbox arrival separately. Add to its failure message, and to `notes`, the last assistant text lines of the coordinator transcript (a bounded tail of 20 lines through the existing `timing.records` and `timing._text` readers, held in a small helper in `tests/paid/timing.py`), so a failed C1 shows what the coordinator printed instead of the relay line. The pass rule does not change: the case passes only on the printed line, and the wait is still the full 720 s (`wait_relay`); only the failure message is richer.

Add a unit test in `tests/paid/test_harness.py` for the tail helper (fewer lines than the bound, more lines than the bound, no assistant text).

Acceptance criteria:
- `uv run pytest tests/paid/test_harness.py -v` passes with the three tail cases.
- A transcript with a mailbox arrival and no printed `[ASK-RELAY]` line still fails `delivered_within_limit`; the test shows the failure text holds the tail.

## Phase 6: Make the lifted budget effective, run the paid cases and record the result

## Task 7: Let the paid caps, the admission ceilings and the failed-case limit be raised by environment for this issue's runs

In `tests/paid/budget.py`, `CAP_USD = 25.0` and `CAP_CALLS = 600` (about lines 31-33) are fixed constants, `admit()` (about lines 151-161) refuses a case past `ADMIT_USD = 22.0` or `ADMIT_CALLS = 540` (about lines 32 and 34), and `MAX_FAILED_CASES = 2` (about line 35) halts the suite after two failed cases. The owner lifted the budget for this issue's paid runs, so overriding only the two caps would leave admission refusing at 22 USD or 540 calls. Add optional overrides read from the environment at call time through one small helper (the environment value when set, else the module constant; call time, so tests can set the environment without re-importing the module): `IRONCLAUDE_PAID_CAP_USD`, `IRONCLAUDE_PAID_CAP_CALLS`, `IRONCLAUDE_PAID_ADMIT_USD`, `IRONCLAUDE_PAID_ADMIT_CALLS` and `IRONCLAUDE_PAID_MAX_FAILED_CASES`, and use them where the constants are compared (about lines 146, 148, 153, 158 and 165). A value that does not parse raises a `ValueError` naming the variable; it never falls back silently to the default. Leave `MAX_RETRIES` and the no-Opus rule unchanged, and keep every default as it is when the variables are unset.

Add tests in `tests/paid/test_budget.py`: the defaults with no variables set; an override of each of the five; admission above the old 22 USD and 540-call ceilings when the admission overrides are set; and an invalid value raising a `ValueError` that names the variable.

Acceptance criteria:
- `uv run pytest tests/paid/test_budget.py -v` passes with the default, override, admission-above-old-ceiling and invalid-value tests.
- With no variables set the caps, the admission ceilings, the failed-case limit and the existing budget tests behave exactly as before.

## Task 8: Run the paid cases C0 to C6 and write the PASS or FAIL record

Depends on: Task 1, Task 3, Task 4, Task 6, Task 7

Run the paid suite with `uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -v` and `IRONCLAUDE_PAID_RUN=1`. Set `IRONCLAUDE_PAID_EVIDENCE` to the absolute path of this package's `artifacts/paid-run` directory, taken at run time from the folder that holds this plan file (pytest runs from the repo root, so a relative `./artifacts/` would land in the project-root `artifacts/`, which is never staged), and set the five overrides of Task 7 high enough that no cap, admission ceiling or failed-case limit stops the run (the failed-case limit at least 7). The suite is C0 (pilot) then C1 to C6; C5 uses the throwaway automation named `ironclaude-ask-net-c5-<hex>` in the suite's scratch worktree, which the case removes at the end. A case that fails for a reason in the code of Tasks 1 to 7 gets that code fixed and is rerun. A harness error, an Opus model id or an unknown cost stops the run: record it as OPEN BLOCKER with its reason, fix the cause, and rerun only the halted cases in a new pytest process (`-k` with their names), with the earlier spend carried over through `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS` (`tests/paid/harness.py:526-530`). Write `artifacts/paid-run/results.md` in this package with one row per case C0 to C6: PASS, FAIL or OPEN BLOCKER (the last only for those stop rules), the evidence file, the delivery seconds for the relay cases, and for any non-PASS the reason and the coordinator tail of Task 6. Report the cost and call totals both per attempt and cumulative.

Acceptance criteria:
- `artifacts/paid-run/results.md` exists with seven rows; each of C1 to C6 is PASS or FAIL, and any OPEN BLOCKER row names its stop rule and the later rerun that settled it.
- C1 shows a printed `[ASK-RELAY]` line within `DELIVERY_LIMIT_S` (or FAIL with the transcript tail), and C5 shows its busy-window evidence (sleep window, `delivered_at`, mailbox arrival) and `notes["automation_removed"]` true.
- The throwaway automation is gone: the recorded automation id was removed through `remove_net()`, or the global `automations list` shows no automation named `ironclaude-ask-net-c5-*`.
