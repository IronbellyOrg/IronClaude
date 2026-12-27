# Coordinator review of the exploration plan

Verdict: FAIL, one blocking fault. Source: coordinator message msg_f054ad461519 (2026-12-27), quoted below.

"The selection rule excludes only your own session, so the first matches are sessions of other workers that are running now, and one of the three gets a paid resume: that puts a second process on a live session that may carry on its task and write files. Fix surgically: skip any session whose working folder has a running Claude process or that was written in the last hour, filter out helper files, resume only from those left and with tools turned off, and state the resume command. The paid resume itself is fine."

F6, Blocking (Safety): Task 2 of the plan, selection rule and resume check.

Fix, all in Task 2:
- Session files only: helper files that `survey.session_paths` returns are filtered out.
- Skip any session whose working folder has a running Claude process (read `/proc/<pid>/cwd` of every process named `claude`, compare with the `cwd` recorded in the session file) and any session file written in the last hour. Check both again right before the resume.
- Resume only one of the sessions that pass, with tools off, by this command run in the session's working folder: `claude -p --resume <session id> --tools "" --strict-mcp-config --disable-slash-commands "Reply with the single word ok and do nothing else."`

The options were read from the help of the installed client (version 2.1.358): `--tools` takes "" to disable the built-in tools, `--strict-mcp-config` without `--mcp-config` loads no MCP server.

## Findings block

```findings-v1
{"id":"F6","severity":"CRITICAL","blocking":true,"category":"safety","anchor":"it is not the running session","refs":["Task 2"],"claim":"The selection can pick another worker's live session and resume it with tools on."}
```
