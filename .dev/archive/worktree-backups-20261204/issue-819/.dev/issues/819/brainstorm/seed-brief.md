---
topic: "Issue watcher W11: one retry of an unknown launch outcome through Orca's operation id (FU-8, owner question Q2)"
domain: code
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-02T05:25:00+00:00
---

# Seed Brief: issue-watcher-w11-unknown-launch-retry

## Problem Statement

The issue watcher launches one claim session per approved issue with `orca agent launch`. When Orca's reply is lost, `launch.outcome_of` returns `unknown` and `cycle._launch` stores the entry as `unknown` (`launch_unknown`, exit 7). Nothing retries. `status` prints the full retry command (`launch.retry_argv`, with `--retry-launch <id>` before `--json`) and a person runs it. Issue 819 (W11 of umbrella 717) asks the watcher to make that one retry itself, so exactly one session exists and the entry ends `claimed` or `failed`. The watcher's promise "never relaunches" (FR-021, design NG-5 and AC-9 "no automatic retry") must stay true.

## Known Context

- Verified in source: `launch.py:168-182` (`retry_argv`), `launch.py:76-85` (`OPERATION_ID_PATHS`, `OP_UNKNOWN_TEXT`, both marked PROPOSAL, UNVERIFIED), `cycle.py:1352-1366` (launch call and `mark_unknown`), `cycle.py:1634-1651` (only caller of `retry_argv`, in `status_report`), `record.py:634-652` (`mark_unknown`: `pending` to `unknown`, T-6).
- Entry states: `unknown` leaves only through `claimed` (a claim marker comment found by a later cycle, T-10) or `reset N --forfeit-guarantee` (T-13). The store records `launch_cwd` and the day-cap counts one launch (`launches` = 1).
- Orca 1.4.245 help (quoted in design lines 107 and 632, not re-run here): retry means re-issue "the same command from the same directory on the same host with --retry-launch <operationId>"; the id comes "from the error" when a reply is lost.
- The live test (FU-1) has never run: no `docs/designs/issue-watcher-live-test.md` exists. The retry flag's behaviour for an id Orca does not know, and whether a retry can start a second session, are UNVERIFIED (setup runbook 11.4).
- Q2 (design line 873) has no recorded owner answer. Per the owner's rule, approvals are given in chat or a dashboard, never in files.
- Enrichment: this session could not run `orca agent launch --help` (blocked by the launch-level guard), so the Orca flag text above is the design's quotation of it.

## Constraints

- No second session, ever: the retry must be safe when the first launch in fact succeeded.
- At most one retry per entry; after it the entry ends `claimed`, `failed` or stays reported, never loops.
- Same command, same directory, same host as the original launch (`launch_cwd` is stored).
- The retry id must pass `OPERATION_ID_PATTERN`; the prompt must still pass `PROMPT_PATTERN`; no new text reaches `--prompt`.
- The build waits on FU-1 (real argv and reply shapes) and on the owner's Q2 answer; both are outside this session.
- Changing NG-5, AC-9, FR-015 and the runbook (11.4, FU-8 lines) is part of the work, with the owner's approval.
- 120 s launch timeout and the 240 s cycle deadline still bound a cycle; a retry must fit or wait for the next cycle.
- Stage is spec: this run produces a brainstorm and a design, no code, no live Orca call.

## Success Criteria

- A written design states where the retry runs (same cycle, or next cycle), how the record remembers that the one retry was spent, and what each Orca reply to the retry does to the entry.
- Every UNVERIFIED Orca fact the design relies on is listed with the live-test step that settles it, and the design says what happens if the answer is the unfavourable one.
- Q2 is stated as one plain question with an answer line per option and a recommendation; nothing is assumed answered.
- The test plan names the cases: first reply lost then retry succeeds; retry also lost; retry reports an unknown id; the first launch had really succeeded (claim marker already present).

## Open Questions

- Q2: which retry form does the owner accept: the full original argv plus `--retry-launch <id>` (design C20, what `status` prints today), or FR-015's short form?
- Does Orca's `--retry-launch` guarantee no second session when the first one did start? Only the live lost-reply test (FU-1) can show it.
- Where does the operation id sit in the real error JSON (stdout or stderr, which key)? Today `OPERATION_ID_PATHS` is a guess.
- If the lost reply carried no id (`operation_id` is null), is there any safe retry, or does the entry stay `unknown` for a person?
- Retry inside the same cycle or in the next one? A next-cycle retry first re-checks the claim marker, which is the cheaper proof that no session exists.

## Enrichment Context

Full text: `.dev/issues/819/brainstorm/enrichment/codebase-context.md` (codebase scan: one Augment search plus direct reads; Orca facts come from reading Orca's installed JavaScript, never from a run, so they are UNVERIFIED until the live test).

- Orca makes the operation id itself before the call (`^\d{13}-[0-9a-f]{32}$`) and sends it as a replayable launch. A lost reply throws `agent_session_operation_unknown` with `data.operationId`, `data.retrySafe` (true when an id exists) and a `recoveryCommand`. Orca's own text: never retry as a fresh launch; a replay refused as unknown or expired means "inspect, do not relaunch".
- Replay window: about 48 hours (new ids 24 h, replay 2 x 24 h + 5 min).
- Likely real reply paths are `result.operationId` on success and `error.data.operationId` on the lost-reply error, both camelCase, on stdout with `--json`. The watcher's `OPERATION_ID_PATHS` expects `receipt.operation_id` and `error.operation_id`. If the live test confirms the difference, every real launch is recorded `unknown` today. With the paths as they are, the stored id is null and an automatic retry would never fire; the real danger is a partial fix that finds the id but still misreads the success shape, so every successful launch would become a retry candidate. The path fix must come first. [Corrected 2026-12-02 after the debate: this brief first said "the retry would fire on every launch".]
- The id-path mismatch is therefore a prerequisite of W11, not one of its options.
