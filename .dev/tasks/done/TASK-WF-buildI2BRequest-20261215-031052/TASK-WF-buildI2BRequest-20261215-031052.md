---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildI2BRequest-20261215-031052
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Withdraw the invented size caps of the iteration planning skill and align it with the SC skills

Source: ./source.md
Goal: The iteration planning skill (`src/superclaude/skills/sc-iteration-plan-protocol/`, its command `src/superclaude/commands/iteration-plan.md`) carries no size limit anywhere, has the shape of the exemplar skills (purpose, inputs, file table and error table in `SKILL.md`; selection and map rules written as tables in their refs; Options and Examples in the command and the user guide), and its two static test files and the design agree with that shape. Behaviour, the 37 error codes, the data files, the templates and every Python file stay as built.

## Constraints

- Paths: the skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` ("the skill folder"); its tests are `tests/skills/test_iteration_plan_protocol.py` ("the protocol test") and `tests/commands/test_iteration_plan_command.py` ("the command test"). The audit that decided the change list is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-iteration-plan-scale-alignment/result.md` (section 4) and `revised-design.md` beside it. The audit read commit `3a6f88418`; every line number in it is a lead: re-read the live file before relying on it.
- No size limit of any kind: no constant, assert, negative test, comment or sentence may state a limit on the length of `SKILL.md`, a ref or the command. A number may appear in a file only as a measured fact (for example "the 37 codes"), never as a limit, and no replacement number is introduced.
- Behaviour stays as built: do not change any Python file, any file under `data/` or `templates/`, the agent `iterplan-worker`, its guard, the waves, the waits, the review loop or the approval and write safety. Tables written from the code state what the code does. When the code and the design disagree, change neither: record the difference in the design under DV15 (the departures paragraph added by Task 1).
- Text rules that scan every file of the skill folder and every ref: no path that starts `src/superclaude/`, `/home`, `/Users` or `/tmp`; no wide dash (en or em); no Orca command; no git or gh write verb in a ref unless it is keyed the way `tests/skills/test_worker_contract.py` requires; no name of a person, repository, organization or branch of the deny list in `tests/skills/test_iteration_plan_protocol.py`; no literal five-digit number; no fixed `/sc:` command or skill name other than `/sc:iteration-plan`. Prose that makes the session stop or wait must have a `DECISION NEEDED:` line close after it (`tests/skills/test_turn_end_marker.py`). When a scan fails, change the text, never the scan.
- `SKILL.md` and refs must not cite a design id or a requirement id: no `REQ 7.8`, no `DV` number, no `D` plus two digits, no "design section". Say in plain words what the skill does.
- Plain English, no em dashes, no checkbox lines and no numbered step lines in files written here except where an existing ref already uses a numbered list. Files the plan creates start as a header stub and are filled section by section.
- Python is run with `uv run` only. Lint with `uv run ruff check src/ tests/` and `uv run ruff format --check src/ tests/` (the repository's pinned ruff).
- Edit `src/` and `tests/` and `docs/` only. The project `.claude/` folder is gitignored sync-dev output: never edit it by hand to change content, never stage any path in it. `make sync-dev` copies, then `make verify-sync` must pass.
- The finished I-2 plan package under `.dev/tasks/done/` is not edited.
- Names that the ClickUp skill's tests import from the protocol test must stay importable with the same meaning: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section(text, start, end)` and `_table_rows`. In practice every module-level name of the protocol test stays except the three size constants.
- Never run a live GitHub or ClickUp write; never write to GitHub; do not open a pull request.

## Phase 1: Design text

## Task 1: Patch the design specification in place

Edit `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` in place with the Edit tool (never re-copy the file from another place). The exact replacement texts are in `revised-design.md` of the audit, sections 1.1 (the new D13 row), 1.2 (the new DV14 and DV15 paragraphs) and 1.3 (the rows to replace). Replace the D13 row so it keeps the driver clause word for word ("No shell scripts ... (D13)" is cited elsewhere). Add DV14 (no size limit) and DV15 (reference tables are written from the code) after DV13 and, in the departures table, after its last row. Replace the size text in the command row and the skill row of section 3, the layout and the two paragraphs of section 4, section 12 (error table place), rows R7, R9, R12, R20 and the two model rows of section 13, the two test descriptions of section 14, question 12 of section 17, the risk row of section 18, and the counts "18 refs" to the measured count after Task 12 deletes two refs. Re-read each line before replacing it, because the audit line numbers are from an earlier commit. In `.dev/brainstorms/20261209-iteration-planning-skill/result.md` remove the "router of 127 lines at most ... 60 lines at most each" clause. After editing, search the file for `127`, `at most 60`, `60-line`, `cap` and `(D13)` and re-check each hit.

Acceptance criteria:
- `design-spec.md` contains the new D13 row, `DV14` and `DV15` with the texts of the revised design, and no sentence that limits the length of the command, `SKILL.md` or a ref; a search for `127 lines`, `at most 127`, `60 lines`, `at most 100`, `87-line`, `budget` and `200-line` finds no cap text (history snapshots in other files are not changed).
- Every `(D13)` citation in the file still points at a row that states what the citation says (the driver clause survives word for word).
- `result.md` of the design folder no longer states the 127 or 60 limits.

## Task 2: Patch the shipped design copy to match

Depends on: Task 1

Edit `docs/designs/sc-iteration-plan.md` in place (never re-copy: a copy would put scrubbed values back) with the same edits as Task 1; its line numbers are about two lines earlier than those of `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`. Then compare the two files section by section and fix any difference other than the two-line offset and the scrubbed values the shipped copy already differs in.

Acceptance criteria:
- `docs/designs/sc-iteration-plan.md` holds the same D13 row, DV14, DV15 and replaced rows as `design-spec.md`, and a search of it for the cap texts listed in Task 1 finds nothing.
- A section-by-section comparison of the two files (a diff saved as `./artifacts/t2-design-diff.txt`) shows no difference outside the known offset and scrubbed values.
- `docs/designs/sc-iteration-plan.md` no longer names `refs/files.md` or `refs/errors.md` as places of the file table and error table; the text names the `SKILL.md` sections instead (F1).
- `git diff --stat` shows the shipped copy and the design file only (no `.claude/` path).

## Phase 2: Take the size limits out of the two static test files

## Task 3: Remove every size constant, assert and negative from the protocol test

In `tests/skills/test_iteration_plan_protocol.py` delete `MAX_SKILL_LINES`, `MAX_REF_LINES` and `MAX_UNBUILT_REF_LINES` (module constants), the two assertions in `check_layout` that count lines of `SKILL.md` and of each ref (keep the ref-set check, the folder checks, the heading check and the scaffold check), the three negative tests `test_a_ref_over_the_cap_fails`, `test_an_unbuilt_ref_over_its_cap_fails` and `test_a_router_over_127_lines_fails`, and rename `test_layout_and_size_caps` to `test_layout`. Change nothing else in the file in this task.

Acceptance criteria:
- A search of `tests/skills/test_iteration_plan_protocol.py` for `MAX_`, `127`, `60`, `25 lines` and `cap` finds no size limit.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py -q` passes, with its output saved as `./artifacts/t3-test.log`.
- `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` are still defined at module level with unchanged bodies (a Python one-line import check in the log).

## Task 4: Remove the line limit from the command test

In `tests/commands/test_iteration_plan_command.py` delete `MAX_LINES` and its assertion `assert len(text.splitlines()) <= MAX_LINES` in `check_text_rules`, remove the long-file case from the parametrised negative `test_an_unattended_section_a_source_path_a_literal_or_a_long_file_fails` (keep its other cases; rename the test to `test_an_unattended_section_a_source_path_or_a_literal_fails`), and rename `test_size_worker_rule_and_no_literal` to `test_worker_rule_and_no_literal`. Keep `DENY_BRANCHES` and `DENY_NAMES` imports and use.

Acceptance criteria:
- A search of the file for `MAX_LINES`, `100 lines`, `long file` and `splitlines() <=` finds nothing.
- `uv run pytest tests/commands/test_iteration_plan_command.py -q` passes (log `./artifacts/t4-test.log`), and the remaining parametrised cases of the renamed negative still raise.

## Phase 3: Write the rule tables from the code

## Task 5: Write the 16 selection rules as a table in `refs/select.md`

Depends on: Task 3

Rewrite `src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md` so it holds a numbered table `# | Condition | Result` of the 16 selection rules, written by reading `scripts/lib/selection.py` (rules 1 to 14 are the `# n` markers of the one decision function; rules 15 and 16 are the two repeat rules near the end of the file) and `data/vocabulary.json` (`select_reasons_in`, `select_reasons_out`). Each Result cell names only that rule's own reason words in backticks; an exception goes in the Condition cell. Delete the sentence "this ref does not restate the rules" and the sentence that says the checker alone holds the reasons. Keep the guarantees, rulings, end check and stops sections. Where the code differs from the requirements file for rule 4 (the code also leaves the target Iteration alone), rule 7 (a compound condition over assignees, authors of pull requests and branch-name prefixes) or rule 13 (the answer `issue-owner-decides`), write what the code does and make sure DV15 of both design files (Tasks 1 and 2) names the difference; append any other difference found there with the same wording in both files.

Acceptance criteria:
- `refs/select.md` has one table row for each of the numbers 1 to 16 in order, each rule's Condition read from the matching branch of `selection.py`, and the set of backticked reason words in the Result column equals the union of `select_reasons_in` and `select_reasons_out` of `data/vocabulary.json`.
- The ref contains no `REQ`, `DV` or `D13`-style citation, no `src/superclaude/` path and no wide dash.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t5-test.log`).

## Task 6: Write the 26 map checks as a table in `refs/map.md`

Depends on: Task 3

Rewrite `src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md`: add a two-column table `MAP check | What it checks` with one row for each of `MAP-1` to `MAP-26`, written from the body of each `map_<n>` function in `scripts/lib/mapcheck.py` (the `CHECKS` list is built from `range(1, 27)`); no repair-wave column. Add the story order inside a lane as `scripts/lib/workmap.py` builds it (the lane order logic near its lines 103 to 113; read them). Replace the stale line "This version writes none of them" about write intents with what the build records for the write plan, read from `workmap.py` and `writeplan.py`. Keep the existing MAP-2 sentence about an `include` ruling. Trace whether the lane-order key `priority-proposal` of a card is filled from the live Priority field and record the result in DV15 of both design files (`design-spec.md` and `docs/designs/sc-iteration-plan.md`, same wording); do the same for map checks 12, 25 and 26 if they differ from the design.

Acceptance criteria:
- `refs/map.md` names every id `MAP-1` to `MAP-26` exactly once in the table and no other `MAP-<n>`.
- The stale sentence about write intents is gone and the new text matches `workmap.py` and `writeplan.py` as read.
- DV15 in both design files states the lane-order trace result.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t6-test.log`).

