---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-resultStripClick-20261216-211835
version: "1"
priority: Medium
created_date: "2026-12-16"
---

# Strip the ClickUp iteration skill back to the SC exemplar shape

Source: ./source.md
Goal: The prose of `sc-iteration-clickup-protocol` and `/sc:iteration-clickup` has the shape of the exemplar skills (SKILL.md and a few refs say what the session does and says; the driver and `data/error-codes.json` decide the rest), and the tests and design page no longer pin or restate driver behaviour in prose, with the driver code untouched.

## Constraints

- The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), the data files, the templates and every driver and library test under `tests/skills/iteration_clickup/` are not changed, except the one test file named in Task 10. Their tests must still pass.
- Delete, do not move. No new file, no new section, no new rule, no size number used as a limit in any file or test. A sentence that is removed but is the only place a needed session behaviour is stated is replaced by one short sentence in the place the exemplars put it.
- Edit only `src/`, `tests/` and `docs/`. The `.claude/` mirrors are produced by `make sync-dev` and are not edited by hand, except that Task 12 removes the mirror copies of the nine deleted refs (B2).
- Plain English, no wide dashes (en or em) in any file written.
- The removal list R1 to R24 and the template of `./source.md` sections 1 and 2 are the scope. Sections 3 to 8 of the source (counts, check rounds, test output, deviations, not verified) are the builder's report and are written by the person running this plan, outside these tasks.

## Phase 1: SKILL.md in the exemplars' shape

