# Batch 05 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `commands/sc-spec-panel.md` - Legacy, uninstalled root copy; only a design doc names it. `tests/skills/test_review_severity_rule.py:174` still scans the folder.
- [ ] `commands/sc-test.md` - Legacy, uninstalled root copy with no live name reference; same folder scan. Decide the whole `commands/` folder together.
- [ ] `docs/designs/spec-panel-review-loop.md` - Design record; outside itself, only generated post-release records under `docs/testing/` mention it.

## Keep (verified legitimate)
- `src/superclaude/cli/review/data/review-panel.wonsol.json` - tests/cli/reflect/test_panel_engine.py:331 (loaded by name `@wonsol`, panel.py:435)
- `src/superclaude/cli/review/data/review-tiers.default.json` - src/superclaude/cli/review/panel.py:495
- `src/superclaude/cli/user_settings_defaults.json` - src/superclaude/cli/install_user_setup.py:232
- `src/superclaude/contracts/progress.schema.json` - src/superclaude/contracts/progress.py:846
- `src/superclaude/hooks/hooks.json` - Makefile:382
- `src/superclaude/mcp/configs/airis-agent.json` - tests/unit/test_cli_install.py:132 (file list only; no runtime reader found)
- `src/superclaude/mcp/configs/auggie.json` - tests/unit/test_cli_install.py:132 (file list only; no runtime reader found)
- `src/superclaude/mcp/configs/context7.json` - tests/unit/test_cli_install.py:132 (file list only; no runtime reader found)
- `src/superclaude/mcp/configs/mindbase.json` - tests/unit/test_cli_install.py:133 (file list only; no runtime reader found)
- `src/superclaude/mcp/configs/morphllm.json` - tests/cli/test_install_mcp_registry.py:46
- `src/superclaude/mcp/configs/playwright.json` - tests/docs/test_chrome_devtools_mcp_removed.py:15
- `src/superclaude/skills/ccsession-tag/ccsession-models.json` - src/superclaude/skills/ccsession-tag/models.py:63
- `src/superclaude/skills/ccsession-tag/ccsession.env.example` - src/superclaude/cli/install_ccsession.py:18
- `src/superclaude/skills/sc-auggie-review-protocol/evals/evals.json` - tests/unit/test_cli_install.py:183
- `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` - tests/estimate/test_estimate_table.py:24
- `src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json` - src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:21
- `src/superclaude/skills/sc-iteration-plan-protocol/data/handoff-routes.json` - src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py:22
- `src/superclaude/skills/sc-iteration-plan-protocol/data/qa-reads.json` - src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py:16
- `src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json` - src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py:27
- `src/superclaude/skills/sc-iteration-plan-protocol/data/thresholds.json` - src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/brief.py:29
- `src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json` - src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py:16
- `src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json` - src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:61
- `src/superclaude/skills/sc-iteration-plan-protocol/templates/team.example.json` - tests/skills/iteration_plan/test_config.py:66
- `src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json` - src/superclaude/skills/sc-post-release-protocol/SKILL.md:73
- `docs/designs/issue-watcher-live-test.md` - tests/issue_watch/test_auto_retry_gate.py:23
- `docs/designs/prd-spec-flag.md` - docs/designs/sc-issue-command.md:452
- `docs/designs/sc-release-testing.md` - tests/skills/test_release_testing_step_files.py:565
- `docs/designs/spec-panel-stoprule.md` - docs/user-guide/commands.md:1530
- `docs/developer-guide/orca-run-use-test-result.md` - tests/skills/test_run_use_procedure.py:17
- `docs/developer-guide/orca-run-use-test.md` - tests/skills/test_run_use_procedure.py:16
- `docs/developer-guide/paid-tests.md` - docs/developer-guide/README.md:72
- `docs/developer-guide/test-suite-and-ci.md` - tests/docs/test_test_suite_and_ci_page.py:13
- `docs/developer-guide/testing-debugging.md` - docs/developer-guide/README.md:21
- `docs/memory/reflect/deviation-patterns-fix-flaky-parallel-thread-test.md` - src/superclaude/skills/sc-reflect-protocol/SKILL.md:601 (path built from a task name)
- `docs/testing/master-51f0c9a1/README.md` - docs/getting-started/upgrading.md:44 (folder reference; index of this release record)
- `docs/testing/master-51f0c9a1/audit.log` - docs/testing/master-51f0c9a1/README.md:9 (tracked although gitignored)
- `docs/testing/master-51f0c9a1/c-e2e-transcript.txt` - docs/testing/master-51f0c9a1/README.md:11
- `docs/testing/master-51f0c9a1/post-release-manifest.json` - docs/testing/v6.4.0/post-release-manifest.json:12
- `docs/testing/master-51f0c9a1/post-release-report.md` - docs/testing/master-51f0c9a1/README.md:7
- `docs/testing/master-51f0c9a1/sysop/E01-ccsession-tier-policy.md` - docs/testing/v6.4.0/sysop/E01-ccsession-tier-policy.md:5
- `docs/testing/master-51f0c9a1/sysop/E02-ccsession-model-data-publishing.md` - docs/testing/v6.4.0/sysop/E02-ccsession-model-data-publishing.md:5
- `docs/testing/master-51f0c9a1/sysop/E03-issue-watch.md` - docs/testing/v6.4.0/sysop/E03-issue-watch.md:5
- `docs/testing/master-51f0c9a1/sysop/E04-issue-pipeline.md` - docs/testing/v6.4.0/sysop/E04-issue-pipeline.md:5
- `docs/testing/master-51f0c9a1/sysop/E05-sc-issue-claim-create-criteria.md` - docs/testing/master-51f0c9a1/post-release-manifest.json:2638
- `docs/testing/master-51f0c9a1/sysop/E06-launch-level-guard.md` - docs/testing/master-51f0c9a1/post-release-manifest.json:2639
- `docs/testing/master-51f0c9a1/sysop/E07-orca-worker-hooks.md` - docs/testing/master-51f0c9a1/post-release-manifest.json:2640
- `docs/testing/master-51f0c9a1/sysop/E08-observe.md` - docs/testing/master-51f0c9a1/post-release-manifest.json:2641

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 3 | KEEP: 47 | .gitignore: 0
