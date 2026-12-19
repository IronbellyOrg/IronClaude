# Troubleshoot Report

**Target**: Routine orchestration check notifications are too frequent and noisy: heartbeat-only deliveries are not coalesced and no outstanding-decision ledger exists (issue 468; scope src/superclaude/core/WORKER-CONTRACT.md; run 3, with the m1-m2 capture as context; owner target: the printed DONE / NEXT tables)
**Type**: bug
**Tier reached**: 2
**Confidence**: 0.58 (best calibrated card: the Tier 1 and the Tier 2 root-cause cards; the quality-engineer and system-architect cards calibrated 0.30)
**Status**: partial
**Escalation reason**: low_confidence
**Test is wrong**: false
**Behavior is documented**: false (the style rule that every reply carries a table is documented, but this run did not establish that it is what produces the printed tables after heartbeat-only deliveries; see Diagnosis)
**Doc context card**: .dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130204422/doc-context.md
**Duration**: 1996
**Date**: 2026-11-30T21:17:38Z

---

## Summary

This run is partial: no unique cause is established for the printed DONE / NEXT tables, and the heartbeat-only exemption the owner approved for planning is not supported by the captured data. In the 40-minute capture with the all-types wait armed, 11 of 22 deliveries were heartbeat-only, but they were read and acknowledged by a background loop and did not wake the coordinator model; the five heartbeat-only deliveries that no other delivery shares each sit about 1 to 18 seconds from an owner chat turn, and no printed table in that window is shown to follow a heartbeat-only wake alone. Before the wait was armed, 0 of the 10 pointer prompts whose message list could be read were heartbeat-only (6 of 16 prompts could not be read). The missing observation is a clean count on the real wake path (a coordinator with the wait unarmed on purpose and `check --peek --json` logged unfiltered), and the next action is that capture, not a contract or style edit.

## Documentation Context

- **Relevant refs**: CHANGELOG.md (WC-16 at :177, the one narrow pragmatic exception at :184), docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (current: same git commit 92337992f as the contract), docs/designs/orchestrator-mode.md (currency unknown), docs/designs/issue-pipeline-fu1.md (currency unknown), a stale brainstorm
- **Documented behavior**: the coordinator waits on all nine types including heartbeat; a delivery is the whole FIFO batch; one run-notes line per message ID before `--ack`; unknown types are shown to the person; every reply carries a DONE / NEXT table except the sweep summary.
- **Restrictions honored**: heartbeat stays in the wait types; persist-before-ack; no silent ack of unknown types; the 5-minute sweep; heartbeat is never a stall proof.
- **Restrictions overridden**: None. A routine-check exemption would amend the pinned "only exception" sentence and its tests; the owner approved planning that only.
- **Card path**: .dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130204422/doc-context.md

## Diagnosability Context

**Verdict**: partial
**Complexity classification**: trivial (soft-warn at most, no hard stop)
**Captured-bytes (failing run)**: n/a (audit-time only)

The capture files give when and which type; Orca records no pointer injections and its pointer path has about 14 silent catches and a no-op `onLog`, so why a prompt was or was not eligible has no runtime log. Orca's message table, the coordinator transcripts and the m1-m2 capture are readable, which answers when and which type. Consequence: the table and prompt claims rest on correlation plus an older Orca source snapshot, and a clean per-prompt count needs the prospective capture in the tasklist (row M1).

(Full card: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130204422/diagnosability-context.md)
(Tasklist (informational): /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130204422/diagnosability-tasklist.md)

## Diagnosis

**Root cause**: UNDETERMINED — producer menu unavailable (producers.md is empty by construction: the observation is a frequency, not an enum; the pointer producer is in Orca, outside this repo). Candidate mechanisms, none established: (1) the style rule at pragmatic.md:22 prints a table on every reply, so any reply to a heartbeat-only wake carries one; (2) Orca queues the pointer prompt only while no armed wait covers the arriving type.

**Cause class**: Other (cross-component: documented style rule plus a contract gap, producer of the prompt outside this repo)

