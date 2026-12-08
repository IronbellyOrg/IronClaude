# Claude Code documentation facts for the headless early stop (issue 1007)

Fetched 2026-12-02 by a read-only documentation agent and by a direct fetch of `https://code.claude.com/docs/en/headless.md`. Nothing here was tested on the installed binary; the binary version was not checked.

## F1. Hooks run in `-p` (headless) mode

- "Without `--bare`, a `-p` session runs the hooks in a project's `.claude/settings.json` and connects the servers in its `.mcp.json`, even in a folder you've never trusted. A `-p` session shows no workspace trust dialog" (headless.md, "Start faster with bare mode"; hooks.md "Workspace trust").
- Bypass mode is not a hook-disable switch. `--bare` and the settings `disableAllHooks` do disable hooks; the runs of this eval do not use `--bare`.

## F2. A `-p` run can wait for background subagents, but only up to a cap (new, likely the real cause of some early stops)

headless.md, "Background tasks at exit":

- "After Claude finishes its turn and stdin has closed, a `claude -p` run can stay open to wait for background work that Claude started."
- "Claude Code stops whatever is still running after **10 minutes of continuous idle waiting** by default and drops its partial result. To change the 10-minute cap, set `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`, or set it to `0` to wait without one."
- "Background subagents and workflows: the run stays open until each one finishes or the 10-minute cap ends the wait."
- "When background work starts another turn, the run prints each turn's result with the default `text` output and the last turn's result with `json` output."

Effect on the pilot runs: the reflect debate (Wave 4) runs as background agents for 15 to 25 minutes. If the orchestrating model ends its turn while it waits ("I'm waiting for the merge agent"), the run waits at most 10 idle minutes and then ends with exit 0 and the last turn's result, dropping the rest. That matches `t02-a1`, `l03-a1` and `l04-a1`. It does not explain `r01-a1`, where the debate had finished and the model itself ended the turn with "Next is Wave 5" (nothing was pending).

## F3. The `Stop` hook

- Runs "when the main Claude Code agent has finished responding". It receives JSON on stdin with `session_id`, `transcript_path`, `cwd`, `permission_mode`, `hook_event_name`, `stop_hook_active`, `last_assistant_message`, `background_tasks`, `session_crons`.
- `background_tasks` lets a hook "distinguish 'session is done' from 'session is paused waiting for background work to wake it back up'"; the task types include `subagent`.
- `stop_hook_active` is true "when Claude Code is already continuing as a result of a stop hook"; it is not a background-work flag.
- Blocking has two documented forms: exit code 2 with the reason on stderr, or exit 0 with `{"decision":"block","reason":"..."}` on stdout. The documentation agent recommends the JSON form; "Claude receives the stderr message as the explanation for why it should continue" for exit 2. It is not stated that the reason is a literal new user message.
- Built-in cap: "after stop hooks have continued the turn eight times in a row, Claude Code overrides the next block and ends the turn"; the count resets each time Claude calls a tool; the override is `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`. Because a tool call resets the count, the hook still needs its own run-length guard.
- Registration: `{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"/abs/path/script.sh"}]}]}}`; `Stop` has no matcher (a `matcher` key is ignored). Keep the hook synchronous: "Async hooks can't block or control Claude's behavior".

## F4. SIGTERM

A `claude -p` run stopped with SIGTERM exits with code 143 and records no result for the turn in progress (explains the `t02` attempt 2 and the old runner's interrupted runs).

## F5. Not confirmed

- Exact ordering of a `Stop` event against a background-subagent notification arriving at the same moment.
- The minimum binary version that has `background_tasks` in the Stop input and the 8-continuation cap, and the version that has `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`. `claude --version` of the installed binary was not read.
