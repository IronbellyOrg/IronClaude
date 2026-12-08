# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-02T05:14:44Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-998
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-998
- access: mcp (status answered "Changes since index: 0 added, 0 modified, 0 removed")
- degraded: none. A first pgrep hit was the shell matching its own command line; a second check found no indexer.
- Checkout HEAD equals origin/integration: 1148b90fab69851192de71e8073d09910b3e5d26, so local files are the integration versions.

## Resolved symbols

Resolved with Grep and Read (the document is prose, so there are no code symbols to look up):

- src/superclaude/cli/review/__init__.py: optional module tuple names `lint_cmd` (line 24) and `estimate_cmd` (line 25); `importlib.import_module` at line 33.
- src/superclaude/commands/spec-panel.md: command entry; hard gate on the review-loop prompts file at line 3 of the prompts file.
- src/superclaude/rules/prompts/document_review_loop_prompts.md: "Review panel" section.
- src/superclaude/skills/sc-reflect-protocol/SKILL.md: `--t2-engine legacy|shadow` flag (line 87), section 4.3a (line 309).
- src/superclaude/skills/sc-workflow-protocol/SKILL.md: Wave 4 reflect call (line 91).
- src/superclaude/skills/sc-cli-eval-protocol/SKILL.md: spec-panel invocation at lines 83-86 (the issue's line 85 is explanatory text).

## Dependents

The only product file written is docs/reference/review-panel-callers.md (new). Nothing imports or loads it, so nothing breaks. The document points at the files above; line numbers can drift if they change, so Task 5 re-checks them.

## Pre-check

All 22 files the tasks name exist on disk; `lint_cmd.py` and `estimate_cmd.py` are absent from `src/superclaude/cli/review/` as the plan says; `docs/reference/review-panel-callers.md` is absent (to be created). No dependents of touched symbols exist because no code is touched.
