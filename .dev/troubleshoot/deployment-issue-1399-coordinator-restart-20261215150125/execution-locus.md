# Execution locus

## Arm 1: IronClaude workspace (this host; the owner's acceptance workspace)
PRINT-SITE: /home/coder/.aidev/logs/coordinator-ensure.log (WARN n lines) and the Orca terminal list of the IronClaude Coordinator worktree
RUN-SITE: unresolved candidate set (not a unique site; surviving rows of producers.md): P1 /usr/local/bin/coordinator-ensure:155 @ cron `*/5 * * * *` and the boot run of this workspace (/usr/local/bin/aidev-startup:191, :198); P2 /usr/local/bin/coordinator-ensure:102 @ the same cron and boot run; P3 src/superclaude/cli/asks/net.py:44 @ the Orca automation scheduler of this workspace (job disabled); mechanism M1 Orca's own tab restore @ Orca runtime, no line known. Observed this run: P1 produced the tab `c4bce4dd` at 2026-12-13T20:40:02Z (daemon.log:10578); the origin of the other connected terminals is in the hypothesis cards, not here.
<!-- repaired by the parent on 2026-12-15 after validator A7: the placeholder value was replaced with the surviving producer coordinates; the set stays explicitly unresolved because several producers survive -->

SAME-ENV: no
OBSERVE-VIA: artifact-file
CONTROL-PROOF: no: none (this arm shows the symptom; there is no passing arm on this host)

Note: a shell on this host could read the log and run read-only Orca calls, but this session's launch-level guard blocks every command that names orca, so only captured artifacts of the earlier run are read. New probes stay pending (could-not-run: artifact-only).

## Arm 2: ironflow-gd Coder workspace (owner's screenshot, projects shrapnel-gameUE and NeonGitAnalysis)
PRINT-SITE: Orca sidebar and Claude session panes in the screenshot pasted into issue 1399
RUN-SITE: same template script @ that workspace's cron (assumed, not observed); Orca restore @ that workspace's Orca runtime
SAME-ENV: no
OBSERVE-VIA: nobody
CONTROL-PROOF: unknown

no repro available: run-site unobservable (arm 2)
