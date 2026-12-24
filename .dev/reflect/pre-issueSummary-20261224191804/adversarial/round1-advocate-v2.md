# Round 1, advocate for Variant 2

Position: FAIL stands. Variant 1 (V1) is right on the three faults that matter most (A4, A5, A6) and missed the closing note; it over-grades A1, A2 and A3, which the source mostly accepts, and A7, which misreads "helpers".
Paths below are under src/superclaude/cli/ unless they start with tests/, docs/ or src/.

## Strongest form of V1
The plan changes which rows exist (Task 1) and when a worker reads as silent (Tasks 3 and 4). Both feed the change watcher, so a wrong filter or a wrong "nothing pending" becomes a false or missing wake. V1 traced those downstream effects and the project-scope rule; V2 checked little beyond one limit the plan already declares.

## Findings
**Q1 = A6 (job started before the cut): CONFIRMED, Blocking (Decision).**
- Evidence: the source says "never" (source.md:80). The backward read stops at the first 1 MiB piece that holds a person's reply, so the cut can be far nearer the end than 4 MiB (sweep/probes.py:137, 1174).
- Fix: take V1's direction, bounded. Only when a cut tail would otherwise pass, scan the earlier bytes for job start and end markers; if the time budget runs out, claim nothing.

**Q2 (closing note): CONFIRMED, Medium.**
- Evidence: source.md:80 requires the sentence; no task or acceptance line has it.
- Fix: add to Task 4 "the closing note says a settled worker with no reply after the close stays could not determine".

**Q3 (engine guide): PARTLY, Note.**
- Evidence: source.md:83 is a "watch" warning, but docs/developer-guide/sweep-engine.md:66 describes the only Run cutoff, and Task 1 adds a second one.
- Fix: Task 1 adds one sentence there.

**A1 (idle date from newest Dispatch only): PARTLY, Medium.**
- Evidence: the list is newest first (tests/sweep/fixtures/captured-worker-list.json against the captured-worker-show times), and live rows stay. Only an older worker that exits after the newest Dispatch is over 2 days old drops, and `row_gone` still wakes. The source says "newest task or worker change", so it is a real narrowing.
- Fix: state the limit in Task 1. V1's fix (keep a row per worktree) needs extra reads and partly undoes item 7.

**A2 (dead blocked and frozen rows drop): PARTLY, Medium.**
- Evidence: the source allows "leave out" (source.md, item 7) and the plan states the loss. No unsafe removal follows: `removable` never answers yes (sweep/classify.py:731-752). A blocked question older than 2 days with an exited worker does vanish.
- Fix: document that case by name; no code.

**A3 (failed idle read brings rows back): PARTLY, Medium.**
- Evidence: only wake-now classes are announced at once; other rows join silently (coord_watch/changes.py:371-379). The sweep keeps no idle set, so V1's "keep the idle set" needs new saved state. Failing open is correct: it never hides a worker.
- Fix: test "failed read means not idle" and note the cost under a slow Orca.

**A4 (idle read on a foreign row): CONFIRMED, Blocking (Safety).**
- Evidence: the plan reads "the first row"; the code promises only in-project rows are read (sweep/probes.py:2169, 2229).
- Fix: "newest admitted row"; test that no `worker-show` hits a foreign Dispatch.

**A5 (only persistent Monitor counts): CONFIRMED, Blocking (Decision), worse than V1 says.**
- Evidence: 2201 Monitor results in the local Claude logs have `persistent:false` and none has `true`, so the plan's Monitor clause (plan:64) matches nothing in real use.
- Fix: every Monitor is pending until a notification with a status or a TaskStop.

**A7 (Orca helper workers): REFUTED, Note.**
- Evidence: "helpers" here means subagent logs (sweep/probes.py:1179-1183), and supervised workers are not allowed to start workers. A session that ended its turn with no pending job has nothing of its own to resume it. UNVERIFIED: whether Orca pushes a message into such an idle terminal.
- Fix: none required.

**A8 (stopped makes kept copies conflict): CONFIRMED, Medium.**
- Evidence: sweep/classify.py:490-502 and 652-658.
- Fix: `_kept_conflict` returns False for `stopped`, with a test on a kept blocked copy.

**A9 (resumed condition not restated): CONFIRMED, and I would raise it to Blocking (Decision).**
- Evidence: Task 4 says "replied after its Dispatch closed" with no 60 s margin or window (sweep/classify.py:433-438). A worker's closing words come after the close, and `silent` is tried before `finished`, so the literal text turns a just-finished live worker into "live but silent". It also contradicts "a settled worker is classed as before". The existing test (tests/sweep/test_classify.py:3491) replies before the close and has no ended turn, so it would not catch this.
- Fix: "the existing `resumed` condition, unchanged"; test a finished worker that ends its turn 5 s after the close.

**A10 (function name): CONFIRMED, Note.** Evidence: sweep/commands.py:558. Fix: rename in the plan.

## Concessions
- V2 missed A4, A5 and A8, all real.
- My Q1 fix was weak: "claim only when the log shows no job pending" means requiring a whole read on large logs, which the plan rejects (plan:67).

## Shared assumptions
- A-001 (the log shows whether a session waits): QUALIFY. Only for a whole read with every Monitor counted; a cut read does not show it.
- A-002 ("stopped is settled" is otherwise harmless): QUALIFY. I found no other effect that keeps the watcher degraded. UNVERIFIED: whether a stopped Dispatch has `completedAt`; without it a stopped session that still replies no longer reads `working` (sweep/classify.py:344-349).
- A-003 (Tasks 5 to 9 are correct): ACCEPT, checked against the code.
  - Task 5: both functions and their callers are as named (sweep/report.py:206, 355).
  - Task 6: the rule fixes the loss. Add "when the live baseline has that row, else keep the snapshot record" (coord_watch/pending.py:254-293).
  - Task 7: the reason string exists (sweep/commands.py:437).
  - Task 8: both places exist (coord_watch/changes.py:23, 453).
  - Task 9: the date and the pointer target are right.

## New, missed by both cards
- **N1, Medium.** The 45-minute silent rule is also written in docs/user-guide/commands.md:919 and src/superclaude/commands/sweep.md:16. Task 4 updates only the orchestrator-mode guide, so both become false. Fix: add both files to Task 4 and run `make sync-dev`.
- **N2, Note.** "Objective starts with `COORD-`" also matches other projects' coordinator Runs (the local Run ledger holds a `COORD-Coder:` one), so it can be read before this project's. Fix: use the exact repo-name match at asks/relay.py:338-345.
