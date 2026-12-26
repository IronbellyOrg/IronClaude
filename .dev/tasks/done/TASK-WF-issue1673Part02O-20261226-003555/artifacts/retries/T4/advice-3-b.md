model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Not missed: the last review marks it met (review-2.md:3). | None. Restore attempt-2.diff:33-53 and attempt-2.diff:137-164 unchanged. |
| T4.AC2 | Not missed: marked met (review-2.md:4). | None. Restore attempt-2.diff:56-69 and attempt-2.diff:167-195 unchanged. |
| T4.AC3 | Not missed: marked met (review-2.md:5). | None. Restore attempt-2.diff:72-74 and attempt-2.diff:198-204 unchanged. |
| T4.AC4 | Not missed: marked met (review-2.md:6). | None. Restore attempt-2.diff:9-10, attempt-2.diff:18-23, attempt-2.diff:77-83 and attempt-2.diff:207-228 unchanged. |
| T4.AC5 | The code is already right: it skips merge commits before it tests for an empty list (attempt-2.diff:115-121), and a test proves it (attempt-2.diff:279-286). What failed is the record. Part 8.2 of the frozen plan, read literally, gives another answer (.dev/eval-workspaces/exp-claim-preflight/plan.md:317) than its merge-commit rule (.dev/eval-workspaces/exp-claim-preflight/plan.md:109). A fault found in the plan must be written into `plan-faults.md`, and that file was never created (review-2.md:10). | Restore attempt-2.diff:98-122 and attempt-2.diff:231-300 unchanged. Create `artifacts/plan-faults.md` with the entry in step 5, and report it (step 7). |
| T4.AC6 | Not missed: marked met (review-2.md:8). | None. Restore attempt-2.diff:86-95 and attempt-2.diff:303-322 unchanged. |
| T4.AC7 | Not missed: marked met (review-2.md:9), and the last full run passed (extras-2.log:4). | Record both logs again, so the failing run also covers the merge-commit test added in attempt 2 (attempt-2.diff:279-286). |

differs-by: Task 4 itself creates `artifacts/plan-faults.md` and records the conflict between parts 8.2 and 2.5 of the frozen plan there. Both earlier attempts changed only the two Python files and left that file to a later task.

steps:
1. **Fix the names used below.**
   - ROOT is `/home/coder/workspaces/worktrees/IronClaude/issue-1673`.
   - PKG is `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555`.
   - The saved change is `PKG/artifacts/retries/T4/attempt-2.diff`.
   - Run every command from ROOT. Both Python files must be at the task's start state before step 2.

2. **Restore the tests only.** Append attempt-2.diff:131-322 to the end of `ROOT/.dev/eval-workspaces/exp-claim-preflight/test_collect.py`, unchanged and without the leading `+`. This command does the same: `git apply --include='.dev/eval-workspaces/exp-claim-preflight/test_collect.py' <full path of attempt-2.diff>`. Do not touch `collect.py` yet.

3. **Save the failing run.** Run `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q` and save its output, with the exit code as a last line `rc=<code>`, over `PKG/artifacts/t4-red.log`. Expect 11 failed and 204 passed. All 11 failures must be `test_t4_` tests that stop because a function does not exist. `test_t4_only_a_merge_commit_before_t_is_lost_for_that_case` must be among them.

4. **Restore the code.** In `ROOT/.dev/eval-workspaces/exp-claim-preflight/collect.py`, restore these added lines unchanged and without the leading `+`. Change no function name, signature or behaviour.
   - attempt-2.diff:9-10, as the last two entries of `_USED_KINDS`.
   - attempt-2.diff:18-23, in `_event`, directly before `return event`.
   - attempt-2.diff:31-122, at the end of the file.
   - This command does the same: `git apply --include='.dev/eval-workspaces/exp-claim-preflight/collect.py' <full path of attempt-2.diff>`.

5. **Create `PKG/artifacts/plan-faults.md`** with exactly this text. If the file already exists, keep its content and add only the part from the `##` heading on, once.

```markdown
# Faults found in the frozen plan

The frozen plan is `.dev/eval-workspaces/exp-claim-preflight/plan.md`. It is never edited. Each entry below says what the plan says, why that is a fault, and what the collector does. New entries are added at the end, each under its own heading.

## Part 8.2 and part 2.5 disagree when only a merge commit is dated at or before the claim moment

- Found: 2026-12-26, in Task 4 (pull request records). T is the claim moment of a case. A merge commit is a commit with more than one parent.
- What part 8.2 says (`.dev/eval-workspaces/exp-claim-preflight/plan.md:317`): for one case a file list also counts as lost when the state is `ok` and "no commit in `commits` is dated at or before that case's T (2.5)". The field `commits` keeps every commit that was read, merge commits included.
- What part 2.5 says (`.dev/eval-workspaces/exp-claim-preflight/plan.md:109`): "Commits with more than one parent (merge commits) are skipped."
- The fault: when the only commits dated at or before T are merge commits, the two parts give different answers. Part 8.2 read literally says the list is not lost, and skipping the merge commits then leaves an empty list with the state `ok`. Part 2.5 applied first leaves no commit to use, so the list is lost.
- What the collector does: it follows part 2.5 and the text of Task 4. The function `files_for_case` in `collect.py` counts a commit only when it has at most one parent and its author date is at or before T. When none is left, it returns no paths and the state `lost` for that case. The saved field `files_state` stays `ok`, because it describes the whole read and not one case.
- What this changes in the experiment: for such a pull request, open at T, a lost list gives "needs a look" when the issue names a path to compare and nothing stronger applies (`.dev/eval-workspaces/exp-claim-preflight/plan.md:104`). The literal reading of part 8.2 would give no such hold. Such a hold can be exempt under pass line 5 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:238`).
- For later code: `preflight.py`, which will read `commits` and `files_state` from `prs.jsonl`, reaches the same answer only if it also skips merge commits before it tests for a lost list.
- Status: reported, not repaired. The frozen plan is unchanged.
```

6. **Save the passing run and check.**
   - Run the pytest command of step 3 again and save its output the same way over `PKG/artifacts/t4-green.log`. Expect 215 passed and `rc=0`.
   - Run `uv run ruff check .dev/eval-workspaces/exp-claim-preflight/collect.py .dev/eval-workspaces/exp-claim-preflight/test_collect.py`. It must exit 0.
   - Run `git diff --stat bd1d11e29e92308515ceeb21314b601354d91963 -- .dev/eval-workspaces/exp-claim-preflight/plan.md`. It must print nothing.
   - Run `grep -c '^## Part 8.2 and part 2.5 disagree' PKG/artifacts/plan-faults.md` with PKG written out. It must print 1.

7. **Report the fault.** The constraint asks for the fault to be written down and also reported. Put this sentence in the final message and in the approach note: "Fault found in the frozen plan: part 8.2 and part 2.5 disagree when only a merge commit is dated at or before the claim moment. The collector follows part 2.5, plan.md is unchanged, and the entry is in `PKG/artifacts/plan-faults.md`." Write out the full path of PKG. List `plan-faults.md` as a third changed file, so that the parent gives it to the reviewer. A diff of the two Python files alone would not show it.

8. **Add nothing else.** Do not write the entries that Tasks 6 to 8 name for `plan-faults.md`, and do not add a test that reads that file. The expected counts in steps 3 and 6 come from reading the saved logs and the diff, because I could not run code. If a count differs, find the cause before going on.
