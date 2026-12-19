# Behaviour definitions

| # | Primitive | Asserted behaviour | Defining artifact | Fetch query | Status |
|---|---|---|---|---|---|
| 1 | Claude Code prompt suggestion (grey text in the input box) | the suggestion is shown only while the prompt box is empty, typing dismisses it, and Enter before accepting it does not send it | Claude Code documentation sections "Prompt suggestions" (interactive-mode) and "Accept a suggested prompt" (desktop) | "the clause that specifies how a prompt suggestion is shown in the input box and accepted with Tab or Right arrow, and how it is dismissed" | fetched:context7 /websites/code_claude, 2026-11-30 |
| 2 | `orca terminal read --screen --json` `draft` field | whether `draft` holds an unaccepted suggestion, a real unsent draft, both or neither | `orca help terminal read` says only "draft is UI-only composer text excluded from tail; never treat it as terminal output or a submitted instruction" | n/a (the help text does not define it) | recalled, not load-bearing: probe rows D1-D6 in diagnosability-tasklist.md observe it directly |

## Fetched text (row 1, verbatim from the tool result, source URLs as given)

- https://code.claude.com/docs/en/interactive-mode, "Prompt suggestions": "When you first open a session, Claude Code shows a grayed-out example command in the prompt input ... After Claude responds, Claude Code can suggest your next prompt based on your conversation history ... Press `Tab` or `Right arrow` to place the suggestion in the prompt input, then `Enter` to submit; Start typing to dismiss it".
- https://code.claude.com/docs/en/desktop, "Accept a suggested prompt": "Pressing **Enter** before you accept the suggestion doesn't send it. ... Write your own prompt: start typing. The suggestion shows only while the prompt box is empty and has no attached files."
- https://code.claude.com/docs/en/vs-code, "Use or turn off suggested prompts": "the panel can show a suggested next prompt as gray italic text in the empty prompt box ... To turn suggestions off, set `promptSuggestionEnabled` to `false` in `~/.claude/settings.json` ... If you set `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` to `true`, change it to `false`".

Limit: these pages describe the interactive UI (desktop, VS Code and the interactive-mode page). Whether this repo's Claude Code version and Orca's terminal read present the suggestion the same way is not established; rows D1-D6 observe it.

## Run 2 update (2026-11-30T19:55Z)

Row 2 is now observed, not recalled: in all 7 captured screen reads (disposable session and two worker sessions, Claude Code 2.1.332, Orca 1.4.245-aidev02.5fa1a6608658) the `draft` field is absent, including the capture with typed, unsent text (D4). The suggestion and the typed text both appear only in `tail`, after `❯`. Source: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/ (rows D1, D2, D2real-766, D2real-891, D4, D7, D8). This holds for that version pair only.
