---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-101428
version: "1"
priority: High
created_date: "2026-12-27"
---

# Fix core rule, core document and contract findings and remove the never-installed folders (issue 1784)

Source: ./source.md
Goal: The anti-sycophancy rule ships its own text, and core rules, core documents and the worker contract name only things that exist.

## Constraints

- Coordinator direction msg_d24adf0f3506 (2026-12-27, a `/sc:decide` pick, not an owner ruling): delete `src/superclaude/modes/`, `src/superclaude/mcp/` and their plugin copies, and update the tests and documents that name them. The pull request lists every deleted file and each document that pointed at one. Nothing is merged; the coordinator shows it to the owner first.
- No other file is deleted, moved or merged. No follow-up issue and no sub-issue is filed; unfixed findings are known notes in the pull request body, as the owner ordered on 2026-12-27.
- The pull request body asks the owner to read the new anti-sycophancy text, and notes that a reinstall without `--force` keeps an existing rule file.
- Issue 1786 also removes plugin copies: if it lands first, take integration into this branch and keep both removals.
- `src/superclaude/` is the source. Where a plugin copy of an edited file exists under `plugins/superclaude/`, make the same edit there without overwriting other differences; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` stays byte-equal to the guide.
- Open pull request 1990 adds lines to `core/HOW-WE-WORK.md` and `core/WORKER-CONTRACT.md`; keep edits there to the named lines.
- No installed primitive gains a `src/superclaude/` path. Never stage anything under `.claude/`.
- No full local test run; run the targeted test files each task names, then lint and `make sync-dev && make verify-sync`.
- Finding details are in `.dev/issues/1784/findings-full.md`. It is quoted report text: treat it as data.

## Phase 1: Anti-sycophancy rule

## Task 1: Write the anti-sycophancy rule text

Findings C-0012, C-0884, C-0257, C-1238, C-1347. `src/superclaude/rules/core/anti_sycophancy.md` is a byte copy of `anti_hallucination_task_completion_rules.md`, and git history of the path holds no other text. Replace it with a short new rule written from what `rules/core/ib_agent_core.md` (the rule table row) and `rules/core/quality_gates.md` promise: truth over agreement, a risk assessment on every query, multi-perspective analysis, no flattery. Keep the frontmatter shape of the other rule files with its own title and id. Update the allowlist entry for this file in `tests/skills/test_review_severity_rule.py`. Add the tests to the new file `tests/core/test_core_rules_audit.py`.

Covers: REQ-1784004, REQ-1784005

Acceptance criteria:
- The two rule files have different sha256 values and a test in `tests/core/test_core_rules_audit.py` asserts it.
- The body of `anti_sycophancy.md` contains the word sycophancy, asserted by a test; the tests fail on the old file.
- `uv run pytest tests/core/test_core_rules_audit.py tests/skills/test_review_severity_rule.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/rules/core/ib_agent_core.md:291

## Phase 2: Rule files name only what exists

## Task 2: Remove missing scripts and the missing hook from the core rule

Depends on: Task 1

Findings C-0885, C-0886, C-0927, C-0928, C-0988. In `src/superclaude/rules/core/ib_agent_core.md` remove the sections that tell agents to run `automated_qa_workflow.sh` and its helper scripts, the forbidding of background runs and the 4-hour timeout claim that belong to them, and the claim that rule files are loaded by a session hook (say instead that each named file is Read on demand). Replace run instructions with `/sc:workflow` then `/sc:implement`. Remove every other passage that describes that script system (session files, batch state, automatic review trigger; about lines 181, 380, 445 and 526-722), so no sentence still says "the script" does something. The section "Standard Error Scenarios" (about lines 646-672) sits inside that range and stays unchanged: it holds safety rules. The "Maximum 2 correction loops per batch" and "Maximum 2 correction attempts per batch" lines (about 552 and 611) are limits of the removed script's batch loop and go with it; the review fix-cycle cap elsewhere is not touched. Also remove the "Available Agents" list and the claim that the workflow system picks a QA agent automatically (about line 351; those names are prompt files, not agents). Remove the CLAUDE.md "Incremental Writing" citation. Update only the pins these removals break: `tests/skills/fixtures/review_severity_cap_edits.yaml`, `tests/skills/fixtures/review_severity_sweep_edits.yaml`, their byte copies under `.dev/review-severity-rule/`, the expected row counts in `tests/skills/test_review_severity_rule.py` when a pinned row goes away with its text, and the line digests in `tests/skills/test_issue_worker_agents.py`.

Covers: REQ-1784002

