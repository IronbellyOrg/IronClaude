# Task 2: every statement of a cap of two fix cycles (issue 1413)

## In plain words

Background: the owner asked, in chat on 2026-12-26 22:03 UTC (relayed by the coordinator in `msg_009c5f23e064`): "Confirm that these are the only locations where the fixed cycle was still listed as two." This file lists every place three searches found, with one class per place. No source file was changed to make it.

What each answer does: No answer needed. The coordinator ruled on every row that waited (message `msg_f7975693ff0d`, 2026-12-26 23:13Z); the section "Rulings" records it.

Risks: the searches see only the wordings they name. A cap of two written in other words is not in this list.

## How the list was made

- Tree: `ironbelly/issue-1413` at `c57711dc09`, no change under `src`, `tests`, `docs` or `plugins`. `git grep` reads tracked and staged files only, so the counts for `.dev/` include this package's own staged files (this list among them) and move when they change; the rows outside the three areas do not.
- Classes, from `./source.md`: (a) the sentence in scope; (b) a cap that is two on purpose; (c) history that stays; (d) a stale statement of the general review cap that should say 3 or carry no number. A hit that states no cap is "not a cap statement".
- The first reading in `./source.md` was checked row by row against the text of each hit line, not copied.
- The "Search" column names which of the three searches matched the line.
- 40 rows first carried the mark "waiting for the coordinator's ruling" and no class. Each now has the class of the coordinator's ruling; its Reason cell names the message id, the group and the class the worker had proposed.

## The three searches (run from the repository root on the unchanged tree)

| No. | Command | Hit lines | Hit files | Hit lines outside the three areas | Hit files outside the three areas |
|---|---|---|---|---|---|
| 1 | `git grep -n -i -E "(2\|two) fix[- ]cycles?\|fix[- ]cycles? (cap\|limit) of (2\|two)\|cap of (2\|two) fix"` | 2859 | 977 | 65 | 31 |
| 2 | `git grep -n -i -E "(max(imum)?\|at most\|cap of\|capped at\|limit of\|after) (2\|two) (fix \|review \|repair )?(cycles\|rounds\|iterations)\|(2\|two)[- ]cycle (cap\|limit)\|N of 3\|3-review cap\|2nd fix cycle"` | 3068 | 1187 | 88 | 42 |
| 3 | `git grep -n -i -E "correction (loops?\|attempts?)\|CORRECTION_ATTEMPTS\|refactor cycles?\|max[-_]fix[-_]iterations\|cap(ped)? at (2\|two)\|after (2\|two) ((failed\|fix) )*(attempts\|repairs\|rounds)"` | 824 | 479 | 77 | 34 |

In the Command column each `\|` stands for a plain `|` of the pattern (escaped only so the table renders).

## Hits inside the three areas (class (c) by folder, counted, not listed per line)

| Area | Hit files (any of the three searches) | Hit lines |
|---|---|---|
| `.dev/` | 1573 | 4148 |
| `CHANGELOG.md` | 1 | 9 |
| `docs/testing/` | 17 | 52 |

Files per folder under `.dev/`: `.dev/README.md` 1, `.dev/analysis` 3, `.dev/archive` 75, `.dev/benchmarks` 5, `.dev/brainstorm` 1, `.dev/brainstorms` 141, `.dev/cleanup` 1, `.dev/codegraph-migration` 9, `.dev/designs` 3, `.dev/eval-workspaces` 10, `.dev/evals` 3, `.dev/handoffs` 3, `.dev/implement` 20, `.dev/issuecleanup` 8, `.dev/issues` 90, `.dev/iterations` 11, `.dev/launch-level-observations` 4, `.dev/orca-command-refactor` 20, `.dev/plans` 1, `.dev/reflect` 189, `.dev/reflect-hardening` 2, `.dev/releases` 18, `.dev/research` 17, `.dev/review-severity-rule` 10, `.dev/reviews` 12, `.dev/spec-panel` 5, `.dev/tasks` 905, `.dev/test-fixtures` 1, `.dev/troubleshoot` 5.

## Hits outside the three areas: one row per hit line

Rows: 162 = 161 distinct hit lines (a line matched by more than one search counts once) + 1 required row(s) no search matched.

