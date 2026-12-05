# Round 2: Advocate C, backend lens, rebuttals

Blind debate, sequential Round 2. Variants are named only A, B and C. Citations use headings or quoted phrases, never line numbers. CODE-VERIFIED means I read the source in this round; proposed fixes and deductions are labelled separately.

## 1. Responses to criticisms

### Evidence names and scope

The following names refer to these full paths. Later citations give their headings or quoted phrases, not line numbers.

- Brief: `/home/coder/workspaces/worktrees/IronClaude/issue-757/.dev/brainstorms/20261204-issue-757-sweep-outside-session/seed-brief.md`.
- Contract: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/core/WORKER-CONTRACT.md`.
- Design document: `/home/coder/workspaces/worktrees/IronClaude/issue-757/docs/designs/orchestrator-mode.md`.
- Relay: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/asks/relay.py`.
- Ask store: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/asks/store.py`.
- Ask scheduler: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/asks/net.py`.
- Sweep command: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/sweep/commands.py`.
- Probe code: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/sweep/probes.py`.
- Report code: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/sweep/report.py`.
- Ledger helper: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/sweep/ledger.py`.
- Results: `/home/coder/workspaces/worktrees/IronClaude/issue-757/.dev/issues/757/worker-brainstorm/risk-tests/results.md`.
- Decisions: `/home/coder/workspaces/worktrees/IronClaude/issue-757/.dev/issues/757/worker-brainstorm/risk-tests/DECISIONS-2.md`.

### Criticisms of C from both Round 1 advocates

**1. Stale fixed-show budget and limits described as new. CONCEDED.** This answers A's C-1 and B's C-3/C-7. CODE-VERIFIED: Probe code, `Budget`, already defaults to `shows=None`, `total_s=90.0` and `per_call_s=10.0`; `share_shows()` sizes the show allowance from demand. C's old fifty-show measurement is historical, not the current limit. Keep large-Run coverage tests for time/page cuts, reuse existing collection limits, and add bounds only for reads outside that collector. A rollout gate must test present coverage, not require a cap increase already shipped.

**2. Quiet ticks without reports break ask coverage. CONCEDED dependency, COUNTERED conclusion.** This answers A's C-2, B's C-2, A-R2 K3 and B-R2 K3. CODE-VERIFIED: Relay, `coverage_unknown()`, reads the report and returns unknown when it cannot; the report text also contains the cut-tail warning. C omitted that consumer from its collection/publication split. It must migrate coverage to structured data before any caller stops publishing. That dependency makes C incomplete, not impossible: changing the coverage consumer and preserving default publication for old callers is ordinary phased work. Neither rival supplies evidence that the explicit Brief success criterion, "no new report file", was withdrawn. K3 gives the bounded migration rather than calling non-compliance a different reading.

**3. Timeout wording hides stalls. CONCEDED.** This answers A's C-3 and B's C-1. CODE-VERIFIED: Contract, "The sweep.", updates heartbeat records and triggers a probe after ten minutes without semantic change. C's "does not force another full sweep" must refer only to duplicate report collection, never the timed heartbeat work. Adopt B's busy-worker/lapsed-net timeout rule, A's retained five-minute heartbeat bound, and B-R2's immediate change-state read. No savings claim may assume time-only supervision disappears.

**4. Replacing the ask net widens the S14 risk. CONCEDED rollout risk, PARTLY COUNTERED scope argument.** This answers A's C-4, B's C-4 and both Round 2 K1 resolutions. The shipped channel deserves a protected migration, not a simultaneous rewrite and cutover. Keep it active through the first phase, reuse ask IDs, receipts and formatting, and cut over only after owner-visible deadlines, degraded coverage, re-reporting, restart and rollback tests pass. I withdraw immediate retirement as the starting architecture. I still prefer gated retirement within the complete design, rather than a mandatory separate issue: retaining a paid relay and two collections on ask ticks is a known residual cost, not a demonstrated requirement. The Brief says deploy the merged ask net, not explicitly retire it, so retirement remains a proposed owner-approved change, not implied permission.

