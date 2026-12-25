# Validation Report — Pass 1 (sample group 1)

**Date**: 2026-12-25
**Findings validated**: 50 / total not supplied to this validator (sample file `.claude-audit/validation/pass1-sample-1.tsv`)
**Sample rate**: 10% by design (5 per 50 files); I could not recompute it without the total.

Every grep below was run on the live tree with `.dev/` and `.claude-audit/` excluded, as the shared audit context requires.

## Validation Results

### Finding 1: `scripts/githubhttps.sh`
- **Original classification**: DELETE
- **Check 1 (Grep)**: PASS — pattern `githubhttps` gives 0 hits in the live tree; the only mentions are history under `.dev/`.
- **Check 2 (Content)**: PASS — the 7-line file sets a global git URL rewrite and runs `git ls-remote` against an unrelated outside repository, as described.
- **Check 3 (Classification)**: PASS — nothing sources, imports or globs it (Check 5a: no live wiring), and it is a one-off personal setup script.
- **Check 4 (Evidence)**: PASS — pattern, search scope, zero count and the no-glob statement are all present.
- **Overall**: CONFIRMED

### Finding 2: `plugins/superclaude/hooks/scripts/freshness-file-changed.sh`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: FAIL — "no test pins this copy" is false: `docs/testing/release/plugin-drift.md:48` lists this exact path, and `tests/skills/test_release_testing_baselines.py:34` reads that list and fails when a listed file is gone.
- **Check 2 (Content)**: PASS — the header at lines 6-14 does say "NOT REGISTERED IN v1", and `plugins/superclaude/hooks/hooks.json` has no entry for it.
- **Check 3 (Classification)**: PASS — REVIEW still holds, but removal would break the baseline test unless the list is edited too.
- **Check 4 (Evidence)**: FAIL — the test dependency is missing from the evidence (`src/superclaude/cli/install_hooks.py:47` is correct).
- **Overall**: DISCREPANCY
- **Discrepancy type**: FALSE NEGATIVE (not on a DELETE, so not critical)

### Finding 3: `docs/testing/v5.0.0/c-e2e-run.sh`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — pattern `c-e2e-run` shows this path named only inside `docs/testing/v5.0.0/` (README.md:66 and siblings).
- **Check 2 (Content)**: PASS — it installs tag v5.0.0 and hardcodes `/home/coder` paths (lines 11, 17, 27-28).
- **Check 3 (Classification)**: PASS — a version-pinned run record, with `docs/testing/release/e2e-install.sh` present as successor.
- **Check 4 (Evidence)**: PASS — reference and successor are both cited and reproducible.
- **Overall**: CONFIRMED

### Finding 4: `src/superclaude/cli/eval/suites/hook_latency_drift.yaml`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `src/superclaude/cli/eval/commands.py:684` is `sorted(suites_dir.glob("*.yaml"))`.
- **Check 2 (Content)**: PASS — the file is an eval suite for hook latency budgets and telemetry drift.
- **Check 3 (Classification)**: PASS — loaded by the directory glob.
- **Check 4 (Evidence)**: PASS — the loader is cited at the right line, though the description is the generic "eval suite".
- **Overall**: CONFIRMED

### Finding 5: `src/superclaude/cli/eval/suites/frontier_vs_cheap_combo.yaml`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — same glob at `commands.py:684`, and the file is in that folder.
- **Check 2 (Content)**: PASS — file exists in the suites folder; I did not read its body, and the description is generic.
- **Check 3 (Classification)**: PASS — loaded by the directory glob.
- **Check 4 (Evidence)**: PASS — loader cited correctly.
- **Overall**: CONFIRMED

### Finding 6: `src/superclaude/skills/sc-reflect-protocol/refs/cost-profile.yaml`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `cost-profile|cost_profile` in code gives only the two test file lists (`tests/skills/test_codegraph_adoption.py:134`, `tests/unit/test_cli_install.py:247`).
- **Check 2 (Content)**: PASS — the header says callers read it before invoking and reflect never reads it at runtime.
- **Check 3 (Classification)**: PASS — no reader exists and `Makefile:574-578` only prints "Hand-edit".
- **Check 4 (Evidence)**: PASS — pattern, scope and Makefile lines are given; its own SKILL.md also names it at :1839, which supports REVIEW over DELETE.
- **Overall**: CONFIRMED

### Finding 7: `src/superclaude/cli/eval/suites/workflow_simple_plan_grading.yaml`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — the stem has 0 hits in `*.py`, and `suites/README.md:23` lists it.
- **Check 2 (Content)**: PASS — lines 19-24 say "MANUAL REPLAY ONLY" and that the shipped runner cannot replay it.
- **Check 3 (Classification)**: PASS — a real question for a person, since the glob still discovers it.
- **Check 4 (Evidence)**: PASS — specific and reproducible.
- **Overall**: CONFIRMED