## Task 1: Rewrite SKILL.md to the exemplar shape

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` (removals R1 to R6 of `./source.md`, template item 2). Keep the frontmatter (`name: sc:iteration-clickup-protocol`, the same `allowed-tools` value, a description that says what the skill does) and the eight headings in their present order: Files of this skill, Rules, Steps, The three waits, Result block, Error handling, Will Do, Will Not Do. Keep Will Do and Will Not Do bullets word for word as they are (the command's Boundaries must stay equal). Shorten the rest: the Files table keeps one row per file or group with a short "Loaded or used" cell and drops the rows of the nine refs Task 2 deletes (errors, files, read, derive, rollover, handmade, import, approve, apply); Rules keep the worker check, driver verbs only, the one short rule that builds `--run <state root>/<key>/runs/<run id>`, never Read the owner files, never touch the token, start the text worker only after `texts --prepare` printed `ok`, person-run only. Steps keep the three start forms one line each, the step table with verb and ref, and one sentence for S5 to S8 that says they are not built in this version and that an approval line or ruling other than the iteration key is answered with "Approvals are not built in this version, so nothing can be approved and nothing is written to ClickUp." and no verb runs. The three waits keep the three `DECISION NEEDED:` cases without the driver reasons, plus one short sentence each for a block whose `stop` is null with `reason=unexpected` (say the run ended unexpectedly and relay the block) and for a call from the planning skill's wave 13 (it prints the block and ends with no `DECISION NEEDED:` line, because the wait travels in the contract file) (R2:M5). The Result block section is one or two sentences pointing at `refs/return-contract.md`. Error handling: one lead sentence that tells the session to print the told sentence of the code from `data/error-codes.json` (read that file; it holds exit, kind, steps, meaning and told for each code) plus the detail the `ITERCLICK` line gave, and relay the block unchanged and last; then the table with columns Scenario, Codes, What the session does, one short sentence per row. Remove the paragraph after the table about every verb that takes `--run` and the paragraph that says refs/errors.md holds every code.

Acceptance criteria:
- Every code in `data/error-codes.json` appears in the Codes column of the Error handling table exactly once, and the table names no other `E-CLK-` code, so `check_error_codes` of `tests/skills/test_iteration_clickup_protocol.py` (the data side) holds.
- SKILL.md names no file that does not exist after Task 2, and the Files table lists every file of the skill folder except SKILL.md (checked by `check_file_table`).
- SKILL.md no longer states exit codes, which verb writes which file, per-code resume or take-over rules, or the key list of the result block; each of those lives in the driver, `data/error-codes.json` or `refs/return-contract.md`.
- The Will Do and Will Not Do sections are unchanged, so `tests/commands/test_iteration_clickup_command.py` `test_boundaries_match_the_skill_will_do_and_will_not` passes.
- No path under `src/superclaude` and no wide dash is in the file.
- Start state: none, launch path unchanged: src/superclaude/commands/iteration-clickup.md:77

## Task 2: Delete the nine refs that restate the driver

Depends on: Task 1

Delete these files of `src/superclaude/skills/sc-iteration-clickup-protocol/refs/` (R7 to R14): `errors.md`, `files.md`, `read.md`, `derive.md`, `rollover.md`, `handmade.md`, `import.md`, `approve.md`, `apply.md`. Delete the files themselves with `rm` of each named file (no directory removal). The four refs that stay are `intake.md`, `texts.md`, `preview.md` and `return-contract.md`.

Acceptance criteria:
- The folder `src/superclaude/skills/sc-iteration-clickup-protocol/refs/` holds exactly `intake.md`, `preview.md`, `return-contract.md` and `texts.md`.
- A search of the skill folder, `src/superclaude/commands/iteration-clickup.md`, `docs/` and `tests/` for `refs/errors.md`, `refs/files.md`, `refs/read.md`, `refs/derive.md`, `refs/rollover.md`, `refs/handmade.md`, `refs/import.md`, `refs/approve.md` and `refs/apply.md` finds only the places Tasks 3 to 12 correct (every file under `src/superclaude/skills/sc-iteration-plan-protocol/refs/`, `docs/designs/sc-iteration-plan.md` and `tests/skills/test_iteration_plan_protocol.py` belong to the planning skill, are left out of the search and are left alone) (R2:M2).
- No driver, template or data file is changed.

## Phase 2: Remaining refs and the command

## Task 3: Trim refs/intake.md

Depends on: Task 1

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md` (R15). Remove the section "Order of S0" with its twelve steps and every stop code in the team-file bullets. Keep the first lines that say when the person starts a run and the `intake` start flags, where the team file is found (one short bullet), the iteration-key ruling section with the extra `--ruling`, `--source`, `--by`, `--channel`, `--at` and `--relayed-by` flags and the rules a session needs to pass them (reword the two sentences that point at the removed order, line 14 "at step 5 of the order below" and line 21 "raised at step 10 ... step 10 gives no ruling", so no step number is left; keep the rule that an iteration named in `receipt_imports` takes no ruling, stated once in this file) (R2:M6), and the run-folder path rule including that `resume` printing `next=intake` means start again with `--plan-run`. Drop sentences that say what the driver does inside S0.

Acceptance criteria:
- The file names no deleted ref and no stop code except `E-CLK-ITERATION-KEY` and `E-CLK-APPROVAL-REFUSED`, which the ruling flow needs.
- A session reading only SKILL.md and this file can still run `intake` for a start and answer an iteration-key ruling with the full flag list.
- The file has no "Order of S0" heading.
- Start state: none, launch path unchanged: src/superclaude/commands/iteration-clickup.md:77

## Task 4: Trim refs/texts.md