**5. Nested asks do not satisfy first-line recognition and report paths can set S9. CONCEDED.** This answers A's C-5, A's strength 7, B's C-4 and both Round 2 K6 resolutions. CODE-VERIFIED: Contract, "Per type", recognizes an ask only when the first body line starts `[ASK-RELAY]`; other report-path statuses can set S9. Drop C's bundled ask envelope. General wakes use `[SWEEP-CHANGE]`; asks remain separate `[ASK-RELAY] <ask id>` messages even after a model-free handover. Place the change handler before generic ack/S9 handling, remove report paths from the body, and keep scoped epoch/sequence IDs. Retirement does not logically require nested asks.

**6. Five-minute busy waits contradict the recorded three-minute answer. CONCEDED.** This answers A's C-6, B's C-5 and both Round 2 K5 resolutions. Decisions, "Decisions received" and "Owner answers, round 3", records 3/45 waits and 25/55 watcher settings. C's S14 argument only rules out a 25-minute replacement ask collector, not a separate slower general detector while five-minute asks continue. Preserve the approved waits; treat a five-minute general tick and fifteen-minute general health limit as explicit replacement proposals requiring confirmation and a fresh T3 test. The independent ten-minute complete-ask-coverage clock stays separate.

**7. Design heading left unverified, and exact edits missing. CONCEDED.** This answers A's C-7 and B's C-8. CODE-VERIFIED: Design document, "WC-16 and the never-as-worker list" contains "WC-16. Coordinator loop". C had enough permitted evidence to locate it. Adopt A's exact edit set, B's additional trigger/timeout edits, and sentence-level parity tests, not whole-paragraph identity. The paragraphs already differ beyond scheduler wording. None of these edits is performed by this debate.

**8. Independent health reader has no deployable destination. CONCEDED release blocker, COUNTERED dismissal of the need.** This answers A's C-8 and B's C-6. A callback through Orca is not an outside alarm when Orca itself fails, and a coordinator asleep for 45 minutes is not a fifteen-minute detector. C correctly calls the independent channel unverified but does not finish its contract. Make destination, independent scheduler, retained alarm state and stale/recovered tests an explicit activation gate. Do not silently add a third job with no destination or pretend an exit code reaches a person. Until that gate passes, state plainly that only next-wake failure discovery is provided.

**9. Ordered queue, many verbs/codes and storage bounds are too much. PARTLY CONCEDED.** This answers A's C-9 and B's C-6, reinforced by both Round 2 K2 resolutions. A general-state wake whose receiver re-reads current evidence does not need a hundred historical snapshots. I withdraw that queue as the general default and keep one durable pending record, explicit recovery, scoped IDs and bounded state. C's exit table is a proposed standalone-command interface, not nine new operating processes, but the merged specification can state named outcomes and map only those needed by the chosen wrapper. A/B's new pre-send persistence and atomic baseline/pending write are genuine improvements over their Round 1 designs. Their further assertion that overlap can "never" repeat an action is not proved by run-notes keyed by message ID; K2 and new defect C-N1 narrow it.

### Further criticisms and corrections raised in Round 2

**A-R2 K1 and B-R2 K1: precheck sends are possible and measurable. ACCEPTED.** C's rejection of the precheck from nonzero exit behavior alone was too strong. An asks-only return code can coexist with a guarded change-send side effect. I accept B's pre-hookup sender/timing gates and A's measured cron fallback for the first phase; the send must use the recorded explicit sender in either case. Passing a sender test does not prove a whole replacement ask path or an independent alarm works.

**A-R2 K2 and B-R2 K2: `supersedes` bounds the overlap problem. PARTLY ACCEPTED.** The flags explain uncertainty; they do not make a different message ID the same semantic action or guarantee delivery of an observed change that later reverses. General-state coalescing is acceptable only with current-state revalidation, durable receiver progress and retained positive decision/result obligations. I no longer demand total order for all snapshots, but I do not accept event-ID-only dedupe as an exactly-once action guarantee.

**A-R2 K4 and B-R2 K4: shared snapshots are comparable after profile checks. ACCEPTED with one extra constraint.** The Sweep command constructs `Budget()` without a budget option, so my earlier collection-profile caution must not imply different CLI callers can choose arbitrary show caps. Pin root, Run, window and schema; reject scope mismatch as unusable input, not net lapse. Also distinguish a new observation from a repeated read of the same file before counting hysteresis, as explained in C-N2. In-process input is preferable when the scheduler gate permits it.

