# Hook routes: every route is unproven (Task 26)

The ask format check, `src/superclaude/hooks/scripts/ask-format-check.sh`, ships in mode `warn`. None of the routes it relies on has been observed against the installed Claude Code, so each is listed here as **unproven**. An `unavailable` result, an absent hook event or a route that never fired is never counted as a pass in any report.

## The routes and what the script assumes

| # | Route | What the script assumes | Status |
|---|---|---|---|
| 1 | `Stop` input fields | The payload holds `last_assistant_message` (the text checked and the text the unmarked-ask heuristic reads) and `stop_hook_active` (a boolean that `enforce` uses to block at most once). | unproven |
| 2 | `SubagentStop` | The event fires for a helper, with `last_assistant_message` and `agent_type` in the payload; the script only logs it. | unproven |
| 3 | `PreToolUse` input for `Write` | `tool_input.file_path` and `tool_input.content` are present, with the whole file in `content`. | unproven |
| 4 | `PreToolUse` input for `Edit` | `tool_input.file_path`, `old_string` and `new_string` are present. | unproven |
| 5 | `PreToolUse` input for `Bash` | `tool_input.command` holds the full command text. | unproven |
| 6 | `PreToolUse` input for `AskUserQuestion` | `tool_input` holds the `questions` list with its options. | unproven |
| 7 | An argument in a hook command string | Claude Code runs `~/.claude/hooks/ask-format-check.sh pre-tool` (and `stop`, `subagent-stop`) with the argument passed to the script; without it the script falls back to `hook_event_name` in the payload. | unproven |
| 8 | What a refusal leaves in the transcript | A `permissionDecision` of `deny` (or a `Stop` block) leaves a record that the sweep can match by the `ask-format:` prefix. | unproven |
| 9 | A non-blocking channel back to the model at `Stop` | None is assumed: at `Stop` the script only logs in `log` and `warn`, because no such channel is proven. | unproven (the assumption is "none exists") |

The output shapes of the script (`hookSpecificOutput` with `additionalContext` and `permissionDecision` on `PreToolUse`, and `decision` with `reason` at `Stop`) come from the research of the design, not from a run.

## Why the probe did not run

The probe needs a second Claude session and a hook registered through a throwaway settings file. This session was started by `/sc:issue --claim` at level `full --submit`, and its launch guard blocks starting another session and touching hooks or settings. This task wrote no file under `~/.claude/` and no settings file, and ran no probe.

## Probe procedure (design section 4, decision 9), for the owner or a later session

1. Start a disposable local Claude Code session outside this guarded session, in a scratch folder.
2. Register a capture-only hook through a throwaway settings file (not the real one). The hook reads stdin and writes it unchanged to `.dev/issues/1298/probe/<event>-<tool>.json`, with no other effect, for these events: `Stop`, `SubagentStop`, and `PreToolUse` on `Write`, `Edit`, `Bash` and `AskUserQuestion`. Register one entry that passes an argument in its command string, to settle route 7.
3. Record `claude --version`.
4. In that session trigger each event once: a message that ends the turn, a helper that finishes, a `Write`, an `Edit`, a `Bash` command, and an `AskUserQuestion` call.
5. Make one `Stop` hook refuse (exit with a block) and read the transcript to see what a refusal leaves (route 8), and look for any non-blocking way to reach the model at `Stop` (route 9).
6. Compare each captured file with the fields in the table above and update each status here to `confirmed` or `differs` with the file name as the evidence.

## Rule until the probe has run

`enforce` must not be switched on before the probe. The script's default is `warn`; `enforce` is selected only by the owner, through `SUPERCLAUDE_ASK_CHECK=enforce` or the mode file `~/.claude/state/ask-check/mode`, and this work never writes that file. The pull request body states that every hook route is unproven and uses `Refs`, not `Fixes`, for issue 1298 until the probe has run and the owner has settled decisions D1 and D2.
