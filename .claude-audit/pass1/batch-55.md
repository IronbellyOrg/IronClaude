# Batch 55 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- [ ] `docs/swarm/lens-contribution-policy.md` - pointer only; successor `docs/dev/lens-contribution-policy.md`; no dynamic loading (all 5 patterns) (grep: 0 references outside .dev and docs/testing, pattern: "swarm/lens-contribution-policy")

## Need Decision
- [ ] `docs/reference/pm-agent-autonomous-reflection.md` - calls itself a historical 2025 design, not current behavior; still linked (docs/memory/README.md:225). Keep in reference?
- [ ] `docs/releases/v6.3.0.md` - published notes tell users to install a v6.3.0 tag never made (upgrading.md:10); tests glob it (test_check.py:721).
- [ ] `docs/swarm/observability-procedure.md` - operating procedure; linked only by operator-runbook.md:35 and post-release-metrics.md:173, not the swarm index.
- [ ] `docs/swarm/operator-runbook.md` - workflow runbook; only referrer is post-release-metrics.md:174, itself unlinked.
- [ ] `docs/swarm/rollback-procedure.md` - rollback steps for a past migration; only referrer is operator-runbook.md:36.
- [ ] `docs/swarm/post-release-metrics.md` - metrics review framework from a past project phase; no live referrers, only .dev records.

## Keep (verified legitimate)
- `docs/reference/decision-ledger.md` - tests/asks/test_spec_examples.py:27
- `docs/reference/diagnostic-reference.md` - docs/user-guide/agents.md:724
- `docs/reference/mcp-server-guide.md` - docs/reference/README.md:12
- `docs/reference/model-aliases.md` - tests/skills/test_model_alias_policy.py:395
- `docs/reference/review-panel-callers.md` - docs/reference/README.md:24
- `docs/reference/review-panel-live7.md` - docs/user-guide/cli-groups.md:113
- `docs/reference/troubleshooting.md` - docs/user-guide/mcp-servers.md:25
- `docs/releases/v5.0.0.md` - CHANGELOG.md:723
- `docs/releases/v6.0.0.md` - README.md:75
- `docs/releases/v6.1.0.md` - README.md:75
- `docs/releases/v6.4.0.md` - README.md:75
- `docs/releases/v6.4.1.md` - README.md:75
- `docs/releases/v6.5.0.md` - README.md:75
- `docs/swarm/README.md` - README.md:228
- `docs/swarm/command-reference.md` - docs/swarm/README.md:26
- `docs/swarm/env-readiness.md` - scripts/swarm_env_readiness.sh:4
- `docs/swarm/lens-catalog.md` - docs/swarm/README.md:27
- `docs/swarm/monitoring-patterns.md` - docs/swarm/README.md:29
- `docs/swarm/oq-resolutions.md` - src/superclaude/cli/swarm/models.py:1678
- `docs/swarm/release-notes-v1.md` - docs/swarm/README.md:31
- `docs/swarm/runbook.md` - tests/swarm/test_tmux_fallback.py:16
- `docs/swarm/transport-limits.md` - docs/swarm/README.md:30
- `docs/swarm/user-guide.md` - tests/swarm/test_e2e_user_guide.py:1
- `docs/swarm/wizard-guide.md` - docs/swarm/README.md:23
- `docs/user-guide/agents.md` - docs/getting-started/installation.md:871
- `docs/user-guide/brainstorm.md` - docs/user-guide/commands.md:54
- `docs/user-guide/ccsession.md` - docs/user-guide/session-management.md:72
- `docs/user-guide/cli-groups.md` - README.md:35
- `docs/user-guide/codegraph.md` - README.md:98
- `docs/user-guide/commands.md` - README.md:221
- `docs/user-guide/eval-pipeline.md` - docs/developer-guide/documentation-index.md:66
- `docs/user-guide/flags.md` - docs/developer-guide/pr-submit-merge-guard.md:3
- `docs/user-guide/freshness-hooks.md` - README.md:40
- `docs/user-guide/how-we-work.md` - README.md:94
- `docs/user-guide/mcp-installation.md` - README.md:64
- `docs/user-guide/mcp-servers.md` - README.md:221
- `docs/user-guide/memory-system.md` - tests/skills/test_workflow_archive.py:1160
- `docs/user-guide/modes.md` - docs/getting-started/installation.md:870
- `docs/user-guide/observer.md` - README.md:35
- `docs/user-guide/orchestrator-mode.md` - tests/docs/test_post_release_docs.py:113
- `docs/user-guide/run-ledger.md` - docs/developer-guide/sweep-engine.md:32
- `docs/user-guide/session-management.md` - README.md:101
- `plugins/superclaude/agents/backend-architect.md` - tests/agents/test_agent_frontmatter_policy.py:18 (directory scan; tests found via pyproject.toml:103)

## Add to .gitignore
- none

## Remaining / Not Audited
- none (only the first 20-30 lines of each file were read; content accuracy was not checked)

## Summary
- DELETE: 1 | REVIEW: 6 | KEEP: 43 | .gitignore: 0
