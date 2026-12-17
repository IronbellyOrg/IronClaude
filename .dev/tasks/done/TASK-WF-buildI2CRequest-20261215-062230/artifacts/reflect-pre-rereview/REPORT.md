review: 2 of 3

# Re-review of the repaired plan TASK-WF-buildI2CRequest-20261215-062230

Form: shortened, one fresh read-only `reflect-reviewer`; the reviewer wrote no file and I saved its answer here. Baseline: the archived plan `.dev/tasks/archive/TASK-WF-buildI2CRequest-20261215-061101/`. Candidate sha256: 26be9d675334a00a143602fe3a668c9c1561ec29d5ccae1533235db3afe3222d. The diff it read is `diff -w baseline candidate`: three hunks (the slug line, the Task 2 body, the Task 2 first acceptance line).

verdict: PASS (scoped PASS: changed lines + prior blockers)

F1 is resolved: the Task 2 body, test sentence and acceptance line now state one shape (the first pair keeps its task under the id, the second pair's task is not stored, a problem naming both pairs goes into the `problems` list of `build`, so `build map` fails). The reviewer checked that this is implementable against `scripts/lib/workmap.py` (`build_tasks` has a 3-tuple return and no problems channel; `build` owns `problems`; `iterplan.py` fails `build map` on a non-empty list) and that no other caller of `build_tasks` exists.

Notes (origin=changed, none blocking): N1 the executor must choose how `build_tasks` hands a problem back (a fourth return value or a list argument); N2 "first pair" is the first in `groups` order, so the test must order its data; N3 the dropped pair's stories stay in `stories` with an empty task, harmless because `build map` stops on the problem.

Not checked: no test or command was run; the first review's Medium and Note findings were not re-raised.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "reports a problem naming both pairs, and the result holds exactly one task for the id", "refs": ["Task 2"], "claim": "build_tasks has no problems channel today; the executor chooses a fourth return value or a list argument."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the first pair keeps its task under the id", "refs": ["Task 2"], "claim": "First means first in groups order; the test data must set that order."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the second pair's task is not stored", "refs": ["Task 2"], "claim": "The dropped pair's stories keep an empty task; harmless because build map fails on the problem."}
```
