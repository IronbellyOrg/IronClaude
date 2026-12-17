# Producers

observation-kind: categorical
producer-count: 2

Observed datum: a new connected Claude session in a project's Coordinator worktree. Producers are the places that start or reconnect one. Search: `grep -n "agent launch\|worktree create" /usr/local/bin/coordinator-ensure` (2 hits); Orca's own restore of saved tabs is outside this repo and has no line here (recorded as P3 with line unknown, not counted by grep).

## Producers

| id | line | statement | exit statement | before/after started marker | wall-time compatible | cheap observable | surviving |
|---|---|---|---|---|---|---|---|
| P1 | /usr/local/bin/coordinator-ensure:155 | `orca agent launch --agent claude --worktree "id:${wid}" ... --prompt "${prompt}"` | /usr/local/bin/coordinator-ensure:141 (`return 0` while inside the 600 s grace) | after "no running coordinator session; starting one" | yes (log 2026-12-13T20:40:02Z, label 1213-204041) | yes (log line) | yes |
| P2 | /usr/local/bin/coordinator-ensure:102 | `orca worktree create ... --agent claude ... --prompt "${prompt}"` | /usr/local/bin/coordinator-ensure:77 (another coordinator exists) | after "creating the Coordinator worktree" | no (worktree exists; no "creating" line in either log) | yes | yes |

grep hits: 2, rows: 2.

## Mechanism rows

| id | mechanism | evidence |
|---|---|---|
| M1 | Orca reopens (resumes) saved Claude tabs of earlier sessions some time after boot, outside coordinator-ensure | O1 labels from Dec 11, 12, 13 active on Dec 15; O5 count rising 1, 2, 3, 5, 22 hours after the 20:40 launch |
