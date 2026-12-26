# Task 3: candidate counts before and after the wider secret scan

Source of the two runs: `./artifacts/t3-before.md` (the scan as it was) and `./artifacts/t3-after.md` (the scan with the experiment's own pattern). Both ran `prepare_cases.py candidates` on this checkout (HEAD c6977b1fd) and both ended with exit code 0. No diff text of any candidate is in this file or in those two.

The case limit (130 lines or 24 KB) is measured here for the diff text alone; the task text is not counted here.

## Side by side

| Count | Before (this task) | After (this task) | Planning, second measurement | SPEC.md decision 2 |
|---|---|---|---|---|
| Ledgers read | 225 | 225 | 225 | not quoted |
| Task starts | 1,966 | 1,966 | 1,966 | not quoted |
| Candidates before the three rules that read the diff text | 82 | 82 | 82 | not quoted |
| `diff-unreadable` | 0 | 0 | 0 | not quoted |
| `case-size` | 9 | 9 | 9 | not quoted |
| `secret-scan` | 1 | 4 | 4 (chosen pattern) | not quoted |
| Candidates | 72 | 69 | 69 | 71 |
| Packages with a candidate | 48 | 46 | 46 | 48 |
| Packages with two or more candidates | not taken | 17 | 17 | not quoted |
| Supply (one per package, plus one more for each package with two or more) | not taken | 63 | 63 | not quoted |

The 82 of this task is the sum of the candidates and the three refusals of the same run (72 + 0 + 9 + 1, and 69 + 0 + 9 + 4). The eleven earlier reasons have the same numbers in both runs and in the second measurement.

## Stop rule of the task

- `secret-scan` after the change: 4. The limit is 10. Not passed.
- Supply after the change: 63 (46 packages, 17 of them with two or more candidates, counted from `draw/candidates.jsonl`). The draw needs 33. Not below.

## Differences and their causes

- After, against the second measurement of planning: no difference in any count.
- Before, against planning ("today's patterns refuse 0 of 82 candidates", first measurement): this run finds 1. Cause: the first measurement read another candidate set (it did not yet drop `.dev/tasks/` paths from a task's files), and the second measurement tried only the chosen pattern, not today's scan. The one candidate is task T1 of package `TASK-WF-issueSummary-20261225-042539`; an imported pattern (`generic_password`) matches one unchanged line of its diff. Whether that task was in the first candidate set: cause not found (the scripts of that measurement were not kept).
- The change adds 3 refusals to that 1: task T4 and task T14 of package `TASK-WF-designSpec-20261212-234656` (one unchanged line each) and task T1 of package `TASK-WF-fixThePrSubmitMe-20261214-211429` (one added line). Only the experiment's own pattern matches these three; whether the matched text is a real secret was not judged, by the stated limit of the plan decision (a long plain name after a listed name is refused although it is harmless).
- The plan decision writes "the chosen pattern refuses 4 of 82". Read against this run, the scan is reached by 73 of the 82 (9 stop at `case-size` first), so it is 4 of 73; the number 4 is the same.
- Against SPEC.md decision 2 (71 candidates in 48 packages): 69 in 46 now. Cause as the planning record gives it: ledgers finished since that measurement and the rule changes of this plan (among them the two new diff-text rules `case-size` and `secret-scan`, which take 13 here). The share of each: cause not found.
