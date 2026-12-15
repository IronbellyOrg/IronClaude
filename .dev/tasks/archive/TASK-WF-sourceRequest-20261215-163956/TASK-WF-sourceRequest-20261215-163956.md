---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-sourceRequest-20261215-163956
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Strip the invented size caps from the iteration planning skill on pull request 1326 and bring the I-2b and I-2c rework onto I-1

Source: ./source.md
Goal: The skill files, command, user guide, design page and static tests of the I-1 branch have the shape of the other SC skills (purpose and inputs, file table and error table in `SKILL.md`, rule tables written from this branch's code, command Options and Examples), carry no size number as a limit, and include the three I-2c code fixes (leading `~` in the run folder path, task-id collision detection, `E-ITER-USAGE`).

## Constraints

- Every path below is relative to the repo root. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/`, written `<skill>/` in this plan. Edit only the `src/` side and the docs and tests named; a later task syncs the project copies with `make sync-dev`, and no file inside the project's `.claude` folder is ever edited by hand or staged.
- The ready patch is `.dev/brainstorms/20261215-pr1326-strip/i2b-i2c-skill.patch` (I-2b plus I-2c, made on the I-2 branch). It is a starting point for the files that exist here, never the truth: apply a group of files with `git apply --3way --include=<path>` for each path of the group, then read every hunk against THIS branch's code. The code of this branch differs from the code the patch's author read; `.dev/brainstorms/20261215-pr1326-strip/i1-vs-i2-code.diff` lists the differences (`-` lines are this branch, `+` lines are I-2).
- Bring nothing that exists only on I-2: the board write (`apply`, `ready-check`, wave 11), their text in refs, the tests `test_apply.py`, `test_approved_guard.py`, `test_ready_check.py`, `test_wave_11_end.py`, and any error code or data row that only I-2 has. Where a patch table names such a thing, write what this branch has instead.
- No size number may be written as a limit, a cap, a ceiling or a budget anywhere. A number may appear only as a measured fact.
- Plain English, no em dashes. Use `uv run` for every Python command. The ruff version is pinned to `0.15.20` (`uv run --with ruff==0.15.20 ruff ...`).
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` must stay importable from `tests/skills/test_iteration_plan_protocol.py` with the same meaning.
- The design page `docs/designs/sc-iteration-plan.md` is patched in place, never re-copied from another file.
- No live GitHub or ClickUp write. Do not touch the ClickUp skill, the I-2 branch or any finished plan package under `.dev/tasks/done/`.

## Phase 1: Code fixes of I-2c that touch I-1 code

## Task 1: Expand a leading `~` of the run folder path in the driver

Edit `<skill>/scripts/lib/state.py` so `Run.__init__` (line 79; `create_run` at line 118 and `open_run` at line 108 both instantiate it) sets `self.path` from `os.path.expanduser(str(path))` before `.resolve()`, with a one-line comment that the worker guard refuses a path starting with `~`. In `<skill>/scripts/iterplan.py` add `dir` (the absolute run folder, `str(run.path)`) to the key-value line of every verb that has a run (the `kv.setdefault("run", run.id)` site in `_main` near line 410, with `kv.setdefault("dir", str(run.path))`) and to the `status` verb's `kv` (in `_status`, next to `"run": run.id`). The patch hunks for these two files are in `.dev/brainstorms/20261215-pr1326-strip/i2b-i2c-skill.patch`; keep the worker guard (`src/superclaude/hooks/scripts/iterplan-worker-guard.sh`, refusal `tilde-path`) strict and unchanged. Add the I-2c tests: `tests/skills/iteration_plan/test_state.py` (a run opened with a `~` path gets an absolute `path` and the id of the folder name), `tests/skills/iteration_plan/test_driver.py` (a run started with a `~` run path works and the status line carries `dir=<absolute path>`), `tests/skills/iteration_plan/test_worker_preflight.py` (a tilde run path gives an absolute `run_dir`). Take the test hunks from the patch for these three files and check each one runs against this branch's helpers.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_plan/test_state.py tests/skills/iteration_plan/test_driver.py tests/skills/iteration_plan/test_worker_preflight.py -q` passes, and the log is saved as `./artifacts/t1-test.log`.
- Each of the three new tests fails when the `expanduser` call in `state.py` is reverted (shown by a run with the change reverted in a scratch copy, recorded in `./artifacts/t1-negative.log`).
- `Run.path` is absolute for a `~` input, so `create_run` and `open_run` callers inherit it; the guard script is unchanged (`git diff --stat` shows no change to `src/superclaude/hooks/scripts/iterplan-worker-guard.sh`).

## Task 2: Keep task ids unique when feature or person ids contain hyphens

Edit `build_tasks` in `<skill>/scripts/lib/workmap.py` (defined at line 293; its only caller is `build`, which calls it at about line 524) to take an optional `problems` list. When the task id `f"{feature}-{person}"` is already in `tasks`, it adds a problem naming both (feature, person) pairs and skips the second pair instead of storing it over the first; `build` passes its own `problems` list so `build map` fails. The exact hunk is in `.dev/brainstorms/20261215-pr1326-strip/i2b-i2c-skill.patch` (file `workmap.py`). Add the test `test_two_pairs_that_join_to_one_task_id_never_overwrite_each_other` (people `c`, `b-c`, `lou`; features `a-b` and `a`) to `tests/skills/iteration_plan/test_map.py`, taking the I-2c test from the patch and adapting it to this branch's map fixtures.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_plan/test_map.py -q` passes, log saved as `./artifacts/t2-test.log`.
- The new test fails when the `if tid in tasks:` block is removed (negative run recorded in `./artifacts/t2-negative.log`).
- `build` in `workmap.py` is the only caller changed, and it still returns the same task ids for configs without a collision (the existing `test_map.py` cases still pass).

## Task 3: Add `E-ITER-USAGE` to the error data and the error-code count

Edit `<skill>/data/error-codes.json`: add a record for `E-ITER-USAGE` (wave `any`, exit 2, a usage stop that prints no result block), written like the neighbouring records; the driver raises it at `scripts/iterplan.py` lines 310, 370, 379 and 405 and `scripts/lib/closeout.py:31` already lists it in `NO_BLOCK`. Take the I-2c hunk from the patch but keep only what this branch's file has: do not add any I-2-only code that the I-2 file has and this file lacks. Record in `./artifacts/t3-codes.md` the list of codes of this branch's file before and after, and the new total. Update every test under `tests/skills/iteration_plan/` and the return contract test `tests/skills/test_iteration_plan_return_contract.py` that counts or lists the codes (find them with `grep -rln "E-ITER-" tests/ --include=*.py`) so they expect the new total.

Acceptance criteria:
- `<skill>/data/error-codes.json` parses as JSON, holds `E-ITER-USAGE` with exit 2, and holds no code that was not in this branch's file before except that one.
- `uv run pytest tests/skills/iteration_plan tests/skills/test_iteration_plan_return_contract.py -q` passes except for the checks that read `SKILL.md` tables, which Task 4 updates; any such failure is listed in `./artifacts/t3-test.log` with its test name.
- The new total of codes is written in `./artifacts/t3-codes.md` and is used unchanged by Task 4 and Task 13.

## Phase 2: SKILL.md in the exemplar shape

## Task 4: Rewrite `SKILL.md` and remove `refs/files.md` and `refs/errors.md`

Depends on: Task 3

Start from the patch's `SKILL.md` hunks (`git apply --3way --include=src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md .dev/brainstorms/20261215-pr1326-strip/i2b-i2c-skill.patch`) and resolve the conflicts to the shape: title and a purpose paragraph that keeps the sentence naming the command in both places (`~/.claude/commands/sc/iteration-plan.md` and the project `.claude/commands/sc/iteration-plan.md`); `## Inputs` (a table of the command forms of THIS branch with the first driver call and the ref holding the detail, then a `Term | Meaning` table for `<run dir>` (an absolute path with `~` expanded), `<run-id>`, `--session <id>` and `<checkout>`, and the `--resume` and `--status` rows saying how the run folder is found: `<run root>/<run-id>`, the default run root `~/.local/state/superclaude/iteration-plan/runs` from `DEFAULT_RUN_ROOT` in `<skill>/scripts/lib/config.py`, `--config` refused with `--resume`); `## Rules` with the spawn call form and the retry rule; `## Files of this skill` (a table of every file of the folder as it is after this task, grouped rows allowed); `## Waves`; `## The four waits`; `## Return contract` (renamed from the result block heading); `## Error handling` (the exit-code legend and one row per code of `<skill>/data/error-codes.json`, five cells `Code | Wave | When | Effect | Exit`, cell for cell equal to the data file, including `E-ITER-USAGE`); `## Will Do`; `## Will Not Do`. Write what THIS branch has: the waves 8, 11, 12 and the refresh are declared and not built here, and the board write does not exist, so no sentence may describe `apply`, `ready-check` or wave 11 as built; read the wave table of this branch's `SKILL.md` first and keep its content. Delete `<skill>/refs/files.md` and `<skill>/refs/errors.md` with `git rm` (their content now lives in `SKILL.md`), and remove the two stale local copies of those refs in the project's `.claude` folder (the `files.md` and `errors.md` under that folder's copy of this skill's refs, found with `git status --ignored`) with plain `rm` so `make verify-sync` can pass; these two are never staged.

Acceptance criteria:
- `SKILL.md` has the headings `## Inputs`, `## Rules`, `## Files of this skill`, `## Waves`, `## The four waits`, `## Return contract`, `## Error handling`, `## Will Do` and `## Will Not Do`, each as a whole line, and no heading `## Error codes` or `## Result block`.
- The `## Files of this skill` table lists exactly the files of the skill folder after the deletions (checked with `git ls-files <skill>/ | sort` against the table paths, saved as `./artifacts/t4-files.log`), and `refs/files.md` and `refs/errors.md` do not exist.
- The `## Error handling` table has one row per code of `<skill>/data/error-codes.json` and the cells equal the data file's cells (a comparison script run with `uv run python` over both, output in `./artifacts/t4-errors.log`, reports no difference).
- `grep -n -i "router\|127\|60 lines" <skill>/SKILL.md` finds no size limit and no word "router" describing the file; no sentence says an I-2-only thing exists.

## Phase 3: Refs that carry no rule table

## Task 5: Align the shared-loop refs `cards.md`, `themes.md`, `links.md` and `review.md`

Depends on: Task 4

Apply the patch's hunks for `<skill>/refs/cards.md`, `<skill>/refs/themes.md`, `<skill>/refs/links.md` and `<skill>/refs/review.md` (apply each with `--include`), then read each changed sentence against this branch's code in `<skill>/scripts/lib/cards.py`, `themes.py`, `links.py`, `review.py`, `workers.py` and `scripts/iterplan.py`. The result: the spawn call form lives only in `SKILL.md`, `cards.md` holds the one pointer to `templates/prompts/prompt-card.md` for the card fields and a wave-neutral heading for the end-check and replacement steps (written with `--wave <n>`), the pointers at the top of `themes.md`, `links.md` and `review.md` name that heading, and the overwrite sentence says what the install hash covers on this branch (read `GUARD_SHA256` and the hash handling in `workers.py` and the install hash in `state.py` before writing it; this branch checks the guard script's sha256 in the preflight, which I-2 does not).

Acceptance criteria:
- Each pointer in `themes.md`, `links.md` and `review.md` names a heading that exists in `cards.md` (a grep of the heading text in `cards.md` is saved as `./artifacts/t5-pointers.log`).
- The preflight sentence in `cards.md` (or the ref that states the guard check) agrees with `workers.py` here: it names the guard hash check that this branch has.
- No ref text of these four files cites a requirements number or a design decision id (`REQ `, `DV`, `D` followed by two digits, or "design section"), checked with grep and saved in `./artifacts/t5-citations.log`.

## Task 6: Align `intake.md`, `snapshot.md`, `publish.md`, `handoffs.md`, `refresh.md`, `return-contract.md` and the scaffold `apply.md`

Depends on: Task 4

Apply the patch's hunks for these seven refs under `<skill>/refs/` (each with `--include`), resolving the conflicts in `apply.md` and `return-contract.md`: `apply.md` is a scaffold on this branch (wave 11 is not built), so keep its scaffold body and only remove or reword text that cites a requirements file or an I-2-only behaviour; `return-contract.md` must list only the stops that print no result block on THIS branch and name `E-ITER-USAGE` among them. In `intake.md` write how the run folder is found for `--resume` and `--status` as in Task 4. Read each changed sentence of `intake.md` against `<skill>/scripts/lib/intake.py` and `scripts/iterplan.py`, of `snapshot.md` against `scripts/lib/snapshot.py` (this branch's version), of `publish.md`, `handoffs.md` and `refresh.md` against their scaffold behaviour in `iterplan.py` (the "not built in this version" reply), and of `return-contract.md` against `scripts/lib/closeout.py` and `scripts/lib/planrecord.py`. Record in `./artifacts/t6-reads.md` one line per ref: the code read and any change.

Acceptance criteria:
- `refs/apply.md`, `refs/publish.md`, `refs/handoffs.md` and `refs/refresh.md` still say their wave is not built in this version, and none describes the board write as existing.
- `refs/return-contract.md` names `E-ITER-USAGE`, and every code it names exists in `<skill>/data/error-codes.json` (grep of `E-ITER-` tokens compared with the data file, saved as `./artifacts/t6-codes.log`).
- `./artifacts/t6-reads.md` has one line for each of the seven refs.

## Phase 4: Rule tables written from this branch's code

## Task 7: Write the selection-rule table of `refs/select.md` from `selection.py`

Depends on: Task 4

Apply the patch's hunk for `<skill>/refs/select.md` (it conflicts; resolve by hand). Then rewrite the numbered table of selection rules so it states the rules of `<skill>/scripts/lib/selection.py` as THIS branch has them: read the whole rules function (the `# n` markers of rules 1 to 16 and the `select_reasons_in` and `select_reasons_out` words in `<skill>/data/vocabulary.json`) and write for each rule its number, its condition (including every exception and the ruling kinds it reads) and its reason words in backticks. This branch differs from the patch's author's code: it has the live overlay (`_overlay_live`, `live_delta`, `_snapshot_values`, which lay `live/plan-facts.tsv` over the snapshot before the rules run), and it has no `iteration_moves`. Describe the overlay in the ref's text on how the rules read their input, and describe rule 3 and rule 4 as this code does. Remove the sentence saying the ref does not restate the rules. Record in `./artifacts/t7-reads.md` the code ranges read and every place where the patch's table said something this code does not.

Acceptance criteria:
- The rule numbers in `refs/select.md` are 1 to 16 in order and equal the `# n` markers of the rules in `selection.py` (checked by a script run with `uv run python`, output in `./artifacts/t7-rules.log`).
- The backticked words of the Result cells equal the union of `select_reasons_in` and `select_reasons_out` of `<skill>/data/vocabulary.json`, in both directions (same script, same log).
- The overlay of the live read is described, and no sentence mentions `iteration_moves` or any behaviour this branch's `selection.py` lacks.

## Task 8: Write the work-map check table of `refs/map.md` from `mapcheck.py`

Depends on: Task 4

Apply the patch's hunk for `<skill>/refs/map.md` (it conflicts; resolve by hand). Write a two-column table `MAP check | What it checks` for every `map_<n>` of `<skill>/scripts/lib/mapcheck.py` as this branch has them (read each body; the check count is the bound of the range that builds `CHECKS`), with every condition the body enforces, for example MAP-2 (this branch reads the selection rows' `owner-added` reason), MAP-12, MAP-13 (the light-profile condition through `assignment.is_candidate`), MAP-22 (a whole-name match), MAP-23 (the author must be the approver), MAP-25 and MAP-26. Also describe the story order in a lane (`<skill>/scripts/lib/workmap.py`, the `place` ordering near line 470 of this branch), the cross-owner dependency cycle check that this branch's `build` runs when no other problem was found, and which wave raises `E-ITER-CYCLE`. Correct the stale line saying the version writes none of them. State plainly that `E-ITER-ROUTE-MISSING` is raised by no script, if grep of `<skill>/scripts` confirms it. Record in `./artifacts/t8-reads.md` each check body read and any difference from the patch's table.

