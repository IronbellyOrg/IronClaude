# Coordinator sweep outside the session

Design requirements for a model-free checker and change-only coordinator wakes.

## 1. Summary and goals

A system-cron job collects current project state without a model and sends changes to the standing coordinator.
Unchanged ticks update health state only: no wake, coordinator output, or new report.
One collection serves change detection and the ask safety net.
Delivery is at least once; durable event IDs make repeat handling safe.
Incomplete observations never mean unchanged or recovered.
The checker cannot decide, approve, merge, restart, or message workers.
All new interface names, schema fields, enum values, defaults, and file names below are **PROPOSED**, unless explicitly described as existing.
This is a requirements document, not deployment approval.

## 2. Decisions

**D1, Q1: system cron owns scheduling.** Use one model-free `coord-watch` job. Replace the paid ask-net schedule after a verified handover. Reject extending the Orca automation: its documented precheck skips on every nonzero exit or timeout, and its normal action starts an agent rather than messaging the standing coordinator. A command-only automation is UNVERIFIED. Evidence: supplied research, “Orca automations with a precheck”; supplied code context, ask-net row. Do not add a second Orca automation to monitor cron.

**D2, Q2: maintain a durable delivery ledger.** Keep project-scoped state outside the repository, using the existing ask store's atomic-write and sidecar-lock pattern. Reuse its ask IDs and delivery receipts, not a competing ask ledger. Reject using `latest.json` history as the delivery baseline: it records observations, not accepted notifications, and retains only one hour. Evidence: supplied code context, report and store rows. Recovery must be stricter than the existing ask store's empty-on-invalid behavior.

**D3, Q3: the checker sends directly.** Use existing `orca orchestration send --to run:<id> --type status`, with explicit `--from` set to the coordinator's recorded handle. Validate project, Run, and binding generation. Reject implicit sender lookup: actual cron sends failed six times without `--from`, while three succeeded with it. Evidence: supplied risk results, “T0: live wake.” Sender identity is routing context, not approval or authentication of payload content.

**D4, Q4: include the full owner addition.** Deliver the merged ask-net behavior through the common checker; include merged-PR and claim-without-worktree observations; bound every terminal read; retire the implement-finished watcher after handover. Reject sweep-only delivery because it leaves the 2026-12-03 request incomplete. Probe implementations and claim authority are UNVERIFIED. They must be specified and tested before rollout, never guessed from titles. Evidence: brief, “Problem Statement,” and accuracy check, owner-addition rows. No automatic closeout or claim repair is authorized.

**D5, Q5: five-minute collection, fifteen-minute checker health limit.** Keep the existing ten-minute complete-ask-scan limit and fifteen-minute degraded delivery limit. Reject 25-minute collection and 55-minute health: they cannot meet the current S14 ten-minute relay requirement. This explicitly supersedes the older cadence proposal and needs owner acceptance. Keep busy waits at the existing five-minute starting value; propose 45-minute idle waits, subject to a later capability test. Until verified, retain the existing wait and report its residual model-turn cost. Timeout still re-arms; it does not force another sweep. Evidence: contract “Liveness supervision,” “Terminal asks (S14),” and risk results “T3” and “M1 to M4.” T3 tested eleven-minute scheduling, not this five-minute choice.

**D6, Q7: one collection per tick.** Share the in-memory observation among ask extraction, fingerprinting, and owner-added probes. Publish only when a notification or health transition needs evidence. Reject calling both existing relay paths: each invokes `superclaude sweep run`, which always publishes. Collection/publication separation is required new work, not an existing capability. Evidence: supplied code context, relay and publishing rows.

**D7, Q6: incomplete means degraded.** Freeze the complete delivery baseline on any required-source gap. Still relay positively observed new asks through their existing IDs, with incomplete coverage stated. Reject hashing missing rows as deletions, or silently dropping them. A coverage-loss event wakes once, with reminders only under existing ask rules. The collector must obtain full coverage within the tick budget; otherwise rollout fails its coverage gate. Evidence: risk results “T1” and “T2,” where the 50-read budget left about a third unscanned; research “Missing data.”

