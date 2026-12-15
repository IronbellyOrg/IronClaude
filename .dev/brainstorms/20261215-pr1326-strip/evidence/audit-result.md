# Skill A (iteration planning, /sc:iteration-plan): scale alignment result

Status: complete. Written for the IronFlow coordinator, 15 Dec 2026. Read-only run: nothing built, no code changed, no branch or worktree of the builders touched (the built skill was read with `git show`); everything written is under this folder.

Answer in one line: the skill is **not good to go as it is**. The cap moved the file table and error table out of `SKILL.md`, left the selection, map and other rules only in code, and left the command without Options and Examples; the design and two tests carry the invented numbers. The change list is in section 4 and the revised design is `revised-design.md` in this folder (section 5). Your lead on the guidance and the 8 Dec research file is answered in section 2.2.

## 1. Where the invented limit lives

Paths: `DS` = `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261209-iteration-planning-skill/`. `I1` and `I2` = the build worktrees `iteration-plan-build-i1` and `iteration-plan-build-i2`, read from their last commits (`dac38dd9c` and `c02e68b0e`), not from the uncommitted edits the I-2 builder is still making. Line numbers were read in this run.

The numbers invented: `SKILL.md` at most 127 lines, each ref at most 60, an unbuilt ref at most 25, the command at most 100, the router's error-code list at most 7 lines. The 127 is the length of `sc-closeout-protocol/SKILL.md`; the 100 and the 25 and 60 are the numbers one skill's own test uses (the coordinator skill); none of them is a repo rule (section 2).

| Where | Path : line | What it says |
|---|---|---|
| Source of the rule | `/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/00-SHARED-CONTEXT.md:42` | The coordinator's own correction: "there is NO size ceiling ... never a rule of the owner or the repo". The original line (127 and about 100) was digested as binding in `DS/digests/G-other-sources-and-ic-history.md:49` |
| Seed brief | `DS/seed-brief.md:27`, `:60`, `:68` | "size ceilings from the release briefs (SKILL.md at most 127 lines, command about 100)"; question 12 "under the 127-line ceiling"; the "500-line rule" mention |
| Digest and context | `DS/digests/G-other-sources-and-ic-history.md:49`; `DS/enrichment/codebase-context.md:20` | The ceiling recorded as binding; the exemplar line counts (127, 117, 110, 117, 242, 377, 354) listed next to it |
| Merged requirements | `DS/merged-requirements.md:35` (command at most 100), `:36` (SKILL.md at most 127, "the ceiling of sc-closeout-protocol"), `:1132`, `:1134`, `:1136` (question 12 and its recommendation) | The cap written as a requirement |
| Design, decision row | `DS/design-spec.md:45` (D13) | "`SKILL.md` is a router of at most 127 lines; each ref holds one wave in at most 60 lines; long tables live in `data/`" |
| Design, identity and layout | `DS/design-spec.md:103` (command 100), `:105` (127; says the coordinator test caps below 200 and still picks 127), `:125`, `:126` (layout comments) | Caps in the identity table and the folder layout |
| Design, "keep the router inside its budget" | `DS/design-spec.md:145`, `:147` | Moves the file table to `refs/files.md`, lists error codes by name only (at most 7 lines), puts long tables in `data/` "so a ref stays at 60 lines"; builds an 87-line estimate; calls the 60 "this skill's own test" |
| Design, rule table | `DS/design-spec.md:832` (R7 at most 100), `:834` (R9 "Command 100, SKILL.md 127, each ref 60 lines (D13)") | Rewrites the repo rule R9 ("command about 80 to 150, skill about 200 to 500", see section 2) into the cap |
| Design, models | `DS/design-spec.md:853` (coordinator "Not copied: ... its 200-line cap"), `:854` (closeout "its 127-line SKILL.md") | Treats the closeout's size as a model |
| Design, question 12 | `DS/design-spec.md:1068`, `:1070`, `:1072` | "one skill under the 127-line ceiling"; "the release brief sets 127 as the ceiling" |
| Design, risk row | `DS/design-spec.md:1204` | "The 127 and 60 line limits are estimates until files exist ... overflow rule: error table to `refs/errors.md`" |
| Design result | `DS/result.md:33` | Summary says "a router of 127 lines at most ... 60 lines at most each" |
| Design copy that ships | `I2:docs/designs/sc-iteration-plan.md` lines 43, 101, 103, 123, 124, 143, 145, 830, 832, 851, 852, 1066, 1068, 1070, 1202 | Same text as `design-spec.md`, two lines earlier |
| Build plan I-1 (done) | `I1:.dev/tasks/done/TASK-WF-buildIncrementI1-20261212-053710/TASK-WF-buildIncrementI1-20261212-053710.md:335`, `:339`, `:346` | "SKILL.md ... at most 127 lines"; "`wc -l` of SKILL.md at most 127 and of every built ref at most 60 (unbuilt refs at most 25)"; "command ... at most 100 lines" |
| Build plan I-2 | `I2:.dev/tasks/to-do/TASK-WF-buildIncrementI2-20261214-193955/TASK-WF-buildIncrementI2-20261214-193955.md:28`, `:52`, `:73`, `:84`, `:133`, `:307` | "Line caps of section 13"; each built ref "within 60 lines"; "each within its line cap" |
| Protocol test | `I2:tests/skills/test_iteration_plan_protocol.py:29-31` (`MAX_SKILL_LINES = 127`, `MAX_REF_LINES = 60`, `MAX_UNBUILT_REF_LINES = 25`), `:144-149` (the asserts, inside `check_layout`), `:473` (`test_layout_and_size_caps`), `:588`, `:594`, `:603` (three negative tests: a ref over the cap, an unbuilt ref over its cap, a router over 127) | Static tests that fail above the caps |
| Command test | `I2:tests/commands/test_iteration_plan_command.py:37` (`MAX_LINES = 100`), `:149` (the assert, inside `check_text_rules`), `:190` (`test_size_worker_rule_and_no_literal`), `:307` (a long-file negative) | Static test that fails above 100 lines |
| History copies | `DS/review*/design-spec-before-*.md`, `DS/nested/adversarial-1/**`, `DS/design-parts/*`, `DS/release-pieces-parts/3-coordinator-project.md` | Older drafts carrying the same text (a broad search for the numbers found hits in 73 files of the design folder; most are these snapshots). No action: they are history; the revised design replaces `design-spec.md` |

