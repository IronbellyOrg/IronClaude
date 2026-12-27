---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-095155
version: "1"
priority: High
created_date: "2026-12-27"
---

# Agent and command file audit fixes, part 1 of 2

Source: ./source.md
Goal: Every audit finding that can be fixed without changing the text of an agent file is fixed or shown not to be a defect, each fixed high or medium finding has a test, and every finding has a recorded outcome.

## Constraints

- Do not change the text below the settings block of any file under src/superclaude/agents or plugins/superclaude/agents. tests/agents/test_agent_frontmatter_policy.py locks that text and the owner has not approved a change. Only the settings block between the two --- lines may change.
- The two review agents lose their permission bypass (worker's choice D1-a, made after the coordinator told the worker to decide). The spec-panel-stoprule command, its skill, its script and their plugin copies stay unchanged (worker's choice D2-c).
- audit-scanner, audit-analyzer, audit-comparator and audit-validator keep exactly their present tools. /sc:post-release relies on audit-scanner being read-only.
- Do not change the path of release-spec-template.md (issue 1037 owns it). Remove no file, move no file, merge no file. File no follow-up issue.
- Edit only under src/, plugins/, tests/ and this package. Where plugins/superclaude holds a copy of an edited file, the same change goes there. Run make sync-dev after source edits and never stage anything under .claude.
- Deferred to part 2 (not in this plan, needs the owner's yes to refresh the locked text): the absent task-builder skill path and wrong self-cited line numbers in the two review agents; an approval step before pm-agent deletes documents, and pm-agent's overlap with the sc-pm-protocol skill; the deep-research merge; the repository name in decide-collector; socratic-mentor's nonexistent commands; the import claim in reuse-auditor; the model wording in eval-docs-loader; contradictory write instructions and relative template paths inside audit agent text.

## Phase 1: Agent permissions

## Task 1: Remove the permission bypass from the two review agents

In the settings block of src/superclaude/agents/rf-qa.md and src/superclaude/agents/rf-qa-qualitative.md delete the permissionMode line and cut the tools list to Read, Write, Edit, Bash, Glob, Grep, the four Tavily tools already listed, WebFetch, WebSearch and SendMessage. The dropped tools are NotebookEdit, Agent, Task, TaskOutput, TaskStop, TaskCreate, TaskGet, TaskUpdate, TaskList, TeamCreate, TeamDelete, AskUserQuestion, EnterPlanMode and ExitPlanMode. The web and Tavily tools stay because the locked agent text requires them and tests/agents/test_tavily_tool_parity.py checks the match. Before dropping a tool, search both agent texts for an instruction that needs it; if one does, keep that tool and record why. Add a test under tests/agents.

Covers: REQ-1783002, REQ-1783004

Acceptance criteria:
- grep -rn bypassPermissions src/superclaude/agents prints nothing.
- A new test fails on the old settings (bypass line or a dropped tool present) and passes now.
- tests/agents and tests/audit pass after make sync-dev, including the test_dnsp files that read both agents.
- Comments that cite line numbers of these two files (src/superclaude/cli/eval/suites/agent_grounding_drift.yaml) still point at the named text.
- Start state: none, launch path unchanged: src/superclaude/agents/rf-qa.md:2

## Task 2: Let the cleanup audit save its reports

The four read-only audit agents have no write tool, yet src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md (around lines 68, 78 and 101) says each agent writes its report to disk. Change the skill so that the brief to audit-scanner, audit-analyzer, audit-comparator and audit-validator says the agent cannot write files and returns its complete report as its final message, and the orchestrator writes that text unchanged to the report path under .claude-audit/. This overrides the save instructions inside the agent text. In src/superclaude/agents/audit-consolidator.md, which already has Write, delete the permissionMode: plan line. Apply the same skill change to a plugins/superclaude copy if one exists. Add tests under tests/skills or tests/agents.

Covers: REQ-1783002

Acceptance criteria:
- The skill states who writes each report, and no sentence in it still says a read-only agent writes to disk.
- audit-consolidator has Write and no permissionMode line.
- The settings blocks of the other four audit agents are unchanged.
- New tests fail on the old skill text and old consolidator settings and pass now.
- tests/audit/test_agent_regression.py and tests/skills/test_post_release_contract.py pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:68

## Phase 2: Medium command findings

## Task 3: Remove the missing default folder from validate-tests

src/superclaude/commands/validate-tests.md:22 gives tests/sc-task/ as the default target and line 45 uses it in an example; the folder does not exist. Make the target required: with no target the command says so and stops. Replace the example path with a placeholder. Make the same change in src/superclaude/skills/sc-validate-tests-protocol/SKILL.md (lines 24, 25, 47, 311, 403) and update the two rows of src/superclaude/core/HOW-WE-WORK.md (around lines 241 and 406) that describe the absent default, then copy that file byte for byte to plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md.

Covers: REQ-1783002

Acceptance criteria:
- Neither the command nor the skill names tests/sc-task as a default or as an example that is said to exist.
- A new test under tests/commands fails on the old text and passes now.
- tests/core/test_how_we_work_routing_table.py, tests/identity/test_no_typed_names.py and tests/skills/test_release_testing_coverage.py pass.
- Start state: none, launch path unchanged: src/superclaude/commands/validate-tests.md:22

## Task 4: Remove the nonexistent issue plan flag from closeout

src/superclaude/commands/closeout.md:98 and plugins/superclaude/commands/closeout.md:98 say /sc:issue --plan <N> updates a plan; src/superclaude/commands/issue.md has no such flag. Reword the row to what /sc:issue does. The same flag appears in src/superclaude/skills/sc-closeout-protocol/refs/settle.md (lines 138 and 146) and its plugin copy, pinned by tests/skills/test_closeout_protocol.py: replace it there and in the pins with wording that names no flag, keeping "start a worker on what remains".

Covers: REQ-1783002

Acceptance criteria:
- grep -rn "sc:issue --plan" src/superclaude plugins/superclaude prints nothing.
- The source and plugin copies of closeout.md stay byte-identical; tests/commands/test_closeout_command.py, tests/skills/test_closeout_protocol.py and tests/estimate/test_record_time.py pass.
- A new or tightened test fails on the old text and passes now.
- Start state: none, launch path unchanged: src/superclaude/commands/closeout.md:98

## Task 5: State one order for classification and the Skill call in task

src/superclaude/commands/task.md:56 forbids any tool call before the classification header, while the Activation section (around line 160) and the core rule say a command's skill is invoked before other output. Read the whole command and ~/.claude/skills/sc-task-protocol, then state once and consistently that /sc:task classifies first as text only and the Skill call, where the tier needs one, is the first action after the header. Also add one rule under the EXEMPT tier: a commit or push needs the person's go whatever the tier. Apply to plugins/superclaude/commands/task.md.

Covers: REQ-1783002

Acceptance criteria:
- The command states the order in one place and no other sentence in it contradicts that order, including the exemption from the skill-first rule.
- The EXEMPT section says commit and push need approval.
- A new test fails on the old text and passes now; tests/skills/test_implement_commit_rules.py and the tests comparing plugin copies pass.
- Start state: none, launch path unchanged: src/superclaude/commands/task.md:56

## Phase 3: Low command findings

## Task 6: Correct the spec-panel example, review position and options

In src/superclaude/commands/spec-panel.md and plugins/superclaude/commands/spec-panel.md: remove the /sc:code-to-spec lines of the workflow example (around line 431; no such command exists) and keep the example runnable; make Whittaker's "Review Order" line (around line 84) agree with the numbered list (position 6); add the --downstream option to the options list if the body uses it and the list lacks it. Leave the stop-rule copy unchanged.

Acceptance criteria:
- Neither file names /sc:code-to-spec; Whittaker's position is stated as 6 in both places.
- Every --downstream use has an entry in the options list.
- All tests/skills tests that read spec-panel.md pass.
- Start state: none, launch path unchanged: src/superclaude/commands/spec-panel.md:84

## Task 7: Correct the level count in help and recommend

The level table in src/superclaude/core/HOW-WE-WORK.md has three levels. Change "six process levels" and "six-level scale" to three in src/superclaude/commands/help.md, src/superclaude/commands/recommend.md, src/superclaude/skills/sc-recommend/SKILL.md (lines 52 and 229) and each plugins/superclaude copy.

Acceptance criteria:
- A search for "six process", "six levels" and "six-level" in src/superclaude and plugins/superclaude returns no line about the level table.
- tests/commands/test_help_command.py, tests/commands/test_routing_plugin_parity.py and tests/skills/test_sc_recommend_routing_contract.py pass.
- Start state: none, launch path unchanged: src/superclaude/commands/help.md:3

## Task 8: Correct the remaining wording in agent, pm, cleanup, reflect, sweep and troubleshoot

Make each change in src/superclaude/commands and in the plugins/superclaude copy where one exists. agent.md:12: remove the claim that the plugin starts /sc:agent automatically. pm.md (lines 33 and about 112): remove the --agent flag that /sc:implement does not accept. cleanup.md (lines 43 and 115): stop promising rollback that line 104 calls unverified. reflect.md:126: read the flag handling in the sc-reflect-protocol skill and state one behaviour (stop, or continue with legacy flags ignored), matching the skill. sweep.md:74: list every file the sweep writes and deletes (line 14 and src/superclaude/cli/sweep/commands.py). troubleshoot.md: list --diagnosability-handoff in the options table with what the skill says it does.

Acceptance criteria:
- Each of the six statements now matches the named source of truth.
- tests/commands/test_sweep_command.py, tests/commands/test_help_text_fixes.py, tests/troubleshoot and tests/cli/reflect/test_remediation_route_table.py pass.
- Start state: none, launch path unchanged: src/superclaude/commands/agent.md:12

## Phase 4: Outcomes

## Task 9: Record one outcome per finding

Depends on: Task 8

Write ./artifacts/t9-outcomes.md with one line for each of the 38 findings: C-0874, C-0875, C-0876, C-0877, C-0878, C-0879, C-0881, C-0882, C-0900, C-0901, C-0902, C-0903, C-0904, C-0905, C-0906, C-0907, C-0908, C-0909, C-0910, C-0911, C-0912, C-0978, C-0985, C-0986, C-0987, C-1258, C-1260, C-1339, C-1346, C-1348, C-1349, C-1350, C-1351, C-1352, C-1356, C-1357, C-1358, C-1359. Each line says fixed (naming the task and file), not a defect (with file and line: C-0900 is already fixed at decide-collector.md line 5; C-0978 names the kept 472-line base), or known note with the reason (part 2 waits for the owner's yes; the stop-rule copy is left as it is; issue 1037 owns the template path; the unrestricted Bash grant of worktrees.md and the other relative paths stay as notes). Note that no file was removed, moved or merged. The text is the source for the pull request description.

Covers: REQ-1783001, REQ-1783003, REQ-1783005, REQ-1783006

Acceptance criteria:
- The file has exactly one line per listed C-number and each line's claim matches the diff or the cited line.
- The file says which findings remain open, so the pull request refers to the issue without closing it.
- The results of uv run pytest tests/agents tests/commands tests/skills tests/audit -q, make lint and make sync-dev && make verify-sync are recorded in it; the changed files are listed, with any file outside src/superclaude/agents, src/superclaude/commands and their tests given a one-line reason.
- The pull request itself is opened after this run through /sc:pr-submit --monitor 3; the file states that step is outside this plan.
- Start state: none, launch path unchanged: src/superclaude/commands/agent.md:12
