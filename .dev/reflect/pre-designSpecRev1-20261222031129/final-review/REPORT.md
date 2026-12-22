review: final, outside the 4-review cap

Candidate: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040701/TASK-WF-designSpecRev1-20261222-040701.md (sha256 44886f1904cfc0d89fa1435ff553a9df74ce778c1b3d2dea5cb28850536c8381)
Baseline: .dev/tasks/archive/TASK-WF-designSpecRev1-20261222-040127/TASK-WF-designSpecRev1-20261222-040127.md (sha256 8ee8369b5484d82e4aae51020ef45fcf08bf6ce1fc9579664bd47689ed64cd28)

## Step 1 evidence

The changes are the new package id in the slug line, and five edited criteria bullets in Tasks 2, 8 and 11 (D-2 to D-6 wording). The reviewer was given the verbatim `diff -w` output (22 lines).

## Checks

- (a) "make test last and alone": no conflict with any task or Constraint. Task 11 is the last file-changing task; Task 12 writes only under `./artifacts/`.
- (b) Temp dirs under `/tmp`: no conflict with a Constraint or with the line-28 staging constraint.
- (c) Task 8 pytest files exist; `tests/pr_submit/test_static_grep.py` rejects the words `git` and `gh` in `fsm.py`, so the D-4 warning is accurate.
- (d) `grep -c '\*\*VG-4\*\*'` prints 1 against the live skill file today (only line 356 holds the marker).
- (e) The clean-copy method is runnable as written; it assumes `origin/integration` exists locally.

## Findings

- F1 (Medium, origin=changed): Task 11 says "its stray byproducts are removed afterwards (D-5)" but does not name them; a broad cleanup could remove untracked plan files under `.dev/`. Nothing named rests on it.
- F2 (Note, origin=changed): the "deleted after the check" wording is not applied to every temp directory (Task 2's other directories, the Task 11 clean-copy directory). Form only.
- F3 (Note, origin=unchanged): Task 2's mode check `git add` is allowed by the line-28 constraint. Consistent; nothing needed.

No blocking finding is open.

## Follow-up candidates

- F1 (Medium): name the byproducts that Task 11 removes after `make test`.
- F2 (Note): extend the temp-directory wording to every temp directory in Tasks 2 and 11.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

## Coverage

All 22 diff lines, the Constraints (lines 17-28), Tasks 2, 8, 11 and 12, the run order from Task 11 to Task 12, the live SKILL.md line 356, `tests/pr_submit/test_static_grep.py` and the `fsm.py` docstring. The reviewer ran no commands and edited nothing. It did not read `source.md` or the fix map, and did not check that `origin/integration` is current locally.

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "its stray byproducts are removed afterwards (D-5)", "refs": ["Task 11"], "claim": "The make test byproducts to remove are not named, so an implementer cannot tell what to delete and a broad cleanup could remove untracked plan files under .dev/."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "made with `git archive origin/integration` into a fresh `mktemp -d` directory under `/tmp`", "refs": ["Task 2", "Task 11"], "claim": "The 'deleted after the check' wording is not applied to the clean-copy directory or to Task 2's second, third and PATH-stub directories."}
```
