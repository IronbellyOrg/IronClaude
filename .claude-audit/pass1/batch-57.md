# Batch 57 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `docs/memory/token_efficiency_validation.md` — 2025-10-17 PM Agent validation report; its own line 6 says it is historical, never machine-verified, and cites line numbers of an older `pm.md`. Only inbound link: docs/memory/README.md:86. Describes things that no longer exist.
- [ ] `docs/reference/complexity-consumer-inventory.md` — research-only proposal for issue 1546 ("not built"). Grep `complexity-consumer-inventory` over the live tree, excluding `.dev/` and `docs/reference/`: 0 hits. Not in the docs/reference/README.md index; only self-references.
- [ ] `docs/reference/pm-agent-autonomous-reflection.md` — 2025-10-17 design document; its own line 5 says it is historical, with unmeasured figures and stale `pm.md` line references. Still linked from docs/reference/README.md:18 and docs/user-guide/memory-system.md:201.
- [ ] `docs/releases/v6.3.0.md` — release notes for a version never tagged (docs/getting-started/upgrading.md:32, docs/releases/v6.4.0.md:58). Grep `releases/v6\.3\.0` outside `.dev/`, `docs/swarm/`, `docs/testing/`: 0 hits. v6.4.0.md carries the same work; marked "Published".
- [ ] `docs/swarm/post-release-metrics.md` — one-time swarm Phase 9 handoff deliverable (OPS-006). Grep `post-release-metrics` over the live tree outside `docs/swarm/` and `docs/testing/`: 0 hits; no swarm doc links to it either. Unclear if anyone runs this review.

## Keep (verified legitimate)

