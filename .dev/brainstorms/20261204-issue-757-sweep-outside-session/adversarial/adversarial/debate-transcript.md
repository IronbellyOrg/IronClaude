# Adversarial Debate Transcript

The full text of every round is kept in `rounds/`; this file is the assembled record: metadata, round index, per-point scoring matrix and convergence assessment. Variants are blind labels A, B, C (A = `variant-1-*`, B = `variant-2-*`, C = `variant-3-*`).

## Metadata

- Depth: deep
- Rounds completed: Round 1 (parallel statements), Round 2 (sequential rebuttals A, B, C), Round 2.5 (invariant probe, one independent fault-finder), Round 3 (final arguments A, B, C, run because the invariant gate blocked convergence)
- Convergence achieved: 1.00 by the skill metric (majority counts as agreed, 31 of 31); strict unanimity 30 of 31 (0.97) after Round 3 (X-004 is the one point with a standing dissent)
- Convergence threshold: 0.75
- Focus areas: all
- Advocate count: 3 (one per variant; model identity hidden; blind copies in `blind/`)
- Taxonomy coverage: L1 (S-004), L2 and L3 all covered in every round; no forced round needed
- Orchestrator fact checks recorded in `diff-analysis.md` (sized read budget, allowlists, helper functions)

## Round 1: Advocate Statements

Full text: `rounds/round-1-advocate-A.md`, `rounds/round-1-advocate-B.md`, `rounds/round-1-advocate-C.md`. Orchestrator tally and per-point agreement: `rounds/round-1-tally.md` (16 of 31 unanimous, 31 of 31 majority).

Main moves in Round 1:
- All three advocates checked the repo and agreed X-007: the sweep's `worker-show` read allowance is already sized from the worker count (`Budget(shows=None)`, issue 766); two variants cited a stale 50-read cap.
- A conceded that its whole-paragraph identical-text test would fail (the two WC-16 paragraphs already differ), that its 55-minute health limit is too loose for a 5-minute tick, and that its silent re-baseline can hide a completion.
- B conceded that its primary sender (no `--from`) is unmeasured, that its WC-16 replacement left contradicting sentences, and that its cold-cache cost claim is contradicted by a measurement.
- C conceded the stale budget fact, that "no quiet-tick report" breaks the ask coverage check (which reads the report), and that a timeout without a heartbeat pass would hide stalls.
- Shared assumptions: A-001 QUALIFY x3, A-002 QUALIFY x2 and REJECT x1, A-003 QUALIFY x3, A-004 QUALIFY x2 and REJECT-except-one-caller x1.

## Round 2: Rebuttals

Full text: `rounds/round-2-advocate-A.md`, `-B.md`, `-C.md`. Consensus summary written by the orchestrator: `rounds/round-2-consensus.md`.

