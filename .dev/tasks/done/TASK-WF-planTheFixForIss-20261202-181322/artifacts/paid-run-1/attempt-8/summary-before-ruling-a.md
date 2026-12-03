# Paid run 1 summary (Task 14): NOT PASSED, budget exhausted

Date: 2026-12-02 and 2026-12-03. Suite: `tests/paid/test_terminal_asks_real.py` (7 tests, C0 to C6). Evidence per attempt is in `attempt-0` to `attempt-7`; the last attempt is in this folder (`pytest.log`, `C0.json`, `C1.json`, `screens/`, `transcripts/`).

## Case table (honest status)

| Case | Result | Delivery time vs 10 min limit | Evidence |
|---|---|---|---|
| C0 pilot | FAILED (probe bug, relay itself worked) | not measured | The fresh sender session ran `superclaude asks relay --send --run <id>` and printed `"relayed": [<ask id>]`, `"failed": []` (`screens/C1-c0-sender.txt`). The test's check looked for a quoted word that the transcript stores escaped, so it timed out after 400 s. Fixed afterwards in the test (not rerun). |
| C1 | NOT RUN (stopped by admission rule) | none | `admission refused: 23.68 spent + 1.00 expected is over 22.0 USD` |
| C2 | NOT RUN | none | stopped earlier |
| C3 | NOT RUN, so "no relay" is not shown | none | stopped earlier |
| C4 | NOT RUN | none | stopped earlier |
| C5 | SKIPPED, open blocker | none | the real automation is owner-gated and was not created |
| C6 | NOT RUN | none | stopped earlier |

Required by the task: C1, C2, C4, C6 pass and C3 shows no relay. NONE of that is met. They are open blockers, not passes.

## What the live runs did show (facts)

- Setup works end to end: scratch worktree, overlay copy (426 files, set and hashes verified before any session), installed contract hash `5134ac85...cdf08` equals the checkout hash of `src/superclaude/core/WORKER-CONTRACT.md`, throwaway Run, coordinator Claude session.
- Model ids seen in transcripts: `claude-sonnet-5-5` (coordinator, sender) and `glm-5.3` (the worker requested as "haiku": the gateway maps that alias to another model). None contains "opus".
- Defect found and fixed: the relay sent type `escalation`, which Orca rejects for a sender that is not an active Dispatch (`sender_not_assignee`). It now sends `status`. After the fix the send was accepted (C0 sender screen above). Whether the coordinator then printed the `[ASK-RELAY]` line was NOT observed in a completed case.
- Cost fields: a running session has no `cost-state` record; an ended one does (exact: 0.75 and 0.36 USD for attempt 7's coordinator and worker). Per owner ruling A, running sessions are priced by a deliberately high estimate.

## Spend (every figure labelled)

- Attempt 6: about 11.98 USD, ESTIMATE, 13 calls (coordinator 5.75, worker 3.17, sender 3.06).
- Attempt 7: 1.11 USD EXACT, 6 calls.
- Attempt 8: counted 23.68 USD ESTIMATE cumulative at the stop (coordinator 4.88, worker 2.66, sender 3.05 estimated in this attempt, plus 13.09 carried). The estimate overcounts: a long-lived coordinator re-reads a very large cached context on every poll.
- Real cost is lower than the estimate but not measured. Caps: 25 USD and 600 calls. Retries used: 2 of 2.

## Open blockers

1. C1, C2, C3, C4, C6 not run; C0 failed on a probe bug (fixed, unproven); C5 owner-gated.
2. The suite cannot afford a full run under the estimate: the coordinator alone costs about 5 USD of estimate per attempt.
3. INV-002 (can the unattended automation agent run the send), INV-003 (owner-visible surface), INV-010 (10-minute arithmetic), C4's lost-push case and the Bash ask timeout capture: unresolved.
