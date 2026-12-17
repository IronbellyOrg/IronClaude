# Wave 1.6 Branch A: log-call inspection (returned by troubleshoot-analyst, persisted on receipt)

degraded: false. Read `/usr/local/bin/coordinator-ensure` lines 1-165; Grep of `/home/coder/.aidev/logs/coordinator-ensure.log` (3642 lines, 2026-12-13T11:05:02Z to 2026-12-15T14:15:02Z).

| call site | what it logs | answers when/where/why |
|---|---|---|
| coordinator-ensure:44 `log()` | UTC timestamp + message to stdout | (a) at 5-minute resolution only; no terminal names |
| :46 `bad()` | `FAIL ...`, sets fail=1 | same |
| :53-54, :58, :59 | Orca list calls with `2>/dev/null`; "skipped" on failure | Orca error text discarded; snapshots never written |
| :65 `live_sessions()` | nothing; returns a count of terminals with worktreeId==wid, agentIdentity=="claude", connected==true | neither which terminals (b) nor why (c) |
| :73-74 | other-coordinator check via jq on titles; jq errors reach the log unstamped (log lines 862, 2025: `jq: error ... null (null) and string ("ORCH-IronC...) cannot have their containment checked`) | a null title makes the expression fail, `other` stays empty: silent fail-open |
| :121-126 | n>=1: marker removed silently; n>1: `WARN n connected Claude sessions ...`; always "ok" | (a) only as a count change between runs; (b)(c)(d) never |
| :131 | `mkdir -p` failure has no else branch | grace skipped silently (fail-open) |
| :141 | "no connected session for Xs; waiting 600s" | (a) time missing, from the marker |
| :147-152 | pre-launch re-read; "a session appeared; none started" | never appears in the real log |
| :154 | "no running coordinator session; starting one" | the only marker of this script's own launch |
| :155-156 | launch JSON (with the new handle) discarded on success | (d) cannot be answered later |

## Real log, IronClaude
- 2026-12-13T11:05:02Z (line 1) count WARN 4 through 15:10:02Z (line 344); no runs 15:10-20:25 (workspace down).
- 20:25:29Z off-grid boot run: "no connected session for 0s" for all five projects (lines 351-355); 273 s (357); 573 s (363).
- 20:40:02Z "starting one" (line 369), other projects ~40 s apart (370-373). The four pre-restart tabs were not counted as connected Claude terminals at any point in the 15-minute wait.
- No later "starting one". Count: 1->2 at 22:45 (line 519), ->3 at 00:35 (673), ->5 at 01:55 (785), ->22 at 16:40:01 (2026, just after the jq error at 2025), ->18 at 21:20 (2418), ->1 from 21:25 (2425).

## Gaps
1. No terminal handle, title, agentIdentity or connected value is ever logged.
2. Launch result discarded on success.
3. Count logged only when above 1.
4. Nothing separates a reopened old tab from a new launch.
5. Orca error text discarded at :53, :58, :59, :147.
6. Two silent fail-open paths: :131 mkdir failure, :73-74 jq null-title error.
7. An empty live_sessions result would lead towards a launch (cannot happen with the current filter).

<!-- provenance: carried unchanged from /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/deployment-multiple-coordinator-sessions-after-restart-20261215140943/wave1_6-branch-A.md (prior run of the same symptom, 2026-12-15T14:11Z to 14:18Z, written by the Coordinator session). Not re-dispatched in this run; script line citations spot-checked against /usr/local/bin/coordinator-ensure on 2026-12-15T15:03Z. -->
