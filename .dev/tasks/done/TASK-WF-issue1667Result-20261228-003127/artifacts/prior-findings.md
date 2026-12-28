# Coordinator review of the result plan (decide 20261228T003045Z-1667-result-plan)

## In plain words

Background: the coordinator returned the plan for the result file.
What each answer does: No answer needed.
Risks: a result that hides runs, reads low, or carries a key.

Plan: /home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/to-do/TASK-WF-issue1667Result-20261228-002246/TASK-WF-issue1667Result-20261228-002246.md

## Findings

- B1, Blocking (Decision): runs can vanish: the index must cover every file under runs/ except the index itself, including runs/baseline-*.json and any run folder of this freeze that has no record (list it). Define left out as any record the scorer does not use for a cell (score.pick), and list every rejected or unused record with its reason; records of before the freeze may be grouped (results.jsonl already holds 25 of them; score.pick ignores extra runs of a filled cell).
- B2, Blocking (Decision): cost and tokens can read low: there is no run-level cost, steps[].usd is empty when a step hits a limit, and judge() sums whatever session files exist even when nulls says a step had none (nulls key tokens:<step>). If any step lacks the value, the run's figure is written `not recorded` or labelled partial.
- B3, Blocking (Decision): lowest, median and highest use only the run score.pick chooses per cell, and say how many of the three had a value (a partial or missing figure is not a value).
- B4, Blocking (Safety): the cleaning of closing texts (runner_env.redact) does not match GitHub or AWS keys, so results.jsonl and result.md need a check for those before they are committed.
- B5, Blocking (Safety): the raw records (about 246 MB) live only in this worktree, so the plan must say the worktree is kept.
- B6, Blocking (Safety): while any run is going no file under the suite folder outside runs/ may be created, changed, renamed or deleted, and the checkout does not move: a run is voided when a file that existed at its start changes or goes, also the worker's own new file. Drafting happens under runs/report-draft/ and is moved into place after the coordinator says every run has ended; the draft folder is then removed so it is not indexed. Arm A is run once, by the coordinator.

## Findings block

```findings-v1
{"id": "B1", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "every file of every one of those runs", "claim": "runs can vanish: the index must cover every file under runs/ except the index itself, including runs/baseline-*.json and any run folder of this freeze that has no record (list it). Define left out as "}
{"id": "B2", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "A value a record does not hold is written `not recorded`, never 0.", "claim": "cost and tokens can read low: there is no run-level cost, steps[].usd is empty when a step hits a limit, and judge() sums whatever session files exist even when nulls says a step had none (nulls key t"}
{"id": "B3", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "the lowest, median and highest of wall seconds", "claim": "lowest, median and highest use only the run score.pick chooses per cell, and say how many of the three had a value (a partial or missing figure is not a value)."}
{"id": "B4", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "as the last line `PASS` or `FAIL`", "claim": "the cleaning of closing texts (runner_env.redact) does not match GitHub or AWS keys, so results.jsonl and result.md need a check for those before they are committed."}
{"id": "B5", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "The frozen suite does not change", "claim": "the raw records (about 246 MB) live only in this worktree, so the plan must say the worktree is kept."}
{"id": "B6", "severity": "CRITICAL", "blocking": true, "category": "missing-requirement", "anchor": "only new files are added", "claim": "while any run is going no file under the suite folder outside runs/ may be created, changed, renamed or deleted, and the checkout does not move: a run is voided when a file that existed at its start c"}
```
