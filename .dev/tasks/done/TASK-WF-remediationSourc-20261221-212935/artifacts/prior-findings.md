review: 2 of 4

## Step 1: evidence block

The `diff -w` output is at /tmp/sc-reflect-w0/diff-w-1.txt (kept as the package's artifacts/plan.diff). It has five hunks. The first is only the slug line and I did not review it.

BEFORE (baseline):

```
< slug: TASK-WF-remediationSourc-20261221-203714
< - test_register_dropped_refuses_a_saved_a_tracked_or_a_foreign_path, test_dropped_paths_never_reach_git_restore and test_all_dropped_worktree_is_cleared_and_removed (every candidate dropped or skipped, nothing kept, the worktree is cleared and removed) pass; a retire test with skip through Setup.remove(skip=...) shows the worktree removed, the xargs stdin paths equal digests plus dropped, and an edit to a dropped file during on_close does not keep the worktree while an edit to a saved file does.
< Edit scripts/worktree_cleanup.py. In parse_args (line 4579) add --skip PATH with action append ... prune never passes skip. A skip given to retire for a worktree with no .dev files is accepted and unused. The help text says --skip is for a person only.
```

(Task 13's instruction line is cut to "..." here. The full line is in the diff file.)

AFTER (candidate):

```
> slug: TASK-WF-remediationSourc-20261221-212505
> - test_register_dropped_refuses_a_saved_a_tracked_or_a_foreign_path, test_dropped_paths_never_reach_git_restore and test_all_dropped_worktree_is_cleared_and_removed (every candidate dropped or skipped, nothing kept, the worktree is cleared and removed) pass; a retire test with SAVE_MAX_FILES lowered by monkeypatch (--skip comes in Task 13) shows the worktree removed, the xargs stdin paths equal digests plus dropped, and an edit to a dropped file during on_close does not keep the worktree while an edit to a saved file does.
> ... prune never passes skip. A skip that matches no enumerated candidate refuses with nothing written, on archive and on retire, even when no save runs: archive_worktree matches skips before its nothing to save return (the Task 10 order), and remove_worktree with no reason and no .dev files refuses any skip with the same saved copy failed text before the first close or clear. A dry run (no --apply) does not reach either path, so it checks only the value shape and a no-match skip refuses on --apply. The help text says --skip is for a person only.
> - A skip that matches no candidate refuses with nothing written in four cases: retire without --as for a worktree with no .dev files, retire --as with no .dev files, archive with no candidates, and retire with only filtered .dev files (gate logs); the same skip in a dry run exits 0.
> - Against a baseline taken before Task 1 (make lint, make test and uv run mypy on scripts/worktree_cleanup.py, tests/hooks/test_launch_job_identity.py and the new test files): make lint and make test show no failure the baseline did not, and mypy shows no new error on those files.
```

Self-check: Grep found the two BEFORE quotes in BASELINE (2 matches). It found the four AFTER quotes in CANDIDATE (4 matches). The roles are not swapped.

## Prior blocking findings

**F1: resolved (AFTER text only).**
- Task 11's acceptance (candidate line 141) no longer needs `skip`. It lowers `SAVE_MAX_FILES` by monkeypatch, and Task 9 defines that constant.
- The retire path saves when the worktree has .dev files, even without `--as`. That is `reason is not None or _has_dev_files(...)` at scripts/worktree_cleanup.py:4201. So the check can run at Task 11's position.
- The text says outright that `--skip` comes in Task 13.

**F2: resolved.**
- Task 13 (candidate line 160) now says a skip that matches nothing refuses with nothing written, on archive and on retire, even when no save runs. This matches spec line 31 and Task 10 (line 126).
- Archive: `archive_worktree` matches skips before its "nothing to save" return. The current return at scripts/worktree_cleanup.py:3830-3831 sits before any skip matching, so Task 13 must move it. Task 13 says to.
- Retire with no reason and no .dev files: `remove_worktree` refuses before the first close or clear. The save is skipped on that path (scripts/worktree_cleanup.py:4201), so this explicit check is needed. The text provides it.
- Dry run: the text says it does not reach either path. scripts/worktree_cleanup.py:5211-5222 and 5246-5248 confirm that. So the decision is stated and consistent with the code.
- Line 167 adds acceptance rows for all four cases from the prior fix list.

**F3: resolved.**
- Candidate line 203 puts the baseline-relative lint, test and type-check bullet on Task 16, the last task. No verification-only task is added.
- It uses the baseline-relative wording the prior report recommended.

## Findings (origin and grade)

No blocking finding is open.

- **Note, origin=changed (candidate line 203):** the bullet says "a baseline taken before Task 1", but no task, Task 1 included, says to record one. An executor reaching Task 16 has no stored baseline. It would have to check out the base commit separately. This is a missing step but not an unpassable check, because the baseline can still be taken from the base commit. I grade it Medium. A one-line "record the baseline in Task 1's start state" fixes it.
- **Note, origin=unchanged (candidate line 141):** the test `test_all_dropped_worktree_is_cleared_and_removed` says "every candidate dropped or skipped", but at Task 11 only the limit can drop. `--skip` arrives in Task 13, so the test must use the limit alone. A MANIFEST-only folder for an all-dropped worktree is added only in Task 12, so I could not confirm this test passes at Task 11 against the current empty-kept-set path in `archive_worktree`. This is not tied to a changed line, and I did not verify it.
- No regressions from the changed lines. Task 13's new text and Task 10's skip matching agree. The "Task 10 order" note leaves it to the implementer to move the existing "nothing to save" return, which Task 10 does not say outright. Task 13 itself states the required behavior.

## Follow-up candidates

- Medium: tell Task 1 or Task 16 where the pre-change lint, test and mypy baseline is recorded (candidate line 203).
- Minor: have Task 10 state that the "nothing to save" return moves after skip matching, so Task 13's "the Task 10 order" has a text anchor.
- Minor: reword line 141's "or skipped", or check that the all-dropped case works before Task 12.

## Covered

I covered the four changed hunks (slug unreviewed), prior blockers F1 to F3, the code at scripts/worktree_cleanup.py:3790-3831, 4149-4224 and 5195-5255, and spec lines 25-50. I did not re-review unchanged tasks beyond the dependencies noted above.

verdict: PASS
scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "Against a baseline taken before Task 1 (make lint, make test and uv run mypy", "refs": ["origin=changed"], "claim": "No task records the pre-change baseline that Task 16's lint, test and type-check bullet compares against, so the executor must reconstruct it from the base commit."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "test_all_dropped_worktree_is_cleared_and_removed (every candidate dropped or skipped, nothing kept", "refs": ["origin=unchanged"], "claim": "At Task 11 the skip option and the MANIFEST-only folder (Task 12) do not exist yet, so this test can only use the limit, and I did not confirm it passes before Task 12."}
```
