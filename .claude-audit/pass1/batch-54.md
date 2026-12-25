# Batch 54 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `agents/sc-README.md` — legacy root readme; lists 3 agents and a plugins-to-src copy rule that no longer holds; grep `sc-README\.md` in live tree: 0; only reader is the test scanner's folder glob (tests/skills/test_issue_worker_agents.py:798).
- [ ] `agents/sc-backend-architect.md` — root copy of `src/superclaude/agents/backend-architect.md`, renamed `sc-`; installer reads src only (src/superclaude/cli/install_agents.py:125); grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-business-panel-experts.md` — root copy of an agent retired by issue 1188 (CHANGELOG.md:359); no src or plugin copy remains; grep `sc-business-panel-experts\.md`: 0; only the test folder glob (test_issue_worker_agents.py:798) reads it.
- [ ] `agents/sc-deep-research-agent.md` — root copy of `src/superclaude/agents/deep-research-agent.md`; no installer or loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-deep-research.md` — root copy of `src/superclaude/agents/deep-research.md`; no installer or loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-devops-architect.md` — root copy of `src/superclaude/agents/devops-architect.md`; no loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-frontend-architect.md` — root copy of an agent retired by issue 1188 (CHANGELOG.md:360); no src or plugin copy remains; grep `sc-frontend-architect\.md`: 0; only the test folder glob reads it.
- [ ] `agents/sc-learning-guide.md` — root copy of an agent retired by issue 1188 (CHANGELOG.md:361); no src or plugin copy remains; grep `sc-learning-guide\.md`: 0; only the test folder glob reads it.
- [ ] `agents/sc-performance-engineer.md` — root copy of `src/superclaude/agents/performance-engineer.md`; no loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-pm-agent.md` — root copy of `src/superclaude/agents/pm-agent.md`; not installed, but pinned by path in tests/commands/test_help_text_fixes.py:93, tests/skills/test_issue_worker_agents.py:967, tests/skills/test_review_severity_rule.py:404; removal needs test edits.
- [ ] `agents/sc-python-expert.md` — root copy of `src/superclaude/agents/python-expert.md`; no loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-quality-engineer.md` — root copy of `src/superclaude/agents/quality-engineer.md`; no loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-refactoring-expert.md` — root copy of `src/superclaude/agents/refactoring-expert.md`; no loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-repo-index.md` — root copy of `src/superclaude/agents/repo-index.md`; no loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-requirements-analyst.md` — root copy of `src/superclaude/agents/requirements-analyst.md`; no loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-root-cause-analyst.md` — root copy of `src/superclaude/agents/root-cause-analyst.md`; no loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-security-engineer.md` — root copy of `src/superclaude/agents/security-engineer.md`; no loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-self-review.md` — root copy of `src/superclaude/agents/self-review.md`; no loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-socratic-mentor.md` — root copy of `src/superclaude/agents/socratic-mentor.md`; no loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-system-architect.md` — root copy of `src/superclaude/agents/system-architect.md`; no loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `agents/sc-technical-writer.md` — root copy of `src/superclaude/agents/technical-writer.md`; no loader found for root `agents/`; grep of its filename: 0; only the test folder glob reads it.
- [ ] `commands/sc-README.md` — legacy root readme; lists 3 commands and a plugins-to-src copy rule that no longer holds; grep `sc-README\.md`: 0; only reader is the test folder glob (tests/skills/test_issue_worker_agents.py:799).
- [ ] `commands/sc-agent.md` — root copy of `src/superclaude/commands/agent.md`; frontmatter lacks its opening `---`, text says `/sc:sc:agent`; installer reads src only (src/superclaude/cli/install_commands.py:146); grep of filename: 0.
- [ ] `commands/sc-analyze.md` — root copy of `src/superclaude/commands/analyze.md` with a corrupted `/sc:sc:sc:analyze` heading; not installed; grep of its filename: 0; only the test folder glob reads it.
- [ ] `commands/sc-brainstorm.md` — root copy of `src/superclaude/commands/brainstorm.md` with a corrupted `/sc:sc:sc:` heading and old persona and server lists; not installed; grep of its filename: 0.
- [ ] `commands/sc-business-panel.md` — root copy of `src/superclaude/commands/business-panel.md`, corrupted `/sc:sc:sc:` heading; not installed, but pinned by path in tests/commands/test_help_text_fixes.py:17; removal needs a test edit.
- [ ] `commands/sc-cleanup.md` — root copy of `src/superclaude/commands/cleanup.md`, corrupted `/sc:sc:sc:` heading; not installed, but pinned by path in tests/commands/test_help_text_fixes.py:41; removal needs a test edit.
- [ ] `commands/sc-design.md` — root copy of `src/superclaude/commands/design.md` with a corrupted `/sc:sc:sc:design` heading; not installed; grep of its filename: 0; only the test folder glob reads it.
- [ ] `commands/sc-document.md` — root copy of `src/superclaude/commands/document.md` with a corrupted `/sc:sc:sc:` heading; not installed; grep of its filename: 0; only the test folder glob reads it.
- [ ] `commands/sc-explain.md` — root copy of `src/superclaude/commands/explain.md` with a corrupted `/sc:sc:sc:` heading; not installed; grep of its filename: 0; only the test folder glob reads it.
- [ ] `commands/sc-help.md` — root copy of `src/superclaude/commands/help.md`, corrupted `/sc:sc:sc:` heading; not installed; only mention is a design note saying it is not edited (docs/designs/spec-panel-review-loop.md:38).
- [ ] `commands/sc-implement.md` — root copy of `src/superclaude/commands/implement.md` with a corrupted `/sc:sc:sc:` heading and pre-protocol text; not installed; grep of its filename: 0.
- [ ] `commands/sc-pm.md` — root copy of `src/superclaude/commands/pm.md`, corrupted `/sc:sc:sc:pm` heading; not installed, but pinned in tests/commands/test_help_text_fixes.py:92 and tests/skills/test_issue_worker_agents.py:968; removal needs test edits.
- [ ] `commands/sc-recommend.md` — root copy of `src/superclaude/commands/recommend.md` in the old "ultra-intelligent recommender" form, says `/sc:sc:recommend`; not installed; grep of its filename: 0.
- [ ] `commands/sc-reflect.md` — root copy of `src/superclaude/commands/reflect.md` with a corrupted `/sc:sc:sc:` heading; not installed; grep of its filename: 0; only the test folder glob reads it.
- [ ] `commands/sc-research.md` — root copy of `src/superclaude/commands/research.md` with a corrupted `/sc:sc:sc:` heading; not installed; grep of its filename: 0; only the test folder glob reads it.
- [ ] `commands/sc-task.md` — root copy of `src/superclaude/commands/task.md` with a corrupted `/sc:sc:sc:task` heading; not installed; grep of its filename: 0; only the test folder glob reads it.
- [ ] `commands/sc-troubleshoot.md` — root copy of `src/superclaude/commands/troubleshoot.md` with a corrupted `/sc:sc:sc:` heading; not installed; grep of its filename: 0; only the test folder glob reads it.
- [ ] `commands/sc-workflow.md` — root copy of `src/superclaude/commands/workflow.md` with a corrupted `/sc:sc:sc:` heading and the old PRD-workflow text; not installed; grep of its filename: 0.
- [ ] `docs/agents/pm-agent-guide.md` — PM Agent philosophy guide; grep `pm-agent-guide` in live tree: 0 outside itself; points to `superclaude/agents/pm-agent.md`, a path that does not exist; only file in `docs/agents/`.
- [ ] `docs/designs/issue-881-run-evidence-handover/README-paragraph.md` — one paragraph meant for another repository's README; grep `README-paragraph`: 0; its sibling `archive-workspace.sh` is tested (tests/commands/test_worktrees_command.py:339), this file is not.
- [ ] `docs/designs/issue-pipeline-guard-g2-no-to.md` — design plus task list for a guard change dated 2026-11-17 (follow-up to PR 591); grep `issue-pipeline-guard-g2-no-to` in src, tests, scripts, plugins, docs: 0; looks like a finished one-time plan.
- [ ] `docs/designs/issue-watcher-chain-map.md` — map of the issue chain dated 2026-12-12; linked only by itself and the v6.4.0 release record (docs/testing/v6.4.0/post-release-report.md:127); the file says its own location is pending an open decision.

