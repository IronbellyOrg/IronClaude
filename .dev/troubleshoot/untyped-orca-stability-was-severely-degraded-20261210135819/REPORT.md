# Troubleshoot Report

**Target**: Orca stability severely degraded since the 7.0 merges reached master and workspaces were updated and restarted; ballooning turned off but instability still perceived
**Type**: auto
**Tier reached**: 2
**Confidence**: 0.58
**Status**: partial
**Escalation reason**: forced_by_depth_deep
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/troubleshoot/untyped-orca-stability-was-severely-degraded-20261210135819/doc-context.md
**Duration**: 1746
**Date**: 2026-12-10T14:22:25Z

---

> ⚠ **Diagnosability Caveat**: Your hypothesis depth was constrained by insufficient evidence. See
> Diagnosability Context and pending evidence in Next Steps below. Execution remains subject to
> capability, authorization, transport and round-cap restrictions.

## Summary

There are two separate problems. (1) The crashes and hangs before the VM change (Orca's graphics helper killed with signal 9, Orca unreachable for almost 5 hours on Dec 9, git calls taking 110 s) fit the VM running short of memory while ballooning was on (the owner has since confirmed it was on until the Dec 10 change); the same kills go back to Oct 27, and the Dec 8-9 bursts started before the 7.0 code reached the workspace, so the update did not cause them; heavier load on Dec 8-9 made them worse. This part is inference: no kernel or Proxmox record was readable from inside the workspace. Since the VM restarted without ballooning there has been no kill, no hang and no unreachable report in 12 hours. (2) What is still happening is a 7.0 change: the new Orca automation `ironclaude-ask-net` starts a fresh Claude session every 5 minutes (152 today) because its precheck can never say "nothing to do", and the main reason it can't is the job's own earlier sessions (a self-feeding loop). The immediate fix is to pause that job (owner decision); a code fix needs a plan.

## Documentation Context

- **Relevant refs**: src/superclaude/core/WORKER-CONTRACT.md, .dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm-decision.md, .dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm/merged-requirements.md, .dev/releases/backlog/issue-watcher-zero-setup/requirements.md
- **Documented behavior**: the job runs every 5 minutes and its precheck exits 0 when coverage is unknown (WORKER-CONTRACT.md:153, :157); the requirement it came from expected a session only when there is something to relay (merged-requirements.md:236).
- **Restrictions honored**: creating or re-creating the job needs the owner's go (WORKER-CONTRACT.md:155); the fail-open rule (:157) is kept by the recommended stopgap.
- **Restrictions overridden**: None.
- **Card path**: .dev/troubleshoot/untyped-orca-stability-was-severely-degraded-20261210135819/doc-context.md

## Diagnosability Context

**Verdict**: partial
**Complexity classification**: non-trivial
**Captured-bytes (failing run)**: daemon.log 2427628, main.trace.ndjson 9993246

Orca's own logs (daemon.log, main.trace.ndjson crash breadcrumbs) and the cron logs answer when and where.
Gap: no kernel or Proxmox record proves the pre-fix kills were out-of-memory kills, and the precheck never logs why it passes.
The memory explanation for the pre-fix crashes stays inference-grade; the ask-net loop is directly observed.

(Full card: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/untyped-orca-stability-was-severely-degraded-20261210135819/diagnosability-context.md)
(Tasklist (informational): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/untyped-orca-stability-was-severely-degraded-20261210135819/diagnosability-tasklist.md)

> **Update 2026-12-10T19:12Z (owner):** the owner read many OOM errors in the host logs, confirming that the pre-fix crashes were memory kills (D1 answered by the owner; the log lines themselves were not captured in this run). On the owner's "yes", the `ironclaude-ask-net` automation was disabled at 19:12:19Z (`orca automations edit 4d72b9af-... --disabled`; list now shows `enabled: false`).

## Diagnosis

**Root cause**: (a) pre-fix Orca crashes and hangs: VM memory exhaustion (unconfirmed; D1, D2 pending), not 7.0 code; (b) remaining load: the 7.0 ask-net automation's precheck is held open by the job's own relay transcripts, so it starts a Claude session every 5 minutes forever.

**Cause class**: Performance / resource

**Detailed explanation**: (a) Orca's Chromium graphics helper runs with a raised out-of-memory priority (oom_score_adj 200, Evidence 4; Chromium does this on purpose, behaviour-definitions.md row 1), so it is the first thing the kernel kills when memory runs out. Those kills cluster on Dec 8-9, the Orca main process then stopped answering while the rest of the container kept running (Evidence 6, 7), and none of it has recurred since the VM came back without ballooning (Evidence 1, 2, 8). The same pattern exists back to Oct 27, matching the owner's correction that ballooning was on until Dec 10; what grew on Dec 8-9 was load (24 Orca process-growth warnings on Dec 9 against 1-18 on earlier days, Evidence 17), with the ask-net job added from 21:43Z. D2 (how far the balloon actually squeezed the VM) settles it.
(b) The precheck returns 0 whenever ask coverage is incomplete (Evidence 10, 11). The sweep marks any transcript larger than its 256 KiB read window with no human reply in that window as coverage-unknown (Evidence 12). Each relay session the job starts writes an ~800 KB transcript whose only human-like record (the automation prompt) sits at the start, outside the window, so it becomes a new unknown row (Evidence 14, 15). All 76 unknown rows active in the last 6 hours are the job's own sessions (Evidence 15). The job therefore keeps itself running at 288 sessions a day regardless of whether any worker is waiting.

## Evidence

1. Command: `free -m; cat /sys/fs/cgroup/memory.events /proc/pressure/memory` at 2026-12-10T13:53Z → `available 96066` MB, `oom_kill 0`, memory pressure `avg300=0.00` (tier1-observation.md O1).
2. Command: `ls /sys/bus/virtio/drivers/virtio_balloon; cat /sys/bus/virtio/devices/*/device` → no balloon device (0x0005) bound; driver dir dated Dec 10 00:41 (O2).
3. Command: jq over /home/coder/.config/orca/logs/main.trace.ndjson* → `process_gone_suppressed GPU killed exitCode 9` at 10-27, 11-09, 11-13, 11-19, 11-24, 11-25, 12-02, 12-04, 12-08 05:15-06:01, 12-09 15:26-15:49 and 21:50-21:55; none after 12-10 02:03 (O4).
4. Command: `cat /proc/775/oom_score_adj /proc/775/oom_score` → GPU process `adj=200 score=800`; other Orca and Claude processes adj 0 (O4).
5. Command: jq over daemon.log startup/shutdown → abrupt restarts without shutdown before 11-30, 12-01, 12-07; 12-09 restarts at 07:04, 20:49, 22:21 and 12-10 02:03 (O3).
6. Command: jq over main.trace.ndjson git.exec → 12-09 21:47-21:51 `git worktree list` 90287, 109610, 105974 ms; no trace lines 16:00-20:00 Dec 9; 12-10 03-13h average 15-20 ms (O6).
7. Command: grep ~/.aidev/logs/coordinator-ensure.log → `Orca runtime not reachable; skipped` every 5 minutes 2026-12-09T16:01Z-22:05Z while cron and codegraph-sweep kept running; 63 such lines on 12-09, 0 on every other day 12-02..12-10 (O13, O14).
8. Command: `git log --first-parent origin/master` → 7.0 merges at 2026-12-08T11:42-05:00 and 13:13-05:00; `/opt/Orca/orca-ide` version 1.4.245 dated Nov 26; image dirs dated Dec 9 22:06-22:08; installed CLI `SuperClaude, version 6.1.0` (O7).
9. Command: `orca automations list/runs --json` → `ironclaude-ask-net` created 2026-12-09T21:43:54Z, `*/5 * * * *`, run 174 by 13:55Z, precheck exit code 0 on 100 of the last 100 runs; 152 IronClaude Coordinator sessions created on 12-10 (O8).
10. `src/superclaude/cli/asks/relay.py:214` — `return 0 if (pending or not complete) else 1`
11. `src/superclaude/cli/sweep/report.py:916` — `"complete": not unknown and not unscanned,`
12. `src/superclaude/cli/sweep/probes.py:947` — `ask_coverage_unknown=readable and not complete and not saw_reply,` with `src/superclaude/cli/sweep/probes.py:114` — `TRANSCRIPT_TAIL = 256 * 1024`
13. `src/superclaude/cli/asks/net.py:18` — `TRIGGER = "*/5 * * * *"`; `src/superclaude/cli/asks/net.py:44` — `"--fresh-session",`
14. Command: `superclaude sweep run` (x4, 14:02Z-14:17Z) → `ask_coverage.complete=false`, 249-251 unknown rows, 40 s per run (O11).
15. Command: unknown rows mapped to ~/.claude/projects transcripts → 206 IronClaude, 179 contain the relay prompt, relay transcripts min 791253 B, median 813722 B, max 81483866 B (all above the 262144 B tail); `fresh6h=76 fresh6h_relay=76 fresh6h_nonrelay=0` (O15, O16).
16. `src/superclaude/core/WORKER-CONTRACT.md:155` — creation `only after the owner's go in chat`; `src/superclaude/core/WORKER-CONTRACT.md:157` — precheck exits 0 `when ask coverage is unknown`.
17. Command: jq over daemon.log `process-growth-level` not ok per day → 11-24 13, 11-25 7, 12-03 18, 12-08 9, 12-09 24, 12-10 1 (before the VM change) (O5).
18. Command: `git log --diff-filter=A origin/master -- src/superclaude/cli/asks/net.py` → `49014b66e 2026-12-03T01:56:28Z feat(asks): ... (issue 980)`; not an ancestor of the Nov 26 master `e20e8cce6`, ancestor of the Dec 8 master `51f0c9a13` (the ask-net code arrived with the 7.0 merges).

## Proposed Fix

Two parts.

1. **Now (owner decision): pause the `ironclaude-ask-net` automation.** It removes about 12 Claude session starts per hour and a 40 s sweep every 5 minutes. It is reversible with an Orca edit, and `superclaude asks install-net` will report it as disabled without switching it back on (src/superclaude/cli/asks/net.py:81). While it is off, a worker's question can wait longer than the 10-minute delivery limit; the coordinator's own sweep still sees asks.
2. **Code fix (needs a plan and an owner decision on the S14 coverage rule):** stop the job's own relay sessions from counting as unknown coverage (they never carry worker asks), then re-check whether any other fresh rows hold the gate open. Neither fix proposed by the analysts works on today's data (see Alternative Fixes). Because updates reach workspaces through the Coder template, a merged fix only helps after a template update.

**Files to change** (part 2, to be confirmed by the plan):
- `src/superclaude/cli/sweep/report.py` or `src/superclaude/cli/asks/relay.py` — exclude relay-job sessions from `ask_coverage` unknown rows.
- `src/superclaude/core/WORKER-CONTRACT.md` — one sentence at :157 stating which sessions coverage covers (owner's go).

**Test to verify**:
- add new test: a sweep whose only unknown rows are relay-job transcripts gives `complete: true`, and `relay.check` returns 1 when nothing is pending.

**Apply with**: pause the job in Orca (owner), then `/sc:troubleshoot --fix` or `/sc:workflow` on this report for part 2.

## Alternative Fixes Considered

- **Fix 1 — filter unknown rows to own/sibling projects** (from root-cause-analyst, endorsed by performance-engineer)
  - Rejected because: the unknown rows are this project's own transcripts (Evidence 15); the filter removes none.
- **Fix 2 — count only unknown rows active in the 6 h sweep window** (from system-architect)
  - Rejected because: all 76 fresh unknown rows are the job's own sessions (Evidence 15); the gate would still never close.

## Risk + Rollback

- **Likelihood of regression**: medium in worker-ask delivery while the job is paused (asks may wait past 10 minutes); low for Orca.
- **Test coverage of the changed code**: partial — tests/asks/test_asks.py covers check() exit codes but not self-generated transcripts.
- **Rollback**: re-enable the automation in Orca; revert the code change with `git revert`.

## Follow-up tasks

- Make `relay --check` record why it passed (it discards the reason at src/superclaude/cli/asks/relay.py:208). Suggested type: observability.
- Fix the outdated docstring at src/superclaude/cli/asks/relay.py:98 ("host-wide"). Suggested type: docs.

## Grounding Gaps

- No kernel OOM record or Proxmox balloon history was readable from the container; the memory explanation for (a) is inference (rows D1, D2).
- The original issue text said ballooning was always off; the owner corrected this (through the resumed hypothesis agent) to "on until the Dec 10 change". How far the balloon actually squeezed the VM on Dec 8-9 is unobserved (D2).
- The trigger of the Dec 9 16:00-20:48Z Orca hang (host stayed responsive, Evidence 7) is not identified.
- Augment search returned nothing relevant for documentation branches B and C (Grep/Read fallback used).
- Pipeline Hardening Closure (Wave 4.5) HC0 was not run.
- Which session installed the automation at 21:43 Dec 9 (and whether the owner's go was recorded) was not checked.
- Side effects of this run: one `superclaude asks relay --check` and four `superclaude sweep run` calls, the same commands the automation runs every 5 minutes.

## Next Steps

- Core D1: pending (needs root on the VM, outside the Coder container); `journalctl -k` shows OOM-kill lines at about 2026-12-09 15:26, 15:48, 21:50, 21:55 naming orca-ide or claude → memory cause consistent; no such lines → memory cause refuted for those kills.
- Core D2: pending (needs the Proxmox host); the host's memory history for this VM (RRD graphs or `pvesh get /nodes/<node>/qemu/<vmid>/rrddata --timeframe week`) shows guest memory squeezed well below its assigned size during the failure windows → consistent; kept close to assigned size throughout → refuted.
- Core D3 (control): pending (time); no new GPU killed/9 breadcrumbs in /home/coder/.config/orca/logs/main.trace.ndjson over the next 24-48 h with ballooning off → consistent; new kills → memory was not the only cause.
- Tier 2 without `--fix`: re-run with `--fix` added to your previous invocation to enter the remediation chain for the code fix.

## Audit

- **Hypothesis cards**: tier1-hypothesis.md, tier2-performance-engineer-hypothesis.md, tier2-devops-architect-hypothesis.md, tier2-system-architect-hypothesis.md
- **Adversarial artifacts**: Not invoked — single viable proposal after measurement (candidate-fixes.md)
- **Self-review**: not run (Wave 4 skipped)
- **Audit log**: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/untyped-orca-stability-was-severely-degraded-20261210135819/audit.log

## Pipeline Hardening Closure

HC0 not run — applicability unassessed
