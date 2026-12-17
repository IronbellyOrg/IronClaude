---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildI2CRequest-20261215-062230
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Increment I-2c of the iteration planning skill: fix what the independent verification of I-2b found, the `~` run folder path and the task-id collision

Source: ./source.md
Goal: The reference tables of the skill state every condition the code enforces, each added condition is pinned by a test that fails when it is dropped, every ref has been read line by line against its code with the drifts fixed and listed, the driver names and expands the absolute run folder, two colliding task ids can never overwrite each other, and `E-ITER-USAGE` is in the error table.

## Constraints

- In the skill folder `src/superclaude/skills/sc-iteration-plan-protocol/` (written `S/` in this plan), Python code changes are allowed only in the tasks that say so (Task 1, Task 2). A drift between a ref and the code is fixed in the ref, never in the code. If the code is wrong against the design, the task stops and writes the question into `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2c.md`, and changes neither.
- No size number anywhere as a limit. A count appears only as a measured fact; the number of error codes is a product count and becomes 38 in Task 3.
- Do not edit a finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`. Do not touch the ClickUp skill or pull request 1326's branch. Never run a live GitHub or ClickUp write.
- Edit `src/` and the design files only; `.claude/` copies are made by `make sync-dev` and are never staged. The two design files `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` and `docs/designs/sc-iteration-plan.md` are patched in place by hand, one edit at a time, never re-copied.
- The ClickUp skill's tests import eight names from `tests/skills/test_iteration_plan_protocol.py`: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`. Each stays importable with the same meaning.
- Plain English and no wide dashes in every text written. Run Python only with `uv run`; ruff is pinned at 0.15.20 (`uv run --with ruff==0.15.20 ruff check src/ tests/`).
- Each rule-table condition added to a ref gets a test line in the protocol test that names the condition by a key phrase and has a paired negative that removes the phrase from a copy of the ref and fails, in the form of the existing `check_map_table` and `check_select_rules` checks and their `copy` fixture tests.

## Phase 1: Code fixes the brief allows

## Task 1: Expand a leading `~` in the run folder and print the absolute folder as `dir=`

In `S/scripts/lib/state.py`, `Run.__init__` (about line 80) sets `self.path = Path(path).resolve()`, so `--run ~/x` resolves under the current folder and gives `E-ITER-RUN-NOT-FOUND`, while `create_run` (about line 122) already expands the run root. Make `Run.__init__` expand a leading `~` (`os.path.expanduser`) before `resolve()`. In `S/scripts/iterplan.py`, `_main` (about lines 395 to 412) sets `kv.setdefault("run", run.id)` before `emit`; add `kv.setdefault("dir", str(run.path))` beside it so every verb that has a run prints the absolute run folder. The worker pointer's `run_dir` in `S/scripts/lib/workers.py` (about line 404) is already `str(run.path)` and must come out absolute. Do not change `src/superclaude/hooks/scripts/iterplan-worker-guard.sh`: the guard stays strict. Read the tests that compare a whole `ITERPLAN` output line (grep `ITERPLAN` under `tests/skills/iteration_plan/`) and update only what the new key breaks. Add tests under `tests/skills/iteration_plan/` (a file that already covers state or the driver) that fail without the change: `Run("~/x")` with `HOME` set to a temporary folder has `path` equal to the absolute folder under that home; a worker started with `--run ~/...` writes a pointer whose `run_dir` is absolute and starts with `/`; the output line of `intake` and of `status` holds `dir=` equal to the absolute run folder.

Acceptance criteria:
- `Run` built from a path that starts with `~` gives an absolute `path` under `HOME`, and a test in `tests/skills/iteration_plan/` fails when the `expanduser` call is removed.
- The `intake` line and the `status` line of a run print `dir=<absolute folder>` next to `run=<id>`, and a test pins both.
- A worker pointer written for a run opened with `--run ~/...` holds an absolute `run_dir`, pinned by a test.
- `src/superclaude/hooks/scripts/iterplan-worker-guard.sh` is unchanged (`git diff --stat` does not list it), and `uv run pytest tests/skills/iteration_plan tests/hooks/test_iterplan_worker_guard.py tests/hooks/test_iterplan_guard_lists.py -q` passes, with the output saved to `./artifacts/t1-test.log`.

