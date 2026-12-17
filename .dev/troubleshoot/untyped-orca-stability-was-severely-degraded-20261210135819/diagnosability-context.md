# Diagnosability Context Card

**Issue**: Orca instability after the 7.0 release and workspace update; persists after VM ballooning was turned off
**failing_component**: Orca runtime in workspace aidev02 (binary, outside repo); in-repo driver src/superclaude/cli/asks/ (ironclaude-ask-net precheck)
**Verdict**: partial
**Complexity**: non-trivial (memory +1, intermittent crashes +1, performance/resource cause class +1)
**Hard-stop fired**: false
**Round**: 1 of 3
**Captured bytes (failing run)**: daemon.log 2427628, main.trace.ndjson 9993246 (ls -la 13:53Z)

## 3-W's coverage

| W | Answerable | Evidence |
|---|------------|----------|
| When  | yes | Orca daemon.log events and main.trace.ndjson spans are timestamped; GPU SIGKILL breadcrumbs, startups, shutdowns, stalls all dated (tier1-observation.md O3-O6) |
| Where | yes | Kills hit the Orca GPU child (oom_score_adj 200); stalls show in git.exec spans and shell-ready-timeouts; the 5-minute load is the ironclaude-ask-net automation (O8) |
| Why   | partial | Precheck branch now observed (O11). Kernel OOM records are not readable from the container (dmesg empty, /proc/vmstat oom_kill reset by the VM reboot); Proxmox balloon history is not visible from the guest |

## Branch A — Log-call inventory

27 hits in src/superclaude/cli/asks/ and its sweep; no logging module; every exit-0 branch of check() is silent. `degraded`: false.

## Branch B — Log-config reachability

No log level configured; check() reasons are filtered_out (captured and discarded); only the exit code reaches Orca. `degraded`: false.

## Sufficiency rubric application

Row fired: S4 (When yes, Where yes, Why partial; Orca's own logs reach disk). S14 did not apply: the disputed precheck datum was recovered by direct observation (O11). Caveat: the kernel OOM attribution of the GPU kills before 2026-12-10 is an inference from SIGKILL + oom_score_adj, not a captured kernel record.

## Implication for diagnosis confidence

Orca's own logs (daemon.log, main.trace.ndjson crash breadcrumbs) answer when and where.
Gap: no kernel or Proxmox record proves the pre-fix kills were OOM kills, and the precheck never logs its reason.
Hypotheses about the pre-fix crashes stay inference-grade; the ask-net load finding is directly observed.
Next step: proceed to hypotheses; the owner can close the OOM gap with the host-side reads in the tasklist.

## Tasklist reference

/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/untyped-orca-stability-was-severely-degraded-20261210135819/diagnosability-tasklist.md