## Task 7: Correct and extend `refs/assign.md`

Depends on: Task 3

Rewrite `src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md` from `scripts/lib/assignment.py`: the seven assign rules with their slugs in backticks (the slugs the code and `data/vocabulary.json` use for `assign_rules`), rule 7 corrected (it moves stories of rule 6 to a light person, whole themes first, smallest first, up to the ceiling; it is not "the lowest ratio"), the candidate filter in detail (`is_candidate`, `excluded_by`, `has_unmet_dependency`), the light profile (`fits_light`), the ceiling (`light_ceiling`, `over_ceiling`), the theme-owner proposal basis (`propose_owner`), and the split rules as their own table `Split rule | When` built from `split_rules` in the vocabulary data and `assignment.py`. Keep the stops and end check.

Acceptance criteria:
- The ref's assign table has seven rows whose backticked slugs equal the `assign_rules` list of `data/vocabulary.json` in order, and its split table has rows whose slugs equal the `split_rules` list exactly (six split slugs are also assign slugs, so the two tables are separate).
- Rule 7 text matches `_light_rule` in `assignment.py` as read.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t7-test.log`).

## Task 8: Add the hard-edge sources and fix two sentences in `refs/dependencies.md`

Depends on: Task 3

Edit `src/superclaude/skills/sc-iteration-plan-protocol/refs/dependencies.md`: add the five sources of hard edges as `scripts/lib/selection.py` builds them (read its edge-building code near lines 353 to 383; name each source in plain words), and correct the sentences under "What the checks do with them": wave 5 uses `hard` edges only; wave 7 lanes use `hard`, `partial` and `planned-order`; a `completion` link adds only a note at wave 7 (read `selection.py`, `workmap.py` and `data/vocabulary.json` `dependency_kinds` to confirm before writing; F2). Re-check the kind table cell "Constrains order" for `completion` against `scripts/lib/themes.py`, `selection.py` and `workmap.py` and record the result in `./artifacts/t8-notes.md` (F2). Keep the line grammar and the kind table.

Acceptance criteria:
- The ref lists five sources, each matching a code path of `selection.py` as read, and the corrected sentences agree with the code.
- The kind table is unchanged except where the code shows it wrong, and any such change is listed in `./artifacts/t8-notes.md` with the code line read.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t8-test.log`).

