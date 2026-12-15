# Evidence for the ClickUp skill scale alignment (facts only, read on 15 Dec 2026)

Sources: `origin/integration` at 65a0fe5f1 (14 Dec 2026), read with `git show`/`git grep`; the C-1 build worktree `/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1` (read only); the ClickUp design `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (called DESIGN below).

## E1. Real limits found (a real limit = something that fails or warns)

| Where | Limit | What it covers |
|---|---|---|
| `Makefile` `lint-architecture` (lines 435-451 of the integration Makefile; run by `.github/workflows/test.yml:135`) | a command file over 200 lines warns, over 500 lines is an error | every command file under `src/superclaude/commands/` (not SKILL.md, not refs) |
| `tests/skills/test_coordinator_protocol.py:26,29,30,163,341` | ref 25 lines (unbuilt) or 60 (built); SKILL.md under 200 | the coordinator skill only |
| `tests/commands/test_coordinator_command.py:94` | command at most 100 | coordinator only |
| `tests/commands/test_closeout_command.py:114` | command at most 100 | closeout only |
| `tests/skills/test_closeout_protocol.py:3888` | SKILL.md under 500 | closeout only (its SKILL.md is 127) |
| `tests/skills/test_issue_protocol.py:147` | SKILL.md under 500 | issue only (its SKILL.md is 242) |
| `tests/skills/test_git_protocol.py:296-299`, `tests/commands/test_git_command.py:99` | command 150, SKILL.md 500, each ref 250 | git only |
| `tests/skills/test_implement_unattended.py:42,461`, `test_implement_commit_option.py:19,131`, `test_implement_commit_rules.py:41,162` | SKILL.md at most 230 (215+15); one named ref at most 250 | implement only (its largest ref is 506 lines) |
| `test_release_prep_*`, `test_release_testing_*`, `test_worktrees_command.py:294`, `test_help_command.py:46`, `test_spec_panel_stoprule_unattended.py:85` | 70/80, 95/110/45/90, 110, 200, 500 | each one skill or command |
| none found | brainstorm, workflow, pr-submit, post-release, troubleshoot, reflect: no size assertion (two search patterns) | |

Guidance (a guide, not enforced across skills): `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` integration lines 53 (command about 80-150 lines), 54 (skill about 200-500 lines), 686 (SKILL.md max about 400-500 lines), 688 (at most 2-3 refs loaded at one time), 703 (each ref file about 500-1500 TOKENS), 785 (command about 80-150, with flags, usage, examples, boundaries, Activation), 787 (SKILL.md under 500 lines), 1211-1212 (same). Its own Tier 3 example is a 3,000-line SKILL.md (line 661).

## E2. Exemplar sizes (lines, `origin/integration`)

| Skill | Command | SKILL.md | Refs (count, total, largest, smallest) | Scripts (files, lines) | Templates | Test files |
|---|---|---|---|---|---|---|
| issue | 135 | 242 | 7, 721, 212, 59 | 12, 8151 | 17 | 134 |
| brainstorm | 214 | 440 | 3, 565, 222, 170 | 0 | 0 | 1 |
| workflow | 113 | 117 | 7, 387, 124, 10 | 1, 1827 | 0 | 6 |
| implement | 130 | 224 | 6, 1582, 506, 96 | 2, 1891 | 0 | 12 |
| pr-submit | 132 | 408 | 14, 2225, 431, 64 | 8, 1536 | 0 | 94 |
| post-release | 85 | 350 | 4, 244, 108, 35 | 0 | 2 | 1 |
| troubleshoot | 226 | 711 | 18, 1925, 403, 10 | 0 | 0 | 188 |
| reflect | 315 | 2026 | 12, 2244, 361, 82 | 0 | 0 | 88 |
| closeout | 100 | 127 | 3, 295, 165, 57 | 3, 1794 | 4 | 2 |
| coordinator | 75 | 117 | 10, 134, 36, 8 | 1, 33 | 3 | 8 |
| git | 117 | 110 | 5, 384, 121, 40 | 4, 4642 | 0 | 9 |

SKILL.md sections: issue = Files of this skill, Workers and the spawn rule, Repository and GitHub call rules, Claim mode, Create mode, Return contract (line 126, 60 lines), Error handling (line 186, 36 lines), Will, Will Not. closeout = Files of this skill, Repository and GitHub call rules, Waves, Return contract, Error handling (lines 74-98, scenario table), Will Do, Will Not Do. Command files of closeout, issue and workflow all have an `## Examples` section.

