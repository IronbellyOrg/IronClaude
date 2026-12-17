---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-workflowSource-20261215-015308
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Remove invented size and file-count caps from the release and prep work

Source: ./source.md
Goal: Every size, line-count and file-count ceiling that the source inventory marks REMOVE is gone from the release-prep and release-testing tests and from the release-testing design, a new regression test keeps them from coming back, and every behavior check, skill and command stays as it is.

## Constraints

- Remove only the entries the inventory in ./source.md marks REMOVE (nine in tests, eight in the design text). Do not touch any entry marked KEEP: the 49-row filing bound, the 64 KB and list-size read bounds, the 200-character and output-line bounds, and the two-fix-cycle rule with its `pass_cap` refusal.
- Do not edit any skill, command, script or template under `src/superclaude/`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py`, `tests/skills/test_release_testing_coverage.py`, `docs/developer-guide/`, any `CLAUDE.md`, or anything under `.claude/`. The `.claude/` copies are generated and never staged.
- Keep every behavior test. A test that checks only a size or a file count is deleted whole; a test that also checks behavior loses only its size assertion and the values that become unused.
- Task-owned evidence goes under `./artifacts/` in this package. The decided inventory is `.dev/issues/1379/cap-inventory.md`, which is never staged, so Task 1 puts a copy in this package.
- Run every Python command through `uv run`, and never use `rm` in a command.

## Phase 1: Record the inventory and add the regression test

## Task 1: Copy the decided cap inventory into this package

Covers: REQ-1379001

Copy `.dev/issues/1379/cap-inventory.md` byte for byte to `./artifacts/cap-inventory.md` with the Write tool. The original lives under `.dev/issues/`, which is not staged, so this copy is what the pull request carries. Do not edit the inventory text.

Acceptance criteria:
- `./artifacts/cap-inventory.md` exists and has a table row for each of R1 to R17 under the REMOVE heading and for each of K1 to K4 under the KEEP heading, each with a path and line, the limit, its real source and a decision.
- The same file has the sections "Checked, no cap found", "Not edited here" and "Counts", and it was written before any file under `tests/` or `docs/` was edited.

## Task 2: Add the regression test that rejects size and file-count ceilings

Covers: REQ-1379004

Depends on: Task 1

Add one test, `test_release_and_prep_tests_assert_no_size_ceiling`, to `tests/skills/test_release_testing_protocol.py`. It reads these five files by repo-relative path, parses each with Python's `ast` module, and reports every offender as `file:line`:
- `tests/skills/test_release_prep_protocol.py`
- `tests/skills/test_release_testing_protocol.py`
- `tests/skills/test_release_testing_templates.py`
- `tests/commands/test_release_prep_command.py`
- `tests/commands/test_release_testing_command.py`

An offender is any of these three shapes: a comparison with `<` or `<=` whose left side is `len(...)` of a call to `.splitlines()` (a line ceiling); a module-level assignment of an integer to a name ending in `_CAP`; a comparison with `==` whose left side is a `sorted(...)` call that contains an `rglob` call and whose right side is a list (a file-count check). The test body must not itself contain any of those shapes in source form, so it does not flag itself; build the shapes from `ast` node types, not from text matching. Numeric checks that are not these shapes, such as a count of heading lines or an output line shorter than a number of characters, are not offenders.

Run the new test once before any removal and save the failing output to `./artifacts/regression-before.log`.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_protocol.py -q -k size_ceiling` fails before Task 3 to Task 7, and `./artifacts/regression-before.log` names, by file and line, the offenders in the five files, including the prep skill and command ceilings, the three release-testing reference ceilings, the command ceiling, the template budget comparison and the prep one-file-folder check.
- After Task 7 the same command passes, and `./artifacts/regression-after.log` holds that passing output.
- Every other test in `tests/skills/test_release_testing_protocol.py` is unchanged by this task.

## Phase 2: Remove the release-prep caps

## Task 3: Delete the prep skill's line ceiling and one-file-folder tests

Covers: REQ-1379002

