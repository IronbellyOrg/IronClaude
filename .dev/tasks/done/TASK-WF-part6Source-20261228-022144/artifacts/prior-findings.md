review: 2 of 4

# Re-review of the part 6 plan after the repository-name addition

## In plain words

Background: one read-only reviewer re-checked the plan.
What each answer does: No answer needed.
Risks: documents that set the repository name themselves could skip the check.

verdict: FAIL

## Prior blocking findings

D1 is open. D2 is resolved.

## Findings

- F1 Blocking (Safety): `SKILL.md` lines 378-380 and `refs/conflict-mechanical.md` lines 181-182 set `REPO` with the first line only, the new Task 1 blocks would copy that, and the Task 3 lookup only refuses empty values. Every planned test passes with a malformed name. Fix: every `REPO=` assignment in these documents, existing or new, inline or fenced, is both Repository lines; the widened scan refuses any other, with a self-check; the Task 3 lookup sets `REPO` with the Repository lines.
- F2 Medium: `tests/pr_submit/test_edge_cases.py` line 271 pins the old `$REPO` sentence and is not named among the tests to move.

## Findings block

```findings-v1
{"prior": "D1", "status": "open"}
{"prior": "D2", "status": "resolved"}
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "safety", "anchor": "A block that writes them out keeps both on one physical line", "refs": ["Constraints", "Task 1", "Task 3"], "claim": "A document that sets REPO itself can omit the owner/name check and pass every planned test.", "repeat_of": "1:D1"}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "The tests that pin the old repository form move to the new one", "refs": ["Task 3"], "claim": "test_edge_cases.py is not named."}
```
