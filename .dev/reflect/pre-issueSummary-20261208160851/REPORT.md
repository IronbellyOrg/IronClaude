# Reflect report (UC-1, pre-execution): plan TASK-WF-issueSummary-20261208-160723

- Mode: pre. Tier reached: 2 (forced by `coverage_degraded: parsed-sparse`; `S_dev_density` 0.25 also exceeds 0.20).
- Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/TASK-WF-issueSummary-20261208-160723.md`
- Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261208-160723/source.md`
- Verdict: FAIL for the plan as written. Three blocking findings, four Medium, four Note. The reflect run itself is advisory and did not edit the plan.
- Merged by: `sc-adversarial-protocol` Mode A over three reviewer cards (merge method `adversarial`, convergence 1.00, convergence status BLOCKED_BY_INVARIANTS because of one unsettled invariant, see "Not settled").
- Calibrated confidence of the Tier 1 card: 0.52 (the card said 0.80). Reviewer cards: 0.80, 0.82, 0.77.

## Blocking findings

| Id | Where | Finding | Evidence |
|---|---|---|---|
| MF-1 | plan lines 31 and 36 | The free-gate `grep` for deleted helper names matches live code, so the "no hit" criterion fails on a correct tree and Task 1 stops before the paid run. `delivery_seconds` is a live case-notes key (`tests/paid/test_terminal_asks_real.py:152`, and `tests/paid/test_harness.py:1606` reads it) and the free tests assert the deleted names are absent (`tests/paid/test_harness.py:1786`, `:1962`, `:2003`, `:2120`); `tests/skills/test_confirmation_channels.py:125` and `:240` match as substrings of test names. Fix: check only that the deleted helpers are no longer defined or called in `tests/paid/*.py` (a `def`-only check), or rely on the existing pin tests. |
| MF-2 | plan line 37 | Task 1's evidence criterion requires `titles/at-end-*`, `titles/at-ask-*`, both sweep `result.json` files and `relay-messages.txt` unconditionally. They are written only inside C4 after assertions that can fail (`tests/paid/test_terminal_asks_real.py:504`, `:508-510`, `:544`), and `relay-messages.txt` only after both delivery witnesses pass (`tests/paid/test_terminal_asks_real.py:164`). A correct run that records a legitimate C4 FAIL, or stops at the free gate, cannot meet it; the only way out would be a rerun for captures, which the source forbids (`source.md:11`). Fix: make the evidence files conditional ("present, or their absence is recorded with the outcome that prevented them") and let Task 4 own the "deferred" reading. |
| MF-3 | plan lines 46 and 70 | Task 2 writes a settled case to `./artifacts/paid-run/attempt-2/`, but Task 4 reads only the top-level `titles/` and `sweeps/` folders. When C4 first completes in attempt 2 (a new pytest process, a new Run id), Task 4 would call the gate "deferred" although complete captures exist. Fix: Task 4 (and Task 3) read the attempt folder that ran C4 to completion and name it. |

## Medium findings (recorded, not repaired by the workflow route)

| Id | Finding | Evidence |
|---|---|---|
| MF-4 | Task 3 asks for the ledger-row witness (`delivery`, `receipt`), V2 (push message type) and V3, but the harness saves none of them to the case notes; the ledger is in a pytest temp folder; there is no "not recorded" fallback. | plan line 59; `tests/paid/test_terminal_asks_real.py:523`; `tests/paid/harness.py:750-771` |
| MF-5 | Per-attempt and cumulative cost are not defined: with carried-over `IRONCLAUDE_PAID_SPENT_*`, `total_usd` in attempt 2 already includes attempt 1. | `tests/paid/harness.py:726-730`, `:752` |
| MF-6 | The U3 gate outcome set (plan line 70) is not closed over design section 5.6: a complete capture where the title prefix did not survive fits none of the three outcomes. | `.dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md:367`, `:376` |
| MF-7 | The plan names no approver for attempt 2 and no pull-request route for a `tests/paid` fix, although design section 8.5 lists "one paid rerun" as a decision not to change without asking. | `.dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md:499` |

## Notes

- MF-8: the sweep captures write `.dev/sweeps/paid-run-default` and `paid-run-run` outside `./artifacts/` (`tests/paid/harness.py:702`); gitignored, design-acknowledged.
- MF-9: `pytest tests/paid --collect-only -q` lists every test in `tests/paid`, not seven (plan line 36).
- MF-10: Task 2's acceptance names three helper callers as if the fix target were known (plan line 51).
- MF-11: Task 2 and Task 3 do not account for all four preservation obligations of `source.md:29`, concurrency in particular.

## Coverage (inferred rows, Step 1B.0 Pass 2; see `artifacts/coverage-matrix.md`)

parsed_count 0, inferred_count 8. `coverage_pct` (parsed-only): null. `coverage_pct_union`: 0.75. `unmapped_requirements_union`: INF-001 (constraint-only), INF-007 (partial). The merged review also marks INF-002 partial, because MF-1 stops the single run before any spend.

## Not settled

INV-001 (HIGH, UNADDRESSED, raised by the fault-finder and not tested by the advocates): the paid run lasts over an hour, longer than one foreground shell call; if pytest is killed, the suite teardown is skipped and the looping coordinator and the C5 automation can stay running (`tests/paid/harness.py:773`). Not counted among the findings; flagged for a person to decide.

## Degraded components and caveats

- `graph:stale` (codegraph index behind; Grep and Read used).
- `t2_vendor_diversity: single` (three gateway tiers of one vendor), warn-only.
- `executor_class_resolved: false`: the orchestrating session is sonnet-class and the standard rotation (sonnet, haiku, opus) was used, so the anti-self-confirmation guarantee is weakened.
- `calibrator_diversity: degraded`: the calibrator class (opus) is also reviewer 3's class.
- The adversarial scoring passes were done by the orchestrating agent; the position-bias check guards only reading order.
- Reviewer cards were persisted by this orchestrator from the reviewers' replies, with the wording shortened.

## Inferred-requirements postscript

Eight rows, all kept (none dropped); the table is in `artifacts/coverage-matrix.md`.

## Next step

`sc:workflow` Wave 4R: three blocking findings, so the surgical route (fewer than four blockers) repairs a copy of the plan for MF-1 to MF-3 and places it as a new package. Nothing else is changed.
