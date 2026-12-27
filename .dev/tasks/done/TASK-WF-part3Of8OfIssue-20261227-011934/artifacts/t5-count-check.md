# Task 5: the count check on a made-up claim list, complete and with one claim removed

Run at 2026-12-27T02:10Z. No GitHub read: the made-up replies come from the stand-ins of `test_collect.py`.

## How the made-up folder was built

- Folder: `/tmp/ic1673-t5.oAFwoTuD/made-up` (made with `mktemp -d` under `/tmp`, outside the repository). After the build it holds `cases.jsonl`, `prs.jsonl`, `raw.sha256`, `reader-cases.sha256` and `raw/`.
- Builder: the throwaway test file `/tmp/ic1673/p6/t5/test_t5_made_up.py` (not in the repository). It imports `test_collect.py`, takes its made-up world `three_world()` (three claims), puts its stand-ins in place with `stand_ins`, and runs `round1` of the collector on the folder. It then takes the stand-ins away and runs the real command line below twice, as a separate program each time. Its own record is `/tmp/ic1673/p6/t5/record.json`.
- Command that ran the builder, in `/home/coder/workspaces/worktrees/IronClaude/issue-1673`: `PYTHONDONTWRITEBYTECODE=1 T5_OUT=/tmp/ic1673-t5.oAFwoTuD/made-up T5_RECORD=/tmp/ic1673/p6/t5/record.json uv run pytest /tmp/ic1673/p6/t5/test_t5_made_up.py -q -p no:cacheprovider --rootdir /tmp/ic1673/p6/t5`, result `1 passed in 0.81s`. The builder reads the two variables `T5_OUT` (the made-up folder, which must not exist yet) and `T5_RECORD` (where it writes its record) and stops without them. In this run the folder `/tmp/ic1673-t5.oAFwoTuD` was made first with `mktemp -d /tmp/ic1673-t5.XXXXXXXX`. To repeat the build, give `T5_OUT` a new folder; a second run on the same folder, which now holds the shortened claim list, was not tried.

## The command line

Run in `/home/coder/workspaces/worktrees/IronClaude/issue-1673`, the same line both times:

```
uv run python /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/collect.py check-counts --raw /tmp/ic1673-t5.oAFwoTuD/made-up/raw --out /tmp/ic1673-t5.oAFwoTuD/made-up
```

## Run 1: the complete made-up list (3 claims in `raw/collection.json`)

Exit code: 0. Printed, the six counts:

```
claim comments: 3
first claims: 3
unreadable: 0
too young: 0
presumed good: 2
to be read: 1
```

Nothing on the error stream.

## Run 2: one claim removed from the claim list of `raw/collection.json`

Removed: the first claim of the list, `{"issue": 12, "comment_id": 1, "created": "2026-12-01T10:00:00Z"}`; the file then holds 2 claims. Nothing else in the folder was changed.

Exit code: 1. Printed on the error stream:

```
error: the recounted first claims are not the claims of the collection file
```

The six counts were printed before the error and are the same as in run 1, because they are recounted from the saved comment list and `cases.jsonl`, not from the collection file.

## Nothing written in the repository

- `.dev/eval-workspaces/exp-claim-preflight/raw/` does not exist after the task (`ls`: "No such file or directory").
- `git status` after the task shows changed tracked files only under `.dev/tasks/` (the records of Task 4 and this ledger).

## The two program files are unchanged

`sha256sum` after the task, equal to the two "after" values in `./artifacts/change-list.md`:

```
f363a9693dc03870aa3b826a5ab517ac437051b4dd87e012b65d6e234fecedfb  .dev/eval-workspaces/exp-claim-preflight/collect.py
18cbb269e9ce5ddf97e4d107d49ffa3a2bcc736958d5e0ad9860567cf4e608b7  .dev/eval-workspaces/exp-claim-preflight/test_collect.py
```
