# Counted lines

Measured in the worktree against `HEAD` (ed509b8af plus nothing committed), with `git diff --numstat HEAD`
for changed files and `wc -l` for new files. `.dev/tasks/` is not counted.

| File (under `.dev/eval-workspaces/exp-find-then-disprove/`) | Added | Deleted |
|---|---|---|
| `LEFT-OUT-RULES.md` | 26 | 0 |
| `README.md` | 10 | 2 |
| `ftd/calls.py` | 21 | 4 |
| `tests/test_rows.py` | 6 | 0 |
| `tests/test_run_call.py` | 50 | 9 |
| `tests/test_run_step.py` | 4 | 0 |
| `ftd/run.py` (new) | 226 | 0 |
| `run_study.py` (new) | 14 | 0 |
| `tests/test_run.py` (new) | 457 | 0 |
| Total | 814 | 15 |

Total counted lines: 829, below the limit of 1,500.

## Scope check

Every changed or new file of this piece is under the experiment folder or `.dev/tasks/`. Nothing under
`src/` or `.claude/` changed. The other untracked folders under `.dev/` in this worktree are review and
planning records of earlier steps and are not staged.

## The failed sync check

`make verify-sync` fails (`t4-verify-sync.md`): the local `.claude/` copies differ from `src/superclaude/`.
This piece changes no file under `src/` or `.claude/`. The saved run of the second change,
`.dev/tasks/done/TASK-WF-part10C2Request-20261227-181649/artifacts/t4-verify-sync.md`, failed too.