- `docs/memory/reflect/deviation-patterns-issue-900.md` — reflect memory for slug issue-900 (loaded by slug: src/superclaude/skills/sc-reflect-protocol/SKILL.md:601)
- `docs/memory/reflect/deviation-patterns-issue-917.md` — reflect memory for slug issue-917 (loaded by slug: src/superclaude/skills/sc-reflect-protocol/SKILL.md:601)
- `docs/memory/reflect/deviation-patterns-issue-922.md` — reflect memory for slug issue-922 (loaded by slug: src/superclaude/skills/sc-reflect-protocol/SKILL.md:601)
- `docs/memory/reflect/deviation-patterns-issue-925.md` — reflect memory for slug issue-925 (loaded by slug: src/superclaude/skills/sc-reflect-protocol/SKILL.md:601)
- `docs/memory/reflect/deviation-patterns-issue-926.md` — reflect memory for slug issue-926 (loaded by slug: src/superclaude/skills/sc-reflect-protocol/SKILL.md:601)
- `docs/memory/reflect/deviation-patterns-issue-954.md` — reflect memory for slug issue-954 (loaded by slug: src/superclaude/skills/sc-reflect-protocol/SKILL.md:601)
- `docs/memory/reflect/deviation-patterns-orca-default-worktree-paths.md` — reflect memory, 2026-11-02 entries, inside the 90-day retention (loaded by slug: src/superclaude/skills/sc-reflect-protocol/SKILL.md:601)
- `docs/memory/reflect/deviation-patterns-post-release-v5.0.0.md` — reflect memory for the v5.0.0 post-release plan (referenced by: docs/testing/v5.0.0/post-release-report.md:152; SKILL.md:601 convention)
- `docs/memory/reflect/deviation-patterns-sc-issue-claim-pipeline-flag.md` — reflect memory for the `/sc:issue --pipeline` plan (loaded by slug: src/superclaude/skills/sc-reflect-protocol/SKILL.md:601)
- `docs/reference/README.md` — index of the reference folder (referenced by: README.md:227; tests/complexity_facts/test_complexity_facts.py:41)
- `docs/reference/claude-code-history-management.md` — 2025-10-09 research on Claude Code history files and rotation (referenced by: docs/reference/README.md:19)
- `docs/reference/common-issues.md` — quick fixes for frequent problems, version 6.5.0 (referenced by: docs/user-guide/modes.md:452)
- `docs/reference/complexity-evaluator-evaluation.md` — where the complexity evaluator should live, issue 923 (referenced by: docs/reference/complexity-framework.md:5)
- `docs/reference/complexity-framework.md` — complexity scoring framework (referenced by: scripts/complexity_facts.py:6; tests/cli/test_issue_body_templates.py:252)
- `docs/reference/complexity-rating-disagreement-diagnosis.md` — report on why complexity ratings disagree, issue 1630 (referenced by: tests/complexity_facts/test_disagreement_report.py:7)
- `docs/reference/complexity-rescore-evidence.md` — evidence of the blind re-scores (referenced by: tests/complexity_facts/test_rescore_scripts.py:5)
- `docs/reference/decision-ledger.md` — record format of the decision ledger, examples parsed by a test (referenced by: tests/asks/test_spec_examples.py:1)
- `docs/reference/diagnostic-reference.md` — manual diagnostics for installed files (referenced by: docs/user-guide/agents.md:724)
- `docs/reference/mcp-server-guide.md` — MCP server troubleshooting (referenced by: docs/reference/README.md:12; PROJECT_INDEX.json:121)
- `docs/reference/model-aliases.md` — model alias to tier mapping and policy allow-list (referenced by: tests/skills/test_model_alias_policy.py:8)
- `docs/reference/review-panel-callers.md` — caller map of the shared review helpers (referenced by: docs/reference/README.md:27)
- `docs/reference/review-panel-live7.md` — shape of the 7-reviewer panel (referenced by: tests/review/test_grader_evaluation.py:692; docs/user-guide/cli-groups.md:27)
- `docs/reference/troubleshooting.md` — step-by-step troubleshooting guide, version 6.5.0 (referenced by: docs/user-guide/agents.md:648)
- `docs/reference/working-time-record.md` — guide to `superclaude estimate record-time` (referenced by: src/superclaude/cli/estimate/record_time.py:8)
- `docs/releases/v5.0.0.md` — 5.0.0 release notes (referenced by: CHANGELOG.md:727)
- `docs/releases/v6.0.0.md` — 6.0.0 release notes (referenced by: docs/getting-started/upgrading.md:28)
- `docs/releases/v6.1.0.md` — 6.1.0 release notes (referenced by: docs/getting-started/upgrading.md:29)
- `docs/releases/v6.4.0.md` — 6.4.0 release notes (referenced by: docs/getting-started/upgrading.md:30)
- `docs/releases/v6.4.1.md` — 6.4.1 release notes (referenced by: CHANGELOG.md:199)
- `docs/releases/v6.5.0.md` — 6.5.0 release notes, current version (referenced by: CHANGELOG.md:113)
- `docs/swarm/README.md` — swarm documentation index (referenced by: README.md:228; docs/user-guide/cli-groups.md:18)
- `docs/swarm/command-reference.md` — flags and exit codes of the swarm commands (referenced by: docs/swarm/README.md:26; tests/swarm/test_e2e_user_guide.py:14)
- `docs/swarm/env-readiness.md` — environment checklist behind the preflight script (referenced by: scripts/swarm_env_readiness.sh:4)
- `docs/swarm/lens-catalog.md` — catalog of swarm lenses and recipes (referenced by: docs/swarm/README.md:27)
- `docs/swarm/lens-contribution-policy.md` — thin pointer to docs/dev/lens-contribution-policy.md (referenced by: docs/swarm/release-notes-v1.md:271)
- `docs/swarm/monitoring-patterns.md` — three ways to wait on a swarm job (referenced by: docs/swarm/README.md:29)
- `docs/swarm/observability-procedure.md` — how to read swarm run artifacts to debug (referenced by: docs/swarm/operator-runbook.md:35)
- `docs/swarm/operator-runbook.md` — per-verb operator workflows (referenced by: docs/swarm/post-release-metrics.md:174, its only inbound link; not in docs/swarm/README.md)
- `docs/swarm/oq-resolutions.md` — design decisions cited from swarm code (referenced by: src/superclaude/cli/swarm/preflight.py:153)
- `docs/swarm/release-notes-v1.md` — swarm v1 release notes (referenced by: docs/swarm/README.md:31)
- `docs/swarm/rollback-procedure.md` — rollback of the bare-review migration (referenced by: docs/swarm/operator-runbook.md:36)
- `docs/swarm/runbook.md` — environment runbook; header still says "Phase 1 stub" (referenced by: tests/swarm/test_tmux_fallback.py:258; docs/dev/sync-discipline.md:114)
- `docs/swarm/transport-limits.md` — excluded transport features (referenced by: docs/swarm/README.md:30)
- `docs/swarm/user-guide.md` — swarm user guide; its examples are run by a test (referenced by: tests/swarm/test_e2e_user_guide.py:1)
- `docs/swarm/wizard-guide.md` — plain-language guide to `/sc:swarm-wizard` (referenced by: docs/swarm/README.md:23)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 15 to 60 lines of all 50 files were read. Reference greps covered the whole tree with `.dev/`, `.claude/`, `.claude-audit/`, `_bmad*/`, `.codegraph/` and `.venv/` excluded. No Python files in this batch, so no wiring check applied.

## Summary

- DELETE: 0 | REVIEW: 5 | KEEP: 45 | .gitignore: 0