Acceptance criteria:
- The ids in the table are `MAP-1` to `MAP-<n>` and equal the `def map_<n>(` definitions of `mapcheck.py` in both directions (script output in `./artifacts/t8-ids.log`).
- MAP-2, MAP-12, MAP-13, MAP-22, MAP-23, MAP-25 and MAP-26 each state every failure condition their function in this branch's `mapcheck.py` has (the reader notes in `./artifacts/t8-reads.md` give the condition list of each next to the row).
- The cross-owner cycle check of `workmap.py` is described.

## Task 9: Write the assign and split rules of `refs/assign.md` from `assignment.py`

Depends on: Task 4

Apply the patch's hunk for `<skill>/refs/assign.md` (it applies cleanly; still read it). Check every sentence against `<skill>/scripts/lib/assignment.py` here: the assign rules in order (the slugs of `assign_rules` in `<skill>/data/vocabulary.json`, in backticks; rule 7 moves rule-6 stories to a light person, whole themes first, smallest first, up to the ceiling), the candidate filter, the light profile, the ceiling, the theme-owner proposal basis (`person` is read as the approver or the cited source per `<skill>/data/vocabulary.json`), and the split rules in their own table. Correct any difference in the text, never in the code. Record in `./artifacts/t9-reads.md` the code ranges read and the corrections.

