---
name: sc:tally
description: Count log lines per level
---

# /sc:tally

## Usage

`/sc:tally <logfile> [--json]`

## Behavior

1. Read `src/superclaude/skills/sc-tally-protocol/SKILL.md` and follow it.
2. Run `uv run superclaude tally <logfile>` (add `--json` only if the user asked for it).
3. Show the user the table the command printed, unchanged.
4. If the command exits non-zero, show its stderr and stop.