## Task 9: Add the write-plan rules to `refs/approve.md`, in words only

Depends on: Task 3

Edit `src/superclaude/skills/sc-iteration-plan-protocol/refs/approve.md` to state the rules of `plan-writes` as `scripts/lib/writeplan.py` applies them (read its lines near 385 to 449 and its row builders): what route and Pipeline level a story gets, which Status word is planned, when a row is a write, a re-read or a left-alone row, and which conditions keep an `approved` row from being planned. Write them in words only: never reproduce the text or the arguments of the Approved write, and never describe a way to set Approved by hand. Where the ref copies a literal value of `data/release-pieces.json` (a route, a Pipeline level or the Status word) the value must be the one in that file.

Acceptance criteria:
- The ref holds the write-plan rules in a list or table, each readable against `writeplan.py` as read, with no code fence containing a write call.
- `uv run pytest tests/skills/iteration_plan/ tests/skills/test_iteration_plan_protocol.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t9-test.log`); this includes the approved-write scan under `tests/skills/iteration_plan/`.

## Task 10: Reword the two departure bullets of `refs/apply.md`

Depends on: Task 3

Edit `src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md`: the two bullets that begin "Departure from REQ 7.8" are reworded to say what `apply` does ("`apply` does not run `live` itself; the session runs `live`, then `plan-writes`, then `apply`" and "a row is never written over a value that is already set; the plan-time value is not set; two rulings are the exceptions") with no citation of a requirement. Keep every other statement. Also remove any mention of `refs/errors.md` or `refs/files.md` in this ref.

