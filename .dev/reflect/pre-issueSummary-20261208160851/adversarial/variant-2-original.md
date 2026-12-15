# Reviewer 2 card (persona qa, model class haiku), UC-1 pre, plan TASK-WF-issueSummary-20261208-160723

Persisted by the orchestrator from the reviewer's reply (ids, citations and claims kept; wording shortened). Best-practice grade 3/5. Self-confidence 0.94. Verdict FAIL (blocking plan defects). Deviations: Drift 3.

## Findings

- F1 Drift, blocking (Decision), MAJOR. Citation: plan `TASK-WF-issueSummary-20261208-160723.md:31`; `tests/paid/test_harness.py:1606`. The free gate requires a broad search to return no matches, but it matches the retained `delivery_seconds` evidence key (test_harness.py:1606 checks `notes["delivery_seconds"]`). The paid rerun cannot start under the stated acceptance check even when the deleted helpers are absent. Plan change: check deleted helper definitions and calls, not every occurrence of the names. The no-hit requirement is explicit at plan line 36.
- F2 Drift, blocking (Decision), MAJOR. Citation: plan line 37 and line 46; `tests/paid/test_terminal_asks_real.py:522,544`. Task 1 requires the paid log and all capture files unconditionally, although it permits a free-gate stop with no paid session; Task 2 then reads a paid log that may not exist. After a paid start, an ordinary C4 assertion failure prevents the end capture (test_terminal_asks_real.py:522 can fail before line 544). Plan change: define a terminal free-gate-stop branch; make evidence requirements conditional on the steps that ran; record missing captures as deferred.
- F3 Drift, blocking (Missing), MAJOR. Citation: plan line 46 and line 70; `tests/paid/harness.py:664,717`. Task 2 puts resumed-case evidence in a second-attempt folder; Task 4 reads only the first-attempt title and sweep folders. If C4 first runs successfully in the second attempt, the U3 decision omits its valid captures. Plan change: select captures from the attempt that exercised C4.

## Coverage verdicts

INF-005 covered. INF-006 covered. INF-007 partial: Task 2's third criterion and Task 3 do not account for all four preservation obligations, particularly concurrency (a coverage weakness, not evidence that checks were removed). INF-008 covered. INF-001 is constraint-only, with no task-level acceptance check for avoiding duplicate work. No additional requirement-bearing span in the 44-line source was found outside the eight inferred groups. Most acceptance criteria name a file or command and can be checked directly; F1 to F3 are where checks are invalid or inputs unavailable. No commands were run.
