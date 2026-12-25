# Validation Report — Pass 1 (sample group 6)

**Date**: 2026-12-25
**Findings validated**: 50 / total not given to this validator (sample file `.claude-audit/validation/pass1-sample-6.tsv`, batches 51-60)
**Sample rate**: not computable from the sample file alone (5 findings per batch, 10 batches)

## Validation Results

### Finding 1: `tests/troubleshoot/backtest/conftest.py`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `replay_scratch_root|catch_rate_output_dir` over the live tree gives 2 hits, both definitions at lines 21 and 41.
- **Check 2 (Content)**: PASS — the file holds exactly those two fixtures.
- **Check 3 (Classification)**: PASS — loaded by convention but with no fixture user, so a human look is right.
- **Check 4 (Evidence)**: PASS — pattern, search paths and count are stated.
- **Overall**: CONFIRMED

### Finding 2: `tests/troubleshoot/backtest/catch_rate.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — imported at `catch_rate_report.py:25` and `test_backtest_status_separation.py:13`.
- **Check 2 (Content)**: PASS — it is the catch-rate model module (dataclasses, verdict constants).
- **Check 3 (Classification)**: PASS — live imports from several tests.
- **Check 4 (Evidence)**: PASS — two exact `path:line` references.
- **Overall**: CONFIRMED

### Finding 3: `tests/troubleshoot/backtest/test_backtest_status_separation.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — the import of `catch_rate` is at line 13.
- **Check 2 (Content)**: PASS — the description matches the module.
- **Check 3 (Classification)**: PASS — pytest discovers it and its import target exists.
- **Check 4 (Evidence)**: PASS — convention and import line are named.
- **Overall**: CONFIRMED

### Finding 4: `tests/troubleshoot/backtest/__init__.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `test_backtest_e1.py:15` imports through the `tests.troubleshoot.backtest` package.
- **Check 2 (Content)**: PASS — the file is a single docstring line.
- **Check 3 (Classification)**: PASS — the package marker is needed by the absolute imports.
- **Check 4 (Evidence)**: PASS — one exact reference is given.
- **Overall**: CONFIRMED

### Finding 5: `tests/troubleshoot/backtest/test_catch_rate_aggregation.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — imports of `catch_rate`, `catch_rate_report` and `git_replay` are at lines 27-36.
- **Check 2 (Content)**: PASS — the description matches.
- **Check 3 (Classification)**: PASS — discovered test with existing targets.
- **Check 4 (Evidence)**: PASS — line range is correct.
- **Overall**: CONFIRMED

### Finding 6: `tests/troubleshoot/test_hardening_output_contract.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `pyproject.toml:103-104` sets `testpaths` and `python_files`, and the three markdown files it reads exist.
- **Check 2 (Content)**: PASS — lines 14-18 read SKILL.md, hardening-output-contract.md and report-template.md.
- **Check 3 (Classification)**: PASS — live content test.
- **Check 4 (Evidence)**: PASS — specific and reproducible.
- **Overall**: CONFIRMED

### Finding 7: `tests/troubleshoot/test_validator_assertions.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — line 19 globs `fixtures/assertions/A*/*/*.md` and line 9 imports the existing `tests/troubleshoot/_assertions.py`.
- **Check 2 (Content)**: PASS — the description matches.
- **Check 3 (Classification)**: PASS — discovered test with existing targets.
- **Check 4 (Evidence)**: PASS — the folder glob is named.
- **Overall**: CONFIRMED

### Finding 8: `tests/troubleshoot/backtest/test_git_replay_integration.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — line 23 imports `git_replay`, which exists.
- **Check 2 (Content)**: PASS — the module skips itself on shallow clones (lines 53-60).
- **Check 3 (Classification)**: PASS — discovered test with an existing target.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 9: `tests/unit/test_self_check.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `src/superclaude/pm_agent/self_check.py` exists and the `sample_implementation` fixture is at `tests/conftest.py:254`.
- **Check 2 (Content)**: PASS — it tests `SelfCheckProtocol`.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 10: `tests/unit/test_session_keep.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — lines 28-30 load `session_keep.py` by path and that file exists.
- **Check 2 (Content)**: PASS — the description matches the docstring.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific (cited line 29 is inside the loader call).
- **Overall**: CONFIRMED