**A-R2 K3 and B-R2 D3: a watcher fallback sweep violates one-producer and quiet-report claims. CONFIRMED.** An unusable shared input should produce owned health state, not a second publisher or a false `net_lapsed`. B's no-fallback refinement is better for the interim architecture. It still does not make the ask producer's quiet reports vanish.

**A-R2 N1 to N6 and B-R2 D1 to D5.** Each is checked individually in section 4. Their strongest points are the unpinned Run, actual decision identity, and dropped heartbeat throttle. Payload visibility needs a narrower claim than A made.

**C's own Round 1 unfinished details remain concessions, not hidden assumptions.** Per-source positive facts may advance on partial scans while missing-source values carry forward; complete coverage is required only for absence inference. With the ordered general queue removed, use separate urgent ask sends, a fixed Run across sender rebinds, a new generation for future envelopes, and transport routing separate from an immutable pending payload; never silently discard old pending work. Pending evidence is self-contained or protected from history trimming, and current evidence is re-read before action. CODE-VERIFIED: Ledger helper, `write_atomic()`, syncs the file and replaces it but does not sync the directory or explicitly set private permissions, so importing it unchanged does not implement C's stronger write guarantee. Completion revisions, claim authority, alarm delivery and whole-tick cleanup remain acceptance work, not existing capabilities.

## 2. Clusters K1..K7

Each resolution below is a merge proposal, not authority to install or run anything.

### K1. Scheduler and fate of the ask net

**Steelman.** B's best case is one scheduler, one shared observation and no extra installation; A's best case is that a new general notifier must not consume the ask precheck's last time margin. Both correctly require proof before replacing the shipped S14 path.

**One mergeable resolution, from B's staged gate, A's fallback and C's handover.** Keep the ask net active for Phase A, with the change function in its own package; use B's explicit-sender/live-wait and measured-time gates to choose guarded precheck integration or A's cron reader before hookup, with no second sweep. Complete C's structured-coverage and shared-collector migration in a later phase of the same design, then retire only the paid ask schedule after an owner-approved cutover proves S14 delivery, repeat handling, scope, restart and rollback, leaving one collector active. Failure of any handover gate keeps the old schedule running and leaves retirement incomplete, not silently waived.

**Agreement and difference.** I agree with B-R2 that evidence should choose the interim scheduler, rather than installing cron only to remove it later; I agree with A-R2 that S14 is protected until proof exists. I differ from both on forcing retirement into a separate issue regardless of passing tests, and from original C on forbidding the precheck and starting with replacement. The independent alarm is a separate requirement, not a reason to claim cron can send while Orca is down.

**Evidence that changes my mind.** A measured inability of the shared model-free path to meet owner-visible S14 deadlines, or an owner decision to preserve paid relay indefinitely, makes keeping the net the final target. Sender success alone does not settle that question. B's third option, a separate model-free automation precheck, may compete only after current skip, environment, timeout and persistence behavior is measured; a documented detached-job recipe is not that proof.

### K2. Immutable queue versus coalescing

**Steelman.** A and B now preserve pending state before sending, keep the same ID for a real retry, and re-read current evidence before action. A hundred ordered snapshots cost storage and recovery work without helping a receiver that needs the latest state.

**One mergeable resolution, from A/B's single slot and C's durable obligations.** Use one persisted general pending record, atomically stored with its delivered baseline, and retry identical payload/ID until a new observation requires a superseding record with a new ID and explicit uncertainty. A replacement retains still-unconfirmed positive decision/result obligations and their stable semantic IDs from its predecessor, even if current state has reverted; ask obligations remain in the existing ask store and bypass general delivery. The receiver revalidates current evidence, resumes records not yet handled, and records completion separately from mere receipt; overflow reports degraded/full-resync status rather than claiming every historical transition survived.

**Agreement and difference.** I join A-R2 and B-R2 on one general slot, pre-send persistence, `supersedes`, uncertainty and no ordered queue of snapshots; I take B's single atomic write explicitly. I still reject their claim that dedupe by event or message ID alone guarantees no repeated action, and their current-state-only replacement does not preserve an observed obligation which disappears before successful notification. This is a narrower dissent about obligations and receiver progress, not a demand for a hundred-event queue.

