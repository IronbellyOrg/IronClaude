# Result: strip the planning skill (sc-iteration-plan-protocol) back to the exemplar pattern

Directed by Clay, 16 Dec 2026. Brief: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/skills-strip-to-exemplar.md
Worktree: iteration-plan-build-i2. Branch: clayphi/iteration-plan-build-i2. Base commit: 0d18af13c.

Status: the strip is built and checked (three reader rounds, tests and lint run) and pushed as commit 22ae7e9ddba285d543bb3fae5dcaf66ff4707dff; the managed ledger of the build is not closed (section 7). Fix round 1, after the independent check, is in section 10: built, checked and pushed (section 10.5). Fix round 2, after the second independent check, is in section 11: built, checked and pushed (section 11.3). No pull request was opened.

## 1. Template from evidence

All paths are under /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2 and were read at base commit 0d18af13c. `Guide` = docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md.

Honest limit first: the exemplars are not uniformly thin. `sc-implement-protocol/SKILL.md` has an 18-row STOP table (lines 31-57; fix round 1 corrected the count of 17), `sc-closeout-protocol/SKILL.md` writes out script output shapes in its wave steps (lines 62-67), and `sc-closeout-protocol/refs/settle.md:18,28,30,157` states the exit codes of its script steps and what each step prints (fix round 1 corrected the first version of this paragraph, which said the exemplars state no exit codes). What none of them has is per-code wave, when, effect and exit cells for a whole error table, or a ref that walks a script function by function. The template below is what they share.

| File type | Exemplars put in it | Exemplars leave out | Evidence (file:line) |
|---|---|---|---|
| Command | Frontmatter, one-paragraph purpose, Triggers, Usage, Options (one short row per flag), STOP rules, Examples, Outputs, Boundaries (Will / Will Not), `## Activation`, Related. No protocol logic. | Per-flag essays, run-folder rules, anything the script decides | `Guide:53` (thin dispatch stub, ~80-150 lines), `Guide:785`, `commands/closeout.md:21,25,31-38,40,44,52,56-84,86-92,94` (every Options cell is one sentence), `commands/workflow.md:36-49`. Size: `Makefile:440` (error above 500) and `Makefile:443` (warning above 200), applied by `make lint-architecture` to commands only |
| SKILL.md | Frontmatter (name, description, allowed-tools), purpose, files table, rules, the waves in order with the step the session performs and the verb or script it calls, return contract, error table, Will Do, Will Not Do | Algorithms and implementation detail (those are refs), flags and usage (those are the command), what a script decides | `Guide:686` (SKILL.md is WHAT and WHEN), `Guide:787`, `Guide:1225,1227` (do not put CLI concerns or implementation detail in SKILL.md), `sc-closeout-protocol/SKILL.md:13-23,27-44,46-54,56-68,70-72,74-97,99,111`, `sc-workflow-protocol/SKILL.md:43-111` (each wave: Ref, Entry, Exit), `sc-pr-submit-protocol/SKILL.md:38-41` and `:348` ("Keep the deterministic decisions in `superclaude.pr_submit`") |
| Error table | `Scenario \| Behavior` with the code inside the cell (closeout, issue), or `Code \| Trigger \| effect` (implement). One short cell each. | Wave, exit number, effect and "when" sentences per code | `sc-closeout-protocol/SKILL.md:74-97`, `sc-issue-protocol/SKILL.md:186-220`, `sc-implement-protocol/SKILL.md:31-57` |
| refs | How the session does one wave or one judgment: the status words and fixed sentences it must say, the steps of a judgment, the result block and what each key means; where a rule lives in a script the ref says "run the script, never by hand" | A description of each driver function row by row and restated checks; the exemplar refs do state the exit code and the printed line of a script step where the session acts on it (`sc-closeout-protocol/refs/settle.md:18,28,30,157`) | `Guide:687`, `sc-closeout-protocol/refs/settle.md:1-3` (the one place for status words and fixed sentences), `refs/done-check.md:1-55`, `refs/result.md:5-58`, `sc-workflow-protocol/refs/remediation.md:25` ("Run the rule with the script, never by hand") |
| data | One file the script reads; the prose names it and does not copy its cells | A prose copy of the data | `sc-closeout-protocol/SKILL.md:42` (`deny-names.txt`, "data read by `scripts/settle.sh`"), `sc-issue-protocol/data/estimate-table.json` (not mentioned in `SKILL.md`) |
| scripts | All deterministic logic; the SKILL.md files table gives one line each | Nothing about them is repeated row by row in a ref | `sc-closeout-protocol/SKILL.md:23` ("Every status comes from a table in a script"), `:40-43`, `sc-pr-submit-protocol/SKILL.md:38-41` |
| tests | Behaviour tests of the scripts (the bulk), plus a few structure tests: frontmatter and headings, every named path exists and every file is named, every code is in the error table and the reverse, the result template holds every key and the ref names each, no file names a person or the model | A test that pins a ref sentence or table cell to code cell by cell, a mutation probe of prose, a paired negative test for every checker (closeout's test file has no `pytest.raises`, issue's has four) | `tests/skills/test_closeout_protocol.py:3871-3888,3896-3912,3915-3933,4003-4052,4062-4067`, `tests/skills/test_issue_protocol.py:140-147,150-160`. Both exemplar tests also assert `len(text.splitlines()) < 500` (`test_closeout_protocol.py:3888`, `test_issue_protocol.py:147`), from `Guide:787`. The brief says no size number as a limit, so this build adds none. Closeout also pins two defined sentences (`test_closeout_protocol.py:3945-3952`) |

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

## 10. Fix round 1

Order of Clay (via the coordinator), 16 Dec 2026: fix cycle 1 of at most 3, after the independent check of the strip failed with 2 Blocking findings. Brief: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/strip-planning-fix-round2.md. The check: /home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-strip-planning.md (sections 3 and 7). Base of this round: commit 1a85f4922 (strip commit 22ae7e9dd). Status: the removals in 10.2 were listed before any cut; every one of them, the fixes and the restores are now done and checked (10.3), and the push is in 10.5.

### 10.1 What is changed or added (not removals)

Fix (Blocking):
- B-1: delete the clause at `docs/designs/sc-iteration-plan.md:146` that says the wave table of `SKILL.md` is compared with `data/vocabulary.json`, and the words "the waits" in D13 at `:43` (the section was deleted from `SKILL.md`).
- B-2: say once, as one clause, in the command Options cell of `--take-over`, the user guide row and `refs/cards.md:9`, that `--take-over` also abandons every worker still started and puts its stub back to what the driver wrote (`workers.py:599-616`, called from `iterplan.py:839-848`). `SKILL.md:29` gets the same clause so that it reads the same.

Restore (one short sentence each; each read against the code first):
- M-1: `check cards`, `check buckets` and `check links` exit 1 with `waiting` while a file is still inside its quiet time: `SKILL.md:44` (exit 1 added to the legend), `refs/themes.md`, `refs/links.md` (`refs/cards.md` keeps it). Code: `iterplan.py:1083-1098, 1196-1210, 1405-1420`.
- M-2: `refs/return-contract.md:3` says a wait code also prints no block (`closeout.WAIT_CODES`, `closeout.py:65-72`; `iterplan.py:2503-2506`).
- M-3: `SKILL.md:44` names wave 11 among the refs that name the waits; `refs/apply.md` says in one clause that `apply --approved` raises the review cap wait while a strict review row is unresolved (`apply.py:85`, `review.refuse_while_blocking`).
- M-4: the carve-out that `--status` alone needs no run lock (`SKILL.md:168`, command `:77`; code: `status` is registered `needs_run=False`, `iterplan.py:2551`).
- M-5: `--amend-config` refuses some changes: command `:38` and the user guide row (code: `intake.py:655-680`, `E-ITER-CONFIG-INVALID`).
- M-6: choice made: drop the clause "`refs/apply.md` also lists the drift cases of a repeat run and of a watcher piece after this run approved its story;" from the `when` text of `E-ITER-WRITE-DRIFT` in `data/error-codes.json:258`. This is the one data edit the brief allows. It is chosen over a new sentence in `apply.md` because the brief asks for fewer sentences that a code change can falsify, and a ref must not carry the data's cases. The data tests (`tests/skills/iteration_plan/`, the protocol test) must still pass.
- M-9: the template of section 1 of this file is corrected: closeout `refs/settle.md:18,28,30,157` does state exit codes per script step and what a step prints. Also corrected there: the implement STOP table has 18 rows, not 17 (N-7).

