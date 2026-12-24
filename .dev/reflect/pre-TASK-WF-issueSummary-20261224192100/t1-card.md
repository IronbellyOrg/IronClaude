# Tier 1 reflection card (UC-1)

Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261224-191500/TASK-WF-issueSummary-20261224-191500.md
Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261224-191500/source.md

## Coverage
coverage_pct 1.00 (2/2 parsed), coverage_pct_union 0.44 (4/9), coverage_degraded parsed-sparse.
By reading, every inferred row has a task or a plan constraint.

| Requirement | Source | Task | Method |
|---|---|---|---|
| REQ-1700001 | source.md:57 | 1,2,3,4 | exact |
| REQ-1700002 | source.md:58 | 1,2,3,4 | exact |
| INF-001 keep one recorded question | source.md:31 | 2 | containment 0.73 |
| INF-002 join the question file | source.md:31 | none by containment (0.55); read says Task 1 | none |
| INF-003 recognize late answers, not receipts | source.md:31 | none by containment (0.53); read says Tasks 3,4 | none |
| INF-004 before/after tests, keep 1690 tests | source.md:31 | 4 | containment 0.64 |
| INF-005 reply is not owner approval | source.md:33 | none by containment; plan Constraints | none |
| INF-006 no change to 1685 delivery rules | source.md:33 | none by containment; plan Constraints | none |
| INF-007 no format change, no new source of answers | source.md:35 | none by containment; plan Constraints | none |

## Risks and root causes to check
- R1 Task 1: `_file_asks` and `_marker_asks` still treat a background notice as a person's reply, so a question file or marker written BEFORE a notice is dropped. The spec names only a file written AFTER the notice.
- R2 Task 3: "Task 3 adds a new way to settle a question (a read of an output file)". The guard against a wrong match is the snapshot of waiting asks at the job's completion notice; with no notice there is no guard.
- R3 Task 4: a resume is linked by the message id only; an ask that never reported its id stays open.
- R4 Task 4 also changes how the ask's own `--json` result is judged (timeoutMs), which is more than the three cases.

## Acceptance and verification
Each task names a test that fails before and passes after, and saves that output under ./artifacts/. Final run: `uv run pytest tests/sweep/test_asks.py tests/asks`.

## Self-reported confidence
0.82
