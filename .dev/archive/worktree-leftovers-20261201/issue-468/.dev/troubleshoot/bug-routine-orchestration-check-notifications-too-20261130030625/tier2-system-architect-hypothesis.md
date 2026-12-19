# Hypothesis: the fix splits into three layers, and only the doc layer is in this repo. Lowering the heartbeat interval alone is not safe, because it collides with the contract's L5 deadline.

**Agent**: troubleshoot-analyst (lens: system-architect, Tier 2)
**Tier**: 2
**Timestamp**: 2026-11-30T03:14:38Z (persisted by the parent on receipt)
**Cause class**: Other (cross-component: Orca producer, in-repo contract, in-repo output style)
**Claim class**: `mixed`
**Evidence class**: `source_static`
**Verdict direction**: AFFIRM
**consistency_with_docs**: aligned. The proposal keeps heartbeat in the wake set, keeps persist-before-ack, and never silently acks unknown types. One conflict found, see Claim item 2.
runs-in=Orca runtime (producer) / coordinator session

## Claim

1. **Frequency levers.** Three. (a) Orca's `orchestrationHeartbeatIntervalMinutes` (1-60, default 5) and `orchestrationHeartbeatsEnabled`, in `/home/coder/workspaces/IronOrca/src/shared/orchestration-heartbeat.ts:4-12` and `/home/coder/workspaces/IronOrca/src/shared/default-global-settings.ts:155-156`: Orca code and the person's settings; this repo cannot change them. The file's own comment says the stale-worker warning fires after two missed intervals (line 9). (b) The coordinator's wait shape and sweep cadence, `src/superclaude/core/WORKER-CONTRACT.md:104` and `:113`: in this repo. (c) The Orca pointer gate and heartbeat send path: Orca-owned.
2. **A 10 minute interval vs deadline W.** W (`WORKER-CONTRACT.md:115`) is `max(10 min, 2 x median interval)`: 10 at a 5 minute interval; 20 at 10 minutes. Line 117 sets "a named state or an L5 report by 15 minutes after the last semantic change" and the startup grace is 10 minutes, so with a 10 minute interval W (20) exceeds the 15 minute L5 mark and the contract contradicts itself. Raising the interval is not free; the ceiling is about 7 minutes (2 x 7 = 14 < 15). Derived figure, not tested. A longer interval also does not reduce `--timeout-ms 300000` (line 104) or the once-per-5-minutes sweep (line 113); only the pointer path and the heartbeat wake count shrink with it.
3. **Ledger.** No existing decision ledger, question store or dashboard in `src` or `docs` (a glob for `*dashboard*` under `src` returns nothing; a regex for ledger and question-store phrases finds no hit in `src` or `docs`). The only `.dev/tasks/to-do` hit is `.dev/tasks/to-do/TASK-RESEARCH-sub-orchestrator-mode-20261108-181115/research/returned/web-03-returned-findings.json:3` (matches "decision ledger"; context not read). The 2026-11-24 comment's "reuse candidate" is not in this repo or not under those names (the comment itself was not read). The ledger belongs to the dashboard line of work (issues 716-718 per the summary; 718 is the dashboard): a separate feature. This issue can only state the rule "outstanding user decisions only".
4. **Where the noise rule lives.** The DONE / NEXT table comes from `src/superclaude/output-styles/pragmatic.md:22`: "EVERY response includes a DONE / NEXT table." Its only exemption (lines 23-26) is the `/sc:sweep` final reply. A coordinator handling a heartbeat batch is not covered, so the style forces a table on every routine check, and the contract cannot override the style. The noise rule is therefore a change to pragmatic.md (or whichever style the coordinator runs under; not checked).

## Evidence

- `src/superclaude/core/WORKER-CONTRACT.md:104` lists the nine types and `--timeout-ms 300000`; `:113` limits the sweep to once per 5 minutes; `:115` defines W; `:117` sets the 15 minute L5 mark.
- `/home/coder/workspaces/IronOrca/src/shared/orchestration-heartbeat.ts:4-12`; `default-global-settings.ts:155-156`.
- `src/superclaude/output-styles/pragmatic.md:22-26`: the DONE / NEXT rule and its single exemption.

## Proposed Fix (one)

A layered fix. Measure first.
- **In this repo now** (all in `src`, then `make sync-dev`):
  1. Add the heartbeat-only batch rule to `WORKER-CONTRACT.md` after line 111: update the records, write one run-notes line per message ID, ack, re-arm the all-nine-type wait, run no sweep, print nothing; the wait stays armed and heartbeat never leaves the wake set. One more sentence: if the heartbeat interval is above about 7 minutes, W must be re-derived against the 15 minute L5 mark.
  2. Add a coordinator output exemption to `pragmatic.md`, next to line 23, covering routine batches: heartbeat-only batches print nothing; a batch with any decision-relevant item prints that item and the outstanding decision list, not an empty notice. This is the real fix for the DONE / NEXT noise.
  3. Extend `tests/skills/test_worker_contract.py` with the new wording; record the baseline (messages per hour before the change) in the issue.
- **Separate issue:** the decision ledger store (716-718 territory); clears only on a real user answer, never counts an automated event as consent.
- **Orca / person's settings:** raise the interval to 6 or 7 minutes if the person agrees. Any Orca change to batch heartbeats in the pointer is an Orca change.

## Confidence

0.45. Structure follows from sources read; the halving is unmeasured; the Orca build is UNVERIFIED; the issue comment and the web-03 context were not read. Evidence grounding 0.5; Runtime check 0.0; Symptom coverage 0.5; Reproducibility fit 0.0; Fix directness 0.5; Domain coherence 1.0. Self-cap 0.65 applies.

## Risks

Editing `pragmatic.md` affects every session using it, so the exemption must be keyed to an established coordinator assignment as lines 23-24 do. A silent heartbeat rule could hide a worker that went quiet, so the sweep must stay the stall check. A 6 to 7 minute interval gives only a 20 to 40 percent cut by itself, below the 50 percent target.

## If I'm wrong, it's probably because...

The noise is mostly the all-types wait waking per heartbeat, so more pointers are not the issue and the doc rules do not halve anything; or the coordinator runs under a different output style than `pragmatic.md`.

## Falsification standard

A baseline count of coordinator turns per hour, split by cause (pointer, wake, sweep). If the heartbeat-only share is under 50 percent of turns, no heartbeat-only rule can reach the target. Unobserved today; no transcript supplied.

## Evidence classification

Claim class mixed (contract gap plus dispatch behaviour); evidence class source_static; runtime check performed: no; coverage statement not applicable (AFFIRM).

## Alternatives considered

Interval change alone: rejected (breaks the L5 mark above about 7 minutes; does not cut wakes or sweeps). Put the noise rule in the contract: rejected (the style at `pragmatic.md:22` overrides it).

## Grounding gaps

Producer-citation check skipped (empty Producers table). Not read: the 2026-11-24 issue comment, the web-03 context, the coordinator's actual output style, other styles. Running Orca build UNVERIFIED. Diagnosability verdict insufficient (no baseline). Ledger search used names only. The 7 minute ceiling is arithmetic, not a measured value. No codegraph.
