# Batch 55 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `docs/designs/orchestrator-mode-review-1.md` — Review 1 (FAIL) of the Phase 1 sweep design, dated 2026-11-08. One-time review record; its only live referrer is the design itself (docs/designs/orchestrator-mode.md:9), which is marked "Historical document".
- [ ] `docs/designs/orchestrator-mode-review-2.md` — Review 2 (FAIL) of the same design. One-time review record; referenced only by docs/designs/orchestrator-mode.md:1038 and review 3; its findings are recorded as closed in the design.
- [ ] `docs/designs/orchestrator-mode-review-3.md` — Review 3 (FAIL) of the same design. One-time review record; no live referrer by file name outside the `-3.md` shorthand at docs/designs/orchestrator-mode.md:9; findings recorded as closed there.
- [ ] `docs/designs/peer-coordinator-checks.md` — Index of five check records for issue 1091, dated 2026-12-11, four still "inconclusive". Referenced only by the five records it indexes; no src, tests or user-doc referrer found.
- [ ] `docs/designs/peer-coordinator-hook-feasibility-check.md` — Dated check record (issue 1091, status inconclusive, static reading only). Referenced only inside the peer-coordinator set (peer-coordinator-checks.md:12); no other live referrer.
- [ ] `docs/designs/peer-coordinator-permission-modes-check.md` — Dated check record (issue 1091, status inconclusive). Referenced only inside the peer-coordinator set (peer-coordinator-checks.md:11); no other live referrer.
- [ ] `docs/designs/peer-coordinator-real-prompt-check.md` — Dated check record (issue 1091, status answered). Referenced only inside the peer-coordinator set (peer-coordinator-checks.md:13); no other live referrer.
- [ ] `docs/designs/peer-coordinator-reply-wakeup-check.md` — Dated check record (issue 1091, status inconclusive). Referenced only inside the peer-coordinator set (peer-coordinator-checks.md:10); no other live referrer.
- [ ] `docs/designs/surgical-remediation.md` — "Proposed design (planning only)" of 2026-11-17. No src or tests referrer; docs/testing/v6.4.1/post-release-report.md:105 lists it as stale (it still says 2 fix cycles). Shipped or superseded is unclear.
- [ ] `docs/dev/migration-skill.md` — Doc for the sc-bare-review "migration window" (MultiModelSwarm Phase 8). Referenced by .pre-commit-config.yaml:164, but the skill folder now holds only SKILL.md and one ref, so the window may be over. Whether the legacy path remains was not checked.
- [ ] `docs/developer-guide/git-standards-protocols.md` — Git standards doc with another project's id (GFXAI), status "To Do", created 2025-12-11. docs/developer-guide/README.md:76 says it is "imported from another project... do not follow it". No src or tests referrer.

## Keep (verified legitimate)