Acceptance criteria:
- A search of `refs/apply.md` for `REQ`, `Departure`, `refs/errors.md` and `refs/files.md` finds nothing, and every behaviour sentence still matches `scripts/lib/apply.py` as before.
- `uv run pytest tests/skills/iteration_plan/ tests/skills/test_iteration_plan_protocol.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t10-test.log`).

## Task 11: Make the worker loop of `refs/cards.md` wave-neutral and fix the three pointers

Depends on: Task 3

Edit `src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md`: cut step 2 (the spawn call form; it moves to `SKILL.md` in Task 12), move the end-check and replacement steps under a wave-neutral heading `## The worker loop` written with `--wave <n>`, add one pointer to `templates/prompts/prompt-card.md` for the 21 card fields, and reword the sentence about overwriting so it states what the install hash covers (read `scripts/lib/workers.py` and `scripts/lib/state.py`: the scripts, data, templates, agent copy, guard and team file). Edit the first-lines pointers of `refs/themes.md`, `refs/links.md` and `refs/review.md` so each names the heading `The worker loop` of `refs/cards.md` and its own wave number.

Acceptance criteria:
- `refs/cards.md` has a `## The worker loop` heading, no spawn call step, one pointer to `templates/prompts/prompt-card.md`, and an overwrite sentence that agrees with the install-hash code as read.
- The three pointer ref files name the `The worker loop` heading of `refs/cards.md`; no ref states the spawn call form.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t11-test.log`).

## Phase 4: `SKILL.md`, the deleted refs and the tests that read them

## Task 12: Restructure `SKILL.md`, delete two refs and move the file and error tables into `SKILL.md` with the tests

Depends on: Task 5, Task 6, Task 7, Task 8, Task 9, Task 10, Task 11

This is one coherent patch: the skill text and the test that reads it change together, so no version tests the old place while documenting the new one. Edit `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` in the order of revised-design section 2.2: keep the frontmatter, replace the router paragraph with a purpose paragraph (what a run does, the five actors, what it leaves, who may run it, what it never does; keep the sentence that names both command paths and the `<skill base>` paragraph; drop the word "router"); add `## Inputs` with a table of command forms (start, `--resume`, `--take-over`, `--amend-config`, `--status`, `--refresh` not built) naming the first driver call and the ref, then a `Term | Meaning` table for `<run dir>` (an absolute path with `~` already expanded, because the worker guard refuses a path that starts with `~`; read `scripts/lib/state.py`, `scripts/iterplan.py` and the guard script `src/superclaude/hooks/scripts/iterplan-worker-guard.sh`, which refuses a path that starts with `~`), `<run-id>` (the run folder's name), `--session <id>` (the session id: `--session`, else `ITERPLAN_SESSION`, else the word `session`) and `<checkout>`; in `## Rules` add the spawn call form (`Task` with `subagent_type: iterplan-worker`, no `model` parameter, the prompt `Read <run dir>/prompts/<worker id>.md`, start a wave's workers together, never fill a stub, never use a reply as a result) and the retry rule (one replacement per rejected job, a second failure stops with `E-ITER-WORKER-STALLED`); add `## Files of this skill` with the table of `refs/files.md` (`Path (skill-relative) | Loaded or used`, grouped paths allowed, the `SKILL.md` row says "loaded first", rows for the two deleted refs removed); keep `## Waves` (five columns) and `## The four waits`; rename `## Result block` to `## Return contract`; replace `## Error codes` with `## Error handling` holding the exit-code legend and a table `Code | Wave | When | Effect | Exit` of all 37 codes equal cell for cell to `data/error-codes.json` (a JSON null exit is written `none`); keep Will Do and Will Not Do word for word. Delete `refs/files.md` and `refs/errors.md`, remove every mention of them in the skill folder, the tests and `docs/` (except the two uses named in the acceptance criteria; F1), and remove the two stale project-local synced copies of those refs (the gitignored sync output under the project's `.claude` folder, found with `find .claude -path '*sc-iteration-plan-protocol/refs/*'`; never staged). Update `tests/skills/test_iteration_plan_protocol.py` in the same task: `BUILT_REFS` loses `errors` and `files`; `check_layout` asserts those two files do not exist; `check_skill_md` requires the headings `## Inputs`, `## Rules`, `## Files of this skill`, `## Waves`, `## The four waits`, `## Return contract`, `## Error handling`, `## Will Do`, `## Will Not Do` (each as a whole line), drops `## Error codes`, `## Result block` and the `refs/files.md` assertion, keeps the no-Activation-heading and both-command-paths assertions; `check_result_block` reads `## Return contract`; `check_file_table` reads only the `## Files of this skill` section, takes every backticked path of a row's first cell, rejects an empty table, a malformed row, a blank cell and a path listed twice, compares with the folder walk both ways, and requires every `refs/`, `templates/`, `scripts/` or `data/` path named in the running text of `SKILL.md` to be a row; `check_error_codes` reads only the table under `## Error handling` (five cells per row, malformed and duplicate rows rejected before the dictionary is built, duplicate codes in the JSON rejected, codes and cells compared with `data/error-codes.json` both ways, and it keeps the scan that no `E-ITER-` token outside the table is unknown). Change the old negatives that targeted `refs/errors.md`, `refs/files.md` and the router name list to target the `SKILL.md` tables (`test_a_deleted_ref_fails_layout_file_table_and_wave_table`, `test_an_unlisted_error_code_in_a_ref_fails_the_code_check`, `test_a_code_dropped_from_the_router_fails_the_code_check`, `test_a_changed_cell_in_the_error_table_fails_the_code_check`, `test_a_code_dropped_from_the_data_fails_the_code_check`) and add one negative each for: a duplicate file row, a malformed file row, a duplicate error row, a malformed error row, a `refs/files.md` that exists again. Write into `./artifacts/t12-open-items.md` (the open-items section of `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2b.md` exists after Task 18, which copies this file into it; F3) that `E-ITER-USAGE` is printed by the driver but is in no table and `E-ITER-ROUTE-MISSING` is listed but raised nowhere; move the table unchanged.

