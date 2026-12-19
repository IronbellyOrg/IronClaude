review: 2 of 3

(Re-review of the repaired plan .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-090714/TASK-WF-remediationSourc-20261203-090714.md against the archived baseline .dev/tasks/archive/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md. Returned by reflect-reviewer (sonnet), persisted by the orchestrator. Candidate sha256 0421ac20caf7d8c44fd78e877ee88e67f1f9c0ebaeee50327a22798995af941d; baseline sha256 879c742c57be8a77cc0f46d77e6f440dd4658f2577a5b3ff0d1482663b588fb0; prior report sha256 6a10b6bcbb93bd36906b09c1410fb1b8312e3e900f72d40d876f2119b2ca9a13. The diff -w output the reviewer was given is /tmp/ic1120/re-review.diff, six hunks.)

## Step 1: Evidence block

BEFORE (baseline): Task 1 line 30 ended at "Every existing caller (without drop) must behave exactly as before."; Task 2 line 48 ended "This shows the identity check uses the author time as well as the subject."; Task 2 line 50 read "the lost-file setup with commits=100 so that the commit chain read by the fix runs past the root commit; expect match=unchecked. This one passes on today's script as well ..."; Task 2 line 53 read "The first, second and fourth tests fail with match=same, the third fails with match=differs, and the fifth passes."; Task 5 line 86 read "... It returns 2 when a call fails and 1 when a pair is empty or unequal. Replace the retry so that ..."; the slug line was `slug: TASK-WF-remediationSourc-20261203-082653`.

AFTER (candidate): Task 1 line 30 adds the FAKE_GIT_FAIL_REV guard of the GIT_WRAPPER (B1) and `message=` and `author_date=` for the squash helper (B2); Task 2 line 48 adds the subjects `pr <number> commit 0` and `pr <number> commit 1`, the per-call author time and the statement that a subject-only identity check would print match=same (B2); Task 2 line 50 is rebuilt on the three-commit rebase setup with `env=scratch.env(FAKE_GIT_FAIL_REV=f"{head}~1")` and expects match=unchecked (B1); Task 2 line 53 says the first, second, fourth and fifth tests fail with match=same and the third with match=differs (B1); Task 5 line 86 adds "Walk i from 0 upward; a failed call returns 2 at once; an empty or unequal pair returns 1 at once; never read further pairs to let a later failure override an unequal pair (B1)."; the slug line is `slug: TASK-WF-remediationSourc-20261203-090714`. The AFTER quotes occur in the candidate (Grep -F); the new `commit 0` and `commit 1` subjects are absent from the baseline, so the roles are not swapped.

## Hand traces against the real code (not run)

- Guard scope (GIT_WRAPPER, test lines 383-395): fires only when FAKE_GIT_FAIL_REV is non-empty, `$1` is diff-tree and an argument equals it; `Scratch.env()` (503-537) never sets it, so tests 1 to 4 and the existing rebase test are untouched; `Scratch.git()` calls real git directly, so setup is unaffected; Task 4's 8-call count (1 first try, 6 identity reads, 1 net diff) is unchanged.
- Test 5: the first try `same_sets 1` calls `diff-tree merge~0^1 merge~0`, never equal to `head~1`, so the guard does not fire; it differs because the base moved on; after Task 5 `rebase_pairs 3` finds pair 0 equal (cherry-pick keeps author time and subject), and at i=1 the call with argument `<head>~1` hits the guard and exits 1, so rebase_pairs returns 2 and the result is match=unchecked; `head` is a 40-character sha from pr_branch so the argument matches; on today's script the retry runs `same_sets 3`, never passes `head~1` to diff-tree, so the result is match=same and the test is red as claimed; `_check_git_calls` holds for the failing call, which is logged before it exits.
- Test 4: the PR has commit 0 (old.txt) and commit 1 (keep.txt); the base commit on main changes old.txt with the subject `pr N commit 0`; the squash is made with `drop=("old.txt",)`, subject `pr N commit 1` and a pinned author time; the squash conflicts on old.txt and the restore from HEAD resolves it; pair 0 (squash against head) is equal if only the subject is compared; pair 1 compares merge~1 (the base commit) with head~1 (PR commit 0), both `pr N commit 0`, so a subject-only check passes both pairs and `same_sets 2` gives held = {old, keep} equal to merged, so match=same; with the author time compared pair 0 is unequal and the result is match=differs; today's script prints same, so the test is red as claimed.

## Findings

| id | severity | blocking | note |
|---|---|---|---|
| F1 | Medium | no | Task 2 test 4 requires the PR commits' author times to be pinned per commit, "never through a lasting extra_env", but Task 1 adds no per-commit time option to `pr_branch` or `commit_files`; only `squash` gets `author_date=`. The pinning is not strictly needed because a fixed past `author_date` on the squash already differs from the real clock time of the PR commit. An implementer may be unsure how to pin PR commit times. |

## Coverage

Whole diff (6 hunks) and these files read: branch-landed.sh lines 100-207; GIT_WRAPPER, Scratch.env, run, git, squash, merge_commit, rebase_merge, pr_branch and commit_files; _check_git_calls and the rebase test at 862-878; Tasks 1 to 5 of the candidate. The prior report and the merged card were not re-read (their finding text was summarised in the request); each finding was decided against the AFTER text only. Nothing was run.

## Verdict

PASS

## Findings block

```findings-v1
{"id":"F1","severity":"Medium","blocking":false,"category":"plan-gap","anchor":"the pull request commits' times are pinned per commit too, never through a lasting extra_env","refs":["tests/skills/test_closeout_protocol.py:612-624","tests/skills/test_closeout_protocol.py:592-607"],"claim":"Task 1 adds no per-commit author time option to pr_branch or commit_files, so the instruction to pin PR commit times per commit has no stated mechanism. The pin is not needed for the test to distinguish a subject-only check, because the squash's pinned author_date already differs from the real commit time."}
{"prior":"B1","status":"resolved"}
{"prior":"B2","status":"resolved"}
```
