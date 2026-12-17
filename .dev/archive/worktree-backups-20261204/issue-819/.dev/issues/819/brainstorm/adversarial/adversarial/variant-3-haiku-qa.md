# W11: One Unknown-Outcome Retry

## Goal and non-goals

Recover a lost launch reply with at most one automatic replay of the original operation id. Never submit a fresh launch to resolve uncertainty. A claim marker proves the issue was claimed; a successful launch receipt alone does not. If the replay cannot settle the outcome, retain a visible, blocked entry for inspection rather than promise that every entry becomes claimed or failed.

This is a proposed specification, not approval to implement or enable it. FU-1 and the owner's Q2 answer are release gates. Owner approval must also cover the changed no-automatic-retry wording. No live Orca call has been made for this specification.

Non-goals: repeated retries, a background service, new approval mechanisms, new dependencies, automatic reset, cross-host recovery, and retries of orphaned pending entries. Existing launch caps, input restrictions, and the guarantee against fresh relaunch remain.

Evidence labels: **VERIFIED (repo read)** means the watcher implementation or documentation was read, not that Orca was exercised. **UNVERIFIED (FU-1)** means actual Orca behavior still needs the live test. The supplied enrichment reports installed Orca source observations; none establishes a live guarantee.

## Functional requirements

- **FR-1 — Bounded eligibility.** An automatic replay requires an `unknown` entry, a valid saved operation id, unchanged original launch context, and an unspent retry. Missing or invalid data leaves the entry blocked with a specific status explanation. Never manufacture an id.
- **FR-2 — Marker first.** In a later cycle, read the existing claim marker before retrying. A qualifying marker records `claimed` without invoking Orca. An incomplete or failed marker read defers the retry without spending it. Marker absence is not proof that no session exists.
- **FR-3 — Persist before dispatch.** Under the existing store lock, durably reserve the one retry before invoking Orca. Restart, timeout, or lost final save must never permit a second automatic replay. A failed reservation save starts no process.
- **FR-4 — Exact replay.** Use the owner-approved Q2 form, the original id, directory, host, agent, worktree, and prompt. Revalidate the saved prompt against `PROMPT_PATTERN` and id against `OPERATION_ID_PATTERN`. Do not regenerate the prompt from a changed Project Status or Pipeline. Never execute a recovery command returned as text.
- **FR-5 — Current safeguards.** Disabled configuration, the kill switch, identity mismatch, origin mismatch, missing directory, or changed launch context prevents replay. Recheck current issue eligibility and approval; changed or unreadable approval defers without spending the retry. Do not treat a renewed approval as permission to change the saved request.
- **FR-6 — Deadline and accounting.** A retry gets the existing 120-second launch allowance and may start only while that allowance fits within the 240-second cycle. Reserve nothing when time is insufficient. After an actual replay attempt, end dispatch work for that cycle: no other replay or fresh launch. Keep `launches = 1`, the original `consumed_at`, and day-cap usage unchanged. An already-consumed launch does not need a second day-cap slot.
- **FR-7 — Conservative outcomes.** Apply the reply table below. Unknown, expired, unsupported, malformed, or lost replies never authorize a fresh launch. A changed returned operation id is a protocol fault, not success.
- **FR-8 — Observable exhaustion.** Status distinguishes eligible, deferred, spent, and unresolved retries using local state only. A spent retry is never presented as an instruction to run another retry. Preserve read-only status behavior and existing stale-entry visibility.
- **FR-9 — Compatibility.** Older entries without durable host/request evidence are inspection-only, not assumed safe to replay. Loading or migrating them must not create a retry allowance. Corrupt retry fields fail closed.

## Design direction

### Next cycle, not the launch cycle

Choose a next-cycle retry. The original cycle still records `unknown` and ends with its current `launch_unknown` result. This avoids stacking two potentially long launch calls, preserves the no-in-cycle-retry rule, and gives the first session time to write its marker. The recovery pass must examine retained unknown entries even if ordinary discovery no longer returns them; fresh dispatch still obeys current eligibility checks.

