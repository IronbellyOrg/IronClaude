review: 2 of 4

# Re-review of the regenerated part 3 plan (reflect-reviewer, opus)

Verdict: FAIL. A1 to A4 are resolved. Two new blocking findings in Task 1.

| id | Grade | Task | Finding and fix |
|---|---|---|---|
| N1 | Blocking (Decision): | 1 | A retried `pull --refresh` leaves wave 1 open, because wave 1 is ended again only if it was ended before. End wave 1 when both `carryover.tsv` and `ongoing.tsv` existed and were rebuilt, whether or not it was ended before, and test that a failed then successful refresh resumes at wave 2. |
| N2 | Blocking (Decision): | 1 | `plan-writes` is wave 10 but clears from wave 9 today; "its own wave and later" would leave the plan review ended. Write that `plan-writes` clears from wave 9 and test that wave 9 is not ended. |
| N3 | Note: | 5 | `data/error-codes.json` and the docstring of `plan_stale` still describe the time check. |

## Findings block

```findings-v1
{"id":"N1","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"and only if it was ended before","refs":["REQ-1778002"],"claim":"A retried refresh leaves wave 1 open and the run stays partial."}
{"id":"N2","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"clear the verb's own wave and later ones after its checks pass","refs":["REQ-1778002"],"claim":"plan-writes would leave the plan review marked ended for a changed write plan."}
{"id":"N3","severity":"MINOR","blocking":false,"category":"other","anchor":"Remove the time-keeping lines this makes unused.","refs":[],"claim":"Two texts still describe the time check."}
```
