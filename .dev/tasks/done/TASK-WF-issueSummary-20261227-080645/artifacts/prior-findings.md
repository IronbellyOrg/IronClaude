review: final, outside the 4-review cap

# Final plan review: TASK-WF-issueSummary-20261227-080254

## In plain words

Background: final review of the part 1 plan for issue 1790.
What each answer does: No answer needed.
Risks: one check in Task 3 cannot be run.

Verdict: FAIL.

| id | grade | evidence | defect |
|----|-------|----------|--------|
| F1 | Blocking (Decision) | plan:59 | The check asks for a comparison after the change is committed, and nothing in the plan commits. |

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "other", "anchor": "must still report no difference after the change is committed", "refs": ["Task 3"], "claim": "Blocking (Decision): no step commits, so the check cannot be run when the task is reviewed."}
```
