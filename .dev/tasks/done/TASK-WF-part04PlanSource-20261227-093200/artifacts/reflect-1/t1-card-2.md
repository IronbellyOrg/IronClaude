# Tier 1 card, second pass: the part 04 plan after fixes

Paths are relative to the worktree root /home/coder/workspaces/worktrees/IronClaude/issue-1766. PKG = .dev/tasks/to-do/TASK-WF-part04PlanSource-20261227-093200. Plan: PKG/TASK-WF-part04PlanSource-20261227-093200.md. Requirements: PKG/source.md.

## Findings of the first pass, and what changed in the plan

- Criterion 1 said no program runs: now it excepts the `claude --version` readiness check (src/superclaude/cli/install_mcp.py:559-561). If that check fails, the command stops with "Claude CLI not found" and the off message is not printed; that is today's behaviour for every server and stays.
- technical-architecture.md gateway lines are in checksum-locked archives: the file is removed from the plan and the locking test is added to Task 2's checks.
- tests/cli/test_install_mcp_cli.py:103 and :127 need the name in `--list` and menu output: the plan now keeps the name in both.

## Coverage

Every requirement of PKG/source.md has a place in Task 1, Task 2 or Constraints. One narrowing: source.md says "the documents ... say it is off"; the archived copies in technical-architecture.md keep their old text because a test locks them.

## Remaining risks

- A person with an earlier install keeps running it.
- MCP_Airis-Agent.md and MCP_Mindbase.md still give manual clone steps.

## Verdict

Proceed to approval. Grades: no blocking finding open.
