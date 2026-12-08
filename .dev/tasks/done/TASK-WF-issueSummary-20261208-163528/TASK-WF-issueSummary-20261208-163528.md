---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261208-163528
version: "1"
priority: Medium
created_date: "2026-12-08"
---

# Run the delivery-based relay rerun once and reconcile issue 1118 with issue 1142

Source: ./source.md
Goal: The paid relay suite C0 to C6 has been run once on the merged issue 1142 harness (U1 and U2 in PRs 1225 and 1226), every case has a recorded PASS, FAIL or OPEN BLOCKER with its evidence, the title and sweep captures that gate U3 are read, and issue 1118's acceptance status is written down against that result.

## Constraints

- The four original findings (marker comparison, C5 command match, C5 busy window, automation budget timing), the `[ASK-RELAY]` harness printing (U1) and the turn-end marker guard (U2) are already merged (PRs 1145, 1225, 1226). Do not implement them again, and do not run a brainstorm: the design is `.dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md` (PR 1205).
- This is the single paid rerun of issue 1142 U1 (design section 8.1, step 2). It is not repeated by a second plan. Issue 1142 reuses its evidence.
- No change to `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py` or `src/superclaude/core/WORKER-CONTRACT.md`. The U3 sweep flag (`src/superclaude/cli/sweep/testsession.py`) is not built here: it is gated and owned by issue 1142.
- The owner lifted the paid budget for this issue (issue comment 7370823371, 2026-12-03) and live model runs that are part of an approved plan need no further go. No Opus model id may appear in any session. Any flip of a setting still needs its own card.
- A recorded FAIL is never relabeled as a pass, and an early failure is not proof that later assertions of that case ran. No rerun is made only to chase a green result.
- Evidence and generated output go under `./artifacts/` in this package. Never stage anything under `.claude/`; stage only what the executor's repository rules allow. No Orca link flags (`--issue`, `--pr`).
- Only the coordinator writes to GitHub issues, labels and Projects: this plan produces files, not issue comments.

## Phase 1: Run the suite once

## Task 1: Run the free gate and the paid cases C0 to C6 once

In `tests/paid/` the suite is `tests/paid/test_terminal_asks_real.py` (cases `test_c0_pilot` at line 261, `test_c1_marker_ask_without_dispatch` at 314, `test_c2_selection_ask` at 368, `test_c3_no_relay_for_suggestion_or_quote` at 408, `test_c4_dispatch_worker_ask` at 458, `test_c5_real_automation_with_coordinator_busy` at 548, `test_c6_two_asks_crash_and_concurrency` at 649). Before any spend, run `uv run pytest tests/paid tests/sweep tests/asks tests/skills/test_turn_end_marker.py -q`, `uv run pytest tests/paid --collect-only -q` and `uv run ruff check tests/paid`, and a `grep -rnE "def (relay_count|relay_lines|suggestion_relayed|relay_text|assistant_text_tail|push_seen)\b|timing\.(relay_count|relay_lines|suggestion_relayed|relay_text|assistant_text_tail|push_seen)\(" tests/paid --include="*.py" --exclude=test_harness.py` for the helpers the design deleted, which must not be defined or called outside the pin tests in `tests/paid/test_harness.py` (they already assert the names are gone); save the output to `./artifacts/t1-free.log`. Stop on any failure of these free checks: record it as the reason in `./artifacts/paid-run/halted.md` and do not start the paid run.

