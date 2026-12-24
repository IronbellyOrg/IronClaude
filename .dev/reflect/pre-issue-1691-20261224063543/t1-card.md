# T1 reflection card (UC-1, plan review)

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-063239/TASK-WF-issueSummary-20261224-063239.md`
Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-063239/source.md`

## Coverage (qa lens)

| Requirement | Source | Task | Match |
|---|---|---|---|
| REQ-1691001 renamed passed-to-skipped exits 1, names both ids | parsed | 3 | exact |
| REQ-1691002 paired rename with same result exits 0 | parsed | 2 | exact |
| REQ-1691003 non-passing new test cannot be accepted | parsed | 3 | exact |
| REQ-1691004 tests cover the three cases | parsed | 3 | exact |
| REQ-1691005 guide sentence matches the tool | parsed | 4 | exact |
| INF-001 rename pairs with tab reason, results compared (source.md:29) | inferred | 2 | containment |
| INF-002 new non-passing test fails despite approved-change row (source.md:29) | inferred | 3 by reading | none by word rule (0.58) |
| INF-003 existing approved changes keep working (source.md:13) | inferred | Constraints by reading | none by word rule |
| INF-004 no ledger edit (source.md:42) | inferred | Constraints by reading | none by word rule |
| INF-005 plain entries and tab reasons preserved (source.md:18) | inferred | 1 by reading | none by word rule |

## Structure and root cause (analyzer lens)

The fault is at `scripts/ci_selection.py:1121-1132`: a one-sided id is accepted by the expected file or a ledger row without reading its result. The plan changes that loop only. `load_expected` (`scripts/ci_selection.py:970-985`) and `check_compare` (`:1033-1140`) keep their signatures; their only callers are `_cmd_check` (`:1209`, `:1214`) and tests.

## Risks and findings

- T1-1 (Medium): the new-test rule is judged per compared entry, so a skipped test that moved to another lane is refused too, even with a `move` ledger row. The plan states this limit under Constraints. The ledger holds no `move` row today.
- T1-2 (Medium): a renamed file needs one rename line per test id; a whole-file rename line is not offered, and the issue asks only for id pairs.
- T1-3 (Note): a plain id whose parameter holds ` -> <path>.py::` would be read as a rename. No recorded test id contains ` -> `.

## Recommendation

Keep the plan. No blocking gap found: every parsed requirement maps to a task with an observable check.

best_practice_grade: 4 of 5 (tests sit beside existing ones, one difference loop changed, help and guide updated).
