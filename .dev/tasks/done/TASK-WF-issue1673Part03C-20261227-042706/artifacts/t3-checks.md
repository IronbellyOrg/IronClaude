# Task 3: checks of the fingerprint and the change list

## `sha256sum -c` on `./artifacts/plan.sha256` (run from the repository root)

```
.dev/eval-workspaces/exp-claim-preflight/plan.md: OK
```

## The same check on a copy of `plan.md` with one character changed

The copy lies under `/tmp/ic1673/p9/` at the same relative path; `cmp -l` showed 1 differing byte.

```
.dev/eval-workspaces/exp-claim-preflight/plan.md: FAILED
sha256sum: WARNING: 1 computed checksum did NOT match
```

## Change list against the files

- The three "after" values equal `sha256sum` of the files on disk; the three "before" values equal `git show HEAD:<path> | sha256sum`.

## Changed tracked files outside `.dev/tasks/`

`git status --porcelain --untracked-files=no` lists `collect.py`, `plan.md` and `test_collect.py` of the experiment folder and nothing else.
