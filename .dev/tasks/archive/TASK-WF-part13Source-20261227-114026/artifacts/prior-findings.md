# Second review of the part 13 plan

review: 2 of 4. Blocking: F7, F8, F9, F10, F11. Medium: F12. Note: F13, F14.
The coordinating worker decided the F7 fix: drop the size condition, so every governed Bash or Monitor command runs in the child under the deadline; this replaces the 8192 byte figure of the source and the plan must say so.

# Reflect Reviewer: Deviation Findings (part 13 plan, second review)

VERDICT: FAIL

Paths used below:
- **Plan:** `/home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-part13Source-20261227-113357/TASK-WF-part13Source-20261227-113357.md`
- **Script (the guard):** `/home/coder/workspaces/worktrees/IronClaude/issue-1775/src/superclaude/hooks/scripts/launch-level-guard.sh`
- **Test file:** `/home/coder/workspaces/worktrees/IronClaude/issue-1775/tests/hooks/test_launch_level_guard.py`

## Earlier blockers

| Id | What it was | State |
|---|---|---|
| F1 | The slow quote check ran once per `git add` word | **Resolved for the input it named** (the answer is now kept, and there is a deadline). Its proof test is broken (F10), and the leftover case it warned about is still open (F7). |
| F2 | A task's test command could not pass | **The named cause is resolved.** The same failure remains through another test (F8). The first review missed that one. |
| F3 | A slow text cut before the word `add` | **Resolved for long commands** (the deadline covers it, and both inputs are now tests). Short commands are still exposed (F7). |
| F4 | The backslash rule was worded wrongly | **Resolved** (plan:55 and plan:59). |

## New findings

**F7. Blocking (Safety): a command under 8192 bytes has no deadline and can still outlast the 5 second limit.**
- **Evidence:** script:875 runs the ignored-files check for every `git add` word. Script:329-343 then loops over every later word in that segment. Plan:38 starts the deadline only above 8192 bytes.
- **Input:** `git add git add git add ...` (about 1,000 times, under 8192 bytes), then `; git push --force origin master`.
- **Effect:** about one million passes of a shell loop. I estimate 5 to 10 seconds; I did not run it. The hook is killed and the force push runs, at every governed level. Repeated `gh pr create` words do the same through script:835-841.
- The plan's goal (plan:15) and the source's "the deadline covers them" (source.md:37) are false for this input.
- **Fix:** drop the size condition, so every governed shell command runs under the deadline. It costs one extra bash and `jq` start per command. Lowering the limit to about 2048 bytes is the alternative. Either way, add this input as a timed test. Both depart from the source's 8192 figure, so its owner has to agree.

**F8. Blocking (Decision): Task 1 and Task 2 cannot get a passing test run.**
- **Evidence:** test file:5061-5063 requires the plugin copy of the script to equal the source script. Plan:74 copies it only in Task 3.
- **Effect:** the commands at plan:42 and plan:64 fail as soon as the script changes.
- **Fix:** copy the script over the plugin copy at the end of Task 1 and again at the end of Task 2.

**F9. Blocking (Missing): the tests' search path holds neither `timeout` nor `bash`, so the deadline never runs in them.**
- **Evidence:** test file:114-124 links only `cat`, `sed`, `tr`, `mkdir`, `mv`, `ln`, `rm` and `jq`. Test file:127-131 and 1095-1102 make that the whole search path.
- **Effect:**
  - `command -v timeout` fails, so the script classifies directly.
  - The forced deadline case can never refuse.
  - The pass-through cases (plan:35) pass without the child ever starting, so a broken child path would go unnoticed.
  - Adding only `timeout` makes it unable to find `bash`, and every long command is refused.
- **Fix:** add a step that links `timeout` in the test helper `_bin`, so existing long-command tests also go through the child. In the script, start the child with `"$BASH"` instead of `bash`.

**F10. Blocking (Decision): the five-segment case is over the 64 KB cap, so it passes before any change.**
- **Evidence:** plan:32-33 puts `git add "W"` five times with 64,000 letters each, about 320,000 bytes. Script:538-539 already refuses that at once.
- **Effect:** the required failing run (plan:41) cannot happen, and the case never tests the deadline or the kept quote answer.
- **Fix:** use one quoted add of about 60,000 letters, then four `git add x`, then the force push. Allow it more than 60 seconds, because today it scans the long text five times.

**F11. Blocking (Decision): the long-path case for the wrapper-word split (script:778) cannot fail.**
- **Evidence:** plan:54 expects `<path>/env gh pr merge 1` to be refused as a merge. Script:823 flags `merge` wherever the `gh` word sits.
- **Effect:** the case passes even if the new split at line 778 returns the wrong value, which would let real commands through.
- **Fix:** use `<path>/env git worktree add x`. It is refused only if `env` is recognised (script:876 and 891).

**F12. Medium: the refusal text would be false for the new refusal.**
- **Evidence:** script:116-118 says "a command longer than 64 KB". A 9,000 byte command that hits the deadline gets that message.
- **Fix:** reword it in the script and in the design's message table, which the tests read (test file:75-101). Cover both "over 64 KB" and "could not be checked in time".

**F13. Note: bash will probably print its own "Killed" line before the guard's message when the child is killed.** This is from knowledge of bash, not run. An exact match on the error output in the forced deadline case would then fail.

**F14. Note: `command -v timeout` also accepts a non-GNU `timeout`** (Windows, old BusyBox). There, every command above the limit would be refused. This fails safe.

## Your other questions about the script
- **Can a command pass `--child` itself?** No. The hook is registered with no arguments (`src/superclaude/hooks/hooks.json:67` and `:150`), and the command text arrives only on standard input.
- **Is exit status 0 from the child the whole answer?** Yes. The shell-command path writes no files and has no checks left after classification (script:953-1007).
- **Can the child hang the parent?** Not with GNU `timeout`: from my knowledge of it, the kill takes the child's whole process group, including `sed`, `tr` and `jq`.
- **Exit trap and `set -u`:** the design fits them as written.
- **Time before the child starts:** that work grows only in step with input size. I expect under 1 second, so 4 seconds fits, but I did not measure it.

**Not checked:** I ran nothing, so no timing or test result here is observed. I also did not check that the plugin copy currently matches, the version-9 line numbers in the worktree-claim tests, or the other guard test modules.

| Status | Result |
|---|---|
| DONE | Reviewed the new plan against the source, the script and the main guard tests. Nothing was changed. |
| NEXT | Revise the plan for F7 to F11, then review it again. |
