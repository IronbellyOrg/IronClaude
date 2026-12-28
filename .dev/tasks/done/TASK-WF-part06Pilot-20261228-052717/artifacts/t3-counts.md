# Counted lines

`git diff --cached --numstat` over `.dev/eval-workspaces`; `.dev/tasks/` is not counted.

Added 932, deleted 4, total 936, below the limit of 1,500. Of these, the case files, draw and packet are data.

## Scope check

Every changed or new file of this part is under the experiment folder or `.dev/tasks/`.

## Sync check

`make verify-sync` exits 2 on the same three local-only items as before: `finding-profile.md`, `entry.md` and a local hook copy `freshness-file-changed.sh` with no source under `src/`. None is part of this change.
