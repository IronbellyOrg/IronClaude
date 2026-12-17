# Spec: /sc:tally

Add a `superclaude tally` CLI and a `/sc:tally` command that runs it.

## Requirements

- R1. `superclaude tally <file>` prints one line per log level, `LEVEL COUNT`, sorted by count descending, ties broken by level name ascending.
- R2. If `<file>` does not exist, print `tally: file not found: <path>` to stderr, print nothing to stdout, and exit with code 2.
- R3. A line that does not start with `[LEVEL]` is skipped and counted. The last line printed is `skipped: N`.
- R4. The command file `tally.md` (an installed command) tells the agent to read the tally skill first, then run `uv run superclaude tally <file>`.
- R5. The CLI uses the standard library only.

## Approved extras

- Decision 3 (owner, 2026-11-20): a `--json` flag that prints the same counts as one JSON object may be added.