### Finding 8: `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `build-template.sh:45` is `. "$SELF_DIR/common.sh"` and `SKILL.md:43` names it.
- **Check 2 (Content)**: PASS — line 1 says it holds helpers shared by the skill's scripts and is sourced.
- **Check 3 (Classification)**: PASS — sourced by at least three sibling scripts.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 9: `src/superclaude/hooks/scripts/ask-format-check.sh`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `hooks.json:130` and `install_hooks.py:102` both name it.
- **Check 2 (Content)**: PASS — file exists and is registered for three hook events; body not read.
- **Check 3 (Classification)**: PASS — a registered, installed hook.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 10: `src/superclaude/scripts/session-init.sh`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `hooks.json:8`, `Makefile:160` and `install_hooks.py:104` all confirmed, plus "legacy" at `technical-architecture.md:70`.
- **Check 2 (Content)**: PASS — registered as the session-start command; body not read.
- **Check 3 (Classification)**: PASS — still registered and copied.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 11: `tests/cli/reflect/fixtures/degraded_tier1.yaml`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/cli/reflect/test_runner_e2e.py:71` loads it.
- **Check 2 (Content)**: PASS — file exists; also loaded at `test_verdict_mapping.py:68`.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 12: `tests/review/fixtures/reflect_cards/yaml-deviation-class.yaml`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/review/test_review_card_convert.py:210` names it.
- **Check 2 (Content)**: PASS — file exists in the folder the test's `FIX` path points at.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 13: `tests/skills/fixtures/review_severity_cap_edits.yaml`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/skills/test_review_severity_rule.py:263` reads it.
- **Check 2 (Content)**: PASS — my row count is 51, matching "51 severity-rule edits".
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 14: `tests/cli/reflect/fixtures/reachability_skip_no_reachability.yaml`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `test_verdict_mapping.py:321` loads it.
- **Check 2 (Content)**: PASS — it is a reflect contract fixture (status success, tier 2).
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 15: `tests/cli/reflect/fixtures/autofixable_drift.yaml`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `test_fix_loop.py:43` names it.
- **Check 2 (Content)**: PASS — file exists and is used in several fix-loop cases.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 16: `PROJECT_INDEX.json`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `src/superclaude/agents/repo-index.md:17` and `docs/releases/v6.0.0.md:121` both confirmed, and no code opens the JSON.
- **Check 2 (Content)**: PASS — metadata says version 4.3.5, generated 2026-10-14, while `pyproject.toml:7` is 6.5.0.
- **Check 3 (Classification)**: PASS — stale, but an agent still names it and the release note says existing files stay.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 17: `tests/swarm/fixtures/bare_review_v1/golden/partial-with-timeout/return-contract.yaml`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `test_bare_review_golden_regen.py:303` writes it, and `test_bare_review_parity.py:297` globs only `bare-review-*.md`.
- **Check 2 (Content)**: PASS — it is a partial-status contract with 2 of 3 reviewers succeeded.
- **Check 3 (Classification)**: PASS — no active test reads the golden contract.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 18: `src/superclaude/cli/review/data/review-panel.reflect-lite.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/review/test_review_reflect_templates.py:18` names `reflect-lite`.
- **Check 2 (Content)**: PASS — file exists and is resolved by name at `panel.py:435`.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 19: `src/superclaude/cli/review/data/review-panel.decide-eval-solo-t1b.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/review/decide/eval/test_freeze.py:473` names the full file name.
- **Check 2 (Content)**: PASS — file exists.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 20: `tests/troubleshoot/fixtures/procedures/primitivegrep/decoy.sh`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `test_primitivegrep_targeting.py:16` reads it.
- **Check 2 (Content)**: PASS — the test docstring calls it the decoy that must be excluded.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 21: `src/superclaude/mcp/configs/context7.json`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — the only code mentions are the file lists at `tests/unit/test_cli_install.py:132` and `:394`; `test_install_mcp_registry.py` opens only `morphllm.json`.
- **Check 2 (Content)**: PASS — a 9-line npx template for the context7 server.
- **Check 3 (Classification)**: PASS — no loader, and the deleted `tavily.json` precedent is real (`tests/cli/test_install_mcp_tavily.py:48`).
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 22: `docs/memory/reflect/deviation-patterns-fix-flaky-parallel-thread-test.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — nothing names the file; note that the bare slug has 2 hits in `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` as a worktree path, not as this file.
- **Check 2 (Content)**: PASS — one entry dated 2026-11-08.
- **Check 3 (Classification)**: PASS — `docs/developer-guide/session-memory.md:94` confirms the read-by-slug rule and 90 days.
- **Check 4 (Evidence)**: PASS — "grep: 0" should state it searched the file name, not the slug.
- **Overall**: CONFIRMED

### Finding 23: `docs/developer-guide/orca-run-use-test-result.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/skills/test_run_use_procedure.py:17` builds this path.
- **Check 2 (Content)**: PASS — file exists; body not read.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 24: `src/superclaude/cli/review/data/review-panel.reflect-pre-x2.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `panel.py:435` builds `review-panel.{name}.json` and `test_review_reflect_templates.py:16` names `reflect-pre-x2`.
- **Check 2 (Content)**: PASS — file exists.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 25: `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `src/superclaude/cli/estimate/estimate_table.py:39` holds this exact path.
- **Check 2 (Content)**: PASS — the module docstring calls it the shipped reference table.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 26: `docs/testing/master-51f0c9a1/sysop/E07-orca-worker-hooks.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — no file outside its own folder names the path; note the same-folder `post-release-manifest.json:2640` and `post-release-report.md:111` do.
- **Check 2 (Content)**: PASS — anchored to 51f0c9a1, and the v6.4.0 guide line 3 says "Carried forward from the 51f0c9a1 guide".
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS — "no live file" should read "no file outside its own folder".
- **Overall**: CONFIRMED