**Evidence that changes my mind.** If every change kind is proven to need only current-state convergence, and the owner explicitly accepts losing observed intermediate events, the retained-obligation part can be removed. An actual need to replay every observed edge in order would instead restore C's queue for that kind, with a defined cap and overflow policy.

### K3. Literal no-new-report goal versus the ask coverage reader

**Steelman.** The published report is currently part of S14 correctness: removing it without changing the consumer makes unknown coverage launch a paid agent. A and B are right not to break that channel to save files.

**One mergeable resolution, from C's split and B's shared observation.** First expose explicit structured ask coverage, including cut-tail and unread-source reasons, from the collected result and make Relay prefer it while preserving fail-open legacy report reading when that field is absent. Then share one collection among ask extraction and change detection, leave the existing publishing CLI behavior intact for ordinary callers, and let the checker publish evidence only on a material notification or health transition; complete unchanged ticks change owned health state only. Test parity of old and structured coverage, zero quiet publication/model/send counts, and observer compatibility before the old schedule is disabled.

**Agreement and difference.** I agree with both Round 2 files on the blocking dependency and on reading fresh evidence rather than publishing again at the coordinator; B's removal of A's fallback publisher is also correct. I do not agree that changing S14 code is inherently out of scope in a design which already changes scheduling and ask integration. A and B explicitly require owner confirmation for their weaker reading, which concedes it is not yet the requirement; until that happens my literal dissent stands. Under this proposal Phase A alone cannot be called full completion of the Brief.

**Evidence that changes my mind.** An explicit owner waiver allowing the producer's existing quiet reports changes X-004 to B's reading. A demonstrated observer requirement for a new dated report on every quiet tick would require a deliberate requirements decision, not an unannounced waiver; a health timestamp and a retained current snapshot must not be confused with a fresh full report.

### K4. Input and code location

**Steelman.** B's in-memory observation is the freshest input and avoids mixed file writers; A's scoped, age-checked snapshot can be reused by cron without touching the time-critical ask function. Both are stronger than building a second collector just because input validation failed.

**One mergeable resolution, from B's scheduler-dependent input, A's package and C's state rules.** Use a small separate package with no detector framework, taking the in-memory result when hosted by the guarded precheck and otherwise a shared snapshot pinned to canonical project/root, single Run, window and schema. Reject mismatches as `input_unusable`, never a project change or automatic net lapse, and never count repeated reads of one observation as separate confirmation scans. Keep an own project delivery ledger with explicit bind/recovery; when K3 migrates collection, both consumers take that same result rather than adding a second sweep.

**Agreement and difference.** I join B-R2's input choice and A/B's no-framework package. I join B's rejection of A's watcher fallback sweep. I differ from both only in adding the distinct-observation requirement now, and in not freezing the final producer architecture to a file publisher after the quiet-publication migration.

**Evidence that changes my mind.** A reliable independent observation ID and source contract can simplify the repeat check. If pinned shared inputs repeatedly fail the live scope/profile gate and cannot be repaired, C's pinned common collector must move earlier, rather than allowing a multi-Run snapshot into a single-Run baseline.

### K5. Cadence and approvals

**Steelman.** A and B correctly observe that 55 minutes was calibrated for a different, 25-minute job; applying it to a five-minute check delays fault discovery through many missed ticks. C correctly insists that a design preference does not erase recorded approval.

**One mergeable resolution, from B's timing, C's approval discipline and separate ask health.** Preserve the recorded 3/45 coordinator waits, and present five-minute general checking plus fifteen-minute general health as replacement proposals requiring owner confirmation and a T3 rerun for the actual proposed scheduler. Until superseded, the existing general-watch health setting remains 55, while complete-ask coverage and owner-visible ask delivery remain subject to their independent ten-minute normal and fifteen-minute degraded limits. Do not activate C's replacement ask collector at a 25-minute cadence or present general watcher health as proof of S14 compliance.

**Agreement and difference.** I agree with both Round 2 resolutions on retaining approval by default and testing fifteen minutes. The extra separation of process completion, source coverage and owner-visible delivery is material: a fresh process stamp does not prove the ask scan or relay succeeded. My original five-minute busy wait and blanket S14 rejection of every 25/55 configuration are withdrawn.

