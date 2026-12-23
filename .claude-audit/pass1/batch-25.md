# Batch 25 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `src/superclaude/scripts/clean_command_names.py` — plugin cleanup script; shipped and pinned (tests/unit/test_cli_install.py:165), but no run path found; identical plugin copy.

## Keep (verified legitimate)
- `src/superclaude/contracts/progress.py` — src/superclaude/cli/sweep/probes.py:35
- `src/superclaude/core/__init__.py` — empty package marker; tests/unit/test_cli_install.py:108
- `src/superclaude/examples/__init__.py` — empty package marker; tests/unit/test_cli_install.py:113
- `src/superclaude/execution/__init__.py` — runs on submodule import; src/superclaude/cli/swarm/dispatch.py:116
- `src/superclaude/execution/parallel.py` — src/superclaude/cli/swarm/dispatch.py:116
- `src/superclaude/execution/reflection.py` — src/superclaude/execution/__init__.py:23; no outside caller of its functions found
- `src/superclaude/execution/self_correction.py` — src/superclaude/execution/__init__.py:24; no outside caller of its functions found
- `src/superclaude/hooks/__init__.py` — empty package marker; tests/unit/test_cli_install.py:118
- `src/superclaude/mcp/__init__.py` — empty package marker; tests/unit/test_cli_install.py:131
- `src/superclaude/mcp/configs/__init__.py` — empty package marker; tests/unit/test_cli_install.py:131
- `src/superclaude/modes/__init__.py` — empty package marker; tests/unit/test_cli_install.py:140
- `src/superclaude/pm_agent/__init__.py` — runs on submodule import; src/superclaude/__init__.py:12
- `src/superclaude/pm_agent/confidence.py` — src/superclaude/__init__.py:12
- `src/superclaude/pm_agent/reflexion.py` — src/superclaude/__init__.py:13
- `src/superclaude/pm_agent/self_check.py` — src/superclaude/__init__.py:14
- `src/superclaude/pm_agent/token_budget.py` — src/superclaude/pytest_plugin.py:17
- `src/superclaude/pr_submit/__init__.py` — tests/pr_submit/test_loop_guard.py:14
- `src/superclaude/pr_submit/ci.py` — tests/pr_submit/test_ci_classify.py:7
- `src/superclaude/pr_submit/classifier.py` — src/superclaude/pr_submit/ci.py:14
- `src/superclaude/pr_submit/conflicts.py` — src/superclaude/pr_submit/merge_guard.py:30
- `src/superclaude/pr_submit/contract_setup/__init__.py` — src/superclaude/cli/reflect/commands.py:105
- `src/superclaude/pr_submit/contract_setup/candidate.py` — src/superclaude/pr_submit/contract_setup/lockgate.py:11
- `src/superclaude/pr_submit/contract_setup/diagnosis.py` — src/superclaude/pr_submit/contract_setup/__init__.py:69
- `src/superclaude/pr_submit/contract_setup/evidence.py` — src/superclaude/pr_submit/contract_setup/candidate.py:11
- `src/superclaude/pr_submit/contract_setup/lockgate.py` — src/superclaude/pr_submit/contract_setup/writer.py:16
- `src/superclaude/pr_submit/contract_setup/questions.py` — src/superclaude/pr_submit/contract_setup/candidate.py:12
- `src/superclaude/pr_submit/contract_setup/states.py` — src/superclaude/pr_submit/contract_setup/diagnosis.py:21
- `src/superclaude/pr_submit/contract_setup/validation.py` — src/superclaude/pr_submit/contract_setup/writer.py:17
- `src/superclaude/pr_submit/contract_setup/writer.py` — src/superclaude/pr_submit/contract_setup/__init__.py:80
- `src/superclaude/pr_submit/detection.py` — src/superclaude/pr_submit/contract_setup/candidate.py:9
- `src/superclaude/pr_submit/fsm.py` — src/superclaude/pr_submit/conflicts.py:34
- `src/superclaude/pr_submit/loop_guard.py` — src/superclaude/pr_submit/fsm.py:28
- `src/superclaude/pr_submit/merge_guard.py` — src/superclaude/pr_submit/run_log.py:24
- `src/superclaude/pr_submit/models.py` — src/superclaude/pr_submit/ci.py:15
- `src/superclaude/pr_submit/recovery.py` — tests/pr_submit/test_crash_recovery.py:29
- `src/superclaude/pr_submit/reviewers.py` — src/superclaude/pr_submit/__init__.py:113
- `src/superclaude/pr_submit/run_log.py` — src/superclaude/pr_submit/recovery.py:37
- `src/superclaude/pr_submit/severity_router.py` — src/superclaude/pr_submit/fsm.py:30
- `src/superclaude/pytest_plugin.py` — pyproject.toml:71
- `src/superclaude/scripts/__init__.py` — src/superclaude/cli/ic.py:13
- `src/superclaude/skills/__init__.py` — tests/skills/test_release_testing_e2e_install.py:71
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` — src/superclaude/skills/ccsession-tag/ccsession:177
- `src/superclaude/skills/ccsession-tag/models.py` — src/superclaude/skills/ccsession-tag/ccsession:192
- `src/superclaude/skills/ccsession-tag/retention.py` — src/superclaude/skills/ccsession-tag/ccsession:2188
- `src/superclaude/skills/ccsession-tag/scan_sessions.py` — src/superclaude/skills/ccsession-tag/ccsession:1981
- `src/superclaude/skills/ccsession-tag/session_keep.py` — src/superclaude/skills/ccsession-tag/ccsession:995
- `src/superclaude/skills/ccsession-tag/unseed-env.py` — src/superclaude/cli/install_ccsession.py:92
- `src/superclaude/skills/confidence-check/__init__.py` — empty package marker; tests/unit/test_cli_install.py:176
- `src/superclaude/skills/sc-adversarial-protocol/__init__.py` — empty package marker; tests/unit/test_cli_install.py:178

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