## 3. Command interface

The following command family is PROPOSED, not shipped:

- `superclaude coord-watch bind --root <absolute-root> --run <id> --from <handle> --state <absolute-file>` validates and records the single project binding. Rebinding changes sender generation, not the Run or delivery history automatically.
- `superclaude coord-watch tick --state <absolute-file>` performs at most one collection, stages events, and attempts delivery. No catch-up sweeps after downtime.
- `superclaude coord-watch status --state <absolute-file> --json` reads health without Orca calls, locks that block, or mutation.
- `superclaude coord-watch recover --state <absolute-file>` explicitly rebuilds invalid state after preserving it and validating the binding.

Tick exit codes: **0** notification accepted; **1** complete and unchanged; **2** invalid arguments or binding; **3** incomplete collection; **4** delivery refused or uncertain; **5** state read/write failure; **6** overlap skipped; **7** not due. Failures take precedence over accepted notifications, in order 5, 2, 4, 3. Status returns 0 healthy, 3 degraded, 5 invalid, or **8** stale/missing heartbeat. Bind and recover return 0 or the applicable error.

Quiet tick stdout and stderr are empty. Other ticks print one bounded JSON result on stdout, with PROPOSED `outcome`, `event_ids`, `coverage`, and `reason`; errors add one sanitized stderr explanation. Status always prints one JSON health object. These codes deliberately differ from existing `asks relay --check`. Do not connect them directly to Orca `--precheck`: Orca would treat every error as a skip, not an alarm.

## 4. State file schema, writes, and recovery

Use a project-keyed PROPOSED `coord-watch.json` under the existing XDG state directory convention. Its PROPOSED JSON fields are:

| Field | Type and meaning |
|---|---|
| `version` | integer, exactly 1 |
| `root`, `run`, `sender` | validated strings defining the binding |
| `generation`, `next_sequence` | positive integers |
| `epoch` | random string distinguishing recovery histories |
| `last_attempt_at`, `last_completed_at`, `last_complete_scan_at` | UTC timestamp strings or null |
| `last_delivered` | object or null: `fingerprint` string, `snapshot` object, `decision_ids` string array, `sequence` integer |
| `coverage` | object: `complete` boolean, `unscanned` string array, `reason` string or null |
| `pending` | ordered event-object array; schema in section 5 |
| `health` | object: `outcome` string, `consecutive_failures` integer, `oldest_pending_at` timestamp or null |
| `recent_ticks` | bounded array of 100 start/end/outcome/duration records |

Reject wrong types, duplicate JSON keys, oversized state above PROPOSED 8 MiB, unknown versions, and binding mismatches. One sidecar advisory lock covers the whole tick, including collection and send. Acquire without waiting; overlapping invocations return 6 without changing health. Ask-store locks remain separate and must never be held while acquiring this lock.

Writes use a same-directory temporary file, restricted permissions, file flush and filesystem sync, atomic replacement, then directory sync. Never replace the lock inode. Persist the pending event before sending. A failed persistence prevents send. Enforce a 120-second whole-tick bound, including child cleanup; ten seconds per terminal read and 90 seconds total collection are proposed starting limits.

Missing state requires bind, not a silent empty baseline. Invalid state is retained unchanged and returns 5. Explicit recovery preserves a quarantine copy, creates a new epoch, and sends a recovery/full-current-state event. Previously delivered events may replay after recovery; state loss cannot promise duplicate suppression. Never delete ask receipts or treat corruption as answered asks.

## 5. Wake schema and idempotency

PROPOSED envelope fields: `source` fixed string `coord-watch`; `version` integer 1; `root`, `run`, `epoch` strings; `generation`, `sequence` integers; `event_id`, `previous_fingerprint`, `fingerprint` strings; `observed_at` timestamp; `kind` string; `decision_ids` string array; `changes` object array; `report_path` string; `duplicate_possible` boolean. Each queued event also stores immutable serialized payload, target snapshot, attempt count, delivery state, and receipt.

