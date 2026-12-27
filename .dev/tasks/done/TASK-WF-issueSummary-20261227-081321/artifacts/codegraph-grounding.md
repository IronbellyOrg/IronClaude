# Codegraph grounding

## Run state

- index_state: not fresh (status reported interrupted index run, 10 files, 0 nodes)
- checked_at: 2026-12-27T07:56Z
- worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1789
- access mode: Grep and Read floor
- token: graph:stale

## Resolved symbols

- `scripts/gen_retired_install_data.py`: `_shipped_files` (82), `_skill_folders` (97), `_shipped_skills` (110), `generate` (140)
- `scripts/release_prep_write.py`: `_set_version` (44), `_cut_changelog` (54), `_regenerate_retire_data` (81), `edit` (103)
- `scripts/release_prep.py`: `_origin` (223), `_tags` (236)
- `scripts/complexity_facts.py`: `_gh` (ends near 226)

## Dependents

- `_shipped_files`, `_shipped_skills`: `scripts/release_prep.py:365-367` (always passes a ref), `generate`
- `generate`: `tests/cli/test_install_retired_files.py`
- `edit`: `writer.main`, `tests/release_prep/test_check.py:766,798,812`, `tests/release_prep/test_docs_sync.py`
- `ab_test_workflows.py`: `tests/skills/test_decide_pipeline_suite.py:712,717`, docs under `docs/memory/`
- `analyze_workflow_metrics.py`: docs under `docs/memory/`, `docs/reference/complexity-consumer-inventory.md:259,268`

## Pre-check
