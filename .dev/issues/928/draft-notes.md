# Draft notes

## New material

- Existing attended Augment and Codex review handling and its replacement impact: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:18`.
- Human approval checks, bot rejection, allowlist and exclusion: `src/superclaude/cli/issue_watch/predicates.py:220`.
- Review panel configuration and selection: `src/superclaude/cli/review/panel.py:1`.
- Evaluation scheduling: `src/superclaude/cli/eval/orchestrator.py:1`.
- Coder repository holds workspace templates, and templates were not read: orchestrator's task guidance.
- Related issues and issue summaries: `scout.md:37`; #924 and #520 titles confirmed by `gh issue view`; #924 code-review evaluation relationship supplied by orchestrator's task guidance.
- Written architecture, risk register, permitted/prohibited actions, approver decision, polling plan, validated comparison against Augment and owner approval are proposed observable acceptance checks: orchestrator's task guidance.
- Assumption: building the workspace, creating the GitHub account and turning Augment off are outside this design-first issue and wait for an approved design. Source: orchestrator's task guidance.
- Assumption: brainstorming, identity research, spec review and post-approval workflow are proposed planning steps, not permission to create an account or build. Source: orchestrator's task guidance; `~/.claude/commands/sc/analyze.md:28`.
- Assumption: any later implementation must pass the full test suite, lint and sync checks. Source: `~/.claude/skills/sc-issue-protocol/refs/create.md:69`.
- Manual risk and guardrail review and a future comparison against Augment on real past pull requests: orchestrator's task guidance.
- Priority Medium because this is a planned feature: `~/.claude/skills/sc-issue-protocol/refs/create.md:73`.
- Base branch integration: orchestrator's task guidance.
- Codegraph status was fresh but MCP lookup tools were unavailable; Auggie unavailable, so the pass used Glob, Grep and Read. Source: available tool list and guarded `codegraph status`.

## Contradictions

None