Derive `event_id` with SHA-256 from canonical root, Run, epoch, sequence, event kind, and target fingerprint. Sequence distinguishes A-to-B-to-A transitions. Repeated observation compares with the queue tail, or the last delivered snapshot when the queue is empty, preventing another event for the same pending change. Never edit a queued payload under its ID. A 100-event queue cap returns degraded health and freezes further baseline advancement rather than dropping events.

Retry the oldest pending event once per due tick before newer delivery. A transport timeout is uncertain, not rejection proof. Reuse its ID and payload, setting duplicate uncertainty in transport metadata. Advance the delivered baseline only after a structurally valid positive Orca receipt and durable state write. A crash between acceptance and write permits a duplicate, never intentional loss. A receipt means stored, not read. Retries reuse the original report path and never republish it. Health-event acceptance never advances the substantive complete-snapshot baseline. Ask-store receipt updates and checker-state updates are not one transaction: persist the envelope first, record ask delivery only after acceptance, and tolerate duplicate envelope replay if either subsequent write fails. An incomplete tick may advance known-ask delivery receipts, never the complete-snapshot baseline.

Use a PROPOSED `[COORD-WATCH]` body prefix. The coordinator validates envelope scope and deduplicates by event ID in durable run notes before acting or acknowledging the delivery batch. This handler precedes generic report-path status handling, so a checker report never falsely marks worker S9. Include ask sections with existing `[ASK-RELAY] <ask id>` lines and verbatim questions/options; deduplicate these across Dispatch and polling channels by ask ID. Preserve the existing fifteen-minute pending-ask re-report rule. Drain accepted queued events within the tick deadline; an urgent ask must not wait behind a general-event backlog. No periodic general-state wake is required.

## 6. Fingerprint rules

Canonical form is UTF-8 JSON with sorted object keys, compact separators, sorted entity arrays by stable identity, explicit nulls, and no floating-point values. Hash with SHA-256. Include existing `row_id`, `class`, `waiting_kind`, `person_started`, and outstanding `ask_id`; include PROPOSED authoritative worker-result revision, repository-plus-PR identity and merged state, and claim identity plus confirmed worktree absence. New probe field mappings remain UNVERIFIED until their source contracts are fixed.

Exclude `observed_at`, `collected`, ages, evidence prose, notes, `safe_to_close.*`, `bound_reached`, report paths, and per-dispatch source names. Keep coverage in a separate stable health fingerprint, including affected identities but excluding budget counters. Evidence: supplied risk results, “T2.”

New decisions and positive completion/merge facts notify immediately. Require two complete consecutive observations before clearing an absence-based condition. Partial scans reset that clearing count and never delete baseline entities. Initial complete collection sends one bootstrap event. A changed timestamp alone never does.

## 7. Failure modes and health

- **Orca down:** retain pending payloads and delivered baseline; record failure; retry next tick. Never launch a paid fallback.
- **Send refused:** record sanitized refusal, return 4, and retain event ID. An expired sender requires explicit rebind, not a replacement Run.
- **Partial scan:** return 3 even if a coverage alert was sent; preserve complete baseline and relay known asks. Never resolve absent asks from partial evidence.
- **Corrupt state:** return 5; preserve bytes and require recovery. Do not announce “nothing changed.”
- **Double fire:** one lock owner works; the loser returns 6. Process death releases the advisory lock.
- **Watcher dead:** a separately scheduled, model-free local health reader checks freshness every five minutes and sends one operator alarm on stale transition. Its scheduler and notification destination are deployment prerequisites, presently UNVERIFIED. It must not depend on Orca. Whole-host failure requires an independent host monitor; no local process can prove itself alive while stopped.

Status reports last attempted/completed/complete scan times, pending age/count, coverage gaps, last delivery receipt, failure count, configured cadence, and computed health. Fifteen minutes without completion means stale; ten minutes without complete ask coverage means degraded even with a fresh process heartbeat. Update completion on completed quiet ticks too. Keep bounded tick logs in owned state, not new report files. Record outcomes, durations, scope, event IDs, receipt, and reason codes, never transcript bodies or credentials.

## 8. Functional requirements