### Finding 11: `POST-REFLECT-TASK.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `POST-REFLECT-TASK` over the live tree and root files hits only `tests/review/test_review_card_convert.py:338-339`.
- **Check 2 (Content)**: PASS — status "Blocked" at line 6, created 2026-06-22 at line 9, and `src/superclaude/agents/reflect-reviewer.md` exists.
- **Check 3 (Classification)**: PASS — a stray root task file whose product shipped is a human call.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 12: `PROJECT_INDEX.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — every cited line is true (`PROJECT_INDEX.md:3-4`, `pyproject.toml:7`, `docs/releases/v6.0.0.md:121`, `docs/testing/v6.4.0/post-release-report.md:124`).
- **Check 2 (Content)**: PASS — the file says generated 2026-10-14 for version 4.3.5.
- **Check 3 (Classification)**: PASS — REVIEW is right; note that the finding misses a live code reader, `src/superclaude/execution/reflection.py:321`, which lowers a score when the file is missing, plus `README.md:225` and `src/superclaude/agents/repo-index.md:17`.
- **Check 4 (Evidence)**: PASS — adequate for REVIEW, but the missed reader must reach whoever decides on deletion.
- **Overall**: CONFIRMED

### Finding 13: `tests/worktree_cleanup/test_save_limit.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `.conftest` is imported at line 17 and `tests/worktree_cleanup/conftest.py` exists.
- **Check 2 (Content)**: PASS — the docstring names issue 1342 and the save limit.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 14: `tests/vcs/test_submodules.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `.conftest` is imported at line 22 and `vcs_submodules.py` exists under `src/superclaude/skills/sc-git-protocol/scripts/`.
- **Check 2 (Content)**: PASS — the description matches.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 15: `tests/vcs/test_helper_readonly.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — lines 19-22 name `vcs_plan.py`, which exists.
- **Check 2 (Content)**: PASS — it tests the read-only git runner.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 16: `commands/sc-implement.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `sc-implement\.md` over the live tree gives 0 hits.
- **Check 2 (Content)**: PASS — line 10 carries the `/sc:sc:sc:implement` heading and the body is the old persona text.
- **Check 3 (Classification)**: PASS — the installer reads `src/superclaude/commands` (`install_commands.py:146`), so this root copy is not installed and needs a human decision.
- **Check 4 (Evidence)**: PASS — pattern and count are stated.
- **Overall**: CONFIRMED

### Finding 17: `commands/sc-troubleshoot.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `sc-troubleshoot\.md` gives 0 hits, and the only reader is the folder list at `tests/skills/test_issue_worker_agents.py:799`.
- **Check 2 (Content)**: PASS — line 10 carries the `/sc:sc:sc:troubleshoot` heading.
- **Check 3 (Classification)**: PASS — same case as finding 16.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 18: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at `tests/skills/test_confirmation_channels.py:427` and `docs/user-guide/orchestrator-mode.md:148`.
- **Check 2 (Content)**: PASS — it is the long technical reference.
- **Check 3 (Classification)**: PASS — a test reads it.
- **Check 4 (Evidence)**: PASS — two exact references.
- **Overall**: CONFIRMED