Depends on: Task 1

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md` (R16). Keep the sequence the session performs: `texts --prepare`, start the worker with `Task` or `Agent` and exactly the `agent=` name with a spawn prompt that only names the prompt file, wait for it, `texts --check`, and the one replacement (`texts --prepare --retry`, a second worker, `texts --check` once more). Keep the sentence that a run resumed at S3 starts again at `texts --prepare`. Remove the planning driver's full command line, the six rule names, the lists of cause words and the description of what the check compares. Keep the UNVERIFIED sentence about the real planning worker verb, shortened to one sentence.

Acceptance criteria:
- The file still names the paths `<run folder>/prompts/clickup-text.md` and `prompts/clickup-text-r2.md` and the result words `result=pass` and `result=retry` the session reads.
- The file contains no `worker --step` command line and no list of cause words.
- Never Read of the run's `texts.md` or the prompt file stays stated (here or in SKILL.md Rules).

## Task 5: Trim refs/preview.md

Depends on: Task 1

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/preview.md` (R17). Keep: `preview --run <run folder>` makes no request to ClickUp or GitHub; never Read `preview.md`, `rollover.md` or `handmade.md`, relay their paths built from the run folder; what the person finds in each of the three owner files and the five parts of `preview.md` in one short list; that the approval-lines block says approvals are not built in this version. Remove the Stops section, the "What it writes" list of machine files, the paragraph on the twelve-character codes and digests, the `ITERCLICK preview ok` field list and the "After preview" section.

Acceptance criteria:
- The file names no deleted ref and no stop code.
- The three owner file names appear only as files the person reads, never as files the session reads (the check `check_no_session_read_of_owner_files` still passes).
- The file has no "Stops", "The codes" or "After preview" heading.

## Task 6: Trim refs/return-contract.md

Depends on: Task 1

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md` (R18). Remove the whole section "What this skill reads of a planning run" with all its `###` blocks (about 85 lines; `READ_CONTRACT` in `scripts/lib/inputs.py` is the single place), the `ITERCLICK finish` line shape, and the paragraph that spells out what `resume` and `status` do inside. Keep: after each verb read the `ITERCLICK` line and relay `stop`, `escalations`, `next` unchanged; one short paragraph for `finish` (what the person is told: a duplicate is closed by hand with a comment, the path of `receipt.json`); one short paragraph each for `resume` and `status` that says when the session runs them; the result block root key and its ten keys with the outcome words; the contract file path `<planning run dir>/clickup/return-contract.yaml`, its keys and the outcome to `worker_status` and `reason` table. Where the removed section was referred to, the file points at `READ_CONTRACT` in `scripts/lib/inputs.py`.

Acceptance criteria:
- The file has no "What this skill reads" heading and no `###` per-file blocks.
- The outcome table rows still match the behaviour tested by `tests/skills/test_iteration_clickup_return_contract.py` (the file passes unchanged).
- The ten keys of the block are listed in the same order as `templates/build/result.md`.

## Task 7: Trim the command file

Depends on: Task 1

Edit `src/superclaude/commands/iteration-clickup.md` (R19). In the forms table cut the "What it does" cells to one short sentence each (what the form starts or reads, no driver behaviour). Remove from Outputs the sentence about which run files start as stubs. Do not change the frontmatter, the title line, the section order, Usage, Examples, STOP rules, Boundaries (Will and Will Not word for word), Activation or Related Commands.