**Falsifiers**:
- Core M1 (share of pointer prompts that are heartbeat-only): approximately observed, not clean. Predictions: more than half of prompts align with a batch of only heartbeats (claim holds) or half or fewer (claim refuted); outcomes more than half = consistent, half or fewer = refuted, prompts that cannot be aligned = inconclusive. Observed from the coordinator's own printed `check --peek` lines (tier1-observation.md O8): 0 of 10 readable prompts were heartbeat-only; 2 had heartbeats with a question or status; 6 of 16 unreadable. Outcome so far: refuted for pointer prompts in that window (one session, extraction not validated). Missing: a prospective capture with the wait unarmed and `check --peek --json` logged unfiltered.
- Core M2 (prompts under an armed all-types wait): observed, consistent. 16 prompts in about 64 minutes unarmed; 0 in 40 minutes armed; 14 distinct heartbeats returned by the armed wait. Outcomes: no prompt in the armed interval with heartbeats present = consistent, a prompt in an armed interval = refuted, no heartbeats = inconclusive. Limit: the armed loop also read and acknowledged every message, so "0 prompts" is also explained by the loop; and a prompt appeared at 20:56:39Z after the loop's last logged return.
- Core M3 (are printed tables printed after heartbeat-only deliveries): INCONCLUSIVE. 10 of 10 heartbeat-only deliveries with a following reply were followed by a table, but the 5 "unshared" replies each sit about 1 to 18 s from an owner chat turn and the wait loop ran in the background, so those deliveries did not wake the model. Missing to distinguish the claim: heartbeat-only wakes on the real wake path (pointer prompt or foreground wait) with no owner turn in the window.
- Discriminator `table-after-hb-only-no-owner-turn`, `hb-only-wake-table`, and `text-after-hb-only` (hypothesis cards): pre-registered, not run on a clean capture; unobserved.

**Detailed explanation**: Observed: arming the wait removed the pointer prompts (16 to 0) while the printed-table rate fell only from 0.55 to 0.49 per minute (tier1-observation.md O5), and the armed window held 17 owner or skill-invocation entries and 11 task notifications (Monitor events and agent notifications) besides the 22 deliveries (Evidence 14). Read from source, not observed running: Orca queues the prompt only when no armed wait covers the arriving type. Inferred, not shown: that a coordinator without such a background loop and Monitor filter would print a table per heartbeat-only wake. The style rule makes a table mandatory on every reply (pragmatic.md:22), and the contract has no rule for a heartbeat-only batch, but this run could not show those heartbeat-only wakes occur on the live path in volume.

## Evidence

