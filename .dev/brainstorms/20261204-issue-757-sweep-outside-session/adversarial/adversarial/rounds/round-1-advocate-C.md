# Round 1: Advocate C, backend lens

Blind comparison of A, B and C. Evidence is cited by section or quoted phrase, never by line number.

## 1. Position summary

C is the strongest backend starting point because it preserves an immutable pending notification before sending, separates incomplete observations from delivery progress, and makes recovery explicit (C, "State file schema, writes, and recovery" and "Wake schema and idempotency"). Merge that foundation with B's current-code corrections and busy-worker supervision, and A's precise contract-edit checks, rather than accepting C unchanged (B, E14 and "What this design does NOT save"; A, "Contract and doc changes").

## 2. Steelman

### A

A's best argument is that a proven producer should be reused rather than replaced before the replacement works. Its freshness checks compare observation age, root and Run, while its private baseline records delivery rather than merely observation. That is a sound distinction, supported by the sweep command's atomic latest-snapshot replacement and Research, "Delivery semantics and the baseline". A also gives an actionable contract-edit set, explicit rollout gates, and an identical-text test for the duplicated coordinator rule (A, D2, D6, "Contract and doc changes", "Rollout and owner-gated steps"). Its detector interface makes the owner's additional checks visible rather than forgotten, although that interface is not itself required for correctness (A, "Functional requirements").

### B

B's strongest argument is that the already scheduled ask scan is the cheapest place to compare the same in-memory observation. It correctly distinguishes the ask command returning success to launch an agent from the scheduler treating a process failure as a skip, and explicitly gates the unproven precheck sender with LC1 (B, E5, E9, E10, D1 and "Verification plan"). Its evidence table corrects the stale fixed-show-cap claim: the probe code now defaults to `shows=None` and sizes reads from the worker count. B also correctly says that absence of semantic progress still requires supervision, and that eliminating recurring prompts does not eliminate wait-timeout turns (B, E14, D7 and "What this design does NOT save"; Contract, "The sweep"). Those are substantive advantages over C, not presentation details.

Evidence shorthand: A, B and C refer only to the supplied blind variants and their named sections. Brief means "Seed Brief", Research means "Deep research", Results means "Issue #757: risk test results", and Decisions means "Issue #757: owner decisions, round 2". Code evidence was read directly, not accepted from the comparison table. Relevant source paths are:

- Contract: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/core/WORKER-CONTRACT.md`.
- Design document: `/home/coder/workspaces/worktrees/IronClaude/issue-757/docs/designs/orchestrator-mode.md`.
- Probe code: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/sweep/probes.py`.
- Sweep command code: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/sweep/commands.py`.
- Ask relay code: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/asks/relay.py`.
- Ask scheduler code: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/asks/net.py`.
- Ask store code: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/asks/store.py`.
- Ledger code: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/sweep/ledger.py`.
- Classifier code: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/sweep/classify.py`.

## 3. Strengths claimed for C

1. **A retry has a durable identity before the risky operation.** C says "Persist the pending event before sending" and "Never edit a queued payload under its ID". Its epoch and sequence distinguish a later return to the same state from a retry. This is a stronger duplicate-handling contract than a fingerprint alone, particularly after an uncertain timeout (C, "Wake schema and idempotency"; Research, "Delivery semantics and the baseline").

2. **It names the real transaction boundary.** C explicitly says "Ask-store receipt updates and checker-state updates are not one transaction". Persisting the envelope first, recording ask delivery only after acceptance, and deduplicating by both event ID and ask ID permits safe replay after either write fails. This preserves the ask store's existing uncertain-delivery concept rather than pretending two files commit together (C, "Wake schema and idempotency"; ask store, "States, two separate fields").

3. **State corruption cannot erase the notification obligation silently.** Missing state requires binding; invalid bytes are retained; recovery creates a new epoch and a full-current-state event. That directly addresses the ask store's actual empty-on-invalid behavior without claiming the current store already provides strict recovery (C, "State file schema, writes, and recovery"; ask store, `read_store()`, "an empty one when the file is missing, not JSON or not version 1").

