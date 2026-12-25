# Batch 52 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

- `tests/troubleshoot/backtest/test_catch_rate_schema.py` — schema tests for the catch-rate report (pytest discovery, pyproject.toml:103-104; imports existing tests/troubleshoot/backtest/catch_rate.py, catch_rate_report.py, schemas/__init__.py)
- `tests/troubleshoot/backtest/test_git_replay_integration.py` — real-git replay tests, skipped on shallow clones (pytest discovery, pyproject.toml:103-104; imports existing tests/troubleshoot/backtest/git_replay.py)
- `tests/troubleshoot/backtest/test_git_replay_unit.py` — mocked git-replay helper tests (pytest discovery, pyproject.toml:103-104; imports existing tests/troubleshoot/backtest/git_replay.py)
- `tests/troubleshoot/backtest/test_path_resolution.py` — pins the repo-root depth of the guard helper (pytest discovery, pyproject.toml:103-104; imports existing tests/troubleshoot/backtest/_impl_guard.py)
- `tests/troubleshoot/backtest/test_replay_executor.py` — replay executor unit tests (pytest discovery, pyproject.toml:103-104; imports existing tests/troubleshoot/backtest/replay_executor.py and git_replay.py)
- `tests/troubleshoot/backtest/test_waiver_regreen.py` — waiver latch check on refs/hardening-output-contract.md, which exists (pytest discovery, pyproject.toml:103-104; imports existing backtest/_impl_guard.py)
- `tests/troubleshoot/fixtures/procedures/producers/nonio.py` — test fixture source file, not a test (referenced by: tests/troubleshoot/test_producers_enumeration.py:25, read from the folder set at line 18)
- `tests/troubleshoot/test_behaviour_definition_row.py` — behaviour-row test (pytest discovery, pyproject.toml:103-104; imports existing tests/troubleshoot/_assertions.py and _procedures.py; fixtures/procedures/behaviour/*.md exist)
- `tests/troubleshoot/test_calibrator_assertions.py` — calibrator flag tests over fixtures/assertions/C* by folder glob (pytest discovery, pyproject.toml:103-104; imports existing tests/troubleshoot/_assertions.py)
- `tests/troubleshoot/test_calibrator_eval_cases.py` — pins text of calibrator-eval-cases.md (referenced by: src/superclaude/skills/sc-troubleshoot-protocol/refs/calibrator-eval-cases.md:81; pytest discovery)
- `tests/troubleshoot/test_codegraph_grounding.py` — drift guard on the troubleshoot skill and command text (pytest discovery, pyproject.toml:103-104; targets SKILL.md, commands/troubleshoot.md, triage-checklist.md, diagnosability-audit.md all exist)
- `tests/troubleshoot/test_cosmetic_counter.py` — cosmetic counter test (pytest discovery, pyproject.toml:103-104; imports existing _procedures.py; fixtures/counters/cosmetic-log.txt exists)
- `tests/troubleshoot/test_counter_key.py` — round counter key test (pytest discovery, pyproject.toml:103-104; imports existing tests/troubleshoot/_procedures.py)
- `tests/troubleshoot/test_diagnostic_worker_contract.py` — analyst agent profile and install contract (pytest discovery, pyproject.toml:103-104; imports existing cli/install_agents.py, install_skills.py; agents/troubleshoot-analyst.md exists)
- `tests/troubleshoot/test_discriminator_form.py` — discriminator form parsing test (pytest discovery, pyproject.toml:103-104; imports existing _assertions.py, _procedures.py; fixtures/procedures/discriminator/io.md, nonio.md exist)
- `tests/troubleshoot/test_discriminator_rows.py` — discriminator row checks (pytest discovery, pyproject.toml:103-104; imports existing _procedures.py; fixtures/procedures/rows/*.md exist)
- `tests/troubleshoot/test_hardening_h0.py` — content checks on refs/pipeline-hardening-closure.md, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/troubleshoot/test_hardening_h1.py` — content checks on refs/runtime-entrypoint-verification.md, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/troubleshoot/test_hardening_h2.py` — content checks on refs/contract-enumeration.md, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/troubleshoot/test_hardening_h3.py` — content checks on refs/unmask-and-sweep.md, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/troubleshoot/test_hardening_h4.py` — content checks on refs/effective-input-proof.md, which exists (pytest discovery, pyproject.toml:103-104)
- `tests/troubleshoot/test_hardening_output_contract.py` — content checks on SKILL.md, hardening-output-contract.md, report-template.md, all exist (pytest discovery, pyproject.toml:103-104)
- `tests/troubleshoot/test_hardening_verdict.py` — verdict and waiver-latch content checks on hardening-output-contract.md (referenced by: tests/troubleshoot/backtest/test_waiver_regreen.py:31; pytest discovery)
- `tests/troubleshoot/test_hardstop_verdicts.py` — hard-stop verdict tests (pytest discovery, pyproject.toml:103-104; imports existing _assertions.py, _procedures.py; fixtures/procedures/tasklist/*.md exist)
- `tests/troubleshoot/test_hc_rename_guard.py` — guard against old H0-H5 names in the troubleshoot skill files (pytest discovery, pyproject.toml:103-104; imports existing _procedures.py; globs existing refs/*.md)
- `tests/troubleshoot/test_headline_threshold.py` — headline threshold test (pytest discovery, pyproject.toml:103-104; imports existing tests/troubleshoot/_assertions.py)
- `tests/troubleshoot/test_inline_fallback_parity.py` — parity of the assertion engine with fixtures and prose (referenced by: tests/troubleshoot/test_regression_sysbox.py:15, which imports from it)
- `tests/troubleshoot/test_locus_card.py` — locus card tests (pytest discovery, pyproject.toml:103-104; imports existing _procedures.py; fixtures/procedures/locus/*.md exist)
- `tests/troubleshoot/test_menu_equality.py` — menu equality test (pytest discovery, pyproject.toml:103-104; imports existing tests/troubleshoot/_procedures.py)
- `tests/troubleshoot/test_primitive_differential.py` — primitive differential test (pytest discovery, pyproject.toml:103-104; imports existing _procedures.py; fixtures/procedures/differential/table.md exists)
- `tests/troubleshoot/test_primitivegrep_targeting.py` — primitive grep targeting test (pytest discovery, pyproject.toml:103-104; imports existing _procedures.py; fixtures/procedures/primitivegrep/sink.sh, decoy.sh exist)
- `tests/troubleshoot/test_producers_enumeration.py` — producers enumeration test (pytest discovery, pyproject.toml:103-104; imports existing _procedures.py; fixtures/procedures/producers/io.sh, nonio.py exist)
- `tests/troubleshoot/test_regression_sysbox.py` — regression test over fixtures/regression/sysbox-20260918 (MANIFEST exists) (pytest discovery, pyproject.toml:103-104; imports existing _assertions.py, _procedures.py)
- `tests/troubleshoot/test_threshold_bracket.py` — threshold bracket test (pytest discovery, pyproject.toml:103-104; imports existing tests/troubleshoot/_procedures.py)
- `tests/troubleshoot/test_timestamp_tolerance.py` — timestamp tolerance test (pytest discovery, pyproject.toml:103-104; imports existing tests/troubleshoot/_procedures.py)
- `tests/troubleshoot/test_validator_assertions.py` — validator flag tests over fixtures/assertions/A* by folder glob (pytest discovery, pyproject.toml:103-104; imports existing tests/troubleshoot/_assertions.py)
- `tests/troubleshoot/test_verdict_source.py` — verdict source test (pytest discovery, pyproject.toml:103-104; imports existing _procedures.py; fixtures/procedures/verdict-source/*.log exist)
- `tests/unit/__init__.py` — package marker with a docstring only (loaded by convention: `__init__.py` of a test package under testpaths, pyproject.toml:103)
- `tests/unit/test_ccsession_tag.py` — ccsession skill and model shim tests (pytest discovery, pyproject.toml:103-104; target src/superclaude/skills/ccsession-tag/ exists, set at line 32)
- `tests/unit/test_ccsession_tiers.py` — ccsession tier mode tests (pytest discovery, pyproject.toml:103-104; target src/superclaude/skills/ccsession-tag/ exists, set at line 34)
- `tests/unit/test_cli_doctor.py` — install health check tests (pytest discovery, pyproject.toml:103-104; imports existing src/superclaude/cli/doctor.py, install_commands.py, install_skills.py)
- `tests/unit/test_cli_install.py` — install command and packaged resource tests (pytest discovery, pyproject.toml:103-104; imports existing cli/install_agents.py, install_core.py, install_hooks.py and others)
- `tests/unit/test_confidence.py` — ConfidenceChecker tests (pytest discovery, pyproject.toml:103-104; imports existing src/superclaude/pm_agent/confidence.py; fixture at tests/conftest.py:214)
- `tests/unit/test_crash_recovery_bootstrap.py` — crash-recovery scanner tests (pytest discovery, pyproject.toml:103-104; target src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh exists)
- `tests/unit/test_install_ccsession.py` — ccsession wiring tests (pytest discovery, pyproject.toml:103-104; imports existing src/superclaude/cli/install_ccsession.py)
- `tests/unit/test_reflexion.py` — ReflexionPattern tests (referenced by: tests/unit/test_reflexion_pollution_guard.py:21; imports existing src/superclaude/pm_agent/reflexion.py)
- `tests/unit/test_reflexion_pollution_guard.py` — guard that tests leave docs/mistakes untouched (pytest discovery, pyproject.toml:103-104; relies on the fixture at tests/conftest.py:122)
- `tests/unit/test_self_check.py` — SelfCheckProtocol tests (pytest discovery, pyproject.toml:103-104; imports existing src/superclaude/pm_agent/self_check.py; fixture at tests/conftest.py:254)
- `tests/unit/test_session_keep.py` — saved-session classify and prune tests (pytest discovery, pyproject.toml:103-104; loads existing src/superclaude/skills/ccsession-tag/session_keep.py by path at line 29)
- `tests/unit/test_shadow_results_rules.py` — checks the always-staged rule for `.dev/decide/shadow/` (pytest discovery, pyproject.toml:103-104; reads existing src/superclaude/core/CLAUDE.md at line 21)

## Add to .gitignore

(none)

## Remaining / Not Audited

(none)

Method note: every file had its first 30 to 35 lines read. Wiring check: pattern `Callable|_REGISTRY|_DISPATCH|_HANDLERS|_ROUTER|_BUILDERS` in `tests/troubleshoot` and `tests/unit` gave 0 hits in the 50 batch files (the only hits are in `tests/troubleshoot/backtest/replay_executor.py`, which is not in this batch), and no batch file sits in a `steps/`, `handlers/`, `validators/` or `checks/` folder. No test was run, and `.github/workflows` showed 0 hits for `tests/unit|tests/troubleshoot`, so Keep rests on pytest discovery plus existing targets. The `fixtures/assertions/` folder and the body of each file past line 35 were not checked.

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
