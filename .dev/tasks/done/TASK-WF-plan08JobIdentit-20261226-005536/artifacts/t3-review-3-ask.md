---
ask_format: 1
---

## In plain words

Background: the third independent review of step 3 of part 08 (after the one repair) marked all three earlier findings as resolved and all six acceptance checks as met, and found two more made-up inputs where the changed hook script protects less than the script before part 08. The fix pass and the one repair of step 3 are used. The coordinator said: if the third review still has a confirmed blocker, change nothing and send it.
What each answer does: A: the coordinator orders the one root-cause change below (ten lines, tried on a copy) as their own fix, the way they did for step 2, followed by one fresh review. B: the protocol's adviser route (step 3 goes back to its start snapshot and is rebuilt from an adviser's brief). C: the two cases are accepted as limits; that needs the owner's own words. D: stop and wait.
Risks: the three reviews each found a new odd input of the same two kinds. Fixing them one input at a time has not ended; the proposal below removes both kinds at their cause.

## The two findings (both reproduced by the worker, made-up input, temporary home)

| Input | Script before part 08 | Current script | Trial copy with the proposal |
|---|---|---|---|
| socket reset by the other end, no data | status 2 (refused) | status 0 | status 2, same text |
| socket reset by the other end, half an event | status 2 | status 0 | status 2, same text |
| event for a recorded session written as UTF-16 (600252 bytes) | status 2 in 0.09 s | status 2 in 6.83 s | status 2 in 0.21 s |
| 1 MiB of NUL bytes | status 0 in 0.10 s | status 0 in 23.14 s | status 0 in 0.15 s |

1. Reviewer id F3.5: a read from a socket that fails after the script has started reading cannot be told from the end of the input, and the data bash already took is gone for Python.
2. Reviewer id F3.6: input full of NUL bytes is read one piece per NUL byte and can take longer than the hook's 5-second limit. This is the case the coordinator ruled a note in message msg_55e47ba1029c. The reviewer shows no way such input reaches the hook through Claude Code ("Claude Code sends UTF-8, so the input is made up") but answered the constraint question with yes, so the mechanical rule grades it as blocking.

The review record is `/home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/artifacts/retries/T3/review-2.md`.

## The proposal (trial copy `/tmp/p08-try/fix3.sh`, not in the repository)

Cause: bash reads the input before Python, and for odd kinds of input bash and Python do not behave alike. The proposal narrows the early read to the kind of input Claude Code gives a hook, and stops it early on NUL-heavy input:

1. The early read happens only when standard input is a pipe or an ordinary file (one more test in the check that already looks at the flags, bash builtin, no program started). Sockets, folders, terminals and devices go to Python untouched, exactly as before part 08. This closes the socket findings of the second and third review at once.
2. After 64 NUL bytes the bash read stops; what was read is passed on, and the rest of the input is passed on unread by `cat`. Python gets exactly the same bytes (checked by checksum for both inputs in the table). `cat` is started only for such input; an ordinary call starts no new program. Nothing is refused that passed before and nothing passes that was refused.

Tests to add in `tests/hooks/test_launch_job_identity_stdin.py`, each seen to fail first: the reset socket (expects the refusal), the UTF-16 event for a recorded session (expects status 2 and a time close to plain input, measured like the existing packed-input test), and the byte-for-byte hand-over of a NUL-heavy input.

Still not covered after the proposal: a read error on a pipe or an ordinary file in the middle of the input (a disk fault, for example) cannot be told from the end of the input.

DECISION NEEDED: How should the two findings of the third review of step 3 be closed?
Category: open-decision
Context: Step 3 of part 08 of issue 1775 has two open findings after its fix pass and its one repair: a reset socket as input ends with status 0 where the old hook script refused, and input full of NUL bytes is read too slowly for the hook's 5-second limit. Both inputs are made up; no way is known for Claude Code to send them.
Options:
- A: coordinator-ordered root-cause change (pipe or ordinary file only; hand over after 64 NUL bytes) with its tests, then one fresh review.
- B: adviser route of the protocol: step 3 is reverted to its start snapshot and rebuilt from an adviser brief.
- C: accept the two cases as written limits, which needs the owner's own words.
- D: stop; nothing changes.
Recommend: A (Agent triage): it removes both kinds of finding at their cause in ten lines, was tried on a copy, refuses nothing new and costs an ordinary call nothing; the worker cannot choose it alone because the fix pass and the repair are used.
Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/tasks/to-do/TASK-WF-plan08JobIdentit-20261226-005536/artifacts/t3-review-3-ask.md
