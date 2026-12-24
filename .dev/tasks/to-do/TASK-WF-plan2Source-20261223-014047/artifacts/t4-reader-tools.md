# Task 4: how `decide-reader` is kept tool-free (record of a deviation from the first draft)

Written 2026-12-23 by the executor.

- First draft: `tools: []` in `src/superclaude/agents/decide-reader.md`, the plan's "no tools".
- Observed: after the file was synced to `.claude/agents/`, the session's own agent list showed the agent as `decide-reader ... (Tools: All tools)`. So an empty list is read as "inherit every tool" by the loader behind that list. The first reviewer could not see this.
- Change (before the task was recorded): `tools: none` (a name that matches no real tool, so an allow-list that allows nothing) plus a `disallowedTools` line that denies every core tool. The body is unchanged, so the body pin is unchanged. A second fresh review of the changed tree found nothing to fix.
- UNVERIFIED: that Claude Code gives `tools: none` an empty tool set at run time. My attempt to read it from the session's agent list (three probe files in `.claude/agents/`) showed no refresh, so no observation was made; the probe files were removed. Task 11's launch probe (LR-6, which the coordinator starts) is the first run that can show it: ask the reader to list its tools. The reader's parent never relies on the reader being tool-free for safety: it passes the card text in the prompt and nothing else.
