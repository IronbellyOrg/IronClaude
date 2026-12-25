# Batch 36 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `tests/core/test_start_rule_block.py` — pins the start-rule block of the routing guide (pytest discovery, pyproject.toml:103-104; target src/superclaude/core/HOW-WE-WORK.md exists, named at its line 14)
- `tests/docs/test_branch_protection_rulesets.py` — pins the branch ruleset JSON files and their guide (pytest discovery; imports superclaude.cli.branch_roles at line 8; .github/rulesets/*.json and docs/developer-guide/branch-protection.md exist)
- `tests/docs/test_chrome_devtools_mcp_removed.py` — guard that the removed chrome-devtools docs stay gone and the Playwright files stay (pytest discovery; the 4 Playwright files of lines 14-17 exist)
- `tests/docs/test_onboarding_deck.py` — checks the onboarding deck names only real commands and flags (pytest discovery; docs/onboarding/ironclaude-onboarding.html, line 10, exists)
- `tests/docs/test_post_release_docs.py` — pins the changelog entry and guide section of the post-release command (pytest discovery; heading of line 27 found at CHANGELOG.md:209)
- `tests/docs/test_private_repo_protection_decision.py` — pins the private-repository protection decision page (pytest discovery; docs/developer-guide/private-repo-protection-decision.md, line 14, exists)
- `tests/docs/test_release_procedure.py` — pins the commands of the release procedure page (pytest discovery; docs/developer-guide/release-procedure.md, line 13, exists)
- `tests/docs/test_retired_docs_absent.py` — guard that 18 retired files stay absent and unlinked (pytest discovery, pyproject.toml:103-104; an absence guard, so no target file is expected)
- `tests/docs/test_tavily_doc_alignment.py` — drift guard for Tavily version text in src/superclaude and docs (pytest discovery; scan roots of line 13 exist)
- `tests/docs/test_test_suite_and_ci_page.py` — checks the CI page names real files and commands (pytest discovery; docs/developer-guide/test-suite-and-ci.md, line 13, exists)
- `tests/docs/test_watcher_docs_wording.py` — pins the issue watcher wording in four docs (pytest discovery; the docs of lines 11-13 and docs/designs/issue-watcher.md exist)
- `tests/docs/test_watcher_runbook_unified.py` — pins the owner runbook wording and headings (pytest discovery; docs/designs/issue-watcher-setup.md, line 10, exists)
- `tests/engine/__init__.py` — empty package marker, needed for the relative imports of this folder (referenced by: tests/engine/test_cli.py:30 `from . import fake_modules`)
- `tests/engine/callsites.py` — syntax-tree helper that finds process-start call sites (referenced by: tests/engine/test_callsite_static.py:24)
- `tests/engine/fake_modules.py` — fake engine modules for the worker tests, also loaded by name string `fake_modules:M_<behavior>` (referenced by: tests/engine/test_cli.py:30, tests/engine/test_worker.py:30)
- `tests/engine/test_allowlist_asks.py` — tests the allowed command lists of the ask code (pytest discovery; imports superclaude.cli.asks.module and policy at lines 11-12, both exist)
- `tests/engine/test_allowlist_gh.py` — tests the read-only gh rule of the engine allowlist (pytest discovery; imports superclaude.cli.engine.allowlist at line 18, exists)
- `tests/engine/test_allowlist_inbox.py` — tests the inbox peek rule (pytest discovery; imports superclaude.cli.engine.allowlist at line 13, exists)
- `tests/engine/test_allowlist_isolation.py` — tests that each caller has its own policy (pytest discovery; imports superclaude.cli.asks.module at line 16 and sweep.probes at line 18, both exist)
- `tests/engine/test_allowlist_sweep.py` — tests the sweep module policy objects (pytest discovery; imports superclaude.cli.sweep ledger, probes, module at lines 13-14, all exist)
- `tests/engine/test_allowlist_watch.py` — tests the coordinator watcher's three allowed commands (pytest discovery; imports superclaude.cli.coord_watch.policy at line 12, exists)
- `tests/engine/test_callsite_inventory.py` — inventory of every process-start site against its policy (pytest discovery; also imported by tests/engine/test_callsite_static.py:25; tests/paid/harness.py exists)
- `tests/engine/test_callsite_static.py` — static check of command lists in source (pytest discovery; imports .callsites at line 24 and superclaude.cli.engine.allowlist at line 17)
- `tests/engine/test_cli.py` — tests the `engine tick` and `engine status` commands (pytest discovery; imports superclaude.cli.engine.cli at line 25, exists)
- `tests/engine/test_clock_identity.py` — tests the time helpers and their old import paths (pytest discovery; imports superclaude.cli.engine.clock at line 7, exists)
- `tests/engine/test_discover.py` — tests discovery of ready checkouts (pytest discovery; imports superclaude.cli.engine.discover at line 14, exists)
- `tests/engine/test_import_boundaries.py` — tests which packages the engine and ask code may import (pytest discovery; globs src/superclaude/cli/engine and asks at lines 15-16, both exist)
- `tests/engine/test_orca_identity.py` — tests the Orca runner and its old import path (pytest discovery; imports superclaude.cli.engine.orca at line 5, exists)
- `tests/engine/test_quiet_tick.py` — end-to-end offline test of the quiet tick and single wake (pytest discovery; imports superclaude.cli.coord_watch.policy at line 29 and engine.state at line 30)
- `tests/engine/test_registry.py` — tests the module registry's time budget check (pytest discovery; imports superclaude.cli.engine.registry at line 7, exists)
- `tests/engine/test_registry_modules.py` — tests that the registry loads the three module specs (pytest discovery; imports superclaude.cli.engine.registry at line 8, exists)
- `tests/engine/test_run_list.py` — tests the paged read of the Orca run list (pytest discovery; imports superclaude.cli.engine.orca at line 9, exists)
- `tests/engine/test_runbook.py` — ties the sweep engine runbook's commands to the real command options (pytest discovery; docs/developer-guide/sweep-engine-runbook.md, line 26, exists)
- `tests/engine/test_schedule.py` — tests the due rule and the tick lock (pytest discovery; imports superclaude.cli.engine.schedule at line 14, exists)
- `tests/engine/test_state_identity.py` — tests the lock and atomic-write helpers and old import paths (pytest discovery; imports superclaude.cli.engine.state at line 10, exists)
- `tests/engine/test_state_record.py` — tests the per-module state record (pytest discovery; imports superclaude.cli.engine.state at line 13, exists)
- `tests/engine/test_worker.py` — tests the tick controller and worker process (pytest discovery; imports superclaude.cli.engine.worker at line 26; also imported by tests/engine/test_workspace.py:30)
- `tests/engine/test_workspace.py` — tests one tick per project of a workspace (pytest discovery; imports superclaude.cli.engine.workspace at line 17, exists)
- `tests/engine/test_zero_invocation.py` — tests that a rejected command starts no process (pytest discovery; imports superclaude.cli.asks.policy at line 18 and engine.orca at line 20)
- `tests/estimate/__init__.py` — empty package marker, needed for `tests.estimate.*` imports (referenced by: tests/estimate/test_acquire.py:11)
- `tests/estimate/conftest.py` — shared recorded-response gh harness, loaded by pytest convention (referenced by: tests/estimate/test_acquire.py:11, tests/estimate/test_gh_calls.py:16)
- `tests/estimate/test_acquire.py` — tests the estimate data acquisition (pytest discovery; imports superclaude.cli.estimate.acquire at line 10, exists)
- `tests/estimate/test_active_time.py` — tests the active-time calculation (pytest discovery; imports superclaude.cli.estimate.active_time at line 5, exists)
- `tests/estimate/test_build_dataset.py` — tests the dataset builder (pytest discovery; imports superclaude.cli.estimate.build_dataset at line 9; tests/estimate/test_records.py, line 10, exists)
- `tests/estimate/test_classify_paths.py` — tests the path-to-subsystem classifier (pytest discovery; imports superclaude.cli.estimate.classify_paths at line 11, exists)
- `tests/estimate/test_collect.py` — tests the `estimate collect` command (pytest discovery; imports superclaude.cli.estimate.collect at line 18, exists)
- `tests/estimate/test_committed_privacy.py` — checks committed estimation files name no non-public repository (pytest discovery; imports superclaude.cli.estimate.acquire at line 10, exists)
- `tests/estimate/test_estimate_table.py` — tests the shipped estimate table and its build command (pytest discovery; imports superclaude.cli.estimate.estimate_table at line 15, exists)
- `tests/estimate/test_estimator_status.py` — keeps the estimator status document true to its sources (pytest discovery; .dev/estimation/evidence/estimator-status.md exists, test skips if absent)
- `tests/estimate/test_gh_calls.py` — checks every estimate tool's gh call is read-only (pytest discovery; globs src/superclaude/cli/estimate/*.py at line 19, folder exists)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 30 lines of all 48 non-empty files were read; the 2 `__init__.py` files are empty. Wiring check (pattern `Callable|_(REGISTRY|DISPATCH|HANDLERS|ROUTER|BUILDERS)\s*(:.*)?=\s*\{` over the batch folders): 1 hit, a docstring word at tests/estimate/conftest.py:72, so no wiring flag. Import targets were checked for existence by file listing, not by running the tests.

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
