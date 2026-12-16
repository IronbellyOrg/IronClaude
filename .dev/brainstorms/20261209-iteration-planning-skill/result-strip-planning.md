# Result: strip the planning skill (sc-iteration-plan-protocol) back to the exemplar pattern

Directed by Clay, 16 Dec 2026. Brief: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/skills-strip-to-exemplar.md
Worktree: iteration-plan-build-i2. Branch: clayphi/iteration-plan-build-i2. Base commit: 0d18af13c.

Status: the strip is built and checked (three reader rounds, tests and lint run) and pushed as commit 22ae7e9ddba285d543bb3fae5dcaf66ff4707dff; the managed ledger of the build is not closed (section 7). No pull request was opened.

## 1. Template from evidence

All paths are under /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2 and were read at base commit 0d18af13c. `Guide` = docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md.

Honest limit first: the exemplars are not uniformly thin. `sc-implement-protocol/SKILL.md` has a 17-row STOP table (lines 31-57) and `sc-closeout-protocol/SKILL.md` writes out script output shapes in its wave steps (lines 62-67). What none of them has is per-code wave, when, effect and exit cells, exit-code sentences per verb, or a ref that walks a script function by function. The template below is what they share.

| File type | Exemplars put in it | Exemplars leave out | Evidence (file:line) |
|---|---|---|---|
| Command | Frontmatter, one-paragraph purpose, Triggers, Usage, Options (one short row per flag), STOP rules, Examples, Outputs, Boundaries (Will / Will Not), `## Activation`, Related. No protocol logic. | Per-flag essays, run-folder rules, anything the script decides | `Guide:53` (thin dispatch stub, ~80-150 lines), `Guide:785`, `commands/closeout.md:21,25,31-38,40,44,52,56-84,86-92,94` (every Options cell is one sentence), `commands/workflow.md:36-49`. Size: `Makefile:440` (error above 500) and `Makefile:443` (warning above 200), applied by `make lint-architecture` to commands only |
| SKILL.md | Frontmatter (name, description, allowed-tools), purpose, files table, rules, the waves in order with the step the session performs and the verb or script it calls, return contract, error table, Will Do, Will Not Do | Algorithms and implementation detail (those are refs), flags and usage (those are the command), what a script decides | `Guide:686` (SKILL.md is WHAT and WHEN), `Guide:787`, `Guide:1225,1227` (do not put CLI concerns or implementation detail in SKILL.md), `sc-closeout-protocol/SKILL.md:13-23,27-44,46-54,56-68,70-72,74-97,99,111`, `sc-workflow-protocol/SKILL.md:43-111` (each wave: Ref, Entry, Exit), `sc-pr-submit-protocol/SKILL.md:38-41` and `:348` ("Keep the deterministic decisions in `superclaude.pr_submit`") |
| Error table | `Scenario \| Behavior` with the code inside the cell (closeout, issue), or `Code \| Trigger \| effect` (implement). One short cell each. | Wave, exit number, effect and "when" sentences per code | `sc-closeout-protocol/SKILL.md:74-97`, `sc-issue-protocol/SKILL.md:186-220`, `sc-implement-protocol/SKILL.md:31-57` |
| refs | How the session does one wave or one judgment: the status words and fixed sentences it must say, the steps of a judgment, the result block and what each key means; where a rule lives in a script the ref says "run the script, never by hand" | A description of each driver function, restated checks, exit codes per verb | `Guide:687`, `sc-closeout-protocol/refs/settle.md:1-3` (the one place for status words and fixed sentences), `refs/done-check.md:1-55`, `refs/result.md:5-58`, `sc-workflow-protocol/refs/remediation.md:25` ("Run the rule with the script, never by hand") |
| data | One file the script reads; the prose names it and does not copy its cells | A prose copy of the data | `sc-closeout-protocol/SKILL.md:42` (`deny-names.txt`, "data read by `scripts/settle.sh`"), `sc-issue-protocol/data/estimate-table.json` (not mentioned in `SKILL.md`) |
| scripts | All deterministic logic; the SKILL.md files table gives one line each | Nothing about them is repeated row by row in a ref | `sc-closeout-protocol/SKILL.md:23` ("Every status comes from a table in a script"), `:40-43`, `sc-pr-submit-protocol/SKILL.md:38-41` |
| tests | Behaviour tests of the scripts (the bulk), plus a few structure tests: frontmatter and headings, every named path exists and every file is named, every code is in the error table and the reverse, the result template holds every key and the ref names each, no file names a person or the model | A test that pins a ref sentence or table cell to code cell by cell, a mutation probe of prose | `tests/skills/test_closeout_protocol.py:3871-3888,3896-3912,3915-3933,4003-4052,4062-4067`, `tests/skills/test_issue_protocol.py:140-147,150-160`. Both exemplar tests also assert `len(text.splitlines()) < 500` (`test_closeout_protocol.py:3888`, `test_issue_protocol.py:147`), from `Guide:787`. The brief says no size number as a limit, so this build adds none. Closeout also pins two defined sentences (`test_closeout_protocol.py:3945-3952`) |

Rules quoted: project `CLAUDE.md` "Never Hardcode `src/superclaude/` Paths in Installed Primitives"; `Makefile` checks 1, 2, 6, 8, 9 (command and skill pairing, Activation, frontmatter fields, name ends in `-protocol`).

## 2. Removal list (written before the removals; each line: what, and why it is more than the template)

SKILL.md
- R1 `description` frontmatter: the sentence "This version runs waves 0 to 7 ... after the approver's exact line is recorded" restates build state; the exemplars' descriptions say what the command does (closeout SKILL.md:3).
- R2 Purpose paragraph: the list of what the run never writes, with its exceptions (Iteration `move`, `assignee-remove`, Backlog), is repeated three times in the file and again in the command; keep it once under Will Not Do.
- R3 Inputs table: per-form notes on how to find the run folder, the `HOME` caveat and `--take-over` internals; keep form and first verb.
- R4 Term table: the `<run dir>` cell (about 15 lines of when `dir=` is or is not printed), the `<checkout>` cell (project copy and hash rule) and the `--session` default chain; keep one short line for each of `<run dir>`, `<run-id>`, `<checkout>`, `--session`.
- R5 Rules bullets 4 to 6 and 8 (lines 47, 49, 50, 52): the two tests for `E-ITER-WORKER-STALLED`, the refusal list of `ruling approve`, the write-scope restatement and the resume-hash list restate driver code.
- R6 Rules bullet 2: per-exit-code explanation with the `E-ITER-GH-READ` pointer; keep one sentence naming the six exit codes (the session reacts to 5 and 1).
- R7 Files table: the "Run files of wave 11" paragraph and per-file purpose clauses; keep one row per group with a short purpose (a test compares paths with the folder).
- R8 Waves table: the "Ends when" column (14 long cells that repeat what `state.ENDS` checks) and the "Gate" column (labels no code reads; SKILL.md line 106 says so); keep Wave, Name, Ref. The two paragraphs under the table go; one sentence says the checker verb decides when a wave ended.
- R9 Error table: columns Wave, When, Effect, Exit (38 rows, the "When" cells run to several hundred characters) and the sentence that a test compares them cell for cell; becomes Code, Scenario, Behavior with one short cell each. `data/error-codes.json` is unchanged and stays the one place for wave, when, effect and exit.
- R10 Will Do: the long `apply --approved` sentence with its refusal list; Will Not Do: the list of conditions for the `Approved` write and the `--session` parenthesis. Both go to one line each, the same in the command.

