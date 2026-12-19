# Hypothesis: the repo's coordinator rule has no "keep the all-nine wait armed" and no heartbeat-only batch handling, so Orca's pointer gate and per-heartbeat wakes reach the person unfiltered

**Agent**: system-architect (lens)
**Tier**: 2
**Timestamp**: 2026-11-30T13:06:30Z (persisted by the parent on receipt)
**Cause class**: Missing contract rule across components (repo contract, Orca producer, person's settings)
**Claim class**: `mixed` (runtime_behavior of the Orca producer, config_value for the interval, doc_contract for the wait rule)
**Evidence class**: `source_static` plus `log_evidence` (parent-captured counts in tier1-observation.md). The runtime part has no executed repro, so confidence is capped at 0.65.
**Verdict direction**: AFFIRM
**consistency_with_docs**: aligned. WORKER-CONTRACT.md:104 and pragmatic.md:25 both match what was read; no doc covers pointer text or a ledger.
runs-in=Orca runtime (producer) / coordinator session

producer-citation-check: skipped (producers table empty)

## Claim

Noise reaches the coordinator through three separate channels, each with a different owner. Only a rule in this repo's contract is in scope now. The ledger is a separate feature. The structured lane and the heartbeat interval belong to Orca or the person.

## Evidence

behaviour-definition: row 1, row 2, row 3.

- Channel 1, terminal pointer (owner: Orca, repo lever: keep the wait armed). `mailbox-notification-coordinator.ts:54-70`: with no waiter covering the arrived type, `deliverForHandle(mailboxHandle, reservedTypes)` is queued, which is the pointer. A covering waiter is resolved instead (:72-74). The transcripts give 0 prompts in 360 armed all-nine waits against 139 prompts in the session with no armed wait (tier1-observation.md). Correlation, not a controlled run.
- Channel 2, wakes (owner: Orca for coalescing, the person for the interval). `/home/coder/workspaces/IronOrca/src/shared/orchestration-heartbeat.ts:5-12,21-30`: the interval is `orchestrationHeartbeatIntervalMinutes`, an integer 1-60 defaulting to 5; out-of-range falls back to 5. The header comment says the setting is renderer-only "so workers cannot change their own heartbeat policy", so neither this repo nor a worker can set it. Each heartbeat calls `notifyMessageArrived` (row 2). `default-global-settings.ts` was not read in this run (run 1 read lines 155-156).
- Channel 3, printed DONE / NEXT (owner: the person). `pragmatic.md:22`: the only exception is the sweep chat summary. `pragmatic.md:25`: "There is no general exemption for coordinators, for other skills or for file output." A routine-batch exemption would change that sentence, so the person decides it.
- Structured lane. `mailbox-notification-coordinator.ts:33-38` tries `structuredPointerDelivery` first, then the terminal pointer. `terminal-pane-mail-routing.ts:232-234,257-264` sends a `run:` mailbox to a structured session only when `handleLessCoordinatorSessionId(run)` returns a session id; the comment at :257 says such a coordinator "need[s] Run nudges after turns end; no blocking check waiter ... is required". `handleLessCoordinatorSessionId` and `send-agent-turn.ts` beyond :38-100 were not read. The lane is chosen by the kind of session the Run's coordinator is, not by a setting found. It removes the terminal pointer but still nudges per delivery, so it is not a proven fix. UNVERIFIED.
- Interval arithmetic (WORKER-CONTRACT.md:113-117). Deadline W = max(10, 2 x median interval), capped at 45: 2 x interval stays under the cap while the interval is 22 or less (2 x 22 = 44; 23 gives 46, capped to 45), so 22 is the integer ceiling for W to follow the interval. The 15-minute L5 mark is independent of the interval: at 8 minutes or more fewer than two heartbeats fit before that mark (2 x 8 = 16 > 15); at 15 minutes or more a worker may send none in the window. Heartbeats are never a stall proof (:111), so the mark does not break, but heartbeat evidence thins. Run 1's "about 7 minutes" ceiling was a different quantity (W below 15); both are arithmetic, not measured.
- Ledger search. No hit in `src` for "decision ledger|outstanding decision|question store". In `docs/designs`, "ledger" appears only in issue-watcher.md, issue-watcher-setup.md, orchestrator-mode.md and orchestrator-mode-review-1.md (9 hits, none read); issue-pipeline-fu1.md has only the ask and reply notes (:95, :153). No existing store or dashboard design.

## Proposed Fix (one)

Add a short rule to `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md` under "The wait": after every return, including a heartbeat-only batch, the coordinator re-arms the same all-nine wait before anything else. A heartbeat-only batch is recorded (one run-notes line per message ID, then `--ack`) with no prose. Any other type is handled as now. Add a pin test beside `tests/skills/test_worker_contract.py:206`.

Scope split:
- This repo now: the rule and test above. Record the baseline (139 prompts in about 26 hours) in the issue.
- Separate issue: the outstanding-decision ledger (a new store; no design in this repo to build on).
- Orca or the person's settings: heartbeat coalescing, the interval (10 minutes meets "at most half" for wakes), the structured lane, and any DONE / NEXT exemption (the person's decision on `pragmatic.md:25`).

## Confidence

Self-reported 0.5. Evidence grounding 0.5 (Orca source older checkout dc57b3d6e8); Runtime check 0.5 (no executed repro); Symptom coverage 0.5 (an armed wait still gives wakes); Reproducibility fit 0.5; Fix directness 0.5 (part of the fix is outside this repo); Domain coherence 1.0.

## Risks

The rule adds a tight re-arm loop and may conflict with WC-16 sweep timing. Acking heartbeat-only batches without reading them could hide an unknown type, so the rule must check types first (:108). `tests/skills/test_worker_contract.py` pins the wait text.

## If I'm wrong, it's probably because...

The 0-prompt result for armed waits comes from background waits that never overlapped a heartbeat, so the real cause is Orca's behaviour when no waiter is armed.

## Falsification standard

If a coordinator with the all-nine wait armed continuously for a day (one wait per 5 minutes, same worker count) still shows more than half of the baseline pointer rate, this is false. The check is a count of "You have N orchestration message" user turns in its transcript.

## Evidence classification

Claim class `mixed`; evidence class `source_static` plus `log_evidence`; runtime check performed: no (worker cannot execute; Orca build UNVERIFIED).

## Alternatives considered

Move the coordinator to the structured lane: not selectable by a setting found, and it still nudges. Raise the heartbeat interval only: halves wakes but is the person's setting and leaves pointers untouched.

## Grounding gaps

Diagnosability verdict insufficient. Not read: `default-global-settings.ts` (this run), `handleLessCoordinatorSessionId`, the rest of `send-agent-turn.ts`, and the four design docs with "ledger" hits. Heartbeat arrival during armed waits unobserved.
