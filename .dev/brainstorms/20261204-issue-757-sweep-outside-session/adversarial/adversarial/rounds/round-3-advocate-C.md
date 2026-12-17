# Round 3: Advocate for Variant C (backend lens), final arguments

Blind debate, final round, C speaking last. Status: complete. No live checks or implementation performed.

## Evidence

CODE-VERIFIED this round:

- Relay: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/asks/relay.py`, `check`, `send`, `_scan`.
- Report: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/sweep/report.py`, `to_json`.
- Store: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/asks/store.py`, `needs_relay`, `observe`.
- Contract: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/core/WORKER-CONTRACT.md`, “Run rule”, “The wait.”, “Terminal asks (S14)”.
- Collector: `/home/coder/workspaces/worktrees/IronClaude/issue-757/src/superclaude/cli/sweep/probes.py`, `collect`.

Debate citations below name rounds and finding headings, not code claims by proxy.

## 1. Eight HIGH items

### INV-001: AMEND B's refinement

Accept “run_mismatch”, not A's inference that the binding must be stale. Replacement:

“After restart, resume or Run rebind, refresh the watcher binding before waiting; refreshing the same root/Run preserves epoch, baseline, pending payload and receiver progress while updating transport identity. A real Run change requires explicit migration, retaining unresolved old-Run work rather than silently resetting it. Two refused sends produce send_refused; mismatching input produces run_mismatch, both visible in status.”

Contract “Run rule” supports reuse, not automatic rollover. Idempotence must include state preservation.

### INV-002: AMEND B's mandatory N1 gate

Steelman: B correctly makes the 12-tick count a hookup gate and avoids the probe's second sweep. But “pinning check()” alone leaves the paid path unpinned: CODE-VERIFIED, Relay `check` and `send` independently call `_scan`, which records asks before delivery; Store `observe` can update an existing ask's Run.

Replacement:

“Before hookup, count scope over at least 12 existing net observations; if any is not exactly the bound root/Run, Phase A remains blocked until an owner-approved one-sweep repair passes. That repair covers both precheck and paid-send scans, validates current coordinator routing authority before observing asks or sending, and tests stale binding plus rebind between check and send; calling set-run earlier is not itself proof of current authority. Until that validation is demonstrated, retain existing net behavior without watcher hookup, report the blocker, and claim neither repaired S14 routing nor working change delivery.”

A pinned old Run can look consistent; comparing it with the same stale pin detects nothing. No accepted risk substitutes for this gate.

### INV-007: AMEND B's coverage rule

Steelman: parsing source names avoids a schema change. But “counts as read ... unless” an error names the row treats missing mapping as success. CODE-VERIFIED, Report has no explicit row-source link; Collector reads transcripts, tab mapping and worktree discovery beyond B's Dispatch/path examples.

Replacement:

“Confirm class change or disappearance through two consecutive eligible, agreeing observations, at least four minutes apart, using a tested mapping of every relevant discovery and row source, including transcript-only rows. Unknown mapping or unread relevant coverage neither advances nor resets that row; disappearance requires positive proof that discovery covering the missing identity completed, while a contradictory eligible observation resets its candidate. Repeated or older observations never count, and six unread ticks produce stuck_partial; unrelated unread sources do not block other rows.”

Fixtures must cover missing identities and changed source names, not merely present workers.

### INV-014: AMEND A/B's frozen-identity rule

Accept “Every row keeps its presence”. B's deferred discovery is reasonable, but needs the unannounced-row disappearance case.

Replacement:

“Keep presence for every row, freeze its general comparison fingerprint during terminal_ask, and suppress ask-derived decisions and class transitions. A row first seen in terminal_ask is recorded silently and gets one deferred discovery notice on leaving, compared from its first non-ask fingerprint; an already announced row compares with its pre-ask fingerprint. A silently recorded row disappearing before that notice produces no row_gone, and ask entry/re-entry alone never creates discovery or disappearance.”

Test running/ask/running and first-seen-ask/disappearance.

