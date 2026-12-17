# Owner decisions that touch issue 819 (pull request 1069)

Recorded on 2026-12-02 from the coordinator's message to this session. The coordinator relayed the owner's chat answer of 2026-12-02 (about 12:53 UTC). The words below are the relay as received; the owner's own answer was the single word "yes" to decision 1. The earlier answers (Q2 A, OQ-ID yes, OQ-IMPL no, DQ-1 yes) are in section 12 of `./source.md`.

## Decision 1 (owner: "yes")

Relayed text: "Issue 819 (pull request 1069): owner decision 1 "yes": (a) fix Codex's security finding now: re-check the issue's edits against the approval inside the replay, with a test (this is one more round than the review loop's two; the owner allows it); (b) the two document edits (plan tasks 12 and 13: docs/designs/issue-watcher.md and docs/designs/issue-watcher-setup.md) are approved by the owner, do them; (c) the live test U1 to U12 still needs a disposable issue that the owner approves; do not run it, keep it as an open step. Push and report."

What it changes in this work:

- (a) The replay re-reads the issue's edits and comments against the approval before it calls Orca. An edit after the approval closes the allowance unspent. This is a third review-fix round, allowed by the owner.
- (b) Plan tasks 12 and 13 (the two design documents) are approved by the owner and are done in this pull request. The approval in the source's section 8 ("Docs edits need the owner's approval in chat before they are made") is therefore given.
- (c) The live test U1 to U12 is NOT run. It needs a disposable issue that the owner approves. It stays an open step, and `AUTO_RETRY_ALLOWED` stays False.

## General instructions in the same message

- Fix every Medium or higher finding the review bots (Augment and Codex) left on the pull request, including unresolved threads.
- Live model runs that are part of the plan are always approved by the owner.
- `/sc:implement` is not run again until the coordinator sends it. Tasks 12 and 13 were done by hand under (b), outside the `/sc:implement` ledger.
- The pull request is not merged by this session.
