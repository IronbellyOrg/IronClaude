review: 2 of 4

## Step 1: evidence block

Role check: the candidate is `/home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-183952/TASK-WF-issue1443Stage2T-20261222-183952.md`. The baseline is `.../.dev/tasks/archive/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md`.

I confirmed by Grep that each AFTER line is in the candidate and each BEFORE line is in the baseline. The slug lines sit in the file named for each slug, and the line-34 and line-91 quotes were found in the file named for them. The line-91 BEFORE sentence was confirmed in the baseline by a count of 1 for its trailing part, which is the part both versions share.

Changed hunks (verbatim from the diff):

```
6c6
< slug: TASK-WF-issue1443Stage2T-20261222-174121
---
> slug: TASK-WF-issue1443Stage2T-20261222-183952
34c34
< In `tests/sweep/conftest.py`, let `GitFake.__call__` (line 78) accept `limit=probes.OUTPUT_LIMIT` (import `probes` where the method already does), store it in the call record under the key `limit`, and let a canned response be a callable: when `out` is callable, replace it by `out(stdin)` before the bytes or text conversion. A response that is not callable behaves as before.
---
> In `tests/sweep/conftest.py`, let `GitFake.__call__` (line 78) accept `limit=None` (a default of `probes.OUTPUT_LIMIT` would fail when the file loads, F1), map `None` to `probes.OUTPUT_LIMIT` after the import the method already does, store that value in the call record under the key `limit`, and let a canned response be a callable: when `out` is callable, replace it by `out(stdin)` before the bytes or text conversion. A response that is not callable behaves as before.
91c91
< - The same repository with a `.gitattributes` file in the worktree that selects the driver for one extra tracked path sorted last (`zz-last.dat` with `*.dat filter=lfs`): `sweep_read` returns `unscanned` with `git filter could run a program`, the marker file does not exist, and `assert_plant_works` shows the plant runs on a plain status.
---
> - The same repository with a `.gitattributes` file in the worktree that selects the driver for one extra tracked path sorted last (`zz-last.dat` with `*.dat filter=lfs`): `sweep_read` returns `unscanned` with `git filter could run a program`, the marker file does not exist, and `assert_plant_works` shows the plant runs on a plain status. For that control (F2), write `zz-last.dat` to disk and `git add` it before the filter config and `.gitattributes` exist, then set the config and call the file's existing `make_stat_dirty` on it before `assert_plant_works` and again before `sweep_read`, because Git runs a clean filter only for a tracked file that exists on disk and is stat-dirty (an index-only entry is reported deleted and runs none).
```

## Decision on each prior blocker

**F1: resolved.**
- The old text gave `__call__` the default `limit=probes.OUTPUT_LIMIT`. `probes` is imported inside the method body at `/home/coder/workspaces/worktrees/IronClaude/issue-1443/tests/sweep/conftest.py:79`, so the default would have raised NameError when the file loaded.
- The new text uses `limit=None` and maps it to `probes.OUTPUT_LIMIT` after the in-method import. That loads cleanly.
- The `limit` key still goes into the record, the callable response still receives `stdin`, and a response that is not callable behaves as before.
- The Task 1 criteria that rely on the key (`limit == GIT_LARGE_LIMIT`, default limit on the config call) still hold, because the stored value is always concrete.

**F2: resolved.**
- Git runs a clean filter only for a tracked file that exists on disk and whose stat data differs from the index. That is why `make_stat_dirty` (`tests/sweep/test_git_config_hole.py:73`) is called before the filter checks in the existing route 2 and 3 tests.
- The new text writes and adds `zz-last.dat` before the config exists, so it is a real, tracked file. It then makes the file stat-dirty before `assert_plant_works` and again before `sweep_read`.
- The second call is needed because the plain status in `assert_plant_works` (`PLAIN_STATUS`, line 24, run by `plain_status`, line 83) refreshes the index.
- `zz-last.dat` sorts after the `d<number>/...` paths, so it lands in the last attribute batch, and the new text covers the "last batch" case.
- The `git add` of `zz-last.dat` is on disk before the config exists, so no filter runs at add time. The rest of the Task 4 text already left `.gitattributes` and the config unset until the control step.

## New findings

None blocking. One note, origin=unchanged:

- Task 4's acceptance line says that before Task 2 the first test gives `worktree not readable` because "the reply of `check-attr` is over 8 MiB". On the old code the `ls-files -z` call (about 9.7 MB) already trips the 8 MiB bound first. The outcome (`worktree not readable`) is the same, only the named cause differs. It is a wrong cause on a true statement, so a note.

The slug change at line 6 is a plain rename and has no effect.

## Coverage and verdict

Verdict: PASS.

Covered:
- All three changed hunks.
- The code behind F1 (`/home/coder/workspaces/worktrees/IronClaude/issue-1443/tests/sweep/conftest.py:52-118`).
- The code behind F2 (`/home/coder/workspaces/worktrees/IronClaude/issue-1443/tests/sweep/test_git_config_hole.py:49-100` and `:168-219`).
- Task 1 through Task 5 of the candidate, to check that no unchanged text depends on the old, broken wording.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Follow-up candidates

- Note (origin=unchanged): the Task 4 acceptance line names `check-attr` as the over-8-MiB reply on the pre-Task-2 code, but `ls-files` fails first. Fixing it only changes wording.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
```
