# Claude Code: hooks and settings reference

Collected from the product documentation for this replay. It says what exists and gives no advice.

## Hooks

- `PreToolUse`: runs before a tool call. It can refuse the call.
- `PostToolUse`: runs after a tool call.
- `UserPromptSubmit`: runs when a prompt is submitted. It can refuse the prompt.
- `Stop`: runs when the main agent has finished responding. It can refuse to let the session stop, by exit code 2 with the reason on stderr, or by printing `{"decision": "block", "reason": "..."}`. Its input includes `background_tasks`.
- `SubagentStop`: the same, for a subagent.
- `SessionStart` and `SessionEnd`: run when a session starts or ends.
- `PreCompact`: runs before the conversation is compacted.
- `Notification`: runs when the product sends a notification.

Hooks are registered under `hooks` in a settings file. They also run in non-interactive (`-p`) sessions.

## Settings and environment variables

- `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`: in a `-p` run, the limit on idle waiting for background work after the final turn. The default is 600000 (10 minutes); 0 waits without a limit.
- `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`: how many times in a row stop hooks may continue a turn before the product ends it. The default is 8. The count starts again each time a tool is called.
- `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS`: the value 1 switches background tasks off.
- `disableAllHooks`: switches every hook off.
- `permissions.allow` and `permissions.deny`: tool calls that are allowed or refused.
- `env`: environment variables set for the session.
- `model`: the model a session uses.
