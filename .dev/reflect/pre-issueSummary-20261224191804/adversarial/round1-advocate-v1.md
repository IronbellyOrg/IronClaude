# Round 1: advocate for card 1 (analyzer)

Position: FAIL stands. Card 1's core (idle-Run rule and early "waiting" claim both have holes) holds in code, but A2, A3, A7 and A9 were graded too high and the A5 fix was incomplete.

## Steelman of card 2 (qa)
It has one blocker, the best-evidenced and most frequent one (jobs started before the cut), with a fix that fails safe (no early claim unless the log can prove nothing is pending). It caught a source requirement card 1 missed (closing note) and the guide nobody owns, and it adds no speculative finding.

Paths below: `src/superclaude/cli/` unless they start with `tests/` or `docs/`. "plan" is the task file. Everything was checked by reading; no tests were run.

## Findings
- A1 CONFIRMED. Blocking (Decision). Evidence: plan:32,34; `coord_watch/changes.py:460-467`. The captured worker list is newest first, and its newest Dispatch did not finish last (`tests/sweep/fixtures/captured-worker-show-*.json`), so the first row is not the newest change the source asks about (source.md:72). Needs a worker running more than 2 days past the newest one.
  Fix: before calling a Run idle, `stat` the transcripts in its rows' worktree folders (no Orca call); any write within `RUN_IDLE_DAYS` means not idle.
- A2 PARTLY. Medium (was Blocking). Evidence: contracts are read per Orca row (`sweep/probes.py:2959`), frozen marks come from rows (`sweep/classify.py:1285-1291`). But source.md:72 allows "leave out" and plan:43 documents that rows go.
  Fix: the docs line also says open blocked questions and frozen marks of an idle Run drop.
- A3 PARTLY. Medium (was Blocking). Evidence: plan:32 "A failed read ... means not idle"; `changes.py:371-375` announces returning finished or stalled rows at once. A new Dispatch reviving rows is expected. "Keep the idle set" is impossible: the sweep holds no state.
  Fix: a failed idle read adds an unscanned `orca worker-list <run> ...` source and no rows, so the watcher removes and adds nothing (`changes.py:443-446`).
- A4 CONFIRMED. Blocking (Safety). Evidence: plan:32 reads "the first row"; only in-scope rows may be shown (`sweep/probes.py:2169`, `:2229-2231`; `tests/sweep/test_project_scope.py:260-266`).
  Fix: newest row among `admitted`; test a foreign first row and assert no `worker-show` for it.
- A5 CONFIRMED. Blocking (Decision). Evidence: plan:64 vs plan:21 and source.md:80. Real transcripts record Monitors with `"persistent":false`.
  Fix (corrected): count every Monitor. Its expiry notice is `<event>[Monitor expired after ...]` with no `status`, so end it on that event, a `status`, a `TaskStop`, or its `timeoutMs` having passed.
- A6 / Q1 CONFIRMED. Blocking (Decision). Evidence: plan:67 accepts it, but plan:21 and source.md:80 forbid it, so the plan cannot accept it for itself. Worse than stated: the read can be only 1 MiB, stopping at the first chunk with a person's reply (`sweep/probes.py:1154,1174-1175`).
  Fix (merge both): only for a row that otherwise qualifies, byte-search the skipped part for job start and end markers; if it cannot be finished in budget, keep today's 45-minute rule. Test a job started before the cut.
- A7 REFUTED as a blocker. Note. Evidence: "helpers" means in-session helper logs (`sweep/probes.py:1179-1183`; plan:78). Workers launching workers is banned (WC-13) and already flagged (`sweep/classify.py:642-643`). Optional: no early claim when another row names this Dispatch as `parent`.
- A8 CONFIRMED. Medium. Evidence: `sweep/classify.py:498-502` (no status word maps to `stopped`), `:652-658`. Fix as card 1, plus a test with a stopped worker's blocked kept copy.
- A9 PARTLY. Note (was Medium). plan:83-84 already require settled workers to be classed as before; margin and window are at `sweep/classify.py:433-438`.
- A10 CONFIRMED. Note. `sweep/commands.py:558` is `_build_context`; plan:37 drops the underscore.
- Q2 CONFIRMED. Medium. source.md:80 requires the closing-note sentence; no plan line does (plan:78-85). "Missing" is arguable, but the note is written at closeout. Fix: one acceptance line in Task 4.
- Q3 CONFIRMED, raise to Medium. `docs/developer-guide/sweep-engine.md:66` says a Run with a live worktree or added by the hook stays; the idle rule can now drop its rows. Fix: Task 1 updates that bullet.

## New defects
- N1. Blocking (Decision). Dropped idle rows come back as `transcript:` rows. All transcripts of listed worktrees are still read (`sweep/probes.py:2682-2684`, `:3076-3097`); each unjoined one becomes a row (`sweep/classify.py:1252-1256`). With any other Dispatch row present its origin is unknown (`:48`, `:1049`, `:1069-1072`), so it is "could not determine", which the watcher announces after 10 minutes (`coord_watch/changes.py:378-379,394-398`). This breaks plan:41 "no row" and the "no longer listed" docs line. Fix: skip unjoined transcripts whose folder belongs only to dropped rows (never the root checkout); test with real transcript files. The 7-day cutoff may already do this; a 2-day rule widens it.
- N2. Medium. A background agent resumed with `SendMessage` is not counted: its result carries `resumedAgentId` and no `backgroundTaskId` (seen in local transcripts), and its first launch already has a finished notice. plan:63 and the helper-log check (plan:78) cover only part. Fix: count a resume as a new pending job.

## Concessions
A2, A3, A7, A9 over-graded. A5 fix would have left expired Monitors pending for good. Card 1's A6 fix alone does not fail safe. Card 1 missed Q2 and Q3.

## Shared assumptions
- A-001 REJECT: the log as the plan reads it misses jobs before the cut, non-persistent Monitors and resumed agents.
- A-002 QUALIFY: beyond A8 I found no harmful user of "settled"; the contract check ignores `stopped` (`sweep/classify.py:200`).
- A-003 QUALIFY: spot-checked Tasks 5, 6 and 8 against the code and found no defect, and Task 7's lock message exists (`sweep/commands.py:437`); Task 9 not checked, nothing run.
