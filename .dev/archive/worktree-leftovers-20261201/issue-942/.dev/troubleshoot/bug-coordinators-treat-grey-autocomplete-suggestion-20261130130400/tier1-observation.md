# Tier 1 observation (Wave 1)

no repro available: run-site unobservable (OBSERVE-VIA: artifact-file; the launch-level guard blocks reading or typing into another session from here, and the incident terminal text was never captured).

## Captured evidence

1. Issue description (.dev/issues/942/description.md:3): "coordinators mistake the auto suggested autocomplete prompt (tab to type) as a half written prompt from the user and refuses to prompt worker agents".
2. `orca help terminal read` (run 2026-11-30, read-only), verbatim lines:
   - "By default this returns accumulated terminal output with escape sequences stripped, not the rendered screen."
   - "Use --screen to read what the terminal actually renders."
   - "When present, draft is UI-only composer text excluded from tail; never treat it as terminal output or a submitted instruction."
   - "With --json, fields are under result.terminal: handle, status (running | exited | unknown), tail (output lines), tailRows (row-wrap metadata aligned with tail), truncated, limited, oldestCursor, nextCursor, latestCursor, returnedLineCount (lines in tail), source, draft. Fields other than handle, status, tail, truncated, and nextCursor may be absent."
3. Repository's own reader (src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1611-1620) calls `orca terminal read --terminal <h> --screen --json` and joins `result.terminal.tail` lines into plain text: no style, colour or dim attribute is carried, and it never reads `draft`.
4. Targeted search of src/superclaude for ghost text / suggestion / autocomplete handling in coordinator or sweep code: no hit that classifies a prompt (analysis file .dev/issues/942/analysis/analyze-WORKER-CONTRACT.md, "Prioritized findings").

## Not observed

- Whether Claude Code's grey prompt suggestion appears in `tail`, in `draft`, in both, or in neither.
- Whether a real unsent draft appears in `draft`.
- The incident's original screen text.

## Behaviour definitions

Row 1 (fetched, context7 /websites/code_claude): "The suggestion shows only while the prompt box is empty and has no attached files." "Start typing to dismiss it." "Pressing Enter before you accept the suggestion doesn't send it." Suggestions can be turned off with `promptSuggestionEnabled: false` in settings.json or `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false`. Source pages: code.claude.com/docs/en/interactive-mode, /desktop, /vs-code.
Row 2 (recalled, not load-bearing): what `draft` holds for a suggestion is not defined; see behaviour-definitions.md and tasklist rows D1-D6.