## E3. Where the ClickUp cap lives (file:line)

DESIGN design-spec.md: 67 (D2: SKILL.md at most 127, refs at most 60; cites PLAN-DESIGN D13 and "closeout is 127, counted"), 132 (command at most 100), 191, 193, 194 (layout), 216 (Size limits paragraph: "Long closed tables live in data/, so a ref stays short"; it cites the coordinator's MAX_SKILL_LINES 200 and MAX_BUILT_REF_LINES 60, and says every count is UNVERIFIED), 1248 and 1249 (test rows: command at most 100; router at most 127, refs at most 60), 1306 (R7), 1308 (R9 size: command 100, SKILL.md 127, each ref 60), 1311 (R12), 1325 ("a 127-line router" copied from closeout). Same text in `brainstorm/merged-requirements.md` 49, 51, 52, 676, 677; `design-parts/part-A.md` 69, 96, 155, 157, 158, 179; `part-D.md` 120, 121, 178, 180; `brainstorm/nested/adversarial-1/adversarial/diff-analysis.md:127` (item AG-01, agreed by all three variants); `variant-3-haiku-backend.md:39-40` ("These budgets ... follow the planning design, sections 3, 4 and 13"); variants 1 and 2 at lines 18-19 and 24-26. The ClickUp seed brief (`seed-brief.md`, `brainstorm/seed-brief.md`) has no size number: it came in from the planning design.

Planning design (the source it copied): `docs/designs/sc-iteration-plan.md:43` (D13), `:145` ("the 60-line cap is this skill's own test; the coordinator's test allows 25 for unbuilt and 60 for built"), `:1068` ("the release brief sets 127 as the ceiling").

C-1 build plan `.dev/tasks/to-do/TASK-WF-buildIncrementC1-20261214-150147/TASK-WF-buildIncrementC1-20261214-150147.md`: 336, 339 (SKILL.md at most 127), 351 (each ref at most 60, scaffolds at most 25), 360 ("errors.md at most 60 lines, so keep each row to one short line and put the long sentences only in the data file"), 372, 375 (command at most 100), 384.

Built code (C-1 worktree): `tests/skills/test_iteration_clickup_protocol.py:44-46` (MAX_SKILL_LINES = 127, MAX_REF_LINES = 60, MAX_SCAFFOLD_REF_LINES = 25), `:160`, `:162-163`, `:474` (`test_router_at_most_127_lines_and_each_ref_within_its_cap`), `:583-584`, `:591-593`, `:598`; `tests/commands/test_iteration_clickup_command.py:78` (MAX_LINES = 100), `:224`.

## E4. The built ClickUp skill (C-1 worktree, read only)

Command 87 lines (sections: Triggers, Usage, Outputs, Boundaries, Activation, STOP rules, Related Commands; no Examples, no Options). SKILL.md 98 lines, 9,892 bytes (sections: Rules, Steps, The three waits, Error codes (names only, lines 66-73), Result block, Will Do, Will Not Do). 13 refs of 10 to 50 lines (463 lines, 39 KB total): apply 10, approve 12, derive 43, errors 38, files 50, handmade 35, import 35, intake 44, preview 32, read 41, return-contract 46, rollover 43, texts 34. Scripts: iterclick.py 3,793 lines, lib modules 6,735 lines. data/: error-codes.json 269 lines, api-surface.json 180, vocabulary.json 67, jargon.json 52. Tests: 26,294 lines in 52 Python files.

Comparison: ClickUp SKILL.md 9.9 KB against closeout 18.9 KB, workflow 15.4 KB, issue 41.9 KB, git 9.2 KB, coordinator 10.2 KB. ClickUp refs 39 KB against closeout 43 KB, workflow 51 KB, git 46 KB, issue 132 KB.
