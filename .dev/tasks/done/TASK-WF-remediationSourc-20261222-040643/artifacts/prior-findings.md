review: final, outside the 4-review cap

(Persisted by the coordinator from the reflect-reviewer reply of 2026-12-22T04:06:17Z; reviewer class opus, read-only. The BEFORE and AFTER copies are shortened to the changed text; the full lines are in `diff-w.txt` in this folder.)

## Evidence block

Source: `.dev/reflect/pre-remediationSourc-20261222030046/final-review/diff-w.txt` (supplied by the coordinator; not rerun by the reviewer). Candidate: plan TASK-WF-remediationSourc-20261222-040214 (sha256 4b6f0bba82df809498f27f12a61350f5ffbedadd908f101af8a5adb3833fed0f); baseline: archived plan TASK-WF-remediationSourc-20261222-035403 (sha256 274fd6294d3e3eccb971ca241c84d4a17e1b44746a261346bcdb989b7f50fab1).

Changed hunks: the slug; the Constraints file clause (now the exact file list); Task 1's baseline step (first line of `./artifacts/t1-mypy-baseline.log` is `git rev-parse HEAD`); one ruff format and ruff check bullet in each of Tasks 1, 2 and 3; Task 5's wording and its acceptance line; Task 6's closing sentence and a new `git diff --name-only <commit>` step with an acceptance bullet.

## Findings

### F1: Blocking (Decision), origin=changed. The new changed-file check in Task 6 fails on a correct run

Candidate text (Task 6, plan line 119 and acceptance line 126):
> Last, run `git diff --name-only <commit>`, where `<commit>` is the first line of `./artifacts/t1-mypy-baseline.log`, and save its output in the same log (D-005).

> - The logged `git diff --name-only` output lists only files from the Constraints list (D-005).

Allowed list (Constraints, line 25): the twelve named files plus "the package `./artifacts/` folder".

What goes wrong: `git diff --name-only <commit>` compares the starting commit with the working tree for every file git tracks, and that includes staged new files. The project rule, restated in the executor's own reference `/home/coder/.claude/skills/sc-implement-protocol/refs/managed-workspace.md` line 36, says `.dev/tasks/` is always staged (`git add .dev/tasks`): the package, its `progress.md` ledger and `artifacts/` included. So the logged output will list the package's own files outside `./artifacts/` (`progress.md`, the plan `.md`, `source.md`, `return-contract.yaml`), which are not on the Constraints list, and files already staged before the run started (the staged archive packages).

Grading sentence: An implementer who follows the stated text as written logs a `git diff --name-only` list that includes the staged `.dev/tasks/` package and archive paths. That outcome is wrong because the acceptance bullet requires that the list "lists only files from the Constraints list", and those paths are not on it. A correct run therefore fails Task 6's own acceptance check, and the FINAL review then returns `issues`, which blocks archiving (managed-workspace.md lines 55 and 70).

Smallest fix: limit the command to exclude the task folder, for example `git diff --name-only <commit> -- . ':!.dev/tasks'`; or add `.dev/tasks/` to the allowed list in the acceptance bullet.

### F2: Medium, origin=changed. Task 5's instructions and its acceptance line disagree on the marker

Candidate text (line 107): "so each says that a never-created `Coordinator.jsonl` reads as an empty ledger (exit 0), that workspace setup creates it once with `asks create-ledger`, and that one that existed and is now missing exits 3 `missing_source` (D-004)". Acceptance (line 110): "they name the creation marker and `asks create-ledger` and state that a never-created ledger reads as empty". The instructions never say to mention the creation marker, but the acceptance line requires it. The baseline already had this gap. Medium because the acceptance line is in plain view.

### F3: Medium, origin=changed. Task 1's acceptance does not check the commit line that Task 6 depends on

Task 1 (line 31) writes `git rev-parse HEAD` as the first line of `./artifacts/t1-mypy-baseline.log`; Task 1's acceptance (line 42) checks only that the log holds the mypy output and ends with mypy's result line. Task 6 reads `<commit>` from the first line. Not blocking: the instruction itself is clear.

### Checked, no defect found
- The Constraints file list matches the nine source Files plus the three files added by Revision 1. Every file Tasks 1 to 5 edit is on the list.
- The ruff bullets in Tasks 1, 2 and 3 name exactly the files each task edits.
- Task 6's new stop rule agrees with its acceptance bullets (exit code 0, mypy count no higher than the baseline).
- Task 6 still reads the mypy count from the last line of the baseline log; the commit hash is the first line.
- No numbered or checkbox lines, no absolute paths in links, no new `Depends on` lines.

verdict: FAIL

Coverage: every changed hunk of the supplied diff, the whole candidate plan, the plan source (Revision 1, lines 46-70), the medium-findings file (context only) and the executor's managed-workspace reference. Not checked: the live git index (F1 holds without the staged archive files, because staging `progress.md` alone is enough); whether lines 175, 516 and 685 of `merged-requirements.md` hold the text Task 5 assumes; whether the files the ruff bullets name are already ruff-clean; the baseline plan file directly (the supplied diff was used).

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "The logged `git diff --name-only` output lists only files from the Constraints list (D-005).", "claim": "Because .dev/tasks/ is always staged, git diff --name-only against the starting commit lists the package's progress.md, plan, source.md and the already staged archive packages, none of which is in the Constraints list, so a correct run fails Task 6 and the FINAL review."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "they name the creation marker and `asks create-ledger` and state that a never-created ledger reads as empty (D-004)", "claim": "Task 5's instructions never mention the creation marker, but its acceptance line requires the three lines to name it, so following the instructions alone fails the check."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "first write the output of `git rev-parse HEAD`, the commit the run started from, as the first line of `./artifacts/t1-mypy-baseline.log` (D-005)", "claim": "No Task 1 acceptance bullet checks the commit line that Task 6 reads, so a missing or wrong line passes Task 1 and only shows up in Task 6."}
```