Searched and found no cap text: `I2:CHANGELOG.md` (the I-1 and I-2 entries), `I2:docs/user-guide/commands.md` row and section of `/sc:iteration-plan`, `I2:docs/user-guide/agents.md`, `I2:src/superclaude/core/HOW-WE-WORK.md:303`, `I2:src/superclaude/core/WORKER-CONTRACT.md:24`, `iterplan-worker.md` (54 lines), `iterplan-worker-guard.sh`, and the tests of the guard and the scripts. Those carry no size or file-count limit (the guard lists and the "files.md equals the folder" test are completeness checks, not caps).

## 2. The real guidelines and the exemplar sizes

Repo checked: branch `clayphi/iteration-planning-skill` at `8ba750f63` (same files as `origin/integration` for these skills). The installed copies under `~/.claude/skills` and `~/.claude/commands/sc` have the same line counts for all ten exemplars below (read with `wc -l`). Paths are under `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/`.

### 2.1 Every limit that is real, and where it applies

| Limit | Source (read) | Applies to | Enforced by |
|---|---|---|---|
| Command "typical size" about 80 to 150 lines | `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:53`, `:777`, `:1202` | Any command, as guidance ("~", "Typical Size" column) | Nothing repo-wide; brainstorm (214), troubleshoot (226) and reflect (315) are above 150 with no failure |
| Skill "typical size" about 200 to 500 lines; `SKILL.md` "max ~400-500"; "under 500 lines (behavioral intent only)" | same guide `:54`, `:678`, `:779`, `:1203` | Any `SKILL.md`, as a checklist item and a do-rule | No repo-wide test. `sc-troubleshoot-protocol` (711) and `sc-reflect-protocol` (2026) are over it and nothing fails |
| A ref file costs about 500 to 1500 tokens | same guide `:695` (token budget table) | Refs, as an estimate for loading cost | Nothing. It is a lower-to-upper estimate, not a cap |
| Command above 200 lines: warning; above 500 lines: error | `Makefile:398-411` (`lint-architecture`, "Check 3/4"); run in CI by `.github/workflows/test.yml:133-135` | Every file in `src/superclaude/commands/` | `make lint-architecture` (a real, repo-wide limit, for commands only). The same target checks that a command with `## Activation` has a matching skill folder (Check 1, `:368-380`), that a protocol skill has a command (Check 2, `:381-394`), the `## Activation` heading (Check 6), the skill frontmatter fields (Check 8, `:430-437`) and the `-protocol` name (Check 9). It has no check on `SKILL.md` or ref length |
| `SKILL.md` below 500 lines | `tests/skills/test_issue_protocol.py:147`; `tests/skills/test_closeout_protocol.py:3804`; `tests/skills/test_git_protocol.py:297` (at most 500) | Those three skills only | Their own tests |
| Command at most 100 lines | `tests/commands/test_closeout_command.py:92`; `tests/commands/test_coordinator_command.py:94` | Those two commands only | Their own tests. Other commands: git at most 150 (`tests/commands/test_git_command.py:99`), worktrees 110 (`tests/commands/test_worktrees_command.py:294`), help 200 (`tests/commands/test_help_command.py:46`) |
| `SKILL.md` below 200; ref at most 25 (a scaffold) or 60 (a built ref, waves 0 and 9 only) | `tests/skills/test_coordinator_protocol.py:26-30`, `:341` | `sc-coordinator-protocol` only. The 25 and the 60 exist because its refs are scaffolds: the file's own comment says "issue 785 built wave 0, issue 784 built the wave 9 result block; every other ref is a short scaffold" (`:27-28`) | Its own test |
| Ref at most 250 lines | `tests/skills/test_git_protocol.py:299` | `sc-git-protocol` only | Its own test |
| Nothing else | A search of all of `tests/` for a line-count assert (`splitlines() <= n`, `MAX_*LINES`) found only the asserts named in this table, `tests/core/test_codegraph_guide.py:56` (120 lines, one core doc) and two unrelated screen-render tests in `tests/observe/` | | |

