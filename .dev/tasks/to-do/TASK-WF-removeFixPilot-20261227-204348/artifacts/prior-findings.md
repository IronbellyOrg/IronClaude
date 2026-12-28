review: 3 of 4

Verdict: PASS. scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn. F1 resolved.

Block form: the reviewers graded F2 to F6 of review 2 and F2 and F3 of review 3 `Medium` but wrote severity MINOR, because the author's brief did not say that a Medium finding is written MAJOR and not blocking. They are listed here in that form, with their claims unchanged: M1 to M5 are review 2's F2 to F6, and M6 and M7 are review 3's F2 and F3.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"id": "M1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "skip mark, adding `import pytest` when the file lacks it.", "refs": [], "claim": "Medium: the plan does not say where to insert the import, and inserting it above a from __future__ makes the test file a syntax error."}
{"id": "M2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "the parts not yet written make it fail.", "refs": [], "claim": "Medium: the replacement test requires controls, which only Task 2 writes, so Task 1 ends with a failing test."}
{"id": "M3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Run only this folder's tests locally; the full suite runs on the pull request.", "refs": [], "claim": "Medium: the design's requirement that the experiment's tests finish in under 60 seconds has no criterion."}
{"id": "M4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "every non-proving test that passed with the fix also passes or skips in both runs without it", "refs": [], "claim": "Medium: classify needs the same state in both runs, so a test that passes once and skips once makes the weakened control inconclusive."}
{"id": "M5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "compared with itself: each assert that is a single comparison", "refs": [], "claim": "Medium: the rewrite evaluates the left side twice, so a left side with side effects can break the control."}
{"id": "M6", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "every proving test's failure message (which `run` names with the test)", "refs": [], "claim": "Medium: an AssertionError raised by product code or a test helper passes the message check, so the weakened control can come out broken."}
{"id": "M7", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Both rewrites also require that, in the ordinary run without the fix", "refs": [], "claim": "Medium: no acceptance check tests that the two rewrites are refused when a proving test's failure is not a failed assert."}
```
