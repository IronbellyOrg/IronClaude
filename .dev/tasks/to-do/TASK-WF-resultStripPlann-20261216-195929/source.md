# Result: strip the planning skill (sc-iteration-plan-protocol) back to the exemplar pattern

Directed by Clay, 16 Dec 2026. Brief: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/skills-strip-to-exemplar.md
Worktree: iteration-plan-build-i2. Branch: clayphi/iteration-plan-build-i2. Base commit: 0d18af13c.

Status: STUB. Sections below are filled in as the work proceeds. Nothing is pushed yet.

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
{{PLACEHOLDER: counts}}

## 4. Tests removed and why
{{PLACEHOLDER: tests removed}}

## 5. Check rounds and findings
{{PLACEHOLDER: rounds}}

## 6. Test and lint output
{{PLACEHOLDER: output}}

## 7. Deviations
{{PLACEHOLDER: deviations}}

## 8. Not verified
{{PLACEHOLDER: not verified}}

## Revision 1

- Replaces package: TASK-WF-resultStripPlann-20261216-195102 (archived under .dev/tasks/archive/TASK-WF-resultStripPlann-20261216-195102/)
- Review report: .dev/reflect/pre-resultStripPlann-20261216195900/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