Not done on purpose:
- N-3 (the command's fifth Options column "Needs or refuses"): the brief says to remove it if no exemplar command has it. The command of `sc:issue` has five columns, but they are Flag, Mode, Default, Values and Meaning; no exemplar command has a column that repeats the STOP rules. So the column is removed (X7 below), not kept.
- N-4 and N-5 (old, identical at base, not named by the brief): left.
- N-6: the design page's false statements about what exists on disk are left, and listed in section 10.4 for Clay.

### 10.2 Removal list (written before any cut; each line: what, and why)

SKILL.md
- X1 `SKILL.md:53` "A test compares this table with the folder in both directions." (N-1: no exemplar SKILL.md mentions a test).
- X2 `SKILL.md:106` "; a test compares the two lists in both directions" (N-1).
- X3 Build-state text (N-2): the Inputs row `--resume <run-id> --refresh` "not built in this version" (`:32`) and the Waves rows 8, 12 and R "not built in this version" (`:90`, `:94`, `:96`). The exemplar wave lists have no unbuilt rows, and the text goes stale when a wave is built.
- X4 "no driver code raises it" and "No code raises it in this version" in the Behavior cells of `E-ITER-NOT-A-PERSON-SESSION`, `E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT`, `E-ITER-HAND-EDIT-UNVERIFIED` (N-2). The rows stay, because the codes are in the data and the codes-both-ways test needs them; the cells say what the data says for the code.
- X5 The sentence "The driver and `data/` decide every rule: when a ref and the driver disagree, the driver is right." stays (it tells the session what to trust); nothing else of the purpose paragraph is removed.

Command and user guide
- X6 Command `:16` "This version builds waves 0 to 7, ... and ClickUp is not called." (N-2: build state, no exemplar command has it). The same build-state sentence of the user guide section (waves 8 and 12 and the refresh "are not built yet, so a run ends `partial`. ClickUp is not called.") goes too.
- X7 The fifth Options column "Needs or refuses" of the command (`:32-40`, N-3): it repeats the STOP rules at `:87-93` and no exemplar command has it. The table keeps four columns (Flag, Takes, Default, Meaning); the `--refresh` row keeps the meaning "not built in this version", because the flag is in the usage line.

Refs (M-8: stop conditions, files written and exit numbers that the session does not act on; kept: what the session does, when it calls which verb, what it tells the person)
- X8 `refs/intake.md:3` "Nothing is written until every read that can stop the run has passed; each refusal is a stop with a code from the error table of `SKILL.md`." (what the script decides; the error table has the stops). `:13` "where the run root is the `run_root` of the team file (default `~/.local/state/superclaude/iteration-plan/runs`)" (copy of `config.DEFAULT_RUN_ROOT`; the verb prints `dir=`). `:15` "The wave has ended when `intake` has made the run folder and its receipt is `ok`." (the driver's end check).
- X9 `refs/snapshot.md:5` the account of what `pull` reads and counts and when it writes (keep: run `pull` again on `E-ITER-SNAPSHOT-COUNT`); `:6` and `:7` the files `carryover` and `ongoing` write (keep what each tells the session); `:9` "Every call of this wave only reads GitHub. `pull --refresh` is not built in this version. The stops of this wave are in the error table of `SKILL.md`." (build state, a file-written claim and a pointer that the table already is).
- X10 `refs/cards.md:5` "needs the wave 1 snapshot. It reads the comments of every open in-scope issue, writes the input files, ... With no open in-scope issue it writes nothing." (files written). `:7` "A failed check prints the number of problems and the first one; every problem is in the `errors` list of the call's receipt." `:17` "; the review rounds stall one step earlier (`refs/review.md`)". `:19` "The stops of this wave are in the error table of `SKILL.md`."
- X11 `refs/themes.md:5` "refuses until wave 2 has ended. It writes the stub `plan/buckets.md` and the prompt and registers one worker." (shortened to what the verb makes). `:6` the "A failed check prints ..." sentence. `:7` "A theme larger than the slice size is `E-ITER-THEME-TOO-LARGE`: split it and rebuild. A cycle ... is `E-ITER-CYCLE`." (the error table says both).
- X12 `refs/links.md:3` "(`link_slice_size` in `data/thresholds.json`)" (a number's home). `:5` "needs wave 3 ended. It finds the candidate pairs, writes the pair list, one report stub ..." (shortened) and "`pairs --new` is not built in this version." `:8` "judges the reports as `check links` does and", "`apply links --dry-run` writes no plan file. Nothing reaches GitHub."
- X13 `refs/select.md:3` "It refuses unless wave 4 ended, and when an issue has no card.", "and writes `plan/selection.tsv`", "The rules are in `scripts/lib/selection.py`; the reasons are the closed lists ... of `data/vocabulary.json`. No time or capacity figure is a reason."
- X14 `refs/assign.md:3` "It refuses unless wave 5 ended.", "by the rules in `scripts/lib/assignment.py` and the closed lists ...", "and writes `plan/assignment.tsv` and `plan/themes.tsv`, both only when every story has a candidate."
- X15 `refs/map.md:5` "refuses unless wave 6 ended. It writes `plan/map.json`, `PLAN.md` ... Nothing is written when any of them fails." `:6` "It refuses when `plan/map.json` or `PLAN.md` is missing or the map is older than the run's files ..., then runs the `MAP-` checks of `scripts/lib/mapcheck.py` over the map and the two owner-facing texts. A failed check prints the number of problems and the first one, which starts with its check id; every problem is in the `errors` list of the call's receipt." `:12` "and a ruling the approver records carries the approver's quoted words".
- X16 `refs/review.md:3` "The shared review engine `superclaude review` keeps the ledger; the driver only reads it." and "The ledger holds the cap of rounds." `:9` the list of what `prepare qa` writes (kept: from round 2 it also writes the fixmap that step 2 uses). `:11` "Here `check qa` stalls with `E-ITER-WORKER-STALLED` as soon as a report fails and two worker ids have held the stub, so after a restart the first failed report already stalls, with no replacement." `:13` "Exit 0 is PASS, exit 10 is REVISE and exit 11 is ESCALATE." (the verdict word stays, the exit numbers go). `:15` "A `safety`, `data-loss`, `missing-requirement` or unreadable row must be resolved; only `other` rows (Decision rows) can be accepted." (copy of the data's blocking categories; `:19` already says a strict row is fixed, never accepted).
- X17 `refs/approve.md:5` "It refuses until the plan is built.", "(exit 1)", "the printed line carries the number of differences and the first one, and the full list is in the receipt and in `live/<stamp>.json`". `:6` "writes `apply-plan.tsv`, one row for each piece the release would set ... It writes nothing to GitHub." (shortened to what the session needs: a left-alone row is listed in the brief). `:8` "It refuses while the live read, the write plan or the plan review is stale, and waits while a strict review row is unresolved." `:15` "any other word or order is `E-ITER-APPROVAL-REFUSED`" and "The plan review must be PASS or accepted at its cap, or at its cap with every open Decision row named in `accept-findings`." (what the driver decides; the brief carries the exact line).
- X18 `refs/apply.md:3` "Only `apply --approved <approval id>` writes to GitHub, only rows of `apply-plan.tsv`, and never over a value that is already set. The exceptions are ... `Approved` is written only by the guarded function, only from the writer's account and last for its story." (Will Not Do holds it). `:8` "it writes `apply-dry.md` and nothing to GitHub or to the journal." `:9` "A row of a kind that the approval line dropped with `without`, or that the config switched off, is not run." `:10` "and writes `ready-check.md` with ..." (shortened).
- X19 `refs/return-contract.md:3` "It is refused with `E-ITER-RUN-LOCKED` while another session holds the run lock, unless the run is stopped." `:5` "it writes `result.md`, flips `record.md` to `Status: complete` and releases the run lock" and "An unbuilt wave ends when `record.md` holds its one line `wave <n> not built in this version`; its escalation starts `wave <n> is not built`." (build state). The `published` row's "nothing in this version creates one".

Design page (B-1, and the one false sentence the strip made)
- X20 `docs/designs/sc-iteration-plan.md:146` "and the wave table of `SKILL.md` is compared with `data/vocabulary.json`". `:43` the words "the waits," in D13.

Data
- X21 the clause of M-6 in `data/error-codes.json:258` (above).

Tests (M-7: no exemplar has paired negative tests or one function per check; closeout has 0 `pytest.raises`, issue 4; the driver behaviour tests are not touched)
- X22 `tests/skills/test_iteration_plan_protocol.py`: every paired negative test (the 47 `pytest.raises` tests from the `copy` fixture to the end of the file), the fixtures and edit helpers that only they use, the one-function-per-check structure (the `check_*` functions become plain test functions that read the real skill folder, as the exemplar tests do), `check_layout` with `BUILT_REFS` and `GONE_REFS` (they pin the 12 ref names and ban two others; the file-table-both-ways test already says every file is named and exists) and the test of the four deleted ref names. Kept: frontmatter and headings, the file table both ways, the error codes both ways (codes only), the nine result keys, no name, literal, source path, wide dash, Orca command or write verb, the three template checks, the agent and guard checks, and the eight names the ClickUp skill imports.
- X23 `tests/commands/test_iteration_plan_command.py`: the same (12 `pytest.raises` tests and the checker functions only they need), and the test that compares the command's Will and Will Not bullets with the skill's text by equality, if no exemplar command test has it (read first). Kept: the exemplar-shaped structure checks of the command.

Decisions taken while doing the removals (written here so that each is findable):
- X23, the Boundaries equality test of the command test (`test_boundaries_match_the_skill_will_do_and_will_not_do`): kept, because the exemplar command test has the same test (`tests/commands/test_closeout_command.py:139`, `test_boundaries_match_the_skill_will_do_and_will_not_do`), so the condition "if no exemplar command test has it" did not hold. The one other thing cut from that file, beyond the 12 `pytest.raises` tests and the checker functions, is the part of the examples check that re-implemented the driver's usage-stop rules (which flag combinations are refused, that `--refresh` is not a built form); the examples check now asks only that every example is a command line, uses flags of the Usage block, and that a first-run, a resume and a status example exist.
- X16, `refs/review.md`: the clause "a plan round refuses with `E-ITER-LIVE-STALE` while the live read or the write plan is missing or stale" (line 5) was also cut, as a what-stops-the-step sentence; the plan review (F3) asked for this to be named. The error table of `SKILL.md` still says "run `live` and `plan-writes` again" for that code.
- X22, the protocol test: the paired negatives of the `copy` fixture also included one test with no `pytest.raises` (`test_a_variable_repo_argument_passes_the_no_literal_check`, plan review F7); it went with the fixture. `check_layout` also asserted that every ref starts with a heading and that the driver files exist; both are covered by the file-table-both-ways test and the driver tests and were not kept.

### 10.3 Result of the changes

Sections 3 and 4 above describe the strip as pushed in commit 22ae7e9dd; this section counts against the base of this round, 1a85f4922.

#### What was done, item by item

Fix and restore:
- B-1 done: `docs/designs/sc-iteration-plan.md:146` no longer says the wave table is compared with `data/vocabulary.json`; D13 at `:43` no longer lists "the waits".
- B-2 done: the clause "abandons every worker still started and puts its stub back to what the driver wrote" is in the command Options cell of `--take-over`, the user guide row, `refs/cards.md` (repair paragraph) and the `SKILL.md` Inputs row, with the same meaning in each.
- M-1 done: the `SKILL.md` Rules bullet names exit 1 for a failed check or `waiting`; `refs/themes.md` and `refs/links.md` say a file still inside its quiet time exits 1 with `waiting` (`refs/cards.md` already did).
- M-2 done: `refs/return-contract.md` says a wait code also prints no block, and that `status --stop` of a wait code prints its `DECISION NEEDED:` line.
- M-3 done: `SKILL.md` names wave 11 among the refs that name the waits; `refs/apply.md` step 3 has the one clause about the review cap wait.
- M-4 done: `SKILL.md` and the command Will Not bullet say `--status` alone needs no run lock.
- M-5 done: the command cell and the user guide row say `--amend-config` refuses a change to a key the run cannot take in.
- M-6 done, by the data edit (the choice the brief left open): the clause pointing at a list in `refs/apply.md` is gone from the `when` text of `E-ITER-WRITE-DRIFT`. Nothing else in `data/` changed, and the data tests pass.
- M-9 done: section 1 of this file is corrected (exit codes and printed lines of exemplar script steps; 18 rows, not 17).

Removals (the X numbers of section 10.2):
- X1 and X2 done (the two sentences about tests in `SKILL.md`). X3 done (the `--refresh` Inputs row and the Waves rows 8, 12 and R). X4 done (the four "no driver code raises it" cells now say what the data says). X5: nothing removed, as listed.
- X6 done (the command paragraph on what this version builds, and the user guide sentence on waves 8 and 12). X7 done (the fifth Options column of the command is gone; the table has four columns; the `--refresh` cell keeps "not built in this version"). The user guide table had four columns already.
- X8 to X19 done as listed in 10.2, ref by ref. Differences from the list: `refs/intake.md` keeps "the run root is the `run_root` of the team file" without the default path; `refs/review.md` also lost the refusal clause of line 5 (see the decisions in 10.2); `refs/map.md` keeps "builds the work map, `PLAN.md` and one overview for each owner" as the description of the verb.
- X20 done (the two design page edits). X21 done (the data edit above).
- X22 done: the protocol test lost its 47 paired negative tests, the `copy` and `agent_copy` fixtures and their helpers, `check_layout`, `BUILT_REFS` and `GONE_REFS`; its 11 `check_*` functions became plain test functions that read the real skill folder. X23 done: the command test lost its 12 negative tests and its 9 checker functions (now plain tests); its Boundaries equality test is kept (decision in 10.2).

#### Counts before and after (base 1a85f4922 against the working tree)

| File | Lines | Bytes | Table rows |
|---|---|---|---|
| `SKILL.md` | 168 -> 164 | 15424 -> 15252 | 86 -> 82 |
| `refs/intake.md` | 15 -> 13 | 1856 -> 1522 | 0 -> 0 |
| `refs/snapshot.md` | 9 -> 7 | 805 -> 454 | 0 -> 0 |
| `refs/cards.md` | 19 -> 17 | 2140 -> 1758 | 0 -> 0 |
| `refs/themes.md` | 8 -> 8 | 1225 -> 894 | 0 -> 0 |
| `refs/links.md` | 11 -> 11 | 1233 -> 1015 | 0 -> 0 |
| `refs/select.md` | 7 -> 7 | 929 -> 672 | 0 -> 0 |
| `refs/assign.md` | 9 -> 9 | 892 -> 635 | 0 -> 0 |
| `refs/map.md` | 12 -> 12 | 1206 -> 625 | 0 -> 0 |
| `refs/review.md` | 19 -> 19 | 3119 -> 2509 | 0 -> 0 |
| `refs/approve.md` | 17 -> 17 | 2349 -> 1706 | 0 -> 0 |
| `refs/apply.md` | 12 -> 12 | 1744 -> 1247 | 0 -> 0 |
| `refs/return-contract.md` | 25 -> 25 | 2173 -> 1956 | 10 -> 10 |
| `src/superclaude/commands/iteration-plan.md` | 101 -> 99 | 6049 -> 5807 | 12 -> 12 |
| `docs/designs/sc-iteration-plan.md` | 1244 -> 1244 | 313415 -> 313330 | 405 -> 405 |
| `data/error-codes.json` | 270 -> 270 | 19022 -> 18905 | 0 -> 0 |
| `tests/skills/test_iteration_plan_protocol.py` | 846 -> 348 | 31785 -> 14284 | 0 -> 0 |
| `tests/commands/test_iteration_plan_command.py` | 478 -> 195 | 16493 -> 7537 | 0 -> 0 |
| `docs/user-guide/commands.md` (iteration-plan section) | 49 -> 49 | 3973 -> 3986 | 8 -> 8 |

Skill prose total (SKILL.md and the 12 refs): 35095 bytes -> 30245 bytes
test functions: protocol test 59 -> 10; command test 20 -> 9
pytest.raises: protocol test 47 -> 0; command test 12 -> 0
checker functions: protocol test 11 -> 0; command test 9 -> 0

Prose got shorter in total even though M-1 to M-5 added sentences back: this round's removals of file-written, refusal and exit-number sentences outweigh the restored clauses. The user guide section is 13 bytes longer: the two restored clauses are longer than the build-state sentence removed there. No size number is used as a limit anywhere.

#### Tests removed and why

- `tests/skills/test_iteration_plan_protocol.py`: all 47 `pytest.raises` paired negative tests, the fixtures and edit helpers only they used, `check_layout`, `BUILT_REFS`, `GONE_REFS`, and the one-function-per-check structure. Why: the check says no exemplar has them (the closeout test file has no `pytest.raises` and the issue test file four), they add maintenance without testing the driver, and the file-table-both-ways test already says every file exists and is named. Kept: frontmatter, headings and command paths; the nine result keys; the file table both ways; the error codes both ways (codes only); no source path, wide dash, Orca command or write verb; no deny-listed name or literal; the three template checks; the agent and guard check; the eight names the ClickUp skill imports.
- `tests/commands/test_iteration_plan_command.py`: the 12 `pytest.raises` negative tests, the parametrized broken-table and broken-example cases and their helpers, the nine `check_*` functions (now plain tests), and the usage-stop rules that the examples check re-implemented. Kept: frontmatter, section order, activation, usage flags, options with default and meaning, examples as command lines (a first run, a resume, a status), stop rules after activation, the Boundaries equality test, and no name or literal.
- Not touched: every test under `tests/skills/iteration_plan/`, `tests/hooks/test_iterplan_worker_guard.py` and `tests/skills/test_iteration_plan_return_contract.py`.

#### Test and lint output (logs in `.dev/tasks/to-do/TASK-WF-fixRound1Source-20261216-222839/artifacts/t12-*.log`)

| Command | Result |
|---|---|
| `make sync-dev` | exit 0 |
| `make verify-sync` | exit 0, "All components in sync." |
| `make lint-architecture` | exit 0, PASS with 5 warnings, all command-size warnings of other commands; `iteration-plan` has none |
| `uv run ruff check` and `uv run ruff format --check` on the two test files | exit 0 and exit 0 (2 files already formatted) |
| the import of the eight names (`DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`) from `tests/skills/test_iteration_plan_protocol.py` | exit 0 |
| `uv run pytest tests/skills/iteration_plan tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/commands/test_iteration_plan_command.py tests/hooks/test_iterplan_worker_guard.py tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py tests/docs` | exit 0: 2794 passed, 3 skipped (first run of this round, before the reader rounds) |
| `uv run pytest tests/unit/test_cli_install.py tests/cli/test_install_user_setup.py tests/cli/test_install_retired_files.py tests/agents tests/skills/test_primitive_dual_surface_lookup.py tests/core` | exit 0: 760 passed, 2 skipped |

Failures: none, so there is no failure to compare with the base commit. The full set has 94 fewer passed tests than the last run of the first round (2888): the removed negative tests and their parametrized cases. The 3 + 2 skipped tests were not examined.

#### Fresh readers, round 1 (the only round: no reader found a defect in an edited sentence that blocks)

One reader graded an item Blocking: the design page reader, for `docs/designs/sc-iteration-plan.md:137` (the `witnesses/` folder, which does not exist). That line is outside the two lines this round edited (43 and 146), the brief orders the design page's false statements left and listed (N-6), and 10.4 lists it. No reader found a Blocking item in a file this round changed, so there was no reason for a second round.

Seventeen fresh readers ran in parallel with no edit notes: one for `SKILL.md`, one for each of the 12 refs, one for the command, one for the user guide section, one for design page lines 35 to 50 and 135 to 155, and one comparer against section 1. Their reports are in `.dev/tasks/to-do/TASK-WF-fixRound1Source-20261216-222839/artifacts/t13-round-1/` (after the package is archived, the same folder is under `.dev/tasks/done/`).

| Reader | Blocking | Medium | Note | What held, and what changed |
|---|---|---|---|---|
| `SKILL.md`, `intake`, `snapshot`, `cards`, `themes`, `links`, `select`, `assign`, `map`, `approve`, `apply`, command | 0 | 0 | 0 | nothing found |
| `return-contract.md` | 0 | 1 | 0 | Held. The sentence "`--final` ... closes the run in whatever state it is" left out that `status --final` is refused while another session holds the run (`closeout.py:463-475`). Added the clause "(it is refused while another session holds a run that has not stopped)" (the final review of the package noted that the first wording left out the stopped case; `closeout.py:463-475`). |
| `review.md` | 0 | 1 | 0 | Held. "`ledger verdict` prints PASS, REVISE or ESCALATE" is not exact: it prints a JSON object with a `decision`, and exits 0, 10 or 11. Changed to "prints a `decision` of PASS, REVISE or ESCALATE (a REVISE or ESCALATE leaves a non-zero exit, which is the answer, not a failure)". |
| user guide section | 0 | 1 | 0 | Held, left on purpose. The sentence at `commands.md:465` says the command is on `master` after the `v6.1.0` tag. The command file is only on this branch today, so the sentence is false until the branch is merged. It is a statement about where the file is released, not about the code, this round did not touch it, and it is not on the brief's list; left, and named here. |
| design page lines | 1 | 5 | 1 | Not a defect of this round and not edited, per the brief (N-6): every item is a design statement about a part not built yet. Listed in 10.4. |
| comparer | 0 | 29 | 14 | None blocks. Most Medium items are the sentences the brief told me to restore or keep (the `waiting` exit, the wait codes that print no block, the take-over abandon clause, the approval line grammar, the `--status` lock carve-out, the amend refusal). The rest are sentences that repeat what the driver decides in one ref or the command and were not on the removal list. Not cut, because the brief fixes what is removed and asks for a stop when a round has no Blocking item. |

Each comparer finding (report `comparer.md`; all are copies of what the driver or data decides, none disagrees with it, so "held" means the comparer's description is accurate). "Brief" means the brief told me to keep or restore the sentence.

| Id | Where | Sentence (start) | Held | Changed |
|---|---|---|---|---|
| C1 | `SKILL.md:43` | "exits 0 when it is done, 1 when a check failed or a file is still waiting" | yes | no: the `waiting` exit is brief item M-1 |
| C2 | `SKILL.md:45` | "A job the wave's end check rejects gets one replacement" | yes | no: not on the removal list |
| C3 | `SKILL.md:29` | "which also abandons every worker still started" | yes | no: brief item B-2 |
| C4 | `SKILL.md:47` | "a rule that needs the approver carries the approver's own words" | yes | no: not on the removal list |
| C5 | `SKILL.md:48` | "`status --final` closes the run" | yes | no: not on the removal list |
| C6 | `SKILL.md:57-66` | the files table of `scripts/lib` modules | yes | no: the exemplars have a files table; the strip did not touch it |
| C7 | `SKILL.md:104-143` | error table Behavior and Scenario cells | yes | no: the error table is as the first round left it; the brief changed four stub-code cells only |
| C8 | `SKILL.md:125` | "A replacement worker also failed, the worker preflight refused" | yes, incomplete against the data | no: not on the removal list |
| C9 | `SKILL.md:130-132` | handoff rows for waves 7 and 8 | yes | no: rows follow `data/error-codes.json`, which may not change |
| C10 | `SKILL.md:158` | "write over a value that is already set" | yes | no: a Will Not rule of the exemplar shape |
| C11 | `SKILL.md:163` | "the publish and ClickUp skills come only from the config fields" | yes | no: not on the removal list |
| C12 | `SKILL.md:17` | "when a ref and the driver disagree, the driver is right" | yes | no: not on the removal list |
| C13 | `SKILL.md:35` | "the worker guard refuses a path that starts with `~`" | yes | no: Note |
| C14 | `SKILL.md:46` | "only a checker verb flips it to `Status: complete`" | yes | no: Note |
| C15 | `SKILL.md:33-38` | the Term and Meaning table | yes | no: Note |
| C16 | `SKILL.md:42,164` | "There is no `--unattended` mode" / "`--status` alone needs no run lock" | yes | no: the lock clause is brief item M-4 |
| C17 | `SKILL.md:4` | `allowed-tools` lists `Skill` | yes | no: Note, not on the removal list |
| C18 | `refs/intake.md:12` | "takes in each changed key as a `config-change` ruling" | yes | no: not on the removal list |
| C19 | `refs/intake.md:13` | "The run folder is `<run root>/<run-id>`" | yes | no: not on the removal list |
| C20 | `refs/snapshot.md:5-7` | "reads once more by itself" | yes | no: Note |
| C21 | `refs/cards.md:17` | "The id must be new in the run" | yes | no: not on the removal list |
| C22 | four refs and `SKILL.md:43` | "waits out its quiet time: the call exits 1 and prints `waiting`" | yes | no: brief item M-1 asks for it in each place |
| C23 | `refs/links.md:5` | "With no candidate pair it records `no-pairs`" | yes | no: not on the removal list |
| C24 | `refs/links.md:11` | "A link adjustment never decides a gate" | yes | no: not on the removal list |
| C25 | `refs/select.md:7` | "A `person` ruling marks wave 6 stale" | yes | no: a ruling rule the session acts on; kept |
| C26 | `refs/assign.md:5,9` | "a `person` ruling does not make anyone a candidate" | yes | no: a ruling rule the session acts on; kept |
| C27 | `refs/map.md:3,5,12` | "builds the work map, `PLAN.md` and one overview" | yes | no: the verb's job, kept |
| C28 | `refs/approve.md:5,6,8,9` | "A set value that the release may not write over is left alone" | yes | no: not on the removal list |
| C29 | `refs/approve.md:15` | "optionally followed by, in this order, `without <kind>`" | yes | no: the approval line grammar is what the approver types; kept |
| C30 | `refs/review.md:9,15,19` | "raise the same wait while such a strict row is unresolved" | yes | no: brief item M-3 sentence |
| C31 | `refs/apply.md:7,9,12` | "the newest live read must be later than the approval" | yes | no: not on the removal list |
| C32 | `refs/apply.md:12` | the seven state words | yes | no: Note |
| C33 | `refs/return-contract.md:3,5,16-23` | "`--final` checks no wave and closes the run" | yes | no: brief items M-1 and M-2 live here; the reader's separate finding on this line was fixed (above) |
| C34 | `refs/return-contract.md:16`, `refs/links.md:3` | "the 12 hex plan code" | yes | no: Note |
| C35 | `refs/cards.md:11-17` | "The worker loop is the same in waves 2, 3, 4 and 9" | yes | no: Note; the heading is kept on purpose |
| C36 | command `:33,35,36` | the take-over and amend Options cells | yes | no: brief items B-2 and M-5 |
| C37 | command `:54,91` | "prints no block" | yes | no: brief item M-2 |
| C38 | user guide `:469` | "The approver answers with one exact line" | yes | no: the user guide describes the approval line to the person |
| C39 | user guide `:479,485-491` | flag validation rules in the Options cells | yes | no: the user guide row is brief item B-2 |
| C40 | protocol test `:274-318` | the `@@NAME@@` and `{{NAME}}` marker checks | yes | no: not on the removal list; the test is the first round's structure test |
| C41 | protocol test `:254-268` | the numeric-limit and literal-pattern regexes | yes | no: Note |
| C42 | protocol test `:324-348` | the worker agent guard test | yes | no: Note |
| C43 | command test `:27-35,140-143` | the pinned `USAGE_FLAGS` set | yes | no: Note |

Each design page reader finding (seven items) is in 10.4, with the statement, the line and the true fact; none is edited, by the brief.

What the comparer said is missing against the template: waves 8 and 12 have no row in the `SKILL.md` Waves table and no sentence says they are not built (the removal of those rows and of the build-state sentence was the brief's item N-3); the error table still names waves 7 and 8 in a few rows because it follows the data file.

After the two edits above I ran the checks again:

| Command | Result |
|---|---|
| `make sync-dev` | exit 0 |
| `make verify-sync` | exit 0 |
| `make lint-architecture` | exit 0 |
| `uv run ruff check` and `uv run ruff format --check` on the two test files | exit 0 and exit 0 |
| the whole Task 12 set again (the main set of the table above, with `tests/hooks/test_iterplan_worker_guard.py`, `tests/core/test_how_we_work_routing_table.py`, `tests/recommend/test_routing_refresh.py` and `tests/docs`) | exit 0: 2794 passed, 3 skipped |
| the install, agents, dual-surface and core set again | exit 0: 760 passed, 2 skipped |
| the eight imports again | exit 0 |
| dash scan of `SKILL.md`, the refs and the command | no em dash and no en dash |

#### Not verified

- The comparer's 29 Medium items were not each answered with a cut; they are named in its report, not repaired.
- The 3 + 2 skipped tests were not examined, and the full test suite (all of `tests/`) was not run; the sets above are the brief's list plus the install, agent, dual-surface and core tests. Both sets were rerun in full after the last edit.
- No live GitHub or ClickUp call was made, so nothing here shows the driver working against the real services.
- The reflect plan review of the plan for this round ran as one reviewer with an inline check, not a panel.

#### Deviations from the brief and the plan

- The plan review ran at the single-reviewer level (one `reflect-reviewer` plus an inline check). Its report gave 0 blocking and 3 Medium findings. The Medium pass was skipped, because the helper `remediate.py medium-ids` could read no finding from a plain-text report (0 of 3), and the contract says so in one `unresolved` line. The three Medium findings were handled while building: Task 1 and Task 2 checked together, Task 10 read after Task 2, and the clause of `review.md` line 5 that the plan's Task 7 acceptance forbade was cut.
- Reviews of Tasks 6 to 11 ran side by side. Task 7 needed one repair (a leftover list of files in `review.md`), and Task 10 needed one re-review (its third acceptance criterion had no named decision to read until section 10.2 got it).
- The first-round managed package (`TASK-WF-resultStripPlann-20261216-195929`) was left open, as in the first round: its Task 12 has no `complete` line. It is not part of this order.
- `fix-round-1-source.md` (the source of this round's plan) is committed next to the result file; the plan review folder `.dev/reflect/pre-fixRound1Source-20261216222839/` is not staged, as in the first round.
- The first final review of the package (the archive gate) answered `issues`: Task 14's criterion "`git status` is clean for tracked paths" was not true, because the wording fixes made after the Task 14 review and the ledger line were not yet committed. It also noted the `--final` clause of `return-contract.md` (fixed, see the readers table) and a wrong path in this section (fixed). I committed and pushed those, and ran the gate again with a new final review.
- The comparer's Medium items were not repaired (see the readers table). The user guide Medium item about the `master` branch was not changed.

### 10.4 Design page statements that are false and were left (for Clay)

For Clay. The independent check (its section 7, item N-6, and its section 4 fresh read of the design page) found these statements in `docs/designs/sc-iteration-plan.md` that say something exists on disk or is true of the code and is not. The check found each of them identical at the base commit 0d18af13c, so the strip did not cause them; they are left on purpose by this round (the brief says to list them, not to edit them). The statements and line numbers are the check's wording, copied; I did not re-verify each one, and this round's two edits (lines 43 and 146) moved no line.
- `:7` the line "Design only: nothing is built".
- `:133` the eight-module `lib/` listing.
- `:137` and `:581` `data/witnesses/`.
- `:872` `test_handoffs.py`.
- `:535-565` the 26 templates.
- `:111` and `:169` the `--refresh` and ClickUp-call rows.
- `:437-438` the `qa` targets.
- `:485`, `:571`, `:1192`, `:1196` the open items marked "UNVERIFIED".
- `:821` `chains.md`.
- `:460` `worker --stub`.
- `:485` `check cards` catching foreign edits.
- `:885` and `:1067` stale line numbers of other files.
Changed by this round, not left: the clause of `:146` about the wave table (B-1) and the words "the waits," of D13 at `:43` (the strip had deleted the waits section of `SKILL.md`; fix round 1 deleted the wave-table-versus-data claim and the waits entry in D13).

The fresh reader of design page lines 35 to 50 and 135 to 155 (round 1 of the readers, report `artifacts/t13-round-1/reader-design.md` in the package) found more statements of the same kind, checked against the code. It graded the first Blocking and the others Medium or Note; under the brief none is edited here. All describe a part this version does not build:
- `:137` lists a `witnesses/` folder under `data/`; the folder does not exist (the same item as above, now checked: `data/` holds only the six JSON files).
- `:41` D12 says built files carry a hashed fence, text after the fence survives a rebuild and an edit inside the fence stops the rebuild; no code writes a fence in this version (wave 8 is not built).
- `:41` says the session calls the publish skill with the `Skill` tool when the person answers the publication wait; no verb, ref or session step does that in this version (wave 12 is not built). The `publish_skill` and `publish_monitor` fields are only validated.
- `:39` D9 says `blocked-by` and `blocked-by-remove` default to off and are switches in config; the config refuses `true` for both in this version (`scripts/lib/config.py:481-485`), so they are not switchable yet.
- `:50` says this skill calls the ClickUp skill named by `clickup_skill` at wave 13; wave 13 only closes the run and prints the block.
- `:38` says there are five prompt kinds including the re-check; no re-check prompt file exists (`templates/prompts/` holds four).
- `:135` says `templates/` is the only folder the protocol test globs; the test globs the whole skill folder, `refs/` and `scripts/` as well.

### 10.5 Pushed

Pushed: commit fae570f2b83821fdb5dc525ae144d08eeb1df0d6 on `origin clayphi/iteration-plan-build-i2` (normal push, no force; `git ls-remote origin clayphi/iteration-plan-build-i2` showed that hash right after the push). It holds fix round 1: the skill, command, user guide, design page, data and test changes, this file, `fix-round-1-source.md` and `.dev/tasks`. Nothing under `.claude/` was staged. No pull request was opened. A later commit on the same branch holds only the ledger and archive step of this round's package and this section.

## 11. Fix round 2

Order of Clay (via the coordinator), 16 Dec 2026: fix cycle 2 of at most 3, after the second independent check failed with 2 Blocking findings. Brief: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/strip-planning-fix-round3.md. The check: /home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-strip-planning-2.md (section 7). Base of this round: commit 4cf7e6969 (the branch head after fix round 1). Status: the changes in 11.1 were listed before any of them was made; 11.2 records what was done and checked, and the push is recorded in 11.3.

### 11.1 Changes (written before any edit; each line: where, what, and the code that makes it true)

Blocking:
- B-3, `docs/designs/sc-iteration-plan.md`, eight lines, each rewritten or cut so that it says only what the two stripped tests do now (nothing is added):
  - `:279` names `check_no_literals`, which no longer exists: say that a test in `tests/skills/test_iteration_plan_protocol.py` enforces the no-literal rule (`test_no_literal_of_the_deny_list_in_the_skill_folder`).
  - `:571` says the protocol test applies the coordinator's `check_templates_stub_first` and has a "three-header rule" UNVERIFIED sentence: say what the three template tests check (class A: first line `Status: incomplete`, a fill marker, no marker of another class; class P: no stray `@@` and every name filled by a script; class B: no Status line and every `{{NAME}}` filled by a script) and cut the UNVERIFIED sentence.
  - `:828` (R12) says "One ref per built wave" is checked: cut that clause; the test checks the `SKILL.md` file table against the folder both ways and that every ref named in the prose exists.
  - `:830` (R14) says the command test checks usage stops: cut "Usage stops" and "command test" (the command test checks the usage block, the Options table, the examples and the STOP rules section only); `test_config.py` stays for the wave 0 config refusals.
  - `:852` says "static checks with paired negatives (break one thing in a copy, the check must raise)": no test does that now; say static checks of the folder and the command.
  - `:854` says "every example is a built form": the command test checks that each example is a command line that uses only Usage flags.
  - `:855` is rewritten to the ten tests of the protocol test (frontmatter and headings; the nine result keys; the file table both ways; the error table against `data/error-codes.json` by code only; no source path, wide dash, Orca command, write verb, deny-listed name or literal; the three template classes; the worker agent file and its guard), without the function names `check_layout`, `check_file_table`, `check_error_codes`, `check_result_block`, `check_skill_md`, `check_templates_*`, without the layout check (the twelve refs and the absence of `refs/files.md` and `refs/errors.md`) and without the paired negatives.
  - `:1195` says the protocol test compares "files, codes, waves, keys": no test compares waves; cut "waves".
- B-4 (code: `state.install_hashes` and `check_install` hash the installed scripts, data, templates, the agent copy, the guard script and the team file, compare them at the start and the end of each worker wave and, on a difference, write `state["stopped"]`; every later verb refuses with `E-ITER-OVERWRITE-REFUSED` (`state.py:663-723`, `workers.py:256-263` and `500-509`); only an accepted `intake --run --amend` moves the team file's hash (`state.reset_config_baseline`); a run that is stopped, or closed by `status --final`, cannot be resumed or taken over (`state.hold` and `refuse_if_stopped`, `state.py:179-192` and `716-723`; `iterplan.py:393-399`)). One clause each:
  - `SKILL.md:124`, the `E-ITER-OVERWRITE-REFUSED` row: add "or the team file" to the scenario, and say in the behavior that a changed team file (not taken in with `intake --run --amend`) or installed file marks the run stopped for good.
  - the command's `--amend-config` cell: add that without it a team file edit found at the start or end of a worker wave stops the run for good.
  - the command's `--resume` cell: add that a stopped or closed run is not continued or taken over.
  - the user guide rows for `--resume` and `--amend-config`: the same two clauses.

Medium:
- M-10, the `waiting` sentence of `SKILL.md:43`, `refs/cards.md:7`, `refs/themes.md:6`, `refs/links.md:7`: call it again later when `why=changing`; when `why=deadline` the worker did not write and must be replaced (`state.quiet_status`, `state.py:747-762`; `iterplan.py:1089-1100`; the third label `reset` means the worker flipped the status itself and the quiet time restarts, so a later call is right).
- M-11, `SKILL.md:130-132` and `:140`, the four codes that nothing in this version raises (`E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT`, `E-ITER-HAND-EDIT-UNVERIFIED`, `E-ITER-KIND-NOT-APPROVED`): the behavior cell says "Not raised in this version" the way the data's `when` text does, so the cell no longer reads as a live rule.
- M-12, `refs/return-contract.md`: one sentence that every run that has not stopped ends `partial` in this version, because waves 8 and 12 are not built and each is listed in `escalations` (`closeout.py:250-256`, `outcome_of` at `:260`), and that the `next` text "install a later increment of the skill, then resume this run" (`closeout.py:60`) cannot be followed once `status --final` has closed the run.
- M-13, the command's Will Not bullet and the same bullet of `SKILL.md` (the Boundaries test needs them equal): add that two sessions that give no `--session` share one lock (`iterplan.py:240-242`: `--session`, else `ITERPLAN_SESSION`, else the word `session`).
- M-14, `refs/apply.md:3`: `ready-check` judges a story only when its `approved` row last ended `verified`; after a repeat of `apply --approved` that row reads `already-correct` and the story is left to a person (`apply.py:478-481`, `readycheck.py:350-357`), so run `ready-check` after the run that verified the rows.
- M-16, `refs/review.md:15`: at the cap with a strict row still open, only a new loop helps (`qa.py:120-140`: `check_cap` refuses whatever the rulings; the way on is a changed team file key or a change found by `live`).

Not in scope, not touched: M-15, the old driver hazards D-1 to D-5 (the coordinator reports them to Clay), the design page's old false statements (10.4 stays as it is), `refs/intake.md:12` (it already says `--amend` takes in a changed team file; the brief names no change there), the driver, the data files and the driver tests.

Expected counts: the prose files change by a few words each; the design page keeps 1244 lines or loses a few; no test is added or removed.

### 11.2 Result of the changes

#### What was done, item by item

Every item of 11.1 is done as listed there. Where the code was read first, the line is named.

| Item | Where | What changed | Code read first |
|---|---|---|---|
| B-3 | `docs/designs/sc-iteration-plan.md` lines 279, 571, 828, 830, 852, 854, 855, 1195 | Eight lines rewritten or cut, 8 insertions and 8 deletions, no line moved. The no-literal rule names no function (`:279`); the template sentence says what the three template tests check and the UNVERIFIED sentence is cut (`:571`); "One ref per built wave" is cut (`:828`); "Usage stops" and "command test" are cut (`:830`); "paired negatives" is replaced by "static checks of the skill folder and the command" (`:852`); the examples are "a command line that uses only Usage flags" (`:854`); the protocol test line lists what the ten tests check, with no function names, no layout check and no paired negatives, and with the git or gh write verb check limited to `SKILL.md` and the refs (`:855`); "waves" is cut from "files, codes, waves, keys" (`:1195`). Nothing else of the page changed. | `tests/skills/test_iteration_plan_protocol.py` (ten tests) and `tests/commands/test_iteration_plan_command.py` (nine tests) |
| B-4 | `SKILL.md:124`, the command `--resume` and `--amend-config` cells, the user guide rows for the two flags | The `E-ITER-OVERWRITE-REFUSED` row names the team file and says an installed file change or an unamended team file edit marks the run stopped for good; the `--resume` cells say a stopped or closed run is not continued or taken over; the `--amend-config` cells say that without it a team file edit found at the start or end of a worker wave stops the run for good | `state.py:179-192`, `:687-723`; `workers.py:256-263`, `:500-509`; `iterplan.py:390-400` |
| M-10 | `SKILL.md:43`, `refs/cards.md:7`, `refs/themes.md:6`, `refs/links.md:7` | The `waiting` sentence says to call again when `why=changing` or a worker flipped the status itself, and to replace the worker when `why=deadline` | `state.py:747-762`; `iterplan.py:1089-1100`; `cards.py:437-443` |
| M-11 | `SKILL.md:130-132`, `:140` | The Behavior cells of `E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT`, `E-ITER-HAND-EDIT-UNVERIFIED` and `E-ITER-KIND-NOT-APPROVED` read "Not raised in this version" | `data/error-codes.json` `when` text of the four codes |
| M-12 | `refs/return-contract.md:5` | One sentence: every run that has not stopped ends `partial` in this version because waves 8 and 12 are not built; their `next` text cannot be followed once `status --final` has closed the run | `closeout.py:60`, `:250-256`, `:260` |
| M-13 | the command Will Not bullet and the same bullet of `SKILL.md` | "two sessions that give no `--session` share one lock", `--status` carve-out kept; the two bullets are equal | `iterplan.py:240-242`, `:390-400` |
| M-14 | `refs/apply.md:3` | `ready-check` judges stories whose `approved` row last ended `verified`; after a repeat of `apply --approved` the row reads `already-correct` and the story is left to a person; run `ready-check` after the run that verified the rows | `apply.py:477-481`; `readycheck.py:350-357` |
| M-16 | `refs/review.md:15` | One sentence: at the cap with a strict row still open, only a new loop helps | `qa.py:120-140` |

Not touched, as the brief says: M-15, the driver hazards D-1 to D-5, the old false statements of the design page (10.4 stays as it is), `refs/intake.md`, the driver, the data files and the driver tests.

#### Counts before and after (base 4cf7e6969 against the working tree)

The prose files grow by a few clauses, as the order asks (one clause or sentence each); the design page loses 716 bytes. No size number is a limit.

| File | Lines before | Lines after | Bytes before | Bytes after |
|---|---|---|---|---|
| `SKILL.md` | 164 | 164 | 15252 | 15605 |
| `refs/cards.md` | 17 | 17 | 1758 | 1889 |
| `refs/themes.md` | 8 | 8 | 894 | 1025 |
| `refs/links.md` | 11 | 11 | 1015 | 1146 |
| `refs/return-contract.md` | 25 | 25 | 1956 | 2242 |
| `refs/apply.md` | 12 | 12 | 1247 | 1416 |
| `refs/review.md` | 19 | 19 | 2509 | 2573 |
| `src/superclaude/commands/iteration-plan.md` | 99 | 99 | 5807 | 6014 |
| `docs/user-guide/commands.md` | 1527 | 1527 | 105415 | 105568 |
| `docs/designs/sc-iteration-plan.md` | 1244 | 1244 | 313330 | 312614 |

#### Test and lint output (logs in `.dev/tasks/to-do/TASK-WF-fixRound2Source-20261216-235309/artifacts/t7-*.log`; after the package is archived the same folder is under `.dev/tasks/done/`)

| Command | Result |
|---|---|
| `make sync-dev` | exit 0 |
| `make verify-sync` | exit 0 |
| `make lint-architecture` | exit 0 |
| `uv run ruff check` and `uv run ruff format --check` on the two test files | exit 0 and exit 0 |
| the import of the eight names (`DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`) from `tests/skills/test_iteration_plan_protocol.py` | exit 0 |
| `uv run pytest tests/skills/iteration_plan tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/commands/test_iteration_plan_command.py tests/hooks/test_iterplan_worker_guard.py tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py tests/docs` | exit 0: 2794 passed, 3 skipped |
| `uv run pytest tests/unit/test_cli_install.py tests/cli/test_install_user_setup.py tests/cli/test_install_retired_files.py tests/agents tests/skills/test_primitive_dual_surface_lookup.py tests/core` | exit 0: 760 passed, 2 skipped |

Failures: none, so there is no failure to compare with the base commit. No test is added or removed this round. The 3 + 2 skipped tests were not examined.

The same eight commands were run again after the last edit of this round (the deletion of the `:571` sentence of the design page, which followed the first review of Task 8 and the round 3 reader), and the logs `t8-*.log` in the same folder are from that run (they were first written after the two design page fixes of round 1 and overwritten by the later run): all exit 0, with 2794 passed, 3 skipped and 760 passed, 2 skipped.

#### Fresh readers (three rounds)

Round 1: ten fresh readers ran in parallel with no edit notes: one for each of `SKILL.md`, `refs/cards.md`, `refs/themes.md`, `refs/links.md`, `refs/return-contract.md`, `refs/apply.md`, `refs/review.md`, the command, the user guide section and the changed lines of the design page. Reports: `.dev/tasks/to-do/TASK-WF-fixRound2Source-20261216-235309/artifacts/t8-round-1/` (after the package is archived, the same folder is under `.dev/tasks/done/`). Round 2: one fresh reader on the eight design page lines, after the two fixes below (`t8-round-2/`). Round 3: one fresh reader on the same lines, after the Task 8 review made the `:571` sentence go (`t8-round-3/`). The plan has no comparer: the plan review took it out, because the order lists readers only.

Readers with no finding in round 1: `SKILL.md`, `cards.md`, `themes.md`, `links.md`, `apply.md`, `review.md` and the command.

| Round | Reader | Id | Sentence (start) | Held | What changed or what is left |
|---|---|---|---|---|---|
| 1 | `return-contract.md` | R1 Note | "Anything unfinished in a run that has not stopped is listed in `escalations`" (`:5`) | yes: only the first unfinished built wave is listed (`closeout.py:225-238`) | left, a Note on a sentence this round did not change |
| 1 | user guide | R1 Medium | "It is on `master` after the `v6.1.0` tag" (`commands.md:465`) | yes: the command is on this branch only until it is merged | left on purpose, as in fix round 1 (10.3); this round did not touch it |
| 1 | design page | R1 Blocking | "Only the checker verb flips it (`--complete <file>`) ..." (`:571`) | yes: no `--complete` flag exists; the check verbs flip the first line themselves | fixed in the Task 8 fix pass: the whole sentence is deleted (deleting is allowed on the design page; line 571 is one of the eight B-3 lines). My first reading was to leave it as an old statement about the driver; the Task 8 review held that this was not supported, because the line was rewritten by this round and the item was Blocking |
| 1 | design page | R2 Blocking | "after the checker and `iterplan quiet <file>` both exit 0" (`:571`) | yes: the check verb measures the quiet time itself | fixed, the same deletion as R1 |
| 1 | design page | R3 Medium | "Only the checker verb flips it" (`:571`) | yes: `status --final` also flips `record.md` | fixed, the same deletion as R1 |
| 1 | design page | R4 Medium | "a test in `tests/skills/test_iteration_plan_protocol.py` enforces it" (`:279`) | yes: the test checks the deny-listed names and the literal patterns, not every kind of name the rule lists | fixed: the sentence now says the test "checks the deny-listed names and the literal patterns" |
| 1 | design page | R5 Medium | the R15 row names `test_iteration_plan_return_contract.py` by bare name (`:831`) | yes: the file is in `tests/skills/`, not `tests/skills/iteration_plan/` | left: not one of the eight lines this round changed; listed below |
| 1 | design page | R6 Note | "as `tests/skills/test_issue_estimate_agent.py` checks for the estimator" (`:855`) | yes: that test checks no `onFailure` | fixed: the clause is deleted |
| 2 | design page | R1 Blocking and R2 Medium | the same sentence of `:571` (found again: it was still in the line when this reader ran) | yes | fixed by the same deletion, after the Task 8 review (above) |
| 3 | design page | R1 Medium | "Files listed by bare name live in `tests/skills/iteration_plan/`" (`:852`) | yes: `test_handoffs.py`, named at `:872`, exists nowhere under `tests/` | left: the bare name is in `:872`, which this round did not change; listed below |
| 3 | design page | R2 Note | "fixtures are scrubbed recorded responses in `fixtures/recorded/`" (`:852`) | yes: `iteration4-shape.json` is a generated shape, not a recording | left: old sentence, a Note; listed below |

Round 3 (one reader, the same eight lines, after the deletion of the `:571` sentence) found no Blocking item and agreed with every other sentence of the eight lines against the two test files. The third round is the last one allowed.

#### Design page statements found false and left (for Clay)

Found by the readers in lines this round touched, but not written or changed by this round, and outside the order ("the design page's old false statements"; 10.4 stays as it is):
- `:831` the R15 row names `test_iteration_plan_return_contract.py` as a bare name, which line 850 says lives in `tests/skills/iteration_plan/`; the file is in `tests/skills/`.
- `:852` and `:872` "Files listed by bare name live in `tests/skills/iteration_plan/`", while `test_handoffs.py` (`:872`) does not exist anywhere under `tests/` (it belongs to the unbuilt handoff wave; 10.4 lists it already).
- `:852` "fixtures are scrubbed recorded responses in `fixtures/recorded/`": `iteration4-shape.json` there is a generated shape of the board, not a recording.

#### Not verified

- The readers read, they did not run the driver; no end to end run of the driver with the shorter prose was made, and no live GitHub or ClickUp call.
- The full test suite (all of `tests/`) was not run; the sets above are the brief's list plus the install, agent, dual-surface and core tests. The 3 + 2 skipped tests were not examined.
- The code line citations of 11.1 were read by the plan reviewers and by the task reviewers, not by a separate pass over the whole driver.
- M-15 and the driver hazards D-1 to D-5 were not looked at (the order excludes them).

#### Deviations from the order and the plan

- The plan review ran as one reviewer (Tier 1), as in fix round 1. It found 2 Blocking findings (F1: the `waiting` criterion left out the case where a worker flipped the status itself; F2: a sweep of the design page that the source does not list) and 2 Medium findings (Task 7 dependencies; a comparer in Task 8). The surgical route repaired the two blockers on a copy (archived package `TASK-WF-fixRound2Source-20261216-234211`), the re-review found both resolved, then the one Medium pass repaired F3 and F4 (archived package `TASK-WF-fixRound2Source-20261216-235026`), and the final review found no Blocking item and one Medium item that was not repaired: Task 8's stop rule does not say that a logged item in an unchanged file does not count. This file says it above.
- Task 8 needed a second attempt: its first review held that the Blocking item of round 2 (the `--complete` sentence of `:571`) was on a line this round rewrote and was not an old statement to leave. The sentence was deleted, round 3 ran, and the second review is recorded in the ledger. The three rounds are the cap.
- Task 6 needed one fix pass: its first review found that line 855 listed the git or gh write verb check with the folder-wide checks, while the test applies it to `SKILL.md` and the refs only. The re-review marked it resolved.
- The `waiting` clause in the refs reads "call it again later when `why=changing` or a worker flipped the status itself, and replace the worker when `why=deadline`", a little longer than the plan's short form; it says the same.
- The comparer of the first rounds was not run, because the repaired plan drops it.
- The first round of the whole strip left its package `TASK-WF-resultStripPlann-20261216-195929` open; it is not part of this order.

### 11.3 Pushed

Pushed: commit 93b42b8d4d27347fc3d3de02ae937558e059b57f on `origin clayphi/iteration-plan-build-i2` (normal push, no force; `git ls-remote origin clayphi/iteration-plan-build-i2` showed that hash right after the push). It holds fix round 2: the skill, command, user guide and design page changes, this file, `fix-round-2-source.md` and `.dev/tasks` (the two archived plan packages and the open one). Nothing under `.claude/` was staged. No pull request was opened. A later commit on the same branch holds only the ledger and archive step of this round's package and the Status lines of this file.

## 12. PR

### 12.1 The pull request and its final state

- **Pull request 1429**: https://github.com/IronbellyOrg/IronClaude/pull/1429, "feat(iteration-plan): the iteration planning skill, waves 0 to 7, stripped to the exemplar shape". Base `integration`, head `clayphi/iteration-plan-build-i2`. It was opened with `/sc:pr-submit --monitor 3` (4 review rounds at most, merge guard `draft`), as a draft, and the returned URL names `IronbellyOrg/IronClaude`. The body links issue 1359 as "Related issue" and does not use Closes or Fixes. It says the pull request replaces the draft-era pull request 1326.
- **Pull request 1326 was not touched**: no comment, no close, no merge. Nothing was merged.
- **State when this section was written**: OPEN, still a draft, `mergeable`. All 5 checks pass on the head `c2da67d5ea9a6185d4cbd9816cda060491b8eb5e` (Lint, Plugin, Sync and Dependency Checks; Test on Python 3.10; the two swarm lanes; the Doctor check). The merge guard did not mark it ready: **held**, reason `threads_blocking` (one verified review thread is left open, see 12.4). To mark it ready by hand after looking at that thread: `gh pr ready 1429 --repo IronbellyOrg/IronClaude`.
- The commit that holds this section sits on top of `c2da67d5e` and changes only this file; no reviewer looked at it, and its own CI run is not part of the state above.

### 12.2 Before the pull request

- `origin/integration` was merged into the branch (it was 307 commits ahead). Seven files conflicted (`CHANGELOG.md`, `docs/user-guide/agents.md`, `docs/user-guide/commands.md`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/core/test_how_we_work_routing_table.py`, `tests/recommend/test_routing_refresh.py`, `tests/skills/test_worker_contract.py`); both sides were kept, no driver logic was touched. Merge commit `b9f12be12`.
- Integration moved the default review cap of the shared review engine from 3 to 4, and two driver tests failed because the skill is designed for 3. The review ref and the test helper now pass `--cap 3` (commit `92129ce63`); no driver code changed. This is a decision, not a fix of a bug: if the owner wants 4 rounds, change the ref, the helper and design D16 together.

### 12.3 The review loop of `/sc:pr-submit`

| Round | Head reviewed | Found | What was done |
|---|---|---|---|
| 0 | `92129ce63` | CI failed (3 causes); Augment 2 Medium; Codex 1 High and 1 Medium (security) | the CI causes and the Codex High finding fixed in `6fbb145ac`; the 2 Augment findings not established; the security finding left open |
| 1 | `6fbb145ac` | Codex 2 Medium (apply history of the other rows, `ready-check` after a repeat apply); Augment 1 Medium (the release check of the worker) | all three fixed in `95041aa29` |
| 2 | `95041aa29` | Codex 1 Medium (a pull request that names an issue by its full URL) | fixed in `c2da67d5e` |
| 3 | `c2da67d5e` | nothing new: only the three threads already judged | CI green; final decision held |

What each fix was (every one has a test, and the tests of rounds 1 and 2 fail on the code before the fix):

- **CI, three causes, none in the driver**: (1) `pytest --fixtures`, a step of the lint job, crashed because the test fixtures `live_box`, `world` and `planned` were imported into several test modules, so each was registered more than once with the same sort key; they are now registered once in `tests/skills/iteration_plan/conftest.py`. The verify-sync hook tests failed only because that step stopped the job before the sync step. (2) `test_a_move_ruling_to_an_iteration_...` took the newest live read with an unsorted `glob()[-1]`, so it depended on the file system's listing order; it now uses `live.reads_in_order`. (3) The release-testing catalogue did not list the four new shipped names (`cmd:iteration-plan`, `skill:sc-iteration-plan-protocol`, `agent:iterplan-worker`, `hook:iterplan-worker-guard.sh`); they are now in row G07 of `templates/catalogue.md` and its step file `docs/testing/release/G07-issue-pipeline.md`.
- **Codex High, `apply.py`**: after a repeat apply wrote `drift` or `already-correct` over a `verified` row, a third `apply --approved` wrote the approval again over a person's removal, or reported false drift. `journal.ever_verified` and `journal.ever_settled` (any row of the journal) now decide it, in `_approve`, `approved_here` and the settled-row check of every other action; `ready-check` uses `ever_verified` too.
- **Augment, G07 step file**: the worker was spawned by the release check with a task that forbade the first Read its contract needs; the entry is now a read-only check of the installed agent file.
- **Codex Medium, `snapshot.py`**: `pr_link` now also reads `https://github.com/<repo>/issues/<n>`, keeping the repository check and the exact-number check.

### 12.4 Not changed, and why

- **Codex security finding, `apply.py:63` (thread left open, replied to)**: the approval is bound to the plan hash and a live projection that holds no title, body or comment, so an edit made by an issue author between the approver's reading and the Approved write is not seen. The code reading is right, but the design page never promised this protection (it is not a regression); a fix needs an issue-content digest or edit times taken at plan time, stored, compared before the write, and written into the design, the refs and the tests. That is a design decision for the owner, left open on purpose. It is the one thread that holds the merge guard.
- **Augment, `iterplan-worker-guard.sh:353` and `gh.py:607` (replied "not established", resolved)**: both are latent hardening gaps. The first needs a directory in a worker's input list, which no caller produces and the shell-less worker cannot register; the second needs a hard link with a driver-chosen file name planted by someone who can already write there. Each would be a small follow-up (refuse a directory in `register_worker`, refuse a link count above 1 in `validate_write`). No follow-up issue was filed: that is a GitHub write the order did not allow.

### 12.5 Driver code changed in this pull request

The order of the strip said the driver does not change; the order of this job said to fix every verified finding. So four driver files changed in the fix commits, each for a verified finding with a test: `scripts/lib/journal.py` (new `ever_in`, `ever_verified`, `ever_settled`), `scripts/lib/apply.py`, `scripts/lib/readycheck.py` and `scripts/lib/snapshot.py` (one pattern). The hook, the worker agent, the data files and the templates did not change.

### 12.6 Checks run

- Before the pull request: `make sync-dev`, `make verify-sync`, `make lint-architecture`, `make lint`, ruff format on the changed files, the eight-name import, the skill, protocol, return-contract, worker-contract, turn-end-marker, command, hook, user guide and design tests: all pass (3149 passed, 3 skipped on the main set; 768 passed, 2 skipped on the install, agent and core set).
- After round 0: the whole suite as CI runs it (`pytest -n 16`, 42052 passed; the 3 failures are tests that need this machine's real `claude` binary, `ruff` inside the throwaway environment and a `git add` of an ignored file, none of them touched by this work). After round 1 the same run: 42054 passed and 5 environment-only failures. After round 2: `tests/skills`, `tests/hooks`, `tests/commands`, `tests/core`, `tests/docs`, `tests/recommend`: 16428 passed, 1 environment-only failure. `make lint` and `make verify-sync` pass after every round. CI on the final head: all 5 checks pass.

### 12.7 Deviations from `/sc:pr-submit` as written

- The plan gate of Wave 0 passed (no refusal); the gate lists `TASK-WF-buildI2DRequest-20261215-165542` as unreviewed, which is not this work.
- `/sc:troubleshoot-protocol` was loaded for the three CI causes of round 0 but not run through its waves: the causes were already shown by a local reproduction (the sort crash, the file listing order) and by the failing test's own message (the catalogue), and a read-only evidence validator checked each later finding by tracing the code. This is a deviation from "dispatch every verified finding to troubleshoot".
- The `/sc:impact-protocol` warnings (before a fix and at the test gate) were skipped; they are advisory.
- The first Codex review finished a few seconds after the 600 second wait ended; its findings were taken from the next snapshot, and the run log still holds a `reviewer_incomplete` line for that round.
- The CI wait of the last head ran 641 seconds, a little over the default 600, because the Python 3.10 job needs about 11 minutes.
- The PR body was passed with `--body-file` (a file in `/tmp`).

## 13. Driver fixes

Order (Clay, relayed by the coordinator): fix four defects of the driver, each with a test that fails on the old code, and three text items; then an addendum (a false line in the routing guide, and the flags the real planning worker takes). Work was done on this branch with `/sc:workflow` (quick depth) and `/sc:implement`. The source brief is `.dev/brainstorms/20261209-iteration-planning-skill/driver-fixes-source.md`.

### 13.1 Plan and package

- Plan 1 (`.dev/tasks/archive/TASK-WF-driverFixesSourc-20261217-035445/`): 7 tasks, one per item. Its review (reflect, Tier 1, confidence 0.81, 67 citations all checked) found one blocking gap: the source's closing checks were in no task. The plan was repaired on a copy (surgical route, one fix cycle) and replaced.
- Plan 2 (`.dev/tasks/done/TASK-WF-driverFixesSourc-20261217-040213/`): the repaired plan, which `/sc:implement` ran and archived after a fresh final review (`FINAL: pass`). The first repair added a "run the checks" task; the workflow rules forbid a verification-only task, so that copy was thrown away and the checks went into the plan's Constraints as one bullet.
- The one Medium finding of the plan review (Task 4 dropped an earlier unanswered drift when a later `live` found a different drift) could not be repaired through the Medium pass (the finding id was not readable by the script). It was built into Task 4 instead (see D-4).

### 13.2 The four driver defects

Which could be reproduced: all four. D-1 had been read in the code only; D-2, D-3 and D-4 had been found by readers only and never run. Every new test was run on the code before the fix and failed; the logs are in the package `artifacts/` folder (`T1-before.log` to `T4-before.log`, and the after logs).

| Item | Reproduced on old code | Fix | New test |
|---|---|---|---|
| D-1 `status` stops a worker wave | Yes: the end check raised `E-ITER-OVERWRITE-REFUSED` with the file `status/20261212T060000Z.md` listed as new | `status` added to `DRIVER_OWN_DIRS` in `scripts/lib/workers.py` | `test_a_status_call_between_the_wave_start_and_its_end_check_does_not_stop_the_wave` (`test_worker_preflight.py`). It writes a complete team file into the run before the wave starts, because `status` refuses an incomplete one |
| D-2 rebuild after one replacement stalls | Yes, at the `reset_wave` level (`E-ITER-WORKER-STALLED`), so no test through `prepare merge --rebuild` was needed | `reset_wave` also sets the `replaced` rows of the wave to `abandoned` (rows stay in `workers.tsv`) | `test_a_rebuilt_wave_forgets_the_replacements_of_its_earlier_build` |
| D-3 `ruling add` never checks candidates | Yes for two of the three refused cases: a person who lacks a capability the card needs, and a person with no write access on the repository, were accepted. The third case, a person who left, is already refused by the older "not an active person" check, so that test passes before and after (it is the paired case) | New `writer_candidates` in `scripts/lib/selection.py` (ignores `person` rulings, empty before cards exist); `ruling_context(run, cfg=None, facts=None)` fills `candidates` and `candidate_why`; `_ruling_add` passes them; the message now ends with the reason, for example `(lacks org-admin)`. Same code `E-ITER-RULING-INVALID`; `data/error-codes.json` unchanged | five tests in `test_rulings.py` (missing capability, no write access, a person who left, no cards yet, earlier person rulings ignored) |
| D-4 a second `live` is clean after drift | Yes: the second `live` exited 0 | `live.unanswered_drift` and `live.with_unanswered` carry an earlier drift into the next read until the map or the rulings change; `stale_reason` refuses with the first drift line named; the projection is still written only when its bytes change. One addition beyond the plan text: earlier lines are also carried when the new read has drift for other stories (the story key decides), so a first drift is not hidden by a second one | three tests in `test_ongoing_live.py` |

Existing tests that had to change (D-4 only, listed in `artifacts/T4-existing-tests-changed.md`): `test_a_live_read_that_matches_the_last_one_after_a_drift_is_clean` asserted the defect itself and was replaced by the new tests; `test_brief.py::test_a_left_alone_row_needs_its_section_in_the_brief` relied on a clean second `live` after a drift and now changes `plan/map.json` by one byte between the two (a rebuild answers the drift). Also the stop table of `SKILL.md` (rows `E-ITER-LIVE-DRIFT` and `E-ITER-LIVE-STALE`) and the `--require-fresh` help text were made true for the new rule.

### 13.3 The three text items

- M-17 (`docs/designs/sc-iteration-plan.md`): "; command test" dropped from the R17 row (line 833) and "with paired negatives" dropped from the coordinator line (line 844). One check of the plan could not hold: the plan said a search of the page for "paired negatives" finds nothing, but lines 143 and 858 of the page contain the words in other true statements, and the same task says to change nothing else and exactly two lines. The reviewer and three advisers agreed no edit meets all of it; the run halted and was completed on the coordinator's relayed chat confirmation ("Yes, accept Task 5 as done on the two edits already made; record the page-wide search as a wording slip in the plan"). The slip is recorded in `artifacts/T5-wording-slip.md` of the package and in the ledger. The coordinator's message did not quote Clay's own words, so the provenance is the coordinator's chat message on Clay's standing order.
- M-18: the `--resume` cell now reads "a run stopped for good by a changed installed file or team file, or closed with `status --final`, is not continued or taken over" in `src/superclaude/commands/iteration-plan.md` and `docs/user-guide/commands.md`; no file holds the old words.
- M-19: "(the config loader gives each field a default when it is absent)" added to the Will Not bullet in `SKILL.md` and in the command, word for word equal.

### 13.4 Addendum 1: the routing guide line

The file named in the order, `docs/HOW-WE-WORK.md`, does not exist in this checkout; the line is in `src/superclaude/core/HOW-WE-WORK.md` (line 305, the `/sc:iteration-plan` row), copied byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. It said "This version writes nothing to GitHub; the board write, the handoff files, the publication and the refresh are not built yet." It now says nothing is written until the approver's recorded approval line, and then wave 11 (`apply --approved`) adds each approved story to the project board and sets its Iteration, Pipeline and Status, adds the trigger label, changes the assignees the plan names and sets Approved last, reading each write back, with `ready-check` listing the stories the watcher would skip; the handoff files, the publication and the refresh stay "not built yet". The level table in `core/CLAUDE.md` is unaffected.

### 13.5 Addendum 2: the flags of the real planning worker command (for the ClickUp side)

The ClickUp skill (`sc-iteration-clickup-protocol`, branch `clayphi/iteration-clickup-build-c1`, `scripts/lib/texts.py` lines 555 to 660) builds this call: `uv run --no-project python <planning driver> worker --step S<n> --id <worker> --prompt <absolute file> --stub <absolute file> --input <absolute file> (repeated) --root <absolute folder> --caller-run <dir> --caller-base <...> --caller-config <...>`, then `worker --step S<n> --end-check --caller-run <dir>` and `worker --cleanup --caller-run <dir>`. The real planning driver (`scripts/iterplan.py`, function `_worker_args`, lines 790 to 830) takes only:

| Form | Flags |
|---|---|
| start a worker | `worker --run <run folder> --wave <2, 3, 4 or 9> --id <worker id> --prompt <file> --stub <file> [--stub ...] [--input <file> ...] [--root <checkout>] [--session <id>]` (`--session` falls back to the environment variable `ITERPLAN_SESSION`) |
| end a wave | `worker --run <run folder> --wave <n> --end-check [--session <id>]` |
| take over a run | `worker --run <run folder> --take-over [--session <id>]` (no `--wave`) |

- Not accepted by the real command: `--step`, `--caller-run`, `--caller-base`, `--caller-config` and `--cleanup`. `--run` and a numeric `--wave` (2, 3, 4 or 9) are required and the ClickUp call has neither.
- The prompt, stub and input files must be inside the planning run folder (`lib/workers.py` `_rel` refuses a path outside it with `E-ITER-RUN-NOT-FOUND`); an absolute path is accepted only when it is inside that folder. At least one `--stub` is required, each stub must already exist with the first line `Status: incomplete`, and a replacement worker needs a new prompt file name.
- The verb works only inside a planning run: it needs the run lock held by the session, `config.lock.json`, and a wave start record.
- The ClickUp skill's own check (`driver_speaks_worker_form`, `texts.py`) already refuses this driver at setup for the same reason. So the planning worker cannot serve ClickUp texts as it is; either the ClickUp side needs its own worker driver, or the planning side must add a separate worker form (not done here; outside this order).
- The planning driver's other verbs that start workers are `prepare`, `prepare merge` and `prepare qa --target <target>`, each with `--run`, `--session`, `--rebuild` and `--root`; `prepare place` is not built.

### 13.6 Checks run

`make sync-dev`, `make verify-sync` (in sync), `make lint-architecture` (0 errors, 5 warnings as before), `make lint` (all checks passed), `uv run ruff format --check` on the nine changed Python files (formatted), the whole `tests/skills/iteration_plan/` folder with the protocol and return-contract tests (1150 passed, 2 skipped), the command and docs tests, and the whole suite as CI runs it (`pytest -n 16 --ignore=tests/cli/test_verify_sync_hooks.py`): 42066 passed, 3 failed. The three failures are the known ones that this work did not cause: two need `ruff` inside a throwaway environment (`tests/cli/eval/test_claude_process_adapter.py`) and one runs `git add` of an ignored file (`tests/skills/test_issue_orca_worktree.py`). The suite was run before the routing guide edit; after it, the tests that read the guide and the recommend skill passed (532 passed), and `make verify-sync` was run again.

### 13.7 Deviations

- Every per-task review ran as a fresh read-only subagent, which was handed the saved review prompt as a file copy under `/tmp` (outside the retries folder it may not read) instead of as pasted text; the saved prompt in the package is the same text.
- The plan's `source.md` was copied with `cp` (byte-identical) instead of the Write tool.
- The ledger Ruling line uses the em dashes that the ledger grammar requires; no other file of this change has a wide dash.
- The advisers of the halted Task 5 ran on one model family (no second family is reachable on this machine, which the protocol allows and records as a fallback); the first two answers failed the citation check and a critique adviser's answer passed.
- The routing guide edit (13.4) was committed together with the rest so that the branch needs one push, not two.

## 14. Driver fixes round 2

Order (Clay, relayed by the coordinator): the independent check of the driver fixes (commit `b33dcc2a6`, report `verification-driver-fixes.md` in the `20261215-scale-verification` folder) FAILED on one Blocking item. This is fix cycle 1 of 3. Fix B-1 and the four Medium items M-1 to M-4 with a test that fails on the old code, push once, and stop. The two queued items (the routing guide line and the flags of the real planning worker) were already done in 13.4 and 13.5 and were not changed again. The source brief is `.dev/brainstorms/20261209-iteration-planning-skill/driver-fixes-round-2-source.md`.

### 14.1 Plan and package

- Plan 1 (`.dev/tasks/archive/TASK-WF-driverFixesRound-20261217-052722/`): 4 tasks. Its review (reflect, Tier 1, confidence 0.90, 23 citations checked, 1 dropped) found one blocking gap: the new `stale_reason` wording and its assertion were in no task, although the source asks for both (M-4). The plan was repaired on a copy (surgical route, one fix cycle) and replaced.
- Plan 2 (`.dev/tasks/done/TASK-WF-driverFixesRound-20261217-053826/`): the repaired plan, run by `/sc:implement` and archived after a fresh final review (`FINAL: pass`). The re-review of the repaired plan passed (review 2 of 3).
- In Task 2 the first review found one blocking item: my test (c) was meant as a control that passes before and after the change, but its first assertion needed the new behaviour. One fix pass removed that assertion; the re-review passed. One cosmetic note (the light-profile loop comment moved) is in `artifacts/retries/T2/notes.md`.

### 14.2 The five items

| Item | Reproduced on old code | Fix | New tests (fail on old code) |
|---|---|---|---|
| B-1 `ruling add --kind person` accepts a light person on a story outside the light profile | Yes: a size L story and the light person `lou` gave `ok id=R1` | `selection.writer_candidates` now also asks `assignment.is_candidate` (the helper is built as `mapcheck.map_13` builds it) and records `outside the light profile` in `candidate_why`; the existing refusal `E-ITER-RULING-INVALID` shows it | `test_a_person_ruling_for_a_light_person_on_a_story_outside_the_light_profile_is_refused` (also pairs a non-light person); the size S case is accepted (`test_rulings.py`) |
| M-1 a person ruling is refused while the cards are still stubs | Yes: refused with `lacks {{RF_PLACEHOLDER:needs}}` | `writer_candidates` leaves out the stories of every batch file that holds a fill marker or whose first line is `Status: incomplete` (`workers.FILL`, `workers.STUB_FIRST_LINE`); filled files in the same run are still judged | three tests in `test_rulings.py` (a stub file, a file still marked incomplete with no marker, and the control that a filled file beside a stub is still judged; the control passes before and after) |
| M-2 `data/error-codes.json` not updated | Yes (the `when` texts had no word about unanswered drift) | the `when` of `E-ITER-LIVE-DRIFT` and `E-ITER-LIVE-STALE` now name the drift that nothing has answered and the two ways to answer it | `test_the_data_file_names_the_drift_that_nothing_has_answered_for_both_live_codes` (`test_iteration_plan_protocol.py`) |
| M-3 any ruling clears the carried drift | Yes: a `note` ruling for another story made `live` exit 0 | I took the narrow rule, not the rewording: `live.write` records `rulings_seen` (every ruling id) in the live read json; `unanswered_drift` returns nothing when the map file changed, all lines when the rulings are unchanged, and otherwise only the lines of stories that no ruling added since the read names by its key (the part before a colon, so a card ruling `WEB-12:size` names WEB-12). A read file without `rulings_seen` keeps the old rule | `test_a_ruling_for_another_story_does_not_answer_the_drift_of_this_one` (`test_ongoing_live.py`) |
| M-4 the remedy text does not say a rebuild must change the map | Yes: the refusal said "rebuild the map or add a ruling" | I took the wording, not the comparison with the projection: the `stale_reason` message and the two SKILL.md rows now say "a rebuild of the map that changes the file" (the same bytes do not answer it, and neither does putting GitHub back to the value the plan was built on) or "a ruling for a story of the drift"; the `--require-fresh` help text names no remedy and is unchanged | `test_the_refusal_of_an_unanswered_drift_says_what_answers_it` (`test_ongoing_live.py`), `test_the_skill_table_says_a_rebuild_must_change_the_map_file_to_answer_a_drift` (`test_iteration_plan_protocol.py`) |

No existing test changed its assertions. One helper changed: `_stories` in `test_rulings.py` takes a `size` (default S, the old value); `test_rulings.py` imports `workers`. No new error code. The commands and the user guide did not state the old remedy and are unchanged.

### 14.3 The review rounds of pull request 1429 after the driver fixes

The first push of the driver fixes (`b33dcc2a6`) went through `/sc:pr-submit --monitor 3` (second run of the monitor on this pull request; the first run is section 12.3). The merge guard re-drafted the pull request (the owner had marked it ready at 03:37 UTC). Augment did not answer the first review within 600 seconds; Codex did. Every fix below has a test that fails on the old code.

| Fix cycle | Commit | Finding (reviewer, file) | What was done |
|---|---|---|---|
| fix-1 | `3644a4652` | Codex, `apply.py:606`: a prerequisite in another repository (`owner/repo#N`) made `apply --approved` stop with a usage error | `_context` compares such a prerequisite with the live blockers by repository and number; fixed |
| fix-2 | `1875bf83d` | Codex, `selection.py:369`: a rebuild ignored a milestone gained since the snapshot; Codex, `apply.py:1061`: the apply verdict counted the failed actions of an earlier plan | the milestone comes from the last live read; `verdict` counts only the actions of the plan the run applies; both fixed |
| fix-3 | `ed24fe633` | Augment, `live.py:438`: a carried drift line was matched by story only; Codex, `selection.py:412`: a rebuild ignored the live assignees and pull request state | the carry matches by story and field; the work-in-progress evidence comes from the last live read; both fixed |
| fix-4 | `d232acee3` | Codex, `selection.py:336` and Augment, `selection.py:384`: the authors of live pull requests were not seen by a rebuild; Codex, `workmap.py:664`: the map took blocked-by links from the first snapshot only | new projection column `pr_authors`, and one shared function `selection.open_blocker_pairs` for the selection and the map; all fixed |

Each fixed thread got a reply and was resolved. After the push of fix-4 the reviewers were asked once more (the last request); that review found four more things, which are listed in section 15 and were not fixed. Clay's cap of 3 fix cycles was already passed (3 in the first run and 4 in the second); the coordinator's cap notice arrived while fix-4 was done, so no review was requested after it and no fifth cycle was started.

### 14.4 Checks run

`make sync-dev`, `make verify-sync` (in sync), `make lint` (all checks passed), `uv run ruff format --check` on the five changed Python files, and the folder `tests/skills/iteration_plan/` with the protocol, return-contract and command tests (1175 passed, 2 skipped; log `closing-checks.log` in the package). The whole suite as CI runs it (`pytest -n 16 --ignore=tests/cli/test_verify_sync_hooks.py`): 42082 passed, 3 failed, 113 skipped. The three failures are the known ones that this work did not cause: two need `ruff` inside a throwaway environment (`tests/cli/eval/test_claude_process_adapter.py`) and one runs `git add` of an ignored file (`tests/skills/test_issue_orca_worktree.py`).

### 14.5 Deviations

- Every per-task review and the final review ran as a fresh read-only subagent that was told to read its saved prompt file in the package `artifacts/retries/T<n>/` folder (the prompt itself says not to read the retry folders for evidence; none of the reviews cited it).
- The `workmap.py` change has no test of its own: the shared function `selection.open_blocker_pairs` is tested directly (`test_a_rebuild_takes_the_hard_blockers_of_a_key_from_the_last_live_read`) and the map calls only that function.
- The new `pr_authors` column changes the header of `live/plan-facts.tsv`; see O-4 in section 15.
- The ledger and the package were archived by the helper; `git add .dev/tasks` was run for both new packages.

## 15. Open after the cap

State of pull request 1429 when this section was written: OPEN, a draft, held by the merge guard (`gh pr ready 1429 --repo IronbellyOrg/IronClaude` marks it ready by hand). Nothing was merged and pull request 1326 was not touched. The review bots were not asked again after the push of this round. The items below are everything still open or newly raised; none was fixed.

| Id | Source and file | What it says | What fixing it would change |
|---|---|---|---|
| O-1 | Codex security, `scripts/lib/apply.py:63` (thread open since the first review; replied "not changed: design-level") | `check_approved` binds the approval to the plan hash and a live projection that holds no title, body or comment, so an issue author can edit the text after the approver read it and before Approved is written | an issue-content digest (or edit times) taken at plan time, stored, compared in `check_approved` and written into the design, the refs and the tests; a design decision |
| O-2 | Codex security, `scripts/iterplan.py:2266` (thread `PRRT_kwDOPOT5c87FaNKC`, new) | the driver cannot tell a person's session from a worker agent that has a shell and the same account: `--take-over` can replace another session's lock and `ruling approve` trusts the `--by` text, so such an agent could record an approval line and run `apply --approved` | bind the driver to the launch job identity or to a person-issued capability: changes the run lock in `lib/state.py`, `iterplan.py` (`worker --take-over`, `ruling approve`), the hook layer and the design page; a design decision |
| O-3 | Codex, `scripts/lib/live.py:103` (thread `PRRT_kwDOPOT5c87FaUBq`, new) | a branch name such as `stranger/wk1-fix` that appears after the snapshot is not kept in the live projection, so a rebuild cannot see the outside owner it names (rule 7) | a `branches` column in `plan-facts.tsv` (as `pr_authors` was added), filled by `live.projection` and overlaid in `selection.load_inputs`; a small change of the same kind as the fixes of this round |
| O-4 | Augment, `data/tsv-schemas.json:441` (thread `PRRT_kwDOPOT5c87FaT-c`, new) | a run folder made before the `pr_authors` column was added has a `live/plan-facts.tsv` with the old header, and `tables.read` refuses it, so `selection.load_inputs` and `open_blocker_pairs` raise `TablesError` on resume | let the reader accept the old header and fill the new column with nothing, or say in the skill that runs made before this change cannot be resumed; the skill is not released, so only run folders of earlier builds of this branch are affected |
| O-5 | found by the plan review, not by a bot | the helper `ruling add` builds for the candidate test uses an empty `shared_scope`, so the light profile exclusion `shared-scope` never applies to a person ruling (the sample team lists only `dependency`) | give the helper the shared-scope set of the plan (`mapcheck.map_13` builds the same helper with an empty set too, so a shared-scope owner is not caught there either); touches `selection.writer_candidates` and one test |
| O-6 | independent check, notes N-2 and N-3 (not repaired, notes only) | one D-4 test proves less than it looks (the rebuilt map is `{}`), and the D-2 test calls `reset_wave` directly, not `prepare merge --rebuild` | two stronger tests; no behaviour change |

The two replies and resolutions of the fix-4 round that were not made: the four threads of the last review (O-1 stays as it was, O-2, O-3 and O-4 are new) have no reply from this session.

Status after round 3 (section 16): O-3, O-4 and O-5 are fixed in this round's commit. O-1 and O-2 stay open as design decisions for the owner (section 16.3). O-6 is still open (notes only).

## 16. Driver fixes: the review-round items O-3, O-4 and O-5 (commit d79adecdb)

(The second independent check named its fix cycle "driver fixes round 3"; that work is section 17.)

### 16.1 What was ordered and how it was done

The coordinator answered YES to fixing O-3, O-4 and O-5 now, with a test for each that fails on the old code, as bug fixes and not as a review cycle: one push, no new request to the review bots, no new `/sc:pr-submit` cycle.

- Brief: `.dev/brainstorms/20261209-iteration-planning-skill/driver-fixes-round-3-source.md`.
- First plan: `.dev/tasks/archive/TASK-WF-driverFixesRound-20261217-063104/` (archived). Plan actually built: `.dev/tasks/to-do/TASK-WF-driverFixesRound-20261217-063512/` (moved to `.dev/tasks/done/` by the archive helper when the final review passed; look there if it is no longer in `to-do/`).
- Plan review (`/sc:reflect --mode pre`, folder `.dev/reflect/pre-driverFixesRound3-20261217063201/`): one blocking finding, F1: the first plan accepted only the exact old header, so a file that already had `pr_authors` but not `branches` would still have been refused. It was repaired with one surgical fix cycle, and the re-review passed. Other findings, decided as follows. F2 (Medium): `branches` now counts in the drift comparison, because `DRIFT_COLUMNS` follows `FACT_COLUMNS`; this is intended, as it was for `pr_authors`. F3 (Medium): a live row from an old-shape file carries no branch names, so the overlay writes an empty value over the snapshot's branches; accepted, the same as `pr_authors`, and the next `live` run writes the full row. F5 (Medium): the old-header test of the first task could not fail before the second task, so the second task carries its own test for a file with `pr_authors` and without `branches`.
- Executed with `/sc:implement` on the managed package: each task has its own start snapshot, its own before and after test logs, and a separate fresh read-only reviewer; a fresh final reviewer then read the whole package.
- Deviation: the brief was copied byte for byte into the first package's `source.md` with `cp` and not with the Write tool.

### 16.2 The three fixes

| Item | Where | What changed | Test that fails on the old code |
|---|---|---|---|
| O-4: a run folder made before a column was added could not be resumed | `scripts/lib/tables.py` `read`; `data/tsv-schemas.json` (`plan-facts.tsv` gets an `added` list: `pr_authors`, `branches`) | the reader accepts a header that lacks any of the columns listed in `added` (the others in order) and fills the missing cells with nothing; any other header is still refused. The next `live` write gives the file the full header. | `test_tables.py`: a file without `pr_authors` is read, and any subset of the added columns may be missing; `test_select.py`: a run folder with the old header resumes and is rewritten |
| O-3: a branch that appeared after the snapshot was not seen by a rebuild | `scripts/lib/live.py` (`branches` column after `pr_authors`, filled by `projection`), `scripts/lib/selection.py` `load_inputs` (overlay), `data/tsv-schemas.json` | an unassigned issue that gains a branch such as `stranger/wk1-fix` is now `out/held-outside-team` in a rebuild; a branch that starts with a login of the team does not hold the issue | `test_select.py`: three tests (the rebuild, the projection keeps the branch names, and a file with `pr_authors` and without `branches` is read) |
| O-5: the ruling check never applied the light-profile tag `shared-scope` | `scripts/lib/assignment.py` (new `shared_scope_of(run)`, used by `load_inputs`), `scripts/lib/selection.py` `writer_candidates` | `ruling add --kind person` for a light person on a story that sits in a same-owner pair or a merge-scope row is refused with `outside the light profile`; with no pair file it is accepted. `mapcheck.map_13` and `map_14` were not changed. | `test_rulings.py`: the refused case (fails before: the ruling was accepted) and the accepted control |

Choice for O-4: the reader resumes the old folder and fills the new column with an empty value, because it loses no run and needs no new error code; the other choice (refuse with a clear code) would have stopped every run folder of an earlier build of this branch.

### 16.3 Left open on purpose: O-1 and O-2 (design decisions for the owner)

**O-1: an issue author can change the text after the approver read it.**
- What could happen: the plan is approved after the approver reads it, but the approval is tied to the plan hash and to a live read that holds no title, body or comment. Someone who can edit an issue (its author, or an attacker who got that access) can change its text between the approval and the moment `Approved` is written. The plan then carries out a card that the approver never saw, for example a changed instruction, or a prompt injected into text that a worker later reads. A mistake can do the same thing: an honest edit made at the wrong moment is not noticed.
- What the fix would cost: store a digest of the issue text (or its last edit time) when the plan is written, compare it when the approval is checked, and fail with the existing drift or stale code when it differs. That touches `scripts/lib/apply.py`, the plan writer, the design page, the reference files and tests, and it needs a rule for what a changed digest does (refuse, or ask for a new approval). Small in code, but it changes the contract of the approval.
- Recommendation: do it, and do it first of the two, because it is the cheaper one and the one that an outside person can use. Until then the approver should treat the approval as covering the cards only, not the text of the issues.

**O-2: the driver cannot tell a person's session from a worker agent that shares the account.**
- What could happen: `ruling approve --by <name>` trusts the name that is typed, and `worker --take-over` can replace another session's lock. An agent with a shell and the same account could therefore record an approval line itself and then run `apply --approved`, which writes to GitHub, without a person having approved anything. A mistake looks the same: a worker that has been told too much can approve its own plan.
- What the fix would cost: tie the driver to an identity that a worker cannot copy, for example the launch job identity or a capability that a person issues for one run. That changes the run lock in `scripts/lib/state.py`, the verbs `worker --take-over` and `ruling approve` in `scripts/iterplan.py`, the hook layer that guards the workers, and the design page. It is a real design change with a migration question for runs in flight.
- Recommendation: decide it before the skill is released and before any run uses `apply --approved` against a real project. Until then, keep `apply` for a person to start in their own session, and do not give a worker agent a shell with `apply` in reach.

Both threads (O-1 comment 4955818477, O-2 comment 4957976737) get a reply that says "design decision left open for the owner" and are not resolved.

### 16.4 Checks

- Each new test was run on the code before the change (failing) and after it (passing); logs are in the package `artifacts/` (`T1-before*.log`, `T1-after*.log`, `T2-*.log`, `T3-*.log`).
- Closing checks (`artifacts/closing-checks.log`): `make sync-dev`, `make verify-sync`, `make lint` passed; `ruff format --check` on the seven changed Python files passed; `tests/skills/iteration_plan/` plus the protocol, return-contract and command tests: 1183 passed, 2 skipped.
- Whole suite as CI runs it: see 16.5.
- Reviews: three per-task reviews (no blocking finding; the notes are in each task's notes file) and one final review of the package.

### 16.5 Whole suite and push

Whole suite as CI runs it (`pytest -q -n 16 ... --ignore=tests/cli/test_verify_sync_hooks.py`): 42089 passed, 4 failed, 113 skipped, 8 xfailed. Three failures are the known ones of this environment (two in `tests/cli/eval/test_claude_process_adapter.py`, one in `tests/skills/test_issue_orca_worktree.py`); none touches this work. The fourth, `tests/hooks/test_launch_level_guard.py::test_speed_large_commands[backslash-lines-64KB]`, is a timing test that failed while the machine was busy; the whole file passes when run alone (10 passed).

The final review of the package passed with notes only (ledger line numbers that shifted when Task 2 added lines, a thin `closing-checks.log`, and the points of 16.1 that were already decided). The package was archived by the helper to `.dev/tasks/done/TASK-WF-driverFixesRound-20261217-063512/`.

The fixes were pushed once, as commit `d79adecdb` on top of `7096e605e`, with no request to the review bots and no `/sc:pr-submit` cycle. The four open threads of the last review got their replies after the push (O-3 and O-4 resolved; O-1 and O-2 answered as open design decisions and left open).

## 17. Driver fixes round 3 (the second independent check, verification fix cycle 2 of 3)

### 17.1 What was ordered and how it was done

The second independent check of the driver fixes (`/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-driver-fixes-2.md`, sections 5 and 7) failed on two Blocking items and one Medium item. The order was to fix them with a test per defect that fails on the old code, as bug fixes and not as review cycles: one push, no bot re-review, no new `/sc:pr-submit` cycle.

- Brief: `.dev/brainstorms/20261209-iteration-planning-skill/driver-fixes-verify-2-source.md`.
- First plan: `.dev/tasks/archive/TASK-WF-driverFixesVerif-20261217-073530/` (archived). Plan built: `.dev/tasks/done/TASK-WF-driverFixesVerif-20261217-074054/`.
- Plan review (`/sc:reflect --mode pre`, quick, folder `.dev/reflect/pre-driverFixesVerif-20261217073656/`): calibrated confidence 0.64; coverage 13 of 13 requirements; 20 citations re-read, 6 dropped (wrong line numbers on true statements). One blocking finding F1: the paired control test of Task 2 passes before the change, but the plan's constraint and Task 2's acceptance bullet required every new test to fail before. Repaired on a copy (surgical route, one fix cycle, two lines); the re-review passed. Five notes were left as they are.
- Built with `/sc:implement` on the managed package: four tasks, each with its own before and after logs and a separate read-only review; one task had one fix pass (below); a fresh final review of the whole package passed with notes only.

### 17.2 The three fixes

| Item | Where | What changed | Tests that fail on the old code |
|---|---|---|---|
| B-1: an old `live/plan-facts.tsv` was read as holding no pull request authors and no branches | `scripts/lib/tables.py` (`lacked`, the added columns a file's header lacks), `scripts/lib/live.py` (`lacked_columns`, `drift(skip=...)`, `write` fills kept rows), `scripts/lib/selection.py` `load_inputs`, `scripts/iterplan.py` `_live`, `scripts/lib/closeout.py` `live_text` | for a file that lacks a column, a rebuild keeps the first snapshot's authors and branches, the first `live` after the upgrade does not compare those columns (so no false `E-ITER-LIVE-DRIFT` and no `E-ITER-LIVE-STALE`), and a row kept for a story that left the plan gets the snapshot's values instead of an empty cell; the next write gives the file the full header | `test_tables.py`: `lacked` per header shape; `test_ongoing_live.py`: the rebuild keeps authors and branches, the first live over an old file reports no drift and `--require-fresh` passes, the kept row gets the author. Paired control (passes before and after, named as such): a file with every column and an empty `pr_authors` cell still clears the snapshot's authors |
| M-1: `status` said "0 differences" while a drift was unanswered | `scripts/lib/closeout.py` `live_text` | applies `live.with_unanswered(lines, live.unanswered_drift(run))` as `live` does, so the count and the bullets include the unanswered lines | `test_ongoing_live.py`: after a drift, the report does not say "0 differences" and names the story and "not yet answered". Paired control: with no drift it still says "0 differences" |
| B-2: two false sentences in DV15 of the design page | `docs/designs/sc-iteration-plan.md` line 77 | the person-ruling item ("its candidate check never runs") is removed, and the picked-up clause now says a rebuild reads the picked-up mark of `live/plan-facts.tsv` for the stories the last live read covers and the one of `ongoing.tsv` for the rest; nothing else on the page changed | `test_iteration_plan_protocol.py`: the page no longer holds the two false sentences and holds the new wording |

The per-task review of Task 1 found one real defect: `tables.lacked` was written to read only the first line (the task text and its own docstring say so) but read the whole file. It was fixed (it now reads one line), a family probe was written, and the re-review marked the finding resolved. The notes of the other reviews (a type hint that says tuple where a list is passed, tail-only before logs, ledger line numbers that moved when a later task added lines) are form only and were not repaired.

Limit to know: an old-header file never recorded authors, so a pull request of someone outside the team that was opened after the first snapshot and before the upgrade cannot be recovered from it. The first `live` after the upgrade reads the real authors and rewrites the file, so the gap closes at that read.

### 17.3 Checks

- Each new test was run on the code before the change (failing) and after it (passing); logs are in the package `artifacts/` (`T1-*.log` to `T4-*.log`). Task 4's before run used the old page from `git archive`.
- Closing checks (`artifacts/closing-checks.log`): `make sync-dev`, `make verify-sync`, `make lint` passed; `ruff format --check` on the eight changed Python files passed; the iteration plan folder plus the protocol, return-contract and command tests: 1191 passed, 2 skipped.
- Whole suite as CI runs it (`pytest -q -n 16 ... --ignore=tests/cli/test_verify_sync_hooks.py`): 42089 passed, 12 failed. Three are the known environment failures (two in `tests/cli/eval/test_claude_process_adapter.py`, one in `tests/skills/test_issue_orca_worktree.py`). The other nine (eight in `tests/unit/test_ccsession_tag.py`, one in `tests/sweep/test_cli_contract.py`) failed while the machine was busy with the final review and the suite together; both files pass when run alone (632 passed). None touches this work.
- Deviations: the brief was copied into the first package's `source.md` with `cp` and not with the Write tool; the section above this one (16) was renamed so that "driver fixes round 3" means this work.

### 17.4 Push

One commit (`515bd67bf`) on top of `d79adecdb`, one normal push, no bot re-review, no new `/sc:pr-submit` cycle. The pull request stays a draft held by the merge guard; nothing is merged; pull request 1326 was not touched. O-1 and O-2 (section 16.3) are still open design decisions for the owner; O-6 is still open (notes only).

## 18. Driver fixes round 4 (the third independent check, verification fix cycle 3 of 3)

The third independent check (`/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-driver-fixes-3.md`, section 5) found one Blocking item and no Medium item: a false sentence. The order was to fix it, rename the test of its note N-2, run the checks, push once with no bot re-review, and stop. This is the last verification fix cycle.

### 18.1 The fix

| Item | Where | What changed | Test |
|---|---|---|---|
| B-1: DV15 said a rebuild reads the picked-up mark of `live/plan-facts.tsv` "for the stories the last live read covers", which is false for a story that left the plan after a live read: it keeps its last row in that file and a rebuild reads it | `docs/designs/sc-iteration-plan.md` line 77 | the clause now says a rebuild reads the picked-up mark of `live/plan-facts.tsv` for every story that has a row there (a story that left the plan after a live read keeps its last row), and the one of `ongoing.tsv` for the rest; nothing else on the page changed | `test_the_design_page_does_not_tell_what_the_code_no_longer_does` (`tests/skills/test_iteration_plan_protocol.py`) now pins the new words and also checks that "the stories the last live read covers" is gone; it fails on the old page text (run before the page edit) and passes after |
| N-2 (name only): a test named for "no false drift" never ran `live` | `tests/skills/iteration_plan/test_ongoing_live.py` | renamed to `test_a_rebuild_over_an_old_projection_file_keeps_the_authors_and_branches_the_snapshot_knew`; the next test (`test_the_first_live_read_over_an_old_projection_file_reports_no_false_drift`) is the one that runs `live` | none needed (a name) |

N-1 of the check (the first `live` over an old-header file does not compare `pr_authors` and `branches`, so a change in those two columns that no other column shows is not reported once) is not graded as a defect by the checker and was not changed; it is the limit already named in 17.2.

### 18.2 How, and checks

The change is one design-page line, one pinned phrase and one test name, so it was made directly (three edits, no code file) and not through a written plan. Checks: `make sync-dev`, `make verify-sync`, `make lint` passed; `ruff format --check` on the two test files passed; the iteration plan folder plus the protocol, return-contract and command tests: 1191 passed, 2 skipped; `tests/docs` and `tests/core`: 475 passed, 1 skipped. The page is read by no other test. No wide dash was added. One normal push, no bot re-review, no new `/sc:pr-submit` cycle. The pull request stays a draft held by the merge guard; nothing is merged; pull request 1326 was not touched. O-1, O-2 and O-6 are unchanged.

## 19. Worker anchor (the open Codex security thread on `scripts/lib/workers.py`)

The fourth independent check passed. The coordinator then ordered one last plain bug fix, not a review cycle (no bot re-review, no `/sc:pr-submit` cycle): the open Codex security thread `PRRT_kwDOPOT5c87FaaFb` (comment 4958063579, P2, "Reject checkout-local worker-agent trust anchors").

### 19.1 Verified against the code

It holds. `workers.preflight` accepted a project copy of the worker agent (`<checkout>/.claude/agents/iterplan-worker.md`) when it was byte-identical to the user-level agent or to the shipped source copy (`<checkout>/src/superclaude/agents/iterplan-worker.md`). Both paths are derived from the same `--root`, so a repository contributor who can commit both files can make them byte-identical, and the preflight then ran with the contributor's agent text even though it differs from the installed user-level agent. The guard hook still confines what the worker may write, but the agent text steers what it fills in (cards and review reports), and those shape the plan that a person later approves. Reproduced on the unchanged code by the new test (the preflight returned `run: True, copy: project` with a project copy equal only to the source copy).

### 19.2 The fix

- `scripts/lib/workers.py` `preflight`: the installed user-level agent (`~/.claude/agents/iterplan-worker.md`) is the only trust anchor. With no user-level file the preflight stops with the existing cause (`the worker agent is not installed as a user-level agent`, or the plugin-only cause when a plugin copy exists). A project copy runs only when it is byte-identical to the user-level file; any other project copy stops with `a project copy of the worker agent differs from the user-level file and would be used`. The shipped source copy is no longer read. No new code and no new cause.
- `docs/designs/sc-iteration-plan.md` section 8 (c) says the same, with the reason; the docstring of `preflight` says the same.
- Test: `test_a_project_copy_equal_to_the_shipped_source_passes_in_a_checkout_of_this_project` pinned the old behaviour, so it was replaced by `test_a_project_copy_that_matches_only_a_copy_inside_the_checkout_stops` in `tests/skills/iteration_plan/test_worker_preflight.py`: a project copy equal to the source copy but not to the user-level file stops; with no user-level file the two checkout copies do not stand in for it and it stops; and the paired control (a project copy equal to the installed file) passes before and after. It fails on the old code (run before the fix) and passes now.
- Not changed: the estimator of `/sc:issue` (`sc-issue-protocol`, `scripts/estimate_lookup.py` and its refs) has the same in-checkout fallback; it is another skill and outside this order. It is a candidate for the same fix.

### 19.3 How, and checks

Five edits (the preflight docstring, the removed source-path line, the preflight logic, one design-page sentence, one test), one code file with its matching test and one design sentence, so it was made directly and not through a written plan. Checks: `make sync-dev`, `make verify-sync`, `make lint` passed; `ruff format --check` on the two changed Python files passed; the iteration plan folder, the protocol, return-contract and command tests, the two iterplan hook tests, `tests/docs` and `tests/core`: 1688 passed, 3 skipped. No wide dash was added. One normal push, no bot re-review, no new `/sc:pr-submit` cycle. Replies: the Codex thread got a reply naming the commit and was resolved; the two other open security threads (an issue text edited after approval, comment 4955818477; a worker session that the driver cannot tell from a person, comment 4957976737) got a plain-English reply that they are left open for Clay and stay unresolved. The pull request stays a draft held by the merge guard; nothing is merged; pull request 1326 was not touched.

## 20. Late findings (two new Codex P2 threads, `readycheck.py` and `workmap.py`)

Two more unanswered Codex P2 threads appeared on pull request 1429 after the worker anchor fix. The order was to verify each against the code, fix each that holds with a test that fails on the old code, make plain bug fixes (no bot re-review, no `/sc:pr-submit` cycle), push once, reply and resolve both threads, and leave the two open security threads alone.

### 20.1 Retain readiness checks for approvals from earlier write plans (`scripts/lib/readycheck.py`, thread `PRRT_kwDOPOT5c87FfOPb`, comment 4960131704)

- Verified: it holds. After an apply, the write plan is built again from a fresh live read. `writeplan` leaves out the `approved` row of an issue that is already approved, and `readycheck.check` took its list of stories from the rows of `apply-plan.tsv`. A story this run approved was then listed as "start left to a person" and never read. Reproduced on the unchanged code: apply, a live read, a rebuilt map (it answers the drift that the apply caused), `plan-writes` (no `approved` row left), one condition broken (the issue unassigned): `ready-check` said `ok checked=0 left_to_a_person=2`, exit 0.
- Fix: `check` now also takes the stories this run approved from the journal (`journal.last_rows` and `ever_verified`: an action of kind `approved` that the journal holds as `verified`), whatever write plan is current, and reads their issue from `keys.tsv`. A story that the current plan still holds an `approved` row for is judged as before; a story with no approved action of this run's is still listed as left to a person. The module text already said this ("a story whose `approved` action this run's journal ever held as `verified`"); the code now does.
- Test (`tests/skills/iteration_plan/test_ready_check.py`): `test_a_story_this_run_approved_is_still_checked_after_the_write_plan_is_built_again` follows that path, asserts that the rebuilt plan has no `approved` row, that both stories are checked (a paired control: `checked=2`, exit 0), and that a story that then loses its assignee is reported as skipped (`E-ITER-WATCH-NOT-READY`). It fails on the old code (`checked=0`) and passes now.

### 20.2 Use live assignees when rebuilding map start checks (`scripts/lib/workmap.py`, thread `PRRT_kwDOPOT5c87FfOPh`, comment 4960131715)

- Verified: it holds. `workmap.load_inputs` built `assignees` from `issues.tsv` (the first snapshot) only, although `selection.load_inputs` had already overlaid the assignees of the last live read in `sel.ongoing`. A story that gained a second assignee while keeping its owner stayed in scope, but `write_intents` saw only the first snapshot's assignees, so `start.assignee_checks` was empty and the map did not ask for the extra person to be removed first.
- Fix: after building `assignees`, `load_inputs` overlays the assignees of `sel.ongoing` for every key it holds (the live read for the keys it covers, the same snapshot values for the rest).
- Test (`tests/skills/iteration_plan/test_map.py`): `test_the_real_loader_reads_the_live_assignees_so_a_second_assignee_gained_since_the_snapshot_is_a_start_check` first checks that with no live read the snapshot stands (`assignee_checks == []`, a control that passes before and after), then writes a live row `lou-sample,stranger` and checks that the loader gives both assignees and the map gets `assignee_checks == ["stranger"]`. It fails on the old code (the loader gave `['lou-sample']`) and passes now.
- Not changed, on purpose: `assignment.load_inputs` reads the assignees from `issues.tsv` the same way (its rule "a GitHub assignee proposes the owner" and a note about an assignee who is leaving). The thread names only the map loader, and the effect there is a proposal and a note, not a missing start check. It is a candidate for the same overlay; a shared helper in `selection.py` would serve both loaders.

### 20.3 How, and checks

Each fix is within the direct-change limit (one code file and its test), so they were made directly and committed one by one (`28b5bdbec` and `9add216cb`), not through a written plan. Checks: `make sync-dev`, `make verify-sync`, `make lint` passed; `ruff format --check` on the four changed Python files passed; the iteration plan folder, the protocol, return-contract and command tests: 1193 passed, 2 skipped. No wide dash was added. No bot re-review and no new `/sc:pr-submit` cycle. Both threads got a reply that names the commit and were resolved; the two open security threads (comments 4955818477 and 4957976737) were not touched. Slip to record: the two code commits were pushed first and this section followed in a third commit, so the push was made twice, not once. The pull request stays a draft held by the merge guard; nothing is merged; pull request 1326 was not touched.

## 21. Merge with integration, 17 Dec

`origin/integration` moved by 16 commits (the newest is pull request 1437, "turn Ponytail off by default") and conflicted with pull request 1429. The order was a plain job, no review cycle: merge it into `clayphi/iteration-plan-build-i2`, resolve the conflict keeping both sides, change no driver logic, run the checks, push normally, ask for no bot review and start no `/sc:pr-submit` cycle.

### 21.1 The merge and the conflict

- Merge commit `d33f97fdc` (parents `178099d70`, our head before, and `aa218cd15`, the head of `origin/integration`). Only `origin` was used; no other remote exists.
- One conflict, in `CHANGELOG.md`, under `## [Unreleased]`. Our side held two entries (`/sc:iteration-plan` increment I-2, and the new command with increment I-1); integration's side held one (`Changed: Ponytail is off by default (issue 1252)`). Resolution: all three entries are kept, as three separate sections under the one `[Unreleased]` heading (the two planning entries first, then the Ponytail entry, a blank line between each); none of integration's text was changed or dropped (the merged file differs from `origin/integration`'s file only by our 15 added lines), and the lines we added hold no wide dash.
- `docs/user-guide/commands.md` merged on its own (our 52 added lines of the planning command, one changed line of integration's); nothing was edited by hand.
- No file of the skill (`src/superclaude/skills/sc-iteration-plan-protocol/`) changed in the merge: `git diff --stat` of that folder between the two parents is empty on our side of the merge.

### 21.2 Checks

`make sync-dev` and `make verify-sync` (all components in sync), `make lint-architecture` (0 errors, 5 warnings, all existing command-size warnings), ruff 0.15.20 (`uvx --from ruff==0.15.20 ruff check .` clean; `ruff format --check` on the skill folder, `tests/skills/iteration_plan` and the protocol test: 70 files already formatted). Tests (`uv run pytest`): the iteration plan folder, `test_iteration_plan_protocol.py`, `test_iteration_plan_return_contract.py`, `test_worker_contract.py`, `test_turn_end_marker.py`, `tests/commands/test_iteration_plan_command.py`, `tests/commands/test_routing_plugin_parity.py`, `test_help_command.py` and `test_help_text_fixes.py`, the two iterplan hook tests, `tests/docs`, `tests/core`, `tests/recommend`, `test_sc_recommend_routing_contract.py` and `tests/cli/test_how_we_work_install.py`: 3525 passed, 3 skipped. The whole suite was not run. One normal push, no force, no bot review requested, no `/sc:pr-submit` cycle. The two open security threads were not touched. The pull request stays a draft held by the merge guard; nothing is merged; pull request 1326 was not touched.