Process recovery entries in deterministic issue order within existing call and candidate budgets. Marker reconciliation can continue normally, but only one replay may run per cycle. Insufficient budget leaves the allowance available.

### Durable memory

Add proposed entry fields `retry_spent` (boolean) and `retry_result` (closed set), plus saved original host and validated launch-request identity. Persist original context before the initial call. Reuse the existing saved prompt, but reject missing or mismatching prompt evidence.

Set `retry_spent = true` and `retry_result = reserved` before dispatch; keep the entry `unknown`. After a reply, save its bounded result category. A crash after reservation but before process start deliberately loses the opportunity rather than risk a second replay. Do not reuse `attempts`, which belongs to pre-launch failures, or increase `launches`.

The store's exact-key validation requires an explicit schema transition. Migration must preserve consumed timestamps, existing protection, and every state. Legacy unknown entries remain inspection-only. New fields and result names are proposals, not existing interfaces.

### Reply handling

All Orca meanings in this table are **UNVERIFIED (FU-1)**; these are required watcher responses once live fixtures establish them.

| Replay reply | Required entry behavior |
|---|---|
| Recognized success for the original id | Move to `launched`, with the normal marker-wait lease; keep retry spent. Only a marker permits `claimed`. |
| Lost reply, timeout, non-JSON, missing id, or inconsistent success envelope | Stay `unknown`, spent, visibly unresolved. |
| Unknown or expired id; reservation conflict; unsupported replay host | Stay `unknown`, spent; require inspection, never fresh launch. |
| Explicit refusal proving nothing started | Stay blocked `unknown`, spent, with a reported definite-failure category. |
| Local replay process cannot start | Stay `unknown`, spent; this proves nothing about the original launch. |
| Returned id differs from the original | Stay `unknown`, spent; report protocol mismatch. |

Keeping a definite replay failure in `unknown` is intentional: the existing `failed` state allows another examination after backoff and requires `launches = 0`. Reusing it would risk a fresh launch or violate store validation. This proposal uses the brief's permitted “stays reported” outcome instead of adding another terminal state.

### Change surface

The following absolute paths were read; the described edits are future work only.

- `/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/launch.py`: extend the injected launcher seam for replay, reuse validated argv construction, and add fixture-backed structured reply classification. **VERIFIED (repo read):** the existing retry builder inserts `--retry-launch` before `--json`; this does not verify Orca accepts it.
- `/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/cycle.py`: add next-cycle recovery, marker-first checks, context guards, durable reservation, and status eligibility/exhaustion output. **VERIFIED (repo read):** status currently offers retry argv for unknown entries without a spent-retry check.
- `/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/record.py`: add validated fields, migration, reservation and result transitions; preserve T-6 accounting and T-10 reconciliation. Extend closed audit/status contracts where new categories require them.
- `/home/coder/workspaces/worktrees/IronClaude/issue-819/docs/designs/issue-watcher.md`: revise NG-5, AC-9, FR-015 treatment, FU-8, Q2, and the transition table. State that one operation replay is allowed, but a fresh relaunch is not.
- `/home/coder/workspaces/worktrees/IronClaude/issue-819/docs/designs/issue-watcher-setup.md`: revise sections 10 and 11.4 and the FU-8 guidance. Remove unconditional manual-retry advice; explain spent/reserved outcomes, live-test gates, and inspection before any guarantee-forfeiting reset.

## Id-path prerequisite

**VERIFIED (repo read):** `OPERATION_ID_PATHS` currently searches `receipt.operation_id` and `error.operation_id`, explicitly marked provisional. **UNVERIFIED (FU-1):** enrichment suggests actual paths are `result.operationId` and `error.data.operationId`, with JSON errors on stdout.

