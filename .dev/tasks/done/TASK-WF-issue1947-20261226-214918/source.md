# [BUG] Cost record session reader: a mixed-quoted heredoc tag gives a wrong task time without an error, and the check against real session files crashes

## Priority
High: other work waits on it. The later parts of issue 1666 (the experiment on recording what each task cost) read real saved session files with this tool, and its check against real files last ended in a crash with no count.

**TL;DR.** The session reader of issue 1666 part 01 (`.dev/eval-workspaces/exp-cost-recording/expcost/`) has two leftover faults from its review: one narrow case gives a wrong task time without an error, and the check against real saved session files crashed; the agent that takes this issue fixes both with tests.

## In plain words
Background: the reader finds which reply of a saved session wrote each line of a task record, so that tokens and time can be counted per task. Its rule is: a shell command it cannot follow rejects the package, it never miscounts. Pull request 1942 was merged at the limit of review rounds the owner allows (owner, chat, 2026-12-03: "If additional review/fix steps are needed you are authorized to grant the worker 2 at most before cutting it and merging."), with the two points below left over.
What each answer does: No answer needed. This is a bug report with a proposed fix.
Risks: every earlier fix to the reading of shell commands drew new edge cases. The fix should make the reader refuse what it cannot read, not add another special form.

## What was tried
- VERIFIED by the worker by running the code, and reported by the Augment review (https://github.com/IronbellyOrg/IronClaude/pull/1942#discussion_r5062790545): in `expcost/sessions.py` the pattern `_OPENER` reads a mixed-quoted heredoc tag such as `<<'E'OF` as the tag `E`. When the stored script's body holds a line that is only `E`, the rest of the body is read as executed, and a record append in it (`echo ... >> progress.md`) is counted as a record write. The task then starts at the wrong reply, with no error.
- VERIFIED from the worker's handoff file (not rerun by the filer): the check against real saved session files (`expcost/realcheck.py`) ran into its 38-minute limit and ended with exit code 139 and no count. An earlier version read 1 of the 5 newest real finished packages on 2026-12-26.
- UNVERIFIED (worker's suspicion): a pattern is built per written file per shell command, which makes the check slow on large sessions.
- UNVERIFIED: why the process ended with exit code 139 (a crash of the interpreter) instead of a clean stop at the limit.

## Relevant files and links
- `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py` (`_OPENER`, `_executed`, `_bash_write`; `grep -n '_OPENER\|def _executed\|def _bash_write'` shows them).
- `.dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py` (the check against real files) and the README section "Known limits" in the same folder.
- `.dev/eval-workspaces/exp-cost-recording/tests/` (240 tests at the merged commit).
- The worker's handoff: `.dev/issues/1666/worker-spec/handoff/5-pr-submit.md` in the issue-1666 worktree (not in git).
- Parent: issue 1666 (part 01). Related: pull request 1942.

## Acceptance Criteria
- [ ] A heredoc opener whose tag is not followed by a blank, a shell operator or the line end is treated as an opener that cannot be read: nothing after it in that command counts as an executed record write, and the package is rejected instead of miscounted. Tests with `<<'E'OF`, `<<"E"OF` and `<<E'OF'` fail before the change and pass after it.
- [ ] The valid forms pinned today still pass (`uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q`).
- [ ] The check against real saved session files ends on its own with a count, or with a clean error that names its limit, never with a crash. Its running time on the 5 newest real finished packages is measured and written into the README.
- [ ] The cause of the earlier exit code 139 is named with evidence, or stated as not found with what was tried.
- [ ] The README "Known limits" section says what is confirmed on real files after the fix.

## Who it is for
The agent assigned by the coordinator of this repository; it works in the worktree of issue 1666 on its own branch. The reader reads timestamps and tool call inputs of saved sessions; no message text may leave it, and no saved session file is copied into git.

<!-- issue-template: lite -->


## Revision 1

- Replaces package: TASK-WF-issue1947-20261226-213419 (archived under .dev/tasks/archive/TASK-WF-issue1947-20261226-213419/)
- Review report: .dev/reflect/pre-issue1947-20261226213813/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
