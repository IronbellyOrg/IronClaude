# Codegraph grounding

## Run state

- index_state: not fresh (status reported 563 added files since the index and 215,619 unresolved references from an interrupted index run)
- checked_at: 2026-12-03T07:56Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-769-trim
- access mode: codegraph_status tool
- token: graph:stale (Grep, Glob and Read used instead)

## Resolved symbols

The work adds two new test files and edits no symbol. Files read with Read and Bash on branch ironbelly/issue-769-trim at 806810a3a (equals origin/integration):

- src/superclaude/agents/*.md (55 agent files plus README.md) and plugins/superclaude/agents/*.md (23 agent files plus __init__.py; no copy of debate-orchestrator or merge-executor)
- CLAUDE.md (29,163 bytes); ABSOLUTE RULE headings at lines 9, 16, 35, 39, 80; worktree subsection "### Parallel Development with Git Worktrees" at line 301
- tests/core/test_claude_md_worktree_rule.py (existing; its _section helper cuts the worktree section at the next "\n## ")
- tests/agents/test_workflow_reviser_readonly.py (existing; regex frontmatter parser pattern)

## Dependents

Existing roster tests that must pass unchanged: tests/agents/test_tavily_tool_parity.py, tests/agents/test_codegraph_rosters.py, tests/agents/test_workflow_reviser_readonly.py, tests/cli/reflect/test_reviewer_readonly_tools.py, tests/skills/test_issue_worker_agents.py, tests/core/test_claude_md_worktree_rule.py. The new files import nothing from them.

## Pre-check

All 4 tasks name files that exist or are the two new test files; the 20 agents, the 5 key-rule headings, the 9 key phrases, the 5 roster tests and the regression-gate paths resolved (Grep/Read floor). No dependent of a touched symbol is unnamed, because no existing symbol is touched. Details: ./reflect-1/REPORT.md.
