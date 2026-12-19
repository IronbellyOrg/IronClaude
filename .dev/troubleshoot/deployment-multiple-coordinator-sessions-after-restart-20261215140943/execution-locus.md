# Execution locus

## Arm 1: failing workspace (owner's screenshot)
PRINT-SITE: Orca sidebar and Claude session panes of the shrapnel-gameUE / NeonGitAnalysis Coder workspace (screenshot pasted 2026-12-15)
RUN-SITE: /usr/local/bin/coordinator-ensure:155 (`orca agent launch` in step 3) @ cron of that workspace (`*/5 * * * *`), assumed the same template script; Orca restore of saved Claude tabs @ that workspace's Orca runtime (unknown line)
SAME-ENV: no
OBSERVE-VIA: nobody

## Arm 2: this host (IronClaude workspace), same script
PRINT-SITE: /home/coder/.aidev/logs/coordinator-ensure.log and `orca-ide terminal list --json`
RUN-SITE: /usr/local/bin/coordinator-ensure:155 @ cron on the IronClaude workspace
SAME-ENV: no
OBSERVE-VIA: artifact-file
CONTROL-PROOF: yes: /usr/local/bin/coordinator-ensure:155 (log lines "starting one" at 2026-12-09T07:15, 21:00 and 2026-12-13T20:40, session label Coordinator-1213-204041 matches)

Note: this arm shows the same symptom (several connected Claude sessions in one Coordinator worktree), so it is a second failing arm, not a passing control.
