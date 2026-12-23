# Medium findings of the review of plan TASK-WF-remediationSourc-20261222-035403 (for the one Medium pass)

Written by the worker on 2026-12-22 (coordinator order of the same day) because the reflect report of the first review, `.dev/reflect/pre-remediationSourc-20261222030046/REPORT.md`, carries no `findings-v1` block, so `remediate.py medium-ids` could not read its Medium ids. The three findings below are copied from that report (sections D-003, D-004, D-005, graded Medium by the merged card `adversarial/merged-output.md`, rows 3, 4 and 5). The Note D-006 is not part of this pass. The anchors are text copied exactly from the plan as it stands.

## Findings

### D-003: Task 6 sends a lint failure to a task that has already finished
- Evidence: Task 6 says a ruff failure or a higher mypy error count "is fixed in the file that caused it by the task that owns that file, not here"; no task follows Task 6 and no acceptance list of Tasks 1 to 3 runs ruff on its own edits, so a correct run with unformatted new code is likely to stop at Task 6 for an operator ruling.
- Default remediation: add `uv run ruff format` and `uv run ruff check` on the files edited, with exit 0, to the acceptance criteria of Tasks 1, 2 and 3, and reword the Task 6 sentence to say that a failure stops the run for an operator ruling.

### D-004: Task 5's wording contradicts itself and its check would pass without the rule
- Evidence: `source.md:19` asks the three requirement lines to "state that a never-created ledger reads as empty"; Task 5 says "a never-created ledger is an empty ledger created at workspace creation by `asks create-ledger`", and its acceptance line checks only that the lines name the marker and `create-ledger`.
- Default remediation: word the three lines as: a never-created `Coordinator.jsonl` reads as an empty ledger (exit 0), workspace setup creates it once with `asks create-ledger`, one that existed and is now missing exits 3 `missing_source`; add "and state that a never-created ledger reads as empty" to the Task 5 acceptance line.

### D-005: the file limit is looser than the source's and no step checks it
- Evidence: `source.md:29` says "The change is limited to the files listed under Files" and `source.md:52` and `:60` add three files; the Constraints line says "Work only in the files named by the tasks", which also admits files a task names only as evidence; Task 6 checks only its own writes.
- Default remediation: replace the file clause of the Constraints line with the exact list (the nine source Files, `tests/asks/test_asks.py`, `tests/worktree_cleanup/conftest.py`, `tests/observe/conftest.py` and the package `./artifacts/`) and add to Task 6 a logged `git diff --name-only` against the starting commit that lists only those files.

## Findings block

```findings-v1
{"id": "D-003", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "A ruff failure or a higher mypy error count is fixed in the file that caused it by the task that owns that file, not here; this task records the rerun.", "claim": "Task 6 sends a lint failure to a task that has already finished, so a correct run with unformatted new code stops at Task 6 with no route to a fix."}
{"id": "D-004", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "and that a never-created ledger is an empty ledger created at workspace creation by `asks create-ledger`", "claim": "Task 5's wording contradicts itself and drops the rule that a never-created ledger reads as empty, and its acceptance check would pass without that rule."}
{"id": "D-005", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Work only in the files named by the tasks; nothing under `.claude/` is edited or staged.", "claim": "The plan's file limit admits files a task names only as evidence and no step checks the changed-file list against the source's Files list."}
```