### INV-016: ACCEPT B's amendment to A

Accept “A timeout whose deadline is due runs the due action ... whatever the worker state”, with A's minimum of 45 minutes, busy-worker cap, nearest contract deadline and remaining throttle window. Accept the coordinator as reminder owner. CODE-VERIFIED, Store `needs_relay` excludes delivered asks, while Contract requires “re-reported every 15 minutes”. Preserve reminder due times across restart and identify each reminder by ask ID plus due occurrence. No pending-ask idle-savings claim.

### INV-019: ACCEPT B's stronger gate

Accept “in the coordinator's real harness mode” and “the idle-wait change is not made” if it increases idle turns. Compare matched idle workloads, not a convenient endpoint of the historical range. Failed feasibility means retain current behavior and withdraw that savings claim, not deploy a shorter unmeasured wait.

### INV-020: ACCEPT B's complete rollout condition

Accept removal of “keeps that pass scheduled”, retirement of live recurring prompts, and restart or notification of running coordinators. “Claim (a) holds only after both” is mandatory. Notification must result in a confirmed reread, not merely a stored message.

### INV-023: AMEND A/B's received/handled fix

Steelman: startup recovery closes note-then-crash loss, even when transport ack prevents replay. However, A's “Re-running is safe because the pass re-reads state” does not prove outward actions cannot repeat after action-then-crash.

Replacement:

“Durably record received before ack, record handled only after successful current-state processing, and resume every received-but-unhandled event on start, resume and subsequent turns; unavailable evidence leaves it unhandled. Replays and superseding events may cover earlier work only when all retained obligations are processed, never merely because an ID appears in a supersedes chain. Revalidate outward actions using stable semantic action keys and durable completion evidence; where the destination cannot dedupe or reconcile an uncertain action, report uncertainty rather than promise exactly-once effects.”

Crash tests cover receipt, read, action, handled write and batch ack, including supersession and mixed message types. Sender acceptance advances the delivered baseline, never receiver completion.

## 2. MEDIUM and LOW

Otherwise, agree with A and B. Differences:

- **INV-012/015:** Current-state recomputation sensibly drops reverted hints, but not retained positive obligations or unfinished receiver work. Drop an empty pending slot only when neither remains; uncertain older delivery still requires reconciliation. Bounds cause explicit degraded/full-resync status, not silent obligation deletion. Clearing candidate counters must not reconfirm an unchanged pending target against the old delivered baseline.
- **INV-026:** Inbox worker_done is the strongest reason not to add another result reader, but does not establish every “new worker result” is covered. Do not delete that success criterion without owner agreement: either demonstrate the inbox covers the intended cases, obtain an explicit narrowing, or add a structured result revision to the shared collector with fixtures.

## 3. Final dissents

**C-006: withdrawn.** Agreed sentence: “The watcher never runs a fallback sweep; unusable shared input counts toward health, and any later collection/publication migration retains one producer.” The publication concern remains under X-004, not a second C-006 objection.

**X-004: stands until the owner answers in chat.** A/B's protected S14 rollout is sound, but a dependency is not a waiver. Required merged sentence: “Phase A retains the net's per-tick reports and therefore does not satisfy literal ‘no new report file’; the owner must choose in chat between explicitly allowing those reports or requiring structured ask coverage and collection/publication separation before full acceptance, while quiet health-state writes remain permitted.” No ‘writes no file’ claim may contradict tick health persistence.

**A-002: withdrawn against the revised position.** Agreed sentence: “Row identities may churn and are not decision identities; measure churn and unknown coverage, declare same-row repeated-question limits, and never infer death or promise a fixed maximum number of churn wakes.” This accepts qualification, not restored identity stability.

## 4. Fatal flaws

Current wording still blocks convergence on stale routing, unproven per-row absence coverage and receiver side-effect recovery. None is inherent after the replacements above; live gates remain unpassed, and X-004 remains an owner decision, not accepted risk inferred from majority votes.
