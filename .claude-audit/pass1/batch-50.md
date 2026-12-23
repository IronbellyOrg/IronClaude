# Batch 50 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/troubleshoot/test_codegraph_grounding.py` — pyproject.toml:103 (pytest discovers it); tests/ci_support/timings.json:3844
- `tests/troubleshoot/test_cosmetic_counter.py` — pyproject.toml:103; tests/ci_support/timings.json:3848
- `tests/troubleshoot/test_counter_key.py` — pyproject.toml:103; tests/ci_support/timings.json:3852
- `tests/troubleshoot/test_diagnostic_worker_contract.py` — pyproject.toml:103; docs/developer-guide/agent-dispositions.md:72
- `tests/troubleshoot/test_discriminator_form.py` — pyproject.toml:103; tests/ci_support/timings.json:3860
- `tests/troubleshoot/test_discriminator_rows.py` — pyproject.toml:103; tests/ci_support/timings.json:3864
- `tests/troubleshoot/test_hardening_h0.py` — pyproject.toml:103; tests/ci_support/timings.json:3868
- `tests/troubleshoot/test_hardening_h1.py` — pyproject.toml:103; tests/ci_support/timings.json:3872
- `tests/troubleshoot/test_hardening_h2.py` — pyproject.toml:103; tests/ci_support/timings.json:3876
- `tests/troubleshoot/test_hardening_h3.py` — pyproject.toml:103; tests/ci_support/timings.json:3880
- `tests/troubleshoot/test_hardening_h4.py` — pyproject.toml:103; tests/ci_support/timings.json:3884
- `tests/troubleshoot/test_hardening_output_contract.py` — pyproject.toml:103; tests/ci_support/timings.json:3888
- `tests/troubleshoot/test_hardening_verdict.py` — pyproject.toml:103; tests/troubleshoot/backtest/test_waiver_regreen.py:31
- `tests/troubleshoot/test_hardstop_verdicts.py` — pyproject.toml:103; tests/ci_support/timings.json:3896
- `tests/troubleshoot/test_hc_rename_guard.py` — pyproject.toml:103; tests/ci_support/timings.json:3900
- `tests/troubleshoot/test_headline_threshold.py` — pyproject.toml:103; tests/ci_support/timings.json:3904
- `tests/troubleshoot/test_inline_fallback_parity.py` — pyproject.toml:103; src/superclaude/skills/sc-troubleshoot-protocol/refs/agent-assertions.md:5
- `tests/troubleshoot/test_locus_card.py` — pyproject.toml:103; tests/ci_support/timings.json:3912
- `tests/troubleshoot/test_menu_equality.py` — pyproject.toml:103; tests/ci_support/timings.json:3916
- `tests/troubleshoot/test_primitive_differential.py` — pyproject.toml:103; tests/ci_support/timings.json:3920
- `tests/troubleshoot/test_primitivegrep_targeting.py` — pyproject.toml:103; tests/ci_support/timings.json:3924
- `tests/troubleshoot/test_producers_enumeration.py` — pyproject.toml:103; tests/ci_support/timings.json:3928
- `tests/troubleshoot/test_regression_sysbox.py` — pyproject.toml:103; tests/ci_support/timings.json:3932
- `tests/troubleshoot/test_threshold_bracket.py` — pyproject.toml:103; tests/ci_support/timings.json:3936
- `tests/troubleshoot/test_timestamp_tolerance.py` — pyproject.toml:103; tests/ci_support/timings.json:3940
- `tests/troubleshoot/test_validator_assertions.py` — pyproject.toml:103; tests/ci_support/timings.json:3944
- `tests/troubleshoot/test_verdict_source.py` — pyproject.toml:103; tests/ci_support/timings.json:3948
- `tests/unit/__init__.py` — package marker for the unit test folder, collected under pyproject.toml:103
- `tests/unit/test_ccsession_tag.py` — pyproject.toml:103; tests/ci_support/test_trial_manifests.py:39
- `tests/unit/test_ccsession_tiers.py` — pyproject.toml:103; CHANGELOG.md:666
- `tests/unit/test_cli_doctor.py` — pyproject.toml:103; docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1278
- `tests/unit/test_cli_install.py` — pyproject.toml:103; src/superclaude/cli/install_skills.py:20
- `tests/unit/test_confidence.py` — pyproject.toml:103; docs/testing/release/G14-specialist-agents.md:5
- `tests/unit/test_crash_recovery_bootstrap.py` — pyproject.toml:103; docs/testing/release/G08-coordination.md:7
- `tests/unit/test_install_ccsession.py` — pyproject.toml:103; docs/testing/release/G17-session-ccsession.md:5
- `tests/unit/test_reflexion.py` — pyproject.toml:103; tests/conftest.py:30
- `tests/unit/test_reflexion_pollution_guard.py` — pyproject.toml:103; tests/conftest.py:26
- `tests/unit/test_self_check.py` — pyproject.toml:103; docs/testing/release/G14-specialist-agents.md:5
- `tests/unit/test_session_keep.py` — pyproject.toml:103; docs/testing/release/G17-session-ccsession.md:5
- `tests/unit/test_token_budget.py` — pyproject.toml:103; tests/ci_support/timings.json:3996
- `tests/vcs/__init__.py` — empty, but makes relative imports work, e.g. tests/vcs/test_argv_shape.py:16
- `tests/vcs/conftest.py` — tests/vcs/test_argv_shape.py:16
- `tests/vcs/test_argv_shape.py` — pyproject.toml:103; tests/vcs/test_stage_plan.py:1163
- `tests/vcs/test_check_message.py` — pyproject.toml:103; tests/ci_support/timings.json:4004
- `tests/vcs/test_contract.py` — pyproject.toml:103; tests/ci_support/timings.json:4008
- `tests/vcs/test_crash_points.py` — pyproject.toml:103; tests/vcs/test_contract.py:24
- `tests/vcs/test_eligibility.py` — pyproject.toml:103; src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:232
- `tests/vcs/test_evidence_kinds.py` — pyproject.toml:103 (no other reference; pytest discovers it); tests vcs_evidence.py
- `tests/vcs/test_evidence_policy.py` — pyproject.toml:103 (no other reference; pytest discovers it); tests vcs_evidence.py
- `tests/vcs/test_fixtures.py` — pyproject.toml:103; tests/ci_support/timings.json:4020

## Add to .gitignore
- none

## Remaining / Not Audited
- none. Read depth: many files were checked from their opening description line and reference lines, not a full 20-30 line read.

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
