# Hypothesis: the ask-net load (about 2-5 GB, well under one CPU core) is too small to destabilise a 108 GB VM; since the balloon was removed no captured metric shows instability; the Dec 9 stalls needed a VM already within about 1 GB of running out of memory

**Agent**: performance-engineer (troubleshoot-analyst lens), persisted by parent on receipt
**Tier**: 2
**Timestamp**: 2026-12-10T14:25:00Z (as returned by the worker)
**Cause class**: Performance / resource
**Claim class**: mixed
**Evidence class**: log_evidence
**Verdict direction**: AFFIRM
**consistency_with_docs**: aligned (WORKER-CONTRACT.md:153, :157; no session or memory budget documented; merged-requirements.md:236 expected sessions only when there is something to relay)
runs-in=Orca 1.4.245-aidev02.5fa1a6608658 @ Coder workspace container aidev02 on the Proxmox VM
environment-property: guest memory on Dec 8-9; discriminator rows D1, D2, D3
behaviour-definition: row 1

## Claim

Relay sessions cost about 0.66-1.07 GB each, 3-5 alive: 2.0-5.3 GB (1.8-4.9% of 107995 MB) plus a 40 s sweep every 300 s (O8, O9, O11, O12). With 108 GB there is no trace of it: git 15-20 ms, pressure 0, no kills, no "not reachable" (O1, O4, O6, O14). At 21:47:45 Dec 9 at most one relay existed; for it to push `git worktree list` past 90 s the guest must already have been near exhaustion; kills at 15:26-15:49 predate ask-net. The guest memory limit was the binding constraint. What remains after the fix is waste plus visible session churn, not resource instability.

## Evidence

- O9: claude 5247 MB/11 = 477 MB; codegraph serve 128 MB; watchdog 52 MB; one relay about 0.66 GB; subtrees 695-1066 MB (O12).
- O12: lifetime 922 s, 3-4 alive; O8: 5 at 13:58; 152 sessions on 12-10; load 2.24 on 28 CPUs (O1).
- O1: used 11.9 GB, available 96 GB, cgroup peak 29.9 GB incl. cache, swap 0, pressure 0.
- src/superclaude/cli/asks/relay.py:214 gate always opens with complete=false (O11).

## Proposed Fix

No new stability fix; the memory change removed the binding constraint. Endorses Tier 1's precheck filter to cut waste.

## Confidence

Self-reported 0.6 (grounding 1.0, runtime 0.5, coverage 0.5, reproducibility 0.5, fix directness 0.5, coherence 1.0).

## Risks

- Possible orphaned relay: one started 03:41 still alive at 13:58 while paired lifetimes max 925 s (parent note: that process is this troubleshooting session, launched as a relay and then used interactively; not an orphan).
- Sweep IO cost not measured.

## If I'm wrong it's probably because...

The instability the owner sees is in the Orca client (UI hangs, dropped terminals, ~12 tab opens/closes per hour) and no captured metric records it.

## Falsification standard

Over 24-48 h with balloon off and ask-net unchanged: a new GPU killed/9 breadcrumb, a "not reachable" line, a shell-ready-timeout, an hourly git.exec max above 10 s, memory pressure or oom_kill > 0, or a growing count of relay processes older than 20 min refutes the claim.

## Alternatives considered

Ask-net alone caused the Dec 9 21:47 stall: rejected (added at most ~0.7-1.4 GB; earlier kills and hang). 7.0 code raised per-session memory: not separable (CLI 6.1.0, O7).

## Grounding gaps

Guest memory under the balloon unknown (D2); no kernel OOM record (D1); sweep CPU/IO not measured.
