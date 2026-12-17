# Reviewer 1 card (persona analyzer, model class sonnet), UC-1 pre, plan TASK-WF-issueSummary-20261208-160723

Persisted by the orchestrator from the reviewer's reply (ids, citations and claims kept; wording shortened). Best-practice grade 3/5. Self-confidence 0.82.

Plan = `.dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/TASK-WF-issueSummary-20261208-160723.md`.

## Findings

- F1 CRITICAL, blocking (Decision). The free-gate grep for deleted helper names cannot come back clean. Citation: plan lines 31 and 36; `tests/paid/test_harness.py:1606,1686,1769,1770,1786,1962,2003,2120`; `tests/paid/test_terminal_asks_real.py:152`. `delivery_seconds` is a live case-notes key (test_terminal_asks_real.py:152) that Task 3 itself reads, and the free tests assert the deleted names are absent (for example `assert "relay_count" not in source`). Criterion 1 fails on a correct tree, and line 31 then says to stop and not start the paid run. Fix: drop `delivery_seconds` from the pattern and scope the grep to `tests/paid/*.py` without `test_harness.py`, or rely on the existing pin tests.
- F2 MAJOR, blocking (Decision). Task 1 criterion 2 is unpassable when C4 fails. Citation: plan line 37; `tests/paid/test_terminal_asks_real.py:525,544`; `tests/paid/harness.py:654-655`. `titles/at-end-*` is written only at line 544, after the delivery, one-row, ledger-join and no-second-relay assertions (525-543). `relay-messages.txt` is written by `print_relay` only after both delivery witnesses pass (test_terminal_asks_real.py:164). A correct run that records a legitimate C4 FAIL cannot meet the criterion, which contradicts "a failure is a finding" and Task 4's "deferred" path. Fix: make the evidence files conditional and move the completeness test to Task 4.
- F3 MAJOR, blocking (Missing). Task 3 asks for values the harness does not save. Citation: plan line 59; `tests/paid/test_terminal_asks_real.py:131-139,158-163,523`; `tests/paid/harness.py:750-771`. The case notes hold `relay_message_ids`, `mailbox_seconds`, `delivery_seconds`; the row's `delivery` and `receipt` appear only in assertion messages; the ledger lives in a pytest temp dir (`suite.work / "asks.json"`); C4 stores only `push_seconds`, not the push message `type` (V2); V3 cannot be filled on a passing case. Task 3 has no "not recorded" fallback. Fix: name where the values come from (transcripts, the temp dir if it survives) or allow the plan to save them.
- F4 MAJOR, not blocking. Attempt-2 evidence is not read by Task 3 or Task 4. Citation: plan lines 46, 59, 70. A halted C4 settled in `attempt-2/` writes its captures there under a new Run id; Task 4 reads only the top-level `titles/` and `sweeps/`. Fix: name `attempt-2/` as a source and say which governs.
- F5 MEDIUM. Per-attempt and cumulative cost is ambiguous. Citation: plan line 59; `tests/paid/harness.py:726-730,752`. With carried-over `IRONCLAUDE_PAID_SPENT_*`, `total_usd` in attempt 2 already includes attempt 1; per-attempt is a subtraction, cumulative is the last case JSON, not a sum. Fix: state both rules.
- F6 MEDIUM. The gate outcome set (plan line 70) is not closed over design 5.6. Citation: `design-spec.md:367,376`. A complete capture where the title prefix did not survive fits none of "open", "deferred", "not reproduced". Fix: add an outcome or map it.
- F7 NOTE. The sweep captures write `.dev/sweeps/paid-run-default` and `paid-run-run` under the repository, outside `./artifacts/` (`tests/paid/harness.py:702,715`; design-acknowledged). Fix: one line in Task 1.

## Checked and found sound

Line citations in the plan match the files (cases at 261, 314, 368, 408, 458, 548, 649; `delivered_within_limit` 118; `wait_relay` 622; `mailbox_arrival` timing.py:356; `DELIVERY_LIMIT_S` harness.py:52; `SPENT_*` 728-729; capture helpers 633, 659, 691). The five budget override names match `tests/paid/budget.py:45-49`; a failed-case limit of 7 or more means a recorded FAIL never halts the suite. Both switches are required for the paid run. The evidence-folder fixture reads an absolute path.

## Coverage verdicts

INF-001 covered by the Constraints bullet (no task re-implements a fix). INF-002 covered (Tasks 1 and 5) but weakened by F1, F2, F4. INF-003 covered by Task 5, resting on Task 3's table (F3). INF-004 covered (Constraints, Task 2 and Task 4 criteria).