Depends on: Task 2

In `tests/skills/test_release_prep_protocol.py`, delete `test_skill_is_at_most_80_lines` (its lines 56 and 57) and `test_the_folder_holds_exactly_one_file` (its lines 60 and 61), with the blank lines that separate them. Leave `FOLDER`, `TEXT` and every other test: they are used by the remaining tests.

Acceptance criteria:
- Neither deleted test name appears in the file, and the file no longer contains a comparison against 80 or a list equal to `["SKILL.md"]`.
- `uv run pytest tests/skills/test_release_prep_protocol.py -q` passes and `uv run ruff check tests/skills/test_release_prep_protocol.py` reports no unused name.

## Task 4: Delete the prep command's line ceiling test

Covers: REQ-1379002

Depends on: Task 2

In `tests/commands/test_release_prep_command.py`, delete `test_command_is_at_most_70_lines` (its lines 66 and 67) and the blank line that follows it. Leave every other test.

Acceptance criteria:
- The test name and the number 70 as a line limit are gone from the file.
- `uv run pytest tests/commands/test_release_prep_command.py -q` passes and `uv run ruff check tests/commands/test_release_prep_command.py` reports no unused name.

## Phase 3: Remove the release-testing test caps

## Task 5: Delete the release-testing skill and reference ceilings

Covers: REQ-1379002

Depends on: Task 2

In `tests/skills/test_release_testing_protocol.py`, delete the three constants `SKILL_CAP`, `PROMOTE_CAP` and `RUN_CAP` (lines 58 to 60) and the test `test_line_caps_are_asserted` (lines 268 to 271, which holds only the three ceiling assertions). Keep `PROMOTE_MD`, `RUN_MD` and `SKILL_MD`: other tests in the same file read them. Keep the regression test added by Task 2.

Acceptance criteria:
- The three constant names and `test_line_caps_are_asserted` no longer appear anywhere under `tests/`.
- `uv run pytest tests/skills/test_release_testing_protocol.py -q -k "not size_ceiling"` passes (F1: the regression test from Task 2 is left out because it passes only after Task 7), and `uv run ruff check tests/skills/test_release_testing_protocol.py` reports no unused name.

## Task 6: Delete the release-testing command's line ceiling

Covers: REQ-1379002

Depends on: Task 2

In `tests/commands/test_release_testing_command.py`, delete the constant `COMMAND_CAP` (line 15) and the test `test_command_is_at_most_95_lines` (lines 124 and 125). Leave `OPTION_ROWS`, `FORBIDDEN_OPTIONS` and every other test.

Acceptance criteria:
- `COMMAND_CAP` and the deleted test name no longer appear anywhere under `tests/`.
- `uv run pytest tests/commands/test_release_testing_command.py -q` passes and `uv run ruff check tests/commands/test_release_testing_command.py` reports no unused name.

## Task 7: Drop the template line budgets and keep the structure checks

Covers: REQ-1379002, REQ-1379003

Depends on: Task 2

In `tests/skills/test_release_testing_templates.py`, change each `BODIES` entry from `(path, budget, marker)` to `(path, marker)` by removing the numbers 20 and 36 and the comment that names the budget (lines 28 to 40). Update the three places that read the tuple: `path, budget, marker = BODIES[name]` (line 73) becomes `path, marker = BODIES[name]`, `path, _, marker = BODIES[name]` (line 89) becomes `path, marker = BODIES[name]`, and `BODIES["test"][0]` (line 80) keeps working. Delete the assertion `assert len(text.splitlines()) <= budget` (line 76) and nothing else in that test. Do not change the heading, marker, runner, safety or record checks.

Acceptance criteria:
- The file has no `splitlines()` comparison with a budget and no unused `budget` name, and the test `test_body_template_keeps_the_create_headings_and_markers` still calls `template_problems(text, create_headings, marker)` and asserts it equals an empty list.
- `test_test_body_has_runner_and_safety_above_the_first_heading`, `test_check_fails_when_a_heading_is_removed` and every other test of the file are unchanged, and `uv run pytest tests/skills/test_release_testing_templates.py -q` passes with the same number of tests as before.
- `uv run pytest tests/skills/test_release_testing_protocol.py -q -k size_ceiling` now passes and its output is saved to `./artifacts/regression-after.log`.