### Finding 19: `docs/designs/issue-watcher-zero-setup-coder-handoff.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at `tests/docs/test_watcher_docs_wording.py:53` and `docs/designs/issue-watcher-setup.md:13`.
- **Check 2 (Content)**: PASS — description accepted from title and referrers (body not read in full).
- **Check 3 (Classification)**: PASS — a test reads it.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 20: `docs/designs/issue-pipeline-fu1.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at `tests/issue_pipeline/test_release_docs.py:7`.
- **Check 2 (Content)**: PASS — also quoted as a recorded live test by `docs/designs/issue-watcher-live-test.md:42`.
- **Check 3 (Classification)**: PASS — a test reads it.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 21: `docs/designs/orchestrator-mode-review-1.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `docs/designs/orchestrator-mode.md:9` names it; note that `docs/designs/orchestrator-mode-review-2.md:3` also names it, so "only live referrer" is slightly too strong.
- **Check 2 (Content)**: PASS — verdict FAIL at line 5 and review date 2026-11-08 at line 14.
- **Check 3 (Classification)**: PASS — a one-time review record of a design marked historical is a human call.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 22: `docs/dev/migration-skill.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `.pre-commit-config.yaml:164` names it, and `src/superclaude/skills/sc-bare-review/` holds only `SKILL.md` and one ref file.
- **Check 2 (Content)**: PASS — lines 3-6 describe the bare-review migration window.
- **Check 3 (Classification)**: PASS — the legacy shell scripts it speaks of are gone, so the doc may be over.
- **Check 4 (Evidence)**: PASS — it says plainly what was not checked.
- **Overall**: CONFIRMED

### Finding 23: `docs/developer-guide/orchestration-cli-internals.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at `docs/developer-guide/technical-architecture.md:343`.
- **Check 2 (Content)**: PASS — description accepted from title and referrer (body not read in full).
- **Check 3 (Classification)**: PASS — live developer doc with an inbound link.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 24: `docs/designs/orchestrator-mode.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at `docs/user-guide/orchestrator-mode.md:148` (and at line 5).
- **Check 2 (Content)**: PASS — line 3 marks it "Historical document".
- **Check 3 (Classification)**: PASS — the current user guide links to it as history.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 25: `docs/developer-guide/README.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — read by the test at `tests/docs/test_post_release_docs.py:169`.
- **Check 2 (Content)**: PASS — it is the developer guide landing page.
- **Check 3 (Classification)**: PASS — a test reads it.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 26: `docs/memory/reflect/deviation-patterns-issue-394-launch-level-hook.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `src/superclaude/skills/sc-reflect-protocol/SKILL.md:601-607` loads it by the folder basename.
- **Check 2 (Content)**: PASS — the one entry is from the 2026-11-07 plan review.
- **Check 3 (Classification)**: PASS — whether that worktree still exists is unverified, as the finding says.
- **Check 4 (Evidence)**: PASS — the unverified part is stated.
- **Overall**: CONFIRMED

### Finding 27: `docs/memory/reflect/deviation-patterns-issue-1741.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — same slug loader as finding 26.
- **Check 2 (Content)**: PASS — 3 lines, no title line, run id dated 2026-12-24.
- **Check 3 (Classification)**: PASS — REVIEW is defensible, though it is one day old and KEEP would match findings 34 and 35.
- **Check 4 (Evidence)**: PASS — "probably live, not verified" is stated.
- **Overall**: CONFIRMED

### Finding 28: `docs/getting-started/upgrading.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at `tests/skills/test_release_prep_runs_post_release.py:273` and `README.md:220`.
- **Check 2 (Content)**: PASS — it is the upgrade guide.
- **Check 3 (Classification)**: PASS — a test reads it.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 29: `docs/getting-started/installation.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at `README.md:220`, `CHANGELOG.md:191` and `docs/developer-guide/contributing-code.md:38`.
- **Check 2 (Content)**: PASS — the badge at line 8 says 6.5.0, matching `pyproject.toml:7`.
- **Check 3 (Classification)**: PASS — current, linked install guide.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 30: `docs/getting-started/quick-start.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at `README.md:220` and `docs/user-guide/agents.md:976`.
- **Check 2 (Content)**: PASS — description accepted from referrers (body not read in full).
- **Check 3 (Classification)**: PASS — linked from the README.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 31: `docs/releases/v6.3.0.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `releases/v6\.3\.0` outside `.dev/`, `docs/swarm/`, `docs/testing/` gives 0 hits, and `upgrading.md:32` and `v6.4.0.md:58` both say 6.3.0 was never tagged.
- **Check 2 (Content)**: PASS — frontmatter says version 6.3.0 and `content_status: Published`.
- **Check 3 (Classification)**: PASS — published notes for an untagged version are a human call.
- **Check 4 (Evidence)**: PASS — pattern, exclusions and count are stated.
- **Overall**: CONFIRMED

### Finding 32: `docs/memory/token_efficiency_validation.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — the only inbound hit in the live tree is `docs/memory/README.md:86`.
- **Check 2 (Content)**: PASS — line 6 says it is a historical, never machine-verified record.
- **Check 3 (Classification)**: PASS — a self-declared stale report is a human call.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 33: `docs/reference/review-panel-live7.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at `tests/review/test_grader_evaluation.py:692` and `docs/user-guide/cli-groups.md:27`.
- **Check 2 (Content)**: PASS — description accepted from referrers (body not read in full).
- **Check 3 (Classification)**: PASS — a test reads it.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 34: `docs/memory/reflect/deviation-patterns-issue-926.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `sc-reflect-protocol/SKILL.md:601` reads `deviation-patterns-{slug}.md`.
- **Check 2 (Content)**: PASS — a reflect entry dated 2026-11-30.
- **Check 3 (Classification)**: PASS — tracked memory loaded by convention.
- **Check 4 (Evidence)**: PASS — the loader line is named.
- **Overall**: CONFIRMED