Command
- R11 Options table cells for `--iteration`, `--resume`, `--take-over`, `--amend-config`, `--status`: run-folder search rules, `dir=` exceptions, baseline hash behaviour, what the status report reads. One sentence each.
- R12 Boundaries: same two long bullets as R10. Outputs: the file-name rule of the run folder.
- R13 Intro paragraph 2 (what this version builds): kept as two sentences.

refs (13 built, 3 scaffolding)
- R14 `refs/handoffs.md`, `refs/publish.md`, `refs/refresh.md`: deleted. They hold only driver error behaviour of verbs that are not built (which call is refused with which exit code). The Wave table says "not built in this version"; no code, template, agent, hook or test other than the protocol test names these files (searched).
- R15 `refs/dependencies.md`: deleted. Its kinds table copies `dependency_kinds` of `data/vocabulary.json`, its grammar is already in `templates/prompts/prompt-merge.md:44-47` (what the worker sees), and "what the checks do with them" describes `check buckets`, `select`, `build map` and `live`.
- R16 `refs/intake.md`: the 8-step description of `lib/intake.py` and `lib/config.py` (refusal list of the team file, repository check order, the approver-rule decision order, the run-folder file list, the stop list with percent-encoding detail). Keep: the one verb, how to answer the branch-role wait, `--amend`, `--resume`.
- R17 `refs/snapshot.md`: the long descriptions of `pull`, `carryover`, `ongoing` and the Stops paragraph. Keep: three verbs in order, repeat `pull` on `E-ITER-SNAPSHOT-COUNT`.
- R18 `refs/cards.md`: the `prepare` and `check cards` walkthroughs (body cut lengths, batch grouping, preflight causes, per-field checks) and the two Stops paragraphs. Keep: the verbs in order, the worker loop (the one loop three other refs point to) in short form, repair by `--rebuild` or `--take-over`.
- R19 `refs/themes.md`: the "What `check buckets` requires" list. Keep: `prepare merge`, loop, `check buckets`, repair by rebuild, the `feature` ruling.
- R20 `refs/links.md`: the candidate-pair signals paragraph, the report checks, the gate-sentence pattern, the Ends-when paragraph. Keep: the five steps.
- R21 `refs/select.md`: the 16-rule table, the guarantees list, the Stops paragraph (about 25 lines of driver error behaviour). Keep: one verb, reasons live in `data/vocabulary.json`, which rulings change it and who may record each (names only).
- R22 `refs/assign.md`: the candidate list, the light-profile text, the 7-rule table, the split-rule table, the owner-proposal paragraph, Stops. Keep: one verb, rulings, `E-ITER-NO-OWNER` means fix the input and rerun from wave 5.
- R23 `refs/map.md`: the 26-row MAP check table (each row restates `lib/mapcheck.py`), the lane-order and start-line prose, Stops. Keep: `build map`, `check map`, never edit the map.
- R24 `refs/review.md`: the exit-code lore of `prepare qa`, the two stall tests, the report-rejection list of `check qa`, the cap-wait paragraph with its token rules. Keep: the five steps of a round, what to do after a verdict that is not PASS, the cap wait in short form.
- R25 `refs/approve.md`: the `live` and `plan-writes` walkthroughs, "The write plan" with the Pipeline and Status tables, the order of `ruling approve` checks. Keep: the five verbs in order, what the brief says, the approval line form, the `--at` sentence.
- R26 `refs/apply.md`: Constraints, Order steps 2 to 6, Journal states, Counts and exit codes (every bullet restates `lib/apply.py`). Keep: the order live, plan-writes, dry run, `apply --approved`, `ready-check`; the seven journal state words; what to tell the person when the exit is 1.
- R27 `refs/return-contract.md`: the Close steps and the ClickUp step, the long first two paragraphs. Keep: `status --final`, the nine-key table, "print the block once, last".

Design page `docs/designs/sc-iteration-plan.md` and user guide section `docs/user-guide/commands.md:463-509`
- R28 Design page: only statements that become false after the strip: D13 and the Command and Skill rows of section 4 (section order), rows R7, R9, R12, R20 of section 13, the section 14 test descriptions, DV15, the section 12 per-wave code lists that restate the error data, the risk row about ref tables drifting. Design intent (D-numbers, departures, config, planning rules, scripts, templates, gates, outputs, open questions) stays.
- R29 User guide: the Options cells and the "What it does" paragraph: same trim as R11 and R13.

Tests
- R30 `tests/skills/test_iteration_plan_protocol.py`: checkers and tests for the 16 selection rules, the 26 map checks, the assign and split rules, the copied-values sentences (about 1,050 lines of pinned phrases), the loop pointers, the four terms, the design-id citation scan, the Skill-call count, the per-cell error-table comparison and every mutation probe of prose (about 100 negative tests). Kept: layout, frontmatter and headings, files both ways, codes both ways, wave table agrees with `data/vocabulary.json`, the result block keys, no name, literal, source-path or wide dash, templates, the check lists, the agent and guard checks. The eight names the ClickUp skill imports stay.
- R31 `tests/commands/test_iteration_plan_command.py` and `tests/skills/test_iteration_plan_return_contract.py`: any test that pins an Options cell, a Boundaries sentence or a return-contract sentence to the code; listed by file in section 4 once read.

Kept unchanged: `data/error-codes.json` and every other data file, all scripts, all templates, the driver tests in `tests/skills/iteration_plan/`, `tests/hooks/test_iterplan_worker_guard.py`, the worker agent and its guard.

## 3. Before and after (lines and table rows per file)

Base commit 0d18af13c against the working tree after the last check round (counted with `wc` and a count of table rows, header rows included, separator rows excluded). Bytes are given because the old files had very long lines: the strip is mostly in bytes, not in line count. No line count is a limit.