**Evidence that changes my mind.** A new owner answer supersedes the recorded settings. A fresh false-alarm test can justify a different general health proposal; it cannot relax S14 by itself.

### K6. Marker, IDs and ask overlap

**Steelman.** A/B's first-line marker fits the current consumer and keeps asks independently recognizable; C's scoped epoch and sequence avoid recovery collisions. B's discovery that terminal asks also occupy decision rows shows why excluding only the top-level ask list is insufficient.

**One mergeable resolution, from A/B's marker, C's scoped identity and B's ask filter.** General wakes use `[SWEEP-CHANGE]`, `source: coord-watch`, root/Run/epoch/sequence-scoped IDs and readable scope fields, with recognition before ack/S9 rules and no report path in the body. While asks have their own relay, omit terminal-ask-derived decision changes from the general fingerprint, preserve general entity identity through that omission, and use stable per-decision IDs rather than waiting-row IDs wherever distinct decisions must wake. Keep separate first-line `[ASK-RELAY]` messages and ask-ID dedupe after any handover too, instead of nesting them in a general envelope.

**Agreement and difference.** I join both Round 2 files on the marker, source and epoch inputs, and B on preventing terminal-ask double notices. I differ from A's and B's suggestion that retirement makes C's bundled envelope necessary: one sender can emit two existing message formats. I also require a test that the filter cannot turn terminal-ask entry into a false `row_gone`, or re-entry into a false `new_row`.

**Evidence that changes my mind.** A tested consumer protocol supporting nested asks with the same delivery/visibility guarantees could justify bundling, but it has no demonstrated benefit here. A proven decision revision field can settle the identity mapping; until then same-row repeated decisions are a declared coverage gap, not a solved requirement.

### K7. Contract consistency and throttled work

**Steelman.** A supplies the exact edits and test discipline; B correctly separates the cheap change-state read from the bounded heartbeat pass. Without both, the merged text either loses stall checks or runs them on every heartbeat.

**One mergeable resolution, from A's exact sentences and B's refined timeout rule.** Rewrite the trigger and recurring-pass sentences in both coordinator documents and "The sweep.": keep timed heartbeat supervision while workers run or health is lapsed, retain its five-minute bound, and handle a validated change wake immediately against fresh current evidence independently of that bound. If heartbeat work is actually due but throttled, shorten the next wait to the remaining window and remember the due work so an idle-timeout condition cannot discard it. Test the replaced sentences identically in both documents, distinguish outside report collection from "The sweep.", and retain WC-19, S13 and no-action-from-wake safeguards.

**Agreement and difference.** I join B-R2's refinement over A-R2: an immediate current-state read need not wait for the heartbeat throttle. I join A's deferred-work re-arm only for work truly due, not as a reason to add idle passes indiscriminately. I correct my Round 1 S-003 pick from A's original whole-paragraph identity test to the combined sentence-level version, because unrelated paragraphs already differ.

**Evidence that changes my mind.** A deliberate full-paragraph synchronization permits a whole-paragraph parity test. A measured need to throttle even current-state reads would require a persisted deferred-notification rule, not a 45-minute delay after acknowledging the wake.

## 3. Dissent status (K2, K3, ask net)

| Dispute | Does C's dissent still stand? | What changed after A and B's Round 2 arguments |
|---|---|---|
| K2: immutable ordered queue | No, not for general-state snapshots. A narrower dissent remains. | One persisted superseding slot is enough for current-state hints. Retain undelivered positive obligations and distinguish received from handled; flags alone are not action dedupe. |
| K3: literal no new report | Yes, pending an explicit owner waiver. | The report-reader dependency is real and must be migrated first. It does not authorize redefining the Brief or forbidding that migration in this issue. |
| Ask-net retirement | Yes as a conditional final target, no as an immediate starting step or implied authorization. | Keep the shipped schedule through the interim phase. Retire only its paid schedule after a tested common model-free path and explicit owner-approved cutover; preserve ask semantics and rollback. |