Acceptance criteria:
- `uv run pytest tests/commands/test_iteration_clickup_command.py -q` passes with the positive checks (frontmatter, title, section order, Activation, usage flags and table forms, removed flags, STOP rules, worker stop, boundaries equal to the skill's).
- The file is still paired with the skill for `make lint-architecture` (Activation names `sc:iteration-clickup-protocol` and both paths).
- Start state: none, launch path unchanged: src/superclaude/commands/iteration-clickup.md:77

## Phase 3: Tests at the smaller surface

## Task 8: Reduce tests/skills/test_iteration_clickup_protocol.py

Depends on: Task 6

Edit `tests/skills/test_iteration_clickup_protocol.py` (R22). Remove: `check_headings` exact-order form (replace it by a check that `## Error handling`, `## Will Do` and `## Will Not Do` are present as the closeout test does) and the `HEADINGS` list; `check_steps_refs`; `check_lead_sentence` and `LEAD_OPENING`; `check_not_built` and `NOT_BUILT_REFS`, `NOT_BUILT_WORDS`; the refs/errors.md half of `check_error_codes` (keep the matrix against data both ways, no duplicate code, and no code outside the table in prose or templates); `check_codes_named_in_tests`; their positive tests; and every copy-and-break test that mutates SKILL.md or a ref: the tests for headings, name and tools, the file table, steps, the lead sentence, the not-built refs, the matrix and the error table (from `test_a_long_skill_md_and_long_refs_are_not_a_failure` through `test_a_code_no_test_file_names_fails`, except the negatives of the kept checkers listed next, which stay: R22 removes only the tests of a removed checker), and also `test_a_file_named_only_in_the_run_file_table_is_not_a_skill_file`, which edits `refs/files.md` that Task 2 deletes (F1) (R2:M1). Keep the checkers and tests for name and tools, the files table equals the folder, template rows, class A, class P, class B and their copy-and-break tests on templates, no literals, no orca command, no wide dash or write verb, source tree path, owner files never read, script imports, token name, planning names and git ignore, with their negatives, except that the negatives of the name and tools, files table and template rows checkers (they edit SKILL.md) are removed (F2). Retarget every kept test that edits `refs/read.md` or `refs/derive.md` (Task 2 deletes both), positive or negative, to `refs/intake.md` (B1, N1). Remove imports and helpers left unused (`_steps_of`, `_prose` only if unused, `check_templates_stub_first` import only if unused) so ruff is clean.

Acceptance criteria:
- `uv run pytest tests/skills/test_iteration_clickup_protocol.py -q` passes, and `uv run ruff check tests/skills/test_iteration_clickup_protocol.py` and `uv run ruff format --check` on it pass with the repo's pinned ruff.
- The file contains no test of a removed or structure checker that copies SKILL.md or a ref and edits a sentence (the negatives of the kept scanner and template checkers stay, and every kept test that edits `refs/read.md` or `refs/derive.md`, positive or negative, is retargeted to `refs/intake.md`) (F2, N1), and no check of a `refs/` file's cells against `data/error-codes.json`.
- The test file still imports `DENY_BRANCHES`, `DENY_NAMES`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows` from `tests/skills/test_iteration_plan_protocol.py` only for what it uses, and `tests/skills/test_iteration_plan_protocol.py` is not changed.

## Task 9: Reduce tests/commands/test_iteration_clickup_command.py

Depends on: Task 7

Edit `tests/commands/test_iteration_clickup_command.py` (R23). Remove every copy-and-break test of the command text, from `test_removing_the_activation_section_fails` to the end of the file, and the constants and helpers only they use. Keep the positive tests (frontmatter, title, section order, Activation, usage and table forms, each removed flag, STOP rules, worker stop, boundaries equal to the skill's, read-only sentence and triggers, dashes, examples). Remove unused imports.

Acceptance criteria:
- `uv run pytest tests/commands/test_iteration_clickup_command.py -q` passes and ruff check and format check pass on the file.
- No test in the file edits the command text and expects a checker to fail.

## Task 10: Remove the ref-pinning tests from test_inputs_contract.py

Depends on: Task 6

Edit `tests/skills/iteration_clickup/test_inputs_contract.py` (R24). Remove `RETURN_CONTRACT_REF`, `READ_SECTION`, `WRITTEN_FILE`, `_read_section`, `_read_blocks`, `check_read_section`, `READ_SECTION_BREAKS`, `test_the_return_contract_ref_states_what_the_contract_says_per_file`, `test_the_read_section_check_fails_on`, `DRIVER_USES`, `TMP_CLAUSE_BLOCKS`, `_block_texts`, `check_driver_uses`, `check_tmp_clause`, `DRIVER_USE_BREAKS`, `TMP_CLAUSE_BREAKS` and the tests that use them (`test_the_ref_names_how_the_driver_uses_the_files_inputs_py_does_not_read` and the two break tests). Keep the tests of `inputs.READ_CONTRACT` and `unwritten_keys()`, and the scan of the planning-run paths (`plan_run_chains`, `driver_plan_run_paths`, `check_driver_plan_run_paths`, `DRIVER_PLAN_RUN_PATHS`, `SCAN_FAILING`, `SCAN_PASSING` and their tests). Change the message of `check_driver_plan_run_paths` so it no longer says to describe the use in `refs/return-contract.md`.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_clickup/test_inputs_contract.py -q` passes and ruff check and format check pass on the file.
- The file reads no file under `refs/` or `SKILL.md`.
- `grep -n "return-contract.md" tests/skills/iteration_clickup/test_inputs_contract.py` finds nothing.

## Phase 4: Design page and guide

## Task 11: Trim the restating tables of the design page

Depends on: Task 2

Edit `docs/designs/sc-iteration-clickup.md` (R20). Replace by one sentence each, naming where the truth is: the table of section 5.2 "Every file" (the driver writes the files; the one-writer rule and the sentence after the table stay); the exit-code paragraph and the table of section 11.3 "All 32 codes" (the codes, exits, kinds, steps and told sentences are in `data/error-codes.json`; keep the closing paragraph on where the exit numbers came from only if it records a design decision, otherwise shorten it); in section 14 the exit-code paragraph of "Rules every verb follows", the table "Verb and arguments" (keep one line each for the verbs the driver does not have: `ruling approve`, `ruling add`, `apply`, the write half of `probe` and `probe --cleanup`, which that table alone records), and the section 14 table of library modules and public functions (not the section 4 table "Library modules, one owner per outside system", a design decision that stays) (R2:M4). Correct section 11's statement that the codes live in three places and the mentions of `refs/errors.md`, `refs/files.md` and the other deleted refs found by `grep -n "refs/" docs/designs/sc-iteration-clickup.md`; also correct the file tree at lines 204-206 (the deleted refs listed without `refs/`) and "one ref per step group" at lines 204 and 241, and update the row of `tests/skills/test_iteration_clickup_protocol.py` at line 1263 and the paragraph "How the size checks were replaced" at line 1289, which describe checks Task 8 removes (R2:M3). Keep every decision, reason, open question and departure of the page. Do not edit `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md`.

Acceptance criteria:
- `grep -n "refs/\(errors\|files\|read\|derive\|rollover\|handmade\|import\|approve\|apply\)" docs/designs/sc-iteration-clickup.md` prints nothing.
- The page has no section 11.3 table of the 32 codes, no section 5.2 table of the files of a run, no section 14 table of the verbs with their stops or of the library modules; the section 4 library table stays, and the not-built verbs keep their one line each (R2:M4).
- Section numbers and headings of the page are unchanged, so references such as "section 11.3" and "section 14" in the rest of the page still resolve.

## Task 12: Correct the developer guide sentence

Depends on: Task 2

Edit `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (R21), the bullet for `sc-iteration-clickup-protocol` near line 712: replace "It is a router `SKILL.md` with one ref per step" by wording true of the new shape (a `SKILL.md` with a few refs for the steps the session performs itself, one driver script, closed data files and templates), and keep the rest of the bullet (design page, test files) correct against the files that exist. Check `docs/user-guide/commands.md` section `/sc:iteration-clickup` for any sentence that names a deleted ref or a removed behaviour and correct it only if found. Before `make sync-dev`, remove the nine mirror files named in Task 2 from `.claude/skills/sc-iteration-clickup-protocol/refs/` with `rm` of each named file, because `sync-dev` only copies and `verify-sync` reports a mirror file with no source as drift; this is the one allowed change under `.claude/` (B2).

Acceptance criteria:
- The bullet names only test files that exist after Tasks 8 to 10.
- `grep -rn "one ref per step" docs/developer-guide` finds nothing for this skill.
- `make lint-architecture`, `make sync-dev` and `make verify-sync` complete without a new error from this skill's files.
