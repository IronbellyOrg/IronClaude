review: final, outside the 4-review cap

## In plain words

Background: This is the last check of the revised work plan for issue 1853 (both safety checks miss the program name `orca-ide`). It covers only the lines changed to fix three lesser weaknesses, and what those lines touch.
What each answer does: No answer needed. The verdict is just before the last section.
Risks: Nothing was run. A technical reference document may still say in places that the gap is open after the plan has been carried out (first finding).

## Evidence block

### BEFORE (baseline)

```text
< slug: TASK-WF-remediationSourc-20261225-145836
< Add a second pair of dictionaries for the name `orca-ide` and parametrised tests over them, built by swapping the program word of the existing `BLOCKED` rows (every row whose command word is the literal `orca`, bare or at the end of a path; the rows whose command word is a `$` substitution or variable are not swapped). The draft `.dev/issues/1853/task1-1816-tests.patch` may be read for its `BLOCKED_IDE` and `ALLOWED_IDE` lists; its rewrite of `BLOCK_MESSAGE` is dropped.
< - `BLOCK_MESSAGE` and every existing row and test of the file are unchanged; the new blocked rows assert exit code 2, empty output and exactly `BLOCK_MESSAGE` on the error stream.
< Depends on: Task 4
< - `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py tests/hooks/test_require_orca_worktree_agent.py tests/skills/test_issue_orca_worktree.py` passes; output saved as `./artifacts/t6-four-files.log`. This is the four-file run the issue asks for; the before-fix failures are the three fail-first logs of Tasks 1 to 3.
< - `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` line 230. In the same file the two rows that record the defect (near lines 1696 and 2044) are updated to say that `orca-ide` is now seen by both guards (issue 1853) and that `orca-dev` and `orca.cmd` are still not seen. Dated probe tables and the older row at line 208 are history and stay.
< - The four documents state version 7 and what it adds; the two defect rows name `orca-ide` as seen and `orca-dev` and `orca.cmd` as still unseen; no sentence about the pre-push hook changed.
```

### AFTER (candidate)

```text
> slug: TASK-WF-remediationSourc-20261225-150430
> Add a second pair of dictionaries for the name `orca-ide` and parametrised tests over them, built by swapping the program word of the existing `BLOCKED` rows (every row whose command word is the literal `orca`, bare or at the end of a path; the rows whose command word is a `$` substitution or variable are not swapped). (M3) Each swapped row is run in both forms, bare `orca-ide` and `/opt/Orca/resources/bin/orca-ide`, under distinct dictionary keys. The draft `.dev/issues/1853/task1-1816-tests.patch` may be read for its `BLOCKED_IDE` and `ALLOWED_IDE` lists; its rewrite of `BLOCK_MESSAGE` is dropped.
> - `BLOCK_MESSAGE` and every existing row and test of the file are unchanged; the new blocked rows assert exit code 2, empty output and exactly `BLOCK_MESSAGE` on the error stream. Every swapped `BLOCKED` row is present in both the bare and the path form (M3).
> Depends on: Task 4, Task 5
> - `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py tests/hooks/test_require_orca_worktree_agent.py tests/skills/test_issue_orca_worktree.py` passes; output saved as `./artifacts/t6-four-files.log`. This is the four-file run the issue asks for; the before-fix failures are the three fail-first logs of Tasks 1 to 3. The worktree guard tests in this run need Task 5 (M4).
> - `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` line 230. In the same file the two rows that record the defect (near lines 1696 and 2044), and the current-state statements near lines 84, 1494 (heading and statement), 1698, 2021 and 2033 (M5), are updated to say that `orca-ide` is now seen by both guards (issue 1853) and that `orca-dev` and `orca.cmd` are still not seen. Dated probe tables and results and the older row at line 208 are history and stay.
> - The four documents state version 7 and what it adds; the two defect rows and the statements listed with them (M5) name `orca-ide` as seen and `orca-dev` and `orca.cmd` as still unseen; no sentence about the pre-push hook changed.
```

## Checks on the changed lines

