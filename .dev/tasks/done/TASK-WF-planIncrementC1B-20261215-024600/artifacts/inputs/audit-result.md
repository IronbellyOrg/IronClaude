# Result: ClickUp skill (/sc:iteration-clickup) scale alignment

Status: COMPLETE (15 Dec 2026, supervised helper for the IronFlow coordinator, skill B only). Read-only on code; nothing built, nothing committed, no build worktree touched. Result in one line: not good as it is; three tables, the told sentences and the command Examples come back, the size tests go, no replacement number; apply as a small follow-up increment on the C-1 branch BEFORE its pull request opens (C-1 is done and has committed the capped design page and developer guide entry).

## 1. Where the invented limit lives (table)
Where it came from: the ClickUp seed brief has no size number. The three brainstorm variants copied "router at most 127, refs at most 60, command at most 100" from the planning skill's design (`brainstorm/nested/adversarial-1/adversarial/variant-3-haiku-backend.md:39-40`: "These budgets ... follow the planning design, sections 3, 4 and 13"), all three agreed on it (`.../adversarial/diff-analysis.md:127`, item AG-01), and it went unchallenged into the design. The planning design D13 (`docs/designs/sc-iteration-plan.md:43,145,1068`) got it from the coordinator's release brief and from two other skills' own tests (127 is the measured size of sc:closeout's SKILL.md; 60 and 100 are the coordinator skill's own test caps). All paths below are under `.dev/brainstorms/20261210-iteration-clickup-skill/` unless they start with `src/`, `tests/` or `.dev/tasks/`.

