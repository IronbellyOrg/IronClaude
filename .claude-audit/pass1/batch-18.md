# Batch 18 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete
- [ ] `src/superclaude/__version__.py` — stale `__version__ = "0.4.0"`; grep `__version__\.py|from \.__version__|from superclaude\.__version__|superclaude\.__version__ import` over all non-hidden paths: 0 matches. Successor: `src/superclaude/__init__.py:8` (6.5.0); `pyproject.toml:7` version is static, no dynamic loader.

## Need Decision
- [ ] `plugins/superclaude/mcp/__init__.py` — empty package marker in the plugin mirror; `plugins/` is not a Python package (`pyproject.toml:74` packages only `src/superclaude`), no importer found; twin exists at `src/superclaude/mcp/__init__.py`.
- [ ] `plugins/superclaude/mcp/configs/__init__.py` — empty marker in the plugin mirror; no importer; folder is only path-checked by `tests/cli/test_install_mcp_registry.py:54`; twin exists in `src/superclaude/mcp/configs/`.
- [ ] `plugins/superclaude/modes/__init__.py` — empty marker in the plugin mirror; no importer found; `modes` is not in the folder list `make build-plugin` copies; twin exists at `src/superclaude/modes/__init__.py`.
- [ ] `plugins/superclaude/scripts/__init__.py` — empty marker in the plugin mirror; copied by folder by `scripts/build_superclaude_plugin.py`, which the Makefile calls broken (`Makefile:607`); no importer found.
- [ ] `plugins/superclaude/skills/__init__.py` — empty marker in the plugin mirror; no importer found; twin `src/superclaude/skills/__init__.py` is named by `tests/skills/test_release_testing_e2e_install.py:71`, the plugin copy by nothing.
- [ ] `plugins/superclaude/skills/confidence-check/__init__.py` — empty marker in the plugin mirror; no importer found; the src twin is listed in `tests/unit/test_cli_install.py:176`, the plugin copy by nothing.
- [ ] `plugins/superclaude/scripts/clean_command_names.py` — one-time utility that strips `name:` from command frontmatter; mirror of `src/superclaude/scripts/clean_command_names.py`; grep `clean_command_names` finds no caller (only its own usage text, a README and install file lists).
- [ ] `repro/boundary_fork_repro.py` — one-off reproduction of a sprint crash (SIGSEGV); grep `boundary_fork_repro` in src, tests, docs, scripts, Makefile, .github: 0 matches; the unsafe line it targets is still live at `src/superclaude/cli/pipeline/process.py:213`, so it may still be wanted.
- [ ] `scripts/ab_test_workflows.py` — A/B statistics over `docs/memory/workflow_metrics.jsonl`; no Makefile, CI or src caller; only old `docs/memory/` notes and a constants list at `tests/skills/test_decide_pipeline_suite.py:705`; sole user of the `scipy` dependency (`pyproject.toml:49`).
- [ ] `scripts/analyze_workflow_metrics.py` — weekly metrics report over `docs/memory/workflow_metrics.jsonl`; `docs/reference/complexity-consumer-inventory.md:268` records that no job runs it; referenced only by old `docs/memory/` notes.
- [ ] `scripts/build_superclaude_plugin.py` — builds plugin artefacts; called at `Makefile:86`, but `Makefile:607` says the target is broken because `plugins/superclaude/manifest/` is missing (glob confirms it is absent); fix or retire.
- [ ] `scripts/reflect_consumer_inventory.py` — one-time inventory for a reflect contract gate; its default output is hard-coded to one past task package (`TASK-WF-implementStages0-20261111-202912`); only caller is `tests/review/test_reflect_consumer_inventory.py:12`.
- [ ] `scripts/merged_pr_log.py` — [wiring] `Callable ... | None = None` parameter at line 626; requires wiring path verification. Otherwise KEEP: loaded by `tests/merged_pr_log/test_merged_pr_log.py:24`, run via `scripts/merged_pr_log_orca_automation.md:22`.
- [ ] `scripts/worktree_cleanup.py` — [wiring] `Callable ... | None = None` parameters at lines 1809, 4372, 4900, 4902; requires wiring path verification. Otherwise KEEP: run by `src/superclaude/commands/worktrees.md:49`, tested at `tests/commands/test_worktrees_command.py:14`.

