# Hypothesis: the printed tables come from the style rule at pragmatic.md:22, so the fix is a named silent-turn exemption in the style, plus a contract bullet that defines a heartbeat-only batch

**Agent**: system-architect (cross-component options), Tier 2, Wave 3
**Tier**: 2
**Timestamp**: 2026-11-30T21:10:00Z (as returned by the worker; the clock at receipt read about 20:56Z, so this value is later than the card's mtime and is a worker-written time, not a captured one)
**Cause class**: Documented-behavior mismatch (style rule applied to every reply, with no routine-check case)
**Claim class**: `mixed` (`doc_contract` plus `runtime_behavior`: how the coordinator session obeys the loaded style)
**Evidence class**: `source_static` (observations O5 and O7 are supplied by the parent, not run by the worker)
**Verdict direction**: `AFFIRM`
**Consistency with docs**: conflicts. The fix amends a pinned rule: pragmatic.md:22 says "The only exception is the sweep chat-summary exception", and :25 says "There is no general exemption for coordinators". The owner approved the amendment for planning only. WORKER-CONTRACT.md and the architecture reference say nothing on tables or coalescing.
runs-in=coordinator Claude session
runs-in=Orca main process

## Claim

The printed tables follow from `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/output-styles/pragmatic.md:22` ("EVERY response includes a DONE / NEXT table"). No coordinator, heartbeat or routine-check case exists in the style. The contract never says what to print for a heartbeat-only batch. The smallest change that reaches the owner's target is one named exemption in the style, and the cleanest wording defines a silent turn instead of a reduced reply. A contract bullet then says what a heartbeat-only batch is and how to handle it.

## Evidence

- `pragmatic.md:22` - "EVERY response includes a DONE / NEXT table. The only exception is the sweep chat-summary exception defined in the four sub-bullets below." Read in full by the worker.
- `pragmatic.md:25` - "There is no general exemption for coordinators, for other skills or for file output." This blocks F2 (contract-only).
- `pragmatic.md:26` - the exception is "a chat-presentation exception only". A new one must keep that shape.
- `pragmatic.md:62`, `:67`, `:69`, `:78`, `:89`, `:106` - six sites say "Except for the sweep chat-summary exception above,". The sweep tests pin this text (grep hits on test_sweep_command.py:38, :562, :579, :584, :592, :598, :610; the count of 6 at :622 comes from doc-context).
- `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md:104-111` - the nine-type wait; whole FIFO batch handled and replayed until `--ack` (:106); one run-notes line per message ID before `--ack` (:107); `heartbeat` only updates the heartbeat record (:111). Nothing says to print or not to print; a grep for silent/print found no rule on coordinator output.
- `WORKER-CONTRACT.md:307` - WC-16: "When a wait on Orca expires, the coordinator re-arms it." A heartbeat-only batch can therefore be handled with tool calls only: run-notes, ack, re-arm.
- Observation O7 (supplied): 10 of 10 heartbeat-only deliveries with a reply were followed by a table; 5 of them not shared with any other delivery.

## Option comparison

| Option | Verdict | Reason |
|---|---|---|
| F1 style exemption plus contract bullet | Viable, in the recommended form | Only route that reaches the target; needs coordinated edits to the pinned lines 22 and 23-26 and their tests |
| F2 contract only | Reject | The contract is a second loaded document; pragmatic.md:22 and :25 bind every reply, so the coordinator gets two conflicting rules |
| F3 silent turn, no style change | Reject as stated | The contract does not forbid a tool-only turn, but "EVERY response" at :22 still reads against it; the Orca side of a text-less turn is UNVERIFIED |
| F4 Orca coalescing or longer heartbeat interval | Out of scope | Runs in the Orca main process; lengthening the interval also moves Deadline W (2 x median heartbeat interval, :115) |
| F5 decision ledger | Separate feature | `src/superclaude/cli/observe/questions.py:1-8` says "no closure source exists, so nothing is ever closed"; issues 716-718 own it |

F3 is not independent of F1: without a style sentence, "no text turn" has no standing under :22.

## Proposed Fix (one)

Add a second named exemption to pragmatic.md, worded as a silent turn instead of a reply that omits the table. It applies only when all of these hold:
- The current session has an explicit coordinator assignment.
- A routine orchestration check returned a batch containing only `heartbeat` messages.
- Every message was logged to run-notes and acked under WORKER-CONTRACT.md:107.
- The wait was re-armed.

In that case the coordinator prints no chat text. A mixed batch, any other message type, a failure, a blocker, an unknown type, a decision request or an owner chat turn takes the ordinary table.

Files:
- `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/output-styles/pragmatic.md` - change the "only exception" sentence at :22 to name two exceptions, and add one sub-bullet beside :23-:26 (presentation-only, not inferred from peer text per :24).
- `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md` - one bullet under Liveness supervision defining a heartbeat-only batch (:106-:111) and the order: run-notes line per ID, ack, re-arm in the same turn. Avoid the code spans listed at test_worker_contract.py:918-933.
- `/home/coder/workspaces/worktrees/IronClaude/issue-468/tests/commands/test_sweep_command.py` - update the pins at about :552-:562.
- Because the new case is "no reply at all", the six qualifier sites (:62-:106) and the count of 6 (:622) may stay unchanged. This is a design inference not checked against the tests; the plan must confirm it.

Scope boundary: heartbeat-only batches with no decision. Excludes the ledger, Orca changes, timeouts, status deliveries and pointer prompts. Edit `src/superclaude` only, then `make sync-dev` and `make verify-sync`.

## Memory reconciliation

Memory `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/orchestration-decision-ledger-only.md` (2026-11-09, 21 days old) is broader than the decision in force: heartbeats, timeouts and status updates, plus an on-disk ledger of outstanding user decisions. The decision in force is heartbeat-only with no decision, planning only.

The owner must choose one:
- (a) Heartbeat-only batches only. Recommended and the plan's scope.
- (b) Also empty timeouts and routine status deliveries. Matches the memory and removes more noise. O2 counts 19 empty returns and 7 status-only returns against 11 heartbeat-only; one status reply (77d887) already had no table.
- (c) The ledger as well. This is the F5 feature and needs its own issue.

## Confidence

Self-reported: 0.55. The `runtime_behavior` aspect rests on `source_static` evidence, so the cap is 0.65.
- Evidence grounding 0.5 (style and contract text read, tests only grep-observed); Runtime check 0.5 (O7 supplied; no post-change run); Symptom coverage 0.5 (printed tables only, not pointer prompts); Reproducibility fit 0.5 (10 of 10 tables, matched by time only); Fix directness 0.5 (one exemption plus one bullet; test pins need care); Domain coherence 1.0 (style and contract both in this repo).

## Risks

- A silent turn may not be honoured if Claude Code needs a final text block per turn. UNVERIFIED and the main risk.
- A mis-scoped "heartbeat-only" test could silence a batch that also carries a `question` or `worker_done`; the contract bullet must key on the whole batch.
- Pinned tests fail until the style tests are updated together.
- Silent heartbeats hide stalls from the person; the heartbeat is already "never a stall proof" (:111), and run-notes still record every message.

## If I'm wrong, it's probably because...

The coordinator prints a text reply on every wake for reasons other than the style rule, such as relaying results or answering owner turns, so an exemption would trim the table but not the reply.

## Falsification standard

# Discriminator: post-change text after a heartbeat-only delivery

Hypothesis A: the style rule at pragmatic.md:22 drives the table after heartbeat-only deliveries, and the silent-turn exemption removes it.
Hypothesis B: the coordinator replies to every wake regardless of the style, so the exemption leaves a text reply.
Observable that differs: `text-after-hb-only` is true when an assistant entry with a text block follows, within 120 s, a delivery that holds only `heartbeat` messages, with no other delivery and no owner turn in that window. Emitted in the coordinator transcript (f4243508-2d34-4861-b95b-8a2108d737b0.jsonl or the next session's), joined to wait-log.jsonl by `deliveryId`.
Exact probe: the O7 `jq` join, run on deliveries after the change ships. A complete capture reduces to true or false; an empty, partial or error capture is unobserved.
Primitive under dispute, fetched verbatim: pragmatic.md:22 ("EVERY response includes a DONE / NEXT table. The only exception is the sweep chat-summary exception ..."). How a Claude Code coordinator ends a turn with tool calls only is UNVERIFIED and not fetched.
Reference-context value: n/a
Reference note (orchestrator repair of assertion A6): the worker's original reference value `true` came from O7, which was withdrawn as confounded by owner turns; no separate reference-arm capture exists, so the value is n/a with first_instrumented_run=true for this probe (first written in this run, never run; audit.log records the evidence). Pre-change data cannot separate A from B because both predict text.
Pre-registered outcome table:
| Probe result | A | B |
|---|---|---|
| true (text, with a table) | refuted: exemption not honoured | consistent |
| true (text, no table) | inconclusive: the target (tables) is met, the reply remains | consistent |
| false | consistent | refuted |
Falsifier sentence: "If text-after-hb-only=true with a table on the next qualifying delivery, A is false."
Self-consistency: the reference arm is the observed O7 value; a post-change `true` with a table matches it, so the exemption was not applied or not honoured, not a probe fault. `consistent` is compatibility, not confirmation.

## Evidence classification

- **Claim class**: `mixed`. **Evidence class**: `source_static`. **Runtime check performed?**: no. **Verdict**: AFFIRM, so no REFUTE coverage statement.

## Alternatives considered

- F2 contract-only: rejected (conflicts with pragmatic.md:22 and :25). F3 no-style silent turn: rejected as stated, folded into F1's recommended wording. F4 and F5: out of scope, named for the plan's follow-ups.

## Grounding gaps

- Whether Orca or Claude Code allows a coordinator turn with no text is UNVERIFIED.
- The exact test assertions were only grep-observed, so the "six sites can stay" inference is unconfirmed.
- Installed path of pragmatic.md is UNVERIFIED (doc-context).
- O7 matches replies by time only, so owner turns may confound it.
- M1 is unobserved.
- diagnosability-context.md and diagnosability-tasklist.md were not read by the worker.
- producers.md is empty by construction, so the producer-citation check is skipped.
