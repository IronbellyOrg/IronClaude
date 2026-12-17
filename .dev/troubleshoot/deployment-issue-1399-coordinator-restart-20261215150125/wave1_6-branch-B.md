# Wave 1.6 Branch B: log-config inspection (returned by troubleshoot-analyst, persisted on receipt)

| source | path | what it records | retention | reachable |
|---|---|---|---|---|
| coordinator-ensure log | /home/coder/.aidev/logs/coordinator-ensure.log | per-run result per project (ok, WARN n, grace waits, starting one, FAIL) | first line 2026-12-13T11:05:02Z | yes |
| rotated log | /home/coder/.aidev/logs/coordinator-ensure.log.1 | same | one copy; first line 2026-12-07T18:05:01Z (already WARN 3) | yes |
| grace markers | ~/.aidev/coordinator-ensure/ (script :32, :122) | epoch second first seen missing | deleted on success; currently empty | yes |
| settings | /usr/local/bin/coordinator-ensure | COORD_GRACE_SECS 600 (:137, :140-141), COORD_WAIT_SECS (:54-55), COORD_STATE_DIR (:32), COORD_ORCA (:34-35) | n/a | yes |
| Orca daemon log | /home/coder/.config/orca/logs/daemon.log | JSON events: startup, automatic-work-paused/resumed (reason unclean_host_death), spawn-admission (charge user/automatic, declaredIntent user-resume), startup-command-delivery (commandLength only), session-created/attached/killed/exited | 2026-10-24 onward, one file | yes |
| Orca trace | /home/coder/.config/orca/logs/main.trace.ndjson (+.1-.8) | internal timing spans | ~2026-10-24 onward | yes; no restore record found in .7 |
| terminal history | /home/coder/.config/orca/terminal-history/<sessionId>/output.log | per-terminal output | 254 folders; only one IronClaude Coordinator folder | yes |
| Claude transcripts | /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/*.jsonl | session start/resume/tools | 301 files; 8 with 2026-12-14/15 entries | yes |
| scheduled tasks store | none found | — | — | no |

## Cross-source alignment (data)
- Orca `startup` events 2026-12-09T07:04:17, 20:49:14, 22:21:14, 2026-12-10T02:03:44, 2026-12-13T20:25:28 are each followed 1-10 s later by a "missing for 0s" coordinator-ensure line.
- coordinator-ensure launched at 2026-12-09T07:15:02, 21:00:03 and 2026-12-13T20:40:02 (the last matches daemon line 10577, terminal `...Coordinator@@c4bce4dd`, commandLength 70, no spawn-admission before it). After the 22:21 and 02:03 restarts it did not launch: a session came back within the grace.
- On 2026-12-13 the restart logged `automatic-work-paused` (`unclean_host_death`) and nothing came back in the 15-minute grace.
- 2026-12-14T16:39:14.558-16:39:15.603 (daemon lines 10618-10647): 13 IronClaude Coordinator terminals created in about one second, no Orca startup event; seven with commandLength 70 and no spawn-admission, the rest commandLength 105 each after `spawn-admission declaredIntent: user-resume` (last one charge automatic). The same 105 pair appears at 2026-12-14T01:53:01 and 01:53:05, reusing an id created 2026-12-13T03:05:14.

## Gaps
1. Retention: nothing before 2026-12-07T18:05Z; markers deleted on success.
2. Script logs counts, not identities; launch output discarded (:156).
3. Daemon log has no requester id; restore vs launch inferred from spawn-admission user-resume and commandLength (inference, not documented).
4. Trace files only partly searched.
5. Terminal history incomplete for Coordinator terminals.
6. No store found for scheduled wakes.
7. Script header says "own flock"; the lock is in the crontab line (`/usr/bin/flock -n /home/coder/.aidev/coordinator-ensure.lock`, confirmed by the parent from `crontab -l`).

<!-- provenance: carried unchanged from /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/deployment-multiple-coordinator-sessions-after-restart-20261215140943/wave1_6-branch-B.md (prior run of the same symptom, 2026-12-15T14:11Z to 14:18Z, written by the Coordinator session). Not re-dispatched in this run; script line citations spot-checked against /usr/local/bin/coordinator-ensure on 2026-12-15T15:03Z. -->