## Keep (verified legitimate)
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py` — read-only git helper entry point, plugin mirror (referenced by: `plugins/superclaude/skills/sc-git-protocol/SKILL.md:52`; mirror checked at `tests/skills/test_git_protocol.py:316`)
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` — evidence size and guard rules, plugin mirror (referenced by: `tests/vcs/test_evidence_policy.py:16`)
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` — git runner and commit-message rule (referenced by: `plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py:121`)
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py` — allow-list of git arguments (referenced by: `plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py:132`)
- `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py` — submodule fact rows (referenced by: `plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py:133`)
- `plugins/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py` — task-package archiver, plugin mirror (referenced by: `tests/skills/test_workflow_archive.py:1033`)
- `plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` — unattended-mode helper, plugin mirror (referenced by: `tests/skills/test_implement_unattended_report.py:29`)
- `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` — computed stop rule for the review loop (referenced by: `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md:3`)
- `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` — plan remediation helper, plugin mirror (referenced by: `tests/skills/test_workflow_remediation.py:3153`)
- `scripts/apply_org_rulesets.py` — applies GitHub rulesets to one repo (referenced by: `tests/org_rulesets/conftest.py:20`, `scripts/staging_parity.py:141`)
- `scripts/ci_selection.py` — CI test selection and shard planning (referenced by: `.github/workflows/test.yml:48`, `Makefile:21`)
- `scripts/complexity_facts.py` — facts about closed issues for the complexity framework (referenced by: `tests/complexity_facts/test_complexity_facts.py:16`)
- `scripts/complexity_manifest_check.py` — checks the private complexity test-set manifest (referenced by: `tests/complexity_facts/test_complexity_manifest_check.py:12`)
- `scripts/gen_retired_install_data.py` — generates the installer's retired-files data (referenced by: `scripts/release_prep.py:58`, `tests/cli/test_install_retired_files.py:58`)
- `scripts/reflect_cluster_pairs.py` — cluster check sheet and scorer for reflect (referenced by: `tests/review/test_reflect_cluster_pairs.py:14`)
- `scripts/reflect_shadow_exit.py` — shadow-run exit aggregator for reflect (referenced by: `tests/cli/reflect/test_shadow_exit_script.py:19`)
- `scripts/reflect_stage0a_replay.py` — replay of recorded reviewer cards (referenced by: `scripts/reflect_cluster_pairs.py:78`, `tests/review/test_reflect_stage0a_replay.py:13`)
- `scripts/reflect_verdict_replay.py` — offline verdict replay (referenced by: `scripts/reflect_shadow_exit.py:64`, `tests/cli/reflect/test_verdict_replay_script.py:13`)
- `scripts/release_prep.py` — read-only release-prep checks (referenced by: `src/superclaude/commands/release-prep.md:44`, `src/superclaude/skills/sc-release-protocol/scripts/release.sh:431`)
- `scripts/release_prep_write.py` — writer for release-prep edits and commits (referenced by: `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:58`)
- `scripts/staging_parity.py` — compares staging with development and release branches (referenced by: `tests/identity/conftest.py:238`)
- `scripts/verify_deps.py` — checks installed dependencies against the allow-list (referenced by: `Makefile:410`)
- `src/superclaude/__init__.py` — package root, holds the version (referenced by: `src/superclaude/cli/main.py:15`, `docs/developer-guide/release-procedure.md:56`)
- `src/superclaude/agents/__init__.py` — empty package marker (loading convention: wheel package `pyproject.toml:74`; folder copied by `superclaude install`)
- `src/superclaude/cli/__init__.py` — CLI package root (referenced by: entry point `pyproject.toml:66`)
- `src/superclaude/cli/asks/__init__.py` — exports the `asks` command group (referenced by: `src/superclaude/cli/main.py:604`)
- `src/superclaude/cli/asks/commands.py` — `superclaude asks` commands (referenced by: `src/superclaude/cli/asks/__init__.py:3`)
- `src/superclaude/cli/asks/decide_commands.py` — `asks decide` subcommands (referenced by: `src/superclaude/cli/asks/commands.py:21`)
- `src/superclaude/cli/asks/decision_commands.py` — decision-ledger commands (referenced by: `src/superclaude/cli/asks/commands.py:22`)
- `src/superclaude/cli/asks/decision_decide.py` — builds and routes Decide requests (referenced by: `src/superclaude/cli/asks/decide_commands.py:31`)
- `src/superclaude/cli/asks/decision_fold.py` — folds ledger events into one row per ask (referenced by: `src/superclaude/cli/asks/decision_commands.py:45`)
- `src/superclaude/cli/asks/decision_ingest.py` — records observed asks (referenced by: `src/superclaude/cli/asks/module.py:61`)
- `src/superclaude/cli/asks/decision_match.py` — matches owner words to open asks (referenced by: `src/superclaude/cli/asks/decision_commands.py:42`)
- `src/superclaude/cli/asks/decision_record.py` — ledger record format (referenced by: `src/superclaude/cli/asks/decision_fold.py:30`, `src/superclaude/cli/observe/decision_adapter.py:44`)
- `src/superclaude/cli/asks/decision_shadow.py` — side-by-side Decide trial helpers (referenced by: `src/superclaude/cli/asks/decide_commands.py:32`)

## Add to .gitignore
- (none)

## Remaining / Not Audited
- (none)
- Method note: the first 30 lines of all 50 files were read (9 are empty). Greps covered the non-hidden live tree plus `.github/`; `.dev/` was not searched. The wiring check was a single-line regex, so a `Callable | None = None` parameter split across lines would be missed. Byte-equality of plugin copies against their `src/` twins was not checked.

## Summary
- DELETE: 1 | REVIEW: 14 | KEEP: 35 | .gitignore: 0
