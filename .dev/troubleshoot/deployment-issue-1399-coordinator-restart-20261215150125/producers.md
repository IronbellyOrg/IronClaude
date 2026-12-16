# Producers

observation-kind: categorical
producer-count: 3

Observed datum: a new connected Claude session in a project's Coordinator worktree. Producers are the places that start one. Search (this run): `grep -n "agent launch\|worktree create"` over /usr/local/bin/coordinator-ensure gave 2 hits (lines 102, 155 in the executable lines; the other hits are comments); `Grep fresh-session|agent launch|worktree create|reuse-session` over src/superclaude gave 1 hit that targets the Coordinator worktree (src/superclaude/cli/asks/net.py:44; the hits in orca_worktree.py and issue_watch/launch.py start agents in issue worktrees, not the Coordinator worktree). Orca's own restore of saved tabs has no line here (mechanism row M1).

## Producers

| id | line | statement | exit statement | before/after started marker | wall-time compatible | cheap observable | surviving |
|---|---|---|---|---|---|---|---|
| P1 | /usr/local/bin/coordinator-ensure:155 | `orca agent launch --agent claude --worktree "id:${wid}" --surface terminal --prompt "${prompt}" --json` | /usr/local/bin/coordinator-ensure:141 (`return 0` inside the 600 s grace); not taken at 2026-12-13T20:40:02Z | after "no running coordinator session; starting one" (:154) | yes (log line 369 at 2026-12-13T20:40:02Z; session 2471fb62 first entry 20:40:43Z) | yes (log line) | yes |
| P2 | /usr/local/bin/coordinator-ensure:102 | `orca worktree create ... --agent claude --surface terminal --prompt "${prompt}"` | /usr/local/bin/coordinator-ensure:77 (another coordinator exists) or :84 | after "creating the Coordinator worktree" (:101) | no (the worktree exists; no "creating" line in either log) | yes | yes |
| P3 | /home/coder/workspaces/worktrees/IronClaude/issue-1399/src/superclaude/cli/asks/net.py:44 | `"--fresh-session"` in the `orca automations create` argv: each run of the automation that passes its precheck opens a new Claude session in the Coordinator worktree | precheck `superclaude asks relay --check` exit 1 (net.py:19, :46-47) | n/a (Orca scheduler) | unknown (job `enabled: false` and lastRunAt 2026-12-13T20:26:28Z per accuracy-check row 7; whether a run at 20:26:28Z opened a session is not observed) | partial (Orca automation run record, not read) | yes |

grep hits: 3 (2 in the script, 1 in this repo), rows: 3.

## Mechanism rows

| id | mechanism | evidence |
|---|---|---|
| M1 | Orca reopens (resumes) saved Claude tabs of earlier sessions some time after boot, outside coordinator-ensure and outside any line of this repo | wave1_6-branch-B.md: 13 terminals created in about one second at 2026-12-14T16:39:14 with no Orca startup event; O5 count rising 1, 2, 3, 5, 22. CONTRADICTION: tier2-root-cause-analyst-hypothesis.md (E1) counts 17 Coordinator creations in that burst (8 with commandLength 70, 9 with 105) and its calibration report (tier2-root-cause-analyst-calibration.md, Notes) re-counted 17 in daemon.log:10618-10662 (5 earlier + 17 = 22). wave1_6-branch-B.md says 13 (7 and 6). Both versions are kept; the 17 figure was confirmed by an independent read of daemon.log and the 13 figure is treated as stale |
| M2 | ccsession-orca reopens a tab's own session only when Orca relaunches that same tab; a launch with a prompt never reopens, and `orca agent launch` carries a prompt and makes a new tab | src/superclaude/skills/ccsession-tag/README.md:539-563 |
