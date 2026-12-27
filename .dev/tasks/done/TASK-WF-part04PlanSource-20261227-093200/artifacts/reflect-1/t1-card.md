# Tier 1 card: pre-execution review of the part 04 plan

Paths are relative to the worktree root /home/coder/workspaces/worktrees/IronClaude/issue-1766. PKG = .dev/tasks/to-do/TASK-WF-part04PlanSource-20261227-093200. Plan: PKG/TASK-WF-part04PlanSource-20261227-093200.md.

## Coverage (PKG/source.md requirement, then plan place)

- off message with and without dry run, counted as failed: Task 1 bullet 1, criterion 1.
- nothing downloaded, written, started or registered: Task 1 bullet 1, criterion 1.
- no Docker or curl requirement: Task 1 bullet 2, criterion 1.
- other servers still installed: criterion 2.
- menu default and "Recommended" removed: Task 1 bullets 3 and 4, criterion 3.
- dead code deleted: Task 1 bullets 1 and 2.
- documents say it is off: Task 2.
- not in scope items: Constraints.
- limits, including no building before approval: Constraints; Task 2 criterion 2.

## Code checks

- src/superclaude/cli/install_mcp.py:266-546 is the whole gateway setup; line 1657 is its one caller.
- src/superclaude/cli/install_mcp.py:598-607 is the curl and Docker requirement; check_docker_available (166-174) has no other caller than lines 289 and 602.
- src/superclaude/cli/install_mcp.py:1614-1620: the server prompt defaults to "g".
- tests/cli/test_install_mcp_cli.py:135-141, 251-260, 296-303, 306-339 encode the old behaviour.
- tests/cli/test_mcp_honest_results.py:37-155 tests only the gateway setup.

## Findings

No blocking finding. One gap fixed before this card: criterion 1 said no program runs, but check_prerequisites always runs `claude --version`.

## Remaining risks

- A person with an earlier install keeps running it, with the container access the premise check described. The message only says it is left as it is.
- The two MCP_Airis-Agent.md and MCP_Mindbase.md files still give manual clone steps for the unreviewed main branch.

## Recommendation

Proceed to approval; report both remaining risks to the coordinator.