| path:line | Matched words | Search | Class | Reason |
|---|---|---|---|---|
| `POST-REFLECT-TASK.md:250` | cap of 2 cycles | 2 | (c) | Coordinator ruling msg_f7975693ff0d, group G8: a finished task record. The worker had proposed (c). |
| `POST-REFLECT-TASK.md:306` | cap of 2 cycles | 2 | (c) | Coordinator ruling msg_f7975693ff0d, group G8: a finished task record. The worker had proposed (c). |
| `POST-REFLECT-TASK.md:372` | cap of 2 cycles | 2 | (c) | Coordinator ruling msg_f7975693ff0d, group G8: a finished task record. The worker had proposed (c). |
| `POST-REFLECT-TASK.md:409` | cap of 2 cycles | 2 | (c) | Coordinator ruling msg_f7975693ff0d, group G8: a finished task record. The worker had proposed (c). |
| `POST-REFLECT-TASK.md:464` | cap of 2 cycles | 2 | (c) | Coordinator ruling msg_f7975693ff0d, group G8: a finished task record. The worker had proposed (c). |
| `POST-REFLECT-TASK.md:501` | cap of 2 cycles | 2 | (c) | Coordinator ruling msg_f7975693ff0d, group G8: a finished task record. The worker had proposed (c). |
| `PROJECT_INDEX.json:87` | correction loop | 3 | not a cap statement | Names a self-correction loop; no limit is stated. |
| `PROJECT_INDEX.md:63` | correction loops | 3 | not a cap statement | Names a self-correction loop; no limit is stated. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:146` | 2 fix cycles; after 2 fix cycles | 1,2 | not a cap statement | A review log entry (how many fix cycles a gate took, or a 'Phase 2 fix cycle' label), not a limit. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:2107` | 2 fix cycle | 1 | not a cap statement | A review log entry (how many fix cycles a gate took, or a 'Phase 2 fix cycle' label), not a limit. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:2108` | 2 fix cycle; after two cycles | 1,2 | not a cap statement | A review log entry (how many fix cycles a gate took, or a 'Phase 2 fix cycle' label), not a limit. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:2114` | after two cycles | 2 | not a cap statement | A review log entry (how many fix cycles a gate took, or a 'Phase 2 fix cycle' label), not a limit. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:2115` | two fix cycles; after two fix cycles | 1,2 | not a cap statement | A review log entry (how many fix cycles a gate took, or a 'Phase 2 fix cycle' label), not a limit. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:2116` | two fix cycles; after two fix cycles | 1,2 | not a cap statement | A review log entry (how many fix cycles a gate took, or a 'Phase 2 fix cycle' label), not a limit. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:2118` | two fix cycles; after two fix cycles | 1,2 | not a cap statement | A review log entry (how many fix cycles a gate took, or a 'Phase 2 fix cycle' label), not a limit. |
| `docs/designs/decide-call-sites.md:188` | after two failed fix rounds | 3 | (b) | Describes release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/designs/decide-call-sites.md:490` | after two failed fix rounds | 3 | (b) | Describes release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/designs/decide-call-sites.md:494` | after two failed fix rounds | 3 | (b) | Describes release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/designs/orchestrator-mode.md:9` | 2 fix cycles | 1 | (c) | A dated record of a review that ran under the old cap. |
| `docs/designs/sc-release-testing.md:19` | capped at 2 cycles; capped at 2 | 2,3 | (b) | Design of the release testing command: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/designs/sc-release-testing.md:54` | 2 fix cycles; at most 2 fix cycles | 1,2 | (b) | Design of the release testing command: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/designs/sc-release-testing.md:273` | 2 fix cycles; capped at 2 fix cycles; at most 2 fix cycles; capped at 2 | 1,2,3 | (b) | Design of the release testing command: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/designs/sc-release-testing.md:282` | two fix cycles; After two fix cycles | 1,2 | (b) | Design of the release testing command: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/designs/sc-release-testing.md:288` | 2 fix cycles; capped at 2 fix cycles; capped at 2 | 1,2,3 | (b) | Design of the release testing command: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/designs/sc-release-testing.md:445` | 2-cycle cap | 2 | (c) | Coordinator ruling msg_f7975693ff0d, group G5: the design record's reason for a decision at its date. The worker had proposed (c). |
| `docs/designs/sc-release-testing.md:474` | 2 fix cycles | 1 | (b) | Design of the release testing command: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/designs/sc-release-testing.md:503` | capped at 2 cycles; capped at 2 | 2,3 | (b) | Design of the release testing command: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/designs/sc-release-testing.md:538` | cap of 2 fix; cap of 2 fix cycles | 1,2 | (c) | Coordinator ruling msg_f7975693ff0d, group G5: the design record's reason for a decision at its date. The worker had proposed (c). |
| `docs/designs/sc-release-testing.md:549` | 2 fix cycles; cap of 2 fix; at most 2 fix cycles; cap of 2 fix cycles | 1,2 | (c) | Coordinator ruling msg_f7975693ff0d, group G5: the design record's reason for a decision at its date. The worker had proposed (c). |
| `docs/designs/sc-release-testing.md:552` | 2 fix cycles; at most 2 fix cycles | 1,2 | (c) | Coordinator ruling msg_f7975693ff0d, group G5: the design record's reason for a decision at its date. The worker had proposed (c). |
| `docs/designs/sc-release-testing.md:602` | capped at 2 cycles; capped at 2 | 2,3 | (b) | Design of the release testing command: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/designs/sc-release-testing.md:647` | capped at 2 | 3 | not a cap statement | Matches 'capped at 2' inside 'capped at 25 USD', a cost limit. |
| `docs/designs/spec-panel-review-loop.md:71` | 3-review cap | 2 | (c) | Coordinator ruling msg_f7975693ff0d, group G6: design records. The worker had proposed (c). |
| `docs/designs/spec-panel-stoprule.md:7` | 3-review cap | 2 | (c) | Coordinator ruling msg_f7975693ff0d, group G6: design records. The worker had proposed (c). |
| `docs/designs/surgical-remediation.md:14` | 2 fix cycles; at most 2 fix cycles | 1,2 | (c) | Coordinator ruling msg_f7975693ff0d, group G4: a dated design record. The worker had proposed (c). |
| `docs/designs/surgical-remediation.md:67` | 2 fix cycles; At most 2 fix cycles | 1,2 | (c) | Coordinator ruling msg_f7975693ff0d, group G4: a dated design record. The worker had proposed (c). |
| `docs/designs/surgical-remediation.md:83` | 2 fix cycles; after 2 fix cycles | 1,2 | (c) | Coordinator ruling msg_f7975693ff0d, group G4: a dated design record. The worker had proposed (c). |
| `docs/designs/surgical-remediation.md:140` | 2 fix cycles; after 2 fix cycles | 1,2 | (c) | Coordinator ruling msg_f7975693ff0d, group G4: a dated design record. The worker had proposed (c). |
| `docs/designs/surgical-remediation.md:159` | 2 fix cycles; after 2 fix cycles | 1,2 | (c) | Coordinator ruling msg_f7975693ff0d, group G4: a dated design record. The worker had proposed (c). |
| `docs/developer-guide/release-pipeline.md:119` | 2 fix cycles; at most 2 fix cycles | 1,2 | (b) | Describes release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/developer-guide/review-severity-rule.md:5` | 2 fix cycles; after 2 fix cycles | 1,2 | (c) | The developer guide states the old cap of 2 as history and says it is 3 since 6.4.0. |
| `docs/developer-guide/review-severity-rule.md:43` | 2 fix cycles | 1 | (c) | The developer guide states the old cap of 2 as history and says it is 3 since 6.4.0. |
| `docs/developer-guide/review-severity-rule.md:54` | 2 fix cycles; Max 2 fix cycles | 1,2 | (c) | The developer guide states the old cap of 2 as history and says it is 3 since 6.4.0. |
| `docs/developer-guide/review-severity-rule.md:55` | 2 fix cycles | 1 | (c) | The developer guide states the old cap of 2 as history and says it is 3 since 6.4.0. |
| `docs/developer-guide/review-severity-rule.md:69` | 2 fix cycles; capped at 2 fix cycles; capped at 2 | 1,2,3 | (c) | The developer guide states the old cap of 2 as history and says it is 3 since 6.4.0. |
| `docs/developer-guide/review-severity-rule.md:110` | 2-cycle cap | 2 | (c) | The developer guide states the old cap of 2 as history and says it is 3 since 6.4.0. |
| `docs/getting-started/upgrading.md:575` | 2 fix cycles; after 2 fix cycles | 1,2 | (c) | The 'before' column of an upgrade table; the 'after' column says 3. |
| `docs/guides/reflect-cli-tools-guide.md:43` | max-fix-iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `docs/guides/reflect-cli-tools-guide.md:73` | max-fix-iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `docs/guides/reflect-cli-tools-guide.md:123` | max-fix-iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `docs/guides/reflect-cli-tools-guide.md:250` | max-fix-iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `docs/guides/reflect-cli-tools-guide.md:415` | max-fix-iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `docs/guides/reflect-cli-tools-guide.md:418` | max-fix-iterations | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G9: the reflect command's own apply and verify loop. The worker had proposed (b). |
| `docs/guides/reflect-cli-tools-guide.md:423` | max-fix-iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `docs/guides/reflect-cli-tools-guide.md:510` | max-fix-iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `docs/guides/reflect-cli-tools-guide.md:542` | max-fix-iterations | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G9: the reflect command's own apply and verify loop. The worker had proposed (b). |
| `docs/memory/reflect/deviation-patterns-IronClaude.md:68` | after two rounds | 2,3 | not a cap statement | A review record: 'after two rounds' counts debate rounds. |
| `docs/memory/reflect/deviation-patterns-issue-618.md:15` | after two rounds | 2,3 | not a cap statement | A review record: 'after two rounds' counts debate rounds. |
| `docs/reference/pm-agent-autonomous-reflection.md:56` | Correction Loop | 3 | not a cap statement | Names a self-correction loop; no limit is stated. |
| `docs/reference/pm-agent-autonomous-reflection.md:292` | Correction Loop | 3 | not a cap statement | Names a self-correction loop; no limit is stated. |
| `docs/releases/v5.0.0.md:3` | 2 fix cycles; capped at 2 fix cycles; capped at 2 | 1,2,3 | (c) | Release notes of 5.0.0: history of the cap as it was then. |
| `docs/releases/v5.0.0.md:75` | 2 fix cycles; after 2 fix cycles | 1,2 | (c) | Release notes of 5.0.0: history of the cap as it was then. |
| `docs/releases/v5.0.0.md:96` | 2 fix cycles; at most 2 fix cycles | 1,2 | (c) | Release notes of 5.0.0: history of the cap as it was then. |
| `docs/releases/v5.0.0.md:212` | 2 fix cycles; after 2 fix cycles | 1,2 | (c) | Release notes of 5.0.0: history of the cap as it was then. |
| `docs/releases/v5.0.0.md:214` | 2 fix cycles; after 2 fix cycles | 1,2 | (c) | Release notes of 5.0.0: history of the cap as it was then. |
| `docs/releases/v5.0.0.md:261` | 2 fix cycles; capped at 2 fix cycles; capped at 2 | 1,2,3 | (c) | Release notes of 5.0.0: history of the cap as it was then. |
| `docs/user-guide/commands.md:486` | after two failed fix rounds | 3 | (b) | Describes release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/user-guide/commands.md:509` | after two repairs | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G10: the release-prep command's own limit of two repairs. The worker had proposed (b). |
| `docs/user-guide/commands.md:863` | 2 fix cycles; at most 2 fix cycles | 1,2 | (b) | Describes release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/user-guide/commands.md:868` | after two failed fix rounds | 3 | (b) | Describes release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `docs/user-guide/commands.md:1718` | max-fix-iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `docs/user-guide/commands.md:1738` | max-fix-iterations | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G9: the reflect command's own apply and verify loop. The worker had proposed (b). |
| `docs/user-guide/commands.md:1748` | max-fix-iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `docs/user-guide/flags.md:169` | max-fix-iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:240` | at most 2 cycles; after two failed fix rounds | 2,3 | (b) | Describes release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:309` | at most 2 cycles; after two failed fix rounds | 2,3 | (b) | Describes release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/agents/reflect-reviewer.md:120` | cap of 2 fix; cap of 2 fix cycles | 1,2 | (a) | The shared review sentence that Tasks 3 to 6 change. |
| `src/superclaude/agents/rf-qa-qualitative.md:109` | cap of 2 fix; cap of 2 fix cycles | 1,2 | (a) | The shared review sentence that Tasks 3 to 6 change. |
| `src/superclaude/agents/rf-qa.md:109` | cap of 2 fix; cap of 2 fix cycles | 1,2 | (a) | The shared review sentence that Tasks 3 to 6 change. |
| `src/superclaude/cli/observe/view.py:553` | n of 3 | 2 | not a cap statement | Matches 'N of 3' inside 'a run of 32 or more hexadecimal characters'. |
| `src/superclaude/cli/reflect/commands.py:302` | max-fix-iterations | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G9: the reflect command's own apply and verify loop. The worker had proposed (b). |
| `src/superclaude/cli/reflect/commands.py:350` | max_fix_iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `src/superclaude/cli/reflect/commands.py:383` | max_fix_iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `src/superclaude/cli/reflect/config.py:297` | max_fix_iterations | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G9: the reflect command's own apply and verify loop. The worker had proposed (b). |
| `src/superclaude/cli/reflect/config.py:425` | max_fix_iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `src/superclaude/cli/reflect/models.py:86` | max_fix_iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `src/superclaude/cli/reflect/runner.py:839` | max_fix_iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `src/superclaude/commands/release-prep.md:48` | after two repairs | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G10: the release-prep command's own limit of two repairs. The worker had proposed (b). |
| `src/superclaude/commands/release-testing.md:4` | at most 2 cycles | 2 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/commands/release-testing.md:20` | 2 fix cycles; at most 2 fix cycles | 1,2 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/commands/release-testing.md:23` | after two failed fix rounds | 3 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/commands/release-testing.md:58` | after two failed fix rounds | 3 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/core/HOW-WE-WORK.md:240` | at most 2 cycles; after two failed fix rounds | 2,3 | (b) | Describes release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/core/HOW-WE-WORK.md:309` | at most 2 cycles; after two failed fix rounds | 2,3 | (b) | Describes release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/output-styles/pragmatic.md:356` | cap of 2 fix; cap of 2 fix cycles | 1,2 | (a) | The shared review sentence that Tasks 3 to 6 change. |
| `src/superclaude/rules/core/ib_agent_core.md:547` | Correction Loop | 3 | not a cap statement | Names the correction loop without stating a limit. |
| `src/superclaude/rules/core/ib_agent_core.md:552` | correction loops | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G1: the correction loop per batch of the worker and QA pair, another loop, set to 2 on purpose by the 5.0.0 edit; line 906 documents a script that is not in this repository; not edited. The worker had proposed (d). |
| `src/superclaude/rules/core/ib_agent_core.md:592` | Correction attempt | 3 | not a cap statement | Names the correction loop without stating a limit. |
| `src/superclaude/rules/core/ib_agent_core.md:611` | correction attempts | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G1: the correction loop per batch of the worker and QA pair, another loop, set to 2 on purpose by the 5.0.0 edit; line 906 documents a script that is not in this repository; not edited. The worker had proposed (d). |
| `src/superclaude/rules/core/ib_agent_core.md:746` | Correction Loop | 3 | not a cap statement | Names the correction loop without stating a limit. |
| `src/superclaude/rules/core/ib_agent_core.md:886` | after 2 attempts | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G1: the correction loop per batch of the worker and QA pair, another loop, set to 2 on purpose by the 5.0.0 edit; line 906 documents a script that is not in this repository; not edited. The worker had proposed (d). |
| `src/superclaude/rules/core/ib_agent_core.md:906` | CORRECTION_ATTEMPTS; correction loop | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G1: the correction loop per batch of the worker and QA pair, another loop, set to 2 on purpose by the 5.0.0 edit; line 906 documents a script that is not in this repository; not edited. The worker had proposed (d). |
| `src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md:12` | cap of 2 fix; cap of 2 fix cycles | 1,2 | (a) | The shared review sentence that Tasks 3 to 6 change. |
| `src/superclaude/rules/prompts/doc_code_analyst_qa_prompt.md:28` | cap of 2 fix; cap of 2 fix cycles | 1,2 | (a) | The shared review sentence that Tasks 3 to 6 change. |
| `src/superclaude/rules/prompts/documentation_expert_qa_prompt.md:29` | cap of 2 fix; cap of 2 fix cycles | 1,2 | (a) | The shared review sentence that Tasks 3 to 6 change. |
| `src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md:28` | cap of 2 fix; cap of 2 fix cycles | 1,2 | (a) | The shared review sentence that Tasks 3 to 6 change. |
| `src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md:87` | 2-cycle cap | 2 | (b) | Coordinator ruling msg_f7975693ff0d, group G2: 'same' points to the cap of line 100 in the same file (the skill's own loop of refactor requests chosen by the user), not to the plan review loop. The worker had proposed (d). |
| `src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md:100` | Cap at 2; refactor cycles | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G3: the review skill's own loop, driven by the user's choice to refactor. The worker had proposed (b) or (d). |
| `src/superclaude/skills/sc-issue-protocol/refs/estimate.md:57` | n of 3 | 2 | not a cap statement | Matches 'n of 3' in a sample-size rule of the estimate. |
| `src/superclaude/skills/sc-reflect-protocol/refs/remediation-handoff.md:157` | max-fix-iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md:60` | after two failed fix rounds | 3 | (b) | Describes release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:90` | after 2 repairs | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G10: the release-prep command's own limit of two repairs. The worker had proposed (b). |
| `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:3` | at most 2 cycles | 2 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:15` | after two failed fix rounds | 3 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:75` | cap of 2 fix; cap of 2 fix cycles | 1,2 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:86` | 2 fix cycles; at most 2 fix cycles | 1,2 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:95` | after two failed fix rounds | 3 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/skills/sc-release-testing-protocol/refs/run.md:46` | 2 fix cycles; At most 2 fix cycles | 1,2 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:69` | 2 fix cycles | 1 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:203` | 2 fix cycles | 1 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:205` | 2 fix cycles; at most 2 fix cycles | 1,2 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:434` | 2 fix cycles | 1 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `src/superclaude/templates/documents/agent_template_qa.md:162` | cap of 2 fix; cap of 2 fix cycles | 1,2 | (a) | The shared review sentence that Tasks 3 to 6 change. |
| `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:645` | cap of 2 fix; cap of 2 fix cycles | 1,2 | (a) | The shared review sentence that Tasks 3 to 6 change. |
| `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:656` | cap of 2 fix; cap of 2 fix cycles | 1,2 | (a) | The shared review sentence that Tasks 3 to 6 change. |
| `tests/audit/test_severity_floor_unweakened.py:50` | 2 fix cycles; Maximum 2 fix cycles | 1,2 | (c) | Coordinator ruling msg_f7975693ff0d, group G7: a dated comment. The worker had proposed (c). |
| `tests/cli/reflect/test_cli_smoke.py:39` | max-fix-iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `tests/cli/reflect/test_docs_cli_parity.py:115` | max_fix_iterations | 3 | not a cap statement | Names the reflect flag or its variable without stating a limit of two. |
| `tests/cli/reflect/test_fix_loop.py:69` | max-fix-iterations | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G9: the reflect command's own apply and verify loop. The worker had proposed (b). |
| `tests/cli/reflect/test_fix_loop.py:70` | max_fix_iterations | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G9: the reflect command's own apply and verify loop. The worker had proposed (b). |
| `tests/observe/test_linkoff_screen_reference.py:78` | n of 3 | 2 | not a cap statement | Matches 'N of 3' inside 'a run of 32 or more hexadecimal characters'. |
| `tests/pr_submit/test_loop_guard.py:96` | capped at 2 | 3 | not a cap statement | A test case comment: with max_rounds=2 the pushes are capped at 2; the value is the test's own parameter. |
| `tests/skills/fixtures/review_severity_cap_edits.yaml:75` | 2-cycle cap | 2 | (c) | An `old:` value of the cap-edit fixture: the text as it was before the 5.0.0 edit. |
| `tests/skills/fixtures/review_severity_cap_edits.yaml:83` | 2-cycle cap | 2 | (c) | An `old:` value of the cap-edit fixture: the text as it was before the 5.0.0 edit. |
| `tests/skills/fixtures/review_severity_cap_edits.yaml:132` | 2 fix cycles; max 2 fix cycles | 1,2 | (c) | An `old:` value of the cap-edit fixture: the text as it was before the 5.0.0 edit. |
| `tests/skills/fixtures/review_severity_cap_edits.yaml:399` | correction loops | 3 | (c) | An `old:` value of the cap-edit fixture: the text as it was before the 5.0.0 edit. |
| `tests/skills/fixtures/review_severity_cap_edits.yaml:400` | correction loops | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G1: the correction loop per batch of the worker and QA pair, another loop, set to 2 on purpose by the 5.0.0 edit; line 906 documents a script that is not in this repository; not edited. The worker had proposed (d) together with the rule file. |
| `tests/skills/fixtures/review_severity_cap_edits.yaml:408` | correction attempts | 3 | (c) | An `old:` value of the cap-edit fixture: the text as it was before the 5.0.0 edit. |
| `tests/skills/fixtures/review_severity_cap_edits.yaml:409` | correction attempts | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G1: the correction loop per batch of the worker and QA pair, another loop, set to 2 on purpose by the 5.0.0 edit; line 906 documents a script that is not in this repository; not edited. The worker had proposed (d) together with the rule file. |
| `tests/skills/fixtures/review_severity_cap_edits.yaml:417` | after 2 attempts | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G1: the correction loop per batch of the worker and QA pair, another loop, set to 2 on purpose by the 5.0.0 edit; line 906 documents a script that is not in this repository; not edited. The worker had proposed (d) together with the rule file. |
| `tests/skills/fixtures/review_severity_cap_edits.yaml:424` | CORRECTION_ATTEMPTS | 3 | (c) | An `old:` value of the cap-edit fixture: the text as it was before the 5.0.0 edit. |
| `tests/skills/fixtures/review_severity_cap_edits.yaml:425` | CORRECTION_ATTEMPTS | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G1: the correction loop per batch of the worker and QA pair, another loop, set to 2 on purpose by the 5.0.0 edit; line 906 documents a script that is not in this repository; not edited. The worker had proposed (d) together with the rule file. |
| `tests/skills/fixtures/stoprule/spec-panel-armb-base.md:256` | N of 3 | 2 | (c) | A frozen test base that keeps the old text on purpose. |
| `tests/skills/fixtures/stoprule/spec-panel-armb-base.md:259` | 2 fix cycles; at most 2 fix cycles; N of 3 | 1,2 | (c) | A frozen test base that keeps the old text on purpose. |
| `tests/skills/test_release_prep_recovery.py:145` | after two repairs; after 2 repairs | 3 | (b) | Coordinator ruling msg_f7975693ff0d, group G10: the release-prep command's own limit of two repairs. The worker had proposed (b). |
| `tests/skills/test_release_testing_record.py:1044` | 2 fix cycles; at most 2 fix cycles | 1,2 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `tests/skills/test_release_testing_record.py:1792` | 2 fix cycles; at most 2 fix cycles | 1,2 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `tests/skills/test_release_testing_step_files.py:310` | capped at two | 3 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `tests/skills/test_release_testing_step_files.py:381` | 2 fix cycles; at most 2 fix cycles | 1,2 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `tests/skills/test_release_testing_step_files.py:387` | 2 fix cycles; at most 2 fix cycles | 1,2 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `tests/skills/test_release_testing_step_files.py:391` | 2 fix cycles; at most 2 fix cycles | 1,2 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `tests/skills/test_release_testing_step_files.py:392` | capped at two | 3 | (b) | Release testing: the fix loop of the release testing command is two on purpose (owner decision D6.6). |
| `tests/skills/test_spec_panel_diffgate_fold.py:41` | N of 3 | 2 | (c) | A test that reads the old header in the frozen base and replaces it with the new one. |
| `tests/skills/test_spec_panel_stoprule.py:96` | N of 3 | 2 | (c) | A test that reads the old header in the frozen base and replaces it with the new one. |
| `tests/skills/test_spec_panel_stoprule.py:145` | N of 3 | 2 | (c) | A test that reads the old header in the frozen base and replaces it with the new one. |
| `tests/skills/test_spec_panel_stoprule.py:146` | N of 3 | 2 | (c) | A test that reads the old header in the frozen base and replaces it with the new one. |
| `tests/skills/test_worker_contract.py:5733` | 2 fix cycles | 1 | (c) | A guard that asserts the old words are absent. |
| `tests/skills/test_workflow_remediation.py:284` | two fix cycles; after two fix cycles | 1,2 | not a cap statement | A test comment that describes a state after two fix cycles. |
| `tests/skills/test_workflow_remediation.py:2989` | 2 fix cycles; 2nd fix cycle; N of 3; 3-review cap | 1,2 | (c) | A guard that asserts the old words are absent. |
| `tests/skills/test_workflow_remediation.py:3115` | cap of 2 fix | 1 | (a) | The test literal that pins the shared sentence; Task 3 changes it. |
| `tests/vcs/test_vcs_entry.py:3` | capped at 2 | 3 | not a cap statement | Matches 'capped at 2' inside 'capped at 200 entries'. |
| `src/superclaude/cli/pipeline/trailing_gate.py:457` | Remediation attempt 2 for '%s' failed (persistent) | none (required row) | (b) | Coordinator ruling msg_f7975693ff0d, group G11: the pipeline gate's own two attempts in code. The worker had proposed (b). |

## Count per class

- (a): 12
- (b): 63
- (c): 46
- (d): 0
- not a cap statement: 41
- waiting for the coordinator's ruling: 0

## Checks against the plan

- File count of the first search outside the three areas: 31 files. The coordinator's count was 31 files: no difference.
- Class (a) rows: exactly the 11 instruction files of Tasks 3 to 6 and `tests/skills/test_workflow_remediation.py:3115` (12 rows).
- Class (d) rows: none. No row waits for a ruling.
- Required rows of the plan: all present. The searches matched every one except `src/superclaude/cli/pipeline/trailing_gate.py:457`, which has its own row. `src/superclaude/cli/reflect/commands.py:302-305` is the row at line 302 (the default of 2 is on line 304). The fixture rows whose `new:` value states a limit of two are C-153 to C-156 (fixture lines 400, 409, 417, 425); their text sits in `ib_agent_core.md` at lines 552, 611, 886 and 906.
- `git status --short -- src tests docs plugins` printed nothing after this file was written.

## Rulings

All from the coordinator's message `msg_f7975693ff0d` (2026-12-26 23:13Z), the reply to the worker's question `msg_fc1a0922d9d3`. The message says of itself: "These are coordinator rulings from the records, not owner Rulings." and "No group is class (a) or (d), so the plan is not revised and Task 3 may start once each row carries its class and this message id."

| Group | Rows | Class | The coordinator's reason, in short |
|---|---|---|---|
| G1 | `src/superclaude/rules/core/ib_agent_core.md` lines 552, 611, 886, 906; `tests/skills/fixtures/review_severity_cap_edits.yaml` lines 400, 409, 417, 425 | (b) | The correction loop per batch of the worker and QA pair, another loop; the 5.0.0 edit set it to 2 on purpose; line 906 documents a script that is not in this repository. Not edited. The coordinator tells the owner that these four lines say two. |
| G2 | `src/superclaude/skills/sc-auggie-review-protocol/refs/remediation-handoff.md` line 87 | (b) | "Same" points to the cap of line 100 in the same file, not to the plan review loop. |
| G3 | same file, line 100 | (b) | The review skill's own loop, driven by the user's choice to refactor. |
| G4 | `docs/designs/surgical-remediation.md` lines 14, 67, 83, 140, 159 | (c) | A dated design record. |
| G5 | `docs/designs/sc-release-testing.md` lines 445, 538, 549, 552 | (c) | The design record's reason for a decision at its date. |
| G6 | `docs/designs/spec-panel-review-loop.md` line 71; `docs/designs/spec-panel-stoprule.md` line 7 | (c) | Design records. |
| G7 | `tests/audit/test_severity_floor_unweakened.py` line 50 | (c) | A dated comment. |
| G8 | `POST-REFLECT-TASK.md` lines 250, 306, 372, 409, 464, 501 | (c) | A finished task record. |
| G9 | `src/superclaude/cli/reflect/commands.py` line 302; `src/superclaude/cli/reflect/config.py` line 297; `docs/guides/reflect-cli-tools-guide.md` lines 418, 542; `docs/user-guide/commands.md` line 1738; `tests/cli/reflect/test_fix_loop.py` lines 69, 70 | (b) | The reflect command's own apply and verify loop. |
| G10 | `src/superclaude/commands/release-prep.md` line 48; `src/superclaude/skills/sc-release-prep-protocol/SKILL.md` line 90; `docs/user-guide/commands.md` line 509; `tests/skills/test_release_prep_recovery.py` line 145 | (b) | That command's own limit. |
| G11 | `src/superclaude/cli/pipeline/trailing_gate.py` line 457 | (b) | The gate's own two attempts in code. |

Every row that waited fits one group: 40 rows, none left over.

## Answer to the owner's question

Yes for the shared review sentence: the 11 instruction files and the one test literal are the only places that still stated the general review cap as two (class (a), 12 rows), and no stale statement of that cap (class (d)) was found elsewhere.
Count per class over 162 rows: (a) 12, (b) 63, (c) 46, (d) 0, not a cap statement 41; none waits (40 rows were ruled by the coordinator in `msg_f7975693ff0d`).
Other places say two on purpose, each for its own loop (class (b)): the release testing fix loop (2 fix cycles, 3 passes, owner decision D6.6); the correction loop per batch of the worker and QA pair in `ib_agent_core.md`, with its four fixture pins; the Augment review skill's loop of refactor requests (2 refactor cycles, two lines); the reflect command's apply and verify loop (default of 2 for `--max-fix-iterations`); the release-prep command's limit of two repairs of a failed check; the pipeline trailing gate's two remediation attempts in code.
History that stays (class (c)): the 5.0.0 release notes, the upgrade table, the review severity developer guide, dated design records, a finished task file, frozen test bases, `old:` fixture values and guards that assert the old words are absent; `.dev/`, `CHANGELOG.md` and `docs/testing/` are counted by folder, not per line.
Limits: this covers only what the three recorded searches and the required rows found; a cap of two written in other words (for example "twice" or "a second attempt"), a number held in code without those words, ignored files and files outside this repository are not seen.