What this shows:
- **There is no repo rule at 127, at 60, or at 25 for a skill other than the coordinator's scaffold refs.** 127 is only the current length of `sc-closeout-protocol/SKILL.md`, and that skill's own test says "below 500".
- **Only 1 of the 8 skills Clay named has any size test at all:** `sc-issue-protocol` (below 500). Brainstorm, workflow, implement, pr-submit, post-release, troubleshoot and reflect have none (searched `tests/skills`, `tests/commands`, `tests/pr_submit`, `tests/troubleshoot` and every other test folder).
- **The "500-line rule"** in `seed-brief.md:68` comes from the developer guide (`:678`, `:779`, `:1203`) and, for commands only, from the `Makefile:398-411` hard limit. It is written guidance for `SKILL.md`, with no check behind it.
- The project `CLAUDE.md` and the core files (`src/superclaude/core/*.md`) contain no size rule for skills or commands (searched for line, size and 500 wording; no hit).

### 2.2 The lead from the coordinator (checked, not taken as settled)

| Claim | What I found |
|---|---|
| "The guidance is in the developer guide around lines 53 to 54: command about 80 to 150, skill about 200 to 500, SKILL.md under 500" | True. `...Commands-Skills-Agents.md:53-54`, and again at `:678`, `:777`, `:779`, `:1202`, `:1203`. It is a "Typical Size" column with "~" and a checklist, not a test |
| "That guidance is not enforced across skills" | True for skills (no test or lint measures `SKILL.md` or refs repo-wide). One correction: commands are measured repo-wide by `make lint-architecture` (warn above 200, error above 500, `Makefile:398-411`, run in CI at `test.yml:133-135`). The earlier trace missed it, and so did the 8 Dec research file (it says "IC has no repo-wide skill linter", `ic-skill-rules-and-models.md:126`, true for skills only) |
| "The coordinator skill has its own tests that cap its command at 100 and refs at 60" | True, with two details that matter. The command cap 100 is in `test_coordinator_command.py:94`. The refs cap is 60 only for the two built waves and 25 for every scaffold (`test_coordinator_protocol.py:26-30`), and its `SKILL.md` cap is 200 (`:30`, `:341`). The closeout skill's command test also has 100 (`test_closeout_command.py:92`), but its `SKILL.md` test says below 500 |

