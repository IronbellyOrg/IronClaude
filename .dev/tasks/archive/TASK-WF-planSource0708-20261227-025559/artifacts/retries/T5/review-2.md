1d399481ff44f4da7aabfb817c1a7d2be800b71f 6fc439fe93d92fb6ab42b52bfcee107c056a37c5
F1.1 resolved
F1.2 open

`decide` now calls `_guard()` first (.dev/eval-workspaces/exp-finding-followups/steps.py:230), and the stale-freeze test covers `decide` and every other guarded step (.dev/eval-workspaces/exp-finding-followups/test_steps.py:180).

`steps.py` is 273 lines against the 160-line aim (.dev/eval-workspaces/exp-finding-followups/steps.py:273). `owner-changes.md` item 3 states the overrun but records no waiver (.dev/tasks/to-do/TASK-WF-planSource0708-20261227-025559/artifacts/owner-changes.md:13).

Checked in this review: `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q -p no:cacheprovider` gave 379 passed, and ruff on the same folder passed.

## Acceptance criteria

- T5.AC1 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:345
- T5.AC2 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:364, .dev/eval-workspaces/exp-finding-followups/test_steps.py:376, .dev/eval-workspaces/exp-finding-followups/test_steps.py:383
- T5.AC3 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:418
- T5.AC4 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:436
- T5.AC5 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:446
- T5.AC6 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:462
- T5.AC7 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:471
- T5.AC8 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:482, .dev/eval-workspaces/exp-finding-followups/steps.py:233
- T5.AC9 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:351
- T5.AC10 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:517, .dev/eval-workspaces/exp-finding-followups/test_steps.py:527, .dev/eval-workspaces/exp-finding-followups/steps.py:212
- T5.AC11 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:527
- T5.AC12 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:557
- T5.AC13 met: .dev/eval-workspaces/exp-finding-followups/steps.py:112 (the record path is an argument; no runtime id is read at start)
- T5.AC14 unmet (F1.2): .dev/eval-workspaces/exp-finding-followups/steps.py:273. The three evidence files exist, and the counted total of 2,101 is within the raised limit of 2,200 (.dev/tasks/to-do/TASK-WF-planSource0708-20261227-025559/artifacts/owner-changes.md:11). The 160-line clause is the unmet part.

## New findings (not blocking)

F2.1 ac=scope at=.dev/eval-workspaces/exp-finding-followups/steps.py:143 anchor=none chk=n,n,n,n family=collect-retry fix=When appending, first drop the saved rating or check rows that have the same reader, kind, stage and item id as the new ones, or accept it as a known limit.: `collect` saves the rating rows, the record path and the usage row in three separate writes. If the second or third write is interrupted, the call has no usage row, so running it again appends the same rating or check rows a second time. The verdict does not change, because the scorer keys ratings by item and reader and keeps cleared items in a set; only `ratings.csv` would show the duplicate rows.


