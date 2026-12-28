model: gpt-6.1-sol family: gpt rung: T1 launch: sonnet family-fallback: no verified GPT spawn path; owner rule runs advisers on sonnet
outcome: ready
| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T6.AC1 | Met (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:4). The blocking finding is still in the clean-up path: the new header is written only when the summary file is empty (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/attempt-2.md:206, /home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/attempt-2.md:213-215). | When `.dev` is its own repository, skip any summary file that begins with the plain-folder header, so the row goes to the next numbered file. |
| T6.AC2 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:5) | Keep. |
| T6.AC3 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:6) | Keep. |
| T6.AC4 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:7) | Keep. |
| T6.AC5 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:8) | Keep. |
| T6.AC6 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:9) | Keep. |
| T6.AC7 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:10, /home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/extras-2.md:8) | Keep. The new skip applies only to the submodule header, so plain-folder behaviour does not change. |
| T6.AC8 | Met (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:11). The added text gives only the `.dev` repository command (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/attempt-2.md:32, /home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/attempt-2.md:41-45), which is wrong for rows written before the move. | Say that older rows use the old command and new rows go to a new numbered file. |
| T6.AC9 | met: keep (/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T6/review-2.md:12) | Keep. |

differs-by: which summary file receives a row now depends on the header the existing file already has, not only on its size. The earlier attempts changed only the header given to an empty file.

steps:
1. Re-apply the failed change as it stands.
2. In `append_summary` in /home/coder/workspaces/worktrees/IronClaude/issue-1442/src/superclaude/cli/dev_archive/clean.py, add this directly after the line that reads `old`:
   ```python
   if head != SUMMARY_HEAD and old.startswith(SUMMARY_HEAD.encode()):
       number += 1  # its header gives a command that does not work for new rows
       continue
   ```
   Do not require the header to match in any other case. The existing plain-folder tests append to summary files with other contents.
3. In that function's docstring, add one sentence: with `.dev` as its own repository, a file started under the plain-folder header gets no new rows.
4. In /home/coder/workspaces/worktrees/IronClaude/issue-1442/tests/dev_archive/test_submodule.py, add one test:
   - Write `.dev/runs/r1/CLEANUP-SUMMARY.md` as `clean.SUMMARY_HEAD` plus one row for `earlier.log`, and write the log.
   - Commit, call `share`, then `clean_run`.
   - Assert that the first summary file is byte-for-byte unchanged.
   - Assert that `result.summaries` is `[".dev/runs/r1/CLEANUP-SUMMARY-2.md"]`.
   - Assert that the second file starts with `clean.SUMMARY_HEAD_SUBMODULE` and holds the log's row.
5. In /home/coder/workspaces/worktrees/IronClaude/issue-1442/docs/developer-guide/dev-archive.md, add one bullet under "When `.dev` is a submodule": "A summary file started while `.dev` was a plain folder gets no new rows; they go to the next numbered file. Its older rows name a commit of the code repository: use `git show <commit>:.dev/<path>` there." In the "Getting a deleted log file back" section, limit the `git -C .dev show` form to rows in files whose header names that command.
6. Run `uv run pytest tests/dev_archive -q`.