| File | Lines | Bytes | Table rows |
|---|---|---|---|
| `SKILL.md` | 187 -> 168 | 41296 -> 15427 | 89 -> 86 |
| `refs/intake.md` | 28 -> 15 | 13477 -> 1856 | 0 -> 0 |
| `refs/snapshot.md` | 21 -> 9 | 4583 -> 805 | 0 -> 0 |
| `refs/cards.md` | 27 -> 19 | 17038 -> 2121 | 0 -> 0 |
| `refs/themes.md` | 24 -> 8 | 5503 -> 1225 | 0 -> 0 |
| `refs/dependencies.md` | 41 -> deleted | 5900 -> 0 | 7 -> 0 |
| `refs/links.md` | 21 -> 11 | 11492 -> 1224 | 0 -> 0 |
| `refs/select.md` | 47 -> 7 | 12787 -> 865 | 17 -> 0 |
| `refs/assign.md` | 67 -> 9 | 10272 -> 892 | 17 -> 0 |
| `refs/map.md` | 73 -> 12 | 18860 -> 1206 | 27 -> 0 |
| `refs/review.md` | 23 -> 19 | 12437 -> 3119 | 0 -> 0 |
| `refs/approve.md` | 62 -> 17 | 15514 -> 2349 | 14 -> 0 |
| `refs/apply.md` | 35 -> 12 | 19544 -> 1744 | 0 -> 0 |
| `refs/return-contract.md` | 33 -> 25 | 9349 -> 2173 | 10 -> 10 |
| `refs/handoffs.md` | 14 -> deleted | 5587 -> 0 | 0 -> 0 |
| `refs/publish.md` | 14 -> deleted | 4957 -> 0 | 0 -> 0 |
| `refs/refresh.md` | 19 -> deleted | 8352 -> 0 | 0 -> 0 |
| `src/superclaude/commands/iteration-plan.md` | 101 -> 101 | 11956 -> 5992 | 12 -> 12 |
| `docs/user-guide/commands.md` (iteration-plan section) | 49 -> 49 | 10456 -> 3973 | 8 -> 8 |
| `docs/designs/sc-iteration-plan.md` | 1253 -> 1244 | 317095 -> 313415 | 405 -> 405 |
| `tests/skills/test_iteration_plan_protocol.py` | 2781 -> 846 | 214465 -> 31785 | 0 -> 0 |
| `tests/commands/test_iteration_plan_command.py` | 669 -> 478 | 30515 -> 16493 | 0 -> 0 |

Skill prose total (SKILL.md and all refs): 216,948 bytes -> 35,006 bytes. The design page is mostly design intent (decisions, config, planning rules, scripts, templates), so it shrank by about 4 KB only; its `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` working copy was not changed. The command kept its line count: its Options cells became one sentence each, so the strip shows in bytes (11956 -> 5992). Scripts, templates, the other data files and the driver tests are unchanged.

## 4. Tests removed and why

`tests/skills/test_iteration_plan_protocol.py`: 2781 -> 846 lines; test functions 106 -> 59; checker functions 25 -> 11. Removed, each because it compares a sentence, table cell or count of a ref or `SKILL.md` with the driver or data, cell by cell, or probes that comparison by editing prose (no exemplar has any of them):
- `check_select_rules` and its phrase lists (the 16 selection rules, the ruling sentence, the corrected-guarantee pins), with the tests that drop a rule, a condition or a phrase.
- `check_map_table` (the 26 MAP checks), `check_assign_rules` and `check_split_rules` (the 7 assign rules, the split rules, the light-profile phrases), with their negative tests.
- `check_copied_values` (about 1,050 lines of copied statuses, levels, option words and write-plan routes) and `check_ref_phrases` (the corrected-sentence pins of the drift sweeps), with their parametrized negative tests.
- `check_terms_defined` (the four terms and the default run root), `check_loop_pointers` (the worker-loop heading pointed to by three refs), `check_no_unshipped_citation` (design and requirement ids in refs), `check_skill_calls` (the `Skill` tool used in two steps only) and their tests.
- The per-cell comparison of the error table with `data/error-codes.json` (wave, when, effect, exit) and the fixed count of 38 codes: replaced by a codes-both-ways check.
- After the first reader round, also `check_waits` (the heading and wording of the four waits), `check_wave_table` (the wave table against `data/vocabulary.json`), `check_qa_checks` and `check_no_fixed_names`, and the tests that pinned the fixed-name and wording cases of these. The plan review (note F6) had said to keep `check_waits`; the brief's rule (no test that pins prose) governed, and after the second round the `## The four waits` section itself was deleted from `SKILL.md`, so the heading is no longer in the heading list either.
- About 100 mutation probes of prose (each edited a phrase of a ref and expected the check to fail).

Kept: layout (the 12 built refs, no `files.md` or `errors.md`, none of the four deleted refs), `SKILL.md` frontmatter and headings, the file table against the folder both ways, error codes both ways (codes only), the nine result keys (template, `SKILL.md`, return-contract ref), no name, literal, source path, wide dash, Orca command or write verb in prose, the three template checks, and the agent and guard checks. The 11 remaining checkers each keep a small negative test; about 48 of them remain (round 2 and round 3 comparers rated them Medium: no exemplar was shown to have paired negatives; see section 5, left as it stands). The eight names the ClickUp skill imports are still defined at module level and import with exit 0 (`DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`). No assertion on a line count was added.

`tests/commands/test_iteration_plan_command.py`: 669 -> 478 lines; test functions 28 -> 20; checker functions 10 -> 9. Removed: the asserts that pinned the default run root and `dir=` in the `--resume` and `--status` cells, the `_in_options` cases that replaced exact old cell text, `CORRECTED_SENTENCES`, `COMMAND_ONLY_SENTENCES`, `GUIDE_ONLY_SENTENCES` and `check_corrected_sentences` with the tests that used them (they pinned sentences of the command and of `docs/user-guide/commands.md`), and in the pruning after round 1 the pins on Options cell text, guide reads and phrase needles. No test of the file reads the user guide now. Kept: every structure check of the command, with its negative tests; the broken-Options-table cases edit structure (header, duplicate, blank cell), not wording. It still holds a test that the command's Will and Will Not bullets equal those of `SKILL.md` (round 3 comparer, C26, Medium: left).

`tests/skills/test_iteration_plan_return_contract.py` (removal R31): read; it tests the driver and fixture result blocks and pins no prose of `SKILL.md` or the refs. Nothing to remove, nothing changed.

Not changed: every test under `tests/skills/iteration_plan/` and `tests/hooks/test_iterplan_worker_guard.py`.

## 5. Check rounds and findings

Readers and comparers were fresh `general-purpose` agents. Each reader read one prose file and compared every sentence with the code and data (`scripts/`, `data/`); the comparer read the whole skill against the template of section 1 and the removal list. Reports: `.dev/tasks/to-do/TASK-WF-resultStripPlann-20261216-195929/artifacts/t12-round-1/`, `t12-round-2/`, `t12-round-3/`. Blocking and Medium follow the grading rule of the session (Blocking: a decision, a missing part or a safety change when corrected; Medium: a real defect nothing rests on; Note: form only).

