## Addendum: the issue 468 stall, and what it changes in this issue

Seen on 2026-11-30 in the issue 468 worktree. It shows that the hook as written above would not have prevented it.

**What happened**
1. The worker asked the coordinator a question with the orchestration `ask` command. The command waited about 590 seconds and returned an error: "ask timeout; question is still pending ... Resume waiting; do not ask again", with a resume command.
2. The worker did not resume. It printed a status summary ("Wait for the answer to question 2") and ended its turn. The question was still pending.
3. The coordinator replied through Orca about 22 minutes later. A reply is stored in the worker's inbox. An idle worker does not read its inbox, and Orca's wake is best effort. The worker stayed idle at its prompt for about 7 more minutes, until the coordinator typed the answer into its terminal.

**Why the hook as specified does not catch it**
- The first acceptance criterion permits a stop while an `ask` is pending. In this case an `ask` WAS pending, so the hook would have allowed the stop.
- The contract (WC-14) permits ending a turn only "while blocked in the preamble's `ask`", that is, while the command is running. Once the command has returned with a timeout, the worker has left the wait. At a Stop event a pending `ask` therefore means the worker abandoned it, and it should be blocked with an instruction to resume the same message.

**Changes this issue needs**
1. Replace "a pending ask is permitted" with: a pending ask is permitted only while its command is still running (no Stop event happens then). At a Stop event with a pending ask, block and name the resume command with the message id.
2. Add a second gap that no Stop hook can close: delivery of an answer to an idle worker. Add a coordinator-side check after every reply: read the worker's screen within a minute and confirm it is working; if it is idle, type the answer in (the L2 nudge of the liveness table). The sweep should flag a worker that is idle while one of its asks has an answer it has not acknowledged.
3. Add acceptance criteria: (a) a worker whose `ask` timed out and who tries to stop is blocked once, with the resume command; (b) a reply to an idle worker is followed by a screen check and, if needed, a nudge, within one wake.

**Related cases the hook would catch.** Three workers in the same session reported in plain text on their screens instead of through `ask` or `worker_done`, and so were invisible to the coordinator until it read their screens. The hook as specified blocks that.

Evidence: the screen reads of the 468 worker (dispatch ctx_9f9d8b940dcd) and the inbox records (questions msg_881c83dd4a41 and msg_4359be70cfb7). The worker's own handoff: `.dev/handoff/issue-468/handoff.md` section 9.
