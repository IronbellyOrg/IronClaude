# Pass 2 Summary: Structural Audit

**Date Range**: 2026-12-25 to 2026-12-25
**Total Batches**: 19
**Total Files Audited**: 461 / 461 in scope
**Coverage**: 100%

---

## In plain words

Background: Pass 2 is the second, deeper look of a read-only audit of the repository at `/home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable`. Pass 1 marked 461 files as "a person or a later pass must decide". Pass 2 wrote a full profile for each of those 461 files (what it does, who uses it, what replaces it, what breaks if it goes) and gave each one label: DELETE (6), MOVE (1), FLAG (301, a named problem that needs a decision or a fix) or KEEP (153). Nothing was changed, moved or deleted.

What each answer does: No answer needed. This file only reports. The 6 DELETE, 1 MOVE and 301 FLAG findings are proposals. Nothing is removed or moved without a separate go from the owner.

Risks: No test was run and no shell command was available, so "nothing uses this file" rests on text searches, not on a passing test run. The `.dev/` folder was not searched for references. Many flagged files are named in test file lists, so removing them breaks a test unless the list is edited in the same change. Whether a worktree named in `docs/memory/reflect/` still exists was checked on this machine only.

---

## Aggregate Summary

| Category | Count | % of Total |
|----------|-------|-----------|
| DELETE | 6 | 1.3% |
| CONSOLIDATE | 0 | 0.0% |
| MOVE | 1 | 0.2% |
| FLAG | 301 | 65.3% |
| KEEP | 153 | 33.2% |
| **Total** | **461** | **100%** |

Notes on the table:

- Source of the counts: `.claude-audit/pass2/index.tsv` (461 lines, one per file). The orchestrator checked the totals; the consolidator recounted them per batch and got the same numbers.
- CONSOLIDATE is a Pass 3 label (cross-file comparison), so it is 0 here by design. Pass 2 names duplicate pairs inside FLAG findings instead.
- BROKEN REF is not a file label in Pass 2. Broken references are listed in their own section: 130 entries in the 19 batch reports, 126 after removing repeats.
- Of the 153 KEEP files, 122 are marked "verified OK", 30 are marked "stale" (a dated record whose numbers no longer match the current code, kept on purpose as history) and 1 is marked "broken references" (`docs/memory/reflect/deviation-patterns-issue-1420.md`).
- One batch report has a wrong summary line. `.claude-audit/pass2/batch-17.md` says "KEEP: 10 | MOVE: 1 | FLAG: 14". Its 25 profiles give KEEP 11, MOVE 1, FLAG 13 (counted from the Recommendation line of each profile), and the index agrees with the profiles. This summary uses the profile counts. With the wrong line the batch summaries would add up to 302 FLAG and 152 KEEP.

---

## DELETE and MOVE Findings

All 6 DELETE findings and the 1 MOVE finding were in the spot-check sample and were confirmed.

### DELETE (6)

