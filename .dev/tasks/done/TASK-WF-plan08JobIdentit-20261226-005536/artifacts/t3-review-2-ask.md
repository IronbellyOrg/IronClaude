---
ask_format: 1
---

## In plain words

Background: the second independent review of step 3 of part 08 marked the two earlier findings as resolved and all six acceptance checks as met, but found one more input where the changed hook script lets a call run that the script before part 08 refused. The one fix pass of step 3 is used up, so the finding goes to the coordinator.
What each answer does: A: the worker applies the one-line fix with its test (seen to fail first) as the protocol's repair round, sends the line for the next snapshot and starts a third review. B: the protocol's adviser route (step 3 is put back to its start snapshot and rebuilt from an adviser's brief; the advisers run on the top model, which the owner said to avoid). C: the worker stops and changes nothing.
Risks: without the fix, a made-up input (an unconnected socket as standard input) ends with status 0 where the old script refused with status 2. The reviewer and the worker know of no way Claude Code gives a hook such an input.

## The finding (reviewer id F3.3, reproduced by the worker on made-up input in a temporary home)

`src/superclaude/hooks/scripts/launch-job-identity.sh` line 78: bash cannot tell a failed read from the end of the input. With an unconnected socket as standard input the flags say "waits, readable", so the script reads, the read fails at once, the script keeps an empty input and hands that to Python, which ends with status 0.

| Input | Script before part 08 | Current script |
|---|---|---|
| unconnected socket | status 2, refusal text | status 0, "read error: 0: Transport endpoint is not connected" |
| empty input | status 0 | status 0 |
| a folder as standard input | status 1 (Python cannot start) | status 0, "read error: 0: Is a directory" |

Fix the reviewer proposes and tried on a copy: mark the input as kept only when at least one byte was read; otherwise Python gets standard input untouched and fails or ends exactly as before part 08. An empty input still ends with status 0, because Python then reads the end of input itself. One test in `tests/hooks/test_launch_job_identity_stdin.py` (unconnected socket, expects the refusal), seen to fail first. The folder case goes back to status 1 with the same line.

Not covered by this fix (already on the follow-up list): a read that fails after part of the input has arrived cannot be told from the end of the input in bash.

## Protocol position

- The review record is `/home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/artifacts/retries/T3/review-2.md`.
- The protocol allows one repair round after the fix pass when the open findings are local (here: one finding, one file) and the fix pass itself did not fail (both findings it targeted are marked resolved; the new finding is on text from step 2, not on the fix). The worker reads the rules that way. The reviewer gave the new finding the same family label as one of the fixed ones; if the coordinator reads that as "the fix pass failed", the protocol's next step is the adviser route (option B).
- The repair needs two snapshots run by the coordinator (the tree after the repair; the names are in `artifacts/r-snapshot-command.md`, which the worker extends when the answer is A).
- A slip of the worker: the review after the fix pass should be named r2-1; the worker named it r1-2 (prompt file and pinned ref). The names are kept so that the records agree; `review-2.md` says so.

Second finding of the review (a note, no action needed for the verdict): the header comment of the script says the input is passed on to Python and does not mention the early end for an ordinary session. It is recorded in `artifacts/retries/T3/notes.md`. The repair may only touch lines it changes for the blocker, so the comment stays unless the coordinator wants it in the same change.

DECISION NEEDED: May the worker close the socket finding with the one-line repair and its test, followed by a third review?
Category: open-decision
Context: Step 3 of part 08 has one open finding after its fix pass: an unconnected socket as standard input ends with status 0 where the old hook script refused with status 2. The coordinator said to send any blocking finding because the fix pass is used up.
Options:
- A: repair round: the one-line fix and one test that fails first, then a third review by a fresh session.
- B: adviser route of the protocol: step 3 is reverted to its start snapshot and rebuilt from an adviser brief.
- C: stop; nothing changes until the coordinator decides otherwise.
Recommend: A (Agent triage): the fix is one line, tried by the reviewer and it restores the refusal from before part 08; the adviser route would rebuild a step whose six acceptance checks are met.
Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/artifacts/t3-review-2-ask.md