| Round | Agents | Blocking | Medium | Note | Fixed after the round |
|---|---|---|---|---|---|
| 1 | 16 readers (`SKILL.md`, 12 refs, command, user guide section, design page) and 1 comparer | readers 2, comparer 2 | readers 14 (design page 11), comparer 33 | readers 7, comparer 7 | Both reader blockers (the resume-line claim and the E-ITER-WRITER "Stop" cell of `SKILL.md`), both comparer blockers (the review round numbers in `refs/review.md`; the who-may-record lists copied from the data in four refs), the reader Mediums that named a false or unsupported sentence (cards, links, `SKILL.md`), many comparer Mediums, and the test pruning of section 4 |
| 2 | 15 readers (`SKILL.md`, 12 refs, command, user guide section) and 1 comparer | readers 0, comparer 3 | readers 4, comparer 17 | readers 3, comparer 8 | Two of the three comparer blockers (the `## The four waits` section of `SKILL.md`, which no exemplar has and three refs already say; the list of ruling kinds in `refs/select.md`, a copy of the data that disagreed with it). The third (a `when` text in `data/error-codes.json` that points to a list `refs/apply.md` does not have) was first fixed by removing the clause; the task review pointed out that the plan forbids any change under `data/`, so the clause was put back and the finding is left (below). Also fixed: the reader Mediums in `SKILL.md` (Files row), `refs/select.md` and `refs/assign.md`, and a broken list in `refs/approve.md`. Not changed: the user guide sentence "It is on `master` after the `v6.1.0` tag", which is in the base file and is true only once this branch is merged |
| 3 | 3 agents (a reader of `SKILL.md`, one reader of the three refs changed in round 2, 1 comparer) | readers 0, comparer 1 | readers 1, comparer 31 | readers 2, comparer 4 | The comparer blocker (the sentence in `refs/apply.md` that said which rows make the outcome `partial`, which the code decides differently; deleted, not completed) and the reader Medium in `refs/approve.md` (the left-alone row wording) |

Stop: the brief allows three rounds, and three were run. Round 3 ended with no reader Blocking item and one comparer Blocking item, which was fixed by a deletion. The fix of round 3 (one deleted sentence in `refs/apply.md`, one reworded clause in `refs/approve.md`) was not read by a fresh agent; the full test set was rerun after it (section 6).

Left as it stands, with the reason. The comparer called all of these Medium or Note, not Blocking, and each is something a session uses or a test the build kept:
- Error-table cells in `SKILL.md` that read like the `when` and `effect` of `data/error-codes.json`, and three rows for codes no driver code raises (the test compares the table with the data both ways, so the rows stay).
- The Inputs and Term tables of `SKILL.md` (the verb a session calls first for each form of the command) and the Files table grouped by wave.
- Rows and sentences about waves 8 and 12 and the refresh, which are not built in this version.
- The two Will Not Do exceptions (the Iteration a `move` ruling names, a login an `assignee-remove` ruling names, a Status of `Backlog`) in `SKILL.md` and the command: the person needs them to know what the run may overwrite.
- Short sentences in the refs about which file a verb writes, when it refuses, exit codes of the review engine (0, 10, 11) and `waiting` (exit 1): the session acts on them. The strip removed every table and every walk through a driver function; these are the sentences that were left.
- The command's fifth Options column ("Needs or refuses") and the Boundaries bullets that equal the skill's.
- In the tests: about 48 negative tests of the 11 kept structure checkers, the checker of the worker agent file and its hook, and the command test that compares Will and Will Not bullets.
- The `E-ITER-WRITE-DRIFT` `when` text in `data/error-codes.json` says "`refs/apply.md` also lists the drift cases of a repeat run and of a watcher piece". The ref no longer has that list (the strip removed it), and the plan forbids a change to `data/`, so the pointer is stale. Nothing reads that clause. One short fix is for the owner: drop the clause from the data or restore a drift-cases sentence in the ref.
- Note: the `NOT-A-PERSON-SESSION` code has no exit number in the data (no driver code raises it).
- The design page: the first-round reader found 11 Medium and 3 Note items in the design page that were already wrong at the base commit (for example a ClickUp call in the wave 13 row, test line numbers, `data/witnesses/`). They are not caused by the strip and were not fixed.


### Findings, one line each

First the reader findings of all three rounds and the Blocking findings of the comparers; then, in a second table, every comparer finding of every round, one line each. "Held" means the finding is accepted as stated: the sentence disagreed with the code or data, or had no support in the template. I disputed none of the comparer findings, so the Held column of the second table reads "yes" for every row; what differs is whether I changed the text, shown in the last column. That column is found by a helper script (not shipped) that takes each quoted fragment of the comparer finding (a quote is split at "..." and at ";", fragments under 25 characters are dropped; a finding that quotes code in backticks is read the same way) and searches its first 40 characters, ignoring case, backticks and table bars, in the current skill folder, command, user guide section, the two test files and `data/error-codes.json`. All fragments found: "Left", for the reason category named in the row (the list above gives the reasons). Some found: "Partly changed". None found: the helper looks for the most similar current sentence in the file or files the finding names; when one is similar enough it is shown as "the closest current sentence" (found by text similarity, so it may be a neighbouring sentence, not the exact replacement), otherwise the row says "Deleted". Findings that quote no sentence (a structure or count point) say so. Where the finding quoted a table cell or a heading, the "sentence" is the cell text. The rows named in the first table (the comparer Blocking items and C24 of round 2) carry the change that table names.