Correct and pin the actual envelope before enabling recovery. Otherwise normal successful launches could all become unknown and trigger needless replays. Capture complete success/error shapes and their streams, validate envelope meaning as well as id syntax, and replace assumed-shape fixtures. A valid id in an error must not become success merely because the exit is zero. If live output does not yield a safe id, retain unknown/manual inspection and keep automatic replay disabled.

## Unverified assumptions and FU-1 checks

Every item below is **UNVERIFIED (FU-1)**. Run only with a separately approved disposable issue and an observed session count.

1. **No duplicate session or prompt submission.** Lose the first reply after launch acceptance, then replay its id and compare session identity and submitted prompt count. If either duplicates, do not ship automatic replay.
2. **Accepted form and context.** Exercise the Q2-selected argv from the original directory and host. If rejected, retain inspection-only recovery and return the form decision to the owner.
3. **Reply envelopes.** Capture success, lost-reply error, and replay success, including stdout/stderr and exit status. If classification remains ambiguous, classify unknown; do not enable automation.
4. **Refusal semantics.** Exercise unknown, expired, and unsupported replay outcomes in a controlled setup. If the setup cannot establish them, keep those categories unknown. Never infer definite failure from generic non-zero exit.
5. **Replay lifetime.** Enrichment suggests a roughly 48-hour replay window. Establish the actual boundary with controlled records or observed expiry before encoding an age rule. If unsafe or unverifiable, block aged entries rather than guess.

## Test plan

Use fake runners, injected clocks, temporary stores, and captured FU-1 fixtures. Routine tests must start no real sessions.

- **LostReplyThenReplaySuccess:** one initial call, one later replay; exact saved context; transition to launched, then claimed only after marker.
- **RetryReplyAlsoLost:** remains unknown/spent through repeated cycles and restart; no third call.
- **UnknownOrExpiredId:** each refusal stays blocked; zero fallback fresh launches.
- **FirstLaunchActuallySucceeded:** marker already present means claimed and zero replay calls.
- **CrashBoundaryMatrix:** crash before reservation, after durable reservation, during replay, and before final save; at most one automatic replay across restart.
- **InvalidEvidenceMatrix:** null/hostile id, invalid or missing prompt, host change, moved directory, changed argv, approval change, and unreadable marker; no unsafe call.
- **ReplyEnvelopeMatrix:** real-shaped success/error, zero-exit error, malformed JSON, stderr id, conflicting ids, and valid-id wrong envelope; conservative classification.
- **DeadlineAndCaps:** insufficient allowance spends nothing; boundary timing preserves 240 seconds; replay neither increments nor requires another day-cap slot.
- **StoreAndStatusRegression:** migration, corrupt fields, lock contention, save failure, dry-run byte preservation, disabled checks, stale reporting, and spent-command suppression.
- **NoFreshRelaunchProperty:** across scripted failures and restarts, at most one fresh launch and one same-id replay per protected entry; retain T-6/T-10 and reset accounting tests.

## Q2

Which retry form should the watcher use?

- **A — Full original argv plus `--retry-launch <id>`. Recommended:** matches today's builder and C20's quoted same-command rule, subject to FU-1. Answer: “Q2 A”.
- **B — FR-015's short form.** Requires FU-1 evidence that omitted arguments preserve the original operation safely. Answer: “Q2 B”.
- **C — Neither yet; keep recovery manual pending evidence.** Answer: “Q2 C”.

No answer is recorded or assumed here. The agent records the owner's chat or dashboard answer.

## Risks

A replay guarantee belongs to Orca, not the watcher's local lock. Host changes, rollback of the store, legacy missing context, or an operator manually retrying outside the ledger weaken protection. Reservation-before-call trades availability for safety. Successful replay still may never produce a claim marker. Keep unresolved entries visible; do not hide uncertainty behind a successful process exit. Live behavior and Q2 remain unchecked gates, not implementation details to guess.