## Task 2: Make `build_tasks` refuse a task id that two pairs would share

Facts to re-read first: the config loader already refuses two (feature, person) pairs whose joined id is the same (`S/scripts/lib/config.py` lines 429 to 439, error `E-ITER-CONFIG-INVALID`), the design says so, and `build_tasks` in `S/scripts/lib/workmap.py` (about line 304) stores `tasks[tid]` for each `(person, feature)` group with no check, so two colliding pairs would overwrite each other and drop a story. Its only caller is `build` (line 443), which collects `problems`. Keep the id format `<feature id>-<person id>` (it is the design's contract: D22, MAP-25, the refs and tests). Change `build_tasks` so a group whose id is already taken by another pair does not overwrite the first: the first pair keeps its task under the id, the second pair's task is not stored, and a problem naming both pairs is reported through the same path as the other `build` problems (add it to `build`'s `problems` list), so `build map` fails instead of dropping a story. Read `build`'s handling of `problems` and the shape `build_tasks` returns before editing, and keep every other caller and test working. Add a test in `tests/skills/iteration_plan/test_map.py` of the two colliding pairs (feature `a-b` with person `c`, and feature `a` with person `b-c`, both giving `a-b-c`) that checks the result holds exactly one task for `a-b-c` (the first pair's) together with a problem naming both pairs, and fails without the change, and, if no test in `tests/skills/iteration_plan/test_config.py` already refuses the same two pairs at the loader, add one. Do not invent a new id format; record in `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2c.md` (section "Open questions for the design owner") that the brief asked for an unambiguous join, that the loader makes the plain join unique for every config it accepts, and that the build kept the format and added detection.

Acceptance criteria:
- A call of `build_tasks` or `build` on data holding the two colliding pairs reports a problem naming both pairs, and the result holds exactly one task for the id, the first pair's, pinned by a new test in `tests/skills/iteration_plan/test_map.py` that fails on the code before this task.
- A test pins that the config loader refuses the same two pairs with `E-ITER-CONFIG-INVALID` (existing or new).
- `uv run pytest tests/skills/iteration_plan/test_map.py tests/skills/iteration_plan/test_config.py -q` passes, with the output saved to `./artifacts/t2-test.log`.
- The result file's open-question section names this decision.

## Task 3: Put `E-ITER-USAGE` in the error table and the data

The driver raises `E-ITER-USAGE` (`S/scripts/iterplan.py` lines 310, 370, 379 and 405) and `S/scripts/lib/closeout.py` line 42 lists it among the codes that print no result block, but it is in no table. Add an entry to `S/data/error-codes.json` (wave `any`, when "a usage error: an unknown verb, a missing or bad flag", effect "usage stop; no result block", exit 2), a matching row to the table under `## Error handling` in `S/SKILL.md` (cell for cell equal to the data, same order as the file), change "the 37 error codes" in the Files table row of `S/SKILL.md` to 38, change the count in `tests/skills/test_iteration_plan_protocol.py` (line 299, `len(codes) == 37`) to 38 with its message, and name `E-ITER-USAGE` in `S/refs/return-contract.md` where it lists the codes that print no block (read the file first; keep what it already says). Read `check_error_codes` and the tests that compare the two tables in both directions, and check that dropping the new row from `SKILL.md` or from the data fails them. Do not delete `E-ITER-ROUTE-MISSING` (raised nowhere): list it in the result file's open-question section. Design text with the count is changed in Task 16, not here.

Acceptance criteria:
- `S/data/error-codes.json` has 38 codes including `E-ITER-USAGE`, `S/SKILL.md` has 38 rows equal to the data, and `tests/skills/test_iteration_plan_protocol.py` asserts 38.
- A test (existing negative for a dropped row, or a new one for this code) fails when the `E-ITER-USAGE` row is dropped from `S/SKILL.md` or from the data.
- `S/refs/return-contract.md` names `E-ITER-USAGE` among the codes that print no result block, and `S/scripts/lib/closeout.py` is unchanged.
- The result file lists `E-ITER-ROUTE-MISSING` as raised nowhere and kept.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py -q` passes, output saved to `./artifacts/t3-test.log`.

## Phase 2: Rule tables written from the code

## Task 4: Complete MAP-13, MAP-23, MAP-25 and MAP-26 in `S/refs/map.md`

Read `map_13`, `map_23`, `map_25` and `map_26` in full in `S/scripts/lib/mapcheck.py` (about lines 270 to 285, 485 to 505, 520 to 560 and 580 to 637), and `is_candidate` in `S/scripts/lib/assignment.py` (line 117). Rewrite the four table rows of `S/refs/map.md` (rows MAP-13, MAP-23, MAP-25, MAP-26) so each states every condition the function raises, in plain words: MAP-13 adds that a light person must also fit the light profile (the owner is a candidate by `assignment.is_candidate`); MAP-23 adds that a ruling kind only the approver may record must have the approver as its author and carry the approver's quoted words; MAP-25 adds a task whose person has no story of their own, a task id that is not `<feature>-<person>`, a merge across people, and "the stories of the tasks are not the stories of the plan" (and anything else `map_25` raises that the row still leaves out); MAP-26 adds that a listed theme not moved by a `feature` ruling must carry the reason `listed`, a theme in `other` whose reason is neither `none` nor `approver-choice`, and anything else `map_26` raises. Add to `tests/skills/test_iteration_plan_protocol.py` a table of key phrases per check id (one phrase per added condition) checked by `check_map_table` or a new check called from it, with a paired negative test per check id that removes one phrase from a copy of `refs/map.md` and fails. Append a drift row for each correction to `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2c.md` (create it stub-first, first line `Status: incomplete`, with the heading and the columns ref, code read, what the ref said, what the code does, what changed; Task 10 continues it). Record any difference between a requirement and the code in DV15 later (Task 16 collects them from the ledger).

Acceptance criteria:
- Each of the four rows names every condition its function raises (read against the function line by line), and the conditions listed in `./source.md` item 1 for these rows are all present.
- The protocol test has one key phrase per added condition and one negative per check id that fails when the phrase is removed; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes, output saved to `./artifacts/t4-test.log`.
- `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2c.md` exists with a stub header and the rows of this task.

## Task 5: Correct selection rule 16 and the omissions of `S/refs/select.md`

Depends on: Task 4

Read `S/scripts/lib/selection.py` lines 200 to 300 (rules 15 and 16 and the loop around them) and the rule 5 code. In the rule 16 row of the table in `S/refs/select.md`, replace "one of its hard prerequisites is open and is out of the plan" with what the code does: a hard prerequisite that is a row of the selection, is out and is not closed puts the story out (a prerequisite that is not a selection row is skipped, and so is a closed one), with the same exception for an issue that is in as `owner-added` or `carried-over`. Check each N3 item for this file against the code before changing it: rule 5 ignores partners placed by rule 5 (read the `same-owner` handling), the wording "not set" where Status Backlog counts as unset (`S/scripts/lib/writeplan.py` line 409 and the sentence about the `move` ruling and values already set), and the ruling list near the end of the file, which omits `person`'s sibling rulings the code reads (read `S/data/vocabulary.json` `ruling_kinds`). Add key-phrase lines for each changed condition to the protocol test's selection check (`check_select_rules`) with a paired negative. Append the drift rows to `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2c.md`.

Acceptance criteria:
- The rule 16 row says a prerequisite counts only when it is a selection row that is out and not closed, matching `selection.py` lines 246 to 250.
- Every N3 item for `S/refs/select.md` is either corrected or recorded in the ledger as "checked, the ref was right" with the code line.
- The protocol test pins the rule 16 phrase and each other corrected condition with a failing negative; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes, output saved to `./artifacts/t5-test.log`.

## Task 6: Correct `S/refs/assign.md` (`person` rulings, built-in tags) and the "not set" wording of `S/refs/apply.md`

Depends on: Task 5

Read `S/data/vocabulary.json` (`ruling_kinds` and who may record each; lines about 39 to 46) and `S/scripts/lib/rulings.py` (`APPROVER_ONLY`). In `S/refs/assign.md` fix the sentence "Both are approver rulings" (the Rulings section near the end, and the `person-ruling` row of the seven-rule table near the start of the table) so `person` reads as the data says (approver, or the session with a cited source) and `theme-owner` as the data says; read `assignment.py` for the built-in light-profile exclusion tags (architecture-change, dependency, shared-scope, permission, owned-by-other) and make the sentence "any other tag a team declares" and the capability sentence near line 16 and 30 say exactly what the code does. In `S/refs/apply.md` line 9 area, make "not set" match `writeplan.py` line 409 (Status Backlog counts as not set where the code says so). Add key-phrase lines to the protocol test's `check_assign_rules` (or a new check called from the test module) with a paired negative for the `person` sentence and for the built-in tag list. Append the drift rows to the ledger.

Acceptance criteria:
- `S/refs/assign.md` states `person` as the data lists it and no longer calls both rulings approver rulings; the light-profile exclusion list matches `assignment.py`.
- `S/refs/apply.md` "not set" wording equals the code at `writeplan.py` line 409.
- A test line pins the `person` sentence and the tag list with failing negatives; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes, output saved to `./artifacts/t6-test.log`.

## Phase 3: How the run folder is found

## Task 7: State how `--resume` and `--status` find the run folder, and that the driver prints `dir=`

Depends on: Task 1

State only what the code shows. The default run root is `~/.local/state/superclaude/iteration-plan/runs` (`S/scripts/lib/config.py` line 21, `DEFAULT_RUN_ROOT`), used when the team file names no `run_root`; the run folder is `<run root>/<run-id>`; `--config` is refused with `--resume` (the command's usage-stop rule); and the driver prints the absolute folder as `dir=` on every verb with a run (Task 1). Edit these places, keeping the sentence that says no rule is stated for finding, from the run id alone, a run that was started with a team file whose `run_root` differs: the `--resume` and `--status` rows of the Inputs table and the `<run dir>` Term row in `S/SKILL.md` (about lines 28, 31 and 36), `S/refs/intake.md` (about line 20), the `--resume` and `--status` rows (about lines 36 and 40) of the Options table in `src/superclaude/commands/iteration-plan.md`, and the same two rows of the `/sc:iteration-plan` section of `docs/user-guide/commands.md` (read the section first; it carries Options and Examples). The `<run dir>` Term row must still be an absolute path with `~` expanded (the protocol test's `check_terms_defined` pins this). Add a test line in the protocol test that the default run root string appears in the Inputs or Term text of `S/SKILL.md`, and in the command test that it appears in the `--resume` row, each with a failing negative.

Acceptance criteria:
- The default run root, the folder form `<run root>/<run-id>`, the `--config` refusal with `--resume` and the `dir=` value appear in `S/SKILL.md`, `S/refs/intake.md`, the command Options rows and the user guide rows, with nothing the code does not show.
- Tests in `tests/skills/test_iteration_plan_protocol.py` and `tests/commands/test_iteration_plan_command.py` pin the default run root with failing negatives; both files pass, output saved to `./artifacts/t7-test.log`.
- `check_terms_defined` still passes and the command text still passes `tests/skills/test_worker_contract.py` and `tests/skills/test_turn_end_marker.py`.

## Phase 4: The assert that cannot fail, and wording

## Task 8: Make `check_skill_md` pin the project command path

In `tests/skills/test_iteration_plan_protocol.py`, `check_skill_md` ends (lines about 176 to 179) with an `assert` whose second condition (`".claude/commands/sc/iteration-plan.md" in text`) is a substring of the first (`"~/.claude/commands/sc/iteration-plan.md" in text`), so it can never fail. Read how `tests/commands/test_iteration_plan_command.py` pins the project path (lines about 100 to 102: it removes the installed path first, then looks for the project one) and do the same here: remove every occurrence of the installed path from the text, then assert the project path is still present. Add a test with the `copy` fixture that removes only the sentence that names the project path from the copy of `S/SKILL.md` and expects `check_skill_md` to fail.

Acceptance criteria:
- `check_skill_md` fails on a copy of `S/SKILL.md` from which the project command path was removed, and passes on the shipped file, pinned by a new test.
- The eight ClickUp names stay importable: `uv run python -c "from tests.skills.test_iteration_plan_protocol import DENY_BRANCHES, DENY_NAMES, LITERAL_PATTERNS, _files, _frontmatter, _rel, _section, _table_rows"` exits 0 from the repository root (use `uv run pytest --collect-only -q tests/skills/test_iteration_plan_protocol.py` if the import form needs the package path).
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes, output saved to `./artifacts/t8-test.log`.

## Task 9: Reword `quiet`, the "router" names and the comment, and complete the `argument-hint`

Depends on: Task 8

Three wording items. In `S/refs/cards.md` line 7 change "`quiet`, 90 seconds" to the data key: read `S/data/thresholds.json` and say `quiet_seconds` with its value. In `tests/skills/test_iteration_plan_protocol.py` change the section comment at line 130 ("layout and size") to say what the checkers do, and reword the docstring at line 525 and the test names and docstrings at lines about 808, 814 and 1027 that still say "router" so they say "the skill file" (a renamed test keeps one name that says what it checks; do not touch the eight ClickUp names). In `src/superclaude/commands/iteration-plan.md` the `argument-hint` (line 9) lists every flag of the Options table: add `--take-over`, `--amend-config` and `--refresh` in the same style as the Usage block (read lines 20 to 30 of the file). Add a check in `tests/commands/test_iteration_plan_command.py` that every flag in the Options table appears in the `argument-hint`, with a failing negative that removes one flag from a copy.

Acceptance criteria:
- `S/refs/cards.md` names `quiet_seconds` and the value in `S/data/thresholds.json`; no remaining "router" word in the three iteration-plan test files (`uv run` grep via the test or `grep -n router` shows none).
- The `argument-hint` holds all seven flags and a command test with a negative pins it.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py -q` passes, output saved to `./artifacts/t9-test.log`.

## Phase 5: The drift sweep

## Task 10: Read `S/refs/intake.md` and `S/refs/snapshot.md` against their code

Depends on: Task 7

Read every sentence and table cell of `S/refs/intake.md` against `S/scripts/lib/intake.py`, `S/scripts/lib/config.py` and the `intake` verb of `S/scripts/iterplan.py`, and of `S/refs/snapshot.md` against `S/scripts/lib/snapshot.py` and the `snapshot` verb of the driver. For each claim that states a condition, a number, a file name, an order, an error code, a flag or a default, find the code line that decides it. Fix every disagreement in the ref (never in the code). If the code is wrong against the design, stop and write the question into the result file. Append to `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2c.md` the ref, the code files and line ranges read, and one row per drift (what the ref said, what the code does, what changed) or "none found" with what was read. Where a changed sentence is a rule a test could pin, add a key-phrase line with a failing negative to the protocol test.

Acceptance criteria:
- The ledger has a section per ref with the code files and line ranges read and every drift or "none found" with evidence.
- Each corrected sentence matches the code line the ledger names (re-read after the edit).
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes after the edits, output saved to `./artifacts/t10-test.log`.

## Task 11: Read `S/refs/cards.md`, `S/refs/themes.md` and `S/refs/dependencies.md` against their code

Depends on: Task 10

Same method as Task 10. `S/refs/cards.md` against `S/scripts/lib/cards.py`, `S/scripts/lib/workers.py` and the `prepare cards` and `check cards` verbs of `S/scripts/iterplan.py` (including the worker loop section and the replacement-worker rule); `S/refs/themes.md` against `S/scripts/lib/themes.py`; `S/refs/dependencies.md` (every line, including the lines the kind table does not cover) against `S/scripts/lib/themes.py`, `S/scripts/lib/selection.py` (hard edge sources at about lines 353 to 383) and `S/scripts/lib/workmap.py`. Append the ledger sections and fix every drift in the refs; add a failing-negative test line where a changed sentence is a pinnable rule.

Acceptance criteria:
- The ledger has a section for each of the three refs with code ranges read and every drift or "none found".
- Each corrected sentence matches the cited code line after a re-read.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes, output saved to `./artifacts/t11-test.log`.

## Task 12: Read `S/refs/links.md` and `S/refs/review.md` against their code

Depends on: Task 11

Same method. `S/refs/links.md` against `S/scripts/lib/links.py` and the wave 4 verbs of `S/scripts/iterplan.py` (candidate pairs, slices, link report stubs, the `no-pairs` outcome); `S/refs/review.md` against `S/scripts/lib/review.py`, `S/scripts/lib/qa.py`, `S/data/qa-reads.json` and the review verbs of the driver (rounds, the cap of three, ledger statuses, the fix map). Append the ledger sections and fix every drift in the refs; add a failing-negative test line where pinnable.

Acceptance criteria:
- The ledger has a section for each of the two refs with code ranges read and every drift or "none found".
- Each corrected sentence matches the cited code line after a re-read.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes, output saved to `./artifacts/t12-test.log`.

## Task 13: Read `S/refs/approve.md` and `S/refs/apply.md` against their code

Depends on: Task 12

Same method. `S/refs/approve.md` against `S/scripts/lib/live.py`, `S/scripts/lib/writeplan.py`, `S/scripts/lib/brief.py` and `S/scripts/lib/rulings.py` and the `live`, `build approval`, `ruling approve` verbs of `S/scripts/iterplan.py` (row kinds, pipeline and status mappings, the conditions that keep a story out, the approval line, the plan hash); `S/refs/apply.md` (every line, not only the two reworded bullets) against `S/scripts/lib/apply.py`, `S/scripts/lib/journal.py` and `S/scripts/lib/readycheck.py` (journal states, count rule, the order of writes, ready-check). Do not put the text of the Approved write into `approve.md`. Append the ledger sections and fix every drift in the refs; add a failing-negative test line where pinnable.

Acceptance criteria:
- The ledger has a section for each of the two refs with code ranges read and every drift or "none found".
- Each corrected sentence matches the cited code line after a re-read, and `approve.md` still holds no text of the Approved write (`tests/skills/test_iteration_plan_protocol.py` passes).
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/iteration_plan -q` passes, output saved to `./artifacts/t13-test.log`.

## Task 14: Read `S/refs/publish.md`, `S/refs/handoffs.md`, `S/refs/refresh.md`, `S/refs/return-contract.md` and the code-behaviour sentences of `S/SKILL.md` against their code

Depends on: Task 13

Same method. The three scaffolding refs against `S/scripts/iterplan.py` (the `not_built` path and `NOT_BUILT_WAVE`) and `S/scripts/lib/state.py` (`UNBUILT_LINE`, `UNBUILT_WAVES`); `S/refs/return-contract.md` against `S/scripts/lib/closeout.py` (the nine keys, `outcome` words, which codes print no block) and `S/templates/build/result.md`; in `S/SKILL.md` the sentences that state a code behaviour: the Rules section (the exit codes, the worker rules, stub-first, ruling rules), the Waves table "Ends when" cells against the `ends_<wave>` functions of `S/scripts/lib/state.py`, the four waits against the verbs that print `DECISION NEEDED:`, and the exit-code legend. Append the ledger sections and fix every drift in the refs and the skill file; add a failing-negative test line where pinnable.

Acceptance criteria:
- The ledger has a section for each of the four refs and one for the `S/SKILL.md` sentences, each with code ranges read and every drift or "none found".
- Each corrected sentence matches the cited code line after a re-read.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py tests/skills/test_turn_end_marker.py -q` passes, output saved to `./artifacts/t14-test.log`.

## Task 15: Re-read the rest of `S/refs/map.md`, `S/refs/select.md` and `S/refs/assign.md` against their code

Depends on: Task 14

The verifier compared selection rules 1 to 15 and 22 of 26 map rows and found them equal; this task reads every other sentence of the three refs (the text above and below the tables: the verbs, what the map holds, the lane order and story order sentences, write intents, "Rulings that change it", "Ends when", "Stops", the candidate and light-profile sections, the theme owner proposal, the split-story text) against `S/scripts/lib/workmap.py`, `S/scripts/lib/mapcheck.py`, `S/scripts/lib/selection.py`, `S/scripts/lib/assignment.py` and `S/scripts/lib/rulings.py`, and the remaining table rows once more where Tasks 4 to 6 did not touch them. Append the ledger sections and fix every drift in the refs; add a failing-negative test line where pinnable. At the end set the ledger's first line to `Status: complete` and add a closing summary: the list of refs and code files checked and the count of drifts found per ref (a measured count, not a limit).

Acceptance criteria:
- The ledger covers all sixteen refs and the `S/SKILL.md` sentences, each with code ranges read, and ends with the summary and `Status: complete`.
- Each corrected sentence matches the cited code line after a re-read.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/iteration_plan -q` passes, output saved to `./artifacts/t15-test.log`.

## Phase 6: Design

## Task 16: Patch the design in place: DV15 table row, section 14 test description, wording items, new differences, counts and the task-id text

Depends on: Task 15

Patch `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` and `docs/designs/sc-iteration-plan.md` with the same edits, one edit at a time (the second file's line numbers are two lower for the DV rows; re-read each line first). Make the DV15 row of the departures table list the same selection rules as the DV15 paragraph (4, 7, 9, 10 and 13). In the section 14 description of the protocol test add `check_loop_pointers`, `check_terms_defined` and `check_copied_values` and every other check of the protocol test the description still omits after this increment (read the check list of the file). Fix N6: DV14 ends with the pointer the spec asked for and not "(the rule below)"; DV15 lists rule 7 once per difference and in order; the question 12 text points to a title that exists; the risk row loses the standing duty the spec did not ask for (read each line at about lines 78, 79, 1072 and 1206 of the spec file). Add to DV15 every difference between a requirement and the code that the drift ledger records. Change every statement that this skill has 37 error codes to 38 (read each hit of the number near lines 147, 578, 845 and 921 of the shipped copy) and name `E-ITER-USAGE`. Add to the config and MAP-25 text (about lines 248 and 479 of the shipped copy) that the map build also refuses a task id two pairs would share, and add the `dir=` value of Task 1 where the design states what a verb prints (read section 12 and the run-folder text first).

Acceptance criteria:
- The two design files carry identical text for each edited paragraph and row (compare the changed hunks with `diff` on the extracted lines), and the DV15 row equals the paragraph's rule list.
- No statement of 37 codes remains for this skill in either design file, and `E-ITER-USAGE` is named.
- The new sentences about the task-id refusal and `dir=` are in both files.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py -q` passes after the edit, output saved to `./artifacts/t16-test.log`.

## Phase 7: Sync and result

## Task 17: Sync the copies, run the full verification and fill the result file

Depends on: Task 16

Run `make sync-dev` then `make verify-sync` (save the output to `./artifacts/t17-sync.log`), `make lint-architecture` (record the warnings, compare with the five known warnings of the base head), `uv run --with ruff==0.15.20 ruff check src/ tests/` and `uv run --with ruff==0.15.20 ruff format --check src/ tests/` (`./artifacts/t17-lint.log`), and the full set `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/skills/test_iteration_plan_return_contract.py tests/skills/iteration_plan tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/hooks/test_iterplan_guard_lists.py tests/hooks/test_iterplan_worker_guard.py tests/cli/test_install_hooks.py -q` (`./artifacts/t17-full.log`), plus the import check of the eight ClickUp names. Fix any failure the work caused. Then fill every section of `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2c.md` (replace each placeholder; no placeholder text left): plan path, branch and head, what changed per brief item 1 to 9, the drift-sweep list and the drifts found (a pointer to `drift-sweep-i2c.md` and its summary), test and lint output, deviations with reasons (the `dir=` addition, the task-id decision), what is not verified, the open questions (`E-ITER-ROUTE-MISSING`, the task-id format, any requirement versus code question). Confirm no path under `.claude/` is staged (`git diff --cached --name-only`).

Acceptance criteria:
- `make verify-sync` prints "All components in sync", ruff check and format check pass at 0.15.20, and the full test set passes with no failure, with each log saved under `./artifacts/`.
- The result file has no placeholder text or TODO and every section is filled.
- `git diff --cached --name-only` and `git status --short` list no path under `.claude/`.