Acceptance criteria:
- The assign slugs in the ref equal the `assign_rules` list and the split table's slugs equal the `split_rules` list of `<skill>/data/vocabulary.json` (which `assignment.py` reads), compared by a script run with `uv run python` in `./artifacts/t9-slugs.log`, in both directions.
- The ref describes rule 7 as the code does and does not call it "the lowest ratio".

## Task 10: Write the hard-edge sources of `refs/dependencies.md` and the write-plan rules of `refs/approve.md`

Depends on: Task 4

Apply the patch's hunks for `<skill>/refs/dependencies.md` (applies cleanly) and `<skill>/refs/approve.md` (conflicts; resolve by hand). For `dependencies.md` read `<skill>/scripts/lib/selection.py` (the hard-edge code near `edges` and the prerequisite rule), `<skill>/scripts/lib/themes.py` and `<skill>/scripts/lib/links.py` and write the sources of hard edges and what each edge kind does (only hard edges put a story out; a `completion` link only adds a note at wave 7), as this branch's code does. For `approve.md` read `<skill>/scripts/lib/writeplan.py`, `<skill>/scripts/lib/brief.py` and `<skill>/scripts/lib/rulings.py` here and describe the write plan in words only: route, Pipeline level, Status word, write or re-read or left-alone, and the conditions that keep an `approved` row from being planned; this branch writes nothing to GitHub, so say that an approval records the go and changes no board, and keep every line free of git or gh write wording that the worker-contract scan rejects (never the text of an Approved write). Where `approve.md` copies a literal value from `<skill>/data/release-pieces.json` (route, Pipeline level, Status word), that value must be in this branch's JSON. Record in `./artifacts/t10-reads.md` the code ranges read and the corrections.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes with these two refs in place (log in `./artifacts/t10-test.log`; the failures named in it, if any, are in files other than these refs and also fail on the base commit `origin/integration`).
- Every literal route, Pipeline level and Status word in `approve.md` is found in `<skill>/data/release-pieces.json` (grep output in `./artifacts/t10-values.log`).
- `dependencies.md` states each source of hard edges that `selection.py` here builds, and no source it does not.