- `docs/designs/issue-watcher.md` — design of the `superclaude issue-watch` poller (referenced by: tests/docs/test_watcher_docs_wording.py:27)
- `docs/designs/orchestrator-mode.md` — historical Phase 1 `/sc:sweep` design, marked as history (referenced by: docs/user-guide/orchestrator-mode.md:148)
- `docs/designs/peer-coordinator-discovery-check.md` — coordinator discovery check record, issue 1091 (referenced by: src/superclaude/cli/coord_standing/evidence.py:11)
- `docs/designs/sc-closeout.md` — `/sc:closeout` design; its status line still says "Nothing is built" although src/superclaude/commands/closeout.md exists (referenced by: src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md:30)
- `docs/designs/sc-issue-claim-pipeline-flag.md` — design of `/sc:issue --claim --pipeline` (referenced by: tests/docs/test_watcher_docs_wording.py:11)
- `docs/designs/sc-issue-command.md` — `/sc:issue` design; its status line still says "Design only" (referenced by: tests/docs/test_watcher_docs_wording.py:12)
- `docs/designs/sc-issue-launch-level-hook.md` — launch-level guard design (referenced by: src/superclaude/hooks/scripts/launch-level-guard.sh:3)
- `docs/designs/sc-iteration-clickup.md` — `/sc:iteration-clickup` design (referenced by: docs/user-guide/commands.md:643)
- `docs/designs/sc-iteration-plan.md` — `/sc:iteration-plan` design, status Built (referenced by: CHANGELOG.md:82)
- `docs/dev/lens-contribution-policy.md` — canonical swarm lens review policy (referenced by: src/superclaude/cli/swarm/lenses/__init__.py:89)
- `docs/dev/sync-discipline.md` — the src-to-`.claude/` sync rule for contributors (referenced by: docs/dev/migration-skill.md:13)
- `docs/developer-guide/README.md` — developer guide landing page (referenced by: tests/docs/test_post_release_docs.py:169)
- `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` — main guide to commands, skills and agents (referenced by: tests/docs/test_post_release_docs.py:105)
- `docs/developer-guide/agent-dispositions.md` — keep/remove record per agent file (referenced by: tests/skills/test_review_severity_rule.py:539)
- `docs/developer-guide/branch-protection-multi-repo.md` — how to apply rulesets to other repos (referenced by: tests/org_rulesets/test_page.py:12)
- `docs/developer-guide/branch-protection.md` — the repo's branch rulesets (referenced by: .github/branch-roles.conf:4)
- `docs/developer-guide/codegraph-integration.md` — codegraph install and hook design note (referenced by: docs/developer-guide/README.md:55)
- `docs/developer-guide/contributing-code.md` — contributor guide (referenced by: docs/getting-started/installation.md:894)
- `docs/developer-guide/coordinator-standing-interface.md` — interface page for `superclaude coordinator-standing` (referenced by: tests/cli/test_coordinator_standing_interface_doc.py:15)
- `docs/developer-guide/documentation-index.md` — developer-guide index (referenced by: tests/docs/test_post_release_docs.py:163)
- `docs/developer-guide/lifecycle-matrix.md` — ask-relay lifecycle test matrix page (referenced by: docs/developer-guide/test-suite-and-ci.md:17)
- `docs/developer-guide/orchestration-cli-internals.md` — internals of the `contract`, `asks` and `estimate` groups (referenced by: docs/developer-guide/technical-architecture.md:343)
- `docs/developer-guide/plugin-mirror.md` — how `plugins/superclaude/` relates to src (referenced by: docs/developer-guide/test-suite-and-ci.md:40)
- `docs/developer-guide/pr-submit-merge-guard.md` — pr-submit merge guard and `--frozen-head` (referenced by: tests/pr_submit/test_static_grep.py:1078)
- `docs/developer-guide/pragmatic-helper-style.md` — the Pragmatic output style and its generated helper (referenced by: docs/developer-guide/README.md:63)
- `docs/developer-guide/private-repo-protection-decision.md` — decision record for issue 839 (referenced by: tests/docs/test_private_repo_protection_decision.py:14)
- `docs/developer-guide/release-pipeline.md` — branch roles and release pipeline model (referenced by: tests/skills/test_release_prep_ends_at_open_pr.py:21)
- `docs/developer-guide/release-procedure.md` — maintainer release steps (referenced by: CLAUDE.md:135)
- `docs/developer-guide/review-severity-rule.md` — review grading and fix-cycle cap note (referenced by: tests/skills/test_review_severity_rule.py:308)
- `docs/developer-guide/session-memory.md` — file-based session memory design note (referenced by: docs/user-guide/session-management.md:12)
- `docs/developer-guide/sweep-engine-runbook.md` — live steps for the sweep engine (referenced by: tests/engine/test_runbook.py:26)
- `docs/developer-guide/sweep-engine.md` — sweep engine maintainer guide (referenced by: tests/engine/test_runbook.py:30)
- `docs/developer-guide/technical-architecture.md` — context architecture guide, also holds text moved from CLAUDE.md (referenced by: CLAUDE.md:190)
- `docs/docs-product/ops/jev-litellm-gateway-operational-guide.md` — Jev gateway operations guide, draft 0.5, the only file under docs/docs-product (referenced by: docs/reference/complexity-evaluator-evaluation.md:28)
- `docs/eval/retention.md` — eval artifact retention policy (referenced by: src/superclaude/cli/eval/disk_budget.py:133)
- `docs/eval/retry.md` — eval retry policy (referenced by: src/superclaude/cli/eval/retry.py:7)
- `docs/eval/runtime.md` — eval suite runtime budget (referenced by: tests/cli/eval/test_suite_runtime.py:331)
- `docs/eval/scratch-roots.md` — eval scratch root policy (referenced by: src/superclaude/cli/eval/config.py:52)
- `docs/eval/validation-commands.md` — eval validation command sequence (referenced by: tests/cli/eval/test_validation_commands.py:4)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 15 to 40 lines of all 50 files were read. Reference greps covered `src/`, `tests/`, `scripts/`, `plugins/`, `.github/`, `docs/` and the root files; `.dev/` hits were ignored as history. No Python files in this batch, so no wiring check applied.

## Summary

- DELETE: 0 | REVIEW: 11 | KEEP: 39 | .gitignore: 0
