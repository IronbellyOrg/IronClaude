# Round 2: advocate for card 1 (analyzer). FAIL stands.

"plan" is the task file. Code paths are under `src/superclaude/cli/`. Checked by reading code and local session logs; no tests run.

1. **A1, an idle Run is dated by its newest Dispatch only: Medium (I concede).** Rows Orca calls live are kept (plan:33-34). The older worker that drops after exiting still wakes the coordinator, as "row gone" instead of "finished" (`coord_watch/changes.py:460-467`).
   Fix: state this limit in Task 1 and in `docs/user-guide/run-ledger.md`.

2. **A9, the "replied after its Dispatch closed" test loses its 60 s margin and time window: Medium (I raise it from Note, not to Blocking).** plan:78 does not restate the margin or window (`sweep/classify.py:433-438`). Read literally, closing words a few seconds after the close make a finished worker `live but silent`, because that rule runs before `finished` (`sweep/classify.py:610,612`).
   plan:83 does not clearly forbid it (Task 4 itself changes how a resumed closed job is classed), and no test would catch it (plan:84: the old test has no ended turn). The plan never says to drop the margin, the named `resumed` value sits right there, and one sentence settles it, so it is not Blocking.
   Fix: "the existing `resumed` condition, unchanged", plus a test with an ended turn 5 s after the close.

3. **Q3, the engine guide is not updated: Medium.** `docs/developer-guide/sweep-engine.md:66` lists the sweep's limits and says a Run with a live worktree "stays". That is true of the 7-day cutoff it describes, but someone looking for a missing Run would be misled once the 2-day rule exists. Same kind of fault as item 6, so grade them alike. Fix: one sentence in Task 1.

4. **A5, Monitors (background watches) that are not persistent: Blocking (Decision). The fix must handle expiry.** Real expiry notices are `<event>[Monitor expired after 30m ...]</event>` with no `status`, and two sampled expired Monitors never got a later status notice. Under "status or TaskStop only", any session with an expired Monitor never shows as waiting early.
   Fix: end a Monitor on a `status`, a `TaskStop` or the expiry event. My extra `timeoutMs` fallback is not needed. plan:64.

5. **My N1, dropped idle rows come back as log-only (`transcript:`) rows: Medium (I lower it from Blocking). It is real and new.**
   All logs of listed worktrees are read with no age limit (`sweep/probes.py:2681`, `:3085-3097`), and each unmatched one becomes a row (`sweep/classify.py:1252-1275`).
   The 7-day cutoff does NOT already do this: it never drops a Run that has a worker in a still-listed worktree (`sweep/ledger.py:121-122`), so what it drops has no folder that is read.
   The new rows are usually "could not determine" and wake the coordinator once after 10 minutes (`coord_watch/changes.py:378`, `:389-401`). No worker is hidden, but plan:41 "no row" and the "no longer listed" docs line are false.
   I withdraw "skip those logs": it would also hide open questions written in them. Fix: say in Task 1 and the docs that such sessions reappear as log-only rows.

6. **Their N1, two more documents state the 45-minute rule: Medium (agree).** `docs/user-guide/commands.md:919` and `src/superclaude/commands/sweep.md:16` both become false. Fix: add them to Task 4 and run `make sync-dev`.

7. **Their N2, `COORD-` also matches other projects' coordinator Runs: Note (agree).** Task 1's entries are not fully project-filtered: an entry with no live worktree ids is kept (`sweep/scope.py:128-133`), and the local ledger holds `COORD-Coder:` with none. The cost is one extra worker-list read; foreign rows are still dropped.
   Fix: reuse the exact repo-name match, `asks/relay.py:338`.

8. **My N2, a background agent resumed with `SendMessage` is not counted: Medium (stands).** Real resume results carry `resumedAgentId` and neither `backgroundTaskId` nor `async_launched`, so plan:64 misses them. The newer-helper-log check (plan:78) misses an agent that has written nothing since the turn ended, for example during one long command.
   Fix: count a resume as a pending job until the next notice for that id (one sampled log has such a notice after the resume).
