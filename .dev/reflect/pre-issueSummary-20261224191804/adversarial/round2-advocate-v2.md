# Round 2, advocate for card 2 (qa). FAIL stands.

"plan" is the task file. Code paths are under `src/superclaude/cli/`.

1. **A9 (the "replied after its Dispatch closed" test is not restated): Medium. I concede; not Blocking.** The risk is real: the silent rule runs before the finished rule (`sweep/classify.py:610,612`), so dropping the 60 s margin (`:124`, `:436`) turns a finished worker's closing words into `live but silent`. But the fix needs no decision, only one sentence.
   Fix: "the existing `resumed` condition (`sweep/classify.py:433-438`), unchanged", plus a test with an ended turn 5 s after the close (plan:78,84).

2. **Q3 (engine guide not updated): Medium. I concede.** `docs/developer-guide/sweep-engine.md:66` says a Run holding a live worktree "stays". Under the new 2-day rule such a Run can stay and still show no rows. Fix: one sentence there, owned by Task 1.

3. **A5 (watches that are not persistent): Blocking (Decision). Agree with their fix.** A real expiry notice has `<task-id>` and `<event>[Monitor expired after ...]` and no `status`. So a `Monitor` ends on a status notice, a `TaskStop`, or that expiry text. An ordinary event from a running watch must not end it. Test all of these (plan:64,70). No `timeoutMs` fallback needed.

4. **Their N1 (dropped idle rows come back as log-only rows): Medium. Confirmed by running it, and I accept it.** All logs of listed worktrees are read (`sweep/probes.py:3085-3097`) and each unmatched one becomes a row (`sweep/classify.py:1252,1273`). With any other worker row in the sweep, a 3-day-old dead worker's log came out `could not determine`, read complete, and the watcher sent `new_row` on the look 11 minutes later, with and without a tab-map entry.
   - A finished worker cannot come back as `finished`: its contract left with the row. A log with an open question ranks higher, as waiting on a person (`sweep/classify.py:609`), and wakes at once (from the code, not run).
   - Each recorded dropped row also sends `row_gone` first (`coord_watch/changes.py:440-465`, from the code). So one idle Run can wake the coordinator twice per dead worker.
   - With no worker row in the sweep at all, the same log came out `idle` and unread ("origin not proved", `sweep/classify.py:1071`), so the scan was incomplete. Note: the plan makes that state easier to reach, only when the coordinator Run has no workers either.
   Fix: say in Task 1 and `docs/user-guide/run-ledger.md` that these sessions reappear as log-only rows, and narrow "no row" (plan:41) to "no worker row". Do not skip the logs.

5. **Their N2 (helper agent resumed by `SendMessage`): Medium. Accepted.** 484 local resume results carry `resumedAgentId`; none carries `backgroundTaskId` or `async_launched`, so plan:64 counts none. Fix: a resume is a pending job until the next notice for that id; add the test.

6. **A1 (idle date from the newest Dispatch only): Medium. No remaining disagreement.** Live rows stay (plan:33-34) and a drop still sends `row_gone`. State the limit in Task 1 and `run-ledger.md`.

Not checked: the test suite; whether every expired watch writes its expiry notice.
