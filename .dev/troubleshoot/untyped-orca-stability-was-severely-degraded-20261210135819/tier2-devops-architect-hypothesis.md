# Hypothesis: the trouble began before the update, not because of it; Orca did not change on Dec 8; the one update-linked change still running is the ask-net job, switched on at 21:43Z Dec 9

**Agent**: devops-architect (troubleshoot-analyst lens), persisted by parent on receipt
**Tier**: 2
**Timestamp**: 2026-12-10T14:25:00Z (as returned by the worker)
**Cause class**: Performance / resource (deployment-timeline attribution)
**Claim class**: mixed
**Evidence class**: log_evidence
**Verdict direction**: AFFIRM
**consistency_with_docs**: aligned (WORKER-CONTRACT.md:157; merged-requirements.md:236)
runs-in=Orca 1.4.245-aidev02.5fa1a6608658 @ Coder workspace container aidev02 on the Proxmox VM
environment-property: guest memory on Dec 8-9; discriminator rows D1, D2, D3

## Claim

"7.0" is a set of master merges on Dec 8 16:42Z-18:13Z (O7), not a tagged release (pyproject.toml:7 still reads 6.1.0; 7.0.0 is held for issue 1142). The Orca binary did not change (1.4.245, dated Nov 26, O7) and its GPU kill-9 events go back to Oct 27 (O4). The worst events (Dec 8 05:15-06:01 kills, Dec 9 15:26-15:49 kills, Orca unreachable 16:00-20:48) predate both the image rebuild (22:05-22:21 Dec 9) and the ask-net job (21:43 Dec 9) (O13, O14). The update most likely followed the instability as an attempted fix. The only Dec 8 code that changes Orca's workload is issue 980's ask-net job (src/superclaude/cli/asks/net.py:17-21), switched on at 21:43 while issue 1142 (the transcript-window fix that would affect its gate) was still held; its precheck has passed every run since (O8, O11).

## Evidence

| # | Kind | Source | Content |
|---|---|---|---|
| E1 | log_artifact | O3, O4, O7, O13, O14 | event order as above; since 02:03: 0 kills, 0 "not reachable", git 15-20 ms |
| E2 | source_citation | net.py:18-21, :44; WORKER-CONTRACT.md:153, :157 | */5 trigger, precheck, --model sonnet, --fresh-session |
| E3 | source_citation | relay.py:70-73, :214; probes.py:114 | coverage rule; gate; 256 KiB transcript tail keeps long transcripts "coverage unknown" (O11) |
| E4 | log_artifact | O8, O12 | 100/100 prechecks exit 0; 152 Coordinator sessions on 12-10 vs 1-26 a day 12-01..12-08 |

## Proposed Fix

Disable the ironclaude-ask-net automation until a precheck fix is in the CLI the workspace actually uses (owner decision, WORKER-CONTRACT.md:155). Merging a fix to master alone does not reach the running workspace (updates arrive via the Coder template). Rollback: a deliberate Orca edit; install-net never re-enables a disabled job (net.py:81). Check: Coordinator session-created events fall from ~12/h to ~0; net-status reports a lapse (WORKER-CONTRACT.md:158), which is expected.

## Confidence

Self-reported 0.6 (grounding 1.0, runtime 0.5, coverage 0.5, reproducibility 0.5, fix directness 0.5, coherence 1.0).

## Risks

- With the job off, an ask in a sibling worktree can miss the 10-minute limit.
- If the owner's "update" was the 07:04 restart, Dec 9 daytime failures could postdate new code.

## If I'm wrong it's probably because...

The pre-22:05 workspace already ran master code (install-net worked at 21:43), so another Dec 8 change (e.g. ccsession-models.json) added load during the Dec 9 daytime.

## Falsification standard

Discriminator: did Orca or the superclaude CLI change across the 12-09 07:04 and 22:21 startups? Probe: Orca version per startup plus the Coder build history. If a template update at or before 07:04 Dec 9 carried the Dec 8 master code, "unchanged before 22:05" is false.

## Alternatives considered

Dec 8 code made Orca crash: rejected (binary unchanged; kills before merge and rebuild). ccsession-models.json change raised load: not ruled out. Image rebuild caused trouble: rejected (no failures since 02:03).

## Grounding gaps

Which binary ran install-net at 21:43; Coder template version per restart; no kernel OOM record; whether the 1142 window change is in the installed CLI.
