# Capture summary, interim at 2026-11-30T20:43Z (40 of about 60 planned minutes)

Source files in this folder: `peek-log.jsonl` (raw `check --peek --json`, one line per minute), `wait-log.jsonl` (raw returns of an ARMED wait on all nine types, each return then acknowledged), `README.md` (provenance). Orca 1.4.245-aidev02. Run run_194a4f5c4a71. Both loops were still running at the time of this summary.

## M2: do prompts appear while the all-types wait is armed?
Counted from the coordinator session's transcript (`~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/f4243508-2d34-4861-b95b-8a2108d737b0.jsonl`), lines matching "You have N orchestration message(s)":
- Before the wait was armed: 16 prompts between 2026-11-30T18:57:30Z and 20:01:18Z (about 64 minutes, about 0.25 per minute). During that time there was no armed all-types wait; an inbox monitor that only peeks was running.
- After the wait was armed at 20:02:40Z: 0 prompts in the 40 minutes to 20:43Z.
Confounds: the session was also busy with other tool calls and the number of active workers changed; the inbox monitor ran in both windows. One session, one window each.

## Heartbeats while the wait is armed
`wait-log.jsonl` shows heartbeat messages returned by the armed wait: 12 distinct heartbeat messages in 40 minutes, alongside 7 status, 2 question and 4 worker_done messages (distinct message ids; some log lines repeat the same return, so count by id). The first and last heartbeat in the log are at 20:01:26Z and 20:42:46Z. No wait returned an error.

## M1: share of prompts that were heartbeat-only
NOT observed. The prompt text does not name message types, Orca does not record pointer injections, and the 16 prompts before arming have no peek log beside them. The capture cannot answer M1 for those prompts.

## Limits
- 40 minutes, one coordinator session, one worker mix.
- Counting prompts from a transcript is a text match.
- The wait loop acknowledges what it receives, which changes what the inbox shows.
