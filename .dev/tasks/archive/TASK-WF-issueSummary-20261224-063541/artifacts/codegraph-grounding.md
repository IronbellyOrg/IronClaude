# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-24T06:35:41Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1689
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1689
- access: mcp
- token: graph:empty (the changed files are Markdown, a Makefile and test constants; Markdown is not indexed, so lookups used Grep and Read)

## Resolved symbols

- `SKILL_NAME_EXCEPTIONS` in `tests/docs/test_post_release_docs.py` (line 691)
- `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py` (line 245)
- `final_release_decision` in `src/superclaude/pr_submit/merge_guard.py` (read, not changed)
- `plugin_state` in `tests/skills/test_release_testing_baselines.py` (line 45, read, not changed)

## Dependents

- Stoprule skill `name:`: developer guide exceptions table (line 638), `SKILL_NAME_EXCEPTIONS`.
- Adversarial `SKILL.md`: developer guide section 10 line references (lines 1299 to 1309); `tests/adversarial/test_scoring_contract_376.py` (line 113).
- `debate-orchestrator.md` body: `_BODY_SHA256` pin; developer guide row at line 1310.
- `business-panel.md` header: developer guide lines 358 and 427; `tests/commands/test_help_text_fixes.py`.
- Plugin copies: `docs/testing/release/plugin-drift.md` baseline, checked by `tests/skills/test_release_testing_baselines.py`.
- `adversarial/refs/` files: `tests/unit/test_cli_install.py` (lines 178 to 180).

## Pre-check