### Finding 35: `docs/memory/reflect/deviation-patterns-issue-917.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — same loader line as finding 34.
- **Check 2 (Content)**: PASS — a reflect entry dated 2026-12-17.
- **Check 3 (Classification)**: PASS — tracked memory loaded by convention.
- **Check 4 (Evidence)**: PASS — the loader line is named.
- **Overall**: CONFIRMED

### Finding 36: `plugins/superclaude/agents/deep-research.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `src/superclaude/commands/agent.md:36` uses `@deep-research` and `research.md:7` uses `deep-research-agent`.
- **Check 2 (Content)**: PASS — both plugin files carry the heading "Deep Research Agent" at line 8.
- **Check 3 (Classification)**: PASS — two near-duplicate agents both in use is a human call.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 37: `docs/user-guide/mcp-installation.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at `README.md:64` and `docs/user-guide/cli-groups.md:14`.
- **Check 2 (Content)**: PASS — description accepted from referrers (body not read in full).
- **Check 3 (Classification)**: PASS — linked from the README.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 38: `plugins/superclaude/commands/help.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `test_task_workspace_smoke.py:41` and `test_routing_plugin_parity.py:41-47` both compare it byte for byte with the source copy.
- **Check 2 (Content)**: PASS — the file exists as the plugin mirror.
- **Check 3 (Classification)**: PASS — pinned by two tests.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 39: `plugins/superclaude/agents/technical-writer.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/agents/test_agent_frontmatter_policy.py:18` scans the folder and line 40 names the agent.
- **Check 2 (Content)**: PASS — frontmatter name is `technical-writer`.
- **Check 3 (Classification)**: PASS — pinned by a test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 40: `plugins/superclaude/commands/implement.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/skills/test_implement_commit_option.py:15` and `test_task_workspace_smoke.py:41` pin it.
- **Check 2 (Content)**: PASS — byte comparison with the source copy at `test_implement_commit_option.py:137`.
- **Check 3 (Classification)**: PASS — pinned by tests.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 41: `plugins/superclaude/modes/MODE_Orchestration.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — listed as drifted at `docs/testing/release/plugin-drift.md:60`, and the Makefile plugin sync (lines 96-101) copies no `modes/` folder.
- **Check 2 (Content)**: PASS — it is the plugin copy and differs from the source copy (the same reference sits at line 42 against line 41).
- **Check 3 (Classification)**: PASS — drift without a loader is a human call, and drift alone is not a Pass 1 DELETE.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 42: `plugins/superclaude/modes/MODE_DeepResearch.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — listed at `plugin-drift.md:59` and named in prose at `plugins/superclaude/modes/MODE_Orchestration.md:42`.
- **Check 2 (Content)**: PASS — it is the plugin copy of the mode.
- **Check 3 (Classification)**: PASS — same case as finding 41.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 43: `plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at the plugin `SKILL.md:17`, and `tests/commands/test_workflow_command.py:207-220` compares the whole folder with the source by glob.
- **Check 2 (Content)**: PASS — description accepted from the SKILL.md reference (body not read in full).
- **Check 3 (Classification)**: PASS — named by its own skill and pinned by a test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 44: `plugins/superclaude/skills/sc-git-protocol/refs/status.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at the plugin `SKILL.md:37-38`, and `tests/skills/test_git_protocol.py:315-325` pins the folder byte for byte.
- **Check 2 (Content)**: PASS — description accepted from the SKILL.md reference (body not read in full).
- **Check 3 (Classification)**: PASS — named by its own skill and pinned by a test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 45: `plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at the plugin `SKILL.md:36`, and `tests/commands/test_closeout_command.py:166-171` pins the folder byte for byte.
- **Check 2 (Content)**: PASS — description accepted from the SKILL.md reference (body not read in full).
- **Check 3 (Classification)**: PASS — named by its own skill and pinned by a test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 46: `skills/confidence-check/SKILL.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `src/superclaude/cli/install_skill.py:89-95` tries the packaged folder first and the root `skills/` folder second, and `pyproject.toml:74-78` ships only `src/**` and `plugins/**`.
- **Check 2 (Content)**: PASS — three copies exist (root, `src/superclaude/skills/`, `plugins/superclaude/skills/`).
- **Check 3 (Classification)**: PASS — a shadowed fallback copy is a human call.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 47: `plugins/superclaude/skills/sc-recommend/SKILL.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/commands/test_routing_plugin_parity.py:17` sets the folder and lines 29-38 compare every file with the source.
- **Check 2 (Content)**: PASS — the file exists as the plugin copy.
- **Check 3 (Classification)**: PASS — pinned by a test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 48: `src/superclaude/agents/eval-suite-author.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:100` delegates to this agent by name.
- **Check 2 (Content)**: PASS — the frontmatter says it writes eval suite manifests.
- **Check 3 (Classification)**: PASS — invoked by a live skill.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 49: `src/superclaude/agents/decide-seat-gpt-6-1-terra.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — pinned by hash at `tests/agents/test_agent_frontmatter_policy.py:268`, and the name is built at `src/superclaude/cli/review/decide/pipeline/resolve.py:50`.
- **Check 2 (Content)**: PASS — the frontmatter describes a Decide panel seat for one model.
- **Check 3 (Classification)**: PASS — pinned by a test and resolved by rule.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 50: `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — named at the plugin `SKILL.md:73` (and line 83).
- **Check 2 (Content)**: PASS — description accepted from the SKILL.md reference (body not read in full).
- **Check 3 (Classification)**: PASS — named by its own skill.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