Then run `uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -v -p no:cacheprovider` with `IRONCLAUDE_PAID_RUN=1`, `IRONCLAUDE_PAID_EVIDENCE` set to the absolute path of this package's `artifacts/paid-run` folder (taken at run time from the folder that holds this plan file, because pytest runs from the repository root and a relative path would land in the project-root `artifacts/`, which is never staged), and the five budget overrides read by `tests/paid/budget.py` (`IRONCLAUDE_PAID_CAP_USD`, `IRONCLAUDE_PAID_CAP_CALLS`, `IRONCLAUDE_PAID_ADMIT_USD`, `IRONCLAUDE_PAID_ADMIT_CALLS`, `IRONCLAUDE_PAID_MAX_FAILED_CASES`) set high enough that no cap or admission ceiling stops the run, with the failed-case limit at least 7. Write the pytest output to `./artifacts/paid-run/run-1.log`. The run saves `relay-messages.txt`, `titles/` and `sweeps/` through `Suite.print_relay`, `Suite.capture_titles` and `Suite.capture_sweep` in `tests/paid/harness.py` (lines 633, 659, 691). The C5 automation is named `ironclaude-ask-net-c5-<hex>` and the case removes it at the end. The paid run lasts over an hour: start it as a background job, never in a foreground shell call that can time out and kill pytest (a killed pytest skips teardown and can leave the coordinator session and the C5 automation running); if it was killed, remove any `ironclaude-ask-net-c5-*` automation by hand before a rerun.

Acceptance criteria:
- `./artifacts/t1-free.log` shows the free checks passing and the collect-only listing seven paid cases, with no definition or call of the deleted helpers outside `tests/paid/test_harness.py`; or `./artifacts/paid-run/halted.md` names the failing free check and no paid session was started.
- `./artifacts/paid-run/run-1.log` exists with the pytest outcome for each of C0 to C6, and the evidence folder holds one `C<n>.json` per case that ran. `relay-messages.txt`, `titles/at-ask-*`, `titles/at-end-*`, `sweeps/default/result.json` and `sweeps/run/result.json` are present, or `./artifacts/paid-run/C4.json` (or the case JSON of the case that stopped) shows the assertion that stopped the case before they were written (MF-2). A missing capture is not a reason to rerun; Task 4 reads it as "deferred".
- No session transcript in the evidence folder names an Opus model id, and no case stopped on a cost cap or admission ceiling (the overrides were set).

## Phase 2: Settle halted cases

## Task 2: Settle every case the stop rules halted, once

Depends on: Task 1

Read `./artifacts/paid-run/run-1.log` and the case JSON files. A harness error, an Opus model id or an unknown cost stops the suite: record each such stop as OPEN BLOCKER in `./artifacts/paid-run/halted.md` with its stop rule and the case it halted. Fix the cause only when it is a defect in `tests/paid/` code (`tests/paid/harness.py`, `tests/paid/timing.py`, `tests/paid/test_terminal_asks_real.py`), with one free regression test for it in `tests/paid/test_harness.py`, then rerun only the halted and not-run cases in a new pytest process (`-k` with their names), with the earlier spend carried over through `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS` (read at `tests/paid/harness.py:728-729`), writing to `./artifacts/paid-run/attempt-2/` (and `run-2.log`). A case that ran to its assertions and failed on a recorded reason is a finding, not a halt: it is not rerun. At most one such extra attempt is made; if the stop still holds after it, the case stays OPEN BLOCKER with the reason. If nothing halted, write "none halted" in `halted.md`.

Acceptance criteria:
- `./artifacts/paid-run/halted.md` exists and lists every halted case with its stop rule and the attempt that settled it, or states "none halted".
- If a `tests/paid/` defect was fixed, `uv run pytest tests/paid -q` passes with the new regression test, `uv run ruff check tests/paid` is clean, and `./artifacts/paid-run/attempt-2/run-2.log` exists; no file outside `tests/paid/` is edited.
- The callers of the changed helper (`delivered_within_limit` at `tests/paid/test_terminal_asks_real.py:118`, `Suite.wait_relay` at `tests/paid/harness.py:622`, `mailbox_arrival` at `tests/paid/timing.py:356`) still behave as before for the unchanged cases, shown by `uv run pytest tests/paid -q`.

## Phase 3: Record results

## Task 3: Write the per-case results record

Depends on: Task 2

