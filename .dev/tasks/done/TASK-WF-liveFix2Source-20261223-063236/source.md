# Issue 1599, third change: judge a worker by its session log, and report a silent live worker

Source: the coordinator's message of 2026-12-23, `.dev/issues/1599/live-check-after-1679.md`, and the diagnosis
`.dev/troubleshoot/bug-live-sweep-progress-and-settled-20261223053456/REPORT.md` (read it first).
Base: `ironbelly/issue-1599` at `integration` a45145c16. One pull request into `integration`, `Refs` issue 1599 (not a closing line).

## What must be true afterwards (the coordinator's words)

"a session whose transcript advances counts as working whatever its Dispatch says, and one that is live but silent past
the limit must be reported as such, because that is the case this issue is about. Use a captured copy of the live rows as
a test fixture, so the next live check cannot surprise us." "Full suite in CI only, not locally."

## Diagnosis (two causes)

1. `classify.py:400` lets only an unsettled Dispatch be "working"; `classify.py:1019` gives progress only to a running row.
2. `commands.py:661` takes "now" before collection, so a record written during the scan is "in the future"
   (`classify.py:564`, `:1022`) and that row loses its progress value.

At the saved sweep, 12 sessions had an assistant record within 5.4 minutes; one row read "working".
Orca called sessions that were writing "live", "exited" and "unverifiable", so its liveness word cannot gate "working".

## Requirements

R1 Clock. In `classify_all`, every comparison of a record time with "now" uses the later of `ctx.now` and
`inp.collected_end`. The window, `observed_at` and `SweepResult.context` are unchanged.

R2 Reply time. `TranscriptTail` gets the time of the last record of type `assistant` (WORKER-CONTRACT.md:96: user, queue
and system records do not count) and the newest modification time of the session's helper logs
`<project folder>/<session id>/subagents/*.jsonl` (stat only, never read). "Last reply" below is the later of the two.
A cut tail with no assistant record gives no reply time.

R3 Working from the log. A row is `working` when its joined transcript is readable and its last reply is at most
`QUIET_AFTER_S` old, whatever the Dispatch outcome or Orca's liveness verdict, with these limits:
- a settled Orca row needs a reply more than 60 s after the Dispatch close (`EXIT_CONTRADICTION_MARGIN`), so a worker
  that has just finished is not working;