What `.dev/brainstorms/20261206-multi-coordinator-desk/ic-skill-rules-and-models.md` (in `/home/coder/workspaces/IronFlow/`, 129 lines, written 8 Dec, read in full) really says:
- Its rule row R9 (`:21`) is "Command size about 80-150 lines; skill about 200-500 lines, SKILL.md under 500 lines and holds WHAT and WHEN only", enforced "per skill". It never says 127 and never says 60 for refs as a rule.
- It recommends `sc-coordinator-protocol` as the structural model (`:66-75`) and `sc-closeout-protocol` for the script-decides split (`:77-82`). It describes the coordinator's thin command as "at most 100 lines" (`:67`) as a feature of that one command, and for a new skill says "Keep SKILL.md under 500 lines with a wave table and lazy refs from day one" (`:96`). It notes the coordinator's body "is still mostly scaffolding" (`:60`), which is why its refs are tiny.
- It says the two largest skills "break the under-500-lines rule (R9) themselves" and are not models (`:86`).
- So the iteration design's row R9 (`design-spec.md:834`, "Command 100, SKILL.md 127, each ref 60") is not what that file says. The design's R-numbers are copied from this file, and R9 was rewritten. The 127 came from the release brief, the 100 and 60 from reading the coordinator's tests (design line 147 says so).

### 2.3 The exemplars: size and shape

Lines (`wc -l` of the repo file). "Refs" = number, total lines, longest. "Scripts" = files and lines. All read from `src/superclaude/{commands,skills}/` on this branch.

| Skill | Command | `SKILL.md` | Refs | Scripts, templates, data | Size test |
|---|---|---|---|---|---|
| sc:issue | 135 | 242 | 7, 716, 212 | 12 scripts, 7,781 lines; 17 templates; 1 data file | `SKILL.md` below 500 |
| sc:brainstorm | 214 | 440 | 3, 565, 222 | none | none |
| sc:workflow | 113 | 117 | 7, 344, 97 | 1 script, 1,428 lines | none |
| sc:implement | 108 | 221 | 5, 1,422, 506 | 1 script, 610 lines | none |
| sc:pr-submit | 126 | 377 | 14, 1,955, 319 | 8 scripts, 1,454 lines | none |
| sc:post-release | 85 | 354 | 4, 270, 134 | 4 templates, 319 lines | none |
| sc:troubleshoot | 226 | 711 | 18, 1,925, 403 | none | none |
| sc:reflect | 315 | 2,026 | 12, 2,244, 361 | none | none |
| (model) sc:closeout | 99 | 127 | 3, 242, 114 | 3 scripts, 1,587 lines; 4 templates | `SKILL.md` below 500; command at most 100 |
| (model) sc:coordinator | 75 | 117 | 10, 134, 36 (scaffolds) | 1 script, 33 lines; 3 templates | `SKILL.md` below 200; refs 25 or 60; command at most 100 |
| (model) sc:git | 117 | 110 | 5, 384, 121 | 4 scripts, 4,642 lines | command at most 150; `SKILL.md` at most 500; refs at most 250 |
| **Built iteration skill (I-2 commit `c02e68b0e`)** | **79** | **98** | **18, 452, 45** | **30 Python files, 16,071 lines; 18 templates; 6 data files** | **`SKILL.md` at most 127; refs at most 60 or 25; command at most 100 (invented)** |