4. **It meets the literal quiet-tick requirement.** C separates collection from publication and shares one observation across asks and change checks. The brief explicitly requires "no new report file" on unchanged ticks. The sweep command currently always reaches `_publish()` after successful rendering, so this requires a real change, not renaming existing behavior as compliance (C, D6 and FR-001/002; Brief, "Success Criteria"; sweep command, stages "collect" through "publish").

5. **It treats watcher silence as a separate operational problem.** A separate health reader and independent host monitor cover different failures; C admits both deployment dependencies are unverified. A dead watcher cannot emit its own degraded event, whereas a separate reader can observe an old completion stamp (C, "Failure modes and health"; Research, "Dead-man's switch and heartbeat"). This is independence of failure detection, not a claim that cron can deliver Orca mail while Orca is down.

6. **Its interface distinguishes failure from quiet success.** C's proposed return codes distinguish incomplete collection, uncertain send, state failure and overlap, with an explicit precedence rule. That keeps an accepted coverage warning from concealing an incomplete scan and avoids using these codes as automation-precheck codes (C, "Command interface"). B's preserved asks-only exit contract is valid for B's integration, but cannot by itself describe watcher delivery health (B, FR-002).

7. **It avoids two easy false assurances.** It requires owner-visible ask delivery rather than mailbox acceptance, and admits snapshot polling cannot guarantee transitions that begin and end between ticks. Both narrow the promised guarantee correctly (C, "Test plan and owner-gated live checks", "Open items"; Contract, "Terminal asks (S14)", "A message that only reached a mailbox ... is not a relay").

## 4. Weaknesses identified in A and B

The strongest cases for both rivals are stated in section 2. These findings concern their remaining gaps, not a weaker substitute for either design.

1. **A and B retain a model-backed failure path and can collect twice on an ask tick. CODE-VERIFIED.** A keeps the existing ask producer; B preserves its asks-only exit behavior and explicitly says the send path keeps its own sweep. In the ask relay code, both `check()` and `send()` call `_scan()`; `check()` returns 0 for pending asks or incomplete coverage. The ask scheduler's prompt then runs the send path in an agent. B honestly discloses that cost, but its "one sweep per tick" headline needs that exception. C's single model-free handover is the cleaner final state (A, D1; B, D6 and "What this design does NOT save"; ask relay, `check()` and `send()`; ask scheduler, `PROMPT` and `create_args()`).

2. **A and B do not meet the literal no-new-report criterion. CODE-VERIFIED.** A openly limits that promise to its watcher; B suggests reading it as no coordinator-facing output. Those are scope changes, not equivalent implementations. The sweep command unconditionally publishes after collection and classification; the relay's scan invokes that command. Prefer C's collection/publication split unless the owner explicitly relaxes the brief (A, "Risks and open items"; B, "Open items and contradictions", item 3; Brief, "Success Criteria"; sweep command, "stage = publish"; ask relay, `run_sweep()`).

3. **A's coalescing is unsafe as a duplicate-handling promise after uncertain delivery. SPEC-VERIFIED.** A replaces pending content with a new ID and says the old ID is never sent again. If the old send was stored but its receipt was lost, the receiver can later see overlapping changes under two unrelated IDs. Persisting immutable events, or explicitly specifying per-change dedupe, is necessary; event-ID dedupe alone does not solve this case (A, "Wake protocol", "coalescing"; Research, "Delivery semantics and the baseline"; C, "Never edit a queued payload under its ID").

4. **B's sequence rule is not a durable pending-event protocol. SPEC-VERIFIED.** B computes, sends, then raises sequence on acceptance. If the process dies after storage and the next observation has changed, the same sequence can produce a different fingerprint and ID. That may still provide useful eventual current-state delivery, but it does not establish a stable retry identity for each previously observed change. C's pre-send durable envelope closes that gap (B, "State fields", "At-least-once", "The fingerprint in the id makes a resend with new content a new event"; C, "Wake schema and idempotency").