## Phase 5: Command, user guide and design page

## Task 11: Add Options and Examples to the command and the user guide section

Depends on: Task 4

Apply the patch's hunks for `src/superclaude/commands/iteration-plan.md` and `docs/user-guide/commands.md` (the `/sc:iteration-plan` section; the command table row is already merged from `origin/integration`). In the command, add `## Options` (one row per flag: `--config`, `--iteration`, `--resume`, `--take-over`, `--amend-config`, `--refresh`, `--status`, with `Flag | Takes | Default | Meaning | Needs or refuses`; the `--resume` and `--status` rows state how the run folder is found as in Task 4) and `## Examples` (built forms only, with placeholders, covering a first run, a `--resume` and a `--status`); the `argument-hint` lists every flag; no text in the command contains `--wave` or `--unattended`; the Boundaries stay word for word equal to the skill's `## Will Do` and `## Will Not Do` from Task 4. In the user guide section add the same Options and Examples in the form of the `/sc:issue` and `/sc:closeout` sections. Take care the sections describe this branch: the board write is not built, so no Options row or example promises it.

Acceptance criteria:
- The command has the headings Triggers, Usage, Options, Examples, Outputs, Boundaries, `## Activation`, `## STOP rules (checked after Activation)` and Related Commands, and no `## Required Input`; the flags of the Options table equal the flags of the Usage block in both directions (script output in `./artifacts/t11-flags.log`).
- `make lint-architecture` reports no error for the command (log in `./artifacts/t11-arch.log`; its known warnings on the base head are named).
- The command and the user guide section contain no occurrence of `--wave` or `--unattended`.

