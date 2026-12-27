review: final, outside the 4-review cap

# Final review of TASK-WF-part06Source-20261227-104424: fail

Saved by the coordinator of the run from the reviewer's answer.

- B1 Blocking (Decision), Task 4, the line that lists every `.dev/` path: the rule leaves out any `.dev/` file that names an attempt, review or repair. Two selected cases deliver their product under `.dev/` (TASK-WF-planInputR2-20261223-041523 T7 and T10: `.dev/issues/1104/research/run.py`, `score.py`), and that code uses these words, so the judge would not see it. Smallest fix: leave out only a file under `.dev/tasks/` that names an attempt, review or repair of the old run; a file the task delivers is never left out.

## Findings block

```findings-v1
{"id": "B1", "severity": "CRITICAL", "blocking": true, "category": "other", "anchor": "a file that names an attempt, review or repair is left out of that change", "refs": ["Task 4", "FR-14"], "claim": "The rule removes the delivered program of two selected cases from what the judge sees."}
```
