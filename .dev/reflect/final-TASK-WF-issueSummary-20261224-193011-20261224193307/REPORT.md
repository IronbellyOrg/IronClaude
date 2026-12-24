review: final, outside the 4-review cap

## In plain words

Background: the plan for issue 1701 was reviewed one last time after its medium repairs.
What each answer does: No answer needed.
Risks: a test that sets the new size cap on the old code must allow a missing constant, or it fails for the wrong reason.

## Result

Surface: the changed hunks and the code they touch. No tests were run. The header-rule order agrees with the code; every listed token case except the exempt one leaks on the old code; the added test file pins the edited wording.

verdict: PASS (0 blocking, 0 medium, 1 note)

Note F1: the old secrets.py has no cap constant, so a test that patches it needs raising=False to show a leak.

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "fail on the unchanged `secrets.py` by a leaked part or a wrong count (QA2)", "refs": [], "claim": "A test that patches the new cap constant on the old code needs raising=False."}
```