| Kind | Path and line | What it says |
|---|---|---|
| Design decision | `design-spec.md:67` (D2) | SKILL.md at most 127 lines, one ref per step group at most 60 lines; cites PLAN-DESIGN D13 and "closeout is 127, counted" |
| Design | `design-spec.md:132` | command at most 100 lines |
| Design | `design-spec.md:191, 193, 194` | layout tree: command 100, SKILL.md 127, refs 60 |
| Design | `design-spec.md:216` | "Size limits" paragraph: command 100, SKILL.md 127, every ref 60, "Long closed tables live in `data/`, so a ref stays short"; also says every count is UNVERIFIED |
| Design, test table | `design-spec.md:1248, 1249` | command test "at most 100 lines"; protocol test "router at most 127 lines, refs at most 60" |
| Design, rules | `design-spec.md:1306` (R7), `:1308` (R9 size: command 100, SKILL.md 127, each ref 60), `:1311` (R12, one ref per step group) | R9 turns the repo guide's "about 80-150 / under 500" into the three numbers |
| Design, copied-from text | `design-spec.md:1325` | "a 127-line router" listed as copied from sc:closeout |
| Design parts (inputs of the design) | `design-parts/part-A.md:69, 96, 155, 157, 158, 179`; `design-parts/part-D.md:120, 121, 178, 180`; `design-parts/brief.md:19` (asks each part to state "size limits") | same text |
| Brainstorm | `brainstorm/merged-requirements.md:49, 51, 52, 676, 677`; `brainstorm/nested/adversarial-1/adversarial/variant-1-opus-architect.md:18-19, 485`; `variant-2-sonnet-analyzer.md:24-26, 436`; `variant-3-haiku-backend.md:39-40`; `diff-analysis.md:127` | the numbers entered here |
| History copies | `review/design-spec-before-*.md` (six snapshots), `review/review-*.md` | frozen copies of earlier design text; not to be edited |
| Build plan (C-1; the package moved to `.dev/tasks/done/` on 15 Dec, the same file) | `.dev/tasks/to-do/TASK-WF-buildIncrementC1-20261214-150147/TASK-WF-buildIncrementC1-20261214-150147.md:336, 339` (SKILL.md at most 127), `:351` (refs at most 60, scaffolds at most 25), `:360` (errors.md "at most 60 lines, so keep each row to one short line and put the long sentences only in the data file"), `:372, 375` (command at most 100), `:384` (protocol test modelled on the planning skill's test, which carries the same caps) | the cap is an acceptance criterion |
| Build plans (C-0) | none | the two C-0 task files hold no size cap (the only "127" hits, lines 75, 86, 99, 109, are line numbers of the work report script) |
| Built test, protocol | `tests/skills/test_iteration_clickup_protocol.py:44-46` (`MAX_SKILL_LINES = 127`, `MAX_REF_LINES = 60`, `MAX_SCAFFOLD_REF_LINES = 25`), `:160`, `:162-163`, `:474` (test name `test_router_at_most_127_lines_and_each_ref_within_its_cap`), `:583-584`, `:591-593`, `:598` (paired negatives) | on branch `clayphi/iteration-clickup-build-c1`, worktree `iteration-clickup-build-c1` |
| Built test, command | `tests/commands/test_iteration_clickup_command.py:78` (`MAX_LINES = 100`), `:224` (assert "more than 100 lines"), `:502` (paired negative) | same branch |
| Published docs (NEW since my first read) | `docs/designs/sc-iteration-clickup.md` lines 65, 130, 189, 191, 192, 214, 1246, 1247, 1304, 1306, 1323, 1412 (committed in a094a4ff2 on 15 Dec 02:22 UTC, pushed); `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:712` ("a router `SKILL.md` (at most 127 lines)", same commit) | the design page is a scrubbed copy of the design; the guide entry is C-1's own wording. Both will reach `integration` with the C-1 pull request unless C-1b fixes them first. No pull request exists yet for the branch (`gh pr list`, 02:40 UTC) |
| CHANGELOG, user guide, routing rows, worker contract, skill and command text, code comments | none | no cap text in `CHANGELOG.md`, `docs/user-guide/commands.md`, `src/superclaude/core/HOW-WE-WORK.md` and its plugin copy, `src/superclaude/core/WORKER-CONTRACT.md`, the skill folder or the command (search of the C-1 head; the two routing tests, `tests/core/test_how_we_work_routing_table.py` and `tests/recommend/test_routing_refresh.py`, assert no size) |
| Shared model it copies | `docs/designs/sc-iteration-plan.md:43, 101, 103, 123, 124, 145, 1068, 1070`; `tests/skills/test_iteration_plan_protocol.py:29-30,145,148,589-590,604`; `tests/commands/test_iteration_plan_command.py:37,149` | skill A's copies; the C-1 plan says its tests copy these |

## 2. The real guidelines and exemplar sizes (table)
All read on `origin/integration` at 65a0fe5f1 (14 Dec 2026) with `git show` and `git grep`. Full tables with line numbers: `evidence.md` (same folder), sections E1 and E2.

**2a. The coordinator's lead, checked.** It is right on every point, with two additions.

| Claim in the lead | What the file really says | Enforced? |
|---|---|---|
| Developer guide lines 53-54: command about 80-150, skill about 200-500 | `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:53` command "~80-150 lines" (a "thin dispatch stub: flags, usage, examples, boundaries, Activation handoff"), `:54` skill "~200-500 lines". Also `:686` SKILL.md "max ~400-500 lines", `:787` and `:1212` "under 500 lines", `:688` "at most 2-3 refs loaded" at one time, `:703` each ref about 500-1500 TOKENS (not lines). Its own Tier 3 example is a 3,000-line SKILL.md (`:661`) | No. It is a guide ("~" figures). No test reads it |
| The guide is not enforced across skills | True. The only repo-wide size check is `make lint-architecture` (`Makefile:435-446` on integration (an earlier draft said 451; the size check ends at 446); CI runs it, `.github/workflows/test.yml:135`): a command file over 200 lines warns, over 500 is an error. It checks command files only: nothing for SKILL.md or refs. Checks 5 and 7 are "NEEDS DESIGN (skipped)" | Yes, for commands only |
| The coordinator skill has its own tests: command 100, refs 60 | `tests/commands/test_coordinator_command.py:94` command at most 100; `tests/skills/test_coordinator_protocol.py:26` (unbuilt ref 25), `:29` (built ref 60), `:30` (SKILL.md under 200), `:163`, `:341`. Those are that skill's own constants, and the planning design says so (`docs/designs/sc-iteration-plan.md:145`) | Only for the coordinator |
| ic-skill-rules-and-models.md (8 Dec) recommended sc-closeout and sc-coordinator as models | Read in full (`/home/coder/workspaces/IronFlow/.dev/brainstorms/20261206-multi-coordinator-desk/ic-skill-rules-and-models.md`). Row R9 (line 21) says "Command size about 80-150 lines; skill about 200-500 lines, SKILL.md under 500 lines", source "dev guide", enforced "Per skill" by the coordinator's two tests. Line 38: "There is no single skill template file in IC"; no repo-wide skill linter (line 126). Line 86 says the 2,990-line adversarial and 2,026-line reflect skills "break the under-500-lines rule" and that the guide's own example is older than its rule. It names closeout (127 lines) and coordinator (117 lines) as models for the coordinator and the Desk, for their structure (thin command, file table, wave table, stub-first, codes both ways, result block last), not for a size. It never says 127, 60 or 100 are limits | Not a rule: a research note |
| Addition 1 | The ClickUp design's R9 row (`design-spec.md:1308`) cites that file's R9 and turns "about 80-150 / under 500" into "command 100, SKILL.md 127, each ref 60". That is the step where the invented cap was made | |
| Addition 2 | The model the file picked (coordinator, 117 lines) has an unbuilt skeleton: its refs are 8 to 36 lines because most waves are "not built" (file line 60). Copying its ref cap for a fully built skill carried a skeleton's size into a finished one | |

**2b. Every real limit found, and where it applies.**

| Limit | Source | Applies to |
|---|---|---|
| Command file: warn over 200, error over 500 | `make lint-architecture`, run in CI | every command file in the repo (the ClickUp command is 87 lines) |
| Command at most 100 / SKILL.md under 200 / built ref at most 60 / unbuilt ref at most 25 | `tests/commands/test_coordinator_command.py:94`; `tests/skills/test_coordinator_protocol.py:26,29,30` | the coordinator skill only |
| Command at most 100; SKILL.md under 500 | `tests/commands/test_closeout_command.py:114`; `tests/skills/test_closeout_protocol.py:3888` | the closeout skill only (its SKILL.md is 127) |
| SKILL.md under 500 | `tests/skills/test_issue_protocol.py:147` | the issue skill only (242 lines) |
| Command 150, SKILL.md 500, each ref 250 | `tests/commands/test_git_command.py:99`; `tests/skills/test_git_protocol.py:296-299` ("size limits (FR-018, NFR-012)": that skill's own requirements) | the git skill only |
| SKILL.md at most 230 (215 plus 15); one ref at most 250 | `tests/skills/test_implement_unattended.py:42,461`; `test_implement_commit_option.py:19,131` (a 15-line growth budget for one change); `test_implement_commit_rules.py:41,162` | the implement skill only (its largest ref is 506 lines, over that 250, because the 250 names one ref) |
| Others: 70/80, 95/110/45/90, 110, 200, 500 | release-prep, release-testing, worktrees command, help command, spec-panel-stoprule command | one skill or command each |
| None | brainstorm, workflow, pr-submit, post-release, troubleshoot, reflect | no size test found (two search patterns over `tests/`) |

**2c. Exemplar sizes (lines).** Scripts column is files and lines.

| Skill | Command | SKILL.md | Refs: count (total, largest, smallest) | Scripts | Templates | Test files |
|---|---|---|---|---|---|---|
| issue | 135 | 242 | 7 (721, 212, 59) | 12, 8,151 | 17 | 134 |
| brainstorm | 214 | 440 | 3 (565, 222, 170) | 0 | 0 | 1 |
| workflow | 113 | 117 | 7 (387, 124, 10) | 1, 1,827 | 0 | 6 |
| implement | 130 | 224 | 6 (1,582, 506, 96) | 2, 1,891 | 0 | 12 |
| pr-submit | 132 | 408 | 14 (2,225, 431, 64) | 8, 1,536 | 0 | 94 |
| post-release | 85 | 350 | 4 (244, 108, 35) | 0 | 2 | 1 |
| troubleshoot | 226 | 711 | 18 (1,925, 403, 10) | 0 | 0 | 188 |
| reflect | 315 | 2,026 | 12 (2,244, 361, 82) | 0 | 0 | 88 |
| closeout (model) | 100 | 127 | 3 (295, 165, 57) | 3, 1,794 | 4 | 2 |
| coordinator (model) | 75 | 117 | 10 (134, 36, 8) | 1, 33 | 3 | 8 |
| **ClickUp, built so far (C-1 worktree)** | 87 | 98 | 13 (463, 50, 10) | 12 python files (one empty), 10,528 lines | 14 (plus 4 data files) | 52 |

How exemplar SKILL.md files are organised: issue = Files of this skill, Workers and the spawn rule, Repository and GitHub call rules, Claim mode, Create mode, Return contract (line 126, about 60 lines), Error handling (line 186, about 36 lines), Will, Will Not. closeout = Files of this skill, Repository and GitHub call rules, Waves, Return contract, Error handling (lines 74-98, a table of scenario and behaviour), Will Do, Will Not Do. workflow = vocabulary, grounding, Waves 0 to 5, Will / Will Not. The exemplar designs write "under 500 lines" for SKILL.md (`docs/designs/sc-issue-command.md:380`), a figure from the guide, not a copy of a sibling's number.

## 3. What the cap changed
I tested every claim against the files (analysis: `brainstorm/merged-requirements.md` sections 1 and 2). The cap moved or dropped three things. It did not touch the rest.

**Caused by the cap (these come back):**

| What | Evidence |
|---|---|
| The table of the skill's files left `SKILL.md` for `refs/files.md`; `SKILL.md:27` is only a pointer. Closeout, issue and coordinator keep it in `SKILL.md` with a "Loaded or used" column | planning design `docs/designs/sc-iteration-plan.md:145` ("so it fits the 60-line cap"); closeout `SKILL.md:27-44`, issue `:24-31`, coordinator `:19-37` |
| The 32 error codes are names only (`SKILL.md:62-73`); no table of what happens. 9 of the 10 exemplars keep an error or stop table in `SKILL.md` (issue 186, closeout 74, coordinator 85, implement 33, pr-submit 382, brainstorm 396, post-release 294, troubleshoot 651, reflect 115); only workflow keeps its stop codes in a ref | same planning design line; the developer guide asks for the table (lines 1250, 1294) |
| "What the person is told" for each code sits only in `data/error-codes.json`; the ref `refs/errors.md` has four columns without it. The C-1 plan says so in terms: "at most 60 lines, so keep each row to one short line and put the long sentences only in the data file" | C-1 plan line 360; design line 244 had promised the sentence in the ref |

**Found in review, made worse by the placement:** nothing prints that sentence to the person. The driver sets an empty `escalations` list on an ordinary stop (`scripts/iterclick.py:908`) and reads only `exit` and `kind` of the data. After `E-CLK-NO-TOKEN` the person would see the code and the next command only.

**Not caused by the cap:** the missing `## Examples` in the command (87 lines, room for it; the design copied the coordinator command's section list, which has none); the one-ref-per-step split (the developer guide asks for refs loaded on demand per wave; the split follows what each step needs); the return-contract section (closeout does the same: a paragraph plus a ref); the scripts (10,528 lines in 12 files, against issue 8,151 lines in 12 files and git 4,642 in 4; the largest single file, `iterclick.py` at 3,793 lines, is bigger than any exemplar script, which no rule governs); the 26,294 lines of tests (the exemplar shape: paired failing cases, file table both ways, codes both ways); the two 10 and 12 line scaffold refs (`apply.md`, `approve.md`), which carry a useful instruction and never hit the 25.

**Measured against the exemplars:** `SKILL.md` is 98 lines and 9.9 KB; closeout 18.9 KB, workflow 15.4 KB, issue 41.9 KB, git 9.2 KB, coordinator 10.2 KB. The 13 refs total 39 KB; closeout 43, workflow 51, git 46, issue 132. So the skill's instruction text is of the size of git and coordinator and well below issue and closeout, which carry more per-scenario text.

**Nothing else the cap bent in the registration:** the routing row, worker-contract line, CHANGELOG and user guide rows carry no size (search of the C-1 head).

## 4. Verdict
**Not good as it is, and not a rebuild.** The shape is right (thin command, protocol file, refs per step, scripts for what must be exact, templates, data, tests with paired failing cases). It is short of three tables in `SKILL.md`, the told sentences in `refs/errors.md` and Examples in the command, and its tests carry four size checks that must go. No script and no template changes. No replacement number is set anywhere: the design says so in words, and a number may appear only as a measured fact.

**Timing that needs the coordinator now.** C-1 is finished (package in `.dev/tasks/done/`, ledger `FINAL: pass`) and committed and pushed as a094a4ff2 and aa3a0d3c6, with the capped design page and the capped developer guide entry inside. No pull request exists yet for `clayphi/iteration-clickup-build-c1` (checked 02:40 UTC). If the C-1 pull request opens before the follow-up lands, the invented numbers reach `integration` in a public design page and in the developer guide. Do not edit the finished C-1 plan (the plan executor stops with `E-PLAN-CHANGED`). The follow-up is a new small increment, C-1b, on the same branch before the pull request (Way 1, recommended), or its own branch after the merge (Way 2; never stacked).

| # | File | What changes | Why |
|---|---|---|---|
| 1 | `SKILL.md` (skill folder `src/superclaude/skills/sc-iteration-clickup-protocol/`) | add `## Files of this skill` (path, "Loaded or used"); replace `## Error codes` (names only) with `## Error handling`: a rule for a stop plus an eleven-row scenario matrix naming all 32 codes; fix lines 9, 20 and 27; keep line 21 and the heading `## Result block` | the cap pushed both tables out; no script prints a told sentence, so the session must |
| 2 | `refs/errors.md` and `data/error-codes.json` | add a Told column equal to the data; reword five told sentences that promise something this version lacks (`E-CLK-PLAN-NOT-READY` collides with the turn-end marker test, `E-CLK-RATE-LIMITED`, `E-CLK-UNMAPPED-MATCH`, `E-CLK-DUPLICATE-FOUND`, `E-CLK-AMBIGUOUS`); keep the phrase "plan-run and S9 variants" | the plan's cap instruction left the ref without the sentence |
| 3 | `refs/files.md`, `refs/rollover.md` line 3, Steps table S4 row | files.md keeps the run and state table only; settle that rollover.md is read at S2 and S4 (three texts disagree today) | one author per table; one load rule per ref |
| 4 | `src/superclaude/commands/iteration-clickup.md` | add `## Examples` (four start forms) | the guide lists examples as part of a command; 8 of 11 exemplar commands have it; not cap-caused |
| 5 | `tests/skills/test_iteration_clickup_protocol.py`, `tests/commands/test_iteration_clickup_command.py` | delete the size constants and checks and their paired failing cases (protocol 44-47, 158-165, 474-475, 582-601; command 78, 224, 502); add heading, Files-table, Steps-versus-Files, error-matrix, lead-sentence, scaffold-wording and Examples checks, each with a failing case; count asserts become named-list set checks | the numbers are invented; structure is what the exemplar tests check |
| 6 | `docs/designs/sc-iteration-clickup.md` | patch the cap blocks in place; never re-copy | a re-copy would put the scrubbed real ClickUp ids back |
| 7 | `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:712` | delete "(at most 127 lines)" | C-1 wrote the cap into the guide |
| 8 | the design (`design-spec.md`, both identical copies) | the wording of `revised-design.md` section 3 | the design is where the caps entered |
| 9 | the C-2 and C-3 plans (not written) | write them from the revised design; every new code gets a matrix row | keeps the caps from coming back |
| 10 | backlog, not part of C-1b | the driver prints the told sentence in `escalations` on an ordinary stop (`iterclick.py:908`); then the lead sentence goes | a script line cannot be skipped; a session read can |
| 11 | skill A (the planning skill), separate | same caps in `tests/skills/test_iteration_plan_protocol.py:29-31`, `tests/commands/test_iteration_plan_command.py:37`, `docs/designs/sc-iteration-plan.md` | the ClickUp tests import nine names from the planning test module: it must keep them and `_section(text, start, end)` |

**What stays (checked):** the thin command and Activation, the router with its step table, one ref per step group (13 refs, no merge, no split), the driver plus library, data files, stub-first templates, the result block and its heading, Will Do and Will Not Do, the 64 KB team-file bound and the page limit (runtime guards, not size rules), the token-never-leaks, no-write, return-contract and API-fact tests, and every design decision other than D2, R7, R9 and R12.

**Owner choices (my recommendation first):** Way 1 over Way 2; keep the 32-code and 14-template lists as named sets and drop the bare numbers (the owner may prefer to keep exact counts); whether to restore the planning read-contract paragraph in `refs/return-contract.md` (restore only what a census against `lib/inputs.py` proves); not to split `iterclick.py`; take up the driver change as a backlog issue after C-1b.

## 5. Revised design file
`/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-iteration-clickup-scale-alignment/revised-design.md` (written by `/sc:design`, unattended, design only). It replaces D2, R7, R9, R12, the command row, the layout, the "Size limits" paragraph, the router paragraph, the two size rows of the test table, adds DV-R9, and names every other place. Every other decision stays.

The analysis behind it, all under `.../20261215-iteration-clickup-scale-alignment/`:
- `evidence.md` (facts with file and line) and `brainstorm/seed-brief.md`
- `brainstorm/merged-requirements.md` (the merged spec, 480 lines; the full reasoning, tables and risks)
- `brainstorm/nested/adversarial-1/adversarial/` (three variants, `diff-analysis.md`, `debate/` rounds 1 and 2, `debate-transcript.md`, `invariant-probe.md`, `base-selection.md`, `refactor-plan.md`, `merge-log.md`)

Run through the SC workflow: `/sc:brainstorm` (depth standard, codebase on, unattended; three variants by opus, sonnet and haiku; debate, probe, merge) then `/sc:design`. I did not run `/sc:workflow` or `/sc:implement`, and `/sc:troubleshoot` was not needed.

## 6. What I could not verify
- **No test was run** (read-only run). Every pass or fail statement is a criterion for C-1b, not an observation.
- **The 10,528 lines of scripts were not read.** "Scripts are the right place" rests on structure, the review trail of the C-1 refs task and the exemplars' own split, not a code review.
- **The final sentences** of the matrix rows, the rule for a stop and the five reworded told sentences are not written: they must be written from the refs and the driver and checked one by one.
- **Debate method limits (recorded in `adversarial/merge-log.md`):** the second position-bias pass was not run; the scoring layer was counted by hand; the invariant probe's 3 HIGH and 12 MEDIUM findings were repaired in the merge plan, not argued in a third round; the debate transcript holds digests and points to the round files; the three variants were scored in one order, and the base choice (sonnet analyzer over opus architect, 0.922 to 0.914) was decided on points won in the debate.
- **The exemplar `SKILL.md` files** were re-read by me and the variants for the headings and tables cited, but the invariant probe and the "9 of 10 exemplars keep an error table" count rest on section headings for four skills (brainstorm, pr-submit, troubleshoot, reflect).
- **No size test in six exemplar skills** (brainstorm, workflow, pr-submit, post-release, troubleshoot, reflect) rests on two search patterns over `tests/`; other test folders such as `tests/pr_submit/` were searched by the first pattern only.
- **GitHub:** I read PR 1322 (open) and listed pull requests for the C-1 branch (none) with `gh`, read only. State moves fast: re-check before acting.
- **A different problem seen, not pursued:** `refs/texts.md:5` says the real planning `worker` verb takes a wave number, not the step arguments this skill passes, so a real S3 can stop with `E-CLK-WORKER-STALLED` (already marked UNVERIFIED in the skill). Nothing to do with size.
- **Skill A (planning skill) was not examined by me**; I only list its copies of the cap and the test-module coupling.
- **The ClickUp skill was never run against live ClickUp** in this work; the pending live-read facts of `data/api-surface.json` stay open.
