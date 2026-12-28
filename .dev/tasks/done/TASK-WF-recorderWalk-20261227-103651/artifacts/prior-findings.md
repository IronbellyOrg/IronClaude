review: 2 of 4

Verdict: FAIL. F1 to F4 resolved. blocking 1, medium 3, note 5.

## Findings

B1 Blocking (Missing): Task 5 freezes only this build plan; the request and the issue require the experiment's own plan too. Add `.dev/issues/1666/issue-body.md` and `.dev/issues/1666/parts/*.md` to the files named in the Task 5 freeze (hashes only; nothing under `.dev/issues` is changed or staged).

R1 Medium: Task 3 copies only from parts 05 to 09 and the issue text; the bad-run rules of `.dev/issues/1666/parts/03-paired-runner.md` lines 14-15 decide results of the three token savings. Include them.

R2 Medium: the scoring marker lives in the folder passed as an argument, so another empty folder allows a second verdict. `freeze` and `score` also refuse when a verdict file already exists, or the marker goes at one fixed path.

R3 Medium: PASS is decided before the second hash check. A failed second check makes the verdict FAIL, with a test.

Notes: with fewer than 12, say `walk.json` is still written; name the project-folder filter `realcheck.candidates` needs; give the three exploration session ids; one unreadable session rejects several packages; a session may belong to several packages.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"prior": "F4", "status": "resolved"}
{"id": "B1", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "run `freeze` over the copies and these files", "refs": ["Task 5"], "claim": "The experiment's own plan is not frozen."}
```
