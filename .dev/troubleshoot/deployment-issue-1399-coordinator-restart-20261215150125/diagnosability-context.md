# Diagnosability Context Card

**Issue**: Issue #1399: after a workspace restart the coordinator session is not resumed and coordinator sessions multiply
**failing_component**: /usr/local/bin/coordinator-ensure (Coder template; not in this repo), src/superclaude/cli/asks/net.py
**Verdict**: insufficient
**Complexity**: trivial (score 1: cause class Race/concurrency, a fixed 600 s grace racing Orca's late tab restore; no intermittent keyword, no performance keyword, no --scope given)
**Hard-stop fired**: false (insufficient + trivial = soft-warn, tasklist informational)
**Round**: 1 of 3
**Captured bytes (failing run)**: n/a (the log files were not measured; no value supplied by the parent)

## 3-W's coverage

| W | Answerable | Evidence |
|---|------------|----------|
| When  | partial | The script logs one line per project per 5-minute run (wave1_6-branch-A.md); a late restore is visible only as a count change between two runs (O5), so the time of a restore is known to within 5 minutes at best. Branch B: the log is a file on disk and reaches a sink. |
| Where | partial | The count is for the whole Coordinator worktree. No terminal handle, title or agent identity is logged (branch A gap 1), so which tab is a restored old session and which is a new launch is not recorded. |
| Why   | no | The launch result with the new terminal handle is discarded on success (:156); Orca's error text is discarded (:53, :58, :59, :147); nothing separates a reopened old tab from a new launch (gap 4). The daemon log has no requester id (branch B gap 3), so cause is inferred. |

## Branch A — Log-call inventory

Summary from wave1_6-branch-A.md (carried; script lines re-checked 2026-12-15T15:03Z): 11 call-site rows in the script, all `log()`/`bad()` stdout lines or silent paths; no exception handlers in the Python sense; no error reporter. Silent fail-open paths: :131 (`mkdir -p` failure skips the wait), :73-74 (null title makes jq fail). `degraded`: false.

## Branch B — Log-config reachability

Summary from wave1_6-branch-B.md: the script log `/home/coder/.aidev/logs/coordinator-ensure.log` (from 2026-12-13T11:05:02Z, one rotated copy back to 2026-12-07T18:05:01Z) reaches a sink; the Orca daemon log `/home/coder/.config/orca/logs/daemon.log` records startup, pause and terminal-create events but no requester id. Reachability: reaches_sink for the script lines; unknown for what Orca restores and why. `degraded`: false.

## Sufficiency rubric application

Row fired: S5. Reason: the log file has bytes and reaches a sink, but the stream that would answer "which connected tab is an old restored session and which is a new launch" (terminal identity) has 0 bytes. S14 does not apply: the datum is not dropped by a projection layer; it is never logged.

## Implication for diagnosis confidence

Existing instrumentation: a per-run count of connected Claude terminals per project, kept in a file with 5-minute resolution.
Gap: no terminal identity, no launch result, no record of what Orca restored and when.
Consequence: the mechanism "Orca restores saved tabs late" (M1) cannot be proven from this evidence, only inferred from count steps that match old session-file timestamps (O10). Causes that rest on code (the script cannot resume; the automation asks for a fresh session; nothing attaches worktrees to a Run) are read from source and are not affected by this gap.
Next step: proceed with the diagnosis, and add the capture task in diagnosability-tasklist.md to the fix so the next restart leaves evidence.

## Tasklist reference

/home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/diagnosability-tasklist.md