## Phase 4: Remove the size statements from the design

## Task 8: Delete the budget and file-count statements in the release-testing design

Covers: REQ-1379002

In `docs/designs/sc-release-testing.md`, make these edits and no others (the line numbers are those of the file before any edit, so find each place by its quoted words):
- Line 3: remove the two size remarks ("SKILL.md 127 lines" and "99 lines") and keep the names of the two model files.
- Line 13: delete the whole "Files" row of the comparison table.
- Line 14: remove the clause "about 650 lines in all against closeout's 1,575" and keep the rest of that row.
- Line 29: remove "(two of closeout's 13 files); all 11 files do work" and keep the statement that the skill has no `LICENSE` and no `PROVENANCE.md`.
- Lines 31 to 42: delete the third column "Budget (lines)" from the file table, its header cell, its separator cell and every row, and keep the first two columns.
- Line 44: delete the sentence "Script budgets are guidance, not a ceiling: the brief caps only SKILL.md (127) and the command (about 100)." and keep the rest of the paragraph, which begins "Which existing skills it models, and why".
- Line 236: remove the clause "so the skill stays at 11 files".
- Line 398: remove the line limit from the remark so it reads that two refs loaded per wave keep SKILL.md short, and drop "(the draft had three)" only if the sentence no longer makes sense without it.
Do not change line 19, the 49-row statements, the two-fix-cycle statements, any "about N lines" estimate for other pieces of work, or any description of what a file does.

Acceptance criteria:
- A search of the file for "closeout: 13", "1,575", "Budget (lines)", "(127)", "under 110 lines", "stays at 11 files", "about 650 lines" and "127 lines" finds nothing.
- The file table still has two columns on every row, the comparison table still has the same number of columns on every row, and a search for "49 rows" and for "2 fix cycles" finds the same lines as before.
- `git diff --stat` for this file shows only deletions and edits inside the listed lines.

## Phase 5: Verify and prepare the pull request

## Task 9: Run the gate, record the counts and write the pull request body

Covers: REQ-1379005, REQ-1379006

Depends on: Task 3, Task 4, Task 5, Task 6, Task 7, Task 8

Run `uv run pytest tests/skills tests/commands tests/release_prep tests/identity -q`, `make lint` and `make verify-sync`, and save their output to `./artifacts/final-gate.log`. Run `git diff --stat origin/integration` and save it to `./artifacts/diff-stat.txt`; it must list only the five test files and `docs/designs/sc-release-testing.md` besides the files under `.dev/tasks/`. Write `.dev/issues/1379/progress.md` milestones with the final counts (17 REMOVE entries done, 4 KEEP entries left as they are). Write `./artifacts/pr-body.md` for `/sc:pr-submit --monitor 3 --base integration`: what changed in plain English, the inventory (the file `cap-inventory.md` in this package's `artifacts` folder, named by its file name because the executor moves the package at the end), the counts, the before and after test evidence, the one doubt on the 49-row bound, the note that open pull request 1378 may change the two-fix-cycle rule, and the list of what was not edited here. The body states that no `CLAUDE.md` patch was needed.

Acceptance criteria:
- `./artifacts/final-gate.log` shows the pytest run with no failure, a clean `make lint` and a passing `make verify-sync`.
- `./artifacts/diff-stat.txt` lists only `tests/skills/test_release_prep_protocol.py`, `tests/skills/test_release_testing_protocol.py`, `tests/skills/test_release_testing_templates.py`, `tests/commands/test_release_prep_command.py`, `tests/commands/test_release_testing_command.py` and `docs/designs/sc-release-testing.md` outside `.dev/`.
- `.dev/issues/1379/progress.md` states the removed and kept counts, and `./artifacts/pr-body.md` exists with the sections above and targets `integration`.