## Keep (verified legitimate)

- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` — technical reference for supervised workers (referenced by: tests/skills/test_confirmation_channels.py:427; docs/user-guide/orchestrator-mode.md:148)
- `docs/designs/issue-closeout-coordinator-route.md` — design of the coordinator's steps after a merge (referenced by: tests/skills/test_worker_contract.py:5738 and :7906)
- `docs/designs/issue-pipeline-fu1.md` — runbook for the first live test of the claim handoff (referenced by: tests/issue_pipeline/test_release_docs.py:7)
- `docs/designs/issue-pipeline-guard-g2.md` — design note for the launch-level guard (referenced by: src/superclaude/hooks/scripts/launch-level-guard.sh:639; docs/designs/issue-watcher.md:43)
- `docs/designs/issue-watcher-setup.md` — owner runbook for the issue watcher (referenced by: tests/docs/test_watcher_runbook_unified.py:10; docs/user-guide/cli-groups.md:93)
- `docs/designs/issue-watcher-status-pipelines.md` — per-status commands and launch levels (referenced by: src/superclaude/cli/issue_watch/launch.py:218; tests/issue_pipeline/test_brief.py:382)
- `docs/designs/issue-watcher-zero-setup-coder-handoff.md` — handoff to the Coder template maintainers (referenced by: tests/docs/test_watcher_docs_wording.py:53; docs/designs/issue-watcher-setup.md:13)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 22-30 lines of all 50 files were read. Root copies were not compared line by line with their `src/superclaude/` counterparts, only matched by name and opening lines. `.dev/` was not searched. No Python files in this batch, so no wiring check applied.

## Summary

- DELETE: 0 | REVIEW: 43 | KEEP: 7 | .gitignore: 0