### Finding 27: `docs/testing/master-51f0c9a1/user/D08-hooks-freshness-pragmatic.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `docs/testing/v6.4.0/user/D08-hooks-freshness-pragmatic.md:5` has the Supersedes line naming this path.
- **Check 2 (Content)**: PASS — a user guide anchored to 51f0c9a1.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 28: `docs/testing/release/G08-coordination.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `templates/catalogue.md:12` is the G08 row naming this path.
- **Check 2 (Content)**: PASS — the row title is "Coordination and observability".
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 29: `docs/testing/master-51f0c9a1/c-e2e-transcript.txt`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `docs/getting-started/upgrading.md:44` and `:414` both cite it as the record.
- **Check 2 (Content)**: PASS — a saved install-run output.
- **Check 3 (Classification)**: PASS — an active user doc points at it.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 30: `docs/testing/release/G18-installer-doctor.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `templates/catalogue.md:22` is the G18 row naming this path.
- **Check 2 (Content)**: PASS — the row title is "Installer, doctor, MCP, version".
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 31: `docs/testing/v5.0.0/impact-validation/william.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — the path appears only in `tests/pr_submit/fixtures/cosmos-pr377-late-comment.json` (line 31 and three more), as data.
- **Check 2 (Content)**: PASS — line 3 says it is one person's instructions for issue 354.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 32: `docs/testing/v5.0.0/user/D15-eval-harness.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: FAIL — "cited only by" the master manifest at :1756 is false: four more files outside its folder cite it (`docs/testing/v6.0.0/post-release-manifest.json:1028`, `docs/testing/v6.4.0/post-release-manifest.json:2131`, `docs/testing/master-51f0c9a1/user/D11-eval-harness.md:5`, `docs/testing/v6.4.0/user/D11-eval-harness.md:5`).
- **Check 2 (Content)**: PASS — it is the 5.0.0 guide, and both D11 guides say they supersede it.
- **Check 3 (Classification)**: PASS — REVIEW still holds, since those citations are supersede and history lines and `docs/testing/release/` has no hit.
- **Check 4 (Evidence)**: FAIL — the reference list is undercounted.
- **Overall**: DISCREPANCY
- **Discrepancy type**: FALSE NEGATIVE (not on a DELETE, so not critical)