How the exemplars organise `SKILL.md` (headings read with `grep '^## '`):
- `sc-issue-protocol`: Files of this skill (`:24`), Workers and the spawn rule, Repository and GitHub call rules, Claim mode, Create mode, Return contract (`:126`), Error handling (`:186`), Will, Will Not.
- `sc-closeout-protocol`: Files of this skill (`:28`), Repository and GitHub call rules, Waves (`:57`), Return contract (`:70`), Error handling (`:74-98`, the scenario table), Will Do, Will Not Do. Its test requires the headings `## Will Do`, `## Will Not Do`, `## Error handling` (`test_closeout_protocol.py:3802`).
- `sc-coordinator-protocol`: Files of this skill (`:19`), Wave 0, Waves (`:53`), Allowed Orca commands, Stub-first output files, Error handling (`:85`), Will Do, Will Not Do. Its test requires `## Will Do`, `## Will Not Do`, `## Error handling` and `## Waves` (`test_coordinator_protocol.py:336-337`).
- Larger ones (`brainstorm`, `pr-submit`, `post-release`, `troubleshoot`): Purpose or Purpose and Identity, Required Input with STOP rules, the wave steps in the body, Output or Return Contract, Error Handling, Will Do and Will Not Do.
- Refs: read one per wave; `implement/refs/retry.md` is 506 lines, `troubleshoot/refs/diagnosability-audit.md` 403, `reflect/refs/grader-extensions.md` 361. None has a size test except git (250) and the coordinator scaffolds.

How they register and are tested: a command in `src/superclaude/commands/<name>.md` with `## Activation` that names `Skill sc:<name>-protocol`; a skill folder `src/superclaude/skills/sc-<name>-protocol/` with `SKILL.md` frontmatter `name`, `description`, `allowed-tools`; `make sync-dev` copies both to `.claude/`; `make lint-architecture` (Checks 1, 2, 6, 8, 9) and `make verify-sync` run in CI; a row in `src/superclaude/core/HOW-WE-WORK.md`, its byte-copy in `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, a section in `docs/user-guide/commands.md` and a `CHANGELOG.md` entry. Tests are one or more files per skill (files that name the skill or its command: issue 48, workflow 25, reflect 25, troubleshoot 24, implement 33, pr-submit 19, brainstorm 9, git 9, coordinator 6, closeout 6, post-release 5), a command test and a protocol test for the newer ones, with paired negative tests in the coordinator and closeout style.

## 3. What the cap changed

Built skill read at I-2 commit `3a6f88418` (`git show`; same sizes as `c02e68b0e`): `SKILL.md` 98 lines, command 79, 18 refs of 12 to 45 lines (452 in all), 30 Python files with 16,071 lines, 6 data files, 18 templates, 51 test files. Cause table of 20 effects (from the analyzer variant of the debate, each checked against file and line; the full table is in `brainstorm-report/merged-requirements.md` section 2): 8 trace to the cap or to its wording ("a router only", "one wave per ref", "long tables live in `data/`"), 3 are unclear, 9 are not cap effects.

| What the cap did | Evidence | Verdict |
|---|---|---|
| File table moved out of `SKILL.md` into `refs/files.md`, which no wave reads | `DS:145` ("so it fits the 60-line cap"); built `SKILL.md:15`; exemplars keep it in `SKILL.md` (closeout `:28`, issue `:24`, coordinator `:19`) | Cap |
| Error table moved out into `refs/errors.md`; `SKILL.md` lists 37 code names only | `DS:145`, `DS:1204` ("overflow rule"); built `SKILL.md:63-73`; closeout and coordinator tests require `## Error handling` | Cap |
| `SKILL.md` has no purpose, no inputs, no definition of `<run dir>`, `<id>`, `<checkout>` | `DS:105` "a router only"; built `SKILL.md:15`; terms defined only in `iterplan.py:240-242`, `:812-815` | Cap wording |
| The shared worker loop sits in wave 2's ref and three refs point to it | `refs/cards.md:3-8`; `DS:45` "each ref holds one wave" | Cap wording |
| The 16 selection rules exist only in code; `refs/select.md:9` says it "does not restate the rules"; the design said they live in `data/` but `data/` holds only the reason words | `DS:147`; `selection.py:151-261` | Cap wording |
| The 26 work-map checks exist only in code | `refs/map.md:19`; `mapcheck.py:44-618` | Cap (arithmetic) |
| Command has no Options and no Examples (seven of eight exemplar commands have Options) | `DS:103` (100 lines, order copied from the one exemplar without them) | Cap |
| Two static tests assert the numbers | `tests/skills/test_iteration_plan_protocol.py:29-31`, `:144-149`, `:588-606`; `tests/commands/test_iteration_plan_command.py:37`, `:149` | Cap |
| Write-plan rules, terms, assign rule 7 | `writeplan.py:385-449`; `refs/assign.md:15` against `assignment.py:331` (rule 7 is described wrongly) | Unclear |
| Hard-edge sources missing; the REQ citation in `refs/apply.md:8-9`; stale `refs/map.md:12`; wrong `refs/cards.md:19`; no test ties a rule table to the code | `selection.py:353-383`; `refs/apply.md:8-9` | Not the cap (found on the way) |
| 16,071 lines of Python | `sc-issue-protocol` has 7,781, `sc-git-protocol` 4,642; the no-shell reason is the quoting defects of the earlier runs (`DS:421`); about 2,700 lines carry rule logic | Not the cap |
| 18 refs, one per wave; six data files; the review loop; the worker agent and guard | Follow the coordinator pattern and the design's own rules | Not the cap |