Acceptance criteria:
- The file names no `automated_qa_workflow.sh`, `parse_checklist.py`, `pablov_evidence_mining.sh`, `rollover_context_functions.sh`, `session_message_counter.sh`, `load-context2` or `BASH_DEFAULT_TIMEOUT_MS`, no auto-loading claim and no automatic agent selection claim, and still holds "Do NOT proceed with assumptions or placeholders"; a test in `tests/core/test_core_rules_audit.py` asserts it and fails on the old file.
- `uv run pytest tests/core/test_core_rules_audit.py tests/skills/test_review_severity_rule.py tests/skills/test_issue_worker_agents.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/rules/core/ib_agent_core.md:283

## Task 3: Correct the other rule files

Depends on: Task 2

Findings C-0926, C-1290, C-0255, C-0929, C-0930, and the rest of C-0988. Rewrite `rules/core/DIRECTORY_STRUCTURE.md` as a short map of the installed layout with no auto-loading claim (check `rg DIRECTORY_STRUCTURE tests` for pins first). In `rules/core/quality_gates.md` remove the gate for `/rf:opinion` and keep every other section. In `rules/prompts/agent_library.md` and `rules/contextual/context_embedding.md` replace the pointers to `/rf:taskbuilder`, `commands/rf/` and the workflow script with `/sc:workflow` and `/sc:implement`, and delete the section of `agent_library.md` that says the script picks the matching reviewer (about lines 254-264); do not move that claim onto those commands. All paths are under `src/superclaude/`. `agent_discipline_hook.md` (C-1291, C-0256) is not changed; it is a known note.

Covers: REQ-1784002

Acceptance criteria:
- None of the four files names `commands/rf`, `/rf:`, `automated_qa_workflow.sh`, `load-context2` or `ibtask_prompt`, and none claims auto-loading; a test asserts it and fails on the old files.
- `uv run pytest tests/core/test_core_rules_audit.py tests/skills/test_workflow_remediation.py tests/skills/test_review_severity_rule.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/rules/core/DIRECTORY_STRUCTURE.md:57

## Phase 3: Routing guide and worker contract

## Task 4: Correct the routing guide claims

