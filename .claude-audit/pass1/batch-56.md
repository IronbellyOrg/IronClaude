# Batch 56 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `docs/generated/contributor-knowledge-base/README.md` — index of a generated contributor bundle; stale snapshot, and no file outside the bundle links to it (grep "contributor-knowledge-base" in src, tests, docs, scripts, plugins, .github: only bundle-internal hits plus a retired-docs test).
- [ ] `docs/generated/contributor-knowledge-base/architecture-guide.md` — generated architecture guide for "SuperClaude_Framework"; linked only from the bundle (README.md:10); stale snapshot, may describe things that no longer exist.
- [ ] `docs/generated/contributor-knowledge-base/cli-api-inventory.md` — CLI inventory "as it exists on 2026-03-09"; linked only by visual-architecture-summary.md:464; 6.0.0 removed six command groups since, so likely outdated.
- [ ] `docs/generated/contributor-knowledge-base/components-guide.md` — generated component map; linked only from the bundle (README.md:11); stale snapshot of an older tree.
- [ ] `docs/generated/contributor-knowledge-base/contributor-workflow.md` — generated workflow guide; linked only from the bundle (README.md:12); duplicates CLAUDE.md and docs/developer-guide content.
- [ ] `docs/generated/contributor-knowledge-base/repository-overview.md` — generated overview that states version `4.2.0` (line 17) while pyproject.toml:7 says 6.5.0; linked only from the bundle (README.md:9).
- [ ] `docs/generated/contributor-knowledge-base/visual-architecture-summary.md` — generated diagram page; no inbound link at all, not even from the bundle README; its own line 15 says two make targets it draws are broken.
- [ ] `docs/guides/RELEASE-GUIDE-INSTRUCTIONS.md` — authoring rules for "release guides"; 0 inbound references (grep "RELEASE-GUIDE-INSTRUCTIONS" in src, tests, scripts, plugins, .github, docs, root); no `*-release-guide.md` file exists in docs/guides.
- [ ] `docs/guides/RELEASE-GUIDE-TEMPLATE.md` — placeholder template for release guides; only referrer is RELEASE-GUIDE-INSTRUCTIONS.md:34, itself unreferenced; no guide built from it found in docs/guides.
- [ ] `docs/mcp/mcp-integration-policy.md` — MCP server policy, content current (codegraph 1.6.2); 0 inbound references (grep "mcp-integration-policy|docs/mcp/" in src, tests, scripts, root, docs subfolders); may overlap docs/reference/mcp-server-guide.md.
- [ ] `docs/mcp/mcp-optional-design.md` — MCP fallback design note, part Japanese; 0 inbound references (grep "mcp-optional-design|docs/mcp/", same scope); may overlap docs/user-guide/mcp-installation.md.
- [ ] `docs/memory/WORKFLOW_METRICS_SCHEMA.md` — schema of a 2025-10-17 design; its own line 7 says no tracked code writes the file and no figure was measured; referenced by docs/memory/README.md:66.
- [ ] `docs/memory/last_session.md` — Japanese session summary dated 2025-10-17; pm-agent now reads `.superclaude/memory/last_session.md` (src/superclaude/agents/pm-agent.md:36); only referrer is docs/memory/README.md:90.
- [ ] `docs/memory/next_actions.md` — action list dated 2025-10-17 (pip and docker steps that break the UV rule); pm-agent now uses `.superclaude/memory/` (pm-agent.md:37); only referrer is docs/memory/README.md:94.
- [ ] `docs/memory/pm_context.md` — line 3 calls itself historical 2025-10-17 design notes, superseded and not loaded by the pytest fixture; names folders that no longer exist; referrer docs/memory/README.md:82.
- [ ] `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-P1.md` — reflect notes for one worktree (1 entry, 2026-11-06); read only when a folder of that name runs reflect (SKILL.md:601,607); worktree liveness not checked.
- [ ] `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-P2.md` — reflect notes for one worktree (entry 2026-11-07); read only by a folder with that basename; worktree liveness not checked.
- [ ] `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-Specs.md` — reflect notes for one worktree (entries 2026-11-03 to 11-04); read only by a folder with that basename; worktree liveness not checked.
- [ ] `docs/memory/reflect/deviation-patterns-WorkerContractFollowups.md` — reflect notes for one worktree (1 entry, 2026-11-06); read only by a folder with that basename; worktree liveness not checked.
- [ ] `docs/memory/reflect/deviation-patterns-brainstorm-reflect-panel.md` — reflect notes for one worktree (entries 2026-11-13, no title line); read only by a folder with that basename; worktree liveness not checked.
- [ ] `docs/memory/reflect/deviation-patterns-issue-1062.md` — reflect notes for the issue 1062 worktree (2026-12-11); read only by a folder with that basename; is that worktree retired?
- [ ] `docs/memory/reflect/deviation-patterns-issue-1078-fu.md` — reflect notes for the issue 1078 follow-up worktree (2026-12-13/14); read only by a folder with that basename; liveness not checked.
- [ ] `docs/memory/reflect/deviation-patterns-issue-1099.md` — reflect notes for the issue 1099 worktree (2026-12-22/23, recent); read only by a folder with that basename; probably still live, not verified.
- [ ] `docs/memory/reflect/deviation-patterns-issue-1105.md` — reflect notes for the issue 1105 worktree (2026-12-11); read only by a folder with that basename; liveness not checked.
- [ ] `docs/memory/reflect/deviation-patterns-issue-1273.md` — reflect notes for the issue 1273 worktree (2026-12-11); read only by a folder with that basename; liveness not checked.
- [ ] `docs/memory/reflect/deviation-patterns-issue-1319.md` — reflect notes for the issue 1319 worktree (2026-12-13); read only by a folder with that basename; liveness not checked.
- [ ] `docs/memory/reflect/deviation-patterns-issue-1347-2.md` — reflect notes for the issue 1347 worktree (2026-12-21 to 12-23, recent); read only by a folder with that basename; probably still live, not verified.
- [ ] `docs/memory/reflect/deviation-patterns-issue-1420.md` — reflect notes for the issue 1420 worktree (2026-12-22, recent); read only by a folder with that basename; probably still live, not verified.
- [ ] `docs/memory/reflect/deviation-patterns-issue-1479.md` — reflect notes for the issue 1479 worktree (2026-12-20); read only by a folder with that basename; liveness not checked.
- [ ] `docs/memory/reflect/deviation-patterns-issue-1691.md` — 3-line reflect note for the issue 1691 worktree (2026-12-24, no title line); read only by a folder with that basename; probably live, not verified.
- [ ] `docs/memory/reflect/deviation-patterns-issue-1700.md` — reflect notes for the issue 1700 worktree (2026-12-24, recent); read only by a folder with that basename; probably live, not verified.
- [ ] `docs/memory/reflect/deviation-patterns-issue-1741.md` — 3-line reflect note for the issue 1741 worktree (2026-12-24, no title line); read only by a folder with that basename; probably live, not verified.
- [ ] `docs/memory/reflect/deviation-patterns-issue-305-pr-submit-conflicts.md` — reflect notes for the issue 305 worktree (2026-11-04); read only by a folder with that basename; old issue, worktree likely gone, not verified.
- [ ] `docs/memory/reflect/deviation-patterns-issue-315-ccsession-name-prompt.md` — reflect notes for the issue 315 worktree (2026-11-05); read only by a folder with that basename; worktree likely gone, not verified.
- [ ] `docs/memory/reflect/deviation-patterns-issue-326-git-pm-workflows.md` — reflect notes for the issue 326 worktree (2026-11-26); read only by a folder with that basename; liveness not checked.
- [ ] `docs/memory/reflect/deviation-patterns-issue-331-github-issue-watcher.md` — reflect notes for the issue 331 worktree (2026-11-08); read only by a folder with that basename; worktree likely gone, not verified.
- [ ] `docs/memory/reflect/deviation-patterns-issue-339-orchestrator-mode.md` — reflect notes for the issue 339 worktree (2026-11-12); read only by a folder with that basename; worktree likely gone, not verified.
- [ ] `docs/memory/reflect/deviation-patterns-issue-394-launch-level-hook.md` — reflect notes for the issue 394 worktree (2026-11-07); read only by a folder with that basename; worktree likely gone, not verified.
- [ ] `docs/memory/reflect/deviation-patterns-issue-438.md` — reflect notes for the issue 438 worktree (2026-11-08); read only by a folder with that basename; worktree likely gone, not verified.
- [ ] `docs/memory/reflect/deviation-patterns-issue-610.md` — one-paragraph reflect note for the issue 610 worktree (2026-11-26); read only by a folder with that basename; liveness not checked.
- [ ] `docs/memory/reflect/deviation-patterns-issue-618.md` — reflect notes for the issue 618 worktree (2026-12-22, recent); read only by a folder with that basename; probably live, not verified.
- [ ] `docs/memory/reflect/deviation-patterns-issue-774.md` — reflect note for the issue 774 worktree (2026-12-03); read only by a folder with that basename; liveness not checked.