## Task 12: Patch the design page in place

Depends on: Task 7, Task 8, Task 9, Task 10

Apply the patch's hunks for `docs/designs/sc-iteration-plan.md` (applies cleanly; the file is the design copy that ships, patch it in place, never copy another file over it). Then make the page say what this branch is: replace the decision row D13 by the new text (one row: `SKILL.md` holds what the session must know at every wave, each ref one wave or shared loop, `data/` holds values scripts read, one Python driver run as `uv run --no-project python`, no line limit applies to any file, the command is measured only by `make lint-architecture`; keep the driver clause word for word), add the decisions DV14 (no size limit; the coordinator's correction of 14 Dec 2026 is the source) and DV15 (rule tables are written from the code; list the differences between the requirements file and this branch's code that Tasks 7 to 9 recorded in their reads files), and replace every size row (the command and skill rows of the identity table, the layout comments, the paragraphs about keeping the router inside its budget, rule rows R7, R9, R12 and R20, the models rows, the question 12 row, the risk row) with the text of the audit's `revised-design.md` section 1 (`/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-iteration-plan-scale-alignment/revised-design.md`). State the error-code total from `./artifacts/t3-codes.md` of this package. Do not describe I-2-only parts of the design as changed by this work.

Acceptance criteria:
- A search of `docs/designs/sc-iteration-plan.md` for `127`, `at most 100`, `at most 60`, `60 lines`, `router of`, `budget` and `ceiling` finds only text that says there is no limit (output in `./artifacts/t12-search.log`).
- The page holds the rows D13, DV14 and DV15 with the texts above and the citations `(D13)` elsewhere in the page still point at a row that says what they cite (list in `./artifacts/t12-search.log`).
- `uv run pytest tests/docs -q` passes (log in `./artifacts/t12-docs.log`), or the failures named in it also fail on the base commit.

## Phase 6: Static tests

## Task 13: Rewrite the protocol test for the new structure and remove every size constant

Depends on: Task 4, Task 7, Task 8, Task 9, Task 10

Edit `tests/skills/test_iteration_plan_protocol.py`: start from the patch's hunks for this file (conflicts; resolve by hand, the file on this branch is the base). Remove `MAX_SKILL_LINES`, `MAX_REF_LINES`, `MAX_UNBUILT_REF_LINES`, the line asserts in `check_layout`, the three size negative tests, and rename `test_layout_and_size_caps` to `test_layout`. Change `check_skill_md` to the required whole-line headings of Task 4 and make its second assert pin the project command path with a failing case. `check_layout` drops `errors` and `files` from the ref list and asserts those two files do not exist. `check_file_table` reads only the `## Files of this skill` section (grouped rows allowed, empty table, malformed row, blank cell and a path listed twice rejected) and compares with the folder both ways; `check_error_codes` reads only the table under `## Error handling`, five cells per row, rejects malformed and duplicate rows, and compares with `data/error-codes.json` both ways. Add the new checks of the patch that fit this branch, each with a paired negative made by breaking one thing in a copy: the selection-rule numbers and reason words (Task 7), the map ids (Task 8), the assign and split slugs (Task 9), no citation of `REQ [0-9]`, `DV` ids, `D` plus two digits or "design section" in `SKILL.md` and refs, the loop pointers (Task 5), the Term table (Task 4), the copied values of `release-pieces.json` (Task 10), and the phrase checks for each condition Task 8 recorded. Leave out every check that tests something I-2-only (board write, `apply`, wave 11). Keep the eight importable names.

Acceptance criteria:
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes (log `./artifacts/t13-test.log`), and `grep -n "MAX_SKILL_LINES\|MAX_REF_LINES\|MAX_UNBUILT_REF_LINES\|splitlines()) <=" tests/skills/test_iteration_plan_protocol.py` finds nothing that limits a size.
- `uv run python -c "from tests.skills.test_iteration_plan_protocol import DENY_BRANCHES, DENY_NAMES, LITERAL_PATTERNS, _files, _frontmatter, _rel, _section, _table_rows"` exits 0 (output in `./artifacts/t13-imports.log`).
- Each new check has a negative test that fails when its one thing is broken (the test names are listed in `./artifacts/t13-negatives.md`).

## Task 14: Rewrite the command test for Options and Examples and remove the line limit

Depends on: Task 11

Edit `tests/commands/test_iteration_plan_command.py` from the patch's hunks for it (applies cleanly): remove `MAX_LINES` and its assert and the long-file negative case, rename `test_size_worker_rule_and_no_literal` to `test_worker_rule_and_no_literal`, and add `check_options` (flags equal the Usage flags both ways, no flag twice, nonblank Default and Meaning) and `check_examples` (every example starts with `/sc:iteration-plan`, uses only Usage flags, is not a usage stop, and the set covers a first run, a `--resume` and a `--status`), each with a paired negative, plus the check that `argument-hint` lists every flag and that no text of the command contains `--wave` or `--unattended`. It still imports `DENY_BRANCHES` and `DENY_NAMES` from the protocol test (line 13).

Acceptance criteria:
- `uv run pytest tests/commands/test_iteration_plan_command.py -q` passes (log `./artifacts/t14-test.log`), and the file contains no `MAX_LINES`.
- Breaking one Options row, one example and the `argument-hint` in a scratch copy each makes its check fail (negative run recorded in `./artifacts/t14-negative.log`).

## Phase 7: Drift sweep, cap search and sync

## Task 15: Sweep every ref sentence and `SKILL.md` code statement against this branch's code

Depends on: Task 5, Task 6, Task 7, Task 8, Task 9, Task 10, Task 13

Create `.dev/brainstorms/20261215-pr1326-strip/drift-sweep.md` stub-first (header and one section per file), then read every sentence of these files that states what the code does against the code it names, and correct the text where it differs: `<skill>/refs/intake.md`, `snapshot.md`, `cards.md`, `themes.md`, `dependencies.md`, `links.md`, `review.md`, `select.md`, `assign.md`, `map.md`, `approve.md`, `publish.md`, `handoffs.md`, `refresh.md`, `return-contract.md` and the code-behaviour sentences of `SKILL.md`. Use `.dev/brainstorms/20261215-pr1326-strip/i1-vs-i2-code.diff` to find the places where this branch's code differs from what the patch's author read (the live overlay in `selection.py`, MAP-2, MAP-12, MAP-22 and the cross-owner cycle in `mapcheck.py` and `workmap.py`, the guard hash in `workers.py`, the case-insensitive repository check in `config.py`, and the smaller hunks of `iterplan.py`, `state.py`, `intake.py`, `brief.py`, `snapshot.py`, `qa.py`, `live.py`, `planrecord.py`, `closeout.py` and `writeplan.py`). Fix the text, never the code; if the code looks wrong against the design, write the question under `## Questions for the design owner` in the ledger and stop for that item. When a corrected sentence is one a test pins, update the test's phrase in the same change.

Acceptance criteria:
- The ledger has a section for each of the sixteen files above with the code ranges read and a table of drifts found (ref, code read, what the ref said, what the code does, what changed), and its first line is `Status: complete`.
- Every hunk of `i1-vs-i2-code.diff` (apart from the I-2-only modules) is named in the ledger with the text it touches or the words "no text affected".
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/skills/iteration_plan -q` passes after the fixes (log `./artifacts/t15-test.log`).

## Task 16: Search for remaining size numbers, sync the project copies and run the full verification

Depends on: Task 12, Task 14, Task 15

Run the cap search over every tracked file of the branch (`git ls-files -z | xargs -0 grep -n -E "at most 127|127 lines|at most 60 lines|refs at most 60|command at most 100|at most 100 lines|MAX_SKILL_LINES|MAX_REF_LINES|MAX_LINES|size ceiling|size cap|size limit"`, saved as `./artifacts/t16-capsearch.log`). Remove or reword every hit that still states a size as a limit for the iteration planning skill (plan packages and builder notes of the I-1 build under `.dev/tasks/done/` and `.dev/brainstorms/` are frozen history that record how the mistake happened and stay; other skills' own real tests stay). Write `./artifacts/t16-hits.md` listing every hit that stays, with its path and the reason. Then run `make sync-dev`, `make verify-sync`, `make lint-architecture`, `uv run --with ruff==0.15.20 ruff check src/ tests/`, `uv run --with ruff==0.15.20 ruff format --check src/ tests/`, and `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/skills/test_iteration_plan_return_contract.py tests/skills/iteration_plan tests/hooks tests/docs tests/core tests/recommend -q`, plus the other protocol and command tests (`tests/skills tests/commands`). Save each log under `./artifacts/t16-*.log`. For each failure, rerun that test on the base commit in a scratch checkout of `origin/integration` and record whether it also fails there in `./artifacts/t16-failures.md`.

Acceptance criteria:
- `./artifacts/t16-hits.md` accounts for every hit of `./artifacts/t16-capsearch.log`, and no hit that stays states a size limit for this skill, its refs or its command.
- `make verify-sync` prints that all components are in sync, `make lint-architecture` has no error, and ruff check and format check pass (the logs are saved).
- Every failing test of the full run is named in `./artifacts/t16-failures.md` with whether it also fails on the base commit; no failure is left that the changes of this plan caused.
- `git status --short` shows no path under the project's `.claude` folder to be staged except `.claude/settings.json` (saved as `./artifacts/t16-status.log`).
