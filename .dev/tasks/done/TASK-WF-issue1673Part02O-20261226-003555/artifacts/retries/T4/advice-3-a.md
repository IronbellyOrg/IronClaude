model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Not missed: judged met at review-2.md:3. The code is attempt-2.diff:34-53 and the tests are attempt-2.diff:140-164. | None. Restore unchanged. |
| T4.AC2 | Not missed: judged met at review-2.md:4. The code is attempt-2.diff:56-69 and the test is attempt-2.diff:177-195. | None. Restore unchanged. |
| T4.AC3 | Not missed: judged met at review-2.md:5. The code is attempt-2.diff:72-74 and the test is attempt-2.diff:198-204. | None. Restore unchanged. |
| T4.AC4 | Not missed: judged met at review-2.md:6. The code is attempt-2.diff:18-23 and attempt-2.diff:77-83, and the test is attempt-2.diff:216-228. | None. Restore unchanged. |
| T4.AC5 | Marked unmet at review-2.md:7 only because of the finding at review-2.md:10. The code now treats a list left empty by the merge-commit skip as lost (attempt-2.diff:115-121). The wording at .dev/eval-workspaces/exp-claim-preflight/plan.md:317 can be read the other way, and that fault was never recorded: the attempt changed only two files (attempt-2.diff:1 and attempt-2.diff:123). | Keep the code and tests. Create `artifacts/plan-faults.md` in the task package with the entry in step 5, and report the fault. |
| T4.AC6 | Not missed: judged met at review-2.md:8. The code is attempt-2.diff:86-95 and the test is attempt-2.diff:307-322. | None. Restore unchanged. |
| T4.AC7 | Not missed: judged met at review-2.md:9. The passing run is extras-2.log:4. The saved failing run holds 10 failing tests, because the merge-commit test (attempt-2.diff:279-286) was added after it. | Save the failing run again with all 11 tests of this task in place before the code is restored, then save the passing run again. |

differs-by: This attempt writes the frozen plan's wording fault into the package file `artifacts/plan-faults.md` and reports it. Both earlier attempts changed only the collector and its tests and left that record to a later task.

steps:
1. Work from `/home/coder/workspaces/worktrees/IronClaude/issue-1673`. Below, PKG is `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555` and DIFF is `PKG/artifacts/retries/T4/attempt-2.diff`; write both out as full paths in commands. Write only these files: `collect.py` and `test_collect.py` in `.dev/eval-workspaces/exp-claim-preflight/`, and `t4-red.log`, `t4-green.log` and `plan-faults.md` in `PKG/artifacts/`. Never edit the frozen plan, `.dev/eval-workspaces/exp-claim-preflight/plan.md`. Do not commit, call GitHub or call a model.
2. Tests first. Restore the test part of the diff, attempt-2.diff:123-322, unchanged. Run `git apply --check --include='*/test_collect.py' DIFF`, then the same command without `--check`. If the check fails, append the added lines of attempt-2.diff:131-322 (without the leading plus sign) to the end of `test_collect.py`. Do not touch `collect.py` yet.
3. Save the failing run by overwriting the old log: `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q > PKG/artifacts/t4-red.log 2>&1; echo "rc=$?" >> PKG/artifacts/t4-red.log`. Expect 11 failed, 204 passed and rc=1. Every failing test name must start with `test_t4_`, and `test_t4_only_a_merge_commit_before_t_is_lost_for_that_case` must be among them. If anything else fails, stop and report it.
4. Restore the collector part of the diff, attempt-2.diff:1-122, unchanged. Run `git apply --check --include='*/collect.py' DIFF`, then the same command without `--check`. If the check fails, add these by hand:
   - the two event kinds (attempt-2.diff:9-10)
   - the cross-reference branch of the event parser (attempt-2.diff:18-23)
   - the block of functions at the end of the file (attempt-2.diff:31-122)

   Keep every function name and signature as it is there. Change no logic.
5. Create `PKG/artifacts/plan-faults.md`. If it already exists, keep its content and append only the `##` section. Use exactly this text:

   ```markdown
   # Faults and gaps found in the frozen plan

   The frozen plan is `.dev/eval-workspaces/exp-claim-preflight/plan.md`. It is not edited. Each fault or gap found while the collector is built is recorded here and reported to the coordinator. Later tasks add their own entries below.

   ## Task 4: when a pull request's file list counts as lost for one case

   - Found: 2026-12-26, in the review of Task 4.
   - What the plan says: part 8.2, row `files_state` (`.dev/eval-workspaces/exp-claim-preflight/plan.md:317`), says that a list whose state is `ok` also counts as lost for one case when "no commit in `commits` is dated at or before that case's T (2.5)". T is the claim moment of the case.
   - The fault: `commits` holds every commit that was read, with its parents, so it also holds merge commits (commits with more than one parent). Part 2.5 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:109`) says that merge commits are skipped. The two parts disagree when the only commits dated at or before T are merge commits. Read literally, part 8.2 calls that list not lost, although no commit is left whose files may be used. The result would be an empty file list with the state `ok`, which looks like "no shared file".
   - What the code does: `files_for_case` in `collect.py` follows part 2.5 and the text of Task 4. It first leaves out merge commits and commits written after T. When nothing is left, the list is lost for that case. The test `test_t4_only_a_merge_commit_before_t_is_lost_for_that_case` holds this.
   - What it changes: when the issue names a path to compare and no stronger answer applies, such a case gets "needs a look" because its file list is lost, instead of being treated as having no shared file. The hold may then be exempt under pass line 5 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:238`), which uses the same wording about commits dated at or before T.
   - What is left to do: the decision function and the scorer, built in later parts, must use the same reading. The saved `files_state` stays `ok` for such a pull request, because it describes the whole read and not one case. The frozen plan is unchanged; any change to its wording follows the rule for plan changes in its section 5.
   ```

6. Save the passing run by overwriting the old log: `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q > PKG/artifacts/t4-green.log 2>&1; echo "rc=$?" >> PKG/artifacts/t4-green.log`. Expect 215 passed and rc=0.
7. Run `uv run ruff check .dev/eval-workspaces/exp-claim-preflight/collect.py .dev/eval-workspaces/exp-claim-preflight/test_collect.py` and expect exit 0. Run `git diff HEAD -- .dev/eval-workspaces/exp-claim-preflight/plan.md` and expect no output. Read `PKG/artifacts/plan-faults.md` back and check that its three quoted plan places (lines 317, 109 and 238) say what the entry claims.
8. Report the fault in the final reply to the parent, so that it can reach the coordinator: "Frozen plan fault recorded in PKG/artifacts/plan-faults.md: part 8.2 does not say that merge commits are left out before a file list is judged lost, while part 2.5 skips them. The code follows part 2.5. The plan was not edited." Give the path in full. Also state the result lines of both logs.
