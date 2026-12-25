# Batch 48 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `tests/swarm/test_bare_review_golden_regen.py` — one-shot golden regenerator, skipped unless `SWARM_REGEN_GOLDEN=1`; it loads legacy `src/superclaude/skills/sc-bare-review/scripts/t2_normalize.py` (line 57-65), which is gone (Glob `**/t2_normalize.py`: 0 files), so it can no longer regenerate. Still named in `tests/swarm/fixtures/bare_review_v1/golden/README.md:70`.

## Keep (verified legitimate)

- `tests/skills/test_release_testing_promote.py` — tests `promote.sh` of the release-testing skill (pytest discovery; target `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh` exists; named in tests/skills/test_release_testing_protocol.py:19)
- `tests/skills/test_release_testing_protocol.py` — pins SKILL.md and refs text against the scripts (pytest discovery; target `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` exists; imports tests/skills/release_testing_fakes.py)
- `tests/skills/test_release_testing_record.py` — tests `record.sh result` (pytest discovery; target `scripts/record.sh` exists; imported by tests/skills/test_release_testing_run_test.py:25)
- `tests/skills/test_release_testing_run_test.py` — tests `run-test.sh` (pytest discovery; target `src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh` exists)
- `tests/skills/test_release_testing_step_files.py` — content pins of release step files (pytest discovery; targets `docs/testing/release/*.md` and `sc-release-testing-protocol/refs/helpers.md` exist)
- `tests/skills/test_release_testing_templates.py` — pins release-testing templates (pytest discovery; targets `templates/parent-body.md`, `test-body.md`, `record.md`, `result.md` exist; named in tests/skills/test_release_testing_protocol.py:21)
- `tests/skills/test_repo_inventory_nongit.py` — smoke test of `repo-inventory.sh` non-git fallback (pytest discovery; target `src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh` exists)
- `tests/skills/test_review_brief_placement.py` — placement pins for review prompts (pytest discovery; targets `src/superclaude/rules/prompts/document_review_loop_prompts.md` and both `commands/spec-panel.md` copies exist)
- `tests/skills/test_review_loop_extension.py` — pins Review Loop extension text (pytest discovery; targets `src/` and `plugins/superclaude/commands/spec-panel.md` exist)
- `tests/skills/test_review_old_rule_scan.py` — reverse scan that the old "blocking" sentence is in no Markdown file (pytest discovery; scans `src/superclaude` and `plugins/superclaude` by `rglob("*.md")`)
- `tests/skills/test_review_prompt_overrides.py` — pins replacement review wording and a brief lint (pytest discovery; targets `src/superclaude/output-styles/pragmatic.md` and `tests/skills/fixtures/review_brief_t07_original.txt` exist)
- `tests/skills/test_review_severity_mapping.py` — pins severity mapping and Medium tier (pytest discovery; target `pragmatic.md` exists; imports tests/skills/test_review_severity_rule.py)
- `tests/skills/test_review_severity_rule.py` — pins severity rule and review cap (pytest discovery; imported by tests/skills/test_spec_panel_review_loop.py:15 and tests/skills/test_review_severity_mapping.py:20)
- `tests/skills/test_run_use_procedure.py` — static checks of the Orca run-use procedure (pytest discovery; targets `docs/developer-guide/orca-run-use-test.md` and `orca-run-use-test-result.md` exist)
- `tests/skills/test_sc_recommend_routing_contract.py` — pins sc-recommend routing contract (pytest discovery; targets `src/superclaude/cli/recommend/prompts.py` and `skills/sc-recommend/SKILL.md` exist)
- `tests/skills/test_spec_panel_diffgate_fold.py` — pins Diffgate fold in Review Loop bullets 5 and 6 (pytest discovery; both `commands/spec-panel.md` copies exist)
- `tests/skills/test_spec_panel_review_loop.py` — pins `## Review Loop` section; its `RELEASE_GUIDES` tuple is empty since 6.1.0 (pytest discovery; both `spec-panel.md` and both `HOW-WE-WORK.md` copies exist)
- `tests/skills/test_spec_panel_stoprule.py` — static checks of `/sc:spec-panel-stoprule` (pytest discovery; targets `commands/spec-panel-stoprule.md`, `agents/finding-grader.md`, `tests/skills/fixtures/stoprule/spec-panel-armb-base.md` exist)
- `tests/skills/test_spec_panel_stoprule_unattended.py` — pins unattended mode of the stoprule command (pytest discovery; src and plugin command and skill copies exist; imports tests/skills/test_stoprule_script.py)
- `tests/skills/test_stoprule_script.py` — behaviour tests of `stoprule.py` (pytest discovery; target `sc-spec-panel-stoprule-protocol/scripts/stoprule.py` exists; imported by tests/skills/test_spec_panel_stoprule_unattended.py:18)
- `tests/skills/test_task_workspace_lifecycle.py` — task package lifecycle contract (pytest discovery; targets `sc-workflow-protocol/refs/input-parse.md` and `sc-implement-protocol/scripts/archive_workspace.py` exist)
- `tests/skills/test_task_workspace_smoke.py` — installer and lifecycle smoke test (pytest discovery; targets `src/superclaude/cli/install_skill.py` and `skills/sc-implement-protocol` exist)
- `tests/skills/test_tier2_tavily_consistency.py` — Tavily drift guards for troubleshoot and reflect (pytest discovery; targets `commands/troubleshoot.md`, `commands/reflect.md` and the three SKILL.md files exist)
- `tests/skills/test_turn_end_marker.py` — checks turn-ending instructions carry `DECISION NEEDED:` (pytest discovery; target `src/superclaude/cli/sweep/asks.py` exists; scans skills and commands)
- `tests/skills/test_worker_contract.py` — static pins of the worker contract (pytest discovery; target `src/superclaude/core/WORKER-CONTRACT.md` exists; cited at docs/designs/issue-pipeline-guard-g2-no-to.md:52)
- `tests/skills/test_worker_contract_decide.py` — pins the Dispatch-question paragraph (pytest discovery; target `src/superclaude/core/WORKER-CONTRACT.md` exists)
- `tests/skills/test_workflow_archive.py` — behaviour tests of the archive helper (pytest discovery; target `archive_workspace.py` exists; named in tests/skills/test_task_workspace_lifecycle.py:7)
- `tests/skills/test_workflow_criteria_citation.py` — plan citation rule and gate line (pytest discovery; targets `quality-gates.md`, plan template and `issue_criteria.py` exist; named in tests/skills/test_workflow_launch_context.py:9)
- `tests/skills/test_workflow_launch_context.py` — pins launch-context plan-gate wording (pytest discovery; targets `sc-workflow-protocol/refs/quality-gates.md` and `00_mdtm_template_simple_task.md` exist)
- `tests/skills/test_workflow_remediation.py` — tests the remediation routing script (pytest discovery; target `sc-workflow-protocol/scripts/remediate.py` exists)
- `tests/swarm/__init__.py` — empty package marker (loaded by convention; needed by the relative import at tests/swarm/test_battle_resume_20261120.py:16)
- `tests/swarm/conftest.py` — IMM/INV coverage maps and fixtures (loaded by convention; referenced by tests/swarm/test_imm_suite.py:4 and tests/swarm/test_inv_suite.py:4; all 12 mapped test files exist)
- `tests/swarm/fixtures/bare_review_v1/golden/_review_target.py` — frozen review target whose sha256 is the golden checksum (referenced by tests/swarm/test_bare_review_parity.py:72)
- `tests/swarm/test_amalgamation_modes.py` — amalgamation mode dispatch (pytest discovery; target `src/superclaude/cli/swarm/reduce.py` exists)
- `tests/swarm/test_attach_cmd.py` — `swarm attach` subcommand (pytest discovery; targets `cli/swarm/commands.py` and `cli/swarm/tmux.py` exist)
- `tests/swarm/test_auto_inject_guard.py` — `--auto-inject-guard` flag (pytest discovery; targets `cli/swarm/commands.py` and `cli/swarm/preflight.py` exist)
- `tests/swarm/test_bare_review_parity.py` — live CLI versus frozen golden parity gate (pytest discovery; target `cli/swarm/commands.py` and `tests/swarm/fixtures/bare_review_v1/golden/` exist)
- `tests/swarm/test_battle_resume_20261120.py` — provider recovery and resume regressions (pytest discovery; targets `cli/swarm/commands.py`, `models.py` and `tests/swarm/test_raw_retention.py` exist)
- `tests/swarm/test_bundled_lenses.py` — bundled lens files pass the validator (pytest discovery; targets `cli/swarm/lenses/__init__.py` and `_validate.py` exist)
- `tests/swarm/test_caller_metadata.py` — caller metadata fields and precedence (pytest discovery; targets `cli/swarm/preflight.py` and `models.py` exist)
- `tests/swarm/test_cli_registration.py` — `swarm` group registration; its placeholder-exit parameter list is now empty (pytest discovery; targets `cli/main.py` and `cli/swarm/__init__.py` exist)
- `tests/swarm/test_coder_tier_env_2026_10.py` — tier pool env reading (pytest discovery; targets `cli/reflect/_diversity.py`, `fallback.py`, `runner.py`, `cli/swarm/transports/openai_compat.py` exist)
- `tests/swarm/test_commands_run.py` — `swarm run` subcommand wiring (pytest discovery; target `cli/swarm/commands.py` exists)
- `tests/swarm/test_concurrency_python_only.py` — guard against shell dispatch in swarm code (pytest discovery; mapped at tests/swarm/conftest.py INV-002 entry; scans `src/superclaude/cli/swarm/`)
- `tests/swarm/test_config.py` — `SwarmConfig` dataclass (pytest discovery; target `src/superclaude/cli/swarm/config.py` exists)
- `tests/swarm/test_contract_emission.py` — `return-contract.yaml` emission (pytest discovery; targets `cli/swarm/reduce.py` and `atomic.py` exist)
- `tests/swarm/test_contract_surface.py` — vendor-string and tool-call audit of the swarm contract surface (pytest discovery; scans `src/superclaude/cli/swarm/` modules, which exist)
- `tests/swarm/test_crash_recovery_e2e.py` — kill-then-resume end-to-end (pytest discovery; target `cli/swarm/commands.py` exists)
- `tests/swarm/test_custom_prompt_dir.py` — `read_custom_prompt_dir` tests (pytest discovery; target `cli/swarm/preflight.py` exists; named in tests/swarm/test_auto_inject_guard.py:23)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: I read the first 40 lines of all 50 files (`tests/swarm/__init__.py` is empty). For each test I confirmed the target file exists by Glob; I did not confirm that every imported symbol still exists, and I ran no test. Wiring grep (`Optional[Callable`, `Callable | None`, `*_REGISTRY/_DISPATCH/_HANDLERS/_ROUTER/_BUILDERS`) over `tests/skills` and `tests/swarm`: 0 hits in this batch.

## Summary

- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