1. `return-contract.yaml` (batch 09). A result record of one finished run of the old `cli-portify` pipeline, committed at the repository root. Evidence: three narrow searches found no producer and no reader. Its keys (`suggested_resume_budget`, `remaining_steps`, `completed_steps`, `resume_command`) appear in no contract code under `src/`; the one hit for a root path, `tests/sweep/test_probes_allowlist.py:3142`, passes the name as a label and opens no file; its step names appear only in `docs/testing/v5.0.0/` records. Every current writer uses `<output folder>/return-contract.yaml`, never the root. No Makefile, CI or pre-commit use. Caveat stated by the batch: a search on the bare file name cannot return 0, because hundreds of output-folder contracts share the name.
2. `scripts/cleanup.sh` (batch 09). A shell script that deletes caches, build folders and every `*.tmp`, `*.bak`, `*.backup` file in the tree. Evidence: a search for `cleanup\.sh|validate_pypi_ready` over the Makefile, `pyproject.toml`, `package.json`, `.github/`, `.pre-commit-config.yaml`, `src/`, `tests/`, `scripts/`, `docs/`, `plugins/` and root Markdown files returned 1 hit, the script's own line 99. It is replaced by `make clean` (`Makefile:73-78`). Its line 99 names `scripts/validate_pypi_ready.py`, which does not exist. Keeping it is the risk: lines 66-70 delete backup files anywhere in the tree, tracked files under `.dev/` included, with no prompt.
3. `superclaude` (batch 16). A two-line shell script at the repository root that runs `uv run superclaude "$@"`. Evidence: 0 references to `./superclaude` in the Makefile, root files, `.pre-commit-config.yaml`, `scripts/`, `.github/`, `tests/`, `docs/`, `src/`, `plugins/` and `.claude/settings.json`. It is not in the wheel or the source archive. Successor: the real entry point at `pyproject.toml:66`. Removal affects only a person who types `./superclaude` by habit.
4. `tests/audit/fixtures/broken_registry.py` (batch 16). A sample file with a deliberately broken lookup table, meant as input for the wiring checker. Evidence: no test loads it. The two tests with "broken_registry" in their name (`tests/audit/test_wiring_gate.py:375`, `tests/audit/test_eval_wiring_multifile.py:239`) build their own file in a temporary folder. The only folder-level loader, `FIXTURES` at `tests/audit/test_wiring_gate.py:43`, is used only with the `project_with_providers` subfolder. Importing the file would raise `NameError` at line 11, so nothing can import it.
5. `tests/audit/fixtures/consumer.py` (batch 16). A sample file that pairs with `tests/audit/fixtures/unwired_callable.py`. Evidence: same loader evidence as item 4; the inline pair at `tests/audit/test_wiring_gate.py:255-278` replaces it. The batch says to remove it together with `tests/audit/fixtures/unwired_callable.py` (a FLAG in theme 14), which it imports at line 3.
6. `tests/run_ledger/fixtures/run_create_stdout.json` (batch 18). A raw capture of one `orca orchestration run-create` call. Evidence: 0 hits for `run_create_stdout` in `src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `.github/` and the root files. The same payload lives inside `tests/run_ledger/fixtures/posttooluse_run_create.json:13`, which is the file the tests load (`tests/run_ledger/test_hook.py:75`, `:138`).

### MOVE (1)

1. `tests/cli/eval/test_panel_slots.py` (batch 17). Target: `tests/cli/review/test_panel_slots.py`. Reason: the code under test is `superclaude.cli.review.panel`, not the eval package. The folder `tests/cli/review/` does not exist yet, so the batch names `tests/cli/reflect/` (which already holds `test_panel_engine.py`) as the alternative. Reference to update: `tests/ci_support/timings.json:644`. The path arithmetic on line 29 stays correct at the same depth. Side finding for the owner: the test reads `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`, so archiving that design file breaks five tests.

---

## FLAG Findings by Theme

The 301 FLAG files are grouped into 15 themes. Every FLAG file is under exactly one theme, and the counts add up to 301. The grouping is the consolidator's; the reasons are taken from the Recommendation line of each profile. Most themes need one decision for the whole group, not one per file.

| # | Theme | Count | Batches |
|---|-------|-------|---------|
| 1 | Old copies of agents, commands and one skill in the root folders | 42 | 01, 02, 09 |
| 2 | Stale files at the repository root | 6 | 01, 08 |
| 3 | The unused code package `src/superclaude/cli/audit/` | 40 | 10, 11 |
| 4 | Other product code that no shipped command reaches, or that describes parts not built | 24 | 11, 12, 13 |
| 5 | Plugin copies that differ from their source and that nothing reads | 15 | 08, 09 |
| 6 | Shipped content under `src/superclaude/` that nothing loads or that is out of date | 20 | 13, 14 |
| 7 | Empty package marker files in skill folders | 8 | 14 |
| 8 | Commands and skills that are only half connected | 6 | 13, 14 |
| 9 | Unused or outdated templates | 41 | 14, 15, 16 |
| 10 | `docs/memory/`: old notes and per-worktree review notes | 26 | 04, 05 |
| 11 | Other stale documents | 19 | 02, 03, 05 |
| 12 | Old release test records | 7 | 06, 08 |
| 13 | Scripts that are unused, broken or one-time | 5 | 09 |
| 14 | Test fixtures and records that no test reads | 19 | 17, 18, 19 |
| 15 | Tests and test helpers whose target is gone or that sit in the wrong place | 23 | 16, 17, 18, 19 |
| | **Total** | **301** | |

### Theme 1: Old copies of agents, commands and one skill in the root folders (42)

One decision clears all 42: is the plugin declared at the repository root (`.claude-plugin/plugin.json`, name `sc`, version 4.3.0 against package version 6.5.0) still a supported way to install? Evidence shared by the group: no installer reads the root folders (`src/superclaude/cli/install_agents.py:125` reads the package folder; the Makefile loops over `src/superclaude/agents/*.md` and `src/superclaude/commands/*.md` only), every root agent copy lacks the `model: inherit` and `disallowedTools:` lines of its source, and the root command copies carry command names with a doubled prefix (`/sc:sc:`) that match no real command. The batches did not mark them DELETE because Claude Code can load `agents/`, `commands/` and `skills/` beside a plugin manifest, and that route could not be ruled out by a search (it was stated from knowledge, not tested).

- `agents/sc-README.md`: every instruction in it is false (it lists three file names that do not exist and calls `plugins/` the place to edit).
- `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md`: leftover copies of agents the project removed.
- `agents/sc-deep-research-agent.md`: 87 lines behind the source and without its tool limits.
- `agents/sc-deep-research.md`: a third of the source's length and without its tool limits.
- `agents/sc-pm-agent.md`: an unshipped copy that tests pin by path (`tests/commands/test_help_text_fixes.py:93`, `tests/skills/test_issue_worker_agents.py:967`, `tests/skills/test_review_severity_rule.py:403-406`, `tests/skills/fixtures/review_severity_sweep_edits.yaml:22`); those lines must change in the same change that removes it.
- `agents/sc-repo-index.md`: a copy of an agent whose stated job (refreshing an index) has no command behind it.
- `agents/sc-socratic-mentor.md`: an old copy that names three commands that do not exist.
- `agents/sc-backend-architect.md`, `agents/sc-devops-architect.md`, `agents/sc-performance-engineer.md`, `agents/sc-python-expert.md`, `agents/sc-quality-engineer.md`, `agents/sc-refactoring-expert.md`, `agents/sc-requirements-analyst.md`, `agents/sc-root-cause-analyst.md`, `agents/sc-security-engineer.md`, `agents/sc-self-review.md`, `agents/sc-system-architect.md`, `agents/sc-technical-writer.md`: out-of-date copies that no installer ships.
- `commands/sc-README.md`: describes things that are not true.
- `commands/sc-agent.md`: invalid frontmatter (the opening `---` is missing) and a wrong command name.
- `commands/sc-analyze.md`, `commands/sc-design.md`, `commands/sc-document.md`: corrupted command names and older text than the source.
- `commands/sc-explain.md`, `commands/sc-research.md`, `commands/sc-test.md`: corrupted command names in copies that nothing installs.
- `commands/sc-task.md`: corrupted names and a claim about the PM agent that the project removed elsewhere.
- `commands/sc-brainstorm.md`: describes the brainstorm command before its rewrite.
- `commands/sc-implement.md`, `commands/sc-reflect.md`, `commands/sc-troubleshoot.md`: describe those commands before they became protocol skills.
- `commands/sc-workflow.md`: describes the old PRD-workflow command.
- `commands/sc-help.md`, `commands/sc-recommend.md`: describe commands that do not exist.
- `commands/sc-spec-panel.md`: a design note already calls it legacy.
- `commands/sc-business-panel.md`: kept alive by a test (`tests/commands/test_help_text_fixes.py:17`).
- `commands/sc-cleanup.md`: kept alive by a test (`tests/commands/test_help_text_fixes.py:41`).
- `commands/sc-pm.md`: kept alive by two tests (`tests/commands/test_help_text_fixes.py:92`, `tests/skills/test_issue_worker_agents.py:968`).
- `skills/confidence-check/SKILL.md`: an out-of-date third copy; it may be the live skill of the root plugin, so it goes or stays with the same decision.

### Theme 2: Stale files at the repository root (6)

- `POST-REFLECT-TASK.md`: a finished task file with a stale "Blocked" status and dead links. The owner decides between moving it to `.dev/tasks/archive/` and deleting it.
- `PROJECT_INDEX.json`: a snapshot with false claims (version 4.3.5 against 6.5.0; 8 core files listed while 15 exist) that nothing can regenerate. Not DELETE because an owner decision is already recorded as open at `docs/testing/v6.4.0/post-release-report.md:124`.
- `PROJECT_INDEX.md`: describes things that no longer exist and contradicts itself (36 skills on line 16, 26 on line 73). Decide with the JSON file; `README.md:225` links it.
- `SECURITY.md`: the policy belongs to the upstream project. It gives the upstream maintainer's personal email as the contact and points at the upstream repository, lists 4.1.x as the supported version, and has dead links. This is the one file with real exposure: it sends vulnerability reports outside this fork. The owner must name the contact.
- `VERSION`: four major versions behind, and its only reader (`scripts/build_superclaude_plugin.py`) cannot run. Decide with the plugin build.
- `package.json`: names `bin/install.js`, `bin/update.js` and `bin/`, none of which exist. Not DELETE only because two release reports record it as an open owner decision.

### Theme 3: The unused code package `src/superclaude/cli/audit/` (40)

One decision covers all 40: wire the package to a `superclaude` command (or to the cleanup-audit skill), or remove it together with `tests/audit/` and the document lines that cite it. Evidence shared by the group: nothing outside the package imports `superclaude.cli.audit`; `src/superclaude/cli/main.py` has no `audit` command; the `/sc:cleanup-audit` command, its skill and its agents never run this Python; no dynamic loader names it. Each file has test importers and no successor, so the proof needed for DELETE is not met.

- `src/superclaude/cli/audit/already_tracked.py`, `src/superclaude/cli/audit/anti_lazy.py`, `src/superclaude/cli/audit/artifact_emitter.py`, `src/superclaude/cli/audit/duplication.py`, `src/superclaude/cli/audit/env_matrix.py`, `src/superclaude/cli/audit/filetype_rules.py`: imported only by their own tests.
- `src/superclaude/cli/audit/auto_config.py`: tests-only; the config file it writes (`.cleanup-audit.json`) has no reader.
- `src/superclaude/cli/audit/batch_decomposer.py`: reached only by tests and by `dry_run.py`, which is itself tests-only.
- `src/superclaude/cli/audit/batch_retry.py`: tests-only; no caller supplies the function it needs in order to run a batch.
- `src/superclaude/cli/audit/budget.py`: tests-only; no module consults its degradation switches.
- `src/superclaude/cli/audit/budget_caveat.py`: tests-only; even `dry_run.py` does not call it.
- `src/superclaude/cli/audit/checkpoint.py`: reached only by tests and two tests-only siblings.
- `src/superclaude/cli/audit/classification.py`: every importer chain ends in tests; it also has a dead branch at lines 151-154.
- `src/superclaude/cli/audit/consolidation.py`: reached only through tests-only siblings.
- `src/superclaude/cli/audit/coverage.py`: tests-only chain, plus a property that is always zero.
- `src/superclaude/cli/audit/dead_code.py`: tests-only; by its own rule it would list itself as dead code.
- `src/superclaude/cli/audit/dependency_graph.py`: reached only via tests and the tests-only `dead_code.py`.
- `src/superclaude/cli/audit/dir_assessment.py`: reached only via tests and `report_depth.py`, which has no production importer either.
- `src/superclaude/cli/audit/docs_audit.py`: tests-only, and its docstrings describe a `--pass-docs` flag that does not exist.
- `src/superclaude/cli/audit/dry_run.py`: tests-only; describes a dry-run mode that no command offers.
- `src/superclaude/cli/audit/dynamic_imports.py`: tests-only, and its core behaviour (protecting dynamically loaded files) is not built.
- `src/superclaude/cli/audit/escalation.py`: tests-only; the batch calls its read of file content cosmetic.
- `src/superclaude/cli/audit/gitignore_checker.py`: tests-only; a hand-written matcher that mishandles negation rules.
- `src/superclaude/cli/audit/known_issues.py`: reached only via tests and the tests-only `already_tracked.py`; no registry file is ever supplied.
- `src/superclaude/cli/audit/profile_generator.py`: tests-only; its name collides with the skill's audit profile.
- `src/superclaude/cli/audit/profiler.py`: used by two sibling modules, but the package has no production entry.
- `src/superclaude/cli/audit/reachability.py`: 856 lines with no importer and no test at all. The strongest removal candidate of the package; not DELETE because there is no successor and no proof it is a leftover.
- `src/superclaude/cli/audit/report_completeness.py`, `src/superclaude/cli/audit/report_depth.py`, `src/superclaude/cli/audit/report_limitations.py`, `src/superclaude/cli/audit/tiered_keep.py`: imported only by their own tests.
- `src/superclaude/cli/audit/resume.py`: imported only by its own tests; nothing ever resumes a run with it.
- `src/superclaude/cli/audit/scanner_schema.py`: used by one sibling that production does not reach.
- `src/superclaude/cli/audit/spot_check.py`: its main function is called only from tests, so its optional re-classifier never receives a value in production; the file also duplicates `validation.py`.
- `src/superclaude/cli/audit/tool_orchestrator.py`: its custom analyzer slot and add-on list are filled only by tests, so the analyzer written for the slot is never used; it also has an unreachable branch at line 124.
- `src/superclaude/cli/audit/validation.py`: tests-only module that repeats `spot_check.py`.
- `src/superclaude/cli/audit/validation_output.py`: one sibling uses two of its constants; its two functions are tests-only.
- `src/superclaude/cli/audit/wiring_analyzer.py`: exports two functions built for the slot in `tool_orchestrator.py`; only its own test passes them in.
- `src/superclaude/cli/audit/wiring_config.py`: used by one sibling (`wiring_gate.py`), which is tests-only.
- `src/superclaude/cli/audit/wiring_gate.py`: a tests-only gate with a false statement in its header (line 13 says it has no imports from `pipeline/*`; line 1022 imports from `superclaude.cli.pipeline.models`).

### Theme 4: Other product code that no shipped command reaches, or that describes parts not built (24)

Ten of the pipeline files form one island that only `src/superclaude/cli/pipeline/__init__.py` and `tests/pipeline/` import; the roadmap, sprint and tasklist command packages they were written for no longer exist. The owner states whether a consumer of these analysis passes is planned.

- `src/superclaude/cli/pipeline/combined_m2_pass.py`: imported only by the package `__init__` and its own test.
- `src/superclaude/cli/pipeline/conflict_detector.py`, `src/superclaude/cli/pipeline/contract_extractor.py`, `src/superclaude/cli/pipeline/dataflow_graph.py`: used only inside the `dataflow_pass.py` chain, which has no production caller.
- `src/superclaude/cli/pipeline/conflict_review.py`: its two functions have no caller outside the file and its test.
- `src/superclaude/cli/pipeline/dataflow_pass.py`: its main function has no caller outside its file and test; its docstring cites a `--dataflow-threshold` option that no command offers.
- `src/superclaude/cli/pipeline/deliverables.py`: its main function has no production caller.
- `src/superclaude/cli/pipeline/diagnostic_chain.py`: its main function has no caller outside its file and test.
- `src/superclaude/cli/pipeline/executor.py`: `execute_pipeline` has no production caller, although `src/superclaude/cli/pipeline/gates.py:43` still calls it a "live caller".
- `src/superclaude/cli/pipeline/fmea_classifier.py`: used only by a chain with no production caller.
- `src/superclaude/cli/pipeline/validation_text.py`: no importer anywhere, tests included. Strongest delete candidate of its batch; not DELETE because there is no successor and git history could not be read.
- `src/superclaude/cli/pipeline/models.py`: keep the file; its `cosmetic_remediator` field is never given a value by any code, and its only reader has no production caller.
- `src/superclaude/cli/pipeline/process.py`: keep the file (heavily used); its three lifecycle hooks are never supplied by production code.
- `src/superclaude/cli/observe/decision_adapter.py`: imported only by its own test; the owner confirms whether the dashboard of issue 989 is still planned.
- `src/superclaude/cli/prompt_policy.py`: imported only by its own test.
- `src/superclaude/cli/recommend/models.py`: a data class nobody uses; the commands keep their own default paths.
- `src/superclaude/cli/review/decide/eval/canary.py`: can be run only as a Python module, which no document, skill or command mentions.
- `src/superclaude/cli/review/decide/pipeline/sensitivity.py`: imported only by its own test.
- `src/superclaude/cli/vocabulary.py`: its stated consumer (`obligation_scanner.py`) no longer exists and nothing imports it.
- `src/superclaude/execution/reflection.py`, `src/superclaude/execution/self_correction.py`: loaded on every swarm import but never called and untested; remove both in one change that also trims `src/superclaude/execution/__init__.py`.
- `src/superclaude/cli/eval/claude_process.py`: production never constructs the adapter; `src/superclaude/cli/eval/commands.py:1392-1411` returns a do-nothing executor instead.
- `src/superclaude/cli/eval/commands.py`: the file must stay, but three statements in it are wrong or describe unbuilt parts. The most serious: `eval run` uses a do-nothing executor and an empty list of checks, so a spec that is not skipped returns PASS without starting `claude` and without checking anything (the code warns about this at lines 1891-1895).
- `src/superclaude/cli/eval/pty/CHECKLIST.md`: describes a copied third-party library, a LICENSE file and a test that are not in the folder; two review dates have passed with status still "Scheduled".

### Theme 5: Plugin copies that differ from their source and that nothing reads (15)

One decision: retire or refresh the folders `plugins/superclaude/core/`, `plugins/superclaude/mcp/`, `plugins/superclaude/modes/` and `plugins/superclaude/examples/`. The only build that would ship the plugin copy is broken (see Broken References). Retiring a file needs edits to the plugin file list in `tests/unit/test_cli_install.py` and to the list of known differences, `docs/testing/release/plugin-drift.md`.

- `plugins/superclaude/agents/deep-research.md`: known, test-recorded difference from the source agent.
- `plugins/superclaude/core/BUSINESS_PANEL_EXAMPLES.md`, `plugins/superclaude/core/BUSINESS_SYMBOLS.md`: drifted copies that no installer, build or primitive reads.
- `plugins/superclaude/core/RESEARCH_CONFIG.md`: drifted copy that also fails its one reference from inside the plugin.
- `plugins/superclaude/examples/deep_research_workflows.md`: drifted copy with no reader.
- `plugins/superclaude/hooks/scripts/freshness-file-changed.sh`: a script that is registered nowhere, and whose plugin copy has also drifted from the source.
- `plugins/superclaude/mcp/MCP_Context7.md`, `plugins/superclaude/mcp/MCP_Morphllm.md`, `plugins/superclaude/mcp/MCP_Playwright.md`: drifted copies that recommend tool servers ("Sequential", "Magic") the installer does not offer.
- `plugins/superclaude/mcp/MCP_Tavily.md`: drifted copy that lacks the pinned version and depth-profile text of the source.
- `plugins/superclaude/modes/MODE_Business_Panel.md`, `plugins/superclaude/modes/MODE_DeepResearch.md`, `plugins/superclaude/modes/MODE_Orchestration.md`: drifted copies that name servers the installer no longer offers.
- `plugins/superclaude/modes/MODE_Task_Management.md`: drifted copy; refresh from the source or retire the folder.
- `plugins/superclaude/scripts/clean_command_names.py`: cannot find its root in any layout this repository produces.

### Theme 6: Shipped content under `src/superclaude/` that nothing loads or that is out of date (20)

- `src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md`: installed to every user but never referenced, and it documents nine options the business-panel command does not have.
- `src/superclaude/core/BUSINESS_SYMBOLS.md`: installed but never loaded; its settings block is read by no code.
- `src/superclaude/examples/deep_research_workflows.md`: most examples use options the research command does not have.
- `src/superclaude/examples/release-spec-template.md`: two shipped commands read it through a source-tree path that exists only in this repository; a second, different copy exists under `src/superclaude/templates/documents/`.
- `src/superclaude/examples/tdd_template.md`: an unreferenced second copy of an installed template, with drifted content.
- `src/superclaude/hooks/README.md`: states the opposite of the project rule (it calls `plugins/` the place to edit).
- `src/superclaude/hooks/scripts/freshness-file-changed.sh`: shipped to every user but registered nowhere; its own header says it waits for a "v1.5" rework.
- `src/superclaude/mcp/MCP_Airis-Agent.md`, `src/superclaude/mcp/MCP_Mindbase.md`: unloaded descriptions of servers the installer does not list (it lists both among servers to disable).
- `src/superclaude/mcp/MCP_Auggie.md`, `src/superclaude/mcp/MCP_Morphllm.md`: the content is current but sits where nothing reads it.
- `src/superclaude/mcp/configs/airis-agent.json`, `src/superclaude/mcp/configs/mindbase.json`: templates that call themselves deprecated and that nothing loads; each is pinned by one file-list entry in `tests/unit/test_cli_install.py`.
- `src/superclaude/mcp/configs/auggie.json`: an unloaded second copy of settings that live in `src/superclaude/cli/install_mcp.py`.
- `src/superclaude/mcp/configs/context7.json`: no loader, and its command disagrees with the installer's table.
- `src/superclaude/modes/MODE_Task_Management.md`: names a removed server ("Magic MCP") and a tool named "MultiEdit".
- `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md`: describes commands, hooks and files that do not exist here, and says it is auto-loaded while the installer reports "never auto-loaded".
- `src/superclaude/rules/core/agent_discipline_hook.md`: the name says "hook" but no hook reads it; its content is now carried by the output style.
- `src/superclaude/scripts/README.md`: says the plugin folder is the place to edit and speaks of version 5.0 in the future tense.
- `src/superclaude/scripts/clean_command_names.py`: a one-time utility for an older plugin layout; it stops with an error today. Decide with its plugin twin in theme 5.

### Theme 7: Empty package marker files in skill folders (8)

One decision for the group: remove all eight (and the plugin copy of the first) in one change that also edits the file lists in `tests/unit/test_cli_install.py`. The batch calls these `__init__.py` files dead package markers; they are also shipped into users' skill folders.

- `src/superclaude/skills/confidence-check/__init__.py`, `src/superclaude/skills/sc-adversarial-protocol/__init__.py`, `src/superclaude/skills/sc-cleanup-audit-protocol/__init__.py`, `src/superclaude/skills/sc-cli-eval-protocol/__init__.py`, `src/superclaude/skills/sc-reflect-protocol/__init__.py`, `src/superclaude/skills/sc-release-split-protocol/__init__.py`, `src/superclaude/skills/sc-task-protocol/__init__.py`, `src/superclaude/skills/sc-validate-tests-protocol/__init__.py`: package markers that nothing needs.

### Theme 8: Commands and skills that are only half connected (6)

- `src/superclaude/commands/validate-tests.md`: its default target folder `tests/sc-task/` and its example file do not exist, and nothing in the repository supports its test counts.
- `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`: describes seven input files and a config file that do not exist, and offers a "save report" option although its allowed tools cannot write. The owner decides between restoring a test suite and retiring the command and skill together.
- `src/superclaude/skills/sc-bare-review/SKILL.md`: says five commands invoke it; none of them does, and one (`/sc:code-review`) does not exist.
- `src/superclaude/skills/sc-bare-review/refs/templates/bare-review-output.md`: a reference document nothing reads, with one false claim on line 8.
- `src/superclaude/skills/sc-reflect-protocol/refs/cost-profile.yaml`: keep the file; it says a make target regenerates it, but the target only prints a reminder.
- `src/superclaude/skills/sc-auggie-review-protocol/evals/evals.json`: evaluation input inside a distributable skill, against the project rule that such material lives under `.dev/eval-workspaces/<skill>/`; it also hardcodes an old workspace path.

### Theme 9: Unused or outdated templates (41)

Every file under `src/superclaude/templates/` is copied to every user by folder and is pinned by name in `tests/unit/test_cli_install.py:297-342`, so each removal needs its line removed there.

Document templates (7):

- `src/superclaude/templates/documents/GFxAI_Master_Documentation_Template.md`: product-specific content inside a general framework's installed templates.
- `src/superclaude/templates/documents/agent_template_analysis.md`, `src/superclaude/templates/documents/agent_template_worker.md`: each says on its own line 4 that no agent follows it today.
- `src/superclaude/templates/documents/release-spec-template.md`: one of two drifted copies; the command reads the other one, which is not installed.
- `src/superclaude/templates/documents/tdd_template.md`: one of two drifted copies with no stated owner.
- `src/superclaude/templates/documents/roadmap_template.md`: describes a removed flow, and its frontmatter is corrupted (emoji codes that lost their backslashes).
- `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md`: describes another product's document tree and cannot be followed here.

The folder `src/superclaude/templates/modularization-template-review/` (28): one owner decision for the whole folder. Its named consumers (the `task-builder` and `task` skills, the team-lead agent, a `persona-agent` skill) do not exist; `task-builder` was removed in 6.1.0. `docs/releases/v6.1.0.md:152` already says the templates "still describe the task-file flow". Removing the folder also touches fixture rows in `tests/skills/fixtures/review_severity_cap_edits.yaml`.

- `src/superclaude/templates/modularization-template-review/INDEX.md`: describes storage paths, consumers and neighbour files that do not exist.
- `src/superclaude/templates/modularization-template-review/analyst-completeness_report_template.md`, `src/superclaude/templates/modularization-template-review/analyst-coverage-matrix_template.md`, `src/superclaude/templates/modularization-template-review/analyst-cross-validation_report_template.md`, `src/superclaude/templates/modularization-template-review/analyst-synthesis-review_report_template.md`: the only consumer, `task-builder`, does not exist.
- `src/superclaude/templates/modularization-template-review/analyst-gap-analysis_template.md`: same missing consumer, and its line 22 citation is wrong.
- `src/superclaude/templates/modularization-template-review/claim-evidence-matrix_template.md`, `src/superclaude/templates/modularization-template-review/qa-acceptance-methodology-audit_template.md`: consumers and schema files of a `persona-agent` skill are missing; the batch asks whether these belong to another repository.
- `src/superclaude/templates/modularization-template-review/codebase-research_template.md`, `src/superclaude/templates/modularization-template-review/qa-qualitative-operational_report_template.md`, `src/superclaude/templates/modularization-template-review/qa-qualitative-sufficiency_report_template.md`, `src/superclaude/templates/modularization-template-review/qa-research-depth_report_template.md`, `src/superclaude/templates/modularization-template-review/qa-research-evidence_report_template.md`: written for steps of the missing `task-builder` skill.
- `src/superclaude/templates/modularization-template-review/pipeline-complete_report_template.md`, `src/superclaude/templates/modularization-template-review/track-scope-map_template.md`: by their own text they document the output of the removed team-lead agent. Strongest removal candidates of the folder; held at FLAG only because the install test pins them.
- `src/superclaude/templates/modularization-template-review/qa-consolidated-findings_template.md`, `src/superclaude/templates/modularization-template-review/qa-cross-source-contradictions_template.md`, `src/superclaude/templates/modularization-template-review/qa-inventory_report_template.md`: written for a `/task` skill that does not exist.
- `src/superclaude/templates/modularization-template-review/qa-fix-summary_template.md`: written for the `rf-qa` and `rf-qa-qualitative` agents, which never name a template.
- `src/superclaude/templates/modularization-template-review/qa-lens_report_template.md`: two of its four "confirmed" consumers do not exist and the other two never name a template. The batch calls it the one template worth connecting first if the set is kept.
- `src/superclaude/templates/modularization-template-review/qa-research-gap_report_template.md`, `src/superclaude/templates/modularization-template-review/qa-task-research-alignment_report_template.md`, `src/superclaude/templates/modularization-template-review/qa-task-validation-b2_report_template.md`, `src/superclaude/templates/modularization-template-review/qa-task-validation-structure_report_template.md`, `src/superclaude/templates/modularization-template-review/research-notes_template.md`, `src/superclaude/templates/modularization-template-review/web-research_template.md`: the consumer skill was removed in 6.1.0, yet the files still ship to every user.
- `src/superclaude/templates/modularization-template-review/qa-source-fidelity_template.md`: cites a `/task` skill file that does not exist.
- `src/superclaude/templates/modularization-template-review/synthetic-dnsp-finding.contract`: claims to be a byte-exact copy of a source file that no longer exists. Unlike its siblings, its subject (the rf-qa agents) is still in use, so decide where it lives before the folder goes.

Workflow templates (6):

- `src/superclaude/templates/workflow/03_component_authoring_template.md`: describes a component system ("IronFlow" registry) that is not in this repository.
- `src/superclaude/templates/workflow/03_project_plan_template.md`, `src/superclaude/templates/workflow/04_feature_brief_template.md`, `src/superclaude/templates/workflow/06_architecture_proposal_template.md`: serve a `/rf:project` pipeline that has no command or skill here.
- `src/superclaude/templates/workflow/05_prd_template.md`: same missing pipeline, and a possible duplicate of `src/superclaude/templates/documents/prd_template.md`.
- `src/superclaude/templates/workflow/99_mdtm_template_generic_task_old.md`: superseded and named "old", yet still installed for every user; two tests name it by exact path.

### Theme 10: `docs/memory/`: old notes and per-worktree review notes (26)

Old notes and data (5):

- `docs/memory/last_session.md`: describes a test folder (`tests/pm_agent/`) that does not exist and tells the reader to run commands the project forbids.
- `docs/memory/next_actions.md`: false or expired claims (missing test folder, missing `pytest.ini`, no compose file); its timeline ended over a year ago.
- `docs/memory/patterns_learned.jsonl`: its single record is no longer true and nothing reads the file. Not DELETE because `docs/memory/README.md` names it and says to keep it.
- `docs/memory/token_efficiency_validation.md`: the batch says the report describes things that do not exist (it cites line ranges and research files that are missing).
- `docs/memory/workflow_metrics.jsonl`: the batch says the file breaks the only two scripts that read it, and proposes putting its record on one line so it is valid. Decide the file, the two scripts (theme 13) and `docs/memory/WORKFLOW_METRICS_SCHEMA.md` together.

Per-worktree notes written by `/sc:reflect` (21): one cause and one decision. The reflect skill names its note file after the working folder, and worktree folders are named per issue, so every finished worktree leaves a file that nothing reads again. The 90-day trim runs only when the same folder writes again (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:611`), and the skill says only the user removes these files (`SKILL.md:616`), which is why none is DELETE. No folder with any of these names exists on this machine; other machines were not checked.

- `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-P1.md`, `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-P2.md`, `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-Specs.md`, `docs/memory/reflect/deviation-patterns-WorkerContractFollowups.md`, `docs/memory/reflect/deviation-patterns-issue-1078-fu.md`, `docs/memory/reflect/deviation-patterns-issue-1273.md`, `docs/memory/reflect/deviation-patterns-issue-1319.md`, `docs/memory/reflect/deviation-patterns-issue-326-git-pm-workflows.md`, `docs/memory/reflect/deviation-patterns-issue-331-github-issue-watcher.md`, `docs/memory/reflect/deviation-patterns-issue-339-orchestrator-mode.md`, `docs/memory/reflect/deviation-patterns-issue-394-launch-level-hook.md`, `docs/memory/reflect/deviation-patterns-issue-438.md`, `docs/memory/reflect/deviation-patterns-issue-774.md`: no worktree folder of that name on this machine.
- `docs/memory/reflect/deviation-patterns-brainstorm-reflect-panel.md`: orphaned, and its format has drifted (no title line, entries out of date order, most without a date), which makes the trim rule ambiguous for it.
- `docs/memory/reflect/deviation-patterns-fix-flaky-parallel-thread-test.md`: orphaned; its name is misleading because the content is about a different plan (the worktree name was reused).
- `docs/memory/reflect/deviation-patterns-issue-1062.md`: orphaned, and its line 9 points at a review report that is not in this checkout.
- `docs/memory/reflect/deviation-patterns-issue-1105.md`: orphaned; its content is still accurate against the code.
- `docs/memory/reflect/deviation-patterns-issue-305-pr-submit-conflicts.md`: orphaned, and its name uses the old long worktree form, so a new worktree for the issue would not read it.
- `docs/memory/reflect/deviation-patterns-issue-315-ccsession-name-prompt.md`: orphaned; the function it discusses still exists.
- `docs/memory/reflect/deviation-patterns-issue-610.md`: orphaned, and the review report it points to is missing.
- `docs/memory/reflect/deviation-patterns-issue-618.md`: no folder on this machine, but the notes are 3 days old; check whether the issue is still open and has a worktree elsewhere before touching it.

### Theme 11: Other stale documents (19)

- `docs/agents/pm-agent-guide.md`: line 5 points at a path that does not exist, and three "auto" claims need fixing; the agent file already holds the content.
- `docs/designs/prd-spec-flag.md`: describes a `prd` command line that does not exist.
- `docs/designs/spec-panel-review-loop.md`: the design shipped, but its status line says nothing was built, and it names two files that no longer exist.
- `docs/designs/surgical-remediation.md`: the design shipped and was then changed by issue 1319, but only one line was updated.
- `docs/dev/migration-skill.md`: the migration is over, but the document speaks in the present tense about shell scripts that are gone.
- `docs/developer-guide/git-standards-protocols.md`: documents another project's process; both indexes say not to follow it, and six of its link targets do not exist. Not DELETE because no single successor covers the same sections.
- `docs/generated/contributor-knowledge-base/README.md`, `docs/generated/contributor-knowledge-base/architecture-guide.md`, `docs/generated/contributor-knowledge-base/cli-api-inventory.md`, `docs/generated/contributor-knowledge-base/components-guide.md`, `docs/generated/contributor-knowledge-base/contributor-workflow.md`, `docs/generated/contributor-knowledge-base/repository-overview.md`, `docs/generated/contributor-knowledge-base/visual-architecture-summary.md`: a generated bundle of an older tree that was never regenerated (the inventory omits 15 of 17 subpackages; the workflow page gives a setup command the Makefile does not have). Decide the seven as one set: regenerate or delete.
- `docs/guides/RELEASE-GUIDE-INSTRUCTIONS.md`: its naming rule and its own examples disagree, and no file in the folder follows the rule.
- `docs/guides/RELEASE-GUIDE-TEMPLATE.md`: stands or falls with the instructions file.
- `docs/mcp/mcp-optional-design.md`: the install paragraph is current, but lines 57-120 describe folders that do not exist and behaviour the agent definition denies; some headings are in Japanese.
- `docs/reference/pm-agent-autonomous-reflection.md`: describes sections that no longer exist and is indexed as current.
- `docs/releases/v6.3.0.md`: published notes for a release that never happened (`docs/releases/v6.4.0.md` carries the content); confirm that no `v6.3.0` tag exists first.
- `docs/swarm/post-release-metrics.md`: an orphaned handoff document with unfilled placeholders and two dead source citations.

### Theme 12: Old release test records (7)

The repository keeps old release test folders on purpose as history (`docs/testing/v6.4.0/README.md:5`, `docs/testing/release/README.md:90`), which is why most files of these folders are KEEP. These seven are the ones where a person has something to decide.

- `docs/testing/v5.0.0/README.md`: needs a banner saying the folder is the 5.0.0 record and that four of its guides describe commands removed since.
- `docs/testing/v5.0.0/impact-validation/leandro.md`, `docs/testing/v5.0.0/impact-validation/william.md`: dated task briefs for one person each, not test guides; move them to the record folder of issue 354 or delete them once that issue is confirmed closed.
- `docs/testing/v5.0.0/user/D04-session-memory.md`: describes commands (`save`, `load`) that do not exist.
- `docs/testing/v5.0.0/user/D10-sprint.md`: describes a command group that does not exist.
- `docs/testing/v5.0.0/user/D11-roadmap-tasklist.md`: describes two command groups that do not exist; decide with D10.
- `docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt`: a 4,420-line generated log whose only unique content is its last 15 lines. The open point is whether the owner's rule on long generated records reaches back to release records that are already committed.

### Theme 13: Scripts that are unused, broken or one-time (5)

- `repro/boundary_fork_repro.py`: reproduces a bug that is still live at `src/superclaude/cli/pipeline/process.py:213`; apply the fix and delete the file, or file an issue that links it. Its line citations are out of date.
- `scripts/ab_test_workflows.py`: analyses a data file that nothing writes.
- `scripts/analyze_workflow_metrics.py`: its `--task-type` option is parsed and advertised but never used, and its input file has no writer. Decide with `scripts/ab_test_workflows.py`.
- `scripts/build_superclaude_plugin.py`: opens three files in `plugins/superclaude/manifest/`, a folder that does not exist, so it stops at line 22; `Makefile:607-608` already says its targets are broken.
- `scripts/reflect_consumer_inventory.py`: its default output folder does not exist in this checkout, so a plain run writes into the current directory.

### Theme 14: Test fixtures and records that no test reads (19)

- `tests/audit/fixtures/syntax_error.py`: unused fixture; `pyproject.toml:176` claims it serves tests, and the suite could not be run to check.
- `tests/audit/fixtures/unwired_callable.py`: unused fixture; delete with `tests/audit/fixtures/consumer.py` (a DELETE above) or load both from a test.
- `tests/audit/fixtures/valid_registry.py`: unused duplicate of test data written inline.
- `tests/pr_submit/fixtures/rereview-then-decline.json`: unused fixture duplicated by an inline test.
- `tests/pr_submit/fixtures/review-clean.json`, `tests/pr_submit/fixtures/review-interleaved.json`, `tests/pr_submit/fixtures/review-non-augment.json`, `tests/pr_submit/fixtures/review-with-findings.json`: the planned swap from inline data to these files never happened; connect them or delete the four with the "Phase 10" comments.
- `tests/review/grader_eval/studies/grader-eval-1438-2/raw-records.md`: says its raw files are in a worktree that could not be found on this machine.
- `tests/swarm/fixtures/bare_review_v1/golden/all-success/return-contract.yaml`, `tests/swarm/fixtures/bare_review_v1/golden/partial-with-timeout/return-contract.yaml`, `tests/swarm/fixtures/bare_review_v1/golden/salvage-promoted/return-contract.yaml`: reference files that nothing reads and nothing can regenerate; one decision for the three.
- `tests/sweep/fixtures/captured-tab-map-1.json`, `tests/sweep/fixtures/captured-tab-map-2.json`, `tests/sweep/fixtures/captured-tab-map-3.json`, `tests/sweep/fixtures/captured-tab-map-4.json`, `tests/sweep/fixtures/captured-tab-map-5.json`: unread fixtures; add one small test that pins the join their notes describe, or delete the five with their rows in the fixture folder's `SOURCES.md`.
- `tests/sweep/fixtures/captured-worktree-current.json`, `tests/sweep/fixtures/captured-worktree-list.json`: unread fixtures that also carry the old project id; decide the two together.

### Theme 15: Tests and test helpers whose target is gone or that sit in the wrong place (23)

- `tests/audit-trail/__init__.py`, `tests/audit-trail/audit_writer.py`, `tests/audit-trail/conftest.py`, `tests/audit-trail/test_audit_writer.py`: a four-file island. The helper was built so other tests could record audit lines, but only its own self-test uses it. Decide the four together (`tests/ci_support/timings.json:120` holds an entry for the set).
- `tests/audit/test_evidence_bound_tb_add_8.py`: its docstring cites a removed skill file and a moved line; the rule it models still ships, so the test is not dead.
- `tests/audit/test_execution_context_full.py`, `tests/audit/test_execution_context_minimal_buildrequest.py`, `tests/audit/test_execution_context_no_file_paths.py`: tests that only read their own fixtures; the producer (the task-builder skill) was removed in 6.1.0.
- `tests/audit/test_hidden_input_guard.py`: no longer guards any shipped file.
- `tests/audit/test_inherited_verdict_freshness_inv_002.py`: models a procedure of the removed task-builder skill.
- `tests/audit/test_monotonicity_halt_F_5_5_5.py`, `tests/audit/test_regression_halt_pass1_fail2.py`: test a tests-only model of a removed rule; the promised check against shipped text is missing. Decide both with their shared helper.
- `tests/cli/eval/test_validation_commands.py`: the test is live, but the document it guards (`docs/eval/validation-commands.md`) has five dead links and a setup command that does not exist.
- `tests/skills/test_implement_severity_replay.py`: a test that tests only itself.
- `tests/skills/test_issue_jev_forms.py`, `tests/skills/test_issue_jev_forms_equal_terms.py`, `tests/skills/test_issue_jev_forms_run.py`, `tests/skills/test_issue_jev_forms_score.py`: tests in the shipped suite that cover one-time research code under `.dev/` for issue 1731; one decision for the four.
- `tests/skills/test_issue_research_jev.py`, `tests/skills/test_issue_research_runner.py`: the same, for issue 1104; one unit.
- `tests/swarm/test_bare_review_golden_regen.py`: the script it loads (`src/superclaude/skills/sc-bare-review/scripts/t2_normalize.py`) no longer exists, so the test fails at its own assert when it is switched on.
- `tests/troubleshoot/backtest/conftest.py`: the whole file is two unused fixtures.
- `tests/troubleshoot/e2e-backtest-scenarios.md`: says the replay tests are deferred and not collected, but they exist and run; the scenario text itself is still accurate.

---

## KEEP Findings (counts per top-level folder)

| Top-level folder | KEEP count | What they are |
|---|---|---|
| `docs/` | 83 | 61 old release test records under `docs/testing/` kept as history under the written retention rule, 11 dated design records under `docs/designs/`, 9 files under `docs/memory/` that are recent or already marked historical, 1 under `docs/mcp/`, 1 under `docs/reference/` |
| `plugins/` | 17 | package marker files and plugin copies that match their source and are pinned by a test |
| `scripts/` | 2 | `scripts/merged_pr_log.py`, `scripts/worktree_cleanup.py` |
| `src/` | 28 | live modules whose optional pass-in functions were traced, two eval case lists, two mode files, two templates |
| `tests/` | 23 | live tests, test helpers and deliberate study records |
| **Total** | **153** | |

Corrections to Pass 1 doubts that led to KEEP: `plugins/` is inside the wheel (`pyproject.toml:75-82`), so its marker files are shipped and pinned; `plugins/superclaude/modes/MODE_Introspection.md` is read by two tests; `docs/testing/v6.4.0/c-e2e-run.sh` is cited by `docs/testing/v6.4.1/c-e2e-run.sh:3`; `tests/swarm/test_t2_env_contract.py` is not a duplicate (about half its tests are unique).

---

## Broken References Found

The 19 batch reports list 130 broken references. Four are repeats of the same referrer and target in a second or third batch (the plugin build's missing folder in batches 01, 08 and 09; the missing normalize script in batches 18 and 19; the `parent_doc` line of the review templates in batches 15 and 16), which leaves 126. They are grouped below by where the referring file lives. "Also" lists further lines with the same fault.

### Root files

| Referrer | Points to | What is wrong |
|---|---|---|
| `POST-REFLECT-TASK.md:28` (also 106-113, 147, 157) | `.dev/tasks/to-do/TASK-RF-reflect-reviewer-guard-20260622-200400/reflect/pre/REPORT.md` | the task folder has no files |
| `POST-REFLECT-TASK.md:18` (also 34, 119) | `.dev/reflect-hardening/BUILD_REQUEST-reflect-reviewer-guard-2026-06-22.md` | missing |
| `SECURITY.md:735` (also 773) | `docs/Reference/quick-start-practices.md` | no such file in any letter case |
| `SECURITY.md:774` (also 775, 776, 780, 781, 787, 794) | `docs/Developer-Guide/`, `docs/User-Guide/`, `docs/Reference/` | wrong capital letters; the folders are lower case |
| `package.json:6` | `bin/install.js` | `bin/` holds no files |
| `package.json:7` (also 12) | `bin/update.js` | same missing folder |
| `NOTICE:21` | `src/superclaude/cli/eval/pty/LICENSE` | absent; the notice says the licence is kept there |

### Root `agents/` and `commands/`

| Referrer | Points to | What is wrong |
|---|---|---|
| `agents/sc-socratic-mentor.md:157` (also 266-268) | `/sc:socratic-clean-code`, `/sc:socratic-patterns`, `/sc:socratic` | no such commands |
| `agents/sc-repo-index.md:28` | "the automated index task" | its command `/sc:index-repo` was removed in 6.0.0 |
| `agents/sc-README.md:7` | `deep-research.md`, `repo-index.md`, `self-review.md` | the folder's files are named `sc-*.md` |
| `commands/sc-help.md:35` | `/sc:sc:estimate` | no such command file |
| `commands/sc-help.md:40` | `/sc:sc:select-tool` | no such command file |
| `commands/sc-recommend.md:145` | `/sc:sc:scan` | no such command file |
| `commands/sc-recommend.md:186` | `/sc:sc:refactor` | no such command file |
| `commands/sc-recommend.md:400` | `/sc:sc:migrate` | no such command file |
| `commands/sc-recommend.md:489` | `/sc:sc:deploy` | no such command file |
| `commands/sc-spec-panel.md:351` | `/sc:sc:code-to-spec` | no such command file |

Wrong statements in the same files, not counted as missing paths: every `/sc:sc:` and `/sc:sc:sc:` name in the 20 root command files names a command that does not exist; `commands/sc-agent.md:1` lacks the opening `---`; `docs/designs/spec-panel-review-loop.md:38` and `:157` cite `commands/sc-help.md:91`, but the row is at line 87.

### Scripts and plugin files

| Referrer | Points to | What is wrong |
|---|---|---|
| `scripts/build_superclaude_plugin.py:18` (also 22, 84, 89) | `plugins/superclaude/manifest/` (`metadata.json`, `plugin.template.json`, `marketplace.template.json`) | the folder is absent, so `make build-plugin` cannot run (reported in batches 01, 08, 09) |
| `scripts/cleanup.sh:99` | `scripts/validate_pypi_ready.py` | does not exist |
| `scripts/reflect_consumer_inventory.py:109` | `.dev/tasks/to-do/TASK-WF-implementStages0-20261111-202912` | default output folder is absent |
| `plugins/superclaude/scripts/clean_command_names.py:38` | `plugin.json` in `plugins/superclaude/`, `plugins/` or the root | none exists (only `.claude-plugin/plugin.json`), so the script exits with an error |
| `src/superclaude/scripts/clean_command_names.py:38` | `plugin.json` in `src/superclaude`, `src` or the root | same fault in the source twin |
| `repro/boundary_fork_repro.py:4` | `src/superclaude/cli/pipeline/process.py:190` | stale line number; the line is now 213 |
| `plugins/superclaude/commands/research.md:93` | section "Depth Profiles" of `plugins/superclaude/core/RESEARCH_CONFIG.md` | the plugin copy has no such section |

### Documents under `docs/`

| Referrer | Points to | What is wrong |
|---|---|---|
| `docs/agents/pm-agent-guide.md:5` | `superclaude/agents/pm-agent.md` | the real path is `src/superclaude/agents/pm-agent.md` |
| `docs/designs/prd-spec-flag.md:5` | `src/superclaude/cli/prd/` | the package does not exist |
| `docs/designs/spec-panel-review-loop.md:39` (also 85, 119) | `docs/guides/prd-skill-release-guide.md` | missing |
| `docs/designs/spec-panel-review-loop.md:39` (also 85, 119) | `docs/guides/tdd-skill-release-guide.md` | missing |
| `docs/dev/migration-skill.md:38` | `src/superclaude/skills/sc-bare-review/scripts/*.sh` | the skill folder has no `scripts/` |
| `docs/developer-guide/git-standards-protocols.md:52` (also 876, 887) | `docs/10_development_process.md` | missing |
| `docs/developer-guide/git-standards-protocols.md:877` (also 888) | `docs/11_testing_qa.md` | missing |
| `docs/developer-guide/git-standards-protocols.md:878` (also 889) | `docs/12_deployment_ops.md` | missing |
| `docs/developer-guide/git-standards-protocols.md:277` (also 306, 879, 890) | `docs/developer-guide/development-methodology.md` | missing |
| `docs/developer-guide/git-standards-protocols.md:281` (also 306, 331, 502, 697, 880, 891) | `docs/developer-guide/testing-strategy.md` | missing |
| `docs/developer-guide/git-standards-protocols.md:881` (also 892) | `docs/developer-guide/cicd-pipeline.md` | missing |
| `docs/generated/contributor-knowledge-base/contributor-workflow.md:32` | `make dev` | no such Makefile target (the setup target is `install`) |
| `docs/mcp/mcp-optional-design.md:66` (also 72, 79, 85, 108, 114, 272) | `docs/patterns/` | folder does not exist |
| `docs/mcp/mcp-optional-design.md:80` (also 86, 109, 115) | `docs/mistakes/` | folder does not exist |
| `docs/memory/last_session.md:223` (also 275) | `tests/pm_agent/` | folder does not exist |
| `docs/memory/next_actions.md:51` (also 54-60, 251) | `tests/pm_agent/` | folder does not exist |
| `docs/memory/next_actions.md:252` | `pytest.ini` | not at the repository root |
| `docs/memory/reflect/deviation-patterns-issue-1062.md:9` | `.dev/reflect/pre-designSpec-20261211174528/REPORT.md` | not in this checkout |
| `docs/memory/reflect/deviation-patterns-issue-1420.md:10` | `.dev/reflect/pre-TASK-WF-designSpec-20261222-080533-20261222081259/REPORT.md` | not in this checkout |
| `docs/memory/reflect/deviation-patterns-issue-1420.md:19` | `.dev/reflect/pre-TASK-WF-designSpecRegen1-20261222-090400-20261222090939/REPORT.md` | not in this checkout |
| `docs/memory/reflect/deviation-patterns-issue-1420.md:29` | `.dev/reflect/pre-TASK-WF-issue1420Stage2R-20261222-183103-20261222184158/REPORT.md` | not in this checkout |
| `docs/memory/reflect/deviation-patterns-issue-1420.md:37` | `.dev/reflect/pre-TASK-WF-issue1420Stage2R-20261222-192102-20261222192417/REPORT.md` | not in this checkout |
| `docs/memory/reflect/deviation-patterns-issue-1420.md:45` | `.dev/reflect/pre-TASK-WF-issue1420Stage3-20261223-034103-20261223034541/REPORT.md` | not in this checkout |
| `docs/memory/reflect/deviation-patterns-issue-1420.md:51` | `.dev/reflect/pre-TASK-WF-issue1420Stage3R-20261223-040531-20261223040759/REPORT.md` | not in this checkout |
| `docs/memory/reflect/deviation-patterns-issue-610.md:4` | `.dev/reflect/pre-issue-610-20261126032134/REPORT.md` | not in this checkout |
| `docs/swarm/post-release-metrics.md:166` | `.dev/releases/complete/MultiModelSwarm/tasklist/phase-9-tasklist.md` | missing |
| `docs/swarm/post-release-metrics.md:168` (also 15) | `.dev/releases/complete/MultiModelSwarm/merged-requirements.compressed.md` | missing |
| `docs/releases/v6.3.0.md:36` (also 122, 152) | `CHANGELOG.md` section "6.3.0" | the changelog has no such section |
| `docs/releases/v6.3.0.md:59` (also 131, 135) | git tag `v6.3.0` | never tagged per `docs/getting-started/upgrading.md:10` (the tag list was not read directly) |
| `docs/memory/token_efficiency_validation.md:35` (also 46, 54, 63) | `plugins/superclaude/commands/pm.md` lines 121-793 | the file is 112 lines |
| `docs/memory/token_efficiency_validation.md:61` (also 179) | `docs/research/llm-agent-token-efficiency-2025.md` | missing |
| `docs/reference/pm-agent-autonomous-reflection.md:56` (also 292) | `plugins/superclaude/commands/pm.md` lines 870-1016 | the file is 112 lines |
| `docs/reference/pm-agent-autonomous-reflection.md:296` and `:301` | `docs/research/llm-agent-token-efficiency-2025.md`, `docs/research/reflexion-integration-2025.md` | both missing |
| `docs/testing/master-51f0c9a1/audit.log:6` (also 16, 17; `docs/testing/master-51f0c9a1/post-release-report.md:5-6`) | absolute paths under `/home/coder/workspaces/worktrees/IronClaude/post-release-master-51f0c9a1/` | a worktree no longer on this machine (historical record) |
| `docs/eval/validation-commands.md:45` | `.dev/releases/current/cliEval/evidence/T06.11/01-targeted-pytest.log` | missing |
| `docs/eval/validation-commands.md:63` | `.dev/releases/current/cliEval/evidence/T06.11/02-make-verify-sync.log` | missing |
| `docs/eval/validation-commands.md:81` | `.dev/releases/current/cliEval/evidence/T06.11/03-eval-doctor.log` | missing |
| `docs/eval/validation-commands.md:101` | `.dev/releases/current/cliEval/evidence/T06.11/04-eval-run-E1.log` | missing |
| `docs/eval/validation-commands.md:129` | `.dev/releases/current/cliEval/artifacts/D-0114/spec.md` | missing |
| `docs/eval/validation-commands.md:175` | `make dev` | no such Makefile target |

### Old release records under `docs/testing/v5.0.0/`

These 14 were true when written and are broken against the current tree. The batches say they need no fix while the folder is kept as history.

| Referrer | Points to | What is wrong |
|---|---|---|
| `docs/testing/v5.0.0/user/D04-session-memory.md:5` | `src/superclaude/commands/save.md` | command file no longer exists |
| `docs/testing/v5.0.0/user/D04-session-memory.md:5` | `src/superclaude/commands/load.md` | command file no longer exists |
| `docs/testing/v5.0.0/user/D10-sprint.md:5` | `src/superclaude/cli/sprint/` | package removed |
| `docs/testing/v5.0.0/user/D11-roadmap-tasklist.md:5` | `src/superclaude/cli/roadmap/` | package removed |
| `docs/testing/v5.0.0/user/D11-roadmap-tasklist.md:5` | `src/superclaude/cli/tasklist/` | package removed |
| `docs/testing/v5.0.0/impact-validation/william.md:47` | `src/superclaude/cli/sprint/logging_.py` | package removed |
| `docs/testing/v5.0.0/impact-validation/william.md:48` | `src/superclaude/cli/cli_portify/commands.py` | package removed |
| `docs/testing/v5.0.0/impact-validation/william.md:52` | `src/superclaude/commands/improve.md` | command file no longer exists |
| `docs/testing/v5.0.0/impact-validation/william.md:55` | `src/superclaude/cli/roadmap/executor.py` | package removed |
| `docs/testing/v5.0.0/impact-validation/leandro.md:54` | `src/superclaude/cli/sprint/tmux.py` | package removed |
| `docs/testing/v5.0.0/impact-validation/leandro.md:55` | `src/superclaude/cli/roadmap/convergence.py` | package removed |
| `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:5` | `src/superclaude/cli/prd/` | folder removed in 6.0.0 |
| `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:5` | `src/superclaude/cli/cli_portify/` | folder removed in 6.0.0 |
| `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:5` | `src/superclaude/cli/cleanup_audit/` | folder removed in 6.0.0 |

### Code, commands, skills and rules under `src/superclaude/`

| Referrer | Points to | What is wrong |
|---|---|---|
| `src/superclaude/cli/audit/docs_audit.py:7` (also 260, 442) | `--pass-docs` flag | no such flag in the cleanup-audit command or skill |
| `src/superclaude/cli/audit/auto_config.py:19` | `.cleanup-audit.json` | the module writes it; nothing reads it |
| `src/superclaude/cli/audit/dry_run.py:1` | "dry-run mode" | the command offers no dry-run flag |
| `src/superclaude/cli/eval/pty/CHECKLIST.md:42` | `tests/cli/eval/test_pty_vendor.py` | does not exist |
| `src/superclaude/cli/eval/pty/CHECKLIST.md:84` | `src/superclaude/cli/eval/pty/LICENSE` | absent |
| `src/superclaude/cli/eval/pty/CHECKLIST.md:91` | `.dev/releases/current/cliEval/decisions.md` | not found |
| `src/superclaude/cli/vocabulary.py:4` | `obligation_scanner.py` | the named consumer module does not exist |
| `src/superclaude/commands/validate-tests.md:22` | `tests/sc-task/` | default target folder does not exist |
| `src/superclaude/commands/validate-tests.md:45` | `tests/sc-task/test_compound_phrases.yaml` | does not exist |
| `src/superclaude/commands/spec-panel.md:220` | `src/superclaude/examples/release-spec-template.md` | exists in this checkout only; `examples/` is not installed, so the path is missing in any other project |
| `src/superclaude/commands/spec-panel-stoprule.md:229` | `src/superclaude/examples/release-spec-template.md` | same |
| `src/superclaude/hooks/README.md:15` | `plugins/superclaude/hooks/` as the place to edit | the folder exists but is the copy, not the source |
| `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md:24` (also 47, 311) | `tests/sc-task/` | no such folder |
| `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md:58` (also 59-64) | `tests/sc-task/test_tier_classification.yaml` and six more YAML files | none exist |
| `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md:374` | `config/tier-keywords.yaml` | absent |
| `src/superclaude/skills/sc-bare-review/SKILL.md:21` | `/sc:code-review` | no such command |
| `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:76` | `RELEASE_MANIFEST_v2.0.0.md`, `RELEASE_NOTES_v2.0.0.md` | absent |
| `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:89` | `.claude/commands/rf/` (`task.md`, `taskbuilder.md`, `opinion.md`, `opinion_v2_deterministic.md`) | no `rf` commands exist |
| `src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:97` | `.claude/hooks/ibtask_prompt.py`, `.claude/hooks/load-context2.py` | no such hooks |
| `src/superclaude/skills/sc-auggie-review-protocol/evals/evals.json:13` (also 25, 37) | `/config/workspace/IronClaude` | hardcoded old workspace path |

Wrong statements in code, not counted as missing paths: `src/superclaude/cli/audit/wiring_gate.py:13` (contradicted by its line 1022), `src/superclaude/cli/eval/commands.py:19-21` (contradicted by its line 884), `src/superclaude/cli/eval/claude_process.py:72-73` (wrong line range). Stale line numbers only: `src/superclaude/cli/eval/suites/README.md:31`, `:40`, `:50`, `:137`, `:171`, `:173` cite positions in `src/superclaude/cli/eval/commands.py` that have moved.

### Templates under `src/superclaude/templates/` and `src/superclaude/examples/`

| Referrer | Points to | What is wrong |
|---|---|---|
| `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md:8` (also 21, 90, 91) | `Docs_product/DOCUMENTATION_CONTENT_SPEC.md`, `Docs_product/FILE_INVENTORY_STATUS.md` | the folder is not in this repository |
| `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md:96` (also 103) | `user-activation.md` | not found |
| `src/superclaude/templates/documents/roadmap_template.md:162` (also 194, 274, 298, 300) | `/task-builder`, `/roadmap` skills | removed in 6.1.0 |
| `src/superclaude/templates/documents/agent_template_worker.md:5` | `04-worker-family-extraction.md` | not under `src/` |
| `src/superclaude/templates/modularization-template-review/INDEX.md:11-15` (also 17-18, 20-37) | `.claude/templates/reports/` | folder removed (the file's own line 5 says so) |
| `src/superclaude/templates/modularization-template-review/INDEX.md:5` | `.claude/skills/skill-eval/templates/ab-report_template.md` | no `skill-eval` skill |
| `src/superclaude/templates/modularization-template-review/INDEX.md:7` (also 43) | `evals/engine/suites/` | no `evals/` folder |
| the `parent_doc` line (line 19 or 20) of the report templates in `src/superclaude/templates/modularization-template-review/` | `templates/INDEX.md` | no such file; the index is `src/superclaude/templates/modularization-template-review/INDEX.md` (batches 15 and 16) |
| `src/superclaude/templates/modularization-template-review/codebase-research_template.md:22,24`; same folder: `qa-consolidated-findings_template.md:22-23`, `qa-cross-source-contradictions_template.md:22`, `qa-qualitative-sufficiency_report_template.md:24` | `.claude/skills/task/SKILL.md`, `.claude/skills/task-builder/SKILL.md` | skills do not exist |
| `src/superclaude/templates/modularization-template-review/claim-evidence-matrix_template.md:25-26`; same folder: `qa-acceptance-methodology-audit_template.md:26` | `.claude/skills/persona-agent/templates/*.schema.md` | no `persona-agent` skill |
| `src/superclaude/templates/modularization-template-review/analyst-gap-analysis_template.md:22` | `.claude/agents/rf-qa.md:189` | the line exists but is not the table it is cited for |
| `src/superclaude/templates/modularization-template-review/qa-research-gap_report_template.md:23,26`; same folder: `qa-task-research-alignment_report_template.md:22,25`, `qa-task-validation-b2_report_template.md:23,26`, `qa-task-validation-structure_report_template.md:23,26`, `research-notes_template.md:22,24`, `web-research_template.md:22,24`, `synthetic-dnsp-finding.contract:3` | `.claude/skills/task-builder/SKILL.md` | skill removed in 6.1.0 |
| `src/superclaude/templates/modularization-template-review/qa-source-fidelity_template.md:24` | `.claude/skills/task/SKILL.md` | no `task` skill |
| `src/superclaude/templates/modularization-template-review/qa-research-gap_report_template.md:25`; same folder: `qa-task-research-alignment_report_template.md:24`, `qa-task-validation-b2_report_template.md:25`, `qa-task-validation-structure_report_template.md:25` | `.claude/templates/reports/qa-lens_report_template.md` | folder removed; the file now lives in the review folder |
| `src/superclaude/templates/modularization-template-review/track-scope-map_template.md:22` | "removed team-lead agent prompt, lines 148-155" | the source no longer exists |
| `src/superclaude/templates/workflow/03_component_authoring_template.md:108` | `ironflow/registry/registry.json` | not in the repository |
| `src/superclaude/templates/workflow/03_component_authoring_template.md:20` | `.dev/plans/RATIFICATION-component-template-20260610.md` | not found (a less certain negative: hidden folder) |
| `src/superclaude/templates/workflow/03_project_plan_template.md:4`, `src/superclaude/templates/workflow/04_feature_brief_template.md:4`, `src/superclaude/templates/workflow/05_prd_template.md:4`, `src/superclaude/templates/workflow/06_architecture_proposal_template.md:4` | `/rf:project` | no such command or skill |
| `src/superclaude/examples/tdd_template.md:1344-1345` | `prd_template.md`, `technical_reference_template.md` | neither file is in `src/superclaude/examples/` |

### Tests

| Referrer | Points to | What is wrong |
|---|---|---|
| `tests/__init__.py:7` | `tests/fixtures/` | folder does not exist |
| `tests/audit/test_evidence_bound_tb_add_8.py:12` | `src/superclaude/skills/task-builder/SKILL.md` (line 1073) | removed skill file |
| `tests/audit/test_evidence_bound_tb_add_8.py:13` | `src/superclaude/skills/task-builder/SKILL.md` (line 1826) | removed skill file |
| `tests/audit/test_evidence_bound_tb_add_8.py:11` | `src/superclaude/agents/rf-qa.md:310` | the rule is now at line 368 |
| `tests/cli/eval/test_validation_commands.py:27` | `.dev/releases/current/cliEval/evidence/T06.11` | constant points at a missing folder and is never used |
| `tests/cli/eval/test_panel_slots.py:13` | `superclaude lab` | names a command that does not exist |
| `tests/review/grader_eval/studies/grader-eval-1438-2/raw-records.md:7` (also 11) | `scores.json` "in the `issue-1438` worktree" | no folder matching `*1438*` on this machine |
| `tests/swarm/test_bare_review_golden_regen.py:57` (also to 65) | `src/superclaude/skills/sc-bare-review/scripts/t2_normalize.py` | the file is gone, so the documented regeneration command cannot succeed (reported in batches 18 and 19) |
| `tests/review/test_reflect_cluster_pairs.py:21` | `.dev/tasks/to-do/TASK-WF-implementStages0-20261111-202912/artifacts/cluster-pairs-50.csv` | missing folder; whether the test skips or fails was not checked (the file is outside the Pass 2 scope) |

---

## Wiring Findings

"Wiring" here means: a function accepts an optional piece of code that a caller may pass in, or a file holds a lookup table of functions, and the question is whether shipped code really passes something in and really calls it. Pass 1 tagged 44 files for this check. In Pass 2, 44 profiles carry a "Wiring path" field (found in batches 09, 11, 12, 13, 14, 16, 17 and 18). Result: 35 KEEP, 8 FLAG, 1 DELETE.

Named wiring problems in the batch reports:

- **Declared but never passed in by shipped code** (the batches label this UNWIRED_DECLARATION): 6 flagged files, namely `src/superclaude/cli/audit/spot_check.py`, `src/superclaude/cli/audit/tool_orchestrator.py`, `src/superclaude/cli/eval/claude_process.py`, `src/superclaude/cli/pipeline/models.py`, `src/superclaude/cli/pipeline/process.py` and the test fixture `tests/audit/fixtures/unwired_callable.py`. The same gap is noted, without a FLAG, on `src/superclaude/cli/eval/runner.py` (see the table).
- **Provider that nothing consumes** (labelled ORPHAN_PROVIDER): 3 files, namely `src/superclaude/cli/audit/wiring_analyzer.py` (FLAG; it has no Wiring path field of its own and points to the one in `tool_orchestrator.py`), `tests/audit/fixtures/broken_registry.py` (DELETE) and `tests/audit/fixtures/consumer.py` (DELETE; no Wiring path field).
- No batch report names a broken registration, a registry mismatch or a consumer of something that does not exist as a finding type.

### Files with a "Wiring path" field (44)

| File | Label | What the trace found |
|---|---|---|
| `scripts/merged_pr_log.py` | KEEP | `put` and `get`: default built in the script, tests pass a fake, called at lines 576 and 645. Complete. |
| `scripts/worktree_cleanup.py` | KEEP | four optional functions (`uid_of`, two `log`, `before_removal`): all complete. |
| `src/superclaude/cli/asks/relay.py` | KEEP | `ready`: passed at `src/superclaude/cli/asks/module.py:217`, called at `relay.py:605`. Complete. |
| `src/superclaude/cli/audit/spot_check.py` | FLAG | `reclassify_fn`: passed only by tests; the function itself is called only from tests. |
| `src/superclaude/cli/audit/tool_orchestrator.py` | FLAG | `analyzer` slot and `register_plugin`: filled only by tests; the one constructor in the package passes nothing. |
| `src/superclaude/cli/engine/contract.py` | KEEP | three checker fields are set by three production modules but never read through the field in production; production calls the checker functions directly. The field is a tested statement of the policy, not the enforcement point. |
| `src/superclaude/cli/engine/discover.py` | KEEP | `runner`: passed in production; not used inside `folder_checkouts` by design (documented in the code). |
| `src/superclaude/cli/engine/workspace.py` | KEEP | `find` and `log`: production uses the defaults, tests pass their own. Complete. |
| `src/superclaude/cli/eval/capabilities.py` | KEEP | `mcp_probe`: production passes none and falls back to a "program on PATH" check; tests pass one. |
| `src/superclaude/cli/eval/claude_process.py` | FLAG | `on_spawn`, `on_signal`, `on_exit`: no caller passes them, test or production; the adapter only forwards them. |
| `src/superclaude/cli/eval/commands.py` | FLAG (for stale text, not for wiring) | four probe chains: all complete; production always uses the default. |
| `src/superclaude/cli/eval/coverage.py` | KEEP | `matcher_filter`: passed by nobody; the default always applies. An unused extension point. |
| `src/superclaude/cli/eval/expect.py` | KEEP | `Expect.jsonl` has no production caller; tests only. The gap is on the caller side (`src/superclaude/cli/eval/commands.py:1437-1440`). |
| `src/superclaude/cli/eval/runner.py` | KEEP | `on_teardown_error`: complete. `home_factory`: passed only by tests, and guarded by a retry policy production also never passes, so retry-once is off in the real command. |
| `src/superclaude/cli/issue_pipeline/claim_status.py` | KEEP | `now`: tests only, working default. `roles_timeout_for`: passed by nobody, working fallback. |
| `src/superclaude/cli/issue_pipeline/cli.py` | KEEP | `clock_now`: tests only, working default. |
| `src/superclaude/cli/issue_watch/github.py` | KEEP | `on_fail`: passed and called in production. Complete. |
| `src/superclaude/cli/observe/commands.py` | KEEP | four optional dependencies: tests pass them; each falls back to the real implementation. |
| `src/superclaude/cli/pipeline/models.py` | FLAG | `cosmetic_remediator`: never assigned anywhere, tests included; its only reader has no production caller. |
| `src/superclaude/cli/pipeline/process.py` | FLAG | three lifecycle hooks: production only forwards them; values come from tests only. |
| `src/superclaude/cli/reflect/ensemble.py` | KEEP | `transport_for_slot` and `adversarial_score_fn`: tests only, real production defaults. |
| `src/superclaude/cli/review/grader_eval/freeze.py` | KEEP | `head`: tests only by design, git fallback in production. |
| `src/superclaude/cli/review/manifest.py` | KEEP | `commit`: tests only by design (used to simulate a crash), real default. |
| `src/superclaude/cli/swarm/dispatch.py` | KEEP | `transport_for_slot`: passed at five call sites and called. Complete. |
| `src/superclaude/cli/swarm/lenses/_validate.py` | KEEP | three checker parameters: tests only by design, production uses the defaults. |
| `src/superclaude/cli/swarm/preflight.py` | KEEP | `target_loader`: tests only by design, file-reading default. |
| `src/superclaude/cli/swarm/recipes/__init__.py` | KEEP | lookup table of six recipes: every entry maps to an imported class and the table is read by two modules. Complete. |
| `src/superclaude/cli/swarm/reduce.py` | KEEP | mode table: complete. `merge_callable`: tests only by design, real default. |
| `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py` | KEEP | `add_args`: 12 verbs pass a function, 16 leave it empty on purpose; called at lines 223-224. Complete. |
| `tests/asks/test_decision_authority.py` | KEEP | lookup table of five builders: key set pinned to the product's own list, all entries called. Complete. |
| `tests/audit/fixtures/broken_registry.py` | DELETE | a deliberately broken table; the file is never read by any test. |
| `tests/audit/fixtures/project_with_providers/handlers/__init__.py` | KEEP | marker of a fixture folder that a live test scans. |
| `tests/audit/fixtures/project_with_providers/handlers/orphan_handler.py` | KEEP | unimported on purpose; the test asserts that the gap is detected. |
| `tests/audit/fixtures/project_with_providers/handlers/used_handler.py` | KEEP | imported and called by the fixture app. Complete. |
| `tests/audit/fixtures/unwired_callable.py` | FLAG | one callback never passed, one stored and never called, both on purpose; the file itself is never loaded by a test. |
| `tests/audit/fixtures/valid_registry.py` | FLAG | table entries defined, but nothing reads the table and no test loads the file. |
| `tests/cli/eval/test_eval_lifecycle.py` | KEEP | `deploy_hooks` and `on_teardown_error`: passed by tests and consumed by the code. Complete. |
| `tests/cli/eval/test_mcp_retry_once.py` | KEEP | the test helper is complete; the source-side gap is the `home_factory` item under `src/superclaude/cli/eval/runner.py`. |
| `tests/cli/eval/test_pty_lifecycle.py` | KEEP | helper option `deploy_hooks` is never passed by any caller in the file. Harmless. |
| `tests/cli/eval/test_runner_class.py` | KEEP | same unused helper option. Harmless. |
| `tests/cli/eval/test_signal_handling.py` | KEEP | same unused helper option. Harmless. |
| `tests/issue_watch/conftest.py` | KEEP | five optional functions: each is passed by a test and called. Complete. |
| `tests/review/decide/eval/fixtures/runner_fakes.py` | KEEP | two hooks: both set and called by tests. Complete. |
| `tests/skills/api_error_coordinator_sim.py` | KEEP | `on_sweep`: passed and called. Complete. |

Pattern across these files: in several KEEP files (for example `src/superclaude/cli/review/manifest.py`, `src/superclaude/cli/swarm/preflight.py`, `src/superclaude/cli/observe/commands.py`) the optional function exists only so a test can replace a real dependency, and production always uses a working default. The batches treat that as correct design, not as a gap.

---

## Coverage Metrics

- **Files in scope**: 461 (the files Pass 1 labelled REVIEW, listed in `.claude-audit/pass1/classification.tsv`)
- **Files audited**: 461 (18 batches of 25 plus one batch of 11; every batch header reads "Files audited: N / N assigned")
- **Coverage percentage**: 100% of the flagged files
- **Files not reached**: 0. All 19 "Remaining / Not Audited" sections say none.
- **Not re-profiled, by design**: the 2984 files Pass 1 labelled KEEP and the 3 files Pass 1 labelled DELETE. Pass 2 looked only at the 461 flagged files. Whole-repository inventory: 3448 files.
- **Default exclusions applied** (`repo-inventory.sh` floor, every project): hidden paths (`.claude/`, `.dev/`, `.github/` and anything else starting with `.`), BMAD directories (`_bmad/`, `_bmad-output/`, `_planning-input/`), audit output (`.claude-audit/`).
- **Find-fallback exclusions** (non-git enumeration only): no sign in the inputs that the fallback was used.
- **Project exclusions applied**: (none), as recorded in `.claude-audit/pass1-summary.md` (the project has no SCOPE.md).
- **What "audited" means in Pass 2**: one profile per file with eight fields (what it does, nature, references, CI use, superseded by, risk notes, recommendation, verification notes), plus a ninth "Wiring path" field on 44 files. Limits stated by the batches: no shell, so no test was run, git history was not read and no file was hashed or compared byte for byte; `.dev/` was not searched for references; long files were read in part (each profile says which lines); worktrees and issue states were checked on this machine only.

---

## Cross-Agent Patterns

Systemic findings detected across multiple batches:

### Pattern 1: One decision clears a whole group

- **Observed in**: Batches 01, 02, 04, 05, 09, 10, 11, 12, 15, 16
- **Description**: most FLAG files are members of a set that needs a single owner decision: the root plugin copy set (42 files), the `src/superclaude/cli/audit/` package (40), the review template folder (28), the per-worktree reflect notes (21), the pipeline island (10 files in this pass).
- **Impact**: 141 of the 301 FLAG files sit in these five sets.
- **Recommendation**: ask one question per set, not one per file.

### Pattern 2: Files held in place only by a test's file list

- **Observed in**: Batches 01, 02, 08, 09, 13, 14, 15, 16, 17
- **Description**: otherwise unused files are named in `tests/unit/test_cli_install.py` (the package and plugin file lists), in `docs/testing/release/plugin-drift.md` (checked by `tests/skills/test_release_testing_baselines.py`), in `tests/skills/fixtures/review_severity_cap_edits.yaml`, in `tests/ci_support/timings.json`, or are scanned by folder in `tests/skills/test_issue_worker_agents.py`.
- **Impact**: this is the stated reason several strong candidates stayed FLAG and did not become DELETE (for example `src/superclaude/templates/workflow/99_mdtm_template_generic_task_old.md`, `src/superclaude/mcp/configs/mindbase.json`, `src/superclaude/templates/modularization-template-review/pipeline-complete_report_template.md`).
- **Recommendation**: every removal names the test edit that goes with it.

### Pattern 3: Text that still describes removed features

- **Observed in**: Batches 01, 03, 06, 07, 12, 14, 15, 16, 17, 19
- **Description**: files cite the task-builder skill (removed in 6.1.0), a `/rf:project` pipeline, the team-lead agent, the `sprint`, `roadmap`, `tasklist`, `prd` and `cli-portify` packages and the `/sc:index-repo` command (removed in 6.0.0).
- **Impact**: themes 4, 9, 11, 12 and 15, and most of the broken references.
- **Recommendation**: where the file is a dated record, add a "historical" banner; where it is a shipped template or a test, decide with its group.

### Pattern 4: The plugin build is broken

- **Observed in**: Batches 01, 08, 09
- **Description**: `scripts/build_superclaude_plugin.py` needs `plugins/superclaude/manifest/`, which does not exist; `Makefile:607-608` says the targets are broken. The plugin folder is still packaged into the wheel (`pyproject.toml:75-82`).
- **Impact**: `VERSION` (its only reader is that script), the 15 plugin copies of theme 5 and the script itself.
- **Recommendation**: decide first whether the plugin is still shipped.

### Pattern 5: Old release records are kept on purpose

- **Observed in**: Batches 05, 06, 07, 08
- **Description**: four written statements keep the old `docs/testing/` folders unedited as history. The batches therefore marked 61 such files KEEP, 29 of them "stale" against today's code.
- **Impact**: any later pruning must be per whole folder, and must first change the `reuse:` lines in `docs/testing/release/`, `tests/skills/test_model_alias_policy.py:378` and the transcript citations in `docs/getting-started/upgrading.md` and `docs/getting-started/installation.md`.

### Pattern 6: Tests in the suite depend on the `.dev/` folder

- **Observed in**: Batches 09, 17, 18
- **Description**: `tests/cli/eval/test_panel_slots.py` reads a design file under `.dev/designs/`; six `tests/skills/test_issue_*` files cover research code under `.dev/`; `tests/review/test_reflect_cluster_pairs.py:21` reads a `.dev/tasks/to-do/` folder that is missing.
- **Impact**: cleaning or archiving `.dev/` can break tests.

### Pattern 7: Corrections to Pass 1

- **Observed in**: Batches 01, 02, 07, 09, 19
- **Description**: `PROJECT_INDEX.md` does have a code reader (`src/superclaude/execution/reflection.py:321`), though nothing calls that code; root `agents/` and `commands/` do have a possible loading route (the root plugin manifest); `plugins/` is inside the wheel; `docs/testing/v6.4.0/c-e2e-run.sh` is cited outside its folder; `tests/swarm/test_t2_env_contract.py` is not a duplicate.

### Pattern 8: The same limits of method in every batch

- **Observed in**: all 19 batches
- **Description**: no shell tool, so no test run, no git history, no hashing, no byte comparison; `.dev/` not searched; partial reads of long files.
- **Impact**: every "nothing uses it" finding is a search result, not a test result. Several FLAG recommendations name the one test run that would settle them (for example `uv run pytest tests/audit -q` after removing the unused fixtures).

---

## Validation Results (Spot-Check)

- **Files spot-checked**: 47 of 461 (10.2%): all 6 DELETE, the 1 MOVE, 25 FLAG and 15 KEEP drawn at random. Two validators, one report each: `.claude-audit/validation/pass2-validation-1.md` (24 files) and `.claude-audit/validation/pass2-validation-2.md` (23 files); tally in `.claude-audit/validation/pass2-validation-result.md`.
- **Confirmed**: 47 (24 and 23).
- **Discrepancies found**: 0 (0%). Critical ones: 0.
- **Discrepancy details**: none.
- **Validation status**: PASS (threshold: under 20% discrepancies and no critical one).
- **Limit stated in the tally**: the validators are the same model with the same search tools and no shell. No test was run.

---

## Deduplication Notes

No file was profiled twice: `index.tsv` holds each of the 461 files exactly once. The items below are single subjects whose files or findings landed in different batches.

- **Broken plugin build**: the missing `plugins/superclaude/manifest/` folder is reported as a broken reference in Batches 01, 08 and 09. Consolidated as one entry.
- **Missing normalize script**: `tests/swarm/test_bare_review_golden_regen.py` pointing at `t2_normalize.py` is reported in Batches 18 and 19. Consolidated as one entry.
- **`parent_doc` line of the review templates**: reported in Batches 15 and 16. Consolidated as one entry.
- **Root plugin copy set**: 20 agent files in Batch 01, `agents/sc-technical-writer.md` and 20 command files in Batch 02, `skills/confidence-check/SKILL.md` in Batch 09. One subject (theme 1).
- **Audit package**: 25 modules in Batch 10, 15 in Batch 11; its unused fixtures in Batches 16 and 17. One package decision.
- **Review template folder**: 19 files in Batch 15, 9 in Batch 16. One folder decision.
- **Per-worktree reflect notes**: 14 flagged in Batch 04, 7 in Batch 05. One rule decision. The two batches disagree on the folder's total: Batch 04 says `docs/memory/reflect/` holds 39 such files, Batch 05 says 45. CONTRADICTION (`.claude-audit/pass2/batch-04.md` line 357 against `.claude-audit/pass2/batch-05.md` line 365): neither count was re-checked here; a folder listing settles it.
- **`release-spec-template.md` twins**: `src/superclaude/examples/` copy in Batch 13, `src/superclaude/templates/documents/` copy in Batch 15.
- **`tdd_template.md` twins**: `src/superclaude/examples/` copy in Batch 13, `src/superclaude/templates/documents/` copy in Batch 15.
- **`clean_command_names.py` twins**: plugin copy in Batch 09, source copy in Batch 14.
- **Unregistered freshness hook**: plugin copy in Batch 08, source copy in Batch 13.
- **Business-panel files, deep-research examples, tool-server notes and mode files**: plugin copies in Batches 08 and 09, source copies in Batches 13 and 14.
- **validate-tests command and skill**: command in Batch 13, skill file and its marker in Batch 14. Same missing folder `tests/sc-task/`.
- **Workflow metrics set**: `docs/memory/WORKFLOW_METRICS_SCHEMA.md` (KEEP) in Batch 03, `docs/memory/patterns_learned.jsonl` in Batch 04, `docs/memory/workflow_metrics.jsonl` in Batch 05, the two scripts in Batch 09.
- **Bare-review golden files**: three `return-contract.yaml` fixtures in Batch 18, the regenerator test in Batch 19.
- **Unused wiring fixtures**: `broken_registry.py` and `consumer.py` (DELETE) in Batch 16; `unwired_callable.py`, `valid_registry.py` and `syntax_error.py` (FLAG) in Batch 17. The labels differ because Batch 17 could not run the suite and `pyproject.toml:176` claims one of them is used.
- **Eval retry gap**: reported from the source side (`src/superclaude/cli/eval/runner.py`, Batch 11) and from the test side (`tests/cli/eval/test_mcp_retry_once.py`, Batch 17). One finding.
- **`make dev` does not exist**: cited by `docs/generated/contributor-knowledge-base/contributor-workflow.md:32` (Batch 03) and `docs/eval/validation-commands.md:175` (Batch 17). Two referrers, same cause.
- **Batch 17 summary line**: says KEEP 10 and FLAG 14; its profiles and the index give KEEP 11 and FLAG 13. The index is used.

---

## Quality Gate Status

| Gate | Status | Evidence |
|------|--------|---------|
| All batches complete | PASS | 19/19 batches completed; every batch header reads "Status: Complete" and "Files audited: N / N assigned" (18 x 25 + 11 = 461) |
| Required sections present | PASS | "Profiles", "Broken References Found", "Remaining / Not Audited" and "Summary" found in each of the 19 reports |
| Mandatory profiles complete | PASS | 100%: 461 profiles, and each of the eight required fields appears 461 times (461 "Verification notes" lines; 3227 = 461 x 7 lines for the other seven fields) |
| Spot-check validation | PASS | 0 discrepancies in 47 (0%), 0 critical; all 6 DELETE findings confirmed |
| Coverage threshold met | PASS | 100% (461 of 461 flagged files). The inputs give no numeric target; 100% is the maximum. |

**Overall Pass Status**: PASS

One defect of form found in the inputs, which does not change the gate: the summary line of `.claude-audit/pass2/batch-17.md` miscounts by one (see Deduplication Notes).

---

## Batch Reports Index

Agent for every batch: audit-analyzer. The Counts column is KEEP / MOVE / DELETE / FLAG, counted from the index. "Broken refs" is the number in each report's Summary line.

| Batch | Agent | Files | Counts | Broken refs | Status | Report Path |
|-------|-------|-------|--------|-------------|--------|-------------|
| 1 | audit-analyzer | 25 | 0 / 0 / 0 / 25 | 8 | Complete | `.claude-audit/pass2/batch-01.md` |
| 2 | audit-analyzer | 25 | 3 / 0 / 0 / 22 | 8 | Complete | `.claude-audit/pass2/batch-02.md` |
| 3 | audit-analyzer | 25 | 10 / 0 / 0 / 15 | 13 | Complete | `.claude-audit/pass2/batch-03.md` |
| 4 | audit-analyzer | 25 | 8 / 0 / 0 / 17 | 10 | Complete | `.claude-audit/pass2/batch-04.md` |
| 5 | audit-analyzer | 25 | 13 / 0 / 0 / 12 | 10 | Complete | `.claude-audit/pass2/batch-05.md` |
| 6 | audit-analyzer | 25 | 19 / 0 / 0 / 6 | 11 | Complete | `.claude-audit/pass2/batch-06.md` |
| 7 | audit-analyzer | 25 | 25 / 0 / 0 / 0 | 3 | Complete | `.claude-audit/pass2/batch-07.md` |
| 8 | audit-analyzer | 25 | 13 / 0 / 0 / 12 | 4 | Complete | `.claude-audit/pass2/batch-08.md` |
| 9 | audit-analyzer | 25 | 12 / 0 / 2 / 11 | 6 | Complete | `.claude-audit/pass2/batch-09.md` |
| 10 | audit-analyzer | 25 | 0 / 0 / 0 / 25 | 3 | Complete | `.claude-audit/pass2/batch-10.md` |
| 11 | audit-analyzer | 25 | 7 / 0 / 0 / 18 | 4 | Complete | `.claude-audit/pass2/batch-11.md` |
| 12 | audit-analyzer | 25 | 8 / 0 / 0 / 17 | 0 | Complete | `.claude-audit/pass2/batch-12.md` |
| 13 | audit-analyzer | 25 | 7 / 0 / 0 / 18 | 6 | Complete | `.claude-audit/pass2/batch-13.md` |
| 14 | audit-analyzer | 25 | 3 / 0 / 0 / 22 | 9 | Complete | `.claude-audit/pass2/batch-14.md` |
| 15 | audit-analyzer | 25 | 1 / 0 / 0 / 24 | 12 | Complete | `.claude-audit/pass2/batch-15.md` |
| 16 | audit-analyzer | 25 | 3 / 0 / 3 / 19 | 9 | Complete | `.claude-audit/pass2/batch-16.md` |
| 17 | audit-analyzer | 25 | 11 / 1 / 0 / 13 | 11 | Complete | `.claude-audit/pass2/batch-17.md` |
| 18 | audit-analyzer | 25 | 9 / 0 / 1 / 15 | 2 | Complete | `.claude-audit/pass2/batch-18.md` |
| 19 | audit-analyzer | 11 | 1 / 0 / 0 / 10 | 1 | Complete | `.claude-audit/pass2/batch-19.md` |
| **Total** | | **461** | **153 / 1 / 6 / 301** | **130** | | |

---

## Notes for Next Pass

### For Pass 3 (cross-file comparison)

1. **Compare the duplicate pairs the batches named** (none was compared byte for byte): the two `release-spec-template.md` files; the two `tdd_template.md` files; `src/superclaude/cli/audit/spot_check.py` against `src/superclaude/cli/audit/validation.py`; `src/superclaude/templates/workflow/05_prd_template.md` against `src/superclaude/templates/documents/prd_template.md`; `docs/mcp/mcp-integration-policy.md` against `docs/reference/mcp-server-guide.md`; `deep-research` against `deep-research-agent` in `src/superclaude/agents/`; the two same-named `bare-review-output.md` templates; each plugin copy of theme 5 against its source.
2. **Confirm the rest of the pipeline island.** Batch 12 names sibling modules outside its batch (`fmea_domains.py`, `fmea_promotion.py`, `invariant_pass.py`, `guard_*.py` and others in `src/superclaude/cli/pipeline/`) that would go with the ten flagged files, together with lines 23-58 and 91-157 of `src/superclaude/cli/pipeline/__init__.py` and the tests under `tests/pipeline/`. Those siblings are not among the 461 files of this pass and have no profile.
3. **Settle the reflect notes folder count** (39 or 45 files, see Deduplication Notes) and apply one rule to all of `docs/memory/reflect/`, the KEEP files included.
4. **Treat the workflow metrics set as one unit**: the schema document, two data files and two scripts.

### Side findings outside the 461 files (recorded by the batches, not audited here)

- `src/superclaude/commands/help.md:3,65,73,103` still say "six" process levels while the routing guide has three (Batch 07).
- `src/superclaude/agents/repo-index.md:17,34` promises an index refresh that no command performs (Batch 01).
- The source agent for the socratic mentor carries the same three dead command names as its root copy (Batch 01).
- `NOTICE:12-28` says a copied library and its licence are in `src/superclaude/cli/eval/pty/`; they are not (Batch 11).
- `src/superclaude/cli/eval/suites/README.md` cites line numbers in `src/superclaude/cli/eval/commands.py` that have moved (Batch 12).
- `tests/review/test_reflect_cluster_pairs.py:21` reads a missing `.dev/` folder; whether it skips or fails was not checked (Batch 09).
- `docs/eval/validation-commands.md` has five dead links and a setup command that does not exist (Batch 17).

### Owner decisions the batches ask for (one question per group)

1. Is the root plugin (`.claude-plugin/plugin.json` with root `agents/`, `commands/`, `skills/`) still a supported way to install? (theme 1, 42 files)
2. Is the `src/superclaude/cli/audit/` package to be connected to a command or removed with `tests/audit/`? (theme 3, 40 files)
3. Is a consumer of the pipeline analysis passes planned? (theme 4)
4. Is the plugin still shipped, and are `plugins/superclaude/core/`, `plugins/superclaude/mcp/`, `plugins/superclaude/modes/` and `plugins/superclaude/examples/` retired or refreshed? (themes 2, 5 and 13)
5. Does the "set aside for review" template folder stay installed? (theme 9, 28 files)
6. What rule removes a reflect note once its worktree is gone? (theme 10, 21 files)
7. Who is the security contact for this fork? (`SECURITY.md`)
8. Does the rule on long generated records reach back to committed release records? (`docs/testing/v6.4.1/c-e2e-transcript-run1-red.txt`)
9. Are the real executor and the check resolver of `superclaude eval run` going to be built? (`src/superclaude/cli/eval/commands.py`)
10. Is the research of issues 1104 and 1731 finished, so that its tests can leave `tests/`? (theme 15, 6 files)

### Checks that need a shell before any removal

- Run `uv run pytest tests/audit -q`, `uv run pytest tests/pr_submit -q` and `uv run pytest tests/troubleshoot/backtest/` after removing the unused fixtures named in themes 14 and 15.
- Run `orca worktree list` on every machine in use before pruning `docs/memory/reflect/`.
- Run `git tag -l v6.3.0` before deleting `docs/releases/v6.3.0.md`.
- Read `git log --follow` for `src/superclaude/cli/pipeline/validation_text.py` and `src/superclaude/cli/vocabulary.py` to confirm their callers were removed on purpose.
- Check the state of issue 354 before moving the two task briefs under `docs/testing/v5.0.0/impact-validation/`.