1. `src/superclaude/core/WORKER-CONTRACT.md:104` — `orca orchestration check --wait --types status,dispatch,worker_done,merge_ready,escalation,handoff,decision_gate,question,heartbeat --timeout-ms 300000`
2. `src/superclaude/core/WORKER-CONTRACT.md:106` — "`--types` only decides when a waiter wakes. A returned Delivery is the whole FIFO batch, replayed until `--ack`"; `src/superclaude/core/WORKER-CONTRACT.md:107` — "writes one run-notes line per message ID before it sends `--ack`. If the notes write fails, the batch is not acked."
3. `src/superclaude/core/WORKER-CONTRACT.md:108` — "An unknown type puts its sender in S11 and is shown to the person, never silently acked."; `src/superclaude/core/WORKER-CONTRACT.md:111` — "`heartbeat` updates the worker's heartbeat record and is never a stall proof"
4. `src/superclaude/core/WORKER-CONTRACT.md:113` — "After every wake or timeout, at most once every 5 minutes, the coordinator runs one sweep"; lines 102-117 contain no rule for a heartbeat-only batch and no rule that the wait stays armed (absence over the read range).
5. `src/superclaude/output-styles/pragmatic.md:22` — "EVERY response includes a DONE / NEXT table. The only exception is the sweep chat-summary exception defined in the four sub-bullets below."; `src/superclaude/output-styles/pragmatic.md:25` — "There is no general exemption for coordinators, for other skills or for file output."
6. `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-notification-coordinator.ts:64` — `if (consumers.length === 0) {` (the prompt path is taken only when no waiter covers the type); Orca source is an older checkout (commit dc57b3d6e8), running build unverified.
7. Transcript `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/f4243508-2d34-4861-b95b-8a2108d737b0.jsonl:2762` — Bash tool_use with `run_in_background:true`, description "Run an armed all-types wait loop for two hours and log each return raw" (line 2758 is the matching background peek logger).
8. Transcript `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/f4243508-2d34-4861-b95b-8a2108d737b0.jsonl:2021` — Monitor label "new non-heartbeat Orca messages"; line 2424 — "new worker questions, worker_done and escalations for run_194a4f5c4a71 (my own sends excluded)".
9. Command: `jq -r 'select(.raw.result.deliveryId!=null) | [.raw.result.deliveryId, .wait_returned, ([.raw.result.messages[]?.type]|unique|join("+"))] | @tsv' wait-log.jsonl | sort -u -k1,1 | cut -f3 | sort | uniq -c` (in /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/468/m1-m2-capture/) → 22 distinct deliveries: 11 heartbeat, 7 status, 2 worker_done, 1 question, 1 heartbeat+question+worker_done.
10. Command: user entries (string content) in the coordinator transcript at 20:02:50 to 20:04:35, 20:13:30 to 20:14:05 and 20:42:30 to 20:44:20 → owner turns at 20:03:10.003 ("why is 766 sitting idle?"), 20:04:07.707, 20:13:41.530, 20:42:47.469 and 20:43:41.104, each about 1 to 18 s from one of the five heartbeat-only deliveries at 20:03:13, 20:03:49, 20:13:45, 20:42:46 and 20:43:36.
11. Command: assistant replies with a DONE / NEXT table header, counted per window in the same transcript → 18:57:30Z to 20:02:40Z: 36 tables in 49 text replies (0.55 per minute); 20:02:40Z to 20:43:47Z: 20 tables in 24 text replies (0.49 per minute) (tier1-observation.md O5).
12. Command: for each of 16 "You have N orchestration message(s)" lines, `grep -oE '^--- msg_[0-9a-f]+ type=[a-z_]+'` over the first `tool_result` within the next 40 transcript lines → 10 readable: none heartbeat-only (heartbeat+question 1, heartbeat+status 1, status 3, question 3, status+worker_done 1, worker_done 1); 6 unreadable (tier1-observation.md O8). The count of 16 comes from SUMMARY.md and the 16 transcript lines named in the Tier 2 root-cause card; it was not independently cross-checked (a queue-operation echo at line 1671 was not classified).
13. `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-pointer-delivery.ts:42` — the pointer path returns early when the agent is not idle (further early returns at :71, :82, :87, :93-95); heartbeats created 20:01:26, 20:01:48 and 20:02:33 sat undelivered until 20:02:42 without a prompt (wait-log.jsonl line 1; "without a prompt" rests on the prompt list in O4 ending at 20:01:18, and the report does not show the agent was non-idle).
14. Command: `jq` over the coordinator transcript, entries of `.type=="user"` with string content between 2026-11-30T20:02:40 and 20:43:47, split on `startswith("<task-notification>")` → 17 other string entries (owner turns and two skill re-invocations) and 11 task notifications (Monitor events and agent notifications).

## Proposed Fix

No causal fix established. Next discriminating observation: run M1 prospectively on the real wake path. The coordinator leaves the all-nine wait unarmed on purpose for at least 60 minutes with no background loop or Monitor filter that acks heartbeats, logs `orca orchestration check --peek --json` unfiltered every 60 seconds, and then aligns each "You have N orchestration messages" line with the nearest peek sample and the next reply; it also records whether a table follows a heartbeat-only wake with no owner turn in the window (the `hb-only-wake-table` probe).

