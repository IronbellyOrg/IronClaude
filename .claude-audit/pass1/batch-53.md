# Batch 53 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `POST-REFLECT-TASK.md` — finished-looking task file at the repo root (created 2026-06-22, status "Blocked", line 6), points at `.dev/tasks/to-do/TASK-RF-reflect-reviewer-guard-...`; its product `src/superclaude/agents/reflect-reviewer.md` exists; only live mention is a string in tests/review/test_review_card_convert.py:338.
- [ ] `PROJECT_INDEX.md` — stale generated index (line 3-4: generated 2026-10-14, version 4.3.5; pyproject.toml:7 is 6.5.0); generator `/sc:index-repo` removed in 6.0.0 (docs/releases/v6.0.0.md:121); docs/testing/v6.4.0/post-release-report.md:124 says "update or delete: owner decision".
- [ ] `SECURITY.md` — security policy still written for "SuperClaude Framework", with the upstream maintainer's personal email as contact (line 16) and `SuperClaude --version` (line 48); this fork never interacts with upstream. No live reference found (pattern `SECURITY\.md` in src, tests, docs, scripts, root, .github: 0 real hits).

## Keep (verified legitimate)

- `tests/unit/test_token_budget.py` — tests TokenBudgetManager; target exists at src/superclaude/pm_agent/token_budget.py:17 (pytest discovery, pyproject.toml:103-104)
- `tests/vcs/__init__.py` — empty package marker, needed for the relative imports (referenced by: tests/vcs/test_contract.py:23, tests/vcs/test_fixtures.py:208)
- `tests/vcs/conftest.py` — shared fixtures for the vcs helper tests, loaded by pytest convention (referenced by: tests/vcs/test_argv_shape.py:16; targets src/superclaude/skills/sc-git-protocol/scripts at conftest.py:28)
- `tests/vcs/test_argv_shape.py` — tests the add/commit argument shape of vcs.py (pytest discovery; referenced by: tests/vcs/test_stage_plan.py:1163)
- `tests/vcs/test_check_message.py` — tests the check-message verb of vcs.py (pytest discovery; imports tests/vcs/conftest.py SCRIPTS at line 20; target vcs.py exists)
- `tests/vcs/test_contract.py` — tests the JSON envelope of all seven vcs verbs (pytest discovery; imports .conftest at line 23; target vcs.py exists)
- `tests/vcs/test_crash_points.py` — tests reconcile and crash recovery of the vcs helper (pytest discovery; referenced by: tests/vcs/test_contract.py:24, tests/vcs/test_resolution.py:29)
- `tests/vcs/test_eligibility.py` — tests the ledger reader of vcs_plan (pytest discovery; target src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py exists)
- `tests/vcs/test_evidence_kinds.py` — tests vcs_evidence limits and generated-file rules (pytest discovery; target src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py exists)
- `tests/vcs/test_evidence_policy.py` — tests vcs_evidence guard rules and the plugin mirror copy (pytest discovery; imports .conftest at line 12; target exists)
- `tests/vcs/test_fixtures.py` — tests the shared fixtures of tests/vcs/conftest.py (pytest discovery; imports tests.vcs.conftest at line 208)
- `tests/vcs/test_helper_readonly.py` — tests the read-only git runner of vcs_plan.py (pytest discovery; target path named at lines 19-22 exists)
- `tests/vcs/test_hook_emulator.py` — tests the hook emulator fixture of conftest.py (pytest discovery; uses fixtures `repo`, `hook_emulator` at line 29)
- `tests/vcs/test_hook_refusal.py` — tests the verify verb under hook outcomes (pytest discovery; referenced by: tests/vcs/test_only_semantics.py:19, tests/vcs/test_worktree_protection.py:39)
- `tests/vcs/test_only_semantics.py` — tests what `git commit --only` leaves staged (pytest discovery; imports .conftest at line 18; target vcs.py exists)
- `tests/vcs/test_precommit_spike.py` — compares the emulator with real pre-commit, skips when pre-commit is absent (pytest discovery; named by tests/vcs/test_hook_emulator.py:6)
- `tests/vcs/test_preflight.py` — tests the preflight verb of the vcs helper (pytest discovery; imports .conftest at line 23; target vcs.py exists)
- `tests/vcs/test_resolution.py` — tests the resolve-check verb (pytest discovery; imports .conftest at line 28; target vcs.py exists)
- `tests/vcs/test_rules.py` — tests vcs_rules.py constants and allow-list (pytest discovery; target path named at lines 14-17 exists)
- `tests/vcs/test_stage_plan.py` — tests stage-plan path mode (pytest discovery; referenced by: tests/vcs/test_contract.py:25, tests/vcs/test_crash_points.py:27)
- `tests/vcs/test_stage_plan_bulky_evidence.py` — tests stage-plan refusal of bulky evidence (pytest discovery; imports .conftest at line 19; target vcs_evidence.py exists)
- `tests/vcs/test_submodules.py` — tests vcs_submodules.py rows and the submodules verb (pytest discovery; imports .conftest at line 22; target vcs_submodules.py exists)
- `tests/vcs/test_vcs_entry.py` — tests emit and exit codes of vcs.py (pytest discovery; imports .conftest at line 17; target vcs.py exists)
- `tests/vcs/test_worktree_protection.py` — tests protection of work outside the commit set (pytest discovery; imports .conftest at line 38; target vcs.py exists)
- `tests/worktree_cleanup/__init__.py` — empty package marker, needed for relative imports (referenced by: tests/worktree_cleanup/test_archive.py:21)
- `tests/worktree_cleanup/conftest.py` — shared support for scripts/worktree_cleanup.py tests, pytest convention (referenced by: tests/worktree_cleanup/test_runner.py:16; target at conftest.py:20 exists)
- `tests/worktree_cleanup/test_archive.py` — tests the .dev archive step (pytest discovery; referenced by: tests/worktree_cleanup/test_removal.py:17, test_save_limit.py:18)
- `tests/worktree_cleanup/test_automation_definition.py` — checks scripts/worktree_cleanup_orca_automation.md (pytest discovery; target named at lines 11-12 exists)
- `tests/worktree_cleanup/test_claimed_state.py` — tests that claim and sync-dev leftovers count as generated, issue 1342 (pytest discovery; imports .conftest at line 21)
- `tests/worktree_cleanup/test_facts.py` — tests the Orca, git and GitHub facts readers (pytest discovery; referenced by: tests/worktree_cleanup/test_archive.py:22; reads fixtures/ at line 15)
- `tests/worktree_cleanup/test_git_facts.py` — tests the test support and git facts (pytest discovery; imports .conftest at line 18)
- `tests/worktree_cleanup/test_pipeline.py` — tests the removal pipeline end to end (pytest discovery; referenced by: tests/worktree_cleanup/test_safety.py:21)
- `tests/worktree_cleanup/test_removal.py` — tests the save, clear and remove steps (pytest discovery; referenced by: tests/worktree_cleanup/test_save_limit.py:29)
- `tests/worktree_cleanup/test_retire_copy.py` — tests the decision-ledger retire copy, issue 989 (pytest discovery; imports superclaude.cli.asks at line 25 and tests/asks/test_decision_append.py, both exist)
- `tests/worktree_cleanup/test_rules.py` — tests the nine keep-or-remove rules (pytest discovery; imports .conftest at line 458)
- `tests/worktree_cleanup/test_runner.py` — tests the allowlisted command runner (pytest discovery; referenced by: tests/worktree_cleanup/test_safety.py:22)
- `tests/worktree_cleanup/test_safety.py` — safety cases over every verb (pytest discovery; referenced by: tests/worktree_cleanup/test_runner.py:925, test_verbs.py:1153)
- `tests/worktree_cleanup/test_save_limit.py` — tests the save limit, issue 1342 (pytest discovery; imports .conftest at line 17)
- `tests/worktree_cleanup/test_shadow_rule.py` — tests rule 9, keep until side-by-side results are on the development branch (pytest discovery; imports .conftest at line 8)
- `tests/worktree_cleanup/test_verbs.py` — tests the list, archive, retire and prune verbs (pytest discovery; referenced by: tests/worktree_cleanup/test_pipeline.py:19)
- `docs/onboarding/ironclaude-onboarding.html` — onboarding slide deck (referenced by: tests/docs/test_onboarding_deck.py:10, tests/core/test_how_we_work_worktree_policy.py:17)
- `AGENTS.md` — one-paragraph pointer to CLAUDE.md for AI agents (referenced by: tests/core/test_how_we_work_routing_table.py:346)
- `CHANGELOG.md` — release change log (referenced by: scripts/release_prep.py:102, README.md:222)
- `CLAUDE.md` — project instructions loaded by Claude Code by name (referenced by: AGENTS.md:3, tests/core/test_how_we_work_routing_table.py:346)
- `CONTRIBUTING.md` — contributor rules for the fork (referenced by: docs/developer-guide/git-standards-protocols.md:112; GitHub convention file)
- `KNOWLEDGE.md` — accumulated debugging lessons (referenced by: CLAUDE.md:188, README.md:224, src/superclaude/cli/audit/profiler.py:47)
- `README.md` — project readme, package metadata (referenced by: pyproject.toml:9, pyproject.toml:89)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none) Method note: the first 12 to 50 lines of every text file were read; no Python file in the batch matched the wiring patterns (`Optional[Callable]`, `Callable | None`, `*_REGISTRY` and similar: 0 matches in tests/vcs, tests/worktree_cleanup, tests/unit), and none sits in a provider directory. Not checked: whether the tests pass (none were run), and whether tests/review/test_review_card_convert.py:338 opens POST-REFLECT-TASK.md or only parses the string (it reads as string only).

## Summary

- DELETE: 0 | REVIEW: 3 | KEEP: 47 | .gitignore: 0