5. **A's corrupt-state recovery can hide substantive changes. SPEC-VERIFIED.** A silently adopts the first complete snapshot after missing, corrupt or old-version state, except current decisions. A completion or merge can then become the baseline without notification. C's explicit full-state recovery is more honest about the lost history (A, "Failure modes", "baseline silently"; Brief, "Success Criteria", "new worker result, merged PR"; C, "State file schema, writes, and recovery").

6. **B suppresses a confirmed disappearance indefinitely if nothing else changes. SPEC-VERIFIED.** Its vanished row "never wakes on its own; it rides the next wake". A two-complete-observation delay is defensible, but there is no bounded eventual notification if no next wake occurs. Use delayed confirmation followed by its own material-change event, without interpreting absence as death (B, "Hysteresis"; A, "Hysteresis"; C, "Fingerprint rules"; Contract, WC-16, "A missing heartbeat is absence, never death").

7. **A defers part of the owner's explicit timeout scope. SPEC-VERIFIED.** Its D4 moves coordinator-side terminal reads to another issue, while the brief says "put a timeout on every ... read". B's phases preserve the full scope better; C's full scope should be delivered in phases, with an explicit inventory of checker and coordinator read paths (A, D4; B, D4; C, D4; Brief, "Problem Statement").

8. **B's rejection of cron overstates the lack of reliability benefit. SPEC-VERIFIED.** It is right that neither route can send while Orca is unavailable. That does not eliminate the benefit of a scheduler and stale detector outside that same runtime. C's independent operator alarm covers a failure B only notices when the coordinator next runs (B, D1 and "Failure modes"; C, "Failure modes and health"; Research, "Dead-man's switch and heartbeat"). This benefit remains conditional on actually deploying that independent alarm.

## 5. Concessions: genuine weaknesses of C

1. **B wins the disputed budget fact. CODE-VERIFIED.** The current probe constructor uses `shows=None`, `total_s=90.0`, and `per_call_s=10.0`; `share_shows()` sets the allowance from the workers wanted. There is no default fixed 50-show cap now. C cites an old measurement without clearly separating it from current code, and A leaves support unverified unnecessarily. Keep C's coverage tests, but replace its stale premise with B's correction and the still-real time/page limits (probe code, "Budget" and "Bounds on the Orca worker reads"; B, E14 and D7; C, D7).

2. **C's quiet-timeout wording is unsafe unless it distinguishes two sweeps. CODE-VERIFIED.** The contract's liveness sweep updates heartbeat records and triggers probes after ten minutes without semantic progress. C says both "Keep ... liveness bookkeeping" and "A wait timeout checks health" without specifying how time-only triggers still run. B's busy-worker/lapsed-net rule is safer: retain timed liveness checks when workers run, while avoiding unconditional full report publication (Contract, "The sweep"; C, "Contract and doc changes"; B, D5 and "Contract and doc changes").

3. **C cannot use S14 to invalidate every 25/55 setting.** A retains a separate five-minute ask producer, so its slower optional detectors do not by themselves violate ask deadlines. Decisions, "Owner answers, round 3", records approved 3-minute busy waits and 45-minute idle waits as well as 25/55 watcher settings. C's five-minute busy wait is a conservative contract default, not the only authorized choice. The merged spec should preserve recorded approvals, distinguish ask coverage, general detection and checker health, and label changed cadence values as proposals requiring confirmation. Results, T3, simulated eleven-minute collection, not the proposed five-minute replacement.

4. **Freezing the entire baseline is too coarse for continuing partial coverage.** C permits known asks but does not fully specify durable progress for other positively verified completions while an unrelated source remains unreadable. A and B's per-source carry-forward is more useful. Preserve C's last-complete snapshot separately, with explicit per-source pending/delivered facts and no absence inference from missing sources (C, D7 and "Fingerprint rules"; A, D7; B, D7). Requiring complete coverage before rollout is a good test gate, not an operational strategy for every future source failure.

