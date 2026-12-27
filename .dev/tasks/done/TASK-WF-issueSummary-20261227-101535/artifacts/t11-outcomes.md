## Summary

Fixes the audit findings on agent and command files. This text is the pull request description: one line per finding. Commit for every "fixed" line: {{FIX_COMMIT}}.

Refs IronbellyOrg/IronClaude#1783

## Outcome per finding

- C-0874 fixed: rf-qa-qualitative lost the permission bypass and its web, team, task and prompt tools.
- C-0875 fixed: audit-consolidator keeps plan mode and returns its report; the cleanup-audit skill saves it.
- C-0876 fixed: the read-only audit agents return their reports and the skill saves them.
- C-0877 fixed: pm-agent asks for approval before deleting, archiving, moving or merging documents.
- C-0878 fixed: rf-qa lost the permission bypass and the same tools.
- C-0879 fixed: the nonexistent issue plan flag is gone from closeout and its settle reference.
- C-0881 fixed: task states one order, skill call first, then the classification header.
- C-0882 fixed: validate-tests has no default target.
- C-0900 not a defect: already fixed, src/superclaude/agents/decide-collector.md line 5 lists Write.
- C-0901 fixed: decide-collector says a source in another repository is reported as unreadable; the single allowed repository stays as the fork guard.
- C-0902 fixed: the self-cited line numbers in rf-qa-qualitative are replaced by the block name.
- C-0903 fixed: rf-qa no longer points into the absent task-builder skill.
- C-0904 fixed: socratic-mentor no longer names /sc:socratic commands.
- C-0905 fixed: cleanup no longer promises rollback.
- C-0906 fixed: help and recommend say three levels.
- C-0907 fixed: pm no longer passes --agent.
- C-0908 fixed: reflect states one behaviour for mixed flags.
- C-0909 fixed: spec-panel gives Whittaker position 6 in both places.
- C-0910 fixed: spec-panel no longer names /sc:code-to-spec.
- C-0911 fixed: sweep lists the files it writes and deletes.
- C-0912 fixed: task says a commit or push needs the person's go.
- C-0978 not a defect: src/superclaude/commands/spec-panel-stoprule.md line 18 names its 472-line base, kept as tests/skills/fixtures/stoprule/spec-panel-armb-base.md.
- C-0985 known note: validate-tests no longer names a missing folder, and audit-consolidator now names its two templates by installed path; the paths in issue.md, brainstorm.md, reflect.md and the two eval agents are unchanged; the release spec template path belongs to issue 1037.
- C-0986 fixed for troubleshoot and spec-panel option lists; known note: the unrestricted Bash grant of worktrees.md is unchanged.
- C-0987 fixed: eval-docs-loader no longer contradicts its model line.
- C-1258 fixed: reuse-auditor no longer claims a prd package imports cli.pipeline.
- C-1260 fixed: see C-0882.
- C-1339 known note: the stop-rule copy is left as it is.
- C-1346 fixed for the conflicting fallback codes; the two deep-research agents are not merged because their tool sets differ.
- C-1348 fixed for the pointer into the absent task-builder skill (see C-0903); known note: the text hand-copied between rf-qa and rf-qa-qualitative stays, because no file is merged.
- C-1349 fixed: see C-0903.
- C-1350 fixed: agent no longer claims an automatic start, in both copies.
- C-1351 known note: spec-panel-stoprule.md is left as it is, so the two files still differ and it still names /sc:code-to-spec.
- C-1352 known note: pm-agent stays a separate file; its claims of starting by itself are corrected.
- C-1356 fixed: see C-0903.
- C-1357 fixed: see C-0903.
- C-1358 fixed: see C-0910.
- C-1359 known note: the /sc:code-to-spec example stays in spec-panel-stoprule.md, which is left unchanged.

## Things to know before merging

- Known notes replace the "follow-up issue" outcome, under the owner's order "No follow up issues are to be filed anymore". No file was removed, moved or merged.
- Open findings remain (the known notes), so this refers to the issue and does not close it.
- A session already running with the permission bypass passes it to the two review agents. There the tool cut is what protects.
- The installed task-builder skill (~/.claude/skills/task-builder/SKILL.md lines 1323 and 1486, not part of this repository) still asks for bypassPermissions when it starts both review agents, so they may now stop at permission prompts.
- Read-only and trivial /sc:task requests now load the task skill; it adds no step for them.
- The user guide (docs/user-guide/commands.md) still shows the old validate-tests default and "six process levels".
- The plugin copy of troubleshoot.md has no options table and is unchanged.
- The decisions on agent permissions and agent text were made by the coordinator with /sc:decide under the owner's words "for my approvals coming up, run /sc:decide and decide for yourself"; the owner did not see the new text.

## Refreshed agent text hashes

- rf-qa: 9a74e46d21ce2fe8682d8650ea3a26f1eeefae3f21cc8f9fa959f804d5b333ef
- rf-qa-qualitative: 15e7e36b50fc9aa2adb1173362db0f92d24cfc113bce9fa272a9f988ff93aa77
- audit-scanner: d18572fb7a97a62e1ebf7038dc52c6120c7d580db548b86e198a520ee1bacbee
- audit-analyzer: 4f8209101fe52351da6e3e4db1b9f0b5e32d45465379932d9d4a8647c8991cc5
- audit-comparator: 84013e7d8d01932de75a46173be5adf0a7b90fe65e0f650439586d0ded917dfd
- audit-validator: 30fd82c4a33d89a9111a8e0ee9f206f85c30ec2d03172c08d77e8e589b756960
- audit-consolidator: 99ee4422b4b36d1aa5ec694e71a8af170df295b6f03601244c79d91d951583ea
- pm-agent: 86e5a553994c4ac54f07cc91d8078a4c6af4fb8e81f8a487993303f77dd7d813
- deep-research: 3ff8c503737245a6b3e0042d76519d3353b64e490bafdf01d22fd0a9d3c6b7ee
- socratic-mentor: ed8f5a0d18ccd9b1c7a77d3d576b316e4460fb60a2a45aeed623d906d2f47851
- reuse-auditor: c33447acf0ee336260e58783c1d1ffe82e5fa6d1e52562f2d5ff30b821223862
- eval-docs-loader: 2d7964ef8d4d6f9d861d461cf457d192c28fbbe0740192fb0b4ea8a7dc584817
- decide-collector: 1641c378af0603428eda05795c186c7dfc87ec2be69ac0b093f1fcf28a6fbdd6

deep-research-agent was not changed.

## Files changed outside the agent and command folders

- src/superclaude/skills/: cleanup-audit, closeout, recommend, task and validate-tests skills hold the text the findings are about.
- src/superclaude/core/HOW-WE-WORK.md and its plugin copy: the routing rows named the old default folder.
- src/superclaude/cli/eval/suites/: two comment updates.
- docs/testing/release/G02, G10, G14: release tests expected the old behaviour.
- plugins/superclaude/: copies of the edited files.
- tests/agents, tests/commands, tests/skills, tests/core, tests/recommend: new checks and updated pins.

## Checks

- uv run pytest tests/agents tests/commands tests/skills tests/audit -q: 13268 passed, 20 skipped, 2 expected failures.
- make lint: passed.
- make sync-dev and make verify-sync: passed.

The pull request is opened after the implement run through /sc:pr-submit --monitor 3.
