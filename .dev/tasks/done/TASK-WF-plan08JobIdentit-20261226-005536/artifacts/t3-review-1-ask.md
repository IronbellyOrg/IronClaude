---
ask_format: 1
---

## In plain words

Background: the first independent review of step 3 of part 08 (an ordinary session's hook call ends before Python is started) found two points that block. The protocol gives one fix pass. Before the script changes, the protocol wants a snapshot of the tree the reviewer graded, and this worker's guard refuses that command.
What each answer does: A: the coordinator runs the snapshot, the worker applies the two fixes and has them reviewed again. B: as A, and the NUL case below is also closed in this part, through a plan change first. C: the worker stops and waits.
Risks: without the fixes, two unusual inputs let a call run where the script before part 08 refused it.

## The two findings (both reproduced by the worker on made-up input in a temporary home)

1. Slow text replacements (reviewer id F3.1). `src/superclaude/hooks/scripts/launch-job-identity.sh` lines 108 and 110 count `session_id` and backslash-u pairs by replacing them. On an input of about 1 MiB packed with those words the two lines took 1.6 and 4.0 seconds here and up to 11.3 seconds for the reviewer on the loaded machine. The hook has a 5-second limit (`src/superclaude/hooks/hooks.json` line 161); a hook that runs out of time does not stop the call. The script before part 08 took 0.2 seconds on the same input.
   Fix: three pattern tests in one line (has `session_id`, does not have it twice, has no backslash-u pair); the reviewer measured 0.01 to 0.03 seconds. One test with a packed input.
2. Input opened with access mode 3 (reviewer id F3.2). Such an input can be neither read nor written, but the flags check at line 98 only rejects mode 1. Old script: status 2 with the refusal text. Changed script: status 0 with a read error on standard error.
   Fix: require that the write bit is clear (`(8#$flags & 1) == 0`), which rejects modes 1 and 3 and keeps read-only (0) and read-write (2). One test in `tests/hooks/test_launch_job_identity_stdin.py`.

Neither fix makes a guard refuse less; both bring back the behaviour from before part 08.

## Same class, already on the follow-up list

An input of 1 MiB made of NUL bytes takes 15 to 27 seconds to read in the script (the read loop handles one piece per NUL byte). An earlier review graded it as a note (F2.2 in `artifacts/retries/T2/notes.md`). It can pass the same 5-second limit. Closing it needs a change the plan does not name (for example: stop the bash read after a few NUL bytes and hand the rest of the input on unread), so it would need a plan change.

## Snapshot command

First command set (Task 3, review r1-1) in `/home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/artifacts/r-snapshot-command.md`. Nothing in the checkout has changed since the reviewer read it, except files of the plan package.

DECISION NEEDED: May the worker apply the two fixes after the coordinator has run the reviewed-tree snapshot?
Category: open-decision
Context: Step 3 of part 08 failed its first review on two inputs where the changed hook script lets a call run that the old script refused. The protocol allows one fix pass and needs a snapshot first that only the coordinator can run.
Options:
- A: the coordinator runs the snapshot and sends the tree; the worker applies the two fixes and starts the second review.
- B: as A, and the worker also closes the NUL case after a plan change with a new hash.
- C: the worker stops and changes nothing.
Recommend: A (Agent triage): both fixes are one line each, follow the condition that no guard refuses less, and the NUL case can be decided separately.
Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/artifacts/t3-review-1-ask.md