Against the exemplars: the refs are not packed denser than theirs (average 98 characters a line, against closeout 137, workflow 107, issue 179), so the cap changed what is where and what is missing, not how tightly it is written. What the exemplars have and the built skill lacks: `## Files of this skill` and `## Error handling` in `SKILL.md`; a purpose and an inputs part; the rule sets that only the code holds; Options and Examples in the command and in the user guide section. Test shape: the exemplar tests check required headings, the file table and the error table both ways, with paired negatives; the built tests have the shape but check the tables in two refs and add three size negatives.

## 4. Verdict

**Not good as it is.** The skill's design is sound (waves, waits, worker confinement, review loop, approval and write safety, the Python driver) and all of that stays. What must change, in this order. Ids are those of `brainstorm-report/merged-requirements.md` section 4; the exact replacement texts are in `revised-design.md`. No replacement limit is introduced anywhere.

| # | File | What | Why |
|---|---|---|---|
| 1 | `SKILL.md` | Add a purpose paragraph (keeping both command paths), `## Inputs` (command forms plus a Term table), the spawn call form and retry rule in Rules, `## Files of this skill`, `## Return contract` (renamed), `## Error handling` (the 37-row table) | Exemplar shape; the cap moved these out (S-1 to S-4, S-6, S-7) |
| 2 | `SKILL.md` Term table | `<run dir>` is an absolute path with `~` expanded (otherwise every worker is refused); `<run-id>` is the folder name, `--session <id>` the session id | Probe finding rated high: `iterplan.py:412`, `state.py:80`, `iterplan-worker-guard.sh:197-199` |
| 3 | `refs/files.md`, `refs/errors.md` | Delete; also remove their two stale local copies under `.claude/` so `make verify-sync` passes (never staged) | Content moves to `SKILL.md` (S-8, R-2) |
| 4 | `refs/select.md`, `refs/map.md` | Write the 16 selection rules and the 26 map checks as tables from the code; fix the stale line `map.md:12` | Rules existed only in code (S-9, S-11) |
| 5 | `refs/assign.md`, `dependencies.md`, `approve.md`, `apply.md`, `cards.md` and its three pointers | Correct assign rule 7 and add light profile, ceiling, theme-owner basis and the split rules in their own table; add hard-edge sources; add write-plan rules (in words, never the Approved write); reword the REQ citations; cut the duplicate spawn step and fix `cards.md:19` | Drift found while checking the cap effects (S-10, S-12 to S-15) |
| 6 | `commands/iteration-plan.md` | Add `## Options` and `## Examples`; no Required Input; no `--wave` or `--unattended` text | Six exemplar commands have both (C-1) |
| 7 | `docs/user-guide/commands.md` section | Add Options and Examples | The `/sc:issue` and `/sc:closeout` sections have them (R-3) |
| 8 | the two iteration test files | Remove the three size constants, their asserts and their three negatives, `MAX_LINES` and its assert and negative; read the file and error tables from `SKILL.md` (grouped paths allowed, duplicate and malformed rows rejected); add the selection-rule, map-id, assign-slug, split-rule, no-unshipped-citation, loop-pointer, term-table, copied-value, Options and Examples checks, each with a paired negative | The numbers are void; exemplar test shape (T-1 to T-4) |
| 9 | verification | Also run `tests/skills/test_worker_contract.py` and `tests/skills/test_turn_end_marker.py`; they scan every new line of prose | Repo-wide scans outside the two files (P-15) |
| 10 | design (`DS` and `docs/designs/sc-iteration-plan.md`) | Replace D13 with one row that keeps the driver clause; add DV14 (no size limit) and DV15 (tables from code, differences recorded in the design); replace the size rows R7, R9, R12, R20, models, Q12, the risk row, section 3 and 4 rows and the counts | `design-spec.md:45`, `:103-147`, `:832-854`, `:1068-1072`, `:1204` (DS-1 to DS-13) |
| 11 | what stays | Python, data, templates, agent, guard, waits, review loop, approval and write safety, wave table (five columns), the 37 codes | Not bent by the cap |