Write `./artifacts/paid-run/results.md` from the evidence folder. One row per case C0 to C6: PASS, FAIL or OPEN BLOCKER (the last only for a stop rule), the evidence file, the delivery seconds taken from the parsed relay message (relay cases), the printed relay body reference in `relay-messages.txt`, the ledger-row witness (`delivery`, `receipt`) and the later-pass note recorded in the case notes, and for any non-PASS the reason. Add the first-time gates the design lists (design section 3.6 and 7.3): C1 nudge and answer, C2 still pending, C4 one row, C5 `find_runs`, C6 settlement; each is reported as observed, not observed or not reached. Record V2 (the type of C4's push message) and V3 (the ledger `receipt` against the transport message id) as the values the run recorded, without asserting equality. Report cost and call totals per attempt and cumulative from the `costs` and `total_usd` fields, and name the earlier 60.1586 USD and 107 calls of the PR 1145 record only as history, not as part of this run's total.

Acceptance criteria:
- `./artifacts/paid-run/results.md` has seven rows, each PASS, FAIL or OPEN BLOCKER, each pointing to an existing evidence file, and every non-PASS row has its reason; no recorded failure is described as a pass.
- Each relay case row (C1, C2, C4, C5, C6) states the delivery seconds against `DELIVERY_LIMIT_S` (`tests/paid/harness.py:52`, 600 seconds) or says why it is absent.
- The cost and call totals are given per attempt and cumulative, and C5 shows its busy window, `delivered_at`, mailbox arrival and `automation_removed` from `C5.json`.

## Task 4: Write the title and sweep capture reading for the U3 gate

Depends on: Task 2

Read `titles/` and `sweeps/` in the attempt folder in which C4 ran to completion, `./artifacts/paid-run/` or `./artifacts/paid-run/attempt-2/` (MF-3) (written by `Suite.capture_titles` and `Suite.capture_sweep`, `tests/paid/harness.py:659` and `:691`) against the gate of design section 5.6, and write `./artifacts/paid-run/u3-gate-reading.md`, naming that attempt folder (MF-3). State for the at-ask and at-end `worker-show` files whether `terminal.title` still begins with `paid-test:<run id>:` (V1); for capture (a), the default sweep, and capture (b), `sweep run --run <run id>`, whether a person-visible row for the suite's Run appears, and which of `waiting_signal.agent_wait`, `waiting_signal.ready_task` or `terminal_ask` it shows; and what the captures say for V4 and V7 (design section 8.3). A failed or incomplete capture is "deferred", a complete capture with no actionable row is "not reproduced in this capture". Do not write U3 code, and do not post the decision: the coordinator posts it.

Acceptance criteria:
- `./artifacts/paid-run/u3-gate-reading.md` gives one of three outcomes for the gate (gate open with the suppression set from design section 5.6, deferred, or not reproduced in this capture), each backed by named capture files in the named attempt folder (MF-3).
- Every statement about V1, V4 and V7 cites the capture file it comes from or says "not captured".
- `src/superclaude/cli/sweep/testsession.py` is not created and no file under `src/superclaude/cli/sweep/` is changed.

## Phase 4: Reconcile issue 1118

## Task 5: Write the issue 1118 acceptance reconciliation

Depends on: Task 3, Task 4

Write `./artifacts/reconcile-1118.md`: a table of the original acceptance of issue 1118 (the four review findings; the `[ASK-RELAY]` line visible through the harness; the cases C1 to C6 each at a recorded PASS or FAIL) against the state after this run, each row with its evidence (merged PR numbers 1145, 1225, 1226, or a path in `./artifacts/paid-run/`). State the disposition in one of two forms: all of C1 to C6 are PASS and the original acceptance is satisfied, or name each case still not PASS with its reason and what remains. List what stays with issue 1142 (the U3 sweep flag after the gate read in Task 4) and the follow-up the coordinator already files (the harness relay line is now printed by the harness; the false Dispatch ask from a coordinator command that holds the text `orchestration ask --question`, source `src/superclaude/cli/sweep/asks.py`). Mention the bounded text for the coordinator to post; this plan does not post it.

Acceptance criteria:
- `./artifacts/reconcile-1118.md` exists, states a disposition that matches `./artifacts/paid-run/results.md` row by row, and does not mark issue 1118 satisfied while any of C1 to C6 is not PASS.
- Every row cites a merged PR number or an evidence path that exists.
- The file names the owner of each remaining item (issue 1142 or the coordinator), and no GitHub write is made.
