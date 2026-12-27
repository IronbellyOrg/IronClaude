review: 2 of 4

**Verdict: PASS (with notes).** The earlier blocking fault F6 (the plan could pick another worker's running session and resume it with tools on) is resolved. One Medium gap remains.

## Step 1: evidence

Source: `/tmp/diffw1666p2b.txt`. I read both plans, and the lines and line numbers match.

BEFORE (baseline)
```
< slug: TASK-WF-exploreRecorderG-20261227-063457
< Choose three sessions by a fixed rule, newest first from `survey.session_paths`: the session has at least one running total; no call in it or its helper files writes any `progress.md`, finished package or not (`sessions.tool_calls` gives no `record_path`) (F2), so it can never be part of one of the 12; it is not the running session. At least one of the three has helper files. Run the command of Task 1 on the three and write `./artifacts/exploration.md`: the three session ids with the sha256 of each main file at the time of reading, the rule that chose them, one table per session of differences per token kind, and for every difference that is not 0 either a named cause or the word unexplained with its size. A cause is named only when a count the command printed, or a further read-only count made from the same files, accounts for the difference; state how much of the difference it accounts for.
< Resume check: when the coordinator has said to make the call, resume one of the three sessions once with a one-line request, run the command again on it, and record whether the new running total is at least the old one in every model and token kind, and how the difference changed. Without that word, record the check as not run.
< - `./artifacts/exploration.md` names three sessions that each meet the rule, and at least one with helper files.
< - The resume check is recorded as run, with the totals before and after, or as not run with the reason.
```

AFTER (candidate)
```
> slug: TASK-WF-exploreRecorderG-20261227-065430
> Choose three sessions by a fixed rule, newest first from `survey.session_paths`: the session has at least one running total; no call in it or its helper files writes any `progress.md`, finished package or not (`sessions.tool_calls` gives no `record_path`) (F2), so it can never be part of one of the 12; it is not the running session. Helper files that `survey.session_paths` returns are filtered out (F6). Skip any session whose `cwd`, as recorded in its file, is the `/proc/<pid>/cwd` of a process named `claude`, and any session file written in the last hour (F6). At least one of the three has helper files. Run the command of Task 1 on the three and write `./artifacts/exploration.md`: the three session ids with the sha256 of each main file at the time of reading, the rule that chose them, one table per session of differences per token kind, and for every difference that is not 0 either a named cause or the word unexplained with its size. A cause is named only when a count the command printed, or a further read-only count made from the same files, accounts for the difference; state how much of the difference it accounts for.
> Resume check: when the coordinator has said to make the call, check both skips again right before the resume, resume once one of the three that still passes them, with tools off, by `claude -p --resume <session id> --tools "" --strict-mcp-config --disable-slash-commands "Reply with the single word ok and do nothing else."` run in that session's working folder (F6), run the command again on it, and record whether the new running total is at least the old one in every model and token kind, and how the difference changed. Without that word, record the check as not run.
> - `./artifacts/exploration.md` names three sessions that each meet the rule, and at least one with helper files. None is a helper file, and none was skipped by the running-process or last-hour check (F6).
> - The resume check is recorded as run, with the totals before and after, or as not run with the reason. A run check states that both skips passed again right before it and that the stated command, with tools off, made it (F6).
```

## F6: resolved

Task 2 now has every part of the coordinator's fix: helper files are filtered out, both skips apply and are checked again right before the resume, and the exact command turns tools off. The acceptance checks require these.

- **Can the resumed session act?** Not through built-in tools, outside tool servers or slash commands: the command turns all three off.
- **Can it resume a session in use?** A running client whose folder matches is skipped, however long it has been idle. The process name `claude` is right on this machine (checked in `/proc/*/comm`). The one narrow path left is F7.

## F7 (Medium, origin=changed): which recorded working folder is compared

One session file can record several working folders. For example, `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/02742482-de67-42b3-8c98-fcd546927e26.jsonl` records the repository root (line 5) and a brainstorm subfolder (line 832). The plan says "whose `cwd`" without saying which one.

An implementer who compares only the latest one could pass a running session that has been idle for over an hour and whose shell moved to a subfolder. That assumes the client process stays in its start folder, which I have not verified. The resume would then add a turn to that session's file, but the resumed session could not act.

It is Medium, not blocking, because it needs the implementer to pick the worse of two readings. Comparing the start folder, which the resume command also needs, is safe.

Fix, if wanted: "Skip any session where any `cwd` recorded in its file is the folder of a process named `claude`."

## Covered

I checked the changed lines of Task 2 and F6 against `expcost/survey.py`, `expcost/sessions.py`, `source.md`, the folders recorded in saved session files and the process names. I ran no commands, so I did not check the three command options against the client's help (the earlier report says they were read from version 2.1.358). Hooks configured on the machine still run during a resume, as in any client run.

I tried to send this report to `team-lead` as a message, and the launch-level guard hook blocked it. I did not retry, so this reply is the only copy.

Follow-up candidates: F7.

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "F6", "status": "resolved"}
{"id": "F7", "severity": "MAJOR", "blocking": false, "category": "safety", "anchor": "Skip any session whose `cwd`, as recorded in its file, is the `/proc/<pid>/cwd` of a process named `claude`", "refs": ["Task 2"], "claim": "A session file can record several working folders, so comparing only the latest one could let an idle running session pass the skip."}
```
