review: 2 of 4

Verdict: FAIL. One independent read-only reviewer on `TASK-WF-removeFixPilot-20261227-203855`. One blocking finding (F1); five Medium (F2 to F6); two Note (F7, F8). Fixes named by the reviewer:

- F1: allow the comparison and condition rewrites only when every proving test's failure in the ordinary run without the fix is a failed assert (the message starts with `assert` or `AssertionError`).
- F2: `import pytest` goes after any `from __future__` import.
- F3: the replacement test of Task 1 must not require `controls`, which Task 2 writes.
- F4: the design wants the experiment's tests to finish in under 60 seconds; no criterion says so.
- F5: eligibility must require the same state in both runs without the fix.
- F6: "compared with itself" must not evaluate the left side twice.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "other", "anchor": "The comparison and condition rewrites are also not applicable unless assert statements are the only checks in the function", "refs": [], "claim": "Blocking (Decision): a proving test that fails without the fix because the code under test raises still fails after the condition-True or compared-with-itself rewrite, so the weakened control answers proved."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "skip mark, adding `import pytest` when the file lacks it.", "refs": [], "claim": "Medium: the plan does not say where to insert the import, and inserting it above a from __future__ makes the test file a syntax error."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the parts not yet written make it fail.", "refs": [], "claim": "Medium: the replacement test requires controls, which only Task 2 writes, so Task 1 ends with a failing test."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Run only this folder's tests locally; the full suite runs on the pull request.", "refs": [], "claim": "Medium: the design's requirement that the experiment's tests finish in under 60 seconds has no criterion."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "every non-proving test that passed with the fix also passes or skips in both runs without it", "refs": [], "claim": "Medium: classify needs the same state in both runs, so a test that passes once and skips once makes the weakened control inconclusive."}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "compared with itself: each assert that is a single comparison `a <op> b` becomes `a == a`;", "refs": [], "claim": "Medium: the rewrite evaluates the left side twice, so a left side with side effects can break the control."}
```
