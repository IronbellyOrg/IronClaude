# Captures D1 to D8 for issue 942 (read-only, 2026-11-30)

Taken by the coordinator COORD-IronClaude on the owner's go in chat ("942: run the capture steps on a throwaway session"). Command for every row: `orca terminal read --terminal <handle> --screen --json`. Claude Code 2.1.332, Orca 1.4.245-aidev02. The throwaway session was the worktree `capture-942` (model claude-gw-tier2, bypass permissions). Each row has `<row>.raw.json` (verbatim) and `<row>.meta.json` (provenance). Folder: `/home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/`.

Fields returned by the screen read: `handle, latestCursor, limited, nextCursor, oldestCursor, returnedLineCount, source, status, tail, tailRows, truncated`. `tailRows[i]` holds only `wrapped` and `trailingSpaces`. There is no `draft` field in any of the 12 captures, and no colour or style field.

| Row | State | What the read shows | Reading |
|---|---|---|---|
| D1 | fresh idle session, nothing typed | prompt row `❯ Try "refactor ccsession"`; `draft` ABSENT | The empty prompt is NOT empty text: Claude Code's own placeholder is in `tail`. `draft` absent, so it is not evidence of an empty prompt. |
| D2 | same session after one finished turn, nothing typed | prompt row `❯` (empty); `draft` ABSENT | No suggestion appeared in this session; an empty prompt reads as a bare `❯`. |
| D2real-891, D2real-766 | two worker sessions idle after a turn (read only, nothing typed) | prompt rows `❯ Close issue 891` and `❯ Refresh result.md now`; `draft` ABSENT | A real grey suggestion appears as plain text after `❯` in `tail`. |
| D4 (and D6) | text `MARKER-942-DRAFT` typed, Enter not pressed | prompt row `❯ MARKER-942-DRAFT`; `draft` ABSENT | A real unsent draft looks the same as a suggestion: plain text after `❯`. |
| D5 | compare D2real with D4 | Both are `❯ <text>`; same fields; `draft` absent in both | CONFIRMED: no reliable plain-text difference. The fields cannot tell a grey suggestion from typed, unsent text. The veto in the contract must stay. |
| D7 | a tool turn just started | spinner line `Tinkering… (0s)`, `esc to interrupt` in the footer, and an EMPTY `❯` row | A busy session shows an empty prompt. The empty prompt alone is not evidence of idle; the spinner and `esc to interrupt` are. |
| D7b | same turn a few seconds later | the turn had ended; the session's launch guard blocked the `sleep` command, so no long tool ran | Not a clean busy capture (caveat). D7 is the usable one. |
| D8 | a question dialog open (AskUserQuestion; bypass mode has no permission dialog) | `Enter to select`, `Esc to cancel`, and `❯ 1. Brief acknowledgement` on a selection row | A person dialog is visible in `tail` text; `❯` there marks the selected option, not an input box. |

## Result in plain words
- `draft` was never returned, so it cannot be relied on.
- A grey suggestion, a placeholder and a typed draft all read as `❯ <text>`. Style (grey) is not in the data.
- An empty `❯` appears both when the session is idle and when it is busy (D7), so "empty prompt" must be paired with a no-spinner, no-`esc to interrupt` check.
- A dialog is told apart by its own text, not by the prompt row.

## Not covered (UNVERIFIED)
- A suggestion in the throwaway session itself (none appeared); the two real suggestions came from worker sessions read without typing.
- A true permission dialog (needs a non-bypass session).
- Whether a suggestion and typed text ever coexist (D6 equals D4 here because the typed text replaced the box).
