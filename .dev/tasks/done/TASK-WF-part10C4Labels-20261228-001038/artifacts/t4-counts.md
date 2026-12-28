# Counted lines

Against `HEAD`, with `git diff --numstat HEAD` for changed files and `wc -l` for new files. `.dev/tasks/` is not counted.

| File (under `.dev/eval-workspaces/exp-find-then-disprove/`) | Added | Deleted |
|---|---|---|
| `LEFT-OUT-RULES.md` | 17 | 0 |
| `README.md` | 9 | 0 |
| `tests/test_run.py` | 4 | 3 |
| `tests/test_run_step.py` | 1 | 0 |
| `ftd/labels.py` (new) | 259 | 0 |
| `label_study.py` (new) | 15 | 0 |
| `tests/test_labels.py` (new) | 250 | 0 |
| Total | 555 | 3 |

Total counted lines: 558, below the limit of 1,500.

## Scope check

Every changed or new file of this piece is under the experiment folder or `.dev/tasks/`. `tests/test_run.py` changed only so its made-up cases carry the real hashes of their files.

## Sync check

`make sync-dev` was run (it writes ignored local copies). `make verify-sync` still exits 2: the two known local-only files, and a local hook copy `freshness-file-changed.sh` that has no source under `src/`. None is part of this change.