5. **The queue needs a precise urgent lane, overflow rule and rebind rule.** "Oldest pending ... before newer delivery" conflicts with "an urgent ask must not wait" unless priority and baseline advancement are specified. A full queue also cannot preserve arbitrarily many later transitions merely by freezing a baseline. Finally, binding generation changes while pending payloads are immutable; C does not say whether older-generation pending messages remain admissible. Require separate urgent ask delivery, ordered general-baseline commits, explicit overflow/full-resync reporting, and a tested old-payload rebind policy (C, "Command interface", "Wake schema and idempotency"). Do not claim unlimited event retention.

6. **Report lifetime and fresh-state handling are unfinished. CODE-VERIFIED for retention.** C retries an original report path indefinitely, but the sweep command retains timestamped history for 3600 seconds. Pending-event reports need protected retention or self-contained evidence. Also adopt B's "message is a hint, the state is re-read" before action, without invoking a fresh full publisher on every duplicate. C's immutable historical event is useful evidence, not current authority (C, "Wake schema and idempotency"; sweep command, `HISTORY_RETENTION_SECONDS`; B, "Recognition").

7. **C's storage guarantees exceed the helper it proposes to reuse. CODE-VERIFIED.** The ledger helper flushes and syncs the file, then replaces it; it does not sync the parent directory or explicitly restrict file permissions. C correctly specifies stronger writes, but the implementation cannot claim compliance by importing that helper unchanged (C, "State file schema, writes, and recovery"; ledger code, `write_atomic()`). Keep shared reuse where safe, with explicit tests for the additional guarantees.

8. **C leaves merge-critical details open that rivals already make concrete.** A supplies exact edit locations and an identical-text test; B supplies evidence-status tagging, a detailed residual-cost account and a live sender gate. C's new completion revision, claim authority, independent alarm destination and long idle wait remain unverified. Its bundled asks also need an explicit consumer rule because the current contract recognizes an ask only when the first body line starts with its ask marker, not merely when it appears inside another envelope (C, "Open items", "Wake schema and idempotency"; A, "Contract and doc changes"; B, "Evidence table", "Verification plan"; Contract, "Per type"). These are release gates, not evidence that C is already deployable.

9. **B's side-effect precheck is possible, not disproved.** Preserving asks-only return codes permits a separate change-send side effect; A's exit-code objection does not establish incompatibility. C's scheduler choice is preferable for independent health and a fully model-free ask path, not because a precheck cannot send. B still needs its LC1 sender test and a separate watcher-error signal (B, FR-002, D3 and LC1; ask relay, `check()`; Research, "Orca automations with a precheck").

## 6. Per-point verdicts

These are preferences for the merged requirements, not deployment approvals. Confidence concerns the design comparison; unverified live capabilities remain gates. There are 27 rows: four structural, fifteen content, eight contradiction points.

