# Hypothesis: a doc-only coalescing rule cannot satisfy issue 468's done-when, because the repo has no executable wait to test and no baseline to measure against

**Agent**: troubleshoot-analyst (lens: quality-engineer, edge cases and testability)
**Tier**: 2
**Timestamp**: 2026-11-30T03:14:22Z (persisted by the parent on receipt)
**Cause class**: Other (missing test seam and missing measurement)
**Claim class**: `doc_contract`
**Evidence class**: `source_static`
**Verdict direction**: AFFIRM (Tier 1's contract gap is real, but a doc-only fix is under-specified and untestable as the done-when requires)
**consistency_with_docs**: aligned. The fix keeps heartbeat in the wake set, persist-before-ack and no silent ack of unknown types.
runs-in=Orca runtime (producer) / coordinator session

## Claim

The wait loop is prose in `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md` that a coordinator model executes. No repo code runs it, so batching, FIFO ack/replay, timeouts and decision delivery cannot get a runtime regression test here. Only the wording can be pinned, and a coalescing sentence is safe only if it is conditioned on the batch's content, not on its type mix. Otherwise it loses acks or hides non-heartbeat mail.

## Evidence

**(1) Edge cases a doc-only coalescing rule would break.** All from WORKER-CONTRACT.md.
- Lines 106 and 107: the Delivery is the whole FIFO batch, and one run-notes line per message ID is written before `--ack`. A rule saying "a heartbeat-only batch prints nothing" must still require the notes line and the ack.
- Line 111: a `status` with an ack line goes to the ack rules (WC-12). A `status` is not a `heartbeat`, so "heartbeat-only" has to be decided from each message's `type` field, never from a short body or the subject.
- Line 215: `reply` is stored as type `status` with subject "Re: Question". A batch of such replies is not heartbeat-only and must not be coalesced (already flagged UNVERIFIED).
- Line 108: an unknown type puts the sender in S11 and is shown to the person. Heartbeats plus one unknown type is mixed and must stay prompt.
- Line 110: three empty waits trigger `worker-list`. A heartbeat-only delivery is not an empty wait (count > 0); left unsaid, a coordinator will read heartbeat acks as empty waits or never count them, and the `worker-list` check silently stops firing. Real ambiguity.
- Lines 111, 113, 115: heartbeat arrival times feed the heartbeat record and W (`max(10 min, 2 x observed median heartbeat interval)`). Coalescing must keep recording each arrival, and may only drop printed DONE/NEXT output.
- Lines 116 and 111: arrival is "never a semantic change"; heartbeats are never stall proofs. Compatible with coalescing.

**(2) Substrings in the `liveness-wait` pin a new rule must keep.** /home/coder/workspaces/worktrees/IronClaude/issue-468/tests/skills/test_worker_contract.py:202-211: `### Liveness supervision`; the full nine-type `orca orchestration check --wait --types ... --timeout-ms 300000` string; `A returned Delivery is the whole FIFO batch, replayed until `--ack``; `writes one run-notes line per message ID before it sends `--ack``; `After three empty waits in a row, the coordinator enumerates its workers with `worker-list``.
Neighbouring pins: test lines 212-222 (`at most once every 5 minutes, the coordinator runs one sweep`, `A message arrival or a repeated identical read is not one`, the S9/S10/S11 rows, `Token unchanged for W while heartbeats arrive, or the S3 trigger fires;`); 193-201 (`Context exhaustion, heartbeats and the coordinator's own nudges are not stall proofs`); 170-174 (WC-16 `On every coordinator wake`, `It never stops watching on its own`). New rules go in as new sentences, not as edits inside these strings. Whether a plugin mirror or byte-for-byte copy test covers WORKER-CONTRACT.md: unverified.

**(3) Where a regression test can live.** No repo code runs the wait. `.dev/codegraph-migration/orchestration/wait-actionable.sh` is a local bash loop calling the `orca` CLI and `jq`; it is not a unit under test (no injectable `orca`, writes `messages.log` next to itself) and it contradicts the contract (line 8 waits on only `worker_done,escalation,question`; lines 17-18 ack heartbeat-only deliveries without notes; line 14 drops heartbeat bodies). Whether git tracks it is unverified (no shell; `git status` showed only the two new `.dev` folders untracked; parent ignore rules not checked). The only executable seam is a fake `orca` shim on PATH replaying canned JSON, with a pytest running a script against it; that tests the script, not the model-run contract.

**(4) The 50 percent target.** Not checkable today: the producer logs nothing (diagnosability-context.md, S10). A baseline must come from coordinator transcripts (prompts per hour before and after). Wording that cuts printed output does not cut pointer injection unless Tier 1's mechanism is right.

## Proposed Fix

One edit set, `WORKER-CONTRACT.md`, then `make sync-dev`:
- Add one bullet after line 107: "A batch is heartbeat-only only if every message's `type` is `heartbeat`. For such a batch the coordinator still updates each heartbeat record and writes one run-notes line per message ID, then acks and re-arms the same all-types wait, and prints nothing. Any other type, including a `status` with an ack line, a stored `reply`, or an unknown type, makes the batch ordinary. A heartbeat-only delivery is not an empty wait."
- Add the outstanding-decision paragraph separately.
Tests: extend the `liveness-wait` pin with the new bullet's exact phrases; keep the five existing substrings; add a negative pin that the nine-type `--types` string is unchanged; repair or delete `wait-actionable.sh`; run `uv run pytest tests/skills/test_worker_contract.py -v` and `make verify-sync`. Runtime checks for batching, FIFO replay, timeouts and prompt delivery stay untestable in this repo until a shim exists; the report must say so.

## Confidence

Self-reported 0.55. Evidence grounding 1.0 (contract and test lines Read); Runtime check 0.0; Symptom coverage 0.5 (output noise, not pointer frequency); Reproducibility fit 0.0 (no baseline); Fix directness 0.5; Domain coherence 1.0. Capped at 0.65.

## Risks

A pin on the new wording proves only that the text exists. The "three empty waits" ambiguity may be resolved the wrong way. If the pointer comes from an unarmed waiter (Tier 1), the bullet reduces output only.

## If I'm wrong, it's probably because...

The prompts are the all-types wait waking per heartbeat by design, so no wording reduces wake count; a producer-side coalescing change in Orca would then be the only real fix.

## Falsification standard

A coordinator transcript with tool-call timestamps showing pointer prompts at an unchanged rate after the bullet is added, or a pointer shown while an all-nine-type wait was continuously armed, falsifies this fix. Both pending: no transcript supplied.

## Alternatives considered

Fix only `wait-actionable.sh` (rejected: local tooling, not the contract). Add a shim test harness (deferred: needs an `orca` CLI contract not in this repo).

## Grounding gaps

No shell: git tracking of `wait-actionable.sh` and any plugin mirror unverified. Producers table empty: producer-citation check skipped. Diagnosability verdict: insufficient (no baseline, producer logs nothing). No codegraph used.