| Round | Where | Sentence | Held | What was changed |
|---|---|---|---|---|
| 1 | `SKILL.md:28` (Blocking) | "its result line says where the run resumes" | yes: the `ITERPLAN status` line does not say it | Now: "the status report it writes says where the run resumes" |
| 1 | `SKILL.md:125` (Blocking) | E-ITER-WRITER Behavior "Stop" | yes: the approver case is journaled, never a verb stop | Cell says a writer who is not the approver fails the `Approved` row of `apply` instead |
| 1 | `SKILL.md:147` (Medium) | E-ITER-LIVE-STALE scenario | yes: wording missed the stale reasons | Reworded |
| 1 | `SKILL.md:105`, `:47` (Note) | "still open"; "a worker or the session fills in place" | yes: a deferred row is also unresolved; the session never fills a stub | "unresolved"; "a worker fills" |
| 1 | `refs/cards.md:7` (Medium) | "stayed unchanged for the quiet time" | yes: the flip is per file | Now "that file has stayed unchanged" |
| 1 | `refs/links.md:8` (Medium) | "`apply links --dry-run` writes no file" | yes: it writes a receipt | Now "writes no plan file" |
| 1 | `refs/themes.md:8`, `refs/return-contract.md:5` (Note) | the cycle sentence; "anything unfinished is listed in `escalations`" | yes, in part (edge kinds; a stopped run lists none) | "that the cycle check follows"; "in a run that has not stopped" |
| 1 | `docs/designs/sc-iteration-plan.md` (11 Medium, 3 Note) | ClickUp call in the wave 13 row, test descriptions, `data/witnesses/`, line numbers, agent list counts | yes, all already wrong at the base commit | Left: not caused by the strip |
| 1 | `refs/intake.md`, `snapshot.md`, `assign.md`, `map.md`, `select.md`, `review.md`, `approve.md`, `apply.md`, the command, the user guide section | all sentences | no finding | None |
| 1 | comparer C1 (Blocking) | `refs/review.md`: the numbers of the three review rounds | yes: a number the data holds | Replaced by "the ledger holds the cap of rounds" |
| 1 | comparer C2 (Blocking) | the who-may-record lists in four refs | yes: copies of `data/vocabulary.json` | Each ref says the data lists who may record each kind |
| 2 | `SKILL.md:70` (Medium) | Files row: templates "a worker or the session fills in place" | yes: the driver fills `record.md` | "the run record and the stub-first files a worker fills in place" |
| 2 | `refs/assign.md:9` (Medium) | "`assign` ignores a ruling whose person cannot take the story" | yes: only a `person` ruling | "a `person` ruling" |
| 2 | `refs/select.md:6` (Medium) | "a ruling the approver records carries the approver's quoted words" | yes: `dependency` needs no quote | Clause removed |
| 2 | `docs/user-guide/commands.md:465` (Medium) | "It is on `master` after the `v6.1.0` tag" | yes: not on `master` yet; the base file has the same sentence | Left on purpose: the sentence is the release-status wording of the base file (the same wording opens the coordinator and spec-panel-stoprule sections), it is true once this branch is merged, and the release status of a command is not part of the strip |
| 2 | `refs/links.md:7`, `refs/cards.md:17`, `commands/iteration-plan.md:56` (Note) | quiet time flips per file; prompt file name new per stub; "one result block is printed last" | yes, wording only | Changed after the task review: "flips a report only when every report passes and that report has stayed unchanged"; "The id must be new in the run, and the prompt file name new for that stub"; the command now also says a usage stop or a start as a worker prints no block |
| 2 | comparer C1 (Blocking) | `SKILL.md` `## The four waits` section | yes: no exemplar has it, three refs say it, one wait does not exist | Section deleted; one clause added to the Rules bullet on exit 5; test heading list and design page section list updated |
| 2 | comparer C2 (Blocking) | `refs/select.md:6` list of ruling kinds | yes: disagreed with `ruling_kinds_by_wave` | Replaced by a pointer to `data/vocabulary.json` |
| 2 | comparer C3 (Blocking) | `data/error-codes.json` E-ITER-WRITE-DRIFT `when`: "`refs/apply.md` also lists the drift cases" | yes: the ref has no such list | Left. The clause was removed first and put back, because the plan forbids a change under `data/` (see the list above) |
| 2 | comparer C24 (Note) | `refs/approve.md:5` two list items on one line | yes | Split |
| 3 | `refs/approve.md:22` (Medium) | "a left-alone row (set to another value ...)" | yes: Backlog and the `move` row are written over | "a set value the release may not write over" |
| 3 | `SKILL.md:44`, `refs/select.md:7` (Note) | "the exit code of every error code is in `data/error-codes.json`"; the kinds sentence | yes, wording only | Changed after the task review: "the exit code of an error code is in `data/error-codes.json`"; the kinds sentence now says a `person` ruling is listed under wave 6 and is read here too |
| 3 | comparer C1 (Blocking) | `refs/apply.md:12` "makes the outcome `partial`" | yes: a closed or restricted row also makes it `partial` | Sentence and the exit 0 sentence deleted |
| 1 to 3 | other readers (`intake`, `snapshot`, `map`, `review`, `apply`, `return-contract`, `themes`, `command`) in rounds 2 and 3 | all sentences | no finding | None |


Comparer findings, every round, one line each (id and severity as in `artifacts/t12-round-<n>/comparer.md`):

