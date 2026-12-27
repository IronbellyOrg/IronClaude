# Codegraph grounding

## Run state

- index_state: fresh (7222 files, 0 changes since index)
- checked_at: 2026-12-27T08:41Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1787
- projectPath: the worktree root
- access mode: MCP status; symbol lookups were done with Grep and Read

## Resolved symbols

- `_get_skill_source`, `_is_valid_skill_dir`, `list_available_skills`: `src/superclaude/cli/install_skill.py:111-195` (read)
- `_shipped_skills`, `ROOT_SKILLS_DIR`: `scripts/gen_retired_install_data.py:42-43,110-116`
- `_SURFACE_DIRS`: `tests/skills/test_issue_worker_agents.py:783-801`; `_SCAN_TREES`: `tests/skills/test_review_severity_rule.py:28`
- `_RETIRED`: `tests/docs/test_retired_docs_absent.py:10-29`

## Dependents

- `list_available_skills`: `install_skill.py:126`, `install_skills.py:79`, `main.py:139`, `install_retired_files.py:171`
- `_get_skill_source`: `install_skill.py:30`
- `gen_retired_install_data`: imported by `scripts/release_prep.py:58` and loaded by `tests/cli/test_install_retired_files.py:58`

## Pre-check

- 4 tasks: named files exist, symbols resolve by Grep, dependents listed; no unnamed dependent found.