| Point | Best approach (A, B, C or HYBRID: one phrase) | Confidence % | Evidence (max 25 words) |
|---|---|---:|---|
| S-001 | HYBRID: B evidence status plus C proposal labels | 98 | B, "Evidence table"; C, "All new interface names ... PROPOSED". Separate observed facts, design choices and unverified dependencies. |
| S-002 | HYBRID: C command boundary with minimal shared internals | 93 | C, "Command interface"; A, "Functional requirements"; ask relay already exposes scan and store seams. Do not require a generic plugin framework. |
| S-003 | A | 97 | A, "Contract and doc changes", exact replacements and identical-text test. Design document confirms "WC-16 and the never-as-worker list". |
| S-004 | HYBRID: C recovery tables plus B costs and A rollout | 96 | C, "State file schema"; B, "What this design does NOT save"; A, "Rollout and owner-gated steps". |
| C-001 | C | 90 | C, D1; Results, "T0-cron"; Research, "Orca automations with a precheck". Adopt only after cron environment and handover gates. |
| C-002 | HYBRID: B shared observation plus C project ledger | 97 | B, D2; C, D2 and D6. Observation and delivered baseline differ; ask IDs and receipts remain in the ask store. |
| C-003 | C | 97 | Results, "T0-cron": explicit sender succeeded; implicit sender failed. C adds binding generation; replay policy needs clarification. |
| C-004 | HYBRID: C full scope delivered in B phases | 96 | Brief, "Problem Statement"; C, D4; B, D4. Keep all terminal-read timeouts; probe authority must precede rollout. |
| C-005 | HYBRID: C ask deadlines plus approved waits and tested health | 94 | Contract, "Terminal asks (S14)"; Decisions, "Owner answers, round 3"; Results, T3 tested eleven-minute, not five-minute, collection. |
| C-006 | C | 98 | C, D6; ask relay, `check()` and `send()`, both scan. Sweep command publishes unconditionally; split publication from collection. |
| C-007 | HYBRID: B current budget and carry-forward plus C coverage alerts | 98 | Probe `Budget`: `shows=None`; `share_shows()` sizes allowance. C, D7 preserves incomplete-state safety; B, D7 preserves verified positives. |
| C-008 | HYBRID: C immediate positives plus A class-change confirmation | 92 | C, "Fingerprint rules"; A, "Hysteresis". New decisions immediate; noisy class changes confirmed; absence clears only after complete observations. |
| C-009 | C | 94 | C, "Wake schema and idempotency": scoped epoch/sequence IDs and preserved ask IDs. Specify nested-ask recognition explicitly. |
| C-010 | C | 98 | C, "Persist the pending event before sending" and "Never edit a queued payload under its ID". Clarify urgent lane and overflow. |
| C-011 | C | 95 | C, "Command interface": explicit failure outcomes and precedence. Research, precheck nonzero exits skip; do not wire watcher codes directly. |
| C-012 | C | 93 | C, "Watcher dead"; Research, "Dead-man's switch and heartbeat". Independent operator destination and host monitor are deployment prerequisites. |
| C-013 | HYBRID: B busy liveness with C no duplicate publication | 98 | Contract, "The sweep": time-only triggers remain. B timeout rule retains busy checks; C removes unconditional duplicate report collection. |
| C-014 | C | 99 | C, "State file schema, writes, and recovery": preserve invalid bytes, explicit recovery, new epoch, full-state event, directory sync. |
| C-015 | B | 98 | B, "What this design does NOT save"; Results, "M1 to M4". Measure turns and actual wake rate, not output length. |
| X-001 | C | 90 | C, D1; Results, "T0-cron". Explicit-sender cron is measured; B's precheck sender remains gated by LC1. |
| X-002 | C | 95 | C, "Test plan and owner-gated live checks". Retire paid schedule only after shared ask delivery, coverage, health and rollback pass. |
| X-003 | HYBRID: separate approved general cadence from ask deadlines | 97 | A retains five-minute asks; Decisions records 25/55 for watchman. C cannot use S14 alone to invalidate separate general-detector settings. |
| X-004 | C | 99 | Brief, "Success Criteria": "no new report file". Sweep command currently always publishes. A and B explicitly soften this requirement. |
| X-005 | C | 98 | A, "coalescing"; C, "Never edit a queued payload under its ID". Uncertain delivery makes replacement IDs unsafe for event-only dedupe. |
| X-006 | HYBRID: retain timed supervision but not full report reruns | 99 | Contract, "The sweep": probe after ten minutes without semantic change. C's quiet timeout must not remove that duty. |
| X-007 | B | 100 | CODE-VERIFIED: probe `Budget(shows=None)` and `share_shows()` size reads dynamically. Fixed fifty-show default is stale; time and page bounds remain. |
| X-008 | B | 97 | CODE-VERIFIED: relay `check()` returns asks-only 0/1. A change-send side effect can preserve those codes; delivery health needs separate reporting. |

## 7. Shared assumptions

### A-001: QUALIFY

Rare wakes are not established for a busy Run. Results, "T2: does the fingerprint stay quiet?", observed new dispatch rows across checks ninety seconds apart; B's "What this design does NOT save" explains continuing busy-worker timeout turns. The merged spec should promise zero model calls from quiet checker ticks, not an unmeasured net saving in every workload. Measure quiet-tick fraction, distinct changes, accepted sends, duplicate deliveries, coordinator turns and actual cost over matched idle and busy periods. Compare against the same liveness duties and approved wait settings, rather than attributing a changed wait interval to the detector.

