# Strip the ClickUp iteration skill back to the SC exemplar shape

Status: DONE locally, not yet committed or pushed when this line was written (the commit and push are the last step; the coordinator message says whether they happened). All 12 plan tasks are complete, the managed FINAL review passed, the package is archived at `.dev/tasks/done/TASK-WF-resultStripClick-20261216-211835/`. Two reader rounds of the check step found no Blocking item.
Base commit: 013c976e4. Branch: clayphi/iteration-clickup-build-c1. Skill: `sc-iteration-clickup-protocol`, command `iteration-clickup`.
Git stash `c1f-uncommitted-work-16dec` was not applied and not dropped.
Paths below are repo-relative. "Exemplars" are `sc-closeout-protocol`, `sc-issue-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-pr-submit-protocol` under `src/superclaude/skills/`.

## 1. The template, from what the exemplars and the rules say

### The numbers that exist in the rules (quoted, none invented)

- Command: "~80-150 lines", "Thin dispatch stub: flags, usage, examples, boundaries, Activation handoff" (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:53`, again at 786 and 1212). `make lint-architecture` warns above 200 lines and fails above 500 (`Makefile:435-446`). It also checks that command and skill link each other (`Makefile:405`) and that a paired command has `## Activation` (`Makefile:450`).
- SKILL.md: "~200-500 lines" (guide line 54), "under 500 lines (behavioral intent only)" (guide lines 788 and 1213), "SKILL.md contains behavioral intent (WHAT and WHEN)" (guide line 686). Our SKILL.md is 138 lines and our command is 98, so no number forces a change. This strip sets no size limit anywhere.
- The exemplars' own tests hold `len(SKILL.md lines) < 500` (`tests/skills/test_closeout_protocol.py:3888`, `tests/skills/test_issue_protocol.py:147`). Ours has no such test and none is added.
- `CLAUDE.md` rule: an installed primitive never tells an agent to read or verify a path under `src/superclaude/` (project `CLAUDE.md`, section "Never Hardcode `src/superclaude/` Paths in Installed Primitives").
- Guide checklist: refs hold "algorithm and template details (HOW content)", SKILL.md "declares when each ref should be loaded", has "Input contract ... STOP/WARN", "Output contract", "Will Do / Will Not Do" (guide lines 786-800).

### What each file type holds in the exemplars (and does not)

| File type | Exemplars put in it (evidence) | Exemplars do not put in it (evidence) |
|---|---|---|
| Command | Frontmatter, one-paragraph purpose, Triggers, Usage, Options table (argument, required, meaning), STOP rules for usage errors, Examples, Outputs paragraph, Boundaries Will/Will Not, Activation, Related Commands (`src/superclaude/commands/closeout.md:1-100`; `issue.md` sections at 23, 27, 34, 54, 72, 89, 102, 122, 130) | Protocol steps or script behaviour: closeout's Outputs says what the block holds in one paragraph (`closeout.md:54`), not field rules; the guide says the command "contains zero protocol logic" (guide line 786) |
| SKILL.md | What the session does and when it calls which script: purpose (`sc-closeout-protocol/SKILL.md:18-23`); a Files table of path and "Loaded or used" (`:27-44`); call rules (`:46-54`); waves, each naming the one script call and what to do with its one-line answer (`:56-68`); a short Return contract paragraph (`:70-72`); an Error handling table of scenario and behaviour, one sentence per row, with the code named in the row (`:74-97`); Will Do and Will Not Do (`:99-127`). The same shape holds in `sc-issue-protocol/SKILL.md:24-63` (files), `:186-220` (error table), `:222-242` (Will, Will Not), in `sc-implement-protocol/SKILL.md:31-52` (STOP table: code, trigger, writes, ledger) and in `sc-workflow-protocol/SKILL.md:43-111` (waves with a `**Ref:**` line) | The logic of the scripts. Closeout: "Every status comes from a table in a script" (`:23`) and "Every write to GitHub or Orca is made by `scripts/settle.sh`" (`:50`). pr-submit: the deterministic decisions "are owned by the importable `superclaude.pr_submit` Python core; this SKILL.md owns sequencing ... and the `gh`/`git` I/O" (`sc-pr-submit-protocol/SKILL.md:38-41`). Workflow: "every copy and move through `remediate.py` only" (`sc-workflow-protocol/SKILL.md:103`) |
| refs | What the session must judge, write or say in one wave: closeout `refs/done-check.md:1-25` (how the model reads the evidence and writes the verdict), `refs/settle.md:42-80` (the fixed sentences a script prints and checks at run time; line 3 says the script reads the table), `refs/result.md:9-31` (the field table of the printed block). Workflow `refs/return-contract.md:1-71` (the contract keys and the status mapping), `refs/input-parse.md` (the input checks the session itself makes) | A narrated copy of a script step by step. No exemplar ref lists "what each verb writes", a per-step stop list for a script, or the rules a script applies row by row. The one exemplar ref that holds sentences is the single copy and its script reads it (`settle.md:3`) |
| data | One closed list a script reads: closeout `scripts/deny-names.txt`, read by `settle.sh` (`SKILL.md:42`) | A second copy of it in prose that a test compares cell by cell |
| scripts | All deterministic logic and every write | Not described sentence by sentence in prose |
| tests | The driver and script behaviour tests (the bulk of `tests/skills/test_closeout_protocol.py`, about 6000 lines). Structure tests: frontmatter, headings present (`## Will Do`, `## Will Not Do`, `## Error handling`) (`test_closeout_protocol.py:3871-3888`), every named path exists and every file is named (`:3896-3913`), every stop code is in the error table and the reverse (`:3915-3937`), no dash and no machine path (`:4097`), no forbidden command in a script (`:4241`), template shape (`:3706`, `:4003`). Issue: frontmatter, files and named paths (`test_issue_protocol.py:140-163`), command Will/Will Not equals skill's (`:838`) | A test that copies SKILL.md or a ref, edits one sentence and expects a checker to fail. The only copy-and-break tests in the exemplars break a template (`test_issue_protocol.py:866`, `:926-943`, `:993`). No exemplar test pins a ref table cell by cell to a script or data file; the closed-token checks of closeout (`:4587`, `:5853`) compare a script's tokens, not sentences |

### The one-page template

1. Command: the exemplar sections only, as today. Purpose, Triggers, Usage, Options or forms, usage STOP rules, Examples, Outputs (one paragraph), Boundaries, Activation, Related Commands.
2. SKILL.md: purpose; Files table (path, loaded or used); Rules the session follows; Steps (when each driver verb runs, one short row each); what to say to the person; one Result block paragraph; Error handling table (scenario, code, what the session does, one sentence each); Will Do; Will Not Do.
3. refs: only what the session itself does or says in a step (run the worker, relay a path, answer a ruling), or a contract shape another skill reads (the return contract). Nothing that tells how a driver verb works inside.
4. data: `data/error-codes.json` stays the one place for exit code, kind, steps, meaning and told sentence, because the driver reads it.
5. Tests: the driver and library behaviour tests stay. Structure tests are those the exemplars have: frontmatter and tools, headings present, files table equals the folder, every code of the data file is in the error table and the reverse, no wide dash, no forbidden write command, no literal ids, templates shape. No copy-and-break test of prose. No test that pins a sentence of prose to code.

## 2. The removal list (written before any removal)

Each line: what (file and section), and why it is more than the template. "Driver" means `scripts/iterclick.py` and `scripts/lib/`. The driver is not changed.

SKILL.md (`src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md`)
- R1. Files table rows for the nine deleted refs, the note on class A stubs, and the count "the 32 codes": restates the folder and data. The table stays in the exemplars' shape (path, loaded or used).
- R2. Rules: the long derivation of `<key>` and the per-verb reading rules are cut to the one short rule the session needs to build `--run <folder>`.
- R3. Steps: the start-form paragraph is cut to one line per form; the table keeps verb and ref but loses restated driver behaviour in "What it does"; four rows S5 to S8 become one row with the fixed sentence the session says (replaces refs `approve.md` and `apply.md`).
- R4. The three waits: the reasons that restate driver behaviour (what a resume without `--refresh` reads, receipt-import details) are cut; the three `DECISION NEEDED:` cases stay.
- R5. Result block section: the ten keys list and outcome words are cut to one sentence pointing at `refs/return-contract.md` (the keys are also in `templates/build/result.md`).
- R6. Error handling: the third paragraph and the closing paragraph ("Every verb that takes `--run` can also stop ...") are removed; every table cell loses per-code detail (take-over rules, which verb writes which file before it stops, S9 variants, cause lists, resume rules) and keeps scenario, codes and one sentence of what the session does. Exit codes, kinds and told sentences live in `data/error-codes.json` only.

refs (`src/superclaude/skills/sc-iteration-clickup-protocol/refs/`)
- R7. `errors.md` deleted (38 lines): a cell-by-cell copy of `data/error-codes.json` (exit, kind, steps, told) that a test compares to the data. The session reads the told sentence from the data file.
- R8. `files.md` deleted: the "which file does each verb write" table; the driver decides it.
- R9. `read.md` deleted: describes `read` row by row (search scope, listing, closed rule, GitHub reads, generations, stops). The session only runs `read`.
- R10. `derive.md` deleted: describes `derive` row by row (wanted items, reconcile, unmapped match, stops, what it writes). The waits that need a person stay in SKILL.md.
- R11. `rollover.md` deleted: the 12 outcome rules and the action table are `lib/rollover.py` written out in prose.
- R12. `handmade.md` deleted: the rules for which tasks count as hand-made are `derive` code written out.
- R13. `import.md` deleted: how the driver imports receipts and its stop list; the session never calls `import` in a normal start (the file says so itself).
- R14. `approve.md` and `apply.md` deleted: scaffolds for steps that are not built; their one instruction (the fixed sentence) moves into the Steps text of SKILL.md, nothing else is added.
- R15. `intake.md`: the "Order of S0" list of 12 steps with every stop condition, and the stop codes in the team-file bullets, are cut. The ruling flags and the run-folder rule stay (the session must pass them).
- R16. `texts.md`: the driver command line, the six rule names and the cause lists are cut. Prepare, start the worker, check, one replacement stay.
- R17. `preview.md`: "Stops", "What it writes" (machine files), "The codes" digest paragraph and "After preview" are cut. What the person finds in each owner file stays.
- R18. `return-contract.md`: the section "What this skill reads of a planning run" (about 85 lines, restates `READ_CONTRACT` of `lib/inputs.py` key by key) is cut, and the line shapes of the `finish`, `resume` and `status` verbs. The contract keys, the outcome-to-status table and the person-side use stay.

Command (`src/superclaude/commands/iteration-clickup.md`)
- R19. The Outputs paragraph's sentence about which files start as stubs, and the behaviour text in the "What it does" cells of the forms table, are cut to the exemplars' one-line meanings. Triggers, Usage, Examples, STOP rules, Boundaries, Activation and Related stay.

Design page (`docs/designs/sc-iteration-clickup.md`)
- R20. Section 5.2 "Every file" table, section 11.3 "All 32 codes" table and its exit-code paragraph, section 14 "Verb and arguments" table, the "Library modules" signature table and the exit-code paragraph of "Rules every verb follows": restate the driver and the data file. Each is replaced by one sentence naming where the truth is (the driver, `data/error-codes.json`). Mentions of the deleted refs are corrected. All design reasons, decisions and open questions stay. The dated brainstorm copy `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` is history (it already differs from the page) and is not edited.

Other docs
- R21. `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` line 712: the words "one ref per step" are corrected to the new shape.

Tests
- R22. `tests/skills/test_iteration_clickup_protocol.py`: remove the exact-order heading check (keep that the three exemplar headings are present), the steps-table-equals-files-table check, the lead-sentence check, the not-built-wording check, the errors.md cell comparison, the "every code is named in a test file" scan, and every copy-and-break test of SKILL.md or a ref (counted in section 4). Keep: name and tools, files table equals folder, every code of the data file is in the error table and the reverse, template shape checks (class A, P, B) and their copy-and-break tests (the exemplars have those for templates), no literals, no orca command, no dash, no write verb, no source path, no read of an owner file, imports, token name, planning names, not ignored.
- R23. `tests/commands/test_iteration_clickup_command.py`: remove the copy-and-break tests of the command text (counted in section 4). Keep the positive checks, including that the command Will/Will Not equal the skill's (the exemplar `test_issue_protocol.py:838` has it).
- R24. `tests/skills/iteration_clickup/test_inputs_contract.py`: remove the tests and helpers that pin the deleted ref section to `READ_CONTRACT` (`check_read_section`, `READ_SECTION_BREAKS`, `check_driver_uses`, `check_tmp_clause` and their tests). Keep the tests of `READ_CONTRACT` itself and the scan of the planning-run paths the driver uses; its message stops naming the ref.

Kept on purpose (the exemplars have the same): purpose, Files table, Rules, Steps, the three waits, Result block paragraph, Error handling table in scenario/codes/behaviour shape, Will Do / Will Not Do, the data file, the templates, the driver and library behaviour tests, the return-contract behaviour tests.

## 3. Before and after counts (lines, table rows per file)
Before is base commit 013c976e4, after is the working tree at the end. "Table rows" counts lines that start with `|` (header and separator lines included).

| File | Lines before -> after | Table rows before -> after |
|---|---|---|
| `SKILL.md` | 138 -> 119 | 51 -> 39 |
| `refs/intake.md` | 44 -> 24 | 0 -> 0 |
| `refs/texts.md` | 34 -> 27 | 0 -> 0 |
| `refs/preview.md` | 37 -> 19 | 0 -> 0 |
| `refs/return-contract.md` | 133 -> 45 | 9 -> 9 |
| `refs/errors.md` | 38 -> deleted | 34 -> - |
| `refs/files.md` | 27 -> deleted | 19 -> - |
| `refs/read.md` | 42 -> deleted | 0 -> - |
| `refs/derive.md` | 47 -> deleted | 0 -> - |
| `refs/rollover.md` | 43 -> deleted | 7 -> - |
| `refs/handmade.md` | 35 -> deleted | 0 -> - |
| `refs/import.md` | 40 -> deleted | 0 -> - |
| `refs/approve.md` | 12 -> deleted | 0 -> - |
| `refs/apply.md` | 10 -> deleted | 0 -> - |
| refs folder total | 13 files, 542 lines -> 4 files, 115 lines | 69 -> 9 |
| command `iteration-clickup.md` | 98 -> 98 | 9 -> 9 |
| design page `docs/designs/sc-iteration-clickup.md` | 1458 -> 1359 | 569 -> 463 |
| developer guide | 2229 -> 2229 (one sentence reworded) | 228 -> 228 |
| `tests/skills/test_iteration_clickup_protocol.py` | 1331 -> 930 | - |
| `tests/commands/test_iteration_clickup_command.py` | 603 -> 310 | - |
| `tests/skills/iteration_clickup/test_inputs_contract.py` | 1123 -> 929 | - |

The command keeps 98 lines: its forms-table cells and one Outputs sentence were shortened, but no line was removed. No size number was used as a limit anywhere.

## 4. Tests removed and why
Test functions (`def test_`) before -> after: protocol test 90 -> 55, command test 42 -> 12, `test_inputs_contract.py` 58 -> 53. Collected test items now: protocol 87, command 18, inputs contract 92. The five files of the base run (protocol, return contract, command, worker contract, turn-end marker) went from 1517 passed to 1400 passed, so 117 test items are gone.
- `test_iteration_clickup_protocol.py` (R22): the exact-order heading check (now three headings must be present), the steps-table-equals-files-table check, the lead-sentence check, the not-built-wording check, the `errors.md` cell-by-cell comparison, the "every code is named in some test file" scan, and every copy-and-break test of `SKILL.md` or a ref. Why: the exemplars have none of these; they pin a second copy of a table or sentence to code or data, and the second copy is gone. Kept: name and tools, files table equals folder, codes of the data file equal the table both ways (with the drop, add and code-outside-the-table negatives), class A, P and B template checks and their negatives, and the scanners (literals, `orca`, dashes, write verbs, source paths, owner files, imports, token name, planning names, git ignore). Every kept test that edited a deleted ref now edits `refs/intake.md`.
- `test_iteration_clickup_command.py` (R23): every negative test (copy the command, break one thing, expect the check to fail) and the helper only they used. Kept: the twelve positive checks, including Boundaries equal the skill's Will Do and Will Not Do.
- `test_inputs_contract.py` (R24): `RETURN_CONTRACT_REF`, `READ_SECTION`, `WRITTEN_FILE`, `_read_section`, `_read_blocks`, `check_read_section`, `READ_SECTION_BREAKS`, `DRIVER_USES`, `TMP_CLAUSE_BLOCKS`, `_block_texts`, `check_driver_uses`, `check_tmp_clause`, `DRIVER_USE_BREAKS`, `TMP_CLAUSE_BREAKS` and the five tests that used them. Kept: the `READ_CONTRACT` and `unwritten_keys()` tests and the planning-run path scan; its message no longer names a ref.

## 5. Check rounds and findings
### 5.1 Plan review (the workflow protocol's check before `/sc:implement`)
It ran three reviews, stopped at the cap with one open blocker, and was then re-run by the protocol's own route (see 5.2):
- Review 1 (plan `...195133`): 2 blocking, 6 Medium, 6 Notes. Report: `.dev/tasks/archive/TASK-WF-resultStripClick-20261216-195133/artifacts/reflect-pre/REPORT.md`. Both blockers were repairs the plan needed (Task 8 kept tests that edit refs Task 2 deletes; Task 12 `make verify-sync` could not pass because `make sync-dev` never deletes the nine stale `.claude/` mirror refs).
- Review 2 (plan `...200114`): PASS. Report: `.dev/tasks/archive/TASK-WF-resultStripClick-20261216-200114/artifacts/review-2-REPORT.md`.
- One Medium pass (6 Medium findings applied, plan `...200450`) and its final review: FAIL, 2 blocking, both in Task 8 and both created by my Medium-pass wording. Report: `.dev/tasks/archive/TASK-WF-resultStripClick-20261216-200450/artifacts/final-review-REPORT.md`.
- Review 3 (plan `...201033`): F1 and F2 resolved, 1 new blocking finding N1 in the same Task 8 sentence. Report: `.dev/tasks/to-do/TASK-WF-resultStripClick-20261216-201033/artifacts/review-3-REPORT.md`.
- N1: the Task 8 sentence "Retarget every kept negative that edits `refs/read.md` or `refs/derive.md`" misses three kept positive tests that append to `refs/read.md` (`test_a_variable_repo_argument_passes_the_no_literal_check`, `test_the_word_orca_in_prose_is_not_a_command`, `test_a_refusal_and_a_ref_to_read_pass_the_owner_file_check`; `tests/skills/test_iteration_clickup_protocol.py:1136-1138`, `1155-1157`, `1226-1229`). Correction named by the reviewer: say "every kept test that edits" instead of "every kept negative that edits".
- Open Medium and Note findings of the last review (not repaired; the one Medium pass is used): N2, N3, N4 (form and wording of Task 8), plus F3 (Task 8 may run before Task 1 rewrites the Files table text the kept negatives pin), F4 (design page line 287 and the rule at the section 14 library table heading), F5 (comment at test line 209 names `refs/files.md`), F6 (Task 11 should depend on Task 8).

### 5.2 The re-run of the plan review by `/sc:workflow --revise`
The coordinator ordered the protocol's own route. `/sc:workflow --revise` on the FAIL package with review 3's report did not refuse (route `surgical`, a new loop at 0 fix cycles). It repaired N1 on a copy ("every kept test that edits ... positive or negative"), the re-review passed, and the final package is `.dev/tasks/done/TASK-WF-resultStripClick-20261216-211835/` (it ran from `to-do/` and the archive gate moved it). The repair reports are in its `artifacts/` (`review-revise-2-REPORT.md`). The Medium pass was already used, so the other Medium findings (N2 to N4, F3 to F6) could not be repaired through the protocol; I handled them as the executor: the test comment of F5 was fixed in Task 8, Task 8 ran after Task 1 so F3 did not bite, the design page pin of F4 and the section 14 rule were fixed in Task 11 (the line "Section 14 gives the public functions" now reads "The public functions are the ones in `scripts/lib/`; section 14 gives the rules each module follows"), and Task 11 ran after Task 8 in the ledger.

### 5.3 `/sc:implement` per-task reviews
Each task was reviewed by a fresh read-only `reflect-reviewer` agent with the closed 7-slot template (prompts saved under `artifacts/retries/T<id>/prompt-<k>-<j>.md`). Result: T1 (review 1 blocking: per-code clauses in four table rows; one fix pass; re-review clean), T2 to T6, T9, T10, T11, T12 passed on the first review, T7 (review 1 blocking: forms-table cells not one sentence; one fix pass; re-review clean), T8 (review 1: two blocking, one refs retarget went to `refs/texts.md` instead of `refs/intake.md`, and the negative test of the "code outside the table" scan was dropped; one fix pass; re-review clean). Minors and notes are in each `retries/T<id>/notes.md`. A saved probe file (`probe-1-1.md`) was written for T1, T7 and T8 before their fix passes. The managed FINAL review (fresh agent, current files and logs) returned `pass` with no blocking defect.

### 5.4 The check step of the brief (fresh readers after the strip)
Round 1: six readers, one per remaining prose file (`SKILL.md`, `refs/intake.md`, `refs/texts.md`, `refs/preview.md`, `refs/return-contract.md`, the command), told to report every sentence the code or data disagrees with, every sentence that only restates code or data, and every dangling reference; plus one comparer of the whole folder against the five exemplars. The comparer found no Blocking item. What held and was fixed in the same round:
- `refs/texts.md`: said every first failure gives `result=retry`; the driver stops at once for `foreign-change`, `install-changed` and other causes. Reworded, and reworded again after round 2 (`E-CLK-TEXT-CHECK` can only come from the replacement job).
- `SKILL.md`: `templates/record.md` was called a stub the verbs fill (the driver writes the record inline); the row now says so. The Error handling row "Approvals and writes, which this version does not build" held three codes that this version does raise; the row now reads "Approvals and writes (not built in this version), and a task that no mapping holds". The row for findings lost the sentence that two of its codes come only from steps not built; restored in one clause. "Never Read `preview.md` ..." also matched the names of two refs the session must Read; it now says "the run's". The `state_root` line no longer cites `refs/intake.md`, which never named the key. The `result.md` template cell now says the result block prints at every stop. The told-sentence line now names `detail=` and `iteration=`. The resume line now says `next=intake` means start again with `--plan-run`.
Round 2: readers of `SKILL.md` and `refs/texts.md` (the two repaired files) for disagreements and dangling references only, plus the folder comparer for Blocking items. Round 2 found the `E-CLK-TEXT-CHECK` wording above, the `record.md` wording, the told-sentence detail list and the `next=intake` gap, all fixed; no Blocking item. I stopped after round 2 (brief: stop when no Blocking item).
Not changed, with the reason (each is a decision of the plan or of the command's fixed text):
- The command's and `SKILL.md`'s Will Do bullets (writes under `--resume`, journal before a write, closing by comment, the `probe-delete` exception) describe steps that are not built. The plan says Will and Will Not stay word for word, and a test compares the command's Boundaries with them.
- The command and `SKILL.md` say the planning skill's wave 13 calls this command; the planning skill's own return-contract ref says this version does not call it yet. That is design intent.
- Many sentences that only restate code or data were reported (the parts of `preview.md`, the keys and outcome table of `return-contract.md`, the Will lists, repeated "never Read the owner files"). The plan R17 and R18 kept them deliberately as what the person finds and what another skill reads; the comparer rated them Not blocking. A larger cut would need the driver to print `run_dir=`, the told sentence and a corrected adopt sentence, and the brief says the driver is not changed.
- `docs/designs/sc-iteration-clickup.md` lines 238 and 435 still say a row states where a code's kind differs "at S2 or at S9" and "each step with its own ref" (FINAL note N1: both phrases were already stale before this run).

## 6. Test and lint output (failures named, base-commit status)
Base commit, before any change: the five files (protocol test, return-contract test, command test, `test_worker_contract.py`, `test_turn_end_marker.py`) 1517 passed in 26.44 s; `uv run pytest tests/skills/iteration_clickup -q`: 2012 passed, 2 skipped.
End state, final run after the last edit: `uv run pytest tests/skills/iteration_clickup tests/skills/test_iteration_clickup_protocol.py tests/skills/test_iteration_clickup_return_contract.py tests/commands/test_iteration_clickup_command.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py -q`: 3772 passed, 2 skipped (the same 2 skips as the base). The five base files alone: 1400 passed. The planning skill's names that the protocol test imports (`DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`) are unchanged and importable (`tests/skills/test_iteration_plan_protocol.py` has no diff).
`make sync-dev` ran and `make verify-sync` printed "All components in sync." `make lint-architecture` exits 0 (Check 1, 2, 6, 8 and 9 pass for `iteration-clickup`; the warnings are other commands over 200 lines). `uv run ruff check src tests`: all checks passed. `uv run ruff format --check` on the three edited test files and the test folder: 89 files already formatted.
No test failed at the end state, so no failure has to be compared with the base. Midway, after Tasks 1 to 7 and before Task 8, the protocol test file and `tests/skills/iteration_clickup/test_inputs_contract.py` failed as the plan predicted (they still pinned the deleted refs); both pass now.

## 7. Deviations
- The plan review ended at the cap with one open blocker (N1) and I marked the package FAIL and stopped (the protocol says so). The coordinator then ordered `/sc:workflow --revise` with review 3's report; it did not refuse, repaired N1, re-reviewed and passed, and `/sc:implement` ran on the new package. I did not edit any plan by hand. Packages: `...195133`, `...200114`, `...200450` and `...201033` (the FAIL one) are in `.dev/tasks/archive/`; the executed one is in `.dev/tasks/done/`.
- The Medium findings N2 to N4 and F3 to F6 could not go through the protocol (the one Medium pass was used); I handled them as the executor (5.2).
- The per-task reviewers were `reflect-reviewer` agents (read only, no shell). The `{diff}` slot of the closed template holds a pointer to a saved diff file under `/tmp/clk-impl/`, not the diff text; every review therefore had to read that file, and no reviewer could run pytest or ruff. Test and lint outcomes in the ledger `extras=` come from my own runs.
- Task 8's first review caught that one of my retargets went to `refs/texts.md`; I put it back to `refs/intake.md` in the one fix pass. The planning-name test still uses `refs/texts.md` rows: those were already `texts.md` rows in the base.
- After the per-task reviews, the reader rounds (5.4) edited `SKILL.md` and `refs/texts.md`, and after Task 11's passing review I corrected three stale pointers its reviewer listed as notes (design page sections 6 and 11). These edits are not in a per-task review; the managed FINAL review read the end state.
- The check readers were the same agent type as the reviewers (`reflect-reviewer`), because it is the read-only type with Read and Grep that this session has; they changed no file.
- Task 12 removed the nine stale mirror refs under `.claude/skills/sc-iteration-clickup-protocol/refs/` with `rm` (the one allowed change under `.claude/`, plan B2); `make sync-dev` then copied the rest. No `.claude/` path is staged.
- The `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1f.md` file in the working tree belongs to the earlier cancelled round and is left untouched.
- The reflect review was a Tier 1 pass by one independent read-only `reflect-reviewer` agent per review, with the orchestrator re-checking every anchor with `grep -F`. It did not run the Tier 2 reviewer ensemble, the blind calibrator, the evidence-validator agent or `superclaude review panel`; the reports say so.
- The review reports were saved by me from the reviewer's replies: the first is whole, reports 2, 3 and the final one omit the verbatim BEFORE/AFTER quotes (they are in `/tmp/clk-diff-1.txt` to `/tmp/clk-diff-4.txt`, not kept in the repo).
- The reviser agents reported byte counts as estimates (they have no shell).

## 8. Not verified
- Behaviour: the strip removes prose, tests and design-page tables, and the driver, data files and templates are unchanged, so the driver's behaviour is as at the base; no live ClickUp or GitHub run was made (none may be). The planning skill's `worker` verb call from `texts --prepare` is still UNVERIFIED against a real planning driver (the ref says so).
- Whether the shorter text steers a real session as well as the longer one did: nothing was run with a model session. The readers checked every kept sentence against code and data by reading, not by running.
- The per-task reviewers and the readers had no shell, so none of them ran a test or `make`; the test, lint and `make` outputs in section 6 are mine.
- Remaining design-page text that restates code (section 4 refs table is now short, but the page still describes the driver in prose in sections 6 to 10 and 15); R20 cut only the tables the brief named.
- `.claude/` sync: `make verify-sync` passed after the nine mirror refs were removed; I did not check any other checkout's `.claude/` copy.

## 9. Follow-up (after the independent check passed with no Blocking item)

Status: DONE locally, committed and pushed in the commit that carries this section (the coordinator message gives the hash). The coordinator named these Medium and Note items of `verification-strip-clickup.md` section 7. The removal list below was written before any change; the results are in 9.2.

### 9.1 The removals and changes, listed before they are made

Removals (text that goes away):
- F-R1. `tests/skills/test_iteration_clickup_protocol.py`, M-2: the 3 negative tests of the codes check (`test_a_code_dropped_from_the_data_fails`, `test_a_code_added_to_the_data_only_fails`, `test_a_code_outside_the_table_in_a_ref_fails`), and every negative test of a scanner: the literals, `orca` command, wide dash, `gh` write verb, source-tree path, evidence string, owner-file read, import, token-name, planning-names and git-ignore tests. Their paired passing tests on a copy (`test_a_variable_repo_argument_passes_the_no_literal_check`, `test_the_word_orca_in_prose_is_not_a_command`, `test_a_refusal_and_a_ref_to_read_pass_the_owner_file_check`, `test_an_import_of_the_standard_library_and_of_lib_passes`, `test_the_token_variable_named_in_the_client_passes`, `test_the_repository_ignore_file_hides_nothing_in_the_copy`) and the `repo_copy` fixture go with them, because they only exist to sit beside a negative. The `check_*` functions, their positive tests on the real skill, and every class A, P and B template negative stay.
- F-R2. `docs/designs/sc-iteration-clickup.md`, M-6: in the paragraph "The protocol file" (section 4) the three statements that describe `SKILL.md` as it was before the strip: "every class A file is a stub before any content" in the Rules list, "the step table S0 to S9" and "a row says where a code's kind differs on a `--plan-run` start, at S2 or at S9". In the R13 row of section 17 the witness text "protocol test (every step row has its check)".

Changes (text that is corrected or restored):
- F-C1. `SKILL.md`, M-1 (a): the second bullet of "The three waits": for a clash that comes from an iteration named in `receipt_imports`, do not offer the ruling line, do not relay the block's `next`, and tell the person to correct that entry in the team file and start again.
- F-C2. `SKILL.md`, M-1 (b): the approvals row of the Error handling table: `E-CLK-UNMAPPED-MATCH` arrives as a finding in the block's `escalations`, so the session also prints its `told` sentence, which says to add the receipt to the receipt imports and start a new run.
- F-C3. `docs/user-guide/commands.md` line 46, M-5: "Writes only its run folder and one return contract file" gets "the iteration records under `state_root`" added.
- F-C4. Command `iteration-clickup.md` forms table and Usage block, N-4: `--take-over` is written with the four flags the driver requires with it (`--source`, `--by`, `--channel`, `--at`; `--relayed-by` with `--channel relay`). `tests/commands/test_iteration_clickup_command.py` holds the exact form text and the set of flags, so its two constants change with it. The user guide Syntax block (`docs/user-guide/commands.md`) gets the same form so the two agree.

Not touched, with the reason:
- N-9, "on `master` after the `v6.1.0` tag": that wording comes from the earlier C-1 build commit `a094a4ff2`, the strip never touched it, and it becomes true when this branch merges. It is not mine to change here.
- M-3, M-4, M-7 and the old items of M-6 (the 18 statements that were false at the base): the coordinator did not list them.

### 9.2 What was done

Route: `/sc:workflow` at quick depth, then `/sc:implement`, no gate overridden. The plan was reviewed once (Tier 1, one read-only `reflect-reviewer`): no Blocking finding, 2 Medium, 4 Note. Because no blocker was open, the protocol's route was `medium`: one Medium pass on a copy (a `workflow-reviser` agent, 2 ids, both applied), the original plan archived, and one final review (PASS, 1 Note). The Notes were not repaired, as the protocol says. Packages: `.dev/tasks/archive/TASK-WF-stripClickFollow-20261216-225026/` (first plan, superseded) and `.dev/tasks/done/TASK-WF-stripClickFollow-20261216-225504/` (executed and archived by the helper after a FINAL review that passed). All five tasks passed their first review with no finding.

Items done:
- M-1: `SKILL.md` line 73 again says, for a receipt-import clash, do not offer the ruling line and do not relay the block's `next`, the `DECISION NEEDED:` line offers no ruling line and carries no `next`, and the person corrects that entry and starts again. Line 97 says `E-CLK-UNMAPPED-MATCH` arrives as a finding in `escalations` and its `told` sentence is also printed. (The Medium pass added the clause about the `DECISION NEEDED:` line, which the plan review found missing: the three-waits intro said every wait carries `next` unchanged.)
- M-2: 3 codes negative tests and the scanner negative tests removed from `tests/skills/test_iteration_clickup_protocol.py`, with their paired passing tests on a copy and the `repo_copy` fixture; the unused constant `TD` and the docstring sentence about negative tests went with them. 24 test functions are gone (55 before the strip, 31 after), 53 collected test items gone (protocol test file 87 -> 34). Kept: every `check_*` function, the 17 positive tests on the real skill, and the class A, P and B template negatives. The file went from 930 to 663 lines.
- M-5: `docs/user-guide/commands.md` line 46 now says the skill writes "its run folder, the iteration records under `state_root` and one return contract file".
- M-6: the three statements in the design page paragraph "The protocol file" and the R13 witness were corrected (the Rules list no longer claims a class A rule; the Steps table is described as the rows S0 to S4 and S9; one row says `E-CLK-AMBIGUOUS` is a finding, not a wait, on a `--plan-run` start; R13 names only `test_state_root.py`). Headings are unchanged.
- N-4: `--take-over` is written with `--source`, `--by`, `--channel`, `--relayed-by` and `--at` in the command's Usage block and forms table and in the user guide Syntax block. `USAGE_FLAGS` and `TABLE_FORMS` of `tests/commands/test_iteration_clickup_command.py` changed with it, and the assert messages and the test name that said "eight flags" now say "the listed flags".
- N-9: not touched (see 9.1).

Line counts, before (the pushed strip commit `02be5847a`) -> after: `SKILL.md` 119 -> 119, command 98 -> 98, design page 1359 -> 1359, user guide 1530 -> 1530, protocol test 930 -> 663, command test 310 -> 315. Table rows are unchanged in every file.

### 9.3 Test and lint output

Final run after the last edit: `uv run pytest tests/skills/iteration_clickup tests/skills/test_iteration_clickup_protocol.py tests/skills/test_iteration_clickup_return_contract.py tests/commands/test_iteration_clickup_command.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py -q`: 3719 passed, 2 skipped (it was 3772 passed, 2 skipped before this follow-up; the 53 fewer are the removed negative tests). No failure, so nothing to compare with the base. `make sync-dev` ran, `make verify-sync` printed "All components in sync.", `make lint-architecture` exited 0, `uv run ruff check src tests` passed, `ruff format --check` on the edited test locations passed. No `.claude/` path is staged.

### 9.4 Deviations and not verified

- The per-task reviewers, the plan reviewers and the FINAL reviewer were `reflect-reviewer` agents with no shell, so the test and lint outputs above are mine. The `{diff}` slot of the closed review template holds a pointer to a saved diff file under `/tmp/clk-impl/`, as in the first run.
- The plan review was a Tier 1 pass only (no Tier 2 ensemble, no calibrator, no evidence-validator agent). The report and its findings block were written by me from the reviewer's reply, and the findings block was added so `remediate.py medium-ids` could read the two Medium ids.
- The package contract of the executed plan lists `source_origin` as `/tmp/clk-impl/stripClickFollowUp.md`; that file is a copy of `source.md` and may be gone.
- The FINAL reviewer noted (not repaired): the design page paragraph at line 238 still says a block with a null `stop` is reported as an unexpected end under Error handling, while `SKILL.md` has that sentence in "The three waits"; and the plan's "stage only the `src/` side" wording. Both were present before this run or are Notes.
- Not changed, found while implementing: `SKILL.md` line 56 and `docs/designs/sc-iteration-clickup.md` line 156 still show `[--take-over]` without its four flags (SKILL.md line 56 says in prose what a take-over needs). No test checks either, and the coordinator did not list them.

## 10. Merge with planning

Status: DONE locally and pushed with the commit that carries this section. No pull request was opened, and PR 1322 and PR 1429 were not touched.

What I did, in the order asked:
- Merged `origin/clayphi/iteration-plan-build-i2` (the stripped planning skill, PR 1429) into `clayphi/iteration-clickup-build-c1`: merge commit `e374f6db0`. Every planning file is now byte for byte the i2 version (`git diff` against i2 is empty for `src/superclaude/skills/sc-iteration-plan-protocol`, the planning command, `tests/skills/iteration_plan`, `tests/skills/test_iteration_plan_protocol.py`, `test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`). Every ClickUp file was kept as it was.
- Merged `origin/integration`: merge commit `7983476bf`, no conflict.
- Conflicts of the first merge (6 files) and how I resolved them: `CHANGELOG.md` kept both sides (the ClickUp entry and the i2 entries); `docs/user-guide/commands.md` took the i2 text and added `/sc:iteration-clickup` to the command-count note and to the table (the ClickUp row stays, the old iteration-plan row is replaced by i2's); `docs/developer-guide/...Agents.md` and `src/superclaude/core/WORKER-CONTRACT.md` took the i2 never-as-worker list and added `/sc:iteration-clickup`; `tests/skills/test_worker_contract.py` and `tests/recommend/test_routing_refresh.py` took the i2 lists and added `/sc:iteration-clickup` (the post-refresh additions now also hold `iteration-clickup`). One thing to know: the i2 developer guide line for the never-as-worker list does not name `/sc:iteration-plan` although i2's WORKER-CONTRACT does; I left that planning row as i2 has it.
- The names my ClickUp protocol test imports from `tests/skills/test_iteration_plan_protocol.py` (`DENY_BRANCHES`, `DENY_NAMES`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`) all exist in the i2 version, and so does `LITERAL_PATTERNS` (my file defines its own copy).

One real incompatibility found and fixed on the ClickUp side only: the i2 planning skill now builds wave 11 (the board write). My test helper `tests/skills/iteration_clickup/planrun_replay.py` stopped at the plan approval, so on the i2 skill the real planning run had waves 8, 11 and 12 not ended and 5 ClickUp tests failed with `E-CLK-PLAN-NOT-READY: waves 0 to 12 ended`. I extended the replay to go on like the planning skill's own replay test does (read again, `apply --approved A1` against the fake GitHub, `ready-check`, `status --final`), and changed `test_which_waves_and_keys_a_real_i1_run_holds` in `test_inputs_contract.py`: wave 11 is now in the run's waves, only waves 8 and 12 still carry the "not built in this version" line, and the record's first line may be `Status: complete`. No planning file and no driver file was changed. The comment in `lib/inputs.py` (`READ_CONTRACT`, "waves 8, 11 and 12 in I-1") now describes I-1 only and was left alone because the driver is not changed. Whether the ClickUp skill should also accept a real run that is approved but has not yet applied wave 11 is a design question for the maintainers; the intake test says waves 0 to 12 must have ended, as the design says.

Checks after the merges:
- `make sync-dev`, then `make verify-sync` printed "All components in sync." Before that, `verify-sync` reported 8 stale mirror files under `.claude/` (6 refs of the old planning skill, 2 templates of the post-release skill that integration removed); I removed exactly those 8 gitignored copies by literal `rm`, the same kind of change as in section 5. No `.claude/` path is staged.
- `make lint-architecture` exited 0.
- `uv run ruff check src tests`: all checks passed. `ruff format --check` on all 1520 tracked Python files: already formatted. (`ruff format --check src tests` also lists 6 markdown files under `src/superclaude/` as unformatted; they are not files of this branch and come from integration.)
- Tests: `uv run pytest tests/skills/iteration_clickup tests/skills/iteration_plan tests/skills/test_iteration_clickup_protocol.py tests/skills/test_iteration_clickup_return_contract.py tests/commands/test_iteration_clickup_command.py tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py tests/commands/test_iteration_plan_command.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py`: 5055 passed, 4 skipped. A wider run that also covered `tests/hooks` before the fix gave 10853 passed, 12 skipped, 5 failed (the 5 failures above); I did not re-run `tests/hooks` after the fix because nothing in it touches the changed files.
- This section was not reviewed by a fresh reviewer and went through no `/sc:workflow` plan: the job was a merge and a fix to test code on the ClickUp side only, as the coordinator described it.

## 11. PR

Pull request 1430 (draft until the final checkpoint), https://github.com/IronbellyOrg/IronClaude/pull/1430, base `integration`, head `clayphi/iteration-clickup-build-c1`, opened with the `/sc:pr-submit --monitor 3` protocol (merge guard `draft`). State when the medium follow-up of section 12 was pushed: draft, CI green and both reviewers clean on head `11c98d462`; the follow-up is one more commit on the same branch, so the live state of the pull request after it (checks, reviews, draft or ready) is read from GitHub and not written here, because writing it here would be one more push that changes it again.

Review rounds so far (reviewers: Augment and Codex):

| Round | Head | Findings | What was done |
|---|---|---|---|
| 1 | `a8b029d82` | 4 (token in `--source`, a `HOW-WE-WORK.md` row about GitHub writes, `texts --prepare` flags, custom-field links) | all 4 verified by a fresh reader; fixed in `43479fb0d` together with the red release-testing check (below); threads replied to and resolved |
| 2 | `43479fb0d` | 2 (the worker-form check read a comment as proof, issues named only by a previous mapping item got no GitHub read) | both verified in the code; fixed in `11c98d462`; threads replied to and resolved |
| 3 | `11c98d462` | 0 from Augment, 0 from Codex | both answered clean on that head |

CI was red at the first head (`a8b029d82`) on two release-testing coverage tests (`tests/skills/test_release_testing_coverage.py`): the catalogue `templates/catalogue.md` and the step file `docs/testing/release/G07-issue-pipeline.md` did not list `cmd:iteration-clickup` and `skill:sc-iteration-clickup-protocol`. Both now do, with an entry each in the step file. "Test Summary" failed only because "Test on Python 3.10" did.

What each fix changed:
- Finding 1: `iterclick.py` refuses `--source` or `--ruling` words that hold the ClickUp token (`E-CLK-APPROVAL-REFUSED`) before any lock or file write.
- Finding 2: the `/sc:iteration-plan` row of `src/superclaude/core/HOW-WE-WORK.md` (and its plugin mirror) now says GitHub is written only after the approver's recorded line (`apply --approved`, wave 11). The row is shared with the planning pull request, which is being corrected there too.
- Finding 3: the planning skill's `worker` verb takes `--run` and `--wave` and runs inside a planning run folder (waves 2, 3, 4 and 9 only), so the request form of `texts --prepare` cannot reach it and the planning side must change. Done here: setup stops with `E-CLK-NEEDS-PLAN-SKILL` (`missing=worker-form`) when the planning driver does not declare the request flags, and a test pins that the real planning driver does not yet do so. The coordinator was told this was the case where the planning side truly must change.
- Finding 4: the read verb keeps links held by custom field values (links only, never the text).
- Round 2: `driver_speaks_worker_form` counts a flag only when the driver's code declares it as a quoted string; `_story_refs` also takes the issues of previous mapping items.

## 12. Medium follow-up

Source: section 7 of `verification-strip-clickup.md` of the independent check (the Medium items M-3, M-4, M-5, M-6, M-7), ordered by Clay: fix, do not ask. M-5 and M-6 were fixed in section 9 (commit `8a157cf3e`); I looked for leftovers of both and list them below.

### 12.1 Deletions from the design page, listed before any is made

`docs/designs/sc-iteration-clickup.md` names three test files that are not on disk (`test_no_delete_no_time.py`, `test_reconcile_resume.py`, `test_inv001_fresh_state_root.py`; a `find` over the repository prints nothing for each). Every other file, ref, template, data file, library module, test file and table the page names exists. A fresh reader's report with the checks is `/tmp/clk-impl/design-deletions.md`. Each statement below is deleted, nothing else on the page:

| # | Page line | What is deleted |
|---|---|---|
| 1 | 70 | the clause "`test_inv001_fresh_state_root.py` pins it" in row D7 of the decisions table |
| 2 | 261 | the name `test_no_delete_no_time.py` in the "Checked by" cell of the `close-comment.md` row |
| 3 | 266 | the name `test_no_delete_no_time.py` in the "Checked by" cell of the `probe-results.md` row |
| 4 | 508 | the third part of the pre-create search (the clause naming `test_inv001_fresh_state_root.py`); "three parts" becomes "two parts" |
| 5 | 512 | the parenthesis "(each row is a case of `test_reconcile_resume.py`)" |
| 6 | 534 | the parenthesis "(a case of `test_reconcile_resume.py`)" |
| 7 | 1002 | the whole sentence that starts "`test_no_delete_no_time.py` proves this statically" (it also mentions a `DELETE` row of `data/api-surface.json` and a `Client.delete_task`, which are not on disk either) |
| 8 | 1172 | the whole table row of `test_no_delete_no_time.py` in section 16 |
| 9 | 1174 | the whole table row of `test_reconcile_resume.py` in section 16 |
| 10 | 1175 | the whole table row of `test_inv001_fresh_state_root.py` in section 16 |
| 11 | 1253 | in the "C-0 write half" row: the item `test_no_delete_no_time.py` in "Builds (files)" and the clause "`test_no_delete_no_time.py` passes, ..." in "Accepted when" |
| 12 | 1256 | in the "C-2" row: the clause "`test_inv001_fresh_state_root.py` passes;" |
| 13 | 1339 | in risk row 2: the mitigation clause "`test_no_delete_no_time.py` with its static scan ..." |

Looked at and left alone, with the reason: line 119 (`test_worker_preflight_parity.py`) records that the test was removed; line 111 (`lib/worker.py`) is a withdrawn departure and the module exists as `workers.py`; line 639 (an epic file name anonymised on purpose); line 103 (`files.md`, quoted to say a requirement was wrong). Line 198 ("Nothing below exists yet ... the planning skill and its `iterplan-worker` agent are also unbuilt") is now false but names no absent file, test or table, so it is outside this order; I report it and do not change it.

### 12.2 Other changes (M-3, M-4, M-7 and the leftovers)

- **M-3.** The Will Do bullets 2 to 5 and the `probe-delete` clause of Will Not Do describe writes this version does not make. They are rewritten to say what the skill does in this version, with the same text in `SKILL.md` and in the command's Boundaries, and the parity test follows.
- **M-4.** Every statement that the planning skill's wave 13 calls this command (command lines 21, 50 and 97, `SKILL.md` lines 55 and 76, the user guide Related line) now says the planning skill does not call it in this version.
- **M-5 and M-6 leftovers.** A search of the user guide row and of design line 238 found none left; the design page still describes the earlier design intent, which is its job.
- **M-7.** Prose that restates what a template or the driver decides is dropped from `refs/return-contract.md`, `refs/texts.md`, `refs/preview.md`, `SKILL.md` and the user guide paragraph; what the session does or says stays.

### 12.3 What was done and how it was checked

How it was built: the order went through `/sc:workflow` (plan package `TASK-WF-mediumFollowupSo-20261217-050116`, replacing two earlier packages in `.dev/tasks/archive/`; two blocking findings of the first review and four Medium findings were repaired through `remediate.py`, then a final review passed) and `/sc:implement` (five tasks, each reviewed by a fresh read-only reviewer; task 5 needed a second review because its check log first lacked the test and lint output behind the counts, and no other task did). No gate was overridden. The plan review was run by a read-only `reflect-reviewer` agent and not by a full `/sc:reflect` run directory (the plan contract says `reflect_status: partial` for that reason).

What changed, by part:
- **Part A (M-3).** `SKILL.md` and the command now say the same four Will Do bullets (answer a request for an approval or a write with the fixed not-built sentence; keep the iteration key, receipts and run events in the journal under `state_root`; report an unmapped matching task as a finding; offer to close an old item and close nothing). Will Not Do says "Delete anything in ClickUp or touch logged time." and "Write to ClickUp; this version has no approval or write step." No test named the old text.
- **Part B (M-4).** The command's Triggers, the sentence under the usage examples and the Related row, `SKILL.md` lines 55 and 76, and the user guide Related line no longer say the planning skill calls this command. `docs/designs/sc-iteration-clickup.md` was not edited for this part.
- **Part C (M-7).** `refs/return-contract.md` lost the explanation of the counts and codes and the whole outcome table (two sentences point at `scripts/lib/state.py` and its test instead); `refs/texts.md` lost the sentences that say what `--prepare` writes and what `--check` judges; `refs/preview.md` lost the section "The parts of preview.md"; the `SKILL.md` Rules bullet about the run folder keeps one clause: when no `key=` was printed (after `--resume`), find the folder by globbing `<state root>/*/runs/<run id>`; the `E-CLK-AMBIGUOUS` row says "a finding in the preview"; the user guide paragraph "What it does" is shorter and now names `E-CLK-NEEDS-PLAN-SKILL` (`missing=worker-form`) in place of the old `E-CLK-WORKER-STALLED` sentence. One note stays open in `artifacts/retries/T3/notes.md` of the package: the `finish` and `status` sentences of `refs/return-contract.md` and the first sentence of `refs/preview.md` still describe driver behaviour; each is orientation and none changes a required behaviour.
- **Part D (M-5 and M-6 leftovers).** Checked and found true, no change: the user guide table row for `/sc:iteration-clickup` (run folder, iteration records under `state_root`, one return contract file, nothing to ClickUp or GitHub) and the design page paragraph "The protocol file" (its headings equal those of `SKILL.md`).
- **Part E.** The 13 deletions of section 12.1 were made, nothing else on the design page. `docs/designs/sc-iteration-clickup.md` went from 1359 to 1356 lines; the diff shows 13 changed places (10 lines shortened, 3 whole rows removed); a count of the three test names on the page prints 0; the section 16 table (a header, its separator and 23 data rows) still has three cells in every row. Line 198 is untouched, as reported above.

Checks after the work (all on the branch with the changes):
- `make sync-dev`, then `make verify-sync` printed "All components in sync."; `make lint-architecture` exited 0; `uv run ruff check src tests` printed "All checks passed!".
- `uv run pytest tests/skills/iteration_clickup tests/skills/iteration_plan tests/skills/test_iteration_clickup_protocol.py tests/skills/test_iteration_clickup_return_contract.py tests/commands/test_iteration_clickup_command.py tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py tests/commands/test_iteration_plan_command.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/skills/test_release_testing_coverage.py tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py`: 5094 passed, 4 skipped.
- No path under `.claude/` is staged.

Not done, and why: the driver messages `scripts/iterclick.py` line 3594 ("the finding is in part 4 of the preview") and a code comment at line 2747 still say "part 4"; the driver is not changed by this order. The design page line 198 ("Nothing below exists yet ...") is false now and is reported, not changed.

## 13. Codex security finding (fix 5, after the cap)

Codex posted a security finding at 06:06 UTC on head `f1fae4705` (P2, "Reject project-local planning drivers", on `scripts/lib/texts.py`): when the installed planning driver is missing, `find_driver` fell back to `<project>/.claude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`, so a repository contributor could add that file and the worker request would run it with the user's privileges. Fixed by dropping the fallback: `find_driver` looks only under `<home>/.claude/skills/...`, `worker_step` lost its `project_root` argument, and a missing home driver gives `E-CLK-NEEDS-PLAN-SKILL` (`missing=planning-driver`). Tests: `test_a_planning_driver_in_the_project_folder_is_never_used` (test_intake.py) and `test_the_driver_is_found_only_under_the_home_and_never_under_the_project_folder` (test_texts.py); the first one fails on the old source (checked by reverting the source patch), 2007 ClickUp tests passed, ruff and `make verify-sync` clean. The agent-file lookup in `_needs_plan_skill` (project then home) is unchanged: an agent file is read, never run.

This is fix cycle 5 of the pull request, over Clay's limit of 3. It was ordered by the coordinator because a security finding blocks; no re-review was requested after it and no new cycle was started.

### 13.1 Two more Codex findings on `8348bd5be` (bug fixes, no new review cycle)

Both threads were posted at 06:27 UTC and both held against the code; both are fixed in one push, with no re-review requested.
- Run lock (`iterclick.py` `_prepare`): any verb with `--run` adopted a held `run.lock` whatever its owner, so a second session's verb could write into the run and a stopping verb could remove the lock. The lock now records the session word (`CLAUDE_CODE_SESSION_ID`) of the verb that took it, a take-over records the taker's, and a later verb adopts a held lock only when its own session word is the recorded one; otherwise it stops with `E-CLK-RUN-LOCKED` and leaves the lock alone. Successive verbs of one session work as before. Limit: with no session word on either side (a host that sets none) the lock cannot tell sessions apart and is adopted as before.
- Transferred issue (`lib/rollover.py`, `lib/gh_read.py`): the reader dropped `number` and `html_url`, so a transfer of `org/source#12` to `org/destination#99` read as `org/destination#12`. The reader now keeps both, the snapshot carries them, and rule 4 builds the destination from the returned number (the old number only when the answer has none).

## 14. Open after the cap

- The fix of section 13 has had no review by Codex or Augment (none was requested, by order). Codex's security review marker for head `f1fae4705` was never observed in the run before that finding, and none exists for the fix head.
- The planning skill's `worker` verb still lacks the request form (`--step`, `--caller-run`, `--caller-base`, `--caller-config`, `--cleanup`), so `texts` stops with `E-CLK-NEEDS-PLAN-SKILL` (`missing=worker-form`) against the real planning driver until the planning pull request (1429) changes it.
- Driver messages `iterclick.py` ("part 4 of the preview", message and a comment) and design page line 198 are stale (section 12.3).
- Nothing else is known to be open: no unresolved review thread other than the Codex thread of section 13, which is replied to and resolved with the fix push, and CI was green on `f1fae4705`.

## 15. Merge with integration 17 Dec

Order: merge `origin/clayphi/iteration-plan-build-i2` (now `587ec1e76`, itself merged with integration), then `origin/integration` (`2b0e3a292`), keep both sides of `CHANGELOG.md`, change no ClickUp driver logic, request no bot review and start no `/sc:pr-submit` cycle.

- **Merge 1 (`0dbab7b53`, planning branch).** Three conflicts: `CHANGELOG.md` (kept both entries: the ClickUp command entry and, below it, "Changed: Ponytail is off by default (issue 1252)"), and the routing guide `src/superclaude/core/HOW-WE-WORK.md` with its plugin mirror (kept our `/sc:iteration-clickup` row and took the planning branch's `/sc:iteration-plan` row; the mirror is a byte copy of the source file). After the merge no file of the planning skill (its command, skill, agent, hook, tests) differs from `origin/clayphi/iteration-plan-build-i2`.
- **Merge 2 (`a73f9f066`, integration).** No conflict (33 files, none of them ClickUp driver files).
- **Checks on `a73f9f066`.** `make sync-dev`, then `make verify-sync`: "All components in sync."; `make lint-architecture`: exit 0; ruff 0.15.20 (the version pinned in `pyproject.toml`, run with `uvx ruff@0.15.20`): `check src tests` "All checks passed!" and `format --check` clean (the 0.17.7 that `uv run ruff` resolves here would reformat 6 files; that version is not the pinned one and I changed nothing for it); `uv run pytest` over `tests/skills/iteration_clickup`, `tests/skills/iteration_plan`, both skills' protocol, return-contract and command tests, `test_worker_contract.py`, `test_turn_end_marker.py`, `test_release_testing_coverage.py`, `test_how_we_work_routing_table.py` and `test_routing_refresh.py`: 5142 passed, 4 skipped.
- **Still open, unchanged:** the planning skill's `worker` verb has no request form yet, so `texts` stops with `E-CLK-NEEDS-PLAN-SKILL` (`missing=worker-form`) against the real planning driver.
