# Batch 04 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete
- (none)

## Need Decision
- [ ] `tests/swarm/fixtures/bare_review_v1/golden/all-success/return-contract.yaml` — legacy-schema golden contract; no test reads it (grep "return-contract" in tests/swarm: only the env-gated regen writer test_bare_review_golden_regen.py:303 names it, and its input src/**/t2_normalize.py is gone); README.md:56 calls it a semantic reference only
- [ ] `tests/swarm/fixtures/bare_review_v1/golden/partial-with-timeout/return-contract.yaml` — same case: written by the env-gated regen test (test_bare_review_golden_regen.py:303), read by no active test; test_bare_review_parity.py:297 globs only bare-review-*.md in this folder
- [ ] `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/return-contract.yaml` — same case: no reader found; mentioned only in a comment (test_bare_review_parity.py:200) and golden/README.md:20 as a reference file
- [ ] `PROJECT_INDEX.json` — stale generated index (generated_at 2026-10-14, version 4.3.5; pyproject.toml:7 is 6.5.0); its generator /sc:index-repo was removed in 6.0.0 (docs/releases/v6.0.0.md:121); still named by src/superclaude/agents/repo-index.md:17; no code loader found
- [ ] `package.json` — npm wrapper manifest at version 4.1.7 that runs bin/install.js and bin/update.js, but `bin/` holds no files (glob bin/** = 0); repository URL points at the upstream org; 0 hits for "package.json" as this file in Makefile, scripts/, .github/

## Keep (verified legitimate)
- `tests/skills/fixtures/review_severity_sweep_edits.yaml` — rows for the review severity rule test (referenced by: tests/skills/test_review_severity_rule.py:297)
- `tests/troubleshoot/fixtures/procedures/primitivegrep/decoy.sh` — decoy input for the grep targeting test (referenced by: tests/troubleshoot/test_primitivegrep_targeting.py:16)
- `tests/troubleshoot/fixtures/procedures/primitivegrep/sink.sh` — target input for the grep targeting test (referenced by: tests/troubleshoot/test_primitivegrep_targeting.py:15)
- `tests/troubleshoot/fixtures/procedures/producers/io.sh` — producer enumeration fixture (referenced by: tests/troubleshoot/test_producers_enumeration.py:24)
- `update.sh` — documented clone update script, 4 commands (referenced by: tests/cli/test_update_script.py:12, docs/getting-started/upgrading.md:113)
- `plugins/superclaude/hooks/hooks.json` — plugin copy of the hook registrations (referenced by: tests/cli/test_install_hooks.py:715, parametrized over src and plugins)
- `plugins/superclaude/mcp/configs/context7.json` — plugin MCP server template, pinned as a shipped plugin resource (referenced by: tests/unit/test_cli_install.py:394)
- `plugins/superclaude/mcp/configs/morphllm.json` — plugin MCP server template (referenced by: tests/cli/test_install_mcp_registry.py:54)
- `plugins/superclaude/mcp/configs/playwright.json` — plugin MCP server template (referenced by: tests/docs/test_chrome_devtools_mcp_removed.py:17)
- `pyproject.toml` — package build, entry points and pytest config, version 6.5.0 (referenced by: tests/unit/test_cli_install.py:440, PROJECT_INDEX.json:6; build convention)
- `src/superclaude/cli/eval/schemas/summary.schema.json` — schema for the eval run summary (referenced by: src/superclaude/cli/eval/schemas/__init__.py:27)
- `src/superclaude/cli/eval/suites/suite.schema.json` — schema that validates eval suite files (referenced by: src/superclaude/cli/eval/suites/__init__.py:12, loader.py:229)
- `src/superclaude/cli/observe/fixtures/base.json` — observer replay fixture (referenced by: src/superclaude/cli/observe/parse.py:751, loaded by name at parse.py:808)
- `src/superclaude/cli/observe/fixtures/duplicate-out-of-order.json` — observer replay fixture (referenced by: src/superclaude/cli/observe/parse.py:758)
- `src/superclaude/cli/observe/fixtures/empty.json` — observer replay fixture (referenced by: src/superclaude/cli/observe/parse.py:759)
- `src/superclaude/cli/observe/fixtures/golden-contradictory.json` — recorded Orca reply fixture (referenced by: tests/observe/test_golden_contract.py:22)
- `src/superclaude/cli/observe/fixtures/golden-missing.json` — recorded Orca reply fixture (referenced by: tests/observe/test_golden_contract.py:22)
- `src/superclaude/cli/observe/fixtures/golden-question-contradictory.json` — recorded question fixture (referenced by: tests/observe/test_fixtures.py:314)
- `src/superclaude/cli/observe/fixtures/golden-question-missing.json` — recorded question fixture (referenced by: tests/observe/test_fixtures.py:312)
- `src/superclaude/cli/observe/fixtures/golden-question-stale.json` — recorded question fixture (referenced by: tests/observe/test_fixtures.py:313)
- `src/superclaude/cli/observe/fixtures/golden-question-success.json` — recorded question fixture (referenced by: tests/observe/test_fixtures.py:311)
- `src/superclaude/cli/observe/fixtures/golden-stale.json` — recorded Orca reply fixture (referenced by: tests/observe/test_golden_contract.py:22)
- `src/superclaude/cli/observe/fixtures/golden-success.json` — recorded Orca reply fixture (referenced by: tests/observe/test_golden_contract.py:22)
- `src/superclaude/cli/observe/fixtures/historical.json` — observer replay fixture (referenced by: src/superclaude/cli/observe/parse.py:754)
- `src/superclaude/cli/observe/fixtures/injection.json` — observer replay fixture (referenced by: src/superclaude/cli/observe/parse.py:760)
- `src/superclaude/cli/observe/fixtures/long-identifiers.json` — observer replay fixture (referenced by: src/superclaude/cli/observe/parse.py:755)
- `src/superclaude/cli/observe/fixtures/missing-fields.json` — observer replay fixture (referenced by: src/superclaude/cli/observe/parse.py:757)
- `src/superclaude/cli/observe/fixtures/question-cap-100.json` — 100-question cap fixture (referenced by: tests/observe/test_question_cap.py:40)
- `src/superclaude/cli/observe/fixtures/shared-unmapped.json` — observer replay fixture (referenced by: src/superclaude/cli/observe/parse.py:753)
- `src/superclaude/cli/observe/fixtures/source-loss.json` — observer replay fixture (referenced by: src/superclaude/cli/observe/parse.py:756)
- `src/superclaude/cli/observe/fixtures/uneven.json` — observer replay fixture (referenced by: src/superclaude/cli/observe/parse.py:752)
- `src/superclaude/cli/observe/snapshot.schema.json` — schema of the observer snapshot export (referenced by: tests/observe/conftest.py:29)
- `src/superclaude/cli/review/data/review-default.json` — pointer that names the default review panel (referenced by: src/superclaude/cli/review/panel.py:449)
- `src/superclaude/cli/review/data/review-grader-evaluated.json` — list of grader arms that passed evaluation (referenced by: src/superclaude/cli/review/grader_select.py:21)
- `src/superclaude/cli/review/data/review-panel.classic.json` — packaged panel, the fallback panel (referenced by: src/superclaude/cli/review/panel_cmd.py:97; loaded by name at panel.py:435)
- `src/superclaude/cli/review/data/review-panel.decide-eval-small2.json` — decide eval panel (referenced by: src/superclaude/cli/review/decide/eval/freeze.py:379 by name; tests/review/decide/test_eval_templates.py:31)
- `src/superclaude/cli/review/data/review-panel.decide-eval-small3.json` — decide eval panel (referenced by: tests/review/decide/eval/test_freeze.py:55)
- `src/superclaude/cli/review/data/review-panel.decide-eval-solo-t1b.json` — decide eval panel (referenced by: tests/review/decide/eval/test_freeze.py:473)
- `src/superclaude/cli/review/data/review-panel.decide-eval-solo-t3.json` — decide eval panel (referenced by: folder glob at tests/review/decide/eval/test_freeze.py:117; by-name loader freeze.py:379)
- `src/superclaude/cli/review/data/review-panel.grader-a.json` — grader panel (referenced by: glob at src/superclaude/cli/review/panel_cmd.py:152; tests/review/test_review_panel.py:657)
- `src/superclaude/cli/review/data/review-panel.grader-b.json` — grader panel (referenced by: glob at src/superclaude/cli/review/panel_cmd.py:152; tests/review/test_review_panel.py:658)
- `src/superclaude/cli/review/data/review-panel.live7.json` — 7-reviewer panel `@live7` (referenced by: docs/reference/review-panel-live7.md:15; loaded by name at panel.py:435)
- `src/superclaude/cli/review/data/review-panel.reflect-enterprise.json` — reflect panel (referenced by: tests/review/test_review_reflect_templates.py:17)
- `src/superclaude/cli/review/data/review-panel.reflect-lite.json` — reflect panel (referenced by: tests/review/test_review_reflect_templates.py:18)
- `src/superclaude/cli/review/data/review-panel.reflect-post-x2.json` — reflect panel (referenced by: tests/review/test_review_reflect_templates.py:20)

## Add to .gitignore
- (none)

## Remaining / Not Audited
- (none; note: the observe fixture and review panel JSON files were classified from their loaders and tests, and their first lines were not opened one by one)

## Summary
- DELETE: 0 | REVIEW: 5 | KEEP: 45 | .gitignore: 0
