# Hypothesis: a keep-armed plus heartbeat-batch clause is safe only if it is written as new bullets, treats "heartbeat-only" as every message having type `heartbeat`, and does not skip the sweep

**Agent**: quality-engineer (troubleshoot-analyst lens)
**Tier**: 2
**Timestamp**: 2026-11-30T13:06:30Z (persisted by the parent on receipt)
**Cause class**: Other (contract gap, plus test-coverage gap)
**Claim class**: `mixed` (doc_contract + runtime_behavior)
**Evidence class**: `source_static` (the `log_evidence` is Tier 1's and was not re-read)
**Verdict direction**: AFFIRM, with a narrowed fix
**consistency_with_docs**: aligned. All five edge cases below stay satisfiable, and no existing pin is touched.
runs-in=Orca runtime (producer) / coordinator session

producer-citation-check: skipped (producers table empty).

## Claim

Tier 1's Clause A (re-arm in the same step as ack or timeout) is safe. Clause B ("run no sweep") is not. The sweep at `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md:113` is a throttle of at most once per 5 minutes, not a per-wake cost, and it is the only place the S-state triggers run, for example "token unchanged for W while heartbeats arrive". Skipping it after heartbeat batches would stall detection for workers that only send heartbeats. A heartbeat-only batch should still be recorded per message ID and acked, then re-armed; the sweep stays on its own cadence.

## Evidence

behaviour-definition: row 6 (an unacked delivery is replayed); row 1 (a covering waiter suppresses the pointer) is taken from the Tier 1 card and not re-fetched.

- E1, WORKER-CONTRACT.md:106-110. 106: a Delivery is the whole FIFO batch, replayed until `--ack`. 107: one run-notes line per message ID before `--ack`; a failed notes write means no ack. 108: an unknown type is shown to the person and never silently acked. 110: the three-empty-waits rule.
- E2, :111. A `status` carrying an ack line goes to the ack rules; any other `status` is only logged.
- E3, :115-116. Deadline W is `max(10 min, 2 x median heartbeat interval)`; only a progress-token change counts as semantic. Interval data comes from per-arrival records, so those records must still be written for heartbeat-only batches.
- E4, :215. The stored `reply` type is `status` with subject "Re: Question".
- E5, `/home/coder/workspaces/worktrees/IronClaude/issue-468/tests/skills/test_worker_contract.py:25-567,856-867`. Pins are `RULE_PHRASES` entries and `_check_rule` asserts `phrase in text` on the single file at `CONTRACT_PATH` (line 19, `src/superclaude/core/WORKER-CONTRACT.md`). No per-copy or plugin check exists. Negative tests copy the file into `tmp_path` and delete phrases (:1175, :1245).
- E6, `/home/coder/workspaces/worktrees/IronClaude/issue-468/plugins`. A Glob for WORKER-CONTRACT.md found no plugin copy (hits are `src/...` and frozen `.dev/` snapshots). `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` mirrors a different file. A Makefile grep found no `core` or WORKER-CONTRACT line; `verify-sync` (Makefile:166) is described as comparing src/ with .claude/ and does not cover core docs (body not read). The installed `~/.claude/WORKER-CONTRACT.md` comes from `superclaude install`.

## Proposed Fix

Add new bullets after line 110 in WORKER-CONTRACT.md. Do not splice into lines 104, 106, 107 or 110, so the substrings pinned at test_worker_contract.py:206-209 survive.
- Re-arm the all-nine wait in the same step as `--ack` or a timeout. Never idle between waits on `--peek`/`--ack` polling.
- A batch is heartbeat-only only when every message has type `heartbeat`. Any other type, including an unknown one or a `status` (with or without an ack line), makes it a normal batch.
- A heartbeat-only batch still gets its heartbeat records updated (:111) and one run-notes line per message ID. Notes writing must tolerate a replayed ID. After the ack, the coordinator re-arms.
- A heartbeat-only batch is not an empty wait; it neither counts toward nor resets the three-empty-waits count.
- The sweep keeps its own 5-minute cadence.
- Avoid backtick spans starting with `make`, `uv`, `sh` and similar, and avoid `--setup`: `_check_repo_setup_gated` (:918-933) would demand the user-instruction gate phrase on that line.

Tests, all in `test_worker_contract.py`: a new `RULE_PHRASES` entry `liveness-heartbeat-batch` with phrases for the new bullets; a negative test that deletes each phrase through `_patched_copy`; a test that "every message has type" and "not an empty wait" appear in the same bullet; the existing `test_contract_states_rule[liveness-wait]` and `[wc12-ack-batch]` must still pass.

## Executable test available in this repo

No repo code runs `orca orchestration check`: the contract is prose read by a coordinator model, so batching, FIFO replay and timeouts cannot be run here; wording pins are the honest floor. The one runnable piece is `.dev/codegraph-migration/orchestration/wait-actionable.sh`: a loose dev script; `.gitignore` has no rule matching it and the session `git status` lists no untracked path under that folder, so it looks tracked (not confirmed without git); no other file references it. A shim test would copy it to `tmp_path`, put a fake `orca` and `jq` on PATH and check: a heartbeat-only delivery is acked with its `deliveryId`; a question or `worker_done` delivery is printed and not acked; `count=0` continues; a short deadline prints `{"timeout":true}`. The script waits on only `worker_done,escalation,question` and acks any delivery without an actionable message, so a `status` ack line, `decision_gate` or `merge_ready` in such a batch is logged to `messages.log` and acked with no person-visible delivery; a shim test would pin that gap. It exercises the script, not the shipped contract, and needs `jq`.

## Is the 50 percent target checkable?

- Baseline: 139 prompts from 2026-11-23T22:45Z to 2026-11-25T01:01Z is 26h16m, about 5.3 per hour (the Tier 1 card's "about 49 hours" is wrong).
- Checkable only as pointer prompts, by counting the "You have N orchestration message" user turns in a post-change coordinator transcript, normalised by worker count or messages delivered (the peak hour was 44).
- Wakes and printed DONE / NEXT output have no baseline, so a half-frequency claim on them is unmeasurable today.
- The edit only reaches sessions that load the new installed contract.

## Confidence

0.45. Evidence grounding 0.5; Runtime check 0.0 (nothing executable here); Symptom coverage 0.5; Reproducibility fit 0.0; Fix directness 1.0; Domain coherence 1.0. Self-cap 0.65 (runtime_behavior on source and doc evidence).

## Risks

A model may read "heartbeat-only" by subject or body and wrongly coalesce a `status` ack; the "every message has type" wording guards this. The new bullets add contract text without any runtime check that a coordinator follows them. Clause A does nothing for the per-heartbeat wake channel.

## If I'm wrong, it's probably because...

The noise the owner means is wakes or printed output, which this edit cannot reduce, and Orca would need to coalesce them.

## Falsification standard

A post-change coordinator transcript with the new bullets loaded that still shows pointer prompts at more than half the baseline rate (normalised), or an ack line lost in a heartbeat batch, refutes the fix.

## Alternatives considered

"Run no sweep" (Tier 1 Clause B): rejected, it starves stall detection. Fixing `wait-actionable.sh` for all nine types: a local tool outside `src/`, so it would not reach other coordinators.

## Grounding gaps

Not read: the Makefile `verify-sync` body, `test_worker_contract.py` lines 1047-4047 (grep hits only). Git tracking of `wait-actionable.sh` unconfirmed. No transcripts read; Orca's wait behaviour comes from Tier 1.