The most important Round 2 convergence is not a vote for a variant. A and B have adopted C's pre-send persistence, recovery epochs and strict state recovery, and C has dropped its general ordered queue, bundled asks, precheck prohibition and ambiguous no-heartbeat-timeout reading. The remaining dispute is whether the final acceptance criteria are met in this issue or knowingly relaxed/deferred with the owner's agreement.

For K2, neither original C nor the revised coalescing design can preserve unbounded history through unlimited downtime under a finite state cap. The honest guarantee is bounded retained obligations plus an explicit history-gap/full-resync signal, not "every event forever". For K3 and retirement, an interim implementation can be useful without being labelled full compliance with the literal final criteria.

## 4. New defects and checks of N1..N6

### Checks of A's N1..N6

| Finding | Verdict | Evidence and consequence |
|---|---|---|
| N1: unpinned net Run/root | CONFIRMED, including B's extension; CODE-VERIFIED code path, runtime frequency unverified. | Relay, `run_sweep()`, supplies no root and a Run only when given; `check()` uses its default. Sweep command falls back after a binding error to filtered ledger Runs, and Probe code keeps tied Runs as trusted. Relay, `single_run()` and `send()`, cannot route a multi-Run payload. Pin the binding, distinguish unusable scope from age-based lapse, and test real precheck scope. |
| N2: dropped heartbeat throttle | CONFIRMED; CODE-VERIFIED baseline, SPEC-VERIFIED proposed omission. | Contract, "The wait." includes heartbeat wakes and "The sweep." retains "at most once every 5 minutes". B's original edit dropped that phrase. Adopt the repaired timing text, not the old edit. |
| N3: outside job called "The sweep" | CONFIRMED; CODE-VERIFIED meaning, SPEC-VERIFIED wording error. | Contract WC-16 says report collection "does not replace that sweep". Design document, "Final text", explicitly reserves "The sweep." for the coordinator's work. B's original replacement blurred them; its Round 2 correction fixes it. |
| N4: throttled wake delayed until idle wait | CONFIRMED as a design gap, not a measured incident. | The validated change handler must not share the heartbeat throttle. B's immediate state read is the better first fix; defer only due heartbeat work and keep it due through the shortened timeout. |
| N5: payload invisible to the waiter | NOT CONFIRMED as stated. Narrower consumer test still required. | Results, T0a, says "Subject, body and payload arrived intact". That is evidence of visibility in a returned wait. T0-cron and the saved script do not prove a coordinator applies the new handler correctly. Agree with B's narrowing: retain LC4; repeating fields in the body is optional defense, not a proven necessity. |
| N6: cron output/exit codes have no reliable consumer | CONFIRMED operational concern, PARTLY COUNTERED as a missing C feature. | Cron failure delivery was not measured here. C already requires persisted `health` and bounded `recent_ticks`, plus a separate health reader, so it does not rely solely on stdout. The undeployed alarm channel is still a blocker; persist every completed outcome, use bounded sanitized stderr capture, and never update a success stamp on failure. |

### Checks of B's D1..D5

**D1: terminal asks also trigger general change wakes. CONFIRMED with a filter caveat.** CODE-VERIFIED: the classifier at `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/sweep/classify.py`, "An open ask in the transcript tail", returns waiting kind `a` with rule `terminal_ask`; its result includes those row IDs in `waiting_a`. Report code filters them out only in the Markdown waiting table, not the JSON waiting list. Excluding only top-level asks therefore leaves a duplicate wake path. Adopt a single ask owner and suppress terminal-ask-derived decision/class signals, but do not simply delete these entities from the row set: that could manufacture disappearance/reappearance wakes. New entity discovery unrelated to an ask needs an explicit policy rather than being hidden accidentally.

