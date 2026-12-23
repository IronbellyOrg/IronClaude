# Batch 52 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `agents/sc-refactoring-expert.md`: old copy of `src/superclaude/agents/refactoring-expert.md`; no live references, but root `.claude-plugin/plugin.json` may auto-load it.
- [ ] `agents/sc-repo-index.md`: old copy of `src/superclaude/agents/repo-index.md`; only `.dev` mentions; plugin may auto-load it.
- [ ] `agents/sc-requirements-analyst.md`: old copy of `src/superclaude/agents/requirements-analyst.md`; no live references; plugin may auto-load it.
- [ ] `agents/sc-root-cause-analyst.md`: old copy of `src/superclaude/agents/root-cause-analyst.md`; no live references; plugin may auto-load it.
- [ ] `agents/sc-security-engineer.md`: old copy of `src/superclaude/agents/security-engineer.md`; no live references; plugin may auto-load it.
- [ ] `agents/sc-self-review.md`: old copy of `src/superclaude/agents/self-review.md`; only `.dev` mentions; plugin may auto-load it.
- [ ] `agents/sc-socratic-mentor.md`: old copy of `src/superclaude/agents/socratic-mentor.md`; no live references; plugin may auto-load it.
- [ ] `agents/sc-system-architect.md`: old copy of `src/superclaude/agents/system-architect.md`; no live references; plugin may auto-load it.
- [ ] `agents/sc-technical-writer.md`: old copy of `src/superclaude/agents/technical-writer.md`; no live references; plugin may auto-load it.
- [ ] `commands/sc-README.md`: outdated folder readme (says to edit `plugins/` first); only `.dev` mentions.
- [ ] `commands/sc-agent.md`: old copy of `src/superclaude/commands/agent.md`; no live references; root plugin may auto-load it.
- [ ] `commands/sc-analyze.md`: old copy of `src/superclaude/commands/analyze.md`; heading has broken `/sc:sc:sc:` prefix; plugin may auto-load.
- [ ] `commands/sc-brainstorm.md`: old copy of `src/superclaude/commands/brainstorm.md`; only `.dev` mentions; plugin may auto-load it.
- [ ] `commands/sc-design.md`: old copy of `src/superclaude/commands/design.md`; only `.dev` mentions; plugin may auto-load it.
- [ ] `commands/sc-document.md`: old copy of `src/superclaude/commands/document.md`; only `.dev` mentions; plugin may auto-load it.
- [ ] `commands/sc-explain.md`: old copy of `src/superclaude/commands/explain.md`; only `.dev` mentions; plugin may auto-load it.
- [ ] `commands/sc-help.md`: old copy of `src/superclaude/commands/help.md`; one design note mentions it (`docs/designs/spec-panel-review-loop.md:38`) as not edited.
- [ ] `commands/sc-implement.md`: old copy of `src/superclaude/commands/implement.md`; only `.dev` mentions; plugin may auto-load it.
- [ ] `commands/sc-recommend.md`: old copy of `src/superclaude/commands/recommend.md`; only `.dev` mentions; plugin may auto-load it.
- [ ] `commands/sc-reflect.md`: old copy of `src/superclaude/commands/reflect.md`; only `.dev` mentions; plugin may auto-load it.
- [ ] `commands/sc-research.md`: old copy of `src/superclaude/commands/research.md`; only `.dev` mentions; plugin may auto-load it.
- [ ] `commands/sc-task.md`: old copy of `src/superclaude/commands/task.md`; only `.dev` mentions; plugin may auto-load it.
- [ ] `commands/sc-troubleshoot.md`: old copy of `src/superclaude/commands/troubleshoot.md`; only `.dev` mentions; plugin may auto-load it.
- [ ] `commands/sc-workflow.md`: old copy of `src/superclaude/commands/workflow.md`; only `.dev` mentions; plugin may auto-load it.
- [ ] `docs/agents/pm-agent-guide.md`: detail guide for the project-manager agent; zero references; points to outdated path `superclaude/agents/pm-agent.md`.
- [ ] `docs/designs/issue-881-run-evidence-handover/README-paragraph.md`: paragraph on saving worktrees; only `.dev` mentions, though the neighbouring script is tested.
- [ ] `docs/designs/issue-pipeline-guard-g2-no-to.md`: design record for a worker message-guard change; only `.dev` mentions.
- [ ] `docs/designs/issue-watcher-chain-map.md`: map from issue filing to merge; mentioned only by itself and generated release-test records.
- [ ] `docs/designs/orchestrator-mode-review-3.md`: third design review, verdict FAIL; no live references; keep-or-archive as design history.

## Keep (verified legitimate)
- `commands/sc-business-panel.md`: read by `tests/commands/test_help_text_fixes.py:17` (tests collected per `pyproject.toml:103`).
- `commands/sc-cleanup.md`: read by `tests/commands/test_help_text_fixes.py:41`.
- `commands/sc-pm.md`: read by `tests/commands/test_help_text_fixes.py:92`.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`: `tests/skills/test_confirmation_channels.py:427`.
- `docs/designs/issue-closeout-coordinator-route.md`: `tests/skills/test_worker_contract.py:5730`.
- `docs/designs/issue-pipeline-fu1.md`: `tests/issue_pipeline/test_release_docs.py:7`.
- `docs/designs/issue-pipeline-guard-g2.md`: `src/superclaude/hooks/scripts/launch-level-guard.sh:639`.
- `docs/designs/issue-watcher-setup.md`: `tests/docs/test_watcher_runbook_unified.py:10`.
- `docs/designs/issue-watcher-status-pipelines.md`: `src/superclaude/cli/issue_watch/launch.py:218`.
- `docs/designs/issue-watcher-zero-setup-coder-handoff.md`: `tests/docs/test_watcher_docs_wording.py:53`.
- `docs/designs/issue-watcher.md`: `tests/docs/test_watcher_docs_wording.py:27`.
- `docs/designs/orchestrator-mode-review-1.md`: `docs/designs/orchestrator-mode.md:7`.
- `docs/designs/orchestrator-mode-review-2.md`: `docs/designs/orchestrator-mode.md:1036`.
- `docs/designs/orchestrator-mode.md`: `docs/user-guide/orchestrator-mode.md:5`.
- `docs/designs/peer-coordinator-checks.md`: `docs/designs/peer-coordinator-discovery-check.md:11`.
- `docs/designs/peer-coordinator-discovery-check.md`: `src/superclaude/cli/coord_standing/evidence.py:11`.
- `docs/designs/peer-coordinator-hook-feasibility-check.md`: `docs/designs/peer-coordinator-checks.md:3`.
- `docs/designs/peer-coordinator-permission-modes-check.md`: `docs/designs/peer-coordinator-checks.md:3`.
- `docs/designs/peer-coordinator-real-prompt-check.md`: `docs/designs/peer-coordinator-checks.md:3`.
- `docs/designs/peer-coordinator-reply-wakeup-check.md`: `docs/designs/peer-coordinator-checks.md:3`.
- `docs/designs/sc-closeout.md`: `tests/skills/test_closeout_protocol.py:3452`.

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 29 | KEEP: 21 | .gitignore: 0
- The old `sc-` copies under `agents/` and `commands/` need one shared decision: does anything still load the repository root as a plugin?
- Scan depth: headings, targeted searches and reference lines only, not the first 20-30 lines of every file; old copies were not compared with their successors.
