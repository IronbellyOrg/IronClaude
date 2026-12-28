# Counted lines

Against `HEAD`, with `git diff --numstat HEAD` for changed files and `wc -l` for new files. `.dev/tasks/` is not counted.

| File (under `.dev/eval-workspaces/exp-find-then-disprove/`) | Added | Deleted |
|---|---|---|
| `LEFT-OUT-RULES.md` | 23 | 0 |
| `README.md` | 12 | 4 |
| `ftd/run.py` | 53 | 8 |
| `run_study.py` | 1 | 1 |
| `tests/test_run.py` | 20 | 2 |
| `tests/test_run_step.py` | 3 | 1 |
| `ftd/pilot.py` (new) | 254 | 0 |
| `run_pilot.py` (new) | 14 | 0 |
| `tests/test_pilot.py` (new) | 403 | 0 |
| Total | 783 | 16 |

Total counted lines: 799, below the limit of 1,500.

## Scope check

Every changed or new file of this piece is under the experiment folder or `.dev/tasks/`. `git status --porcelain --untracked-files=no` shows no tracked change outside `.dev/`. The other untracked folders under `.dev/` are review and planning records and are not staged.
