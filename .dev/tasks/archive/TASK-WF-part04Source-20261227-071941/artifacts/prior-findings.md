review: 4 of 4

## In plain words

Background: this is the last review of the repaired plan that limits `gh auth` (the GitHub login command) to the plain status check.
What each answer does: No answer needed. The verdict is PASS with two non-blocking findings.
Risks: one contrived spelling, `{gh,} <<<search auth token`, still passes and no written limit names it.

Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-part04Source-20261227-071044/TASK-WF-part04Source-20261227-071044.md`

**Earlier blockers**
- **F21 (the repaired rule was never published into the package): resolved.** The plan now states the new second check, the added refused commands and the added known limits itself (plan lines 25 and 34-40), and says they replace the source's. The test criterion and the steps for the design and pull request notes use them (lines 46, 58, 73).
- **F22 (`gh <<<search {auth,token}` got through): resolved.** The characters allowed before `auth` now include braces and the comma (line 36), both commands are in the refused list (line 38), and the limit is written down (line 40).

**Checked, by reading only**
- Each added refused command, and each command in the source's refused list, is still caught by one of the two checks.
- Every listed allowed command stays allowed.
- I found no existing guard test that would break. The only `gh auth` commands in that test file are at lines 2909, 3182 and 4614, and they keep their verdicts.

**Findings (neither blocks)**

**F24, Medium: braces around the `gh` word itself, followed by a redirection, pass both checks.**
- `{gh,} <<<search auth token` runs as `gh auth token`. The first check reads the command group as `search`. The second check needs `<`, `>`, `&>` or `{` right after `gh`, and finds a comma.
- I do not block on it. It is a contrived spelling in the same family as the source's limit that a `gh` reached through `$(which gh)` or a variable is not seen. The guard also allows plain `gh auth token` today.
- Fix: add "a `gh` word built by braces before a redirection is not seen" to the limits in the design and pull request notes.

**F25, Medium: no timed check covers the two new text replacements in their worst case.**
- The script runs no such replacement over the command text today (line 534), and a guard that runs past its 5-second limit lets the call through.
- The existing 64 KB speed test that mentions `gh` holds almost no quotes or backslashes.
- From how bash does replacements I expect well under 1 second, but nobody has measured it.
- Fix: add one test with `gh` plus about 64 KB of quotes.

**Not checked:** I ran nothing, so the shell behaviour comes from reading the script and the plan. I did not re-check the version and document steps, whose changes are wording only. The launch guard refused my `SendMessage` to `team-lead`, so this reply is the report and nothing was delivered separately.

**PASS** (with notes)

## Findings block

```findings-v1
{"prior":"F21","status":"resolved"}
{"prior":"F22","status":"resolved"}
{"id":"F24","severity":"MAJOR","blocking":false,"category":"other","anchor":"Added known limits, for the design and the pull request notes (F21, F22):","refs":["source.md:40","src/superclaude/hooks/scripts/launch-level-guard.sh:803"],"claim":"`{gh,} <<<search auth token` passes both checks and no stated limit names braces around the gh word."}
{"id":"F25","severity":"MINOR","blocking":false,"category":"other","anchor":"These are the only `${s//...}` replacements run over the command text.","refs":["src/superclaude/hooks/scripts/launch-level-guard.sh:534","tests/hooks/test_launch_level_guard.py:1314"],"claim":"No timed test covers the two new replacements on a 64 KB command full of quotes or backslashes with a gh word."}
```
