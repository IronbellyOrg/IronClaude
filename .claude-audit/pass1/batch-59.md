# Batch 59 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `plugins/superclaude/core/BUSINESS_PANEL_EXAMPLES.md` — plugin copy of the business-panel examples; duplicate of `src/superclaude/core/` twin and drifted (docs/testing/release/plugin-drift.md:43); no loader found: scripts/build_superclaude_plugin.py:76 does not copy `core/`.
- [ ] `plugins/superclaude/core/BUSINESS_SYMBOLS.md` — plugin copy of the business symbol table; duplicate of the src twin and drifted (docs/testing/release/plugin-drift.md:44); no loader found: the plugin build (scripts/build_superclaude_plugin.py:76) skips `core/`.
- [ ] `plugins/superclaude/core/PRINCIPLES.md` — plugin copy of the engineering principles; duplicate of `src/superclaude/core/PRINCIPLES.md` (not on the drift list); no loader found (build skips `core/`); only scanned as text by tests/skills/test_issue_worker_agents.py:795.
- [ ] `plugins/superclaude/core/RESEARCH_CONFIG.md` — plugin copy of the deep-research settings; duplicate of the src twin and drifted (docs/testing/release/plugin-drift.md:45); named in prose by plugins/superclaude/commands/research.md:93, but the plugin build skips `core/`.
- [ ] `plugins/superclaude/core/RULES.md` — plugin copy of the behaviour rules; duplicate of `src/superclaude/core/RULES.md` (not on the drift list); no loader found (build skips `core/`); only scanned as text by tests/skills/test_issue_worker_agents.py:795.
- [ ] `plugins/superclaude/examples/deep_research_workflows.md` — plugin copy of research examples; duplicate of the src twin and drifted (docs/testing/release/plugin-drift.md:46); no loader found: build script line 76 skips `examples/`; grep "deep_research_workflows" in plugins/: 0 hits.
- [ ] `plugins/superclaude/mcp/MCP_Context7.md` — plugin copy of the Context7 server note; duplicate of the src twin and drifted (docs/testing/release/plugin-drift.md:54); no loader found: build skips `mcp/`; grep "MCP_" in plugins/: 0 hits.
- [ ] `plugins/superclaude/mcp/MCP_Morphllm.md` — plugin copy of the Morphllm server note; duplicate of the src twin and drifted (docs/testing/release/plugin-drift.md:55); no loader found: build skips `mcp/`; grep "MCP_" in plugins/: 0 hits.
- [ ] `plugins/superclaude/mcp/MCP_Playwright.md` — plugin copy of the Playwright server note; drifted from the src twin (plugin-drift.md:56); no loader found (build skips `mcp/`), but tests/docs/test_chrome_devtools_mcp_removed.py:16 names it (that test's body was not read).
- [ ] `plugins/superclaude/mcp/MCP_Tavily.md` — plugin copy of the Tavily server note; duplicate of the src twin and drifted (docs/testing/release/plugin-drift.md:57); no loader found: build skips `mcp/`; grep "MCP_" in plugins/: 0 hits.
- [ ] `plugins/superclaude/modes/MODE_Brainstorming.md` — plugin copy of the brainstorming mode; duplicate of the src twin (not on the drift list); no loader found: build skips `modes/`; only scanned as text by tests/skills/test_issue_worker_agents.py:797.
- [ ] `plugins/superclaude/modes/MODE_Business_Panel.md` — plugin copy of the business-panel mode; duplicate of the src twin and drifted (docs/testing/release/plugin-drift.md:58); no loader found: build skips `modes/`.
- [ ] `plugins/superclaude/modes/MODE_DeepResearch.md` — plugin copy of the deep-research mode; drifted from the src twin (docs/testing/release/plugin-drift.md:59); named in prose only (plugins/superclaude/modes/MODE_Orchestration.md:42); build skips `modes/`.
- [ ] `plugins/superclaude/modes/MODE_Orchestration.md` — plugin copy of the orchestration mode; duplicate of the src twin and drifted (docs/testing/release/plugin-drift.md:60); no loader found: build skips `modes/`.
- [ ] `plugins/superclaude/modes/MODE_Task_Management.md` — plugin copy of the task-management mode; duplicate of the src twin and drifted (docs/testing/release/plugin-drift.md:61); no loader found: build skips `modes/`.
- [ ] `plugins/superclaude/modes/MODE_Token_Efficiency.md` — plugin copy of the token-efficiency mode; duplicate of the src twin (not on the drift list); no loader found: build skips `modes/`; only scanned as text by tests/skills/test_issue_worker_agents.py:797.

## Keep (verified legitimate)

- `plugins/superclaude/commands/pm.md` — plugin copy of the /sc:pm command (referenced by: tests/commands/test_help_text_fixes.py:90; install fallback src/superclaude/cli/install_commands.py:154)
- `plugins/superclaude/commands/recommend.md` — plugin copy of /sc:recommend, held byte-equal to source (referenced by: tests/commands/test_routing_plugin_parity.py:41-47)
- `plugins/superclaude/commands/reflect.md` — plugin copy of /sc:reflect; drifted from source, a Pass 3 matter (referenced by: tests/skills/test_codegraph_adoption.py:137; docs/testing/release/plugin-drift.md:37)
- `plugins/superclaude/commands/research.md` — plugin copy of /sc:research; drifted from source, a Pass 3 matter (referenced by: docs/testing/release/plugin-drift.md:38, read by tests/skills/test_release_testing_baselines.py:55; install_commands.py:154)
- `plugins/superclaude/commands/task.md` — plugin copy of /sc:task; drifted from source, a Pass 3 matter (referenced by: tests/skills/test_codegraph_adoption.py:24; docs/testing/release/plugin-drift.md:40)
- `plugins/superclaude/commands/troubleshoot.md` — plugin copy of /sc:troubleshoot; drifted from source, a Pass 3 matter (referenced by: docs/testing/release/plugin-drift.md:42, read by tests/skills/test_release_testing_baselines.py:55; install_commands.py:154)
- `plugins/superclaude/commands/workflow.md` — plugin copy of /sc:workflow, held equal to source (referenced by: tests/skills/test_codegraph_adoption.py:287; tests/commands/test_routing_plugin_parity.py:41-47)
- `plugins/superclaude/core/CODEGRAPH.md` — plugin copy of the codegraph usage guide (referenced by: tests/core/test_codegraph_guide.py:19 and :134, which fails if the file is missing)
- `plugins/superclaude/rules/prompts/document_review_loop_prompts.md` — review-loop prompts for a plugin-only install (referenced by: plugins/superclaude/commands/spec-panel.md:266; tests/skills/test_review_brief_placement.py:132)
- `plugins/superclaude/skills/confidence-check/SKILL.md` — plugin skill, loaded by name; drifted from source, a Pass 3 matter (referenced by: plugins/superclaude/commands/agent.md:35; docs/testing/release/plugin-drift.md:62; build copies `skills/`, scripts/build_superclaude_plugin.py:76)
- `plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md` — source and licence record of the adopted closeout files (referenced by: its SKILL.md:16 and :32; byte-copy test tests/commands/test_closeout_command.py:167-171)
- `plugins/superclaude/skills/sc-closeout-protocol/SKILL.md` — closeout skill entry file, loaded by name (referenced by: tests/commands/test_closeout_command.py:74 and :167-171)
- `plugins/superclaude/skills/sc-closeout-protocol/refs/done-check.md` — how the closeout judges an issue done (referenced by: plugins/superclaude/skills/sc-closeout-protocol/SKILL.md:34; tests/commands/test_closeout_command.py:167-171)
- `plugins/superclaude/skills/sc-closeout-protocol/refs/result.md` — result block rules of the closeout (referenced by: plugins/superclaude/skills/sc-closeout-protocol/SKILL.md:35; tests/commands/test_closeout_command.py:167-171)
- `plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md` — status tables read by settle.sh at run time (referenced by: plugins/superclaude/skills/sc-closeout-protocol/SKILL.md:33; tests/commands/test_closeout_command.py:167-171)
- `plugins/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt` — name list read by settle.sh (referenced by: plugins/superclaude/skills/sc-closeout-protocol/SKILL.md:43; tests/commands/test_closeout_command.py:167-171)
- `plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md` — template of the note on a closed issue (referenced by: plugins/superclaude/skills/sc-closeout-protocol/SKILL.md:36; tests/commands/test_closeout_command.py:167-171)
- `plugins/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md` — stub of the verdict file (referenced by: plugins/superclaude/skills/sc-closeout-protocol/SKILL.md:37; tests/commands/test_closeout_command.py:167-171)
- `plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md` — template of the note on an issue left open (referenced by: plugins/superclaude/skills/sc-closeout-protocol/SKILL.md:38; tests/commands/test_closeout_command.py:167-171)
- `plugins/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md` — template of the precedent comment (referenced by: plugins/superclaude/skills/sc-closeout-protocol/SKILL.md:39; tests/commands/test_closeout_command.py:167-171)
- `plugins/superclaude/skills/sc-closeout-protocol/templates/result.md` — fixed shape of the printed result block (referenced by: plugins/superclaude/skills/sc-closeout-protocol/SKILL.md:40; tests/commands/test_closeout_command.py:167-171)
- `plugins/superclaude/skills/sc-git-protocol/SKILL.md` — skill behind /sc:git, loaded by name (referenced by: byte-identity test tests/skills/test_git_protocol.py:316-325)
- `plugins/superclaude/skills/sc-git-protocol/refs/branch.md` — branch rules of /sc:git (referenced by: plugins/superclaude/skills/sc-git-protocol/SKILL.md:39 and :43-44; tests/skills/test_git_protocol.py:316-325)
- `plugins/superclaude/skills/sc-git-protocol/refs/commit.md` — staging and commit rules of /sc:git (referenced by: plugins/superclaude/skills/sc-git-protocol/SKILL.md:41-42; tests/skills/test_git_protocol.py:316-325)
- `plugins/superclaude/skills/sc-git-protocol/refs/safety.md` — safety lists for every /sc:git write (referenced by: plugins/superclaude/skills/sc-git-protocol/SKILL.md:41-46; tests/skills/test_git_protocol.py:316-325)
- `plugins/superclaude/skills/sc-git-protocol/refs/status.md` — status and branch-list report rules (referenced by: plugins/superclaude/skills/sc-git-protocol/SKILL.md:37-38; tests/skills/test_git_protocol.py:316-325)
- `plugins/superclaude/skills/sc-git-protocol/refs/submodule.md` — submodule rules of /sc:git (referenced by: plugins/superclaude/skills/sc-git-protocol/SKILL.md:40 and :45-46; tests/skills/test_git_protocol.py:316-325)
- `plugins/superclaude/skills/sc-implement-protocol/SKILL.md` — skill behind /sc:implement, loaded by name (referenced by: tests/skills/test_implement_commit_option.py:16; tests/commands/test_workflow_command.py:207-220)
- `plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md` — commit step of /sc:implement (referenced by: its SKILL.md:18; byte check tests/skills/test_implement_commit_rules.py:39 and :606)
- `plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md` — evidence capture rules (referenced by: plugins/superclaude/skills/sc-implement-protocol/SKILL.md:17; tests/commands/test_workflow_command.py:207-220)
- `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` — ledger grammar (referenced by: plugins/superclaude/skills/sc-implement-protocol/SKILL.md:17; tests/skills/test_model_alias_policy.py:414)
- `plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` — rules for workflow task packages (referenced by: plugins/superclaude/skills/sc-implement-protocol/SKILL.md:22; tests/commands/test_workflow_command.py:207-220)
- `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md` — spec-compliance review rubric (referenced by: plugins/superclaude/skills/sc-implement-protocol/SKILL.md:17; tests/commands/test_workflow_command.py:207-220)
- `plugins/superclaude/skills/sc-implement-protocol/refs/retry.md` — retry ladder after a failed fix pass (referenced by: plugins/superclaude/skills/sc-implement-protocol/SKILL.md:17; tests/skills/test_implement_evidence.py:327)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first lines of all 50 files were read. "Not on the drift list" means the file is absent from docs/testing/release/plugin-drift.md; I did not run a byte compare myself. `.dev/` was not searched. For context on every Need Decision line: `make build-plugin` is marked broken in Makefile:607 (the `plugins/superclaude/manifest/` folder is missing), and grep "_plugins" in src/ found no reader of the wheel's `superclaude/_plugins` copy (pyproject.toml:82).

## Summary

- DELETE: 0 | REVIEW: 16 | KEEP: 34 | .gitignore: 0