Conditional proposal (a proposal only, valid only if that capture shows heartbeat-only wakes or prompts that produce tables in volume; not applied, not offered for Tier 3 while the status is partial): the three Tier 2 cards and Tier 1 agree on one shape, planned within the owner's approval for planning only.
- In `src/superclaude/output-styles/pragmatic.md`, one named, presentation-only routine-check exemption beside the sweep exception: coordinator assignment explicit; the whole delivered batch heartbeat-only (every message type exactly `heartbeat`); no failure, block, question or decision type; run-notes line written and `--ack` done; sweep fired nothing; no owner turn. Change the "only exception" sentence at :22 accordingly. The quality-engineer card's cheapest form is a new `#### Routine orchestration checks` subsection plus a reworded :22, leaving the six qualifier sites untouched; the system-architect card words it as a silent turn.
- In `src/superclaude/core/WORKER-CONTRACT.md`, one bullet after :111 defining a heartbeat-only batch (record update, run-notes line, ack, re-arm, nothing printed), written without code spans that start with make, uv, sh or ./ (repo-setup gate, tests/skills/test_worker_contract.py:918-933).
- Tests: change only `tests/commands/test_sweep_command.py` :559-568 (the "only exception" substring), add one `RULE_PHRASES` entry in `tests/skills/test_worker_contract.py`, add a wording test file `tests/commands/test_routine_check_exemption.py`; run `tests/skills/test_review_severity_rule.py` as well; then `make sync-dev` and `make verify-sync`.