## Keep (verified legitimate)

- `docs/getting-started/installation.md` — install guide, version badge 6.5.0 matches pyproject.toml:7 (referenced by: README.md:220, CHANGELOG.md:191, docs/developer-guide/contributing-code.md:38)
- `docs/getting-started/quick-start.md` — short first-steps page (referenced by: README.md:220, docs/user-guide/agents.md:976)
- `docs/getting-started/upgrading.md` — upgrade guide, read by a test (referenced by: tests/skills/test_release_prep_runs_post_release.py:273, README.md:220)
- `docs/guides/reflect-cli-tools-guide.md` — guide for `superclaude reflect run`, pinned by a docs-parity test (referenced by: tests/cli/reflect/test_docs_cli_parity.py:30, README.md:118)
- `docs/guides/suites-guide.md` — operator guide for eval suites, read by an agent and a skill (referenced by: src/superclaude/agents/eval-docs-loader.md:43, src/superclaude/skills/sc-cli-eval-protocol/SKILL.md:112)
- `docs/memory/README.md` — describes the default error-learning folder `docs/memory/` (referenced by: src/superclaude/pm_agent/reflexion.py:73 for the folder, tests/skills/test_workflow_archive.py:1161 as a cited path)
- `docs/memory/reflect/deviation-patterns-Coordinator.md` — reflect notes for the long-lived Coordinator worktree, entries from 2026-12-10 (loaded by slug convention: src/superclaude/skills/sc-reflect-protocol/SKILL.md:601)
- `docs/memory/reflect/deviation-patterns-IronClaude.md` — reflect notes for the main checkout, whose folder name is IronClaude (loaded by slug convention: src/superclaude/skills/sc-reflect-protocol/SKILL.md:601, src/superclaude/commands/reflect.md:168)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 20 to 30 lines of all 50 files were read. Greps covered src, tests, scripts, plugins, skills, agents, .github, docs and root files; `.dev/` was not searched. Whether each per-issue worktree still exists was not checked (no shell access), and only the first entries of each reflect file were read, so the newest entry may be later than the date shown.

## Summary

- DELETE: 0 | REVIEW: 42 | KEEP: 8 | .gitignore: 0