| ID | Requirement and acceptance check |
|---|---|
| FR-001 | Two complete unchanged ticks perform no send, model call, or publication. Assert all three call counts are zero. |
| FR-002 | One collection serves all checks. Assert collector count equals one for each due tick, zero for overlaps. |
| FR-003 | Each stable transition has one logical event. Replay observation and restart; event ID remains unchanged. |
| FR-004 | Accepted send precedes baseline advancement. Crash at every write/send boundary; observe retries without lost pending changes. |
| FR-005 | Missing sources never clear facts. Remove a source and verify degraded status, unchanged complete baseline, and retained asks. |
| FR-006 | WC-19 scope applies before reads. Foreign and ambiguous project fixtures produce no reads, relays, or report content. |
| FR-007 | Every terminal read terminates within its bound. Hung-child fixture exits within the whole-tick limit. |
| FR-008 | All writes stay inside checker-owned XDG state and the existing project sweep folder. Filesystem instrumentation rejects other writes. |
| FR-009 | S14 relay and repeat deadlines survive the handover. Simulated backlog and lost receipts still relay verbatim questions within limits. |
| FR-010 | Owner-added checks report only verified facts. Positive, negative, and unavailable-source fixtures distinguish merged, claimed-without-worktree, and unknown. |

## 9. Contract and doc changes

In `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/core/WORKER-CONTRACT.md`, change these exact headings: “Liveness supervision” and “WC-16. Coordinator loop.” Under the former, revise “The wait,” “The sweep,” “Terminal asks (S14),” and “Ask safety net (issue 980, decision 4).” Preserve “Run rule” and “WC-19. Project scope of every listing.”

Replace “Phase 1 adds this duty, not a scheduler” and its ask-only exception with:

> A model-free external checker schedules one shared collection every five minutes. It wakes the coordinator only for a material change, a due ask relay, or a health transition. Quiet ticks publish no new report. The coordinator keeps its wait armed, reads checker health on start and wake, and reads the named report before acting. A wait timeout checks health but does not force another full sweep. The checker observes and relays; the coordinator alone decides and acts under this contract.

Do not claim that the external report updates coordinator heartbeat records or replaces conditional L1 probes. Keep project-scoped liveness bookkeeping and triggered probes, but remove unconditional duplicate report collection. Migrate ask-net status and lapse wording to the shared scheduler while retaining S14 deadlines and owner-visible delivery semantics.

Apply the same replacement to the matching paragraph in `/home/coder/workspaces/worktrees/IronClaude/issue-757/docs/designs/orchestrator-mode.md`. Its containing heading is **UNVERIFIED** in the permitted evidence; locate and verify it before editing. Update contract pins and sync tests without staging generated copies. Retain the WC-10 rule: only Orca stall proofs make a worker stalled; a missing heartbeat is absence, never death, and the sweep recommends nothing. No documentation is changed by this specification.

## 10. Test plan and owner-gated live checks

Use offline fixtures for canonicalization, hysteresis, scope, receipt validation, queue ordering, ask conflicts, lock contention, state corruption, disk-full, and process death. Include more than 70 workers; verify complete coverage within budget, not just a higher numerical cap. Verify unchanged runs create no files in the report directory. Preserve observer compatibility and the existing sweep read allowlist; sending stays outside the sweep package.

Later, with the owner's go, validate minimal-environment cron reads and explicit-sender sends, status-inclusive wake handling, unknown-handle rejection, actual coordinator dedupe, idle-wait duration, and independent stale alerts. Measure ten-minute owner-visible ask delivery, not mailbox acceptance alone. Verify deployment status first. Disable the old ask automation and recurring in-session sweep only after the shared checker passes; retain rollback configuration and avoid two active collectors. This session performs none of these live actions.

## 11. Open items

**UNVERIFIED:** current ask-net installation; new probe source contracts and read permissions; present-runtime sender behavior after coordinator replacement; maximum idle wait; real coordinator handling of the new envelope; independent operator alarm destination; complete large-Run coverage within deadline; containing design-document heading. These are release gates, not permission to call missing data unchanged. Intermediate transitions that begin and end between ticks cannot be guaranteed by snapshot polling.