**D2: decision IDs are row IDs. CONFIRMED for waiting sets; QUALIFIED for asks.** CODE-VERIFIED: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/sweep/models.py`, `SweepResult`, calls both waiting arrays "row ids"; Report code serializes them unchanged. A second blocked-contract question on the same waiting row can be invisible when free-text evidence is excluded. Terminal asks already have `ask_id`, and original C includes it, so the finding does not erase C's ask identity. Require stable decision revisions for non-ask waiting states, or explicitly state the remaining detection limit; do not call a row ID a decision ID.

**D3: fallback sweep writes extra reports or moves shared input. CONFIRMED.** CODE-VERIFIED: Sweep command, "Only the default folder gets latest.json and the trim", makes the trade explicit. The default fallback publishes and swaps current input; a subfolder is outside that automatic trim. Adopt B's no-watcher-owned-fallback rule for the interim design. This is separate from whether all quiet producer publication eventually stops under K3.

**D4: earlier merged-PR reader and model-free precheck recipe exist. CONFIRMED existence, not safe direct reuse or current behavior.** I read `/home/coder/workspaces/worktrees/IronClaude/issue-757/scripts/merged_pr_log.py`, its "Environment" and opening description, and `/home/coder/workspaces/worktrees/IronClaude/issue-757/scripts/merged_pr_log_orca_automation.md` plus `/home/coder/workspaces/worktrees/IronClaude/issue-757/scripts/worktree_cleanup_orca_automation.md`, "Command to run (precheck shape)". They are relevant prior art missed by all variants. The reader's whole script spans organizations and publishes a document; it is not a project-scoped read-only detector to invoke wholesale. Both automation definitions say they are not switched on, and the precheck shape is "not re-verified here". Reuse a scoped read seam only after checking its boundaries; verify the detached-job lifetime and failure reporting before adopting that scheduler recipe.

**D5: worktree identity field exists. CONFIRMED, minor.** CODE-VERIFIED: Report code, `to_json()`, includes worktree `path`, branch and origin fields. B should name the path field instead of calling it unknown, with a canonical path and project check. Its noisy worktree flags still do not belong in the change fingerprint merely because they exist.

### New findings not raised in the prior rounds

**C-N1. Recording an event before action and dropping repeats can lose work after a receiver crash. High, affects every variant's receiver, including original C. SPEC-VERIFIED; CODE-VERIFIED contract boundary; failure sequence is reasoning.** C says "deduplicates by event ID in durable run notes before acting or acknowledging"; B says log the event ID, read state and act, while a repeat is ignored; A similarly ignores repeats. A receiver can persist the ID, crash before the read/action, then see the replay as already handled and ack it without doing the work. CODE-VERIFIED: Contract, "The wait.", requires handling and notes before ack, not treating an early receipt note as completion. Conversely, acting and crashing before marking completion can repeat an action, and a run-notes key based on a different message ID does not prevent that.

**Resolution and test.** Keep `received` and `handled` separate in receiver progress, resume received-but-unhandled entries, and mark handled only after the required current-state work is complete. Use semantic action keys and revalidation for outward actions; do not promise exactly-once side effects across a note/write crash without a matching transactional or idempotent action boundary. Inject crashes before and after note write, read, action and ack, including one superseded event and one delivery batch containing other message types. This is the missing reason A/B's "never a second action" assertion is too strong, even though the general queue can be removed.

**C-N2. Two watcher ticks can read one observation and falsely satisfy two-scan hysteresis. Medium, affects A and B's cron fallback and the proposed merger. SPEC-VERIFIED; CODE-VERIFIED available observation metadata; effect is reasoning.** A's original input accepts a file up to 600 seconds old, and Round 2 preserves that ceiling while requiring two complete observations for class changes/disappearance. A first tick can read the changed snapshot; the producer misses its next tick; a second watcher tick reads the identical still-acceptable file and increments confirmation again, although no second scan occurred. Root, window and schema checks do not catch this. Report code, `to_json()`, already supplies `observed_at` and `collected.start/end`; none of the proposed watcher states explicitly prevents reuse of that observation for confirmation.

**Resolution and test.** Persist the last consumed observation identity with the candidate counters and advance them only on a newer distinct collection under the same profile. Re-reading one file may update checker-alive state, but must not advance complete-source freshness or confidence; reset or reject older snapshots from racing publishers rather than counting them. Test two due ticks against identical bytes, one missed producer tick, then a genuinely new agreeing collection. This joins K4's freshness validation to the actual hysteresis promise.

**C-N3. Keeping existing ask receipts is not itself a fifteen-minute repeat scheduler. High if repeats are assumed covered by retaining the ask net; CODE-VERIFIED local code, end-to-end owner behavior unverified.** Contract, "What counts as answered", says "A pending ask is re-reported every 15 minutes". Ask store, `needs_relay()`, excludes `delivered` without checking `delivered_at`; `observe()` updates `last_seen` but does not make a delivered pending ask due again; Relay `check()` exits quiet when complete coverage has no pending relays. Thus a delivered but unanswered ask alone does not cause the existing net to wake the coordinator fifteen minutes later. An independent coordinator reminder could satisfy the contract, but A/B's idle timeout rule and retained net do not specify its timer, and original C promises repeat handling without defining the due state either.

**Resolution and test.** Name the reminder owner and keep its due time separate from both transport receipt and general-state equality. Either that deadline shortens the coordinator's idle wait or an ask-specific reminder wake runs without revoking the durable initial receipt; dedupe initial relay by ask ID and reminders by ask ID plus due occurrence. Test a delivered unanswered ask through two fifteen-minute deadlines with no other change, resolution just before a due time, duplicate delivery, and restart. This does not assert a measured current S14 breach; it rejects an unsupported assumption that unchanged shipped relay code already supplies the reminder clock.

## 5. Delta table

Only changed picks or confidence movements of at least fifteen percentage points are listed. Numbers in parentheses are comparison confidence, not release approval. Unlisted Round 1 picks stand with the qualifications above; in particular X-004 remains literal C, X-007 remains B's corrected budget fact, and A-002 remains rejection of the combined identity-stability/rare-unknown assumption.

| Point | Round 1 pick | Round 2 pick | Reason, maximum 20 words |
|---|---|---|---|
| S-003 | A (97) | HYBRID: A exact sentences plus B trigger edits and sentence parity (98) | Whole paragraphs already differ; sentence parity tests the intended edit without erasing unrelated contract safeguards. |
| C-001 | C cron and replacement (90) | HYBRID: B gate selects interim scheduler, C gated final handover (88) | Protect S14 now; measure scheduler before hookup; do not require a second issue if handover passes. |
| C-002 | HYBRID: B shared observation plus C ledger (97) | HYBRID: B input follows scheduler, A profile pin, C ledger (94) | Cron may consume pinned shared input; in-process result wins when hosted by the precheck. |
| C-006 | C collection/publication split (98) | HYBRID: C split plus explicit coverage migration and B no fallback producer (96) | Report coverage must move first; keep legacy publisher behavior while checker quiet ticks stop publication. |
| C-008 | HYBRID: C positives plus A confirmation (92) | HYBRID: same, confirmed against distinct collections only (96) | Two reads of one accepted stale file are not two observations. |
| C-009 | C envelope and scoped IDs (94) | HYBRID: A/B marker, C IDs, separate asks and B terminal-ask filtering (97) | Nested asks break first-line recognition; retirement does not require bundling. |
| C-010 | C immutable ordered queue (98) | HYBRID: A/B durable slot plus C retained positive obligations (90) | Current-state hints need no historical queue; uncertainty and vanished obligations still need explicit handling. |
| C-013 | HYBRID: B busy liveness plus C no duplicate publication (98) | HYBRID: same plus immediate change read, retained heartbeat throttle and deferred-work re-arm (98) | Heartbeat throttling must not delay change handling or discard already due supervision. |
| X-001 | C cron primary (90) | HYBRID: B pre-hookup live gate with A cron fallback (88) | Nonzero precheck behavior does not forbid a guarded side-effect send. |
| X-002 | C retire after gates (95) | HYBRID: retain during Phase A, conditional C retirement within full design (90) | Explicit interim coexistence protects S14; final cutover still needs owner approval and complete delivery tests. |
| X-005 | C immutable queue (98) | HYBRID: superseding durable slot, retained obligations and receiver progress (90) | Flags reveal overlap but cannot substitute for stable obligation keys or received-versus-handled state. |
| X-006 | HYBRID: timed supervision without report reruns (99) | HYBRID: same plus independent immediate change handling and due-work re-arm (99) | A throttled heartbeat pass is not permission to ignore a notification until a long idle timeout. |

No live Orca action, runtime test, GitHub call, staging, commit or deployment was performed. Only this debate file was written. Sender behavior on the current runtime, independent alarm delivery, scheduler persistence and owner-visible S14 timing remain release gates, not established results.
