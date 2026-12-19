# Hypothesis (revision 2): the VM had memory ballooning on until the Dec 10 change, which kept Orca's GPU helper exposed to kill-9 whenever memory got tight; Dec 8-9 load pushed it into severe failure, and from 21:43Z Dec 9 the new ask-net job (a fresh Claude session every 5 minutes, because its precheck never says "nothing to do") added to it; with ballooning off, the ask-net churn is what remains

**Agent**: root-cause-analyst (troubleshoot-analyst lens), persisted by parent on receipt
**Revision note**: revised after the owner, by resuming this agent from its transcript view, corrected the symptom: ballooning was ON until the 2026-12-10 change (not "always off"). Revision 1 is superseded; its calibration (tier1-calibration.md, 0.58) is a retained upper bound.
**Tier**: 1
**Timestamp**: 2026-12-10T14:25:00Z (as returned by the worker)
**Cause class**: Performance / resource
**Claim class**: mixed
**Evidence class**: log_evidence
**Verdict direction**: AFFIRM
**consistency_with_docs**: aligned (check() behaves as WORKER-CONTRACT.md:157 says; that rule defeats the intent at merged-requirements.md:236)
runs-in=Orca 1.4.245-aidev02.5fa1a6608658 @ Coder workspace container aidev02 on the Proxmox VM
environment-property: guest memory while ballooning was on (until the Dec 10 change); discriminator rows D1, D2, D3
behaviour-definition: row 1

## Claim

(a) Before the fix: ballooning was on all along (owner, 2026-12-10), matching GPU kill-9 bursts since 10-27 (O4) as a long-standing background rate, not something new in 7.0. What changed on Dec 8-9 was load: 24 "process growth not ok" warnings on 12-09 vs 1-13 on earlier days (O5); 24 sessions on 12-09 (O8); from 21:43Z the ask-net job, a fresh Sonnet session plus a 40 s sweep every 5 minutes (O8, O11). Within minutes: `git worktree list` 90-110 s, shells missing the 15 s limit, GPU kills at 21:50 and 21:55 (O4, O6). Turning ballooning off removed the amplifier: no kills and memory pressure 0 since (O1, O4).
(b) What remains: check() returns 0 every run because ask coverage is always incomplete (O11); 3-4 relay sessions are always alive. With ballooning back on, that churn would expose the GPU helper again.

## Evidence

- src/superclaude/cli/asks/relay.py:214 `return 0 if (pending or not complete) else 1`; relay.py:70-73 `return complete is not True`.
- src/superclaude/cli/sweep/report.py:916 `"complete": not unknown and not unscanned`.
- O11, O8: complete=false, 249 unknown rows, 2 asks; 100/100 prechecks exit 0; 152 Coordinator sessions on 12-10; WARN 5 sessions at 13:50, 13:55.
- Kill bursts with ballooning on: 10-27, 11-09, 11-13, 11-19, 11-24, 11-25, 12-02, 12-04, 12-08, 12-09 (O4); high process-growth counts on some of those days (11-24: 13, 12-09: 24; O5). Since 02:03Z with ballooning off: no kills, git 15-20 ms, 96 GB available (O1, O6).

## Proposed Fix

(Unchanged from revision 1.) Filter unknown-coverage rows through the own-project/sibling rule (report.py `_ask_coverage` emits project_key; relay.py `coverage_unknown` filters). Test beside tests/asks/test_asks.py:241. Stopgaps (owner, WORKER-CONTRACT.md:155): pause the job or move to */10; close leftover relay sessions.
(Parent note: O15/O16 show the unknown rows are this project's own relay sessions, so this filter removes none of them; see candidate-fixes.md.)

## Confidence

Self-reported 0.6 (grounding 1.0, runtime 0.5, coverage 0.5, reproducibility 0.5, fix directness 0.5, coherence 1.0).

## Risks

- If the unknown rows belong to the Coordinator project (e.g. the relay sessions' own transcripts), the fix changes nothing.
- Dropping a sibling worktree's row by mistake could make an ask miss the 10-minute limit.
- Turning ballooning back on, or a minimum below peak need, would probably bring the kills back.

## If I'm wrong it's probably because...

The extra Dec 8-9 load came from heavy worker or paid-run sessions, or other VMs pulling memory through the balloon, not ask-net; ask-net is then a minor residual.

## Falsification standard

(b): disable ask-net 24 h with ballooning off; new GPU kill-9 breadcrumbs, shell-ready-timeout, or an hourly git.exec max above 10 s refutes "ask-net is what remains".
(a): D1 shows no OOM-kill lines at 2026-12-09 15:26, 15:48, 21:50, 21:55, or the Proxmox balloon history shows the VM was never squeezed below its assigned memory on Dec 8-9 -> memory reading false.

## Alternatives considered

- 7.0 code crashes Orca directly: rejected (kills before 7.0 reached master and before the image rebuild; same kills since 10-27).
- Other VMs on the host raised pressure so the balloon inflated more: not ruled out (needs host memory history, revised D2).
- Heavy worker/paid sessions Dec 8-9: plausible, not separable before 21:43Z.

## Grounding gaps

Diagnosability partial; balloon-on is the owner's word, how far it inflated is unobserved; projects of the unknown rows (worker did not see O15/O16); relay lifetime cap not observed; trigger of the Dec 9 16:00-20:48 hang not identified.