### A-002: REJECT

Reject the combined assumption that row identity is stable across every restart/join and that an unknown class is rare enough to be the main signal. CODE-VERIFIED: the classifier constructs supervised IDs from dispatch IDs, but unmatched transcript IDs from session ID or file stem. The code establishes those keys, not continuity when an unmatched transcript later joins a dispatch. Decisions, "Things that follow from the tests", reports "99 of 100" unknown Orca rows, directly contradicting the rarity premise for that measured Run; it does not establish today's rate. The merged spec should require restart, join, rename and identity-collision fixtures, keep identity separate from status, and treat unknown as missing evidence. Authoritative result revisions, ask IDs and repository-plus-PR identities should supply positive signals without relying only on class changes (C, "Fingerprint rules").

### A-003: QUALIFY

Persistence through workspace rebuilds is not proven. The comparison's "Shared Assumptions" records the earlier "managed: rewritten on every boot" crontab claim as unverified now. Research, "Cron environment and missed ticks", establishes minimal environment and skipped downtime, not workspace-template installation. C also calls the independent alarm destination a deployment prerequisite. The merged spec must gate activation on an owner-approved durable installation route, restart/image-update restoration tests, binding validation after restoration, and an alarm outside the failure domain it monitors. If the supported route is a workspace template rather than a hand-installed crontab, use that route; do not promise persistence based on schedule syntax alone.

### A-004: QUALIFY

Comparable observations require an explicit collection profile, not merely valid JSON. CODE-VERIFIED: the sweep command accepts an activity window, checkout root and repeated Run IDs, and otherwise resolves a bound Run or ledger fallback; the classifier compares transcript activity with the window start. A's D6 validates age/root/Run but does not validate the whole profile. C's one collector reduces mixed-caller exposure but does not prove profile compatibility after upgrades. The merged spec should pin canonical project scope, Run, window duration, required sources, schema/fingerprint version and coverage policy. Reject incompatible snapshots as degraded, never as project changes; use an explicit migration event when the profile changes rather than silently declaring a new delivered baseline (A, D6; C, "State file schema, writes, and recovery").

## 8. Top 3 elements the merged spec must contain

1. **A durable pending-notification contract with explicit recovery.** Take C's immutable pre-send envelope, stable event and ask IDs, accepted-receipt boundary, preserved corrupt state and full-state recovery. Complete its urgent-ask ordering, binding-generation migration, overflow handling and pending-report retention before implementation acceptance. These close the concrete uncertain-send and two-store gaps identified in C's "Wake schema and idempotency", A's "coalescing", and B's "At-least-once".

2. **One model-free collection path that satisfies the whole brief.** Take C's primary cron and collection/publication split, B's shared-payload reuse and phased delivery, and A's explicit rollout gates. Quiet ticks must neither call a model nor publish a report; required owner-added probes need authoritative source contracts. Preserve per-source positive facts through partial coverage, use the current dynamically sized read budget, and retire the paid ask schedule only after owner-visible S14 deadlines and rollback are tested (Brief, "Problem Statement" and "Success Criteria"; C, FR-001/002/009/010; B, D4 and E14; A, "Rollout and owner-gated steps").

3. **Timed supervision, independent health and honest evidence.** Keep B's busy-worker time-triggered liveness duties while removing unconditional duplicate report collection, C's outside stale alarm and separate complete-ask-coverage clock, and A's exact contract/design parity tests. Use B's evidence-status table and residual-cost accounting. Preserve recorded owner approvals unless an explicitly confirmed replacement supersedes them; gate unverified sender behavior, scheduler durability and long waits with later live checks (Contract, "The sweep" and "Terminal asks (S14)"; Decisions, "Owner answers, round 3"; A, "Contract and doc changes"; B, "Evidence table" and "Verification plan"; C, "Failure modes and health").

Scope of this round: only the debate output was written. No live Orca command, GitHub call, staging, commit, deployment or runtime test was performed. Current sender behavior, installation persistence, owner-visible delivery latency and actual coordinator handling remain unverified, as required by Brief, "Constraints", and the variants' live-check gates.