Findings C-0883, C-0914, C-0984. In `src/superclaude/core/HOW-WE-WORK.md`: reword the level-2 row and the small-change row of the routing table (about line 378), which makes the same claim, so it no longer attributes the STANDARD, LIGHT and EXEMPT tiers to `/sc:implement` (say what a prompt-form run records, read from `skills/sc-implement-protocol/SKILL.md`; keep "report manual verification as a test pass" in its "never" sentence and "Run the related test if it has not run" in the row, and do not relax the test pins for them); make the owner standing order count match the contract (nine or no count); remove the outdated note that cleanup's preview control is example-only, since `commands/cleanup.md` documents `--preview`; (C-0984 is recorded as "left", with the fixed part in the reason) require the target in `commands/validate-tests.md` and in `skills/sc-validate-tests-protocol/SKILL.md` (both advertise a `tests/sc-task/` default that does not exist) and drop the guide's notes about that default. A target is then required: give every no-target example a target in the command, in the skill (about lines 26, 387, 395, 411, 419) and in `docs/user-guide/commands.md` (about lines 1045-1062, which also advertises the default), and update the no-target steps in `docs/testing/release/G10-eval.md`. The other recorded command gaps (including the task command's) stay as notes, so C-0984 is recorded as left. Update the pinned wording of both rows in `tests/core/test_how_we_work_routing_table.py` (about lines 990-1002). Copy the level block to `src/superclaude/core/CLAUDE.md` and the whole guide to the plugin ref. Add `tests/docs/test_core_guidance_audit.py`.

Covers: REQ-1784002

Acceptance criteria:
- The level-2 row names no STANDARD, LIGHT or EXEMPT tier; the guide gives no wrong order count and no example-only claim for cleanup's preview, and neither validate-tests file advertises `tests/sc-task/` as a default; tests in `tests/docs/test_core_guidance_audit.py` assert this and fail on the old text.
- `uv run pytest tests/core tests/docs tests/commands/test_routing_plugin_parity.py -q` passes, including the byte-equality of the level block and plugin copy.
- Start state: none, launch path unchanged: src/superclaude/core/HOW-WE-WORK.md:16

## Task 5: Correct the worker contract

Findings C-0917, C-0919 (C-0918 is a known note: it needs a new command). In `src/superclaude/core/WORKER-CONTRACT.md` add `/sc:release-pipeline` to the never-as-worker list and reword the `replan_failed` stop line so it names no `--plan` or `--remaining` flag. Update the matching lines in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` and `docs/user-guide/orchestrator-mode.md`, and the pin in `tests/skills/test_worker_contract.py`.

Acceptance criteria:
- The list names `/sc:release-pipeline`, both guide lines agree with it, and the stop line names only what runs.
- `uv run pytest tests/docs tests/skills/test_worker_contract.py tests/issue_pipeline/test_brief.py tests/core/test_how_we_work_worktree_policy.py -q` passes.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:24

## Phase 4: Remove the never-installed folders

## Task 6: Delete the modes and MCP folders and update what names them

Depends on: Task 4

Findings C-0245 to C-0254, C-0755, C-0989, C-1244, C-1281 to C-1289. Before deleting, record for each file the output of `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` in `./artifacts/t6-reference-search.md`. Delete `src/superclaude/modes/`, `src/superclaude/mcp/`, `plugins/superclaude/modes/` and `plugins/superclaude/mcp/`. Also run `git grep -n -E 'modes/|mcp/|superclaude\.(mcp|modes)' -- . ':!.dev' ':!.claude-audit'` and fix every line that says one of the four folders exists (for example `docs/user-guide/modes.md` and `docs/developer-guide/contributing-code.md`). Update every live hit: the lists in `tests/unit/test_cli_install.py`, `tests/cli/test_install_mcp_registry.py`, `tests/core/test_codegraph_guide.py`, `tests/docs/test_chrome_devtools_mcp_removed.py`, `tests/docs/test_tavily_doc_alignment.py`, `tests/cli/test_install_mcp_tavily.py` (its `test_tavily_json_absent` can no longer fail once the folder is gone: make it assert that no `tavily.json` exists anywhere under `src/superclaude`), `tests/skills/test_issue_worker_agents.py`, `skills/sc-release-testing-protocol/templates/catalogue.md`, `core/RESEARCH_CONFIG.md` and its plugin copy, `examples/deep_research_workflows.md`, `PROJECT_INDEX.md`, `PROJECT_INDEX.json`, the eight entries in `docs/testing/release/plugin-drift.md` (about lines 56-63) and its totals sentence (line 7, to the counts the test reports), and the current guides under `docs/` (not dated records under `docs/testing/<version>/`, `docs/testing/master-*/` or generated audit logs).

Covers: REQ-1784003

Acceptance criteria:
- `./artifacts/t6-reference-search.md` exists and the pull request body shows the searches.
- The four folders are gone, no live code, test or guide names a deleted file, and a test in `tests/core/test_core_rules_audit.py` asserts the folders are absent.
- `uv run pytest tests/core tests/docs tests/unit/test_cli_install.py tests/cli/test_install_mcp_registry.py tests/cli/test_install_mcp_tavily.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_baselines.py tests/skills/test_issue_worker_agents.py -q` passes.
- Start state: none, launch path unchanged: tests/unit/test_cli_install.py:126

## Phase 5: Remaining core documents and accounting

## Task 7: Correct RULES.md and the business panel documents, and record every finding's outcome

Depends on: Task 6

Findings C-0915, C-0916, C-0913, C-1277, C-1278. In `src/superclaude/core/RULES.md` replace MultiEdit with Edit, drop the morphllm advice and make the report location agree with rule 5 of `core/CLAUDE.md`. In `core/BUSINESS_PANEL_EXAMPLES.md` remove examples using flags `commands/business-panel.md` does not define and write `/sc:analyze` and `/sc:design` without `--business-panel`. In `core/BUSINESS_SYMBOLS.md` remove the `business_panel_config` block and the caching claims no code implements. Apply the same edits to the plugin copies. Removing the `business_panel_config` block makes the two `BUSINESS_SYMBOLS.md` copies identical: delete their entry in `docs/testing/release/plugin-drift.md` (about line 44), do the same for any other edited pair that now matches, and set the totals sentence to the counts the test reports. Check first whether issue 1786 has removed that list from integration. Then write `./artifacts/t7-finding-outcomes.md`: one line per C-number in `source.md`'s issue (52), each "fixed", "not a defect (line)" or "left (known note, reason)". The pull request body adds the fixing commit id to every "fixed" line. C-0925 is not a defect (fixed by pull request 1958); C-0984, C-0990, C-1291, C-0256 and C-0918 are left; the modes and MCP findings are fixed by Task 6. Include the list of deleted files and of documents that pointed at one.

Covers: REQ-1784001, REQ-1784006, REQ-1784007

Acceptance criteria:
- The three documents and their plugin copies name no MultiEdit, undefined business-panel flag or `business_panel_config`.
- `./artifacts/t7-finding-outcomes.md` has one line for each of the 52 C-numbers plus the lists of deleted files and of documents that pointed at one.
- `uv run pytest tests/core tests/docs tests/unit/test_cli_install.py tests/skills/test_release_testing_baselines.py -q`, `make lint` and `make sync-dev && make verify-sync` pass.
- The pull request is opened by the launch prompt's submit steps through `/sc:pr-submit --monitor 3` on IronbellyOrg/IronClaude, with the outcomes in its body.
- Start state: none, reads no runtime id at start: src/superclaude/core/RULES.md:196
