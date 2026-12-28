model: claude-opus-5-6 family: claude rung: top launch: sonnet
outcome: ready
| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T6.AC1 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:4). The blocking finding about scope lands in this clean-up code (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:13). The new recovery heading is written only when the summary file is empty (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/attempt-2.md:213-215). | In a submodule, when an existing summary file lacks the submodule heading, add that heading to the same file just above the new row. |
| T6.AC2 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:5) | none |
| T6.AC3 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:6) | none |
| T6.AC4 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:7) | none |
| T6.AC5 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:8) | none |
| T6.AC6 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:9) | none |
| T6.AC7 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:10, /home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/extras-2.md:8) | Leave plain-folder behaviour alone: the new branch runs only for a submodule. |
| T6.AC8 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:11). One added sentence is too broad, because rows written before the switch still point at commits in the code repository (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/attempt-2.md:41). | Limit that sentence to rows written while `.dev` is a submodule, and describe the second heading. |
| T6.AC9 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:12) | none |

differs-by: The recovery command is set per section at the time a row is appended, inside the same summary file. The failed attempt set it only when a file was created, and the reviewer's suggested fix starts a new numbered file.

steps:
1. Re-apply the failed diff.
2. In `/home/coder/workspaces/worktrees/IronClaude/issue-1442/src/superclaude/cli/dev_archive/clean.py`, change the replacement sentence in `SUMMARY_HEAD_SUBMODULE` to ``"`git -C .dev show <commit>:<path without .dev/>` returns a deleted file listed below."``. This makes clear that the command covers only the rows under that heading.
3. In `append_summary` in the same file, add one branch between `if not old:` and `elif not old.endswith(b"\n"):`
   ```python
   elif head == SUMMARY_HEAD_SUBMODULE and head.encode() not in old:
       # rows above came from before .dev was its own repository; theirs stays true for them
       more = b"\n" + head.encode() + row
   ```
   The existing size limit check already counts the added heading. A row cannot be mistaken for the heading, because row text has its line breaks removed.
4. In `/home/coder/workspaces/worktrees/IronClaude/issue-1442/tests/dev_archive/test_submodule.py`, add one test using the `sub` fixture:
   - Before cleaning, write `.dev/runs/r1/CLEANUP-SUMMARY.md` as `clean.SUMMARY_HEAD` plus one dummy old row. Write `LOG`, then commit, share and run `clean_run`.
   - Assert that the file still starts with the old text unchanged. Assert that `clean.SUMMARY_HEAD_SUBMODULE` appears once, after the old row and before the new row. Assert that no `CLEANUP-SUMMARY-2.md` exists.
   - Write a second log, commit, share and run `clean_run` with a different temporary subfolder. Assert that the submodule heading still appears only once.
   - Check that the test fails without the step 3 branch.
5. In `/home/coder/workspaces/worktrees/IronClaude/issue-1442/docs/developer-guide/dev-archive.md`, under "Getting a deleted log file back", start the submodule sentence with "For a row written while `.dev` is a submodule". Then add: "A summary file started before the switch gets a second heading above its first new row. Rows above that heading are restored with the plain `git show` command in this repository, and rows below it with the `.dev` one."
6. Run `uv run pytest tests/dev_archive -q` and `uv run ruff check src/superclaude/cli/dev_archive tests/dev_archive`. I ran neither, since this was read-only advice. The one risk is that the re-review may expect the reviewer's new-file fix; this approach removes the same fault, which is new rows sitting under a command that does not work for them.
