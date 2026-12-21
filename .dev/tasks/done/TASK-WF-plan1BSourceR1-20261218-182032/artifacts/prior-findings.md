# Re-review cycles (surgical route, coordinator ruling of 2026-12-18)

Cycle 1: package TASK-WF-plan1BSourceR1-20261218-181120 (placed from TASK-WF-plan1BSourceR1-20261218-174914, archived as superseded).
Reviewer: reflect-reviewer, opus class, persona QA, "review: 3 of 3" in the protocol's own numbering of the loop (a scoped re-review of the changed lines plus the prior blockers). Baseline sha256 710141dbdd55..., candidate sha256 7dba4fd9f7e2..., prior report sha256 985a1387aa38.... Diff: rereview-1-diff-w.txt in this folder (72 lines).

Verdict: FAIL (one blocking finding open; confidence 0.8).

| Prior blocker | Result |
|---|---|
| R2-F1 layer-test count | resolved |
| R2-F2 `eval report --public-dir` | resolved |
| R2-F3 pilot `keys/` | resolved |
| R2-F4 comment-case edit cutoff | resolved |
| R2-F5 leak-check bound and failure rule | resolved |
| R2-F6 dropped cases and the staged-content guard | OPEN (not fully resolved) |

New findings:
- F1 Blocking (Safety), origin=changed: Task 6 makes the staged-content guard search `dropped/<id>/excerpts` and `dropped/<id>/keys`, but Task 13 only says a failed case's files (the public file, the request, the excerpts folder, the key and the build record under `keys/`) are moved into `dropped/<case id>/` and checks only that they are "found under" it. Read literally, Task 13 moves `excerpts/c05/` to `dropped/c05/c05/` and the key to `dropped/c05/c05.key.json`, which passes Task 13's check and Task 6's synthetic-layout test while the guard finds nothing in a real dropped case. Evidence: plan Task 6 (dropped/<id>/excerpts and /keys, "Task 13 creates them"); plan Task 13 (move into `dropped/<case id>/`, "found under"); cases.py:760 (`excerpts/<id>/xNN.txt`); leak.py:441-446. Reviewer's repair: in Task 13 say the files move to `dropped/<case id>/excerpts/` and `dropped/<case id>/keys/` (same layout under `dev/dropped/`), and add a Task 13 acceptance test that a case dropped by `case-audit` has its key quote caught by `guard_staged` when staged in another file; or have Task 6 search every `*.txt` and `*.key.json` under `dropped/` whatever the layout.
- F2 Note, origin=changed: Task 15's `arms.json` sentence still says "over the 3 invented development cases" while `n` is now the surviving count. Repair: "over the surviving development cases".

Coordinator stop rule: "If that review finds the same blocker again or more than two new blockers, stop and report; do not regenerate." R2-F6 is found open (its defect, a dropped case's text left unsearched, is not yet fixed), so the run stops here. The package is marked FAIL with open blocker R2-F6 and fix_cycles 1; one more surgical cycle (one Task 13 sentence, one acceptance test and the Task 15 note) stays within the protocol's limit of two fix cycles and three reviews and needs the coordinator's word.
