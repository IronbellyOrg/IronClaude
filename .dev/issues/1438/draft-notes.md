# Draft notes

## New material

- Panel slot validation and reflect reviewer limit: `src/superclaude/cli/review/panel.py:1-7,80-87,130-134`.
- Panel resolution command and class exclusion: `src/superclaude/cli/review/panel_cmd.py:13-16,53-62`.
- Existing panel tests: `tests/review/test_review_panel.py:24-27,70-77`.
- Related issue #992 is closed and concerns the shared review panel, not the same evaluation: `related-issues.md:7`.
- Issue #917 is open: `scout.md:46`; issue #531 state was not checked.
- Medium priority follows the planned-feature trigger: `~/.claude/skills/sc-issue-protocol/refs/create.md:90-99`.
- Simple-feature workflow order, regression gates, reviewer staged-file check, rollback and stop-and-ask rule come from the issue template and create rules: `~/.claude/skills/sc-issue-protocol/templates/issue-feature-simple.md:39-62` and `~/.claude/skills/sc-issue-protocol/refs/create.md:78-86`.
- Assumption: the proposed allowed files and 1,500-line estimate suffice until the checked plan identifies actual integration points.
- Assumption: existing panel slot resolution can be reused where appropriate; the grader and judge integration points were not verified in this quick pass.
- Assumption: panel-combination and family-selection tests can be placed in `tests/review/test_review_panel.py`.
- Codegraph status was fresh via CLI, but graph MCP lookup tools and Auggie were unavailable; the quick codebase pass used Glob, Grep and Read.
- The proposed evaluation records hashes and results and compares elapsed time and token cost; these are verification details derived from the requested evaluation and hash-freeze rule.

## Contradictions

- None
