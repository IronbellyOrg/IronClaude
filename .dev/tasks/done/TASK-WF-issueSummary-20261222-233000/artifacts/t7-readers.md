# Task 7: readers of the old pm-agent file name

Search run 2026-12-22 from the checkout root: `grep -rn "summary-<timestamp>\|memory/summary\|summary-[0-9<{]"` over `src`, `tests`, `docs`, `scripts`, `plugins`, `agents`, `commands`, `skills`.

Changed (the four copies and the one docs line): `src/superclaude/agents/pm-agent.md:94`, `plugins/superclaude/agents/pm-agent.md:94`, `agents/sc-pm-agent.md:91`, `commands/sc-pm.md:80`, `docs/mcp/mcp-integration-policy.md:318`. Each now names `session-<timestamp>.md`.

Reader found and updated: `docs/mcp/mcp-integration-policy.md:318` (a list of session-state files). No test, script or code reads the old pm-agent name.

Hits left alone, and why:

- `src/superclaude/modes/MODE_Task_Management.md:42,106` and `plugins/superclaude/modes/MODE_Task_Management.md:42,107` name `session_summary-<timestamp>.md`, the mode's own session file; it does not start with a refused word and does not read the pm-agent file.
- `src/superclaude/cli/review/decide/eval/report.py:11,378,488` and `tests/review/decide/eval/test_report.py` name `summary-<arm_id>.md`, which Python code writes; it is script-owned output, not an instruction to a helper.
- `tests/skills/test_issue_worker_agents.py:896` quotes the old pm-agent line as the scanner's positive test case.