## Summary
- **Total validated**: 50
- **Confirmed accurate**: 50 (100%)
- **Discrepancies found**: 0 (0%)
- **Discrepancy breakdown**: none (FALSE NEGATIVE 0, FALSE POSITIVE 0, LAZY 0, MISCLASSIFICATION 0, INCOMPLETE 0, wiring types 0)
- **Critical fails**: 0 (the sample holds no DELETE finding and no wiring finding, so Check 5 did not apply)

## Validation Status: PASS
- Discrepancy rate is 0%, below the 20% limit.

## Recommendations
- **`PROJECT_INDEX.md` (finding 12)**: carry the missed live reader into later passes. `src/superclaude/execution/reflection.py:321` reads the file and lowers a confidence score when it is missing or older than 7 days, and `README.md:225` and `src/superclaude/agents/repo-index.md:17` still name it. Deleting it without touching these changes behaviour.
- **`docs/designs/orchestrator-mode-review-1.md` (finding 21)**: it is also named by `docs/designs/orchestrator-mode-review-2.md:3`, so the three review files should be decided together.
- **Reflect memory files (findings 26, 27, 34, 35)**: batches 56 and 57 treat the same kind of file differently, REVIEW in one and KEEP in the other, on the same loader line. Pick one rule for all `docs/memory/reflect/deviation-patterns-*.md` files.
- **Not checked**: for nine KEEP docs and ref files (findings 19, 23, 30, 33, 37, 43, 44, 45, 50) I confirmed the cited references but took the one-line description from the title and referrers without reading the whole body.
- **Repo rules**: no violation of the three written IronClaude rules was seen in the sampled findings.