Delivery: as its own commits after a re-read of the final I-2 commit (the I-2 branch is owned by its build worktree's agent and has no pull request yet); install only when no run is open.

## 5. Revised design file

`/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-iteration-plan-scale-alignment/revised-design.md` (196 lines, written by `/sc:design`; it holds the exact replacement text for D13, DV14 and DV15 and every size row, the aligned shape, the mandatory content requirements, the test design, what is kept, delivery order and open items).

How it was made (SC workflow, not freehand): `/sc:brainstorm` at depth standard with codebase on, run unattended, three proposals (opus architect, sonnet analyzer, haiku backend), an adversarial debate (round 1, round 2, invariant probe), merge; then `/sc:design`. Files under `brainstorm-report/`: `seed-brief.md`, `merged-requirements.md` (the merged spec), `nested/adversarial-1/adversarial/` (variants, `diff-analysis.md`, `debate/`, `debate-transcript.md`, `invariant-probe.md`, `base-selection.md`, `refactor-plan.md`, `merge-log.md`), `return-contract.yaml`. `/sc:workflow`, `/sc:implement` and `/sc:troubleshoot` were not run (nothing is broken in the sense of that skill).

Open items for the coordinator or the design owner (not cap effects, not decided here): (1) the error table against what the driver prints (`E-ITER-USAGE` printed but in no table; `E-ITER-ROUTE-MISSING` listed but raised nowhere); (2) how a run started with another team file is found on `--resume`; (3) which side was intended where the requirements file and the code differ (selection rules 4, 7, 13; map checks 12, 25, 26; lane order); (4) where the alignment commits land (I-2 branch by its own agent, or a stacked branch with one changelog line). One correction of my own: the refactor plan said `<id>` is the run folder's name; the merge step found `<id>` after `--session` is the session id and wrote the folder name as `<run-id>`.

## 6. What I could not verify

- No test or script was run, by me or by any agent in the debate. Statements that a test exists or would fail come from reading it at `3a6f88418`.
- The I-2 builder's uncommitted edits were not read (only commits). The branch moved to `a3be2d496` (only `.dev/` paths) during the run; every line number is from `3a6f88418` and the change list must be re-read at the builder's final commit.
- Not set against their code line by line: the 26 map check bodies; `approve.md`, `dependencies.md`, `review.md`, `intake.md`, `links.md`. Four drifts are known already, so more may exist.
- The debate: the invariant probe's one high-severity finding was resolved in the plan, not by another round, so the adversarial return contract is marked partial; the scoring layer (quantitative and qualitative) was estimated by reading, not computed by a script, and the dual-pass position-bias check was replaced by the two-round debate (stated in `base-selection.md`). The advocates' round 1 answers to the eight shared assumptions were not re-scanned id by id.
- The size of a longer `SKILL.md` in tokens was not measured; no budget is set.
- `tests/core/test_how_we_work_routing_table.py` and `tests/recommend/test_routing_refresh.py` were not read; no cap text was found in the routing rows, the user guide agents line, the worker contract entry or the agent and guard.
- Skill B (ClickUp) was not examined; it is a separate run.
- The coordinator's lead was checked, not taken as settled: section 2.2 states what each source says and what enforces it.
