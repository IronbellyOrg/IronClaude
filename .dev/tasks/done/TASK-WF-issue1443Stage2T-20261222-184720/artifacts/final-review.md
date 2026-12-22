review: final, outside the 4-review cap

## Evidence

BEFORE (baseline, `/home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/archive/TASK-WF-issue1443Stage2T-20261222-183952/TASK-WF-issue1443Stage2T-20261222-183952.md`)
```
6c6
< slug: TASK-WF-issue1443Stage2T-20261222-183952
23c23
< - The chosen reading method is a larger separate bound plus attribute reads in batches, not a streaming reader. The cheaper alternative of one Popen with a chunked read and a kill at the limit is left for the day a call is seen to exceed the new bound; `_git` records that trigger in its shortcut comment.
109c109
< - All three cases pass with `uv run pytest tests/coord_watch/test_observation.py -q`. The first case builds its `check-attr` reply from the stand-in per call, so it can only pass when the production code sends the paths in batches and each reply stays small.
```
AFTER (candidate, `/home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-184720/TASK-WF-issue1443Stage2T-20261222-184720.md`)
```
> slug: TASK-WF-issue1443Stage2T-20261222-184720
> - The chosen reading method is a larger separate bound plus attribute reads in batches, not a streaming reader. The cheaper alternative of one Popen with a chunked read and a kill at the limit is left for the day a call is seen to exceed the new bound; `_git` records that trigger in its shortcut comment. `subprocess.run` still buffers all child output and the bound is checked only after the child exits, so the 64 MiB bound caps the replies accepted, not the bytes held while reading (R2:F4).
> - All three cases pass with `uv run pytest tests/coord_watch/test_observation.py -q`. The first case shows that the large worktree reads and seeds; it does not pin batching, because its stand-in has no size bound (Tasks 3 and 4 pin batching) (R2:F3).
```
Self-check done with Grep: the baseline lines 23 and 109 and the candidate lines 23 and 109 were each found as quoted. The slug lines are visible in the candidate header.

## Findings

No blocking findings. No new Medium findings. Two notes, both about form only.

1. origin=changed, Note: the `(R2:F4)` and `(R2:F3)` tags are review-pass bookkeeping that now sits in the plan text. They are true labels on true statements and change no value an implementer or a test uses.
2. origin=changed, Note: the Task 5 acceptance line says "Tasks 3 and 4 pin batching". That holds, and I checked it against the plan text. Task 3 asserts the stdin size and path limits on every `check-attr` call. Task 4 uses real Git, where an unbatched `check-attr` reply for 90,000 paths of 100 bytes would be about 10 MB. That is over the default 8 MiB bound, and Task 4's acceptance line says the old code gives `worktree not readable`. No change is needed.

## What I covered

- Both changed hunks, against the baseline and the dependencies they touch.
- **Line 23:** it agrees with Task 1. Task 1 says the shortcut comment must state that output is buffered and checked after the child exits, and that the upgrade is due when a call exceeds `GIT_LARGE_LIMIT`. It also agrees with `/home/coder/workspaces/worktrees/IronClaude/issue-1443/src/superclaude/cli/sweep/probes.py` lines 366 to 385 and 438 to 448. There `subprocess.run` buffers the output and the `len(stdout)+len(stderr)` check runs after it returns. The new sentence is true of the code the plan edits and contradicts nothing in it.
- **Line 109:** the narrowed claim matches the Task 5 body. The stand-in answers each `check-attr` call from its own stdin with no size bound, so the first case cannot prove batching. The new text no longer promises a check the case cannot pass, and it points to Tasks 3 and 4, which do pin it. The Task 2 acceptance line ("new tests in Task 3 and Task 4 prove this") is consistent with it.
- The slug change is the only other difference. I did not check whether the plan folder name matches the slug.
- All inputs were readable. I read the candidate in full and the spec by search only. I did not read the baseline in full, or the context-only prior-findings file, and graded no remaining or rejected Medium ids.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Follow-up candidates

None.

## Findings block

```findings-v1
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "so the 64 MiB bound caps the replies accepted, not the bytes held while reading (R2:F4)", "refs": [], "claim": "The review-pass tag (R2:F4) is bookkeeping left in the plan text; it is a wording note and changes no value an implementer or test uses."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "it does not pin batching, because its stand-in has no size bound (Tasks 3 and 4 pin batching) (R2:F3)", "refs": [], "claim": "The review-pass tag (R2:F3) is bookkeeping left in the plan text; the sentence itself is accurate and the acceptance check can pass."}
```
