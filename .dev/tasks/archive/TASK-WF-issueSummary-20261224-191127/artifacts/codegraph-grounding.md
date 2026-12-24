# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-24T06:35:41Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1689
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1689
- access: mcp
- token: graph:empty (the changed files are Markdown, a Makefile and test constants; Markdown is not indexed, so lookups used Grep and Read)

## Resolved symbols

- `SKILL_NAME_EXCEPTIONS` in `tests/docs/test_post_release_docs.py`
- `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py`
- `_SECTION_SHA256` in `tests/core/test_project_claude_md_absolute_rules.py`
- `final_release_decision` in `src/superclaude/pr_submit/merge_guard.py` (read, not changed)

## Dependents

- Stoprule skill `name:`: developer guide exceptions table, `SKILL_NAME_EXCEPTIONS`.
- Crash-recovery `allowed-tools` line: the classification table of `tests/skills/test_worker_contract.py`.
- `CLAUDE.md` rule section: `_SECTION_SHA256` and the size cap.
- Developer-guide archive block of `technical-architecture.md`: the same test file.
- Adversarial `SKILL.md`: developer guide section 10 line references; `tests/adversarial/test_scoring_contract_376.py`.
- `debate-orchestrator.md` body: `_BODY_SHA256`.
- `business-panel.md` header: developer guide section 3; `tests/commands/test_help_text_fixes.py`.
- Plugin copies: `docs/testing/release/plugin-drift.md`, checked by `tests/skills/test_release_testing_baselines.py`.

## Pre-check

- Branch updated to origin/integration (8fdfc4e95) before this plan was written; none of the files the plan edits changed in that update.
- Plan checks: 12 tasks, 12 criteria blocks, 4 phases, 14 criteria IDs each once on a `Covers:` line, no checkbox or numbered line.
- Draft `CLAUDE.md` sentences measured at 18785 bytes against the 18846 cap.