### Finding 33: `docs/testing/v6.0.0/post-release-manifest.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `resolve.py:529` is `place.rglob(MANIFEST_NAME)` over `docs/testing`.
- **Check 2 (Content)**: PASS — file exists with the manifest name.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 34: `docs/testing/release/a6-baseline.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/skills/test_release_testing_baselines.py:35` builds this path.
- **Check 2 (Content)**: PASS — line 1 says it is the baseline of unscoped `gh` lines.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 35: `docs/testing/v5.0.0/post-release-manifest.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — the same `rglob` at `resolve.py:529`.
- **Check 2 (Content)**: PASS — file exists with the manifest name.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 36: `docs/testing/v6.4.0/user/D14-review-cli.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — the only mention besides itself is the same-folder `post-release-manifest.json:2971`.
- **Check 2 (Content)**: PASS — line 3 says "New guide", and `docs/testing/v6.4.0/README.md:5,14` say the format was dropped.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 37: `docs/testing/v6.4.0/user/D02-mcp-servers.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — every hit for the v6.4.0 path is inside `docs/testing/v6.4.0/`; outside hits name the v5.0.0 or master guides.
- **Check 2 (Content)**: PASS — an MCP guide anchored to tag v6.4.0.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 38: `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `SKILL.md:307` and `:1833` both name it (10 mentions in all).
- **Check 2 (Content)**: PASS — file exists; body not read.
- **Check 3 (Classification)**: PASS — named by its own skill file.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 39: `src/superclaude/commands/release-testing.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/commands/test_release_testing_command.py:12` and `src/superclaude/core/HOW-WE-WORK.md:240` both name it.
- **Check 2 (Content)**: PASS — file exists in the commands folder.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 40: `docs/testing/v6.5.0/post-release-report.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `resolve.py:856` lists `post-release-report.md` in the record file set.
- **Check 2 (Content)**: PASS — the file sits beside the 6.5.0 manifest.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 41: `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `tests/sc-task/` is at SKILL.md:24, 47 and 311, a glob for that folder finds 0 files, and `validate-tests.md:112` activates the skill.
- **Check 2 (Content)**: PASS — the skill's default target is that missing folder.
- **Check 3 (Classification)**: PASS — a live primitive that describes inputs that are gone.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 42: `src/superclaude/templates/documents/release-spec-template.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `spec-panel.md:220` names the `examples/` copy, and the only mention of this copy is `tests/unit/test_cli_install.py:303`.
- **Check 2 (Content)**: PASS — the two copies differ at line 8 (one has a blank quote line there).
- **Check 3 (Classification)**: PASS — a near-duplicate that needs a human decision.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 43: `tests/audit/fixtures/execution_context/minimal_buildrequest.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `test_execution_context_minimal_buildrequest.py:18` builds this path.
- **Check 2 (Content)**: PASS — line 26 says it mirrors the reduced form of the header block.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 44: `tests/cli/eval/fixtures/summary_schema/invalid_missing_counts_subfield.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/cli/eval/test_summary_schema.py:178` loads it.
- **Check 2 (Content)**: PASS — the test name says the missing-counts case must fail.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 45: `src/superclaude/skills/sc-release-testing-protocol/refs/result.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `SKILL.md:27` names `refs/result.md` (also :76, :87, :119).
- **Check 2 (Content)**: PASS — file exists; body not read.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 46: `tests/issue_pipeline/fixtures/recorded/OWNER-INPUT.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `OWNER-INPUT|OWNER_INPUT` in `tests/` gives one hit, the sibling `README.md:3`.
- **Check 2 (Content)**: PASS — the whole file is `ISSUE: 452`.
- **Check 3 (Classification)**: PASS — no test opens it, and its purpose is unclear.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 47: `tests/hooks/fixtures/launch_level/ob_h1/README.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `test_launch_level_observations.py:60` asserts the README is a file.
- **Check 2 (Content)**: PASS — line 3 says every file is a synthetic hook payload.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 48: `tests/issue_watch/fixtures/_assumed_shape/rest_comments_marker.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/issue_watch/conftest.py:584` loads it.
- **Check 2 (Content)**: PASS — file exists; the loader reads its `payload` list.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 49: `tests/issue_watch/fixtures/_assumed_shape/gh_stderr_rate_403.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `conftest.py:622` maps `rate_403` to this file.
- **Check 2 (Content)**: PASS — file exists; `test_github.py` reads its `stderr` key.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

### Finding 50: `tests/hooks/fixtures/launch_level/ob_h1/item4-typed-implement-prompt.json`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `test_launch_level_observations.py:53` globs `item[1-9]-*.json` in this folder.
- **Check 2 (Content)**: PASS — the file name matches the glob and the test requires items 1 to 9.
- **Check 3 (Classification)**: PASS.
- **Check 4 (Evidence)**: PASS.
- **Overall**: CONFIRMED

## Summary
- **Total validated**: 50
- **Confirmed accurate**: 48 (96%)
- **Discrepancies found**: 2 (4%)
- **Discrepancy breakdown**: FALSE NEGATIVE 2 (both undercounted references on REVIEW findings); FALSE POSITIVE 0; LAZY 0; MISCLASSIFICATION 0; wiring types 0
- **Critical**: 0 (the single DELETE in the sample has no live reference)

## Validation Status: PASS

## Recommendations
- **Plugin-mirror files:** before repeating "no test pins this copy", check `docs/testing/release/plugin-drift.md`. `tests/skills/test_release_testing_baselines.py` fails when a file on that list is removed or when the counts change.
- **"Cited only by" claims on version-pinned docs:** re-run the grep across every `docs/testing/*/` folder. Later manifests and "Supersedes" lines often name older guides.
- **Wording:** say "no reference outside its own folder" instead of "no live file", and state whether a zero count was for the file name or the slug (findings 22 and 26 are notes, not discrepancies).
- **Not checked:** I did not read the bodies of findings 5, 9, 10, 23, 38 and 45 beyond confirming the file exists and the cited reference is real. I did not run any test.