| Round | Finding | Where | Quoted words | Held | What was changed, or left |
|---|---|---|---|---|---|
| 1 | C1 (Blocking) | refs/review.md:3 and :19 | "At most three rounds run." | yes | Changed; the closest current sentence reads: The ledger holds the cap of rounds. |
| 1 | C2 (Blocking) | refs/select.md:9-11 | "include and move: the approver only ... exclude, umbrella-real-work, gate, card " | yes | Deleted: no close sentence is left in select.md |
| 1 | C3 (Medium) | SKILL.md:44 | "exits 0 (done), 1 (a check failed or a write did not read back: fix the input an" | yes | Deleted: no close sentence is left in SKILL.md |
| 1 | C4 (Medium) | SKILL.md:134 | "A GitHub read failed three times" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C5 (Medium) | SKILL.md:119-156 (rows for `E-ITER-RUN-NOT-FOUND`, | "A changed installed file marks the run stopped, so reinstall and start a new run" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C6 (Medium) | SKILL.md:119, 143, 144, 145 | "(no driver code raises it)" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C7 (Medium) | SKILL.md:105 and refs/review.md:15, :19 | "safety, data-loss, missing-requirement or unreadable review row" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C8 (Medium) | SKILL.md:46, refs/cards.md:17, refs/review.md:11 | "Here check qa stalls with E-ITER-WORKER-STALLED as soon as a report fails and tw" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C9 (Medium) | SKILL.md:47 | "Every run file that a worker or the session fills in place starts as a stub (fir" | yes | Partly changed: 1 of 2 quoted fragments are gone, the others are left (list above) |
| 1 | C10 (Medium) | SKILL.md:25-39 | "A driver call is always uv run --no-project python ..." | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C11 (Medium) | SKILL.md:100-107 | "A wait prints no result block. A verb that needs a person exits 5 and prints one" | yes | Deleted: no close sentence is left in SKILL.md |
| 1 | C12 (Medium) | refs/apply.md:3 | "Only apply --approved <approval id> writes to GitHub, only rows of apply-plan.ts" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C13 (Medium) | refs/apply.md:9 | "it checks the approval, the live read, the review rows, the account and the Proj" | yes | Deleted: no close sentence is left in apply.md |
| 1 | C14 (Medium) | refs/apply.md:12 | "Exit 0 means every row ended well; a closed or restricted row is an escalation, " | yes | Deleted: no close sentence is left in apply.md |
| 1 | C15 (Medium) | refs/approve.md:5-8 | "live --require-fresh reads nothing and refuses with E-ITER-LIVE-STALE when no li" | yes | Deleted: no close sentence is left in approve.md |
| 1 | C16 (Medium) | refs/approve.md:11 | "It says what a yes lets apply --approved write, lists what a yes would write by " | yes | Deleted: no close sentence is left in approve.md |
| 1 | C17 (Medium) | refs/approve.md:15 | "Another person is E-ITER-NOT-APPROVER. A line for an old plan code, or an approv" | yes | Deleted: no close sentence is left in approve.md |
| 1 | C18 (Medium) | refs/snapshot.md:5-7 | "ongoing: writes ongoing.tsv, one row for each open in-scope issue, and marks it " | yes | Changed; the closest current sentence reads: writes ongoing.tsv, which says for each open in-scope issue whether work on it was picked up. |
| 1 | C19 (Medium) | refs/cards.md:5, :7, :9, :16 | "prepare --rebuild (it backs up each stub a worker started, rewrites the stubs an" | yes | Deleted: no close sentence is left in cards.md |
| 1 | C20 (Medium) | refs/map.md:6, :12 | "It refuses when plan/map.json or PLAN.md is missing or the map is older than the" | yes | Partly changed: 1 of 2 quoted fragments are gone, the others are left (list above) |
| 1 | C21 (Medium) | refs/links.md:5, :8 and refs/themes.md:5, :7, :8 | "With no candidate pair it records no-pairs and the wave needs no worker, no revi" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C22 (Medium) | refs/intake.md:5, :13 | "The team file defaults to ~/.config/superclaude/iteration-plan.json; with --run " | yes | Changed; the closest current sentence reads: The run folder is <run root>/<run-id>, where the run root is the run_root of the team file (default ~/.local/state/superclaude/iteration-plan/runs). |
| 1 | C23 (Medium) | refs/return-contract.md:3, :5, :17-19 | "--final checks no wave and closes the run in whatever state it is: it writes res" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C24 (Medium) | refs/review.md:9, :15 | "From round 2 it also writes qa/<target>-fixmap-<n>.md, the ledger rows that a ru" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C25 (Medium) | refs/select.md:3, :12 and refs/assign.md:3, :5 | "A failed accounting writes no plan/selection.tsv and prints the number of proble" | yes | Deleted: no close sentence is left in assign.md, select.md |
| 1 | C26 (Medium) | CMD:16 | "This version builds waves 0 to 7, the live check and the plan review, the approv" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C27 (Medium) | CMD:35-40 | "names the target iteration by its exact title; with none that starts after today" | yes | Partly changed: 1 of 2 quoted fragments are gone, the others are left (list above) |
| 1 | C28 (Medium) | CMD:71, :76 | "(except as refs/apply.md states)" | yes | Changed; the closest current sentence reads: 11 Apply to the board refs/apply.md |
| 1 | C29 (Medium) | GUIDE:469 | "which may be followed by without <kind>[,<kind>], no-publish and accept-findings" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C30 (Medium) | GUIDE:465 | "It is on master after the v6.1.0 tag, so a machine installed from the v6.1.0 tag" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C31 (Medium) | tests/skills/test_iteration_plan_protocol.py:524-1 | "; the project .claude/commands/sc/iteration-plan.md copy serves a dev checkout" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C32 (Medium) | tests/skills/test_iteration_plan_protocol.py:198-2 | "built and unbuilt rows disagree with data/vocabulary.json" | yes | Deleted: no close sentence is left in test_iteration_plan_protocol.py |
| 1 | C33 (Medium) | tests/skills/test_iteration_plan_protocol.py:363-4 | "not re.search(r" | yes | Not a sentence quote (a structure or count point); nothing in the prose changed for it, the kept test or table stands (list above) |
| 1 | C34 (Medium) | tests/skills/test_iteration_plan_protocol.py:333-3 | "FIXED_SKILL_WORDS = ('pr-submit', 'iteration-clickup')" | yes | Deleted: no close sentence is left in test_iteration_plan_protocol.py |
| 1 | C35 (Medium) | tests/commands/test_iteration_plan_command.py:181- | "E-ITER-NOT-A-PERSON-SESSION" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C36 (Note) | SKILL.md:53, :115 | "A test compares this table with the folder in both directions." | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C37 (Note) | SKILL.md:36, :38 | "(the worker guard refuses a path that starts with ~)" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C38 (Note) | CMD:87 | "## STOP rules (checked after Activation)" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C39 (Note) | tests/skills/test_iteration_plan_protocol.py:34, : | "GONE_REFS = ("files", "errors")" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 1 | C40 (Note) | tests/skills/test_iteration_plan_protocol.py:318-3 | "no file names a person or the model" | yes | Changed; the closest current sentence reads: no other file names another code.""" |
| 1 | C41 (Note) | tests/commands/test_iteration_plan_command.py:19-2 | "SECTIONS = [...]" | yes | Not a sentence quote (a structure or count point); nothing in the prose changed for it, the kept test or table stands (list above) |
| 1 | C42 (Note) | refs/return-contract.md:16 | "the 12 hex plan code" | yes | Not a sentence quote (a structure or count point); nothing in the prose changed for it, the kept test or table stands (list above) |
| 2 | C1 (Blocking) | SKILL.md:100-107 | "## The four waits ... Publication hand-off (wave 12): not built in this version;" | yes | Changed: the `## The four waits` section was deleted; one clause was added to the Rules bullet on exit 5 (first table) |
| 2 | C2 (Blocking) | refs/select.md:6 | "The kinds that bear on it are include, move, exclude, umbrella-real-work, gate, " | yes | Changed: the list was replaced by "`data/vocabulary.json` lists the kinds that bear on it and who may record each kind (a `person` ruling is listed under wave 6 and is read here too)" |
| 2 | C3 (Blocking) | data/error-codes.json:258 (E-ITER-WRITE-DRIFT `whe | "refs/apply.md also lists the drift cases of a repeat run and of a watcher piece " | yes | Left: the plan forbids a change under `data/`; the clause was removed once and restored (first table) |
| 2 | C4 (Medium) | SKILL.md:34-39 | "<run dir> The absolute path of the run folder, ~ already expanded (the worker gu" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C5 (Medium) | SKILL.md:44 | "A verb prints one line ITERPLAN <verb> <status> key=value ... and exits 0 when i" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C6 (Medium) | SKILL.md:46 (again refs/cards.md:17, refs/review.m | "A job the wave's end check rejects gets one replacement ...; a second failure of" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C7 (Medium) | SKILL.md:111; refs/return-contract.md:14,17 | "wave the last wave of the unbroken run of ended waves from 0 ..." | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C8 (Medium) | SKILL.md:120,125,133,137,138,147 | "A replacement worker also failed, the worker preflight refused, or no HOME is se" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C9 (Medium) | SKILL.md:32,90,94,96,107; commands/iteration-plan. | "This version builds waves 0 to 7 ... Waves 8 and 12 and the refresh are not buil" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C10 (Medium) | SKILL.md:171,176; commands/iteration-plan.md:71,76 | "write over a value that is already set (except the Iteration a move ruling names" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C11 (Medium) | refs/select.md:3, assign.md:3, map.md:5-6, snapsho | "check map ... refuses when plan/map.json or PLAN.md is missing or the map is old" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C12 (Medium) | refs/cards.md:7, approve.md:5,7, apply.md:12, revi | "while a file waits it exits 1 and prints waiting" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C13 (Medium) | refs/approve.md:14; docs/user-guide/commands.md:46 | "approved ap-<run id>-plan-<plan code>, optionally followed by, in this order, wi" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C14 (Medium) | refs/apply.md:3,12 | "Only apply --approved <approval id> writes to GitHub, only rows of apply-plan.ts" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C15 (Medium) | refs/review.md:15 | "A safety, data-loss, missing-requirement or unreadable row must be resolved; onl" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C16 (Medium) | refs/intake.md:13,15 | "default ~/.local/state/superclaude/iteration-plan/runs" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C17 (Medium) | data/error-codes.json (`when` of 38 codes, up to a | "a --run folder names no run (no folder there, or no state.json in it), the run h" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C18 (Medium) | commands/iteration-plan.md:32-40 | "Flag Takes Default Meaning Needs or refuses" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C19 (Medium) | tests/skills/test_iteration_plan_protocol.py:421-8 | "paired negatives: break one thing in a copy, the same checker must raise" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C20 (Medium) | tests/commands/test_iteration_plan_command.py:244, | "def test_boundaries_match_the_skill_will_do_and_will_not_do" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C21 (Note) | SKILL.md:98 (again refs/review.md:5, refs/approve. | "live and plan-writes of wave 10 run before the wave 9 plan review" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C22 (Note) | commands/iteration-plan.md:14 | "has workers write one judgment card per open issue of an in-scope repository, gr" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C23 (Note) | refs/select.md:3, assign.md:3, map.md:6 | "The rules are in scripts/lib/selection.py" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C24 (Note) | refs/approve.md:5 | "Rebuild from the wave the drift touches.2. plan-writes: ..." | yes | Changed: the broken list was split into items 1 and 2 |
| 2 | C25 (Note) | SKILL.md:53,115 | "A test compares this table with the folder in both directions." | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C26 (Note) | tests/skills/test_iteration_plan_protocol.py:57,27 | "a run of five digits" | yes | Not a sentence quote (a structure or count point); nothing in the prose changed for it, the kept test or table stands (list above) |
| 2 | C27 (Note) | SKILL.md:61-67 | "scripts/lib/rulings.py scripts/lib/branches.py ... rulings, branch roles, owner-" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 2 | C28 (Note) | SKILL.md:47 | "only a checker verb flips it to Status: complete" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C1 (Blocking) | refs/apply.md:12 | "A failed or drifted row, or a story the watcher would skip, makes the outcome pa" | yes | Changed: the sentence on which rows make the outcome `partial` and the exit 0 sentence were deleted (first table) |
| 3 | C2 (Medium) | SKILL.md:162 | "write over a value that is already set (except the Iteration a move ruling names" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C3 (Medium) | SKILL.md:46 | "A job the wave's end check rejects gets one replacement (refs/cards.md); a secon" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C4 (Medium) | SKILL.md:44 | "exits 0 when it is done and 5 when it needs a person (a wait: it adds one line t" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C5 (Medium) | SKILL.md:108-147 (rows 110, 116, 125, 128, 129, 13 | "(no driver code raises it)" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C6 (Medium) | SKILL.md:134-136 | "E-ITER-ROUTE-MISSING ... No code raises it in this version" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C7 (Medium) | SKILL.md:25-32 and 34-39 | "--resume <run-id> --take-over worker --take-over --run <run dir> refs/cards.md" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C8 (Medium) | SKILL.md:58-67 | "scripts/lib/intake.py scripts/lib/snapshot.py scripts/lib/cards.py scripts/lib/t" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C9 (Medium) | SKILL.md:90, 94, 96 and 32 | "8 Handoffs not built in this version" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C10 (Medium) | SKILL.md:36 | "(the worker guard refuses a path that starts with ~)" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C11 (Medium) | SKILL.md:47, 49 | "only a checker verb flips it to Status: complete" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C12 (Medium) | refs/apply.md:3, 7, 8, 9, 10, 12 | "Approved is written only by the guarded function, only from the writer's account" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C13 (Medium) | refs/review.md:11 | "check qa stalls with E-ITER-WORKER-STALLED as soon as a report fails and two wor" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C14 (Medium) | refs/review.md:9, 13, 15, 19 | "From round 2 it also writes qa/<target>-fixmap-<n>.md" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C15 (Medium) | refs/approve.md:5, 6, 8, 15 | "A difference from the earlier read is E-ITER-LIVE-DRIFT (exit 1): the printed li" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C16 (Medium) | refs/cards.md:5, 7 | "It reads the comments of every open in-scope issue, writes the input files, one " | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C17 (Medium) | refs/links.md:5 | "It finds the candidate pairs, writes the pair list, one report stub and one prom" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C18 (Medium) | refs/map.md:5, 6 | "It writes plan/map.json, PLAN.md (the plan record at the run root) and one overv" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C19 (Medium) | refs/assign.md:3, 5, 9 | "and writes plan/assignment.tsv and plan/themes.tsv, both only when every story h" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C20 (Medium) | refs/snapshot.md:5, 6, 7 | "On a mismatch it reads once more by itself; a second mismatch is E-ITER-SNAPSHOT" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C21 (Medium) | refs/return-contract.md:3, 5, and table rows `wave | "It is refused with E-ITER-RUN-LOCKED while another session holds the run lock, u" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C22 (Medium) | refs/intake.md:3, 13 | "Nothing is written until every read that can stop the run has passed" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C23 (Medium) | refs/themes.md:8 | "A theme larger than the slice size is E-ITER-THEME-TOO-LARGE: split it and rebui" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C24 (Medium) | refs/review.md:19 | "prepare qa exits 5 with E-ITER-REVIEW-CAP and one DECISION NEEDED: line naming t" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C25 (Medium) | src/superclaude/commands/iteration-plan.md:32-40 | "Flag Takes Default Meaning Needs or refuses" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C26 (Medium) | src/superclaude/commands/iteration-plan.md:60-77 a | "**Will:** - Read the team file and live GitHub, and record every fact in the run" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C27 (Medium) | tests/commands/test_iteration_plan_command.py:155- | "} & flags or re.search(r" | yes | Not a sentence quote (a structure or count point); nothing in the prose changed for it, the kept test or table stands (list above) |
| 3 | C28 (Medium) | tests/skills/test_iteration_plan_protocol.py:30-34 | "return-contract" | yes | Not a sentence quote (a structure or count point); nothing in the prose changed for it, the kept test or table stands (list above) |
| 3 | C29 (Medium) | tests/skills/test_iteration_plan_protocol.py:250-2 | "no file names a person or the model" | yes | Changed; the closest current sentence reads: no other file names another code.""" |
| 3 | C30 (Medium) | tests/skills/test_iteration_plan_protocol.py:346-3 | "and eight agent negatives (tools list," | yes | Deleted: no close sentence is left in test_iteration_plan_protocol.py |
| 3 | C31 (Medium) | docs/user-guide/commands.md:465, 469 | "It is on master after the v6.1.0 tag, so a machine installed from the v6.1.0 tag" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C32 (Medium) | docs/user-guide/commands.md:469, 479 | "The approver answers with one exact line, approved ap-<run id>-plan-<plan code>," | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C33 (Note) | SKILL.md:17 | "The driver and data/ decide every rule: when a ref and the driver disagree, the " | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C34 (Note) | SKILL.md:167 | "the publish and ClickUp skills come only from the config fields publish_skill an" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C35 (Note) | SKILL.md:98 | "live and plan-writes of wave 10 run before the wave 9 plan review, because the r" | yes | Left: every quoted fragment is still in the files (reason category in the list above) |
| 3 | C36 (Note) | refs/review.md:3 and refs/links.md:3 | "The ledger holds the cap of rounds." | yes | Left: every quoted fragment is still in the files (reason category in the list above) |

## 6. Test and lint output

Logs: `.dev/tasks/to-do/TASK-WF-resultStripPlann-20261216-195929/artifacts/t12-final-*.log` (the last run, after round 3) and `t11-*.log` (the first run, before the reader rounds: 2926 passed, 3 skipped and 760 passed, 2 skipped, all exit 0). All commands were run in the worktree.

| Command | Result of the last run |
|---|---|
| `make sync-dev` (after removing the four deleted refs from the local gitignored `.claude/skills/sc-iteration-plan-protocol/refs/`, which `make sync-dev` never does) | exit 0 (`t12-final-sync.log`) |
| `make verify-sync` | exit 0, "All components in sync." (`t12-final-verify.log`) |
| `make lint-architecture` | exit 0, PASS with 5 warnings, all command-size warnings of other commands (brainstorm, reflect, spec-panel-stoprule, spec-panel, troubleshoot); `iteration-plan` Checks 1, 2, 6, 8, 9 pass and it has no size warning (`t12-final-lint-arch.log`) |
| `uv run ruff check` and `uv run ruff format --check` on the two rewritten test files | exit 0, exit 0, "2 files already formatted" (`t12-final-ruff.log`; no Python file of the driver changed) |
| `uv run pytest tests/skills/iteration_plan tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/commands/test_iteration_plan_command.py tests/hooks/test_iterplan_worker_guard.py tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py tests/docs` | exit 0: 2888 passed, 3 skipped in 419.70 s (`t12-final-pytest.log`). The count is 38 lower than the first run (2926) because round 1 pruned more tests of the two files |
| `uv run pytest tests/unit/test_cli_install.py tests/cli/test_install_user_setup.py tests/cli/test_install_retired_files.py tests/agents tests/skills/test_primitive_dual_surface_lookup.py tests/core` | exit 0: 760 passed, 2 skipped (`t12-final-pytest-extra.log`) |

Failures: none, so there is no failure to compare with the base commit (the F7 method of the plan review, `git archive 0d18af13c` into a temporary directory, was not needed). The 3 + 2 skipped tests were not examined. No test reads the design page, and none reads the user guide section, so there are no "user guide" or "design" tests beyond `tests/docs`. The import of the eight names (`uv run python -c "from tests.skills.test_iteration_plan_protocol import ..."`) exits 0 (builder run). A scan of `SKILL.md`, the refs and the command for the wide dash characters found none.

## 7. Deviations

- Reviews were pipelined: several tasks of the managed plan were started before the review of the earlier task had returned. Every task still has its own fresh-subagent review in the ledger (`progress.md`); the reviewers were `reflect-reviewer` agents given a saved prompt file, and two tasks needed one repair pass (T3 and T5).
- The plan review (`/sc:workflow` Wave 4) ran as Tier 1 with one reviewer, with the calibration done inline and my own re-read of the evidence instead of a separate evidence-validator agent. Its first report had 2 Blocking findings (fixed through the surgical route) and 5 Medium findings; the Medium pass was skipped by the protocol rule, so those five (F3 to F7) were handled as notes, not repaired in the plan. The second report is PASS.
- Implementation tasks T8, T9 and T10 (design page, protocol test, command test) were done by subagents; the T1 and T2 review prompt summarised one diff line.
- The plan review (note F6) said to keep `check_waits`; the first round showed it pinned prose, so it was removed with `check_wave_table`, `check_qa_checks` and `check_no_fixed_names` (section 4).
- The task 11 evidence run came before the reader rounds; the whole set was rerun after round 3 (section 6).
- `data/error-codes.json` is unchanged. I removed one stale clause from it after round 2, the task review pointed out that the plan forbids any change under `data/`, and I restored it (`git diff` of the file is empty). The stale pointer stays and is listed in section 5.
- The managed ledger is not closed. The fresh review of the reader task (T12) ran three times, the limit of three reviews. Review 1 found three blocking items (the itemised findings, the edit of the data file, held findings left unfixed); all three were handled. Review 2 found one (the comparer table had no "held" and "what was changed" columns); fixed. Review 3 found two (one row of the table said "changed" for a sentence that was still there, and about 30 rows only said "no longer in the files"); I rebuilt the table with the helper described in section 5 and it now shows the closest current sentence or says "Deleted". That last fix was not reviewed again, because a fourth review is not allowed. So `progress.md` holds the T12 start line and no `complete` line, T13 was not started in the ledger, and the package stays in `.dev/tasks/to-do/` with no final review and no archive. The brief's own steps (result file, commit, push) were done anyway. To close it, run `/sc:implement .dev/tasks/to-do/TASK-WF-resultStripPlann-20261216-195929/TASK-WF-resultStripPlann-20261216-195929.md`: it resumes at T12 with a fresh review, then T13, the final review and the archive; or the owner rules on the open item.
- The design page `docs/designs/sc-iteration-plan.md` was edited only where the strip made a statement false (decisions D13 and DV15, the layout lines, section 12 code lists, rows R11, R12, R13, R18, R20, the section 14 test descriptions and the risk row). The working copy `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` and the design-time script that reads it were not touched.
- No size number was written as a limit and no line-count assertion was added, although the exemplar tests assert `len(text.splitlines()) < 500` (section 1).
- The local gitignored `.claude/skills/sc-iteration-plan-protocol/refs/` had the four deleted refs removed by hand, because `make sync-dev` never deletes. Nothing under `.claude/` is staged.
- Nothing in the I-1 branch of pull request 1326 was touched; the coordinator ports the strip there.

## 8. Not verified

- No live GitHub or ClickUp call was made, by any step. The driver code was not changed and the driver tests pass, but nothing here ran a real planning run end to end with the shorter prose; whether a session follows the shorter refs as well as the longer ones is not measured.
- Sentence accuracy was checked by fresh readers against the code, not by a test. The last edits (one sentence deleted in `refs/apply.md`, the wording changes in `refs/approve.md`, `refs/links.md`, `refs/cards.md`, `refs/select.md`, `SKILL.md` line 44 and the command line on the result block) were not read again by a fresh reader; the tests were rerun after them.
- The stale pointer in `data/error-codes.json` (E-ITER-WRITE-DRIFT, `refs/apply.md` "also lists the drift cases") is not fixed (section 5).
- The 3 + 2 skipped tests of the two pytest runs were not examined. The tests were run on Linux only.
- Whether the exemplars' tests have paired negative tests like the 48 that remain here was not established (section 5).
- The Medium findings listed as left in section 5 were not fixed; they may or may not be worth a second strip.
- The pull request: none was opened, as the brief says. The push is described in the last line of this file.

## 9. Commit and push

Pushed: commit 22ae7e9ddba285d543bb3fae5dcaf66ff4707dff on branch clayphi/iteration-plan-build-i2 of origin (IronbellyOrg/IronClaude), a normal push without force; `git ls-remote origin clayphi/iteration-plan-build-i2` printed that hash. No pull request was opened. Nothing under `.claude/` is in the commit. The reflect reports of the plan review (`.dev/reflect/pre-resultStripPlann-20261216195900/`) were left untracked, because the plan names no such path. The commit that records this line is pushed after it (see the branch head).