Acceptance criteria:
- `SKILL.md` has the headings of revised-design 2.2 in that order, the Term table defines `<run dir>` as an absolute path with `~` expanded, and the error table has 37 rows equal to `data/error-codes.json`.
- `refs/files.md` and `refs/errors.md` do not exist in `src/superclaude/skills/sc-iteration-plan-protocol/refs/`, nothing live names them except the existence assertion in `check_layout` and the negative test for a `refs/files.md` that exists again, no design text under `docs/` names them after Tasks 1 and 2 (F1), and no project-local `.claude` copy of them remains; `git status --porcelain` lists no path under `.claude/`.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/skills/test_iteration_plan_return_contract.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t12-test.log`), every new or changed negative fails when its check is bypassed, and the eight names of the ClickUp import list are still importable.

## Task 13: Add the selection, map, assign and split checks with paired negatives

Depends on: Task 12

In `tests/skills/test_iteration_plan_protocol.py` add the checks of revised-design section 4.3 that compare the new ref tables with the code and the data, each with a positive test and a paired negative made by breaking one thing in the `copy` fixture folder. `check_select_rules`: the rule numbers of `refs/select.md` are 1 to 16 in order and equal the `# n` markers in `scripts/lib/selection.py` (plus the two repeat-rule markers) both ways, and the backticked words of the Result cells equal `select_reasons_in` plus `select_reasons_out` of `data/vocabulary.json` both ways. `check_map_table`: the ids of `refs/map.md` equal `MAP-<n>` for every `def map_<n>(` in `scripts/lib/mapcheck.py` and the bounds of the `range` that builds `CHECKS`, both ways; write a small helper `_ids_both_ways(found, expected, label)` and reuse it. `check_assign_rules`: the slugs of the assign table equal `assign_rules` of the vocabulary data. `check_split_rules`: the split table, parsed alone from its own heading, equals `split_rules`. Each new negative breaks one thing (a rule row removed, a reason word changed, a `MAP-27` row added, a map id dropped, an assign slug renamed, a split slug dropped) and asserts `AssertionError`.