Main moves in Round 2 (clusters K1 to K7 in `rounds/round-1-tally.md`):
- K1 scheduler: converged on "a live gate picks": LC1 (send from a real precheck) and a timing run decide between hosting the change check in the ask-net precheck and a cron line; ask net stays installed and unchanged in Phase A. C dropped its replace-the-net start; A dropped its objection that a side-effect send breaks the exit code.
- K2 pending events: converged on one persisted pending slot written before the first send, with `supersedes` and `duplicate_possible`; C dropped its ordered queue but kept retained obligations and received-versus-handled.
- K3 quiet-tick report: A and B read the goal as "no new coordinator-facing output" and ask the owner to confirm; C's literal-reading dissent stood.
- K4 input: new package without a detector interface; input follows the scheduler; no watcher-owned fallback sweep (B's finding D3: a fallback either moves `latest.json` or leaves untrimmed reports).
- K5 cadence: waits 3 and 45 minutes as approved; 5-minute tick and 15-minute watcher health are proposals needing the owner's chat confirmation and a T3 re-run.
- K6 marker: `[SWEEP-CHANGE]` first-line marker, C's id inputs, asks stay separate `[ASK-RELAY]` messages.
- K7 contract text: rewrite the trigger sentences, keep the 5-minute throttle, never call the outside job "The sweep", sentence-level parity tests.
- New defects found and confirmed: net sweep not pinned to one Run (N1), dropped throttle (N2), "The sweep" naming (N3), throttled wake waits 45 minutes (N4), cron output lost (N6), terminal asks wake twice (D1), row ids are not decision ids (D2), watcher fallback is a second producer (D3), missed prior art for merged-PR reads and model-free prechecks (D4), receiver crash between note and action (C-N1), two ticks reading one observation (C-N2), the shipped relay never makes a delivered ask due again (C-N3).

## Round 2.5: Invariant Probe

Full text: `invariant-probe.md` (26 findings, 22 UNADDRESSED of which 8 HIGH, plus a Round 3 resolution section). Gate result before Round 3: CONVERGENCE BLOCKED by INV-001, 002, 007, 014, 016, 019, 020, 023. Sufficiency challenge: the claim "no model turn on an unchanged tick" fails in every busy hour; "exactly one wake per change" is false as worded; the owner's additions are only partly met in Phase A.

## Round 3: Final Arguments

Full text: `rounds/round-3-advocate-A.md`, `-B.md`, `-C.md`. All three advocates accepted or amended each HIGH proposal and the wording converged (see the resolution table in `invariant-probe.md`). Dissents at the end of Round 3: C-006 withdrawn by C (A conceded in its own Round 3); A-002 withdrawn by C (all use "row ids may churn and are not decision ids"); X-004 stands for C until the owner answers in chat.

## Scoring Matrix

Winner = the approach the merged spec takes. HYBRID names the sources. Confidence reflects the margin and the checks done (CODE-VERIFIED = read in the repo by an advocate).

| Diff Point | Winner | Confidence | Evidence Summary |
|---|---|---|---|
| S-001 | B | 90% | Evidence table with a status per claim caught the stale budget fact; all three adopt it |
| S-002 | HYBRID A+C | 80% | New package and command, no detector interface until a second check exists; B conceded |
| S-003 | HYBRID A+B | 90% | A's exact texts, B's edit set, sentence-level tests; A conceded whole-paragraph test fails (CODE-VERIFIED) |
| S-004 | HYBRID B+C+A | 90% | Sections are complementary and unconflicted |
| C-001 | HYBRID B+A | 70% | Live gate (LC1 plus timing run) picks precheck-hosted or cron; cron with `--from` is the measured fallback |
| C-002 | HYBRID B+A | 75% | In-memory payload when the precheck hosts; pinned `latest.json` when cron hosts; own baseline file with C's recovery rules |
| C-003 | A+C | 95% | Always `--from` the recorded handle (cron 3/3 measured, 6/6 refused without); receiver trusts payload fields never the sender |
| C-004 | B | 90% | Three phases in one issue; neither allowlist reads GitHub (CODE-VERIFIED); merged-PR kinds reserved |
| C-005 | B with C's process | 85% | 3 and 45 min waits as approved, 15-min health a proposal after owner confirm and a 5-minute T3 re-run; `status` uses 55 until then |
| C-006 | B | 85% | One producer; the watcher never sweeps; unusable input counts toward health (A and C converged) |
| C-007 | B | 95% | Sized read budget (CODE-VERIFIED); complete / partial / could_not_read outcomes; carry forward on partial |
| C-008 | HYBRID A+C | 90% | Positives at once; class change and disappearance after 2 distinct per-row observations at least 4 minutes apart |
| C-009 | HYBRID A+B+C | 90% | `[SWEEP-CHANGE]` first line; C's scoped id inputs; asks stay `[ASK-RELAY]` |
| C-010 | HYBRID A+C | 85% | One pending slot, persisted before first send; supersede with flags; retained obligations (C) |
| C-011 | A+B | 90% | Ask precheck exit code unchanged; own codes for the command |
| C-012 | HYBRID A+B+C | 80% | `status` on start, wake, timeout; independent alarm is an owner-gated open item |
| C-013 | B | 95% | Heartbeat pass bounded 5 minutes; change read not throttled; throttled pass re-arms; due-deadline timeouts run whatever the worker state |
| C-014 | C | 95% | Missing state needs `bind`; invalid state kept; explicit `recover` with epoch; fsync file and directory |
| C-015 | B | 95% | "What this design does NOT save" with numbers; cold-cache claim marked UNVERIFIED |
| X-001 | HYBRID B+A | 70% | Same as C-001 |
| X-002 | A+B | 85% | Ask net is kept; retiring its paid schedule is gated on a tested handover and the owner |
| X-003 | B with C's process | 85% | 25/55 were sized for a self-sweeping watchman; replace only after the owner confirms in chat |
| X-004 | B (majority) | 70% | Phase A is not called literal compliance; owner must choose in chat; C dissent stands (see assessment) |
| X-005 | HYBRID A+C | 85% | Same as C-010 |
| X-006 | B | 95% | Same as C-013 |
| X-007 | B | 100% | `Budget(shows=None)` is the default (CODE-VERIFIED by orchestrator and three advocates) |
| X-008 | B | 80% | A guarded side-effect send is possible; moot if cron hosts it |
| A-001 | QUALIFY | 95% | Savings claimed for idle hours only; busy hours keep about 20 turns an hour; measure wakes per hour |
| A-002 | QUALIFY | 85% | Row ids may churn and are not decision ids; new rows and decisions primary |
| A-003 | QUALIFY | 95% | Persistence of the chosen scheduler is a release gate with a restart test |
| A-004 | QUALIFY | 90% | Pin scope, Run, window, schema; a mismatch is `input_unusable` or `run_mismatch`, never a change |

## Convergence Assessment

- Points resolved: 31 of 31 with a majority; 30 of 31 unanimous
- Alignment: 100% (skill metric), 97% strict
- Threshold: 75%
- Gates: taxonomy coverage passed (L1, L2, L3 all covered); invariant gate blocked after Round 2.5 (8 HIGH UNADDRESSED) and cleared after Round 3 (all 8 have an agreed wording; open items are live checks, not undecided design)
- Status: CONVERGED
- Unresolved points: X-004 (whether the ask net's per-tick report may stand under the brief's "no new report file"): an owner decision, recorded in the merged spec as an open question with both options
- Residual unverified items carried into the merged spec as gates: sender identity from a real precheck (LC1), precheck timing, 45-minute wait feasibility, recurring-prompt retirement, N1 Run count, scheduler persistence across restart, coordinator handling of the new message
