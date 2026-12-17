# Reflect report (UC-1, pre-execution): plan TASK-WF-briefFixSource-20261208-152701 against its source

- Mode: pre (UC-1). Tier reached: 2 (forced by the parse-density guard: `coverage_degraded: parsed-sparse`, rule 1B.2b).
- Spec: `.dev/tasks/to-do/TASK-WF-briefFixSource-20261208-152701/source.md`. Plan: `.dev/tasks/to-do/TASK-WF-briefFixSource-20261208-152701/TASK-WF-briefFixSource-20261208-152701.md`.
- Reviewers: analyzer (haiku class) and qa (opus class); the executor's class (sonnet) was excluded from the pool; calibrator and judge are sonnet class (calibrator and judge are disjoint from the reviewer classes, equal to the executor class).
- Calibrated confidence: card 1 = 0.76, card 2 = 0.82 (both below 0.85, ESCALATE confirmed). Adversarial merge: convergence 0.40, NOT_CONVERGED at quick depth, base = variant 2, status partial.
- Merged verdict: **FAIL** (one Blocking finding, five Medium, three Note).
- Coverage: parsed requirement IDs 0 (the source labels R1 to R5 and A1 to A6 have no hyphen); inferred rows 11, all mapped to a task: `coverage_pct` null (parsed-only), `coverage_pct_union` 1.0.

## Summary

The plan covers every requirement of its source, and its design (new brief wording, a deny flag on the coordinator launch only, a fail-fast menu check, one gated paid run) matches the real code. One defect in substance stands: Task 4 records the coordinator's tool list at a point that Task 3 makes unreachable on the very failure the plan targets, so the plan's own per-case list cannot be delivered. Five Medium findings and three Notes are wording and acceptance gaps.

## Findings (merged, grades by consequence)

| id | grade | where | what |
|---|---|---|---|
| F1 | Blocking (Decision) | Task 3, Task 4, Task 5 | `delivered_within_limit` calls `suite.wait_relay(ask_id)` first (`tests/paid/test_terminal_asks_real.py:125`) and Task 4 puts the `coordinator_tools` line right after `check_scan` (`:126`; plan line 75). Task 3 makes `wait_relay` raise on the menu, so the line never runs on that path; C0 and C3 never call the function. The spec's R4 stays met because `Suite.save` writes the screen and copies each existing transcript on each case exit (`tests/paid/harness.py:750-771`, called from the `finally` of `case`, `tests/paid/test_terminal_asks_real.py:100-101`). Fix: record the list where every case ends and test it through the real `case` path. |
| F2 | Medium | Constraints | The spec's pull request (`source.md:31`) has no owner in the plan. Fix: one line saying it is opened after Task 5 by `/sc:pr-submit --monitor 3`, outside the executor. |
| F3 | Medium | Task 5 | "stop" is undefined: an assertion failure only calls `case_failed()`; the cap is two failed cases (`tests/paid/budget.py:37`). Fix: say "do not start another run" and name the cap; do not add a first-failure stop. |
| F4 | Medium | Constraints, Task 3 | The third UNVERIFIED item of `source.md:32` (wrapped menu text) is dropped from the plan. |
| F5 | Medium | Task 5 | The first-time gates of `source.md:24` (a table in the earlier report, E4 at `source.md:14`) are not named in Task 5's report contents or acceptance. |
| F6 | Medium | Task 1 | The phrase "the only tool you use is Bash" is asked in the body but not pinned in the acceptance or the brief test. |
| F7 | Note | coverage matrix | No inferred rows for the Constraints span or the later clauses of R3 and R5. |
| F8 | Note | Task 5 | The report acceptance is unconditional although a blocked-without-go path is allowed. |
| F9 | Note | Task 3, Task 2 | The fixture is a trimmed tail; Task 2 has no branch for another flag spelling. |

## Evidence

- `tests/paid/test_terminal_asks_real.py:100-101` (`finally: suite.save(name, suite.notes)` in `case`).
- `tests/paid/test_terminal_asks_real.py:125-126` (`message = suite.wait_relay(ask_id)` then `scan = timing.check_scan(...)`).
- `tests/paid/harness.py:750-771` (`Suite.save` writes screens and copies transcripts).
- `tests/paid/harness.py:622-631` (`Suite.wait_relay`).
- `tests/paid/harness.py:90-98` (`COORDINATOR_BRIEF`).
- `tests/paid/budget.py:37` (`MAX_FAILED_CASES = 2`).
- `.dev/tasks/to-do/TASK-WF-briefFixSource-20261208-152701/source.md:31` (the pull request constraint) and `:32` (three UNVERIFIED items).
- `.dev/tasks/to-do/TASK-WF-briefFixSource-20261208-152701/TASK-WF-briefFixSource-20261208-152701.md:22` ("the executor commits nothing and opens no pull request") and `:75` (Task 4 body).

## Evidence validation

The evidence-validator re-read all 11 file:line citations: 11 verified, 0 dropped (`artifacts/evidence-validation.md`). Three wording points it raised were corrected above (the planned `coordinator_tools` line, the "table" source, the `Suite.save` verbs). Findings F3, F6 to F9 cite plan lines and were checked against the plan text.

## Deviation register

None (UC-1: no diff under audit). Reuse, reachability and runtime-surface sweeps are UC-2 only and did not run.

## Grounding gaps

- The reviewers ran against the live checkout, not an isolated snapshot (`reviewer_isolation: disabled`).
- Reviewer 1's self-report names a model that does not match its pinned class (`identity_mismatch_suspected: true`).
- The debate ran at quick depth: no Round 2, no invariant probe (Round 2.5 skipped by rule).
- No test, lint or paid run was executed: this is a plan review.

## Recommendation

Repair F1 (blocking) in the plan on a copy through the workflow's surgical route. The Medium findings F2 to F6 are cheap one-line additions that the repair may take in the same edit but are not required by the gate; the Notes need no action. After repair, the plan goes to `/sc:implement` only on the coordinator's go.
