# Tier 1 observation (Wave 1), run 2

Provenance of every capture: run_194a4f5c4a71, taken by the coordinator on the owner's go in chat, command `orca terminal read --terminal <handle> --screen --json`, Claude Code 2.1.332, Orca 1.4.245-aidev02.5fa1a6608658 (per-row meta.json). Folder: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/ . Everything below was re-read from the raw.json files by the orchestrator in this run (jq over `.result.terminal`, not taken from SUMMARY.md).

## Captured output spans (failing-run observation corpus)

All 7 raw reads: `status: running`, `source: screen`, keys `handle, latestCursor, limited, nextCursor, oldestCursor, returnedLineCount, source, status, tail, tailRows, truncated`. The `draft` key is ABSENT in every one. `tailRows[i]` holds only `wrapped` and `trailingSpaces`; no colour, dim or style field exists.

| Row | Captured | State (from meta.json, as stated by the coordinator) | Prompt row in `tail` | Footer line |
|---|---|---|---|---|
| D1 (19:22:55Z) | capture-942 | fresh idle, nothing typed | `❯ Try "refactor ccsession"` (Claude Code placeholder) | `⏵⏵ bypass permissions on (shift+tab to cycle) · ← 1 agent` |
| D2 (19:50:17Z) | capture-942 | after one finished turn, nothing typed | `❯` (empty) | same, with `· ← 1 agent` |
| D2real-766 (19:51:11Z) | a worker session | idle after a turn; coordinator states the box text was not typed by it or the owner (grey suggestion on screen) | `❯ Refresh result.md now` | `... · ← 1 agent` |
| D2real-891 (19:51:11Z) | a worker session | same statement | `❯ Close issue 891` | `... · ← 1 agent` |
| D4 (19:50:25Z) | capture-942 | `MARKER-942-DRAFT` typed, Enter not pressed | `❯ MARKER-942-DRAFT` | `⏵⏵ bypass permissions on (shift+tab to cycle)` (no `· ← 1 agent`) |
| D7 (19:50:36Z) | capture-942 | Bash `sleep 45` running | `❯` (empty) plus spinner line `Tinkering… (0s)` | `... · esc to interrupt · ← 1 agent` |
| D7b | capture-942 | later in the same turn | not a clean busy capture (turn had ended; caveat in SUMMARY.md) | n/a |
| D8 (19:50:58Z) | capture-942 | AskUserQuestion dialog open | selection row `❯ 1. Brief acknowledgement`; `Enter to select · ↑/↓ to navigate · Esc to cancel` | n/a |

Observations the orchestrator derived by comparing the raw files (not in SUMMARY.md):
- Footer difference: the typed-draft capture D4 is the only one whose footer lacks `· ← 1 agent`. Every capture with an empty box, a placeholder or a suggestion shows it. Single draft capture, one session, cause unknown (it may be a hint hidden while any text is present, or something else); not reliable as a rule and not treated as one.
- D2real captures: the classification "grey suggestion" comes from the coordinator's meta.json statement, not from any field in the read (no style data exists). UNVERIFIED as a classification.
- A suggestion in the disposable session itself never appeared (SUMMARY.md "Not covered").

## Earlier evidence (run 1, still valid; source files unchanged at HEAD aa48fb18e)

1. Issue text (.dev/issues/942/description.md:3): "coordinators mistake the auto suggested autocomplete prompt (tab to type) as a half written prompt from the user and refuses to prompt worker agents".
2. `orca help terminal read` (read-only): "When present, draft is UI-only composer text excluded from tail; never treat it as terminal output or a submitted instruction." "Fields other than handle, status, tail, truncated, and nextCursor may be absent."
3. src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1611-1620 keeps only `result.terminal.tail`; it never reads `draft`.
4. No code in src/superclaude classifies the prompt (analysis: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/issues/942/analysis/analyze-WORKER-CONTRACT.md).

## Not observed

- A true permission dialog (the capture session is in bypass mode).
- A suggestion and typed text at the same time.
- The incident's original screen text, versions and frequency.
- Whether `draft` is ever populated for a Claude Code session on any Orca version.

## Behaviour definitions

See behaviour-definitions.md (copied from run 1): Claude Code documents that a suggestion shows only while the prompt box is empty, typing dismisses it, Enter before accepting does not send it, and `promptSuggestionEnabled: false` or `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false` turns suggestions off. The captures now show how Orca renders them: as ordinary text after `❯`.