Scope the owner must choose (not decided here): (a) heartbeat-only batches only (the cards' recommendation); (b) also empty timeouts and routine status deliveries, as the 2026-11-09 owner note says; (c) the outstanding-decision ledger too (a separate feature). Also unverified: whether a coordinator turn with no text is accepted at all, and whether a silent routine turn drops the table's reminder of an earlier unanswered question.

**Files to change** (conditional): `src/superclaude/output-styles/pragmatic.md`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/commands/test_sweep_command.py`, `tests/skills/test_worker_contract.py`, new `tests/commands/test_routine_check_exemption.py`.

**Test to verify**: `uv run pytest tests/commands/test_sweep_command.py tests/commands/test_pragmatic_plain_english.py tests/skills/test_worker_contract.py tests/skills/test_review_severity_rule.py -v` should pass with the new pins. Wording can be pinned; whether the coordinator model stays silent and whether the printed rate falls cannot be regression-tested in this repo.

**Apply with**: not offered (status partial).

## Alternative Fixes Considered

- **Contract-only bullet, no style change** (from the system-architect card). Rejected: pragmatic.md:22 and :25 bind every reply, so the coordinator would get two conflicting rules.
- **Re-arm the all-types wait** (run 2 and Tier 1). Not chosen: it removes prompts (16 to 0) but did not remove printed tables (0.55 to 0.49 per minute).
- **Orca-side coalescing or a longer heartbeat interval**. Out of scope for this repo; the interval also moves Deadline W.
- **Decision ledger** as a separate feature: `src/superclaude/cli/observe/questions.py` never closes anything; issues 716-718.
- **A contract floor on worker heartbeat cadence** (Tier 2 root-cause card): one worker sent 8 of the first 9 heartbeats at 22 to 45 s intervals; a different fix and not the owner's target.

## Risk + Rollback

- **Likelihood of regression**: low in the wording; medium that the exemption never fires (the data shows heartbeat-only deliveries did not reach the model in the capture), and medium that a mis-scoped "heartbeat-only" test hides a decision-bearing message.
- **Test coverage of the changed code**: partial. Wording only; the pinned sweep tests need coordinated changes.
- **Rollback**: `git revert` of the style, contract and test edits.

## Follow-up tasks

- Capture M1 prospectively (wait unarmed, unfiltered peek log, per-minute alignment with transcript prompts). Suggested type: observability.
- Decide the exemption scope (a), (b) or (c) above and reconcile it with the owner note "Orchestration decision ledger only" of 2026-11-09. Suggested type: docs.
- Find out why one worker sent heartbeats at 22 to 45 s intervals (wait-log.jsonl). Suggested type: bug.
- Verify whether a coordinator turn with no text is accepted by Claude Code and by Orca. Suggested type: observability.
- Register `src/superclaude/hooks/scripts/pragmatic-subagent.js:7` and `src/superclaude/skills/sc-sweep-protocol/SKILL.md:33-35` as touch points in any plan. Suggested type: docs.

## Grounding Gaps

- The Orca source read is commit dc57b3d6e8 (an older checkout); the running build is unverified.
- M1 is approximate: the printed `check --peek` list may be later than the batch the prompt announced, the model's own `jq` filter was not read in full, and 6 of 16 prompts were unreadable; Orca does not record pointer injections.
- M3 is inconclusive: owner chat turns and the background wait loop confound it; one session, one window each.
- "0 prompts after arming" is also explained by the loop reading and acknowledging every message, and a prompt appeared at 20:56:39Z after the loop's last logged return (the stop is unobserved).
- Whether a coordinator turn with no text is accepted is unverified; the quality-engineer and system-architect cards were calibrated 0.30 partly for that.
- The Tier 2 system-architect card carries a worker-written Timestamp (21:10:00Z) later than the card's original write time (20:56:37Z) and than the clock at receipt (about 20:56Z), recorded as timestamp_invalid by the calibrator (C5); not load-bearing (against the card's current file time, after a repair edit, the validator found it inside tolerance).
- Evidence withdrawn in this run: the earlier reading that every armed-wait delivery woke the coordinator and was followed by a table (observation O7) was a time match confounded by owner turns, and was corrected in tier1-observation.md before any card relied on it in the report.
- test_review_severity_mapping.py and test_review_severity_rule.py were read by grep only; the test pins quoted from the quality-engineer card (test_sweep_command.py :552, :559, :622, :385) were not re-read by the orchestrator.
- The codegraph index was not used (markdown contract and out-of-repo TypeScript); the installed path of pragmatic.md under output-styles is unverified.
- Producer-menu citation check skipped (producers.md is empty by construction).

## Next Steps

- Run row M1 (clean per-prompt heartbeat-only share, prospective): wait unarmed on purpose for at least 60 minutes with `check --peek --json` logged unfiltered; outcomes more than half of prompts heartbeat-only = consistent, half or fewer = refuted, prompts that cannot be aligned = inconclusive. Pending reason: this worker may not drive another session.
- Run M3 on the real wake path: a heartbeat-only wake of the model with no owner turn in the window, and whether a table follows; true = the style rule is the cause of those tables, false = the exemption is not needed for them, unobserved = no qualifying wake. Pending reason: the capture design bypassed the real wake path.
- Linked enabling task (Task 1): record the baseline and window in the coordinator run notes (window 2026-11-30T18:57:30Z to 20:43:47Z; unarmed 16 prompts and 0.55 tables per minute; armed 0 prompts and 0.49 tables per minute); verification: counts, window and source written; rollback: delete the note.
- The owner chooses the exemption scope (a), (b) or (c) once M1 and M3 are in.
- After M1 and M3, re-run `/sc:troubleshoot "<same description>" --fix --scope src/superclaude/core/WORKER-CONTRACT.md --context <the new capture summary>`; until then apply nothing.

## Audit

- **Hypothesis cards**: .dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130204422/tier1-hypothesis.md, tier2-root-cause-analyst-hypothesis.md, tier2-quality-engineer-hypothesis.md, tier2-system-architect-hypothesis.md
- **Adversarial artifacts** (Tier 2 only): Not invoked — consensus on the fix shape (candidate-fixes.md); the unobserved variable is carried as pending measurements
- **Self-review** (Tier 2 only): Not run (no adversarial merge to review)
- **Task file** (Tier 3 only): none
- **Evidence validation**: .dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130204422/evidence-validation.md (first: 9 of 9 verified, A5 fired, A6 FAIL repaired) and evidence-validation-revalidation.md (A6 cleared, A5 remains, status partial)
- **Calibration**: tier1-calibration.md (0.58), tier2-root-cause-analyst-calibration.md (0.58), tier2-quality-engineer-calibration.md (0.30), tier2-system-architect-calibration.md (0.30), all in the same folder
- **Audit log**: .dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130204422/audit.log

## Pipeline Hardening Closure

Pipeline hardening not applicable: HC0 boundary scan, one row per trigger boundary — CLI/subprocess: the `orca` CLI is called only by prose instructions, not an escape; file/stdin/prompt delivery: the pointer is a prompt written by Orca, but no generated artifact is parsed and no defect escaped a gate; generated-artifact parser: none; gate/severity/status enum: none; duplicated evaluator: none; persisted/resume state: the ack and replay rule is read, not changed; review/audit selector: none; sibling pipeline: none; prior-escape unmask: none. The finding is a frequency and wording gap in a prose contract and a style rule, not a pipeline escape.
