# Batch 01 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- [ ] `scripts/githubhttps.sh` - one-off debug: rewrites global git config, probes unrelated repo; 5 dynamic checks clear (grep "githubhttps": 0 outside .dev/.claude-audit; .dev history only)

## Need Decision
- [ ] `return-contract.yaml` - looks like a stray run output committed at root; name is generic, so references can't prove this copy unused
- [ ] `scripts/cleanup.sh` - no live referrers; manual cleaner overlapping `make clean` (Makefile:73) but deletes more, including *.bak files
- [ ] `src/superclaude/cli/audit/wiring_whitelist.yaml` - empty lists; packaged (tests/unit/test_cli_install.py:73), but no production code sets whitelist_path to load it

## Keep (verified legitimate)
- `Makefile` - .github/workflows/test.yml:91
- `docs/designs/issue-881-run-evidence-handover/archive-workspace.sh` - tests/commands/test_worktrees_command.py:339
- `docs/testing/master-51f0c9a1/c-e2e-run.sh` - docs/testing/master-51f0c9a1/README.md:20
- `docs/testing/release/e2e-install.sh` - src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh:18
- `docs/testing/v5.0.0/c-e2e-run.sh` - docs/testing/v5.0.0/README.md:66
- `docs/testing/v6.0.0/c-e2e-run.sh` - docs/designs/sc-release-testing.md:202
- `docs/testing/v6.4.0/c-e2e-run.sh` - docs/testing/v6.4.0/README.md:22
- `docs/testing/v6.4.1/c-e2e-run.sh` - docs/testing/v6.4.1/post-release-manifest.json:2705
- `plugins/superclaude/hooks/scripts/auggie-flag-clear.sh` - plugins/superclaude/hooks/hooks.json:123
- `plugins/superclaude/hooks/scripts/block-bare-python.sh` - plugins/superclaude/hooks/hooks.json:70
- `plugins/superclaude/hooks/scripts/codegraph-session-start.sh` - plugins/superclaude/hooks/hooks.json:28
- `plugins/superclaude/hooks/scripts/freshness-file-changed.sh` - docs/testing/release/plugin-drift.md:48 (unregistered, stale mirror)
- `plugins/superclaude/hooks/scripts/freshness-post-read.sh` - plugins/superclaude/hooks/hooks.json:112 (stale mirror)
- `plugins/superclaude/hooks/scripts/freshness-pre-edit.sh` - plugins/superclaude/hooks/hooks.json:60 (stale mirror)
- `plugins/superclaude/hooks/scripts/freshness-session-start.sh` - plugins/superclaude/hooks/hooks.json:18 (stale mirror)
- `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh` - plugins/superclaude/hooks/hooks.json:134 (stale mirror)
- `plugins/superclaude/hooks/scripts/freshness-subagent-stop.sh` - plugins/superclaude/hooks/hooks.json:146
- `plugins/superclaude/hooks/scripts/freshness-user-prompt.sh` - plugins/superclaude/hooks/hooks.json:39 (stale mirror)
- `plugins/superclaude/hooks/scripts/launch-job-identity.sh` - plugins/superclaude/hooks/hooks.json:100
- `plugins/superclaude/hooks/scripts/launch-level-guard.sh` - plugins/superclaude/hooks/hooks.json:48
- `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` - tests/cli/test_install_hooks.py:1219
- `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` - plugins/superclaude/hooks/hooks.json:80
- `plugins/superclaude/hooks/scripts/run-ledger-record.sh` - tests/cli/test_install_hooks.py:927
- `plugins/superclaude/scripts/session-init.sh` - plugins/superclaude/hooks/hooks.json:8
- `plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` - plugins/superclaude/skills/sc-closeout-protocol/SKILL.md:41
- `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` - plugins/superclaude/skills/sc-closeout-protocol/SKILL.md:42
- `scripts/precommit_block_claude_mirrors.sh` - .pre-commit-config.yaml:144
- `scripts/precommit_dev_evidence_guard.sh` - .pre-commit-config.yaml:154
- `scripts/precommit_verify_bare_review_sync.sh` - .pre-commit-config.yaml:169
- `scripts/ruff.sh` - .github/workflows/test.yml:237
- `scripts/run_swarm_real_e2e.sh` - tests/swarm/test_e2e_real_proxy.py:18
- `scripts/swarm_env_readiness.sh` - docs/swarm/env-readiness.md:10
- `src/superclaude/cli/eval/suites/adversarial_merge_consistency.yaml` - tests/unit/test_cli_install.py:75; globbed at src/superclaude/cli/eval/commands.py:684
- `src/superclaude/cli/eval/suites/agent_grounding_drift.yaml` - tests/unit/test_cli_install.py:76
- `src/superclaude/cli/eval/suites/audit_wiring_guard.yaml` - tests/unit/test_cli_install.py:76
- `src/superclaude/cli/eval/suites/cli_eval_skill_contract.yaml` - tests/unit/test_cli_install.py:77
- `src/superclaude/cli/eval/suites/eval_cli_doc_parity.yaml` - tests/unit/test_cli_install.py:77
- `src/superclaude/cli/eval/suites/eval_smoke.yaml` - tests/unit/test_cli_install.py:78
- `src/superclaude/cli/eval/suites/freshness_blocks_unread_edit.yaml` - tests/unit/test_cli_install.py:78
- `src/superclaude/cli/eval/suites/frontier_vs_cheap_combo.yaml` - tests/unit/test_cli_install.py:79
- `src/superclaude/cli/eval/suites/hook_latency_drift.yaml` - tests/unit/test_cli_install.py:79
- `src/superclaude/cli/eval/suites/installer_sync_drift.yaml` - tests/unit/test_cli_install.py:80
- `src/superclaude/cli/eval/suites/model_capability_matrix.yaml` - tests/unit/test_cli_install.py:80
- `src/superclaude/cli/eval/suites/post_release_command_contract.yaml` - tests/unit/test_cli_install.py:81
- `src/superclaude/cli/eval/suites/real.yaml` - src/superclaude/cli/eval/commands.py:1369
- `src/superclaude/cli/eval/suites/suite_schema_guard.yaml` - tests/unit/test_cli_install.py:82

## Add to .gitignore
- `/return-contract.yaml` - run output at root; only if the decision above confirms it is stray

## Remaining / Not Audited
- none

## Summary
- DELETE: 1 | REVIEW: 3 | KEEP: 46 | .gitignore: 1
