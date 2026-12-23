# Batch 51 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `POST-REFLECT-TASK.md` — Root task record, status Blocked, dated June. Only reference is a sample string (tests/review/test_review_card_convert.py:338).
- [ ] `PROJECT_INDEX.md` — Repository index; README.md:225 calls it an old, unmaintained snapshot. Refresh, keep or remove?
- [ ] `agents/sc-README.md` — Lists only three agents and describes outdated copy steps; no references found outside `.dev/`.
- [ ] `agents/sc-backend-architect.md` — Old root copy; newer version in `src/superclaude/agents/`. The repo-root plugin manifest may auto-load it.
- [ ] `agents/sc-business-panel-experts.md` — Agent removed from product (CHANGELOG.md:355); leftover root copy, possibly auto-loaded by the root plugin manifest.
- [ ] `agents/sc-deep-research-agent.md` — Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`.
- [ ] `agents/sc-deep-research.md` — Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`.
- [ ] `agents/sc-devops-architect.md` — Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`.
- [ ] `agents/sc-frontend-architect.md` — Agent removed from product (CHANGELOG.md:356); leftover root copy, possibly auto-loaded by the root plugin manifest.
- [ ] `agents/sc-learning-guide.md` — Agent removed from product (CHANGELOG.md:357); leftover root copy, possibly auto-loaded by the root plugin manifest.
- [ ] `agents/sc-performance-engineer.md` — Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`.
- [ ] `agents/sc-python-expert.md` — Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`.
- [ ] `agents/sc-quality-engineer.md` — Old root copy; same-named source agent exists. Possibly auto-loaded through `.claude-plugin/plugin.json`.

## Keep (verified legitimate)
- `tests/vcs/test_helper_readonly.py` — pytest-discovered, pyproject.toml:103
- `tests/vcs/test_hook_emulator.py` — pytest-discovered, pyproject.toml:103
- `tests/vcs/test_hook_refusal.py` — tests/vcs/test_only_semantics.py:19
- `tests/vcs/test_only_semantics.py` — pytest-discovered, pyproject.toml:103
- `tests/vcs/test_precommit_spike.py` — pytest-discovered, pyproject.toml:103
- `tests/vcs/test_preflight.py` — pytest-discovered, pyproject.toml:103
- `tests/vcs/test_resolution.py` — pytest-discovered, pyproject.toml:103
- `tests/vcs/test_rules.py` — pytest-discovered, pyproject.toml:103
- `tests/vcs/test_stage_plan.py` — tests/vcs/test_contract.py:25
- `tests/vcs/test_stage_plan_bulky_evidence.py` — pytest-discovered, pyproject.toml:103
- `tests/vcs/test_submodules.py` — pytest-discovered, pyproject.toml:103
- `tests/vcs/test_vcs_entry.py` — pytest-discovered, pyproject.toml:103
- `tests/vcs/test_worktree_protection.py` — pytest-discovered, pyproject.toml:103
- `tests/worktree_cleanup/__init__.py` — package marker needed by relative import, tests/worktree_cleanup/test_archive.py:22
- `tests/worktree_cleanup/conftest.py` — tests/worktree_cleanup/test_archive.py:21
- `tests/worktree_cleanup/test_archive.py` — tests/worktree_cleanup/test_removal.py:17
- `tests/worktree_cleanup/test_automation_definition.py` — pytest-discovered, pyproject.toml:103
- `tests/worktree_cleanup/test_claimed_state.py` — pytest-discovered, pyproject.toml:103
- `tests/worktree_cleanup/test_facts.py` — tests/worktree_cleanup/test_archive.py:22
- `tests/worktree_cleanup/test_git_facts.py` — pytest-discovered, pyproject.toml:103
- `tests/worktree_cleanup/test_pipeline.py` — tests/worktree_cleanup/test_claimed_state.py:23
- `tests/worktree_cleanup/test_removal.py` — tests/worktree_cleanup/test_save_limit.py:29
- `tests/worktree_cleanup/test_retire_copy.py` — pytest-discovered, pyproject.toml:103
- `tests/worktree_cleanup/test_rules.py` — pytest-discovered, pyproject.toml:103
- `tests/worktree_cleanup/test_runner.py` — tests/worktree_cleanup/test_safety.py:22
- `tests/worktree_cleanup/test_safety.py` — tests/worktree_cleanup/test_runner.py:925
- `tests/worktree_cleanup/test_save_limit.py` — pytest-discovered, pyproject.toml:103
- `tests/worktree_cleanup/test_verbs.py` — tests/worktree_cleanup/test_claimed_state.py:24
- `docs/onboarding/ironclaude-onboarding.html` — tests/docs/test_onboarding_deck.py:10
- `AGENTS.md` — tests/core/test_how_we_work_routing_table.py:346
- `CHANGELOG.md` — scripts/release_prep.py:712
- `CLAUDE.md` — tests/identity/test_no_typed_names.py:121
- `CONTRIBUTING.md` — PROJECT_INDEX.md:87; standard GitHub contributor file
- `KNOWLEDGE.md` — CLAUDE.md:188
- `README.md` — tests/identity/test_no_typed_names.py:121
- `SECURITY.md` — PROJECT_INDEX.md:87; standard GitHub security policy file
- `agents/sc-pm-agent.md` — read by tests/commands/test_help_text_fixes.py:93

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 13 | KEEP: 37 | .gitignore: 0
- Not checked: tests were not run, and root agent copies were not compared line by line with their source versions.
- Risk: removing root agent files may affect tests that scan `agents/`; `agents/sc-pm-agent.md` is required by name.
