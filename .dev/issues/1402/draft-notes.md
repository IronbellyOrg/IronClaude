# Draft notes

## New material

- Review panel template resolution and review component locations: `src/superclaude/cli/review/panel_cmd.py:1-15`; `src/superclaude/cli/review/` directory listing.
- Specification panel is a possible investigation starting point, not a confirmed engine entry point: `src/superclaude/commands/spec-panel.md:10-35`.
- Evaluation suite lifecycle: `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:18-33`.
- Tier slots, not resolved model values: `src/superclaude/skills/ccsession-tag/ccsession-models.json:93-128`.
- Plugin search and brainstorm capabilities: `~/.claude/commands/sc/recommend.md:19-35`; `~/.claude/commands/sc/brainstorm.md:12-19,128-137`.
- Existing evaluation folders and incomplete v0 check: directory listings of `.dev/eval-workspaces/shadow-model-combos/` and `.dev/eval-workspaces/tasklist-review-panel/`; Glob `**/*handoff*` under `src/superclaude/` did not find a handoff command. The v0 branch was not inspected.
- Codegraph readiness and fallback: guarded `codegraph status` and `date -u` returned fresh at 2026-12-15T16:52:07Z; MCP lookup and Auggie tools were not listed.
- Priority is Medium because this is a planned feature: `~/.claude/skills/sc-issue-protocol/refs/create.md:90-99`.
- Secret exclusion follows the delegated instruction and issue drafting rule: `~/.claude/skills/sc-issue-protocol/refs/create.md:76`.
- Repository, base branch, command order and pull request monitoring follow the delegated instructions; repo workflow is also in `CLAUDE.md`.
- Regression commands and review test location: `CLAUDE.md` Development Workflow; Glob `tests/**/*review*panel*`.
- Assumption: the stated implementation areas and 2,000-line estimate are provisional until design.
- Assumption: handoff tests should cover multi-chunk processing, assembly, missing chunks, secret exclusion and engine invocation, including one failing without the implementation.
- Assumption: the evaluation invocation and exact new test path will be determined by design.
- Drawback and rollback are proposed consequences of the approach, not decisions: inference from the requested parallel processing and evaluations.

## Contradictions

None