- a row with no Orca row needs `person_started` not True (a person's session keeps its class);
- the waiting rules (blocked contract, waiting signal, terminal ask), the stall and fenced rules keep priority;
- the new rule runs before `finished`;
- a kept contract copy that disagrees with Orca no longer forces such a row to `could not determine`;
- a doubtful transcript join still does (the row cannot be attributed).
The evidence names the reply time, never an age.

R4 Live but silent. A ninth class `live but silent`, appended last to `CLASSES`, for an Orca row with a readable joined
transcript whose last reply (or, with none, the Dispatch start) is older than `QUIET_AFTER_S`, when one holds:
- the Dispatch is unsettled and Orca says `live`;
- the Dispatch is settled, the session replied more than 60 s after the close, and that reply is inside the window;
- the Dispatch is settled, Orca says `live`, and the `finished` rule does not match.
The rule runs after the waiting rules and before the `working` rules. It asks for inspection and never says stalled.
The report shows it: the class counts, the session table, "Next inspection" text (no stop, retry, release, merge or
remove wording) and the shift brief's list of sessions to look at.

R5 Progress on the row. `advancing` for a `working` row with a fresh reply (settled and no-Orca rows included),
`quiet` for `live but silent` and for a running row already quiet today, else `unknown`. Progress is measured from the
reply time. Add `rows[].detail.dimensions.progress` to `WATCH_CONSUMED_FIELDS` so a change of it publishes a report.

R6 Watcher. `live but silent` joins `WAKE_NOW_CLASSES`. A change on a transcript row or a settled row that only moves
between `working` and `could not determine` is taken into the baseline without a wake (the coordinator's own session
is such a row, and would otherwise wake itself); so is `live but silent` back to `working`. Every other change wakes as
today. Correct the comment at `coord_watch/observation.py` about a live worker having no settled outcome.

R7 Fixture from the live rows. `tests/sweep/fixtures/live-20261223/` holds the captured rows: the fields
`parse_worker_show` reads from `worker-show --full` replies of the ten Dispatches below, plus the record times in
`.dev/issues/1599/live/session-times-20261223-053238.json`, plus the pane-moved and coordinator transcript rows.
Scrub: no task text, message text, user names or paths outside an invented root. The replies are captured by the
coordinator into `.dev/issues/1599/live/rows/<dispatch>.json` (a worker's guard refuses the call). Without them the
implement step stops and reports blocked; it never invents a reply.
Dispatches: ctx_ba5b603a7377 ctx_619c7b4324b1 ctx_85a9c198ade7 ctx_5030c27893af ctx_fbc54b16e216 ctx_1a34e02ad310
ctx_eb2b6f03ca61 ctx_addfe297e8ef ctx_d13c6c957047 ctx_932c0a5c01b3.
A test runs collection parsing and classification on the fixture with the saved clock times and asserts each row's
class and progress, and a second one with a reply moved past the limit asserts `live but silent`. Both fail first.

R8 Docs and pins. `docs/user-guide/orchestrator-mode.md` (lines 65, 74), `docs/user-guide/commands.md` (lines 910, 918),
`docs/user-guide/flags.md` where it counts classes, the sweep command and skill where they name classes, then
`make sync-dev`, `make verify-sync`, `make check-plugin-mirror`. Pins to move: `tests/sweep/test_classify.py`
(rule names, the class unpack, the exited-but-writing case, the progress cases), `tests/sweep/test_report.py`,
`tests/sweep/test_watch_contract.py`, `tests/coord_watch/`.

## Constraints

- Run only `uv run pytest tests/sweep tests/coord_watch tests/observe` and `make lint`. Never the whole suite; CI runs it.
- The classifier reads no clock and no file: every value arrives in its input.
- Read-only sweep: no new Orca verb.
- Never stage `.claude/` or `.dev/issues/`.

## Known limits to state in the pull request

A silent session with no Orca row, a doubtful join, or an unsettled row Orca does not call live is not reported silent.
A command running longer than the limit writes no reply and reads `live but silent`: that is a prompt to look.
A follow-up Dispatch in a reused terminal shows as `working` on the earlier Dispatch's row.
The first scan after the change may announce several silent rows at once.

## Review findings this plan must fix

The first plan was reviewed and rejected. These requirements amend the text above where they differ.

- Rows: both fixture tests assert a class and progress for all twelve rows; the silent test states the 60 second margin, the window and the contract exception (MV-01, MV-02).
- Counts: `docs/user-guide/flags.md:308` says "8 classes" and changes too (MV-03).
- Pull request: its body states every known limit, and a task checks that text (MV-04).
- Forcing (amends R3): an unreadable contract source, or a transcript changed while being read with a usable tail, does not force a replying or silent row to `could not determine`. Only a doubtful join, a duplicated Dispatch and an unreadable transcript do (MV-05).
- Close time (amends R3): a settled row without a known close time is not working from its log (MV-06).
- Wake (amends R6): a wake is suppressed only when the changed fields are within class, rule and progress (MV-07), and, for an Orca row, only when it was already settled at the stored record, so a running worker that ends with no readable result still wakes (INV-001).
- Rule name: a flip of Orca's verdict on a replying row must not change the rule name, so it causes no wake (MV-08).
- Checks: a task requires `make lint` and `uv run pytest tests/sweep tests/coord_watch tests/observe` to pass (MV-09).

Weaknesses the new plan must not repeat: a reply stamped after the comparison time counts as working (MV-10); the missing `make check-plugin-mirror` target is dropped silently (MV-11); a silent row leaving the window wakes again without being listed as a limit (MV-12).

## Revision 1

- Replaces package: TASK-WF-liveFix2Source-20261223-061610 (archived under .dev/tasks/archive/TASK-WF-liveFix2Source-20261223-061610/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1599/.dev/reflect/pre-liveFix2Source-20261223061610/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