**Task 2 (tests for the worktree check, both name forms).** No blocking defect.
- Every existing blocked test case with a literal `orca` is still refused after the Task 5 script edit, whether the name is bare or has a path in front. I traced this through the script for the wrapper, inline-script (heredoc) and two-command cases.
- The test cases that start with a `$` variable or substitution are excluded in both the old and new text, so the new acceptance line does not contradict that.

**Task 6 (new dependency on Task 5).** No defect.
- The task order has no loop.
- The launch check's main test file does not read the version constant that Task 6 changes (a search for it found nothing), so Task 5's test run does not secretly need Task 6.

**Task 7 (more out-of-date lines in the technical reference).** The plan's text is consistent with itself and its acceptance check can be met. Two lesser gaps are below.

## Findings

**F1 (Medium, origin=changed): the list of out-of-date statements is incomplete.**
The plan calls the listed lines "the current-state statements", but `/home/coder/workspaces/worktrees/IronClaude/issue-1853/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` has at least these others:

| Line | What it will still say |
|---|---|
| 664 | A bound session that types `orca-ide orchestration worker-start` "is not stopped by the guard". |
| 1036 | Both scripts match only `orca`; "Nothing is fixed, merged or deployed". |
| 1512 | "The guard is not fixed". It sits under the heading at 1494, but the plan names only that "heading and statement". |
| 1484 | The guard classifies a word whose base name is "exactly `orca`". |
| 1080, 709, 297 | The name check applies to `orca` only. |

- An implementer who follows the plan leaves these lines in place. Task 7's later search looks only for version statements, so it will not catch them.
- It is not blocking: the requirements name only the two defect rows (`source.md`, line 45), and no stated text or acceptance check is broken.
- Fix: add these lines to Task 7, or record them as a follow-up.

**F2 (Medium, origin=changed): the instruction does not fit line 2033.**
- That line is about missing tests: "none runs the guard or gate under `orca-ide`/`orca-dev`".
- The plan says only to state that both checks now see `orca-ide`. An implementer could add that and keep the old clause, which Tasks 1 and 2 make false for `orca-ide`.
- Fix: say that line 2033 should record that tests now run under `orca-ide` and still not under `orca-dev`.

**F3 (Note, origin=changed): review labels are left in the plan text.**
- "(M3)", "(M4)" and "(M5)" appear in Tasks 2, 6 and 7, and the plan never says what they mean.
- This is wording only. Fix: delete them.

## Self-check

I searched for a distinctive part of each quoted line, because several lines are too long to print whole. All BEFORE parts are in the baseline and all AFTER parts are in the candidate, so the two files are not swapped.

## What I covered

- **Read:** the brief, the supplied diff, the whole candidate plan, the requirements, the fix log, the worktree check script and its tests, and the earlier review text on the three lesser weaknesses.
- **Technical reference:** I read the passages around lines 82, 654, 1032, 1470 and 1692, and searched the file for name and defect statements. I did not read every long line the search left out, so F1's list is "at least".
- **Not done:** nothing was run, the file fingerprints (sha256) were not recomputed, and the diff was taken as supplied.

## Follow-up candidates

- F1 (Medium): more out-of-date statements in the technical reference.
- F2 (Medium): wording needed for line 2033.
- F3 (Note): review labels in the plan text.

verdict: PASS
scoped PASS: changed hunks and their dependencies

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "the current-state statements near lines 84, 1494 (heading and statement), 1698, 2021 and 2033 (M5)", "refs": ["Task 7"], "claim": "Medium (origin=changed): following Task 7 leaves other statements in the technical reference (at least lines 297, 664, 709, 1036, 1080, 1484 and 1512) still saying the checks see only `orca` or that nothing is fixed."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "1698, 2021 and 2033 (M5), are updated to say that `orca-ide` is now seen by both guards", "refs": ["Task 7"], "claim": "Medium (origin=changed): line 2033 is about missing tests, so the instruction can leave its claim that no test runs either check under `orca-ide`, which Tasks 1 and 2 make false."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "(M3) Each swapped row is run in both forms", "anchor2": "The worktree guard tests in this run need Task 5 (M4).", "refs": ["Task 2", "Task 6", "Task 7"], "claim": "Note (origin=changed): the plan text carries the undefined review labels M3, M4 and M5, a wording defect that changes no test, check or behaviour."}
```
