---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-101535
version: "1"
priority: High
created_date: "2026-12-27"
---

# Agent and command file audit fixes

Source: ./source.md
Goal: Every audit finding is fixed, shown not to be a defect, or recorded as a known note with its reason, and each fixed high or medium finding has a test.

## Constraints

- Agent text is locked by tests/agents/test_agent_frontmatter_policy.py. The coordinator decided with /sc:decide, on 2026-12-27, under the owner's chat words "for my approvals coming up, run /sc:decide and decide for yourself", to fix the findings in exactly these agents and refresh only their hashes: rf-qa, rf-qa-qualitative, audit-scanner, audit-analyzer, audit-comparator, audit-validator, audit-consolidator, pm-agent, deep-research, deep-research-agent, socratic-mentor, reuse-auditor, eval-docs-loader, decide-collector. Each hash comment says it was decided by /sc:decide under those words; none says the owner approved the new text. The pull request lists each refreshed hash.
- Each changed agent sentence and its finding is listed in ./artifacts/changed-sentences.md. A sentence that must change and is missing there is added to it in the same task.
- The spec-panel-stoprule command, its skill, its script and their plugin copies stay unchanged.
- Remove no file, move no file, merge no file. File no follow-up issue (owner's standing order of 2026-12-27, "No follow up issues are to be filed anymore").
- Do not change the path of release-spec-template.md (issue 1037 owns it).
- Edit only under src/, plugins/, tests/, docs/testing/release/ and this package. Where plugins/superclaude holds a copy of an edited file, the same change goes there. Run make sync-dev after source edits and never stage anything under .claude.
- The five audit agents keep their present tools and permissionMode: plan; none gets looser permissions. /sc:post-release relies on audit-scanner being read-only.

## Phase 1: Agent files

## Task 1: Restrict the two review agents and fix their text

In src/superclaude/agents/rf-qa.md and rf-qa-qualitative.md: delete the permissionMode line and set tools to Read, Write, Edit, Bash, Glob, Grep and SendMessage. Keep these seven only; SendMessage stays because both texts report through it when spawned as a teammate (rf-qa.md around lines 50 and 475). Remove the web research sections and every instruction to use Tavily, WebSearch or WebFetch; state once that the agent has no web tools, never fetches the web through Bash either, and reports a claim that needs the web as unverified for the caller to check. Replace the references to the absent skills/task-builder/SKILL.md with the rule stated in the agent text itself, or with a file that exists. Replace the wrong self-cited line numbers 766-775 in rf-qa-qualitative.md with the block's heading name. Refresh the two body hashes. Update docs/testing/release/G14-specialist-agents.md (around lines 217 to 233) and the line citations in src/superclaude/cli/eval/suites/agent_grounding_drift.yaml. Add tests under tests/agents. In tests/agents/test_tavily_tool_parity.py (lines 142-159), exempt rf-qa and rf-qa-qualitative and assert they name no web tool (R1).

Covers: REQ-1783002, REQ-1783004

Acceptance criteria:
- grep -rn bypassPermissions src/superclaude/agents prints nothing.
- Neither agent names a web tool, a task-builder skill path or lines 766-775.
- New tests fail on the old files and pass now; tests/agents and tests/audit pass after make sync-dev, including the test_dnsp files and the Tavily parity test.
- The release test entry matches the new tools.
- Start state: none, launch path unchanged: src/superclaude/agents/rf-qa.md:2

## Task 2: Let the cleanup audit save its reports

In src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md (around lines 68, 78, 101) say that audit-scanner, audit-analyzer, audit-comparator and audit-validator cannot write files: each returns its complete report as its final message and the orchestrator writes it unchanged under .claude-audit/. Change the save instructions in those four agent texts to match, keeping the heading text "Incremental Save Protocol" in audit-scanner, and in the skill files rules/pass1-surface-scan.md (lines 92 to 97), rules/pass2-structural-audit.md (105 to 107), rules/pass3-cross-cutting.md (89 to 91), rules/verification-protocol.md (85) and SKILL.md line 76. audit-consolidator works the same way: keep its permissionMode: plan line and tools, change its text so it returns each pass summary and the final report as text in its final message, and have SKILL.md step 5 (around line 70), its only caller, save that text unchanged under .claude-audit/. In audit-consolidator.md also name its two templates by their installed path under ~/.claude/skills/sc-cleanup-audit-protocol/templates/ with the project .claude copy as second place. Refresh the five body hashes. Apply the skill change to any plugin copy.

Covers: REQ-1783002

Acceptance criteria:
- No text in the skill or the five audit agents says an audit agent writes a file.
- The settings blocks of all five audit agents are unchanged, and the consolidator's template paths exist after install.
- New tests fail on the old text and pass now; tests/audit/test_agent_regression.py and tests/skills/test_post_release_contract.py pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-cleanup-audit-protocol/SKILL.md:68

## Task 3: Require approval before pm-agent deletes documents

In src/superclaude/agents/pm-agent.md around line 380 and its plugin copy, require listing the files and getting the person's approval before any delete, archive or merge of documents. Read the sc-pm-protocol skill and correct any claim in pm-agent that says something starts it when nothing does. Refresh its body hash.

Covers: REQ-1783002

Acceptance criteria:
- No instruction in either copy deletes or archives a document without approval.
- A new test fails on the old text and passes now; tests/skills/test_review_severity_rule.py and tests/skills/test_issue_worker_agents.py pass.
- Start state: none, launch path unchanged: src/superclaude/agents/pm-agent.md:2

## Task 4: Correct the other agent texts

Align the conflicting fallback reason codes of src/superclaude/agents/deep-research.md (around line 71) and deep-research-agent.md (around lines 145 to 147); keep both files, which have different tool sets. In socratic-mentor.md remove the /sc:socratic commands that do not exist (lines 174 and 298 to 300). In reuse-auditor.md line 115 remove the claim that a prd package imports from cli.pipeline. In eval-docs-loader.md make the Model Preference section agree with the model line. In decide-collector.md leave line 20 unchanged (T1), keep the single allowed repository, IronbellyOrg/IronClaude, and say plainly on a new line (T1) that a GitHub source in any other repository is reported as unreadable. Apply each change to the plugin copy where one exists and refresh only those body hashes.

Acceptance criteria:
- Each of the five statements now matches the repository.
- tests/agents, tests/skills/test_codegraph_adoption.py, tests/skills/test_worker_contract.py (T1) and tests/unit/test_cli_install.py pass.
- Start state: none, launch path unchanged: src/superclaude/agents/deep-research.md:2

## Phase 2: Medium command findings

## Task 5: Remove the missing default folder from validate-tests

src/superclaude/commands/validate-tests.md:22 gives tests/sc-task/ as default and line 45 uses it as an example; the folder does not exist. Make the target required: with none, the command says so and stops. Change the same in src/superclaude/skills/sc-validate-tests-protocol/SKILL.md (lines 24, 25, 47, 311, 403), the two rows of src/superclaude/core/HOW-WE-WORK.md (around lines 241 and 406) with the byte copy at plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md, and the release test docs/testing/release/G10-eval.md (lines 9, 93, 99). If no release test then names tests/sc-task/, empty the ABSENT_ON_PURPOSE exception at tests/skills/test_release_testing_coverage.py line 54.

Covers: REQ-1783002

Acceptance criteria:
- No command, skill, routing guide or release test names tests/sc-task as a default.
- A new test under tests/commands fails on the old text and passes now.
- tests/core/test_how_we_work_routing_table.py, tests/identity/test_no_typed_names.py and tests/skills/test_release_testing_coverage.py pass.
- Start state: none, launch path unchanged: src/superclaude/commands/validate-tests.md:22

## Task 6: Remove the nonexistent issue plan flag

src/superclaude/commands/closeout.md:98 and its plugin copy name /sc:issue --plan <N>, which commands/issue.md does not have. Reword to what /sc:issue does. Make the same change in skills/sc-closeout-protocol/refs/settle.md (lines 138 and 146) and its plugin copy, and in the pins of tests/skills/test_closeout_protocol.py, keeping "start a worker on what remains".

Covers: REQ-1783002

Acceptance criteria:
- grep -rn "sc:issue --plan" src/superclaude plugins/superclaude prints nothing.
- The two closeout.md copies stay byte-identical; tests/commands/test_closeout_command.py, tests/skills/test_closeout_protocol.py and tests/estimate/test_record_time.py pass.
- A new or tightened test fails on the old text and passes now.
- Start state: none, launch path unchanged: src/superclaude/commands/closeout.md:98

## Task 7: State one order for the Skill call and classification in task

src/superclaude/commands/task.md lines 56 to 59 forbid tools before the classification header, while the project rule requires a command's skill to be invoked before any other output. State that the sc:task-protocol Skill call comes first, the classification header is the first text output, and no other tool runs before it. This applies to every tier: read-only (EXEMPT) and trivial (LIGHT) requests now load the skill too, unlike today; the skill adds no protocol step, check or agent for them. Align lines 100 to 102, the Activation section and the note in skills/sc-task-protocol/SKILL.md (lines 9 to 11 and 54 to 56). Under EXEMPT add that a commit or push needs the person's go whatever the tier. Keep exactly two matches of "Skill sc:task-protocol" in commands/task.md (docs/testing/release/G02-plan-implement.md line 59) and update the comments at src/superclaude/cli/eval/suites/task_classification_contract.yaml lines 14, 15, 59 and 60. Apply to plugin copies.

Covers: REQ-1783002

Acceptance criteria:
- No sentence in the command or skill contradicts that order; lines 100 and 101 no longer say the skill is not loaded for EXEMPT or LIGHT.
- The EXEMPT text says commit and push need approval.
- A new test fails on the old text and passes now; tests/skills/test_implement_commit_rules.py passes.
- Start state: none, launch path unchanged: src/superclaude/commands/task.md:56

## Phase 3: Low command findings

## Task 8: Correct the spec-panel example, review position and options

In commands/spec-panel.md and its plugin copy: remove the /sc:code-to-spec example lines (around 431) keeping the example runnable; make Whittaker's "Review Order" (around line 84) say 6 as the numbered list does; list the --downstream option if the body uses it and the list lacks it.

Acceptance criteria:
- Neither file names /sc:code-to-spec; the two positions agree.
- tests/skills tests that read spec-panel.md pass.
- Start state: none, launch path unchanged: src/superclaude/commands/spec-panel.md:84

## Task 9: Correct the level count in help and recommend

The level table of HOW-WE-WORK.md has three levels. Change "six process levels" and "six-level scale" to three in commands/help.md, commands/recommend.md, skills/sc-recommend/SKILL.md (lines 52 and 229) and the plugin copies.

Acceptance criteria:
- No line about the level table says six.
- tests/commands/test_help_command.py, tests/commands/test_routing_plugin_parity.py and tests/skills/test_sc_recommend_routing_contract.py pass.
- Start state: none, launch path unchanged: src/superclaude/commands/help.md:3

## Task 10: Correct agent, pm, cleanup, reflect, sweep and troubleshoot wording

In src/superclaude/commands and plugin copies: agent.md:12 drop the claim of an automatic start. pm.md (lines 33 and about 112) drop the --agent flag that /sc:implement does not accept. cleanup.md (43, 115) stop promising the rollback line 104 calls unverified. reflect.md:126 state one behaviour for mixed flags, matching the sc-reflect-protocol skill. sweep.md:74 list every file the sweep writes and deletes (line 14 and cli/sweep/commands.py). troubleshoot.md add --diagnosability-handoff to the options table.

Acceptance criteria:
- Each of the six statements matches its source of truth.
- tests/commands/test_sweep_command.py, tests/commands/test_help_text_fixes.py, tests/troubleshoot, tests/skills/test_issue_worker_agents.py and tests/cli/reflect/test_remediation_route_table.py pass.
- Start state: none, launch path unchanged: src/superclaude/commands/agent.md:12

## Phase 4: Outcomes

## Task 11: Record one outcome per finding

Depends on: Task 10

Write ./artifacts/t11-outcomes.md with one line for each of the 38 findings: C-0874, C-0875, C-0876, C-0877, C-0878, C-0879, C-0881, C-0882, C-0900, C-0901, C-0902, C-0903, C-0904, C-0905, C-0906, C-0907, C-0908, C-0909, C-0910, C-0911, C-0912, C-0978, C-0985, C-0986, C-0987, C-1258, C-1260, C-1339, C-1346, C-1348, C-1349, C-1350, C-1351, C-1352, C-1356, C-1357, C-1358, C-1359. Each says fixed (task and file), not a defect (file and line: C-0900 at decide-collector.md line 5; C-0978 names the kept 472-line base), or known note with its reason. Known notes include: the stop-rule copy left as it is; docs/user-guide/commands.md lines 295 and 1045 left as they are; the Bash grant of worktrees.md; the template path owned by issue 1037; the other relative paths. State that known notes replace the follow-up issue outcome under the owner's order "No follow up issues are to be filed anymore", that no file was removed, moved or merged, and that in a session already running with bypass the two review agents inherit it, so the tool cut is what protects there. Also state that the installed task-builder skill (~/.claude/skills/task-builder/SKILL.md lines 1323 and 1486, not part of this repository) still asks for bypassPermissions when it starts both review agents, so they may now stop at permission prompts; and that read-only and trivial /sc:task requests now load the task skill.

Covers: REQ-1783001, REQ-1783003, REQ-1783005, REQ-1783006

Acceptance criteria:
- One line per listed C-number, each matching the diff or the cited line.
- Open findings are listed, so the pull request refers to the issue without closing it.
- uv run pytest tests/agents tests/commands tests/skills tests/audit -q, make lint and make sync-dev && make verify-sync pass (R2), their results are recorded, and changed files outside the agent and command folders each carry a one-line reason.
- The description text lists each refreshed agent-text hash by file.
- The file states it is the pull request description text, and that after this run each fixed line gets the commit of its fix once made, before the pull request is opened through /sc:pr-submit --monitor 3 (R3).
- Start state: none, launch path unchanged: src/superclaude/commands/agent.md:12