Acceptance criteria:
- Four new `check_*` functions and at least one positive test and two paired negatives for each exist in the file, and each negative fails the check only through the broken item.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes (log `./artifacts/t13-test.log`), and a deliberately broken copy of one table in a scratch copy makes the matching check raise (the negatives show it).

## Task 14: Add the citation, loop-pointer, term and copied-value checks with paired negatives

Depends on: Task 12

In `tests/skills/test_iteration_plan_protocol.py` add four more checks of revised-design 4.3 with a positive test and a paired negative each. `check_no_unshipped_citation`: no `SKILL.md` or ref text matches `REQ [0-9]`, `\bDV[0-9]+\b`, `\bD[0-9]{2}\b` or the words "design section". `check_loop_pointers`: the pointer lines of `refs/themes.md`, `refs/links.md` and `refs/review.md` name a heading of `refs/cards.md` that exists (`The worker loop`). `check_terms_defined`: `## Inputs` of `SKILL.md` holds a `Term | Meaning` table with a nonblank row for each of `<run dir>`, `<run-id>`, `--session <id>` and `<checkout>`, and the `<run dir>` row says an absolute path with `~` expanded. `check_copied_values`: only where `refs/approve.md` copies a literal value of `data/release-pieces.json` (route, Pipeline level, Status word) that value must be in the JSON; nothing else is compared. Negatives: add `REQ 7.8` to a ref, rename the heading in `cards.md`, blank a Term row, change a copied Status word.

Acceptance criteria:
- Four new checks and their positive and negative tests exist, and the negatives raise `AssertionError` in the `copy` fixture folder only.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t14-test.log`).

## Phase 5: Command and user guide

## Task 15: Add Options and Examples to the command file

Depends on: Task 12

Edit `src/superclaude/commands/iteration-plan.md`. After `## Usage` add `## Options` (a table `Flag | Takes | Default | Meaning | Needs or refuses` with one row for each of `--config`, `--iteration`, `--resume`, `--take-over`, `--amend-config`, `--refresh`, `--status`; the prose paragraph that explains the flags today moves into the table, and `--refresh` is marked not built; read `scripts/iterplan.py` argument parsing and the STOP rules of the command for what each flag needs or refuses, and state how a run folder is found on `--resume` and `--status` as the code does it, or say plainly that no rule exists for a run started with another team file) and `## Examples` (a fenced block of built forms only: a first run, a run with `--iteration "<title>"`, a `--resume <run-id>`, a `--status <run-id>`; placeholders, no real names, no `--wave` or `--unattended` text anywhere). Section order afterwards: Triggers, Usage, Options, Examples, Outputs, Boundaries, Activation, STOP rules (checked after Activation), Related Commands. There is no `## Required Input`. The Boundaries bullets stay word for word equal to the skill's Will Do and Will Not Do.

Acceptance criteria:
- The command has the nine sections in that order, an Options table with seven rows, and an Examples block whose lines each start with `/sc:iteration-plan`.
- The file contains no `--wave`, no `--unattended`, no `src/superclaude/` path and no deny-list name.
- `uv run pytest tests/commands/test_iteration_plan_command.py -q` runs after Task 16 changes the section list; before that only the Boundaries and Activation checks are relied on (note in `./artifacts/t15-notes.md`).

## Task 16: Add the Options and Examples checks to the command test

Depends on: Task 15

In `tests/commands/test_iteration_plan_command.py`: change `SECTIONS` to the nine sections of Task 15; add `check_options` (the flags of the Options table equal the flags of the Usage block both ways, no flag twice, a nonblank Default and Meaning in every row) and `check_examples` (every example line starts with `/sc:iteration-plan`, uses only flags of the Usage block, is not a usage stop case of the STOP rules, and the set covers a first run, a `--resume` and a `--status`); add a positive test for each and paired negatives (a flag dropped from Options, a flag listed twice, a blank Default, an example with `--wave`, an example `--resume` with `--config`, no `--status` example). Keep `check_usage` and the `--wave` and `--unattended` ban.

Acceptance criteria:
- `uv run pytest tests/commands/test_iteration_plan_command.py -q` passes (log `./artifacts/t16-test.log`) and each new negative raises `AssertionError`.
- The test file holds no size constant or line count assert.

## Task 17: Add Options and Examples to the user guide section

Depends on: Task 15

Edit the `/sc:iteration-plan` section of `docs/user-guide/commands.md` so it has an Options part and an Examples part in the form of the `/sc:issue` and `/sc:closeout` sections of the same file (read both first), with the same flags and the same built forms as the command file. No `--wave`, `--unattended`, real name or size statement.

Acceptance criteria:
- The section names all seven flags with the same meanings as the command's Options table and shows the same example forms.
- Any docs test that reads `docs/user-guide/commands.md` still passes (`uv run pytest tests -q -k "user_guide or commands_md"` output in `./artifacts/t17-test.log`).

## Phase 6: Sync, lint and the whole verification run

## Task 18: Sync the dev copies and run the full verification

Depends on: Task 13, Task 14, Task 16, Task 17

Run `make sync-dev`, then `make verify-sync`, `make lint-architecture`, `uv run ruff check src/ tests/` and `uv run ruff format --check src/ tests/` (apply `uv run ruff format` to the test files this plan changed if the format check names them). Run the whole set: `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/skills/test_iteration_plan_return_contract.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/skills/iteration_plan -q`, plus the hook tests of the guard that sit beside the skill tests (find them with `grep -rl iterplan-worker-guard tests`). Search the changed skill, command, tests, docs and design files for the cap texts of Task 1 one last time. Fill every placeholder of `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2b.md` (what changed per item, test and lint output, deviations with reasons, what is not verified) and give it an open-items section holding the two error-table items of `./artifacts/t12-open-items.md` and the audit's other open items: which side was intended where the requirements file and the code differ, and how a run started with another team file is found on `--resume` (F3). Stage `.dev/tasks` and the files this plan changed; never stage a path under `.claude/`; commit nothing.

Acceptance criteria:
- `make verify-sync` and `make lint-architecture` pass, ruff check and format check pass, and the logs are saved under `./artifacts/` as `t18-sync.log`, `t18-lint.log` and `t18-full.log`.
- The full pytest set passes except tests that also fail on the base commit `a3be2d496`; each such failure is named in `./artifacts/t18-notes.md` with its base-commit evidence.
- The final search finds no size limit text in the skill folder, the command, the two test files, the user guide section or the two design files, and `git diff --cached --name-only` lists no path under `.claude/`.
- `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2b.md` has no `{{` placeholder and no word "IN PROGRESS" left, and has an open-items section with the items named above (F3).
