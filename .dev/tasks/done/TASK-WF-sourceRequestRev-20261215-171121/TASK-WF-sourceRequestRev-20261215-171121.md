---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-sourceRequestRev-20261215-171121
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
- Local copies of the audit and the builder evidence are in `.dev/brainstorms/20261215-pr1326-strip/evidence/`: `audit-result.md` (section 4 is the change list), `revised-design.md`, `result-build-i2b.md`, `result-build-i2c.md`, `drift-sweep-i2c.md`, `verification-planning.md` and `verification-planning-2.md`. Each task below names the evidence file it reads. No task reads a file outside the repo.
- Bring nothing that exists only on I-2: the board write (`apply`, `ready-check`, wave 11), their text in refs, the tests `test_apply.py`, `test_approved_guard.py`, `test_ready_check.py`, `test_wave_11_end.py`, and any error code or data cell that only I-2 has. Where a patch table names such a thing, write what this branch has instead.
- No size number may be written as a limit, a cap, a ceiling or a budget for a file anywhere. A number may appear only as a measured fact. The words `ceiling` and `budget` stay where they name real rules (the light-profile share ceiling, the worker turn budget).
- Every report or ledger file a task writes is created stub-first (header and section skeleton, then filled section by section).
- Plain English, no em dashes. Use `uv run` for every Python command. The ruff version is pinned to `0.15.20` (`uv run --with ruff==0.15.20 ruff ...`).
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` must stay importable from `tests/skills/test_iteration_plan_protocol.py` with the same meaning.
- The design page `docs/designs/sc-iteration-plan.md` is patched in place, never re-copied from another file.
- Tests that go red on purpose between tasks: `tests/skills/test_iteration_plan_protocol.py` asserts 37 codes (line 259) and reads the two refs Task 4 deletes, and `tests/commands/test_iteration_plan_command.py` lists its sections exactly (`SECTIONS`, line 19). Both stay red from Task 3 and Task 11 until Task 17 and Task 18 rewrite them; every acceptance criterion before those tasks therefore runs only the test files it names. The other test files stay green after every task.
- Ref text is written from this branch's code, never copied. The patch supplies structure and wording to start from, but every table row and every sentence of every ref (and the code-behaviour sentences and the error table of `SKILL.md`) is written or re-written from the whole function it names, and the writer notes the code lines read in the task's reads file. `.dev/brainstorms/20261215-pr1326-strip/evidence/verification-planning-2.md` (tables B and U) lists wrong or incomplete cells that an independent read found in the later branch's refs; each item there is a hypothesis to check against THIS branch's code (its line numbers are I-2 lines), and a hit is fixed in the text, never in the code.
- Independent read loop (Tasks 13 to 16). For each ref a fresh `reflect-reviewer` agent that did not write the text (one agent per ref per round, started with the Agent tool, read-only) is given the ref path and the code files and functions it names, and is told to read every table row, cell and sentence against the whole function and list each disagreement: a condition, outcome, code, wave, exit or refusal the code has that the text omits or misstates, or a statement the code contradicts. It grades each as `matters` (changes a condition, outcome or code a person or script acts on) or `note` (wording only); the reader's own grades map to these: Blocking and Medium are `matters`, Note is `note`. The raw reply of every reader is saved under `./artifacts/`, one file per ref per read, named `t<task number>-<ref>-read<n>.md`. The writer fixes every `matters` item in the text and a new fresh reader reads again; the loop stops at a read with no `matters` item or after 3 reads of that ref, and what is left is written down. The count of `matters` items and of notes of each read is recorded per ref in `.dev/brainstorms/20261215-pr1326-strip/drift-sweep.md`. A reviewer is never told the previous counts.
- Stop rule of the read loop (B2). When a read shows the code itself is wrong against the design, keep the code, record the conflict as a question for the design owner in the ledger (`## Questions for the design owner`) and in the task's result, mark that item `stopped`, and never write text that says the violation is correct. A change of an `exit` cell of `<skill>/data/error-codes.json` to or from 5, or of the `when` or `effect` of a code whose exit is 5, is a behaviour change (the driver builds its wait list and its `DECISION NEEDED:` line from those cells in `closeout.py`) and goes to that questions section instead of being made.
- No live GitHub or ClickUp write. Do not touch the ClickUp skill, the I-2 branch or any finished plan package under `.dev/tasks/done/`.

## Phase 1: Code fixes of I-2c that touch I-1 code

## Task 1: Expand a leading `~` of the run folder path in the driver and print `dir=`

Edit `<skill>/scripts/lib/state.py` so `Run.__init__` (line 79; `create_run` at line 118 and `open_run` at line 108 both instantiate it) sets `self.path` from `os.path.expanduser(str(path))` before `.resolve()`, with a one-line comment that the worker guard refuses a path starting with `~`. In `<skill>/scripts/iterplan.py` add `dir` (the absolute run folder, `str(run.path)`) to the key-value line of every verb that has a run (the `kv.setdefault("run", run.id)` site in `_main` at line 412) and to the `status` verb's `kv` (in `_status`, next to `"run": run.id`). The patch hunks for these two files are in `.dev/brainstorms/20261215-pr1326-strip/i2b-i2c-skill.patch`; keep the worker guard (`src/superclaude/hooks/scripts/iterplan-worker-guard.sh`, refusal `tilde-path`) strict and unchanged. Add the I-2c tests from the patch: `tests/skills/iteration_plan/test_state.py` (a run opened with a `~` path gets an absolute `path` and the id of the folder name), `tests/skills/iteration_plan/test_driver.py` (a run started with a `~` run path works and the status line carries `dir=<absolute path>`), `tests/skills/iteration_plan/test_worker_preflight.py` (a tilde run path gives an absolute `run_dir`) and the `dir=` assert on the intake line in `tests/skills/iteration_plan/test_intake.py` (patch hunk for that file). Check each test hunk runs against this branch's helpers.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_plan/test_state.py tests/skills/iteration_plan/test_driver.py tests/skills/iteration_plan/test_worker_preflight.py tests/skills/iteration_plan/test_intake.py -q` passes, log saved as `./artifacts/t1-test.log`, and `uv run pytest tests/skills/iteration_plan tests/hooks/test_iterplan_worker_guard.py -q` passes (log `./artifacts/t1-full.log`).
- Each new test fails when the `expanduser` call in `state.py` (or, for the `dir=` asserts, the `dir` key lines in `iterplan.py`) is reverted, shown by a run with the change reverted in a scratch copy of the file and recorded in `./artifacts/t1-negative.log`.
- `Run.path` is absolute for a `~` input, so `create_run` and `open_run` callers inherit it, and `git diff --stat` shows no change to `src/superclaude/hooks/scripts/iterplan-worker-guard.sh`.
- Start state: none, launch path unchanged: src/superclaude/commands/iteration-plan.md:56

## Task 2: Keep task ids unique when feature or person ids contain hyphens

Edit `build_tasks` in `<skill>/scripts/lib/workmap.py` (defined at line 293; its only caller is `build`, which calls it at line 524) to take an optional `problems` list. When the task id `f"{feature}-{person}"` is already in `tasks`, it adds a problem naming both (feature, person) pairs and skips the second pair instead of storing it over the first; `build` passes its own `problems` list so `build map` fails. The exact hunk is in `.dev/brainstorms/20261215-pr1326-strip/i2b-i2c-skill.patch` (file `workmap.py`). Add the test `test_two_pairs_that_join_to_one_task_id_never_overwrite_each_other` (people `c`, `b-c`, `lou`; features `a-b` and `a`) to `tests/skills/iteration_plan/test_map.py`, taking the I-2c test from the patch and adapting it to this branch's map fixtures.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_plan/test_map.py -q` passes, log saved as `./artifacts/t2-test.log`.
- The new test fails when the `if tid in tasks:` block is removed (negative run recorded in `./artifacts/t2-negative.log`).
- `build` in `workmap.py` is the only caller changed, and it still returns the same task ids for configs without a collision (the existing `test_map.py` cases still pass).

## Task 3: Add the `E-ITER-USAGE` record to the error data

Edit `<skill>/data/error-codes.json`: add one record for `E-ITER-USAGE` (wave `any`, exit 2, a usage stop that prints no result block), written like the neighbouring records; the driver raises it at `<skill>/scripts/iterplan.py` lines 310, 370, 379 and 405 and `<skill>/scripts/lib/closeout.py:31` already lists it in `NO_BLOCK`. Take only that record from the patch's hunk for this file. The same hunk also changes the `E-ITER-CYCLE` wave cell and the `E-ITER-REVIEW-CAP` cell, which are not part of this task: leave every other cell as it is on this branch (the independent read of Task 16 decides any other cell from this branch's code). Record in `./artifacts/t3-codes.md` (created stub-first) the list of codes before and after and the new total.

Acceptance criteria:
- `git diff <skill>/data/error-codes.json` shows exactly one added record, the one for `E-ITER-USAGE`, and no changed or removed line (output saved as `./artifacts/t3-diff.log`).
- `<skill>/data/error-codes.json` parses as JSON (`uv run python -c "import json,sys; d=json.load(open(sys.argv[1])); print(len(d.get('codes', d)))" <skill>/data/error-codes.json`, output in `./artifacts/t3-codes.md`), and the new total is one more than before.
- `uv run pytest tests/skills/iteration_plan tests/skills/test_iteration_plan_return_contract.py -q` passes (log `./artifacts/t3-test.log`); `tests/skills/test_iteration_plan_protocol.py` is not run here because it asserts 37 codes at line 259 and stays red until Task 17.

## Phase 2: SKILL.md in the exemplar shape

## Task 4: Rewrite `SKILL.md` and remove `refs/files.md` and `refs/errors.md`

Depends on: Task 1, Task 3

Reads: `.dev/brainstorms/20261215-pr1326-strip/evidence/audit-result.md` section 4, items 1 to 3, and `.dev/brainstorms/20261215-pr1326-strip/evidence/result-build-i2b.md`.

Start from the patch's `SKILL.md` hunks (`git apply --3way --include=src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md .dev/brainstorms/20261215-pr1326-strip/i2b-i2c-skill.patch`) and resolve the conflicts to the shape: title and a purpose paragraph that keeps the sentence naming the command in both places (`~/.claude/commands/sc/iteration-plan.md` and the project `.claude/commands/sc/iteration-plan.md`); `## Inputs` (a table of the command forms of THIS branch with the first driver call and the ref holding the detail, then a `Term | Meaning` table for `<run dir>` (an absolute path with `~` expanded, which the driver now does), `<run-id>`, `--session <id>` and `<checkout>`, and the `--resume` and `--status` rows saying how the run folder is found: `<run root>/<run-id>`, the default run root `~/.local/state/superclaude/iteration-plan/runs` from `DEFAULT_RUN_ROOT` in `<skill>/scripts/lib/config.py`, `--config` refused with `--resume`, and every built verb with a run prints `dir=<absolute path>`); `## Rules` with the spawn call form and the retry rule; `## Files of this skill` (a table of every file of the folder as it is after this task, grouped rows allowed); `## Waves`; `## The four waits`; `## Return contract` (renamed from the result block heading); `## Error handling` (the exit-code legend and one row per code of `<skill>/data/error-codes.json`, five cells `Code | Wave | When | Effect | Exit`, cell for cell equal to the data file, including `E-ITER-USAGE`); `## Will Do`; `## Will Not Do`. Write what THIS branch has: waves 8, 11 and 12 and the refresh are declared and not built here, and the board write does not exist. Delete `<skill>/refs/files.md` and `<skill>/refs/errors.md` with `git rm` (their content now lives in `SKILL.md`), and remove the two stale local copies of those refs in the project's `.claude` folder (the `files.md` and `errors.md` under that folder's copy of this skill's refs, found with `git status --ignored`) with plain `rm` so `make verify-sync` can pass; these two are never staged.

Acceptance criteria:
- `SKILL.md` has the headings `## Inputs`, `## Rules`, `## Files of this skill`, `## Waves`, `## The four waits`, `## Return contract`, `## Error handling`, `## Will Do` and `## Will Not Do`, each as a whole line, and no heading `## Error codes` or `## Result block` (`grep -n "^## " <skill>/SKILL.md` saved as `./artifacts/t4-headings.log`).
- The `## Files of this skill` table lists exactly the files of the skill folder after the deletions (`git ls-files <skill>/ | sort` against the table paths, saved as `./artifacts/t4-files.log`), and `refs/files.md` and `refs/errors.md` do not exist.
- The `## Error handling` table has one row per code of `<skill>/data/error-codes.json` and its cells equal the data file's cells (a comparison script run with `uv run python` over both, output in `./artifacts/t4-errors.log`, reports no difference).
- `grep -n -E "iteration_moves|GUARD_SHA256|apply --approved|ready-check|wave 11|Wave 11" <skill>/SKILL.md` has no hit outside these allowed ones: error-table rows whose cells equal this branch's data file (its `apply --approved` text at data line 189 and its `ready-check` text at data line 258), the wave-table row for wave 11 saying "not built in this version", and the sentence saying the board write is not built; the hit list is saved as `./artifacts/t4-i2only.log`.
- `grep -n -i -E "router|127|60 lines|100 lines" <skill>/SKILL.md` finds no size limit and no use of the word "router" for the file.
- Start state: none, launch path unchanged: src/superclaude/commands/iteration-plan.md:56

## Phase 3: Refs that carry no rule table

## Task 5: Align the shared-loop refs `cards.md`, `themes.md`, `links.md` and `review.md`

Depends on: Task 4

Reads: `.dev/brainstorms/20261215-pr1326-strip/evidence/drift-sweep-i2c.md` (the sections for these four refs).

Apply the patch's hunks for `<skill>/refs/cards.md`, `<skill>/refs/themes.md`, `<skill>/refs/links.md` and `<skill>/refs/review.md` (apply each with `--include`), then read each changed sentence against this branch's code in `<skill>/scripts/lib/cards.py`, `themes.py`, `links.py`, `review.py`, `workers.py` and `scripts/iterplan.py`. The result: the spawn call form lives only in `SKILL.md`, `cards.md` holds the one pointer to `templates/prompts/prompt-card.md` for the card fields and a wave-neutral heading for the end-check and replacement steps (written with `--wave <n>`), the pointers at the top of `themes.md`, `links.md` and `review.md` name that heading, and the overwrite sentence says what the install hash covers on this branch. This branch checks the guard script's sha256 in the preflight (`GUARD_SHA256` at `<skill>/scripts/lib/workers.py:41`, compared at line 170), which I-2 does not; the ref text about the guard and the install hash must say so.

Acceptance criteria:
- Each pointer in `themes.md`, `links.md` and `review.md` names a heading that exists in `cards.md` (the heading text and the three `grep -n` results are saved as `./artifacts/t5-pointers.log`).
- `grep -n -i -E "sha256|hash" <skill>/refs/cards.md` shows a sentence that names the guard script hash check, and `grep -n GUARD_SHA256 <skill>/scripts/lib/workers.py` shows lines 41 and 170 (both outputs saved as `./artifacts/t5-guardhash.log`).
- `grep -n -E "REQ [0-9]|\bDV[0-9]+\b|\bD[0-9]{2}\b|design section" <skill>/refs/cards.md <skill>/refs/themes.md <skill>/refs/links.md <skill>/refs/review.md` finds nothing (saved as `./artifacts/t5-citations.log`).
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t5-test.log`).

## Task 6: Align `intake.md`, `snapshot.md`, `publish.md`, `handoffs.md`, `refresh.md`, `return-contract.md` and the scaffold `apply.md`

Depends on: Task 1, Task 4

Reads: `.dev/brainstorms/20261215-pr1326-strip/evidence/drift-sweep-i2c.md` (the sections for these seven refs).

Apply the patch's hunks for these seven refs under `<skill>/refs/` (each with `--include`), resolving the conflicts in `apply.md` and `return-contract.md`: `apply.md` is a scaffold on this branch (wave 11 is not built), so keep its scaffold body and only remove or reword text that cites a requirements file or an I-2-only behaviour; `return-contract.md` must list only the stops that print no result block on THIS branch and name `E-ITER-USAGE` among them. In `intake.md` write how the run folder is found for `--resume` and `--status` as in Task 4. Read each changed sentence of `intake.md` against `<skill>/scripts/lib/intake.py` and `scripts/iterplan.py`, of `snapshot.md` against `scripts/lib/snapshot.py` (this branch's version), of `publish.md`, `handoffs.md` and `refresh.md` against their scaffold behaviour in `iterplan.py` (the "not built in this version" reply), and of `return-contract.md` against `scripts/lib/closeout.py` and `scripts/lib/planrecord.py`. Record in `./artifacts/t6-reads.md` (created stub-first) one line per ref: the code read and any change.

Acceptance criteria:
- `refs/apply.md`, `refs/publish.md`, `refs/handoffs.md` and `refs/refresh.md` still say their wave is not built in this version (`grep -n -i "not built" <skill>/refs/apply.md <skill>/refs/publish.md <skill>/refs/handoffs.md <skill>/refs/refresh.md` shows a hit in each, saved as `./artifacts/t6-notbuilt.log`), and `grep -n -i -E "ready-check|apply --approved|board write" <skill>/refs/apply.md <skill>/refs/publish.md <skill>/refs/handoffs.md <skill>/refs/refresh.md` hits only sentences that say the write is not built.
- `refs/return-contract.md` names `E-ITER-USAGE`, and every `E-ITER-` code it names exists in `<skill>/data/error-codes.json` (grep output compared with the data file, saved as `./artifacts/t6-codes.log`).
- `./artifacts/t6-reads.md` has one line for each of the seven refs, and `grep -n -E "REQ [0-9]|\bDV[0-9]+\b|\bD[0-9]{2}\b|design section" <skill>/refs/intake.md <skill>/refs/snapshot.md <skill>/refs/publish.md <skill>/refs/handoffs.md <skill>/refs/refresh.md <skill>/refs/return-contract.md <skill>/refs/apply.md` finds nothing.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t6-test.log`).

## Phase 4: Rule tables written from this branch's code

## Task 7: Write the selection-rule table of `refs/select.md` from `selection.py`

Depends on: Task 4

Reads: `.dev/brainstorms/20261215-pr1326-strip/evidence/audit-result.md` section 4, item 4, and `evidence/revised-design.md` section 2.3 (the `select.md` row).

Apply the patch's hunk for `<skill>/refs/select.md` (it conflicts; resolve by hand). Then rewrite the numbered table of selection rules so it states the rules of `<skill>/scripts/lib/selection.py` as THIS branch has them: read the whole rules function (the trailing `# n` markers of rules 1 to 16, for example line 143 for rule 1 and line 232 for rule 16, and the `select_reasons_in` and `select_reasons_out` words in `<skill>/data/vocabulary.json`) and write for each rule its number, its condition (including every exception and the ruling kinds it reads) and its reason words in backticks. This branch differs from the patch's author's code: it has the live overlay (`_overlay_live`, `live_delta`, `_snapshot_values`, which lay `live/plan-facts.tsv` over the snapshot before the rules run), and it has no `iteration_moves`. Describe the overlay in the ref's text on how the rules read their input, and describe rule 3 and rule 4 as this code does. Remove the sentence saying the ref does not restate the rules. Record in `./artifacts/t7-reads.md` (created stub-first) the code ranges read, every place where the patch's table said something this code does not, and a section `Requirements versus code` listing each difference between `merged-requirements.md`'s selection rules (read from `.dev/brainstorms/20261215-pr1326-strip/evidence/revised-design.md` section 1.2, rule 4, rule 7, rule 13) and this code, for the design page of Task 12.

Acceptance criteria:
- The rule numbers in `refs/select.md` are 1 to 16 in order and equal the `# n` markers of the rules in `selection.py` (checked by a script run with `uv run python`, output in `./artifacts/t7-rules.log`).
- The backticked words of the Result cells equal the union of `select_reasons_in` and `select_reasons_out` of `<skill>/data/vocabulary.json`, in both directions (same script, same log).
- `grep -n -i -E "plan-facts|live" <skill>/refs/select.md` shows the paragraph on the live overlay, and `grep -c iteration_moves <skill>/refs/select.md` prints 0 (both saved as `./artifacts/t7-overlay.log`).

## Task 8: Write the work-map check table of `refs/map.md` from `mapcheck.py`

Depends on: Task 2, Task 4

Reads: `.dev/brainstorms/20261215-pr1326-strip/evidence/verification-planning.md` (the findings on `map.md`) and `evidence/result-build-i2c.md` (item 1).

Apply the patch's hunk for `<skill>/refs/map.md` (it conflicts; resolve by hand). Write a two-column table `MAP check | What it checks` for every `map_<n>` of `<skill>/scripts/lib/mapcheck.py` as this branch has them (read each body; the check count is the bound of the range that builds `CHECKS`, line 623), with every condition the body enforces, for example MAP-2 (this branch reads the selection rows' `owner-added` reason), MAP-12, MAP-13 (the light-profile condition through `assignment.is_candidate`), MAP-22 (a whole-name match), MAP-23 (the author must be the approver), MAP-25 and MAP-26. Also describe the story order in a lane (`lanes_for` at `<skill>/scripts/lib/workmap.py:133` and `sort_tuple` at line 103), the cross-owner dependency cycle check that this branch's `build` runs when no other problem was found (lines 463 to 480), and which wave raises `E-ITER-CYCLE` (only `<skill>/scripts/lib/themes.py:303`, wave 3; the wave-7 cycle failure prints a message with no code). The sentence "This version writes none of them" is true on this branch (it writes nothing to the board): keep that fact and make sure the text does not say what the write intents of a later version do as if built. State plainly that `E-ITER-ROUTE-MISSING` is raised by no script, if grep of `<skill>/scripts` confirms it. Record in `./artifacts/t8-reads.md` (created stub-first) each check body read, any difference from the patch's table, and a section `Requirements versus code` for MAP-12, MAP-25 and MAP-26 and the lane order, for the design page of Task 12.

Acceptance criteria:
- The ids in the table are `MAP-1` to `MAP-<n>` and equal the `def map_<n>(` definitions of `mapcheck.py` in both directions (script output in `./artifacts/t8-ids.log`).
- `./artifacts/t8-reads.md` lists, next to the rows of MAP-2, MAP-12, MAP-13, MAP-22, MAP-23, MAP-25 and MAP-26, the failure conditions their function in this branch's `mapcheck.py` has, and each condition appears in the row's text (checked row by row and noted in the same file).
- `grep -n -i -E "cycle" <skill>/refs/map.md` shows the cross-owner cycle check, and `grep -n "E-ITER-ROUTE-MISSING" <skill>/refs/map.md` shows the sentence that no script raises it (saved as `./artifacts/t8-cycle.log`).

## Task 9: Write the assign and split rules of `refs/assign.md` from `assignment.py`

Depends on: Task 4

Reads: `.dev/brainstorms/20261215-pr1326-strip/evidence/audit-result.md` section 4, item 5, and `evidence/drift-sweep-i2c.md` (the `assign.md` section).

Apply the patch's hunk for `<skill>/refs/assign.md` (it applies cleanly; still read it). Check every sentence against `<skill>/scripts/lib/assignment.py` here: the assign rules in order (the slugs, in backticks, are literals in `assignment.py` and are also listed under `assign_rules` in `<skill>/data/vocabulary.json`; rule 7 moves rule-6 stories to a light person, whole themes first, smallest first, up to the ceiling), the candidate filter, the light profile, the ceiling, the theme-owner proposal basis (`person` is read as the approver or the cited source per `<skill>/data/vocabulary.json`), and the split rules in their own table (`split_rules` in the same data file). Correct any difference in the text, never in the code. Record in `./artifacts/t9-reads.md` (created stub-first) the code ranges read and the corrections.

Acceptance criteria:
- The assign slugs in the ref equal the slugs written in `assignment.py` (read by a script run with `uv run python` that finds the slug literals of the assign functions) and equal the `assign_rules` list of `<skill>/data/vocabulary.json`; the split table's slugs equal the split slug literals of `assignment.py` and the `split_rules` list; every comparison is in both directions, output in `./artifacts/t9-slugs.log`.
- The rule 7 row of `refs/assign.md` states, as the rule 7 function in `<skill>/scripts/lib/assignment.py` does, that it moves rule-6 stories to a light person, whole themes first, smallest first, up to the ceiling (the grep or script output on both files is saved as `./artifacts/t9-rule7.log`).

## Task 10: Write the hard-edge sources of `refs/dependencies.md` and the write-plan rules of `refs/approve.md`

Depends on: Task 4

Reads: `.dev/brainstorms/20261215-pr1326-strip/evidence/audit-result.md` section 4, item 5, and `evidence/result-build-i2c.md` (item 6, the `approve.md` and `dependencies.md` rows).

Apply the patch's hunks for `<skill>/refs/dependencies.md` (applies cleanly) and `<skill>/refs/approve.md` (conflicts; resolve by hand). For `dependencies.md` read the hard-edge code in `<skill>/scripts/lib/selection.py` (find it with `grep -n -i "hard" <skill>/scripts/lib/selection.py`), `<skill>/scripts/lib/themes.py` and `<skill>/scripts/lib/links.py` and write the sources of hard edges and what each edge kind does (only hard edges put a story out; a `completion` link only adds a note at wave 7), as this branch's code does. For `approve.md` read `<skill>/scripts/lib/writeplan.py`, `<skill>/scripts/lib/brief.py` and `<skill>/scripts/lib/rulings.py` here and describe the write plan in words only: route, Pipeline level, Status word, write or re-read or left-alone, and the conditions that keep an `approved` row from being planned; this branch writes nothing to GitHub, so say that an approval records the go and changes no board, and keep every line free of git or gh write wording that the worker-contract scan rejects (never the text of an Approved write). Where `approve.md` copies a literal value from `<skill>/data/release-pieces.json` (route, Pipeline level, Status word), that value must be in this branch's JSON. Record in `./artifacts/t10-reads.md` (created stub-first) the code ranges read and the corrections.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes with these two refs in place (log `./artifacts/t10-test.log`).
- Every literal route, Pipeline level and Status word in `approve.md` is found in `<skill>/data/release-pieces.json` (grep output in `./artifacts/t10-values.log`).
- `<skill>/refs/dependencies.md` has one row for each hard-edge site of `<skill>/scripts/lib/selection.py` (found with `grep -n "hard" <skill>/scripts/lib/selection.py`); the count of sites and the count of rows are written out and equal in `./artifacts/t10-reads.md`, which pairs the code lines read with the matching ref rows, and `grep -n -E "REQ [0-9]|\bDV[0-9]+\b|\bD[0-9]{2}\b|design section" <skill>/refs/dependencies.md <skill>/refs/approve.md` finds nothing.

## Phase 5: Command, user guide and design page

## Task 11: Add Options and Examples to the command and the user guide section

Depends on: Task 1, Task 4

Apply the patch's hunks for `src/superclaude/commands/iteration-plan.md` and `docs/user-guide/commands.md` (the `/sc:iteration-plan` section; the command table row is already merged from `origin/integration`). In the command, add `## Options` (one row per flag: `--config`, `--iteration`, `--resume`, `--take-over`, `--amend-config`, `--refresh`, `--status`, with `Flag | Takes | Default | Meaning | Needs or refuses`; the `--resume` and `--status` rows state how the run folder is found as in Task 4) and `## Examples` (built forms only, with placeholders, covering a first run, a `--resume` and a `--status`); the `argument-hint` lists every flag; no text in the command contains `--wave` or `--unattended`; the Boundaries stay word for word equal to the skill's `## Will Do` and `## Will Not Do` from Task 4. In the user guide section add the same Options and Examples in the form of the `/sc:issue` and `/sc:closeout` sections. Take care the sections describe this branch: the board write is not built, so no Options row or example promises it. The user guide section keeps its existing sentences that say the command has no `--unattended` mode (lines 545 and 636 of `docs/user-guide/commands.md`). Also read every sentence of the command and of that user guide section that states what the code does (for example that `--status` is read-only, how `--take-over` and `--resume` behave, where the run folder is found) against the code of `<skill>/scripts/iterplan.py` and `<skill>/scripts/lib/state.py`, correct in the text any sentence that differs, and note the sentences read in `./artifacts/t11-sentences.md` (created stub-first).

Acceptance criteria:
- The command has the headings Triggers, Usage, Options, Examples, Outputs, Boundaries, `## Activation`, `## STOP rules (checked after Activation)` and Related Commands, and no `## Required Input`; the flags of the Options table equal the flags of the Usage block in both directions (script output in `./artifacts/t11-flags.log`).
- `grep -n -E -- "--wave|--unattended" src/superclaude/commands/iteration-plan.md` finds nothing (saved as `./artifacts/t11-forbidden.log`); the same search of `docs/user-guide/commands.md` is not required to be empty and its hits in the `/sc:iteration-plan` section are only sentences that say the command has no `--unattended` mode.
- `make lint-architecture` reports no error for the command (log `./artifacts/t11-arch.log`; its warnings on the base head are named in the log).
- `docs/user-guide/commands.md` section for the command holds `Options` and `Examples` parts with the same flags as the command (grep in `./artifacts/t11-guide.log`).
- `./artifacts/t11-sentences.md` has one line for each sentence of the command and the user guide section that states what the code does, with the code line read, and none of those sentences differs from the code after the corrections.
- Start state: none, launch path unchanged: src/superclaude/commands/iteration-plan.md:56

## Task 12: Patch the design page in place

Depends on: Task 2, Task 3, Task 7, Task 8, Task 9, Task 10

Reads: `.dev/brainstorms/20261215-pr1326-strip/evidence/revised-design.md` section 1 (the replacement texts) and `./artifacts/t7-reads.md` and `./artifacts/t8-reads.md` (their `Requirements versus code` sections).

Apply the patch's hunks for `docs/designs/sc-iteration-plan.md` (applies cleanly; the file is the design copy that ships, patch it in place, never copy another file over it). Then make the page say what this branch is: replace the decision row D13 by the new text (one row: `SKILL.md` holds what the session must know at every wave, each ref one wave or shared loop, `data/` holds values scripts read, one Python driver run as `uv run --no-project python`, no line limit applies to any file, the command is measured only by `make lint-architecture`; keep the driver clause word for word), add the decisions DV14 (no size limit; the coordinator's correction of 14 Dec 2026 is the source) and DV15 (rule tables are written from the code; the patch's DV15 text is replaced, not extended: DV15 is written only from the `Requirements versus code` sections of `./artifacts/t7-reads.md` and `./artifacts/t8-reads.md` (Tasks 7 and 8), the additions of Task 16, and the four departures made by this work, each item naming the task that recorded it, and the patch's DV15 sentences that no task compares with this branch's code, and any path to I-2 evidence, are removed (B3); the four departures are: `E-ITER-USAGE` is a code, the run folder path is expanded and printed as `dir=`, the task-id collision is detected in `build_tasks`, and the error table and file table live in `SKILL.md`), and replace every size row (the command and skill rows of the identity table, the layout comments, the paragraphs about keeping the router inside its budget, rule rows R7, R9, R12 and R20, the models rows, the question 12 row, the risk row) with the text of `revised-design.md` section 1. Replace each statement of 37 codes by the new total from `./artifacts/t3-codes.md` of this package and each mention of `refs/errors.md` or `refs/files.md` by the `SKILL.md` table. Do not describe I-2-only parts of the design as changed by this work.

Acceptance criteria:
- `grep -n -i -E "127|at most 100|at most 60|60 lines|router of|size ceiling|size cap|size limit" docs/designs/sc-iteration-plan.md` shows no hit that states a size limit for a file of this skill, and every remaining hit is listed with its reason in `./artifacts/t12-hits.md` (created stub-first; a hit that records the withdrawn 127 as a mistake is allowed with that reason); the lines holding `ceiling` and `budget` as real rules (the light-profile `max_share_percent` row and the worker turn budget) stay and are listed there as allowed.
- `grep -n -E "37|refs/errors.md|refs/files.md" docs/designs/sc-iteration-plan.md` has no hit that states the old code total or names a deleted ref (output in `./artifacts/t12-counts.log`; a hit that is a different quantity is listed with its reason).
- The page holds the rows D13, DV14 and DV15 with the texts above, and every `(D13)` citation elsewhere in the page still points at a row that says what it cites (list in `./artifacts/t12-hits.md`).
- `grep -n -E "DV15" docs/designs/sc-iteration-plan.md` shows the replaced row and paragraph, and the DV15 text names no path under `.dev/brainstorms/20261209-iteration-planning-skill/` and no `drift-sweep-i2c.md` (output in `./artifacts/t12-dv15.log`).
- `uv run pytest tests/docs -q` passes (log `./artifacts/t12-docs.log`), or each failure named in it also fails at the head before this work (`a7a834320`, Task 19 explains how that head is exported).

## Phase 6: Independent read and repair of the ref text

## Task 13: Independent read loop for `refs/select.md` and `refs/map.md`

Depends on: Task 7, Task 8

Reads: `.dev/brainstorms/20261215-pr1326-strip/evidence/verification-planning-2.md` (table B items B4, B5, B6; table U items MS-D1, MS-D2, MS-D5, MS-D13) as hypotheses to check against this branch's code.

Create `.dev/brainstorms/20261215-pr1326-strip/drift-sweep.md` stub-first (header, a `## Questions for the design owner` section, a table `ref | round | matters | notes | fixed | left` and one section per ref and per other group of Tasks 14 to 16). Then run the independent read loop of the constraints for `<skill>/refs/select.md` (against the whole of the rules function in `<skill>/scripts/lib/selection.py`, the overlay functions and `<skill>/scripts/lib/rulings.py` for the ruling kinds it names) and `<skill>/refs/map.md` (against every `map_<n>` of `<skill>/scripts/lib/mapcheck.py`, the runner at the bottom of that file, and `lanes_for` and `sort_tuple` in `<skill>/scripts/lib/workmap.py`). The writer of these two refs (Tasks 7 and 8) fixes each `matters` item the fresh reader lists, in the text and never in the code; the next fresh reader reads again; at most 3 reads per ref. Each reader also checks that every rule or check number, reason word and id of the ref table is present and that no sentence of the ref states something the code contradicts, such as an include lifting the older-iteration rule when the code returns at once (selection rule 3), or a guarantee that holds only for issues still in. Save the raw reply of each read as the constraints say. Record in the ledger for each ref and each read the count of `matters` items and of notes, what was fixed and what is left.

Acceptance criteria:
- `./artifacts/t13-reads.md` and the ledger table hold one row per read for `select.md` and one per read for `map.md`, each with its `matters` count and notes count, and the last read of each ref has `matters` 0 or the ref has had 3 reads and the ledger lists exactly what is left and why.
- Each table B or U item named under Reads is marked in the ledger as `holds here and fixed`, `does not hold on this branch (with the code line)` or `left (with the reason)`.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t13-test.log`).

## Task 14: Independent read loop for `refs/assign.md`, `dependencies.md`, `themes.md`, `links.md`, `review.md` and `cards.md`

Depends on: Task 5, Task 9, Task 10, Task 13

Reads: `.dev/brainstorms/20261215-pr1326-strip/evidence/verification-planning-2.md` (table B items B7 to B11; table U items AL-D2 to AL-D4, AL-D9, AL-D10, AL-D13, AL-D14, AL-D16 to AL-D21, AL-D25 to AL-D27) as hypotheses to check against this branch's code.

Run the independent read loop of the constraints for each of these refs against the whole function or module it names: `assign.md` against `<skill>/scripts/lib/assignment.py`; `dependencies.md` against the hard-edge code of `<skill>/scripts/lib/selection.py`, `<skill>/scripts/lib/workmap.py` (the merge-scope pairs near `lanes_for`) and `<skill>/scripts/lib/live.py` (the drift columns); `themes.md` against `<skill>/scripts/lib/themes.py` (the check of the grouping file and its `listed` reason); `links.md` against `<skill>/scripts/lib/links.py` and `<skill>/scripts/lib/intake.py` (where `E-ITER-NO-REVIEW-ENGINE` is raised); `review.md` against `<skill>/scripts/lib/review.py` and the `check qa` and `accept-findings` verbs of `<skill>/scripts/iterplan.py`; `cards.md` against `<skill>/scripts/lib/cards.py`, `<skill>/scripts/lib/workers.py` (batches, preflight, worker deadline) and the `check cards` verb. The writer of each ref (Tasks 5, 9 and 10 for the refs they own; for `links.md`, `review.md` and `cards.md` the writer is the executor of this task, and a different fresh reader reads) fixes every `matters` item in the text; at most 3 reads per ref. Record per ref and per read the `matters` and note counts in the ledger of Task 13 and in `./artifacts/t14-reads.md` (stub-first), with what was fixed and what is left. Save the raw reply of each read as the constraints say.

Acceptance criteria:
- `./artifacts/t14-reads.md` and the ledger table hold one row per read for each of the six refs with its `matters` and notes counts, and the last read of each ref has `matters` 0 or the ref has had 3 reads and the ledger lists what is left and why.
- Each table B or U item named under Reads is marked in the ledger as `holds here and fixed`, `does not hold on this branch (with the code line)` or `left (with the reason)`.
- `grep -n "E-ITER-NO-REVIEW-ENGINE" <skill>/refs/links.md` shows it only as raised at intake (wave 0) if the code raises it there, `grep -n -E "REQ [0-9]|\bDV[0-9]+\b|\bD[0-9]{2}\b|design section" <skill>/refs/assign.md <skill>/refs/dependencies.md <skill>/refs/themes.md <skill>/refs/links.md <skill>/refs/review.md <skill>/refs/cards.md` finds nothing, and `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (logs in `./artifacts/t14-checks.log`).

## Task 15: Independent read loop for `refs/intake.md`, `snapshot.md`, `apply.md`, `approve.md`, `publish.md`, `refresh.md`, `handoffs.md` and `refs/return-contract.md`

Depends on: Task 6, Task 10, Task 13

Reads: `.dev/brainstorms/20261215-pr1326-strip/evidence/verification-planning-2.md` (table B items B1 to B3, B13 to B16; table U items IA-D25 to IA-D40) as hypotheses to check against this branch's code. The items about `apply.py`, the `ready-check` verb and the board write concern code that does not exist on this branch: mark each such item `I-2 only` in the ledger.

Run the independent read loop of the constraints for each of these refs against the whole function or module it names: `intake.md` against `<skill>/scripts/lib/intake.py`, `<skill>/scripts/lib/config.py` (every refusal, the default run root, the relative `run_root`) and the intake verb of `<skill>/scripts/iterplan.py`; `snapshot.md` against `<skill>/scripts/lib/snapshot.py`; `approve.md` against `<skill>/scripts/lib/writeplan.py`, `<skill>/scripts/lib/rulings.py`, `<skill>/scripts/lib/review.py` (the review cap wait and the strictest row kind) and the live check and `ruling approve` verbs of `iterplan.py`; `return-contract.md` against `<skill>/scripts/lib/closeout.py` (the escalation list and the `board` count mapping) and the `status` verb; `publish.md`, `handoffs.md`, `refresh.md` and the scaffold `apply.md` against the scaffold replies and plan-hash rules in `iterplan.py` and `<skill>/scripts/lib/state.py`. The writer of each ref (Tasks 6 and 10 for the refs they own) fixes every `matters` item in the text; at most 3 reads per ref. Record per ref and per read the `matters` and note counts in the ledger and in `./artifacts/t15-reads.md` (stub-first), with what was fixed and what is left. Save the raw reply of each read as the constraints say.

Acceptance criteria:
- `./artifacts/t15-reads.md` and the ledger table hold one row per read for each of the eight refs with its `matters` and notes counts, and the last read of each ref has `matters` 0 or the ref has had 3 reads and the ledger lists what is left and why.
- `refs/return-contract.md` lists every kind of escalation the close step in `closeout.py` lists on this branch, and `refs/approve.md` states that an unreadable review row counts as the strictest kind; both are shown by the reader's last read having no `matters` item on those rows (the rows are named in `./artifacts/t15-reads.md`).
- Each table B or U item named under Reads is marked in the ledger as `holds here and fixed`, `does not hold on this branch (with the code line)`, `I-2 only` or `left (with the reason)`, and `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t15-test.log`).

## Task 16: Independent read of the `SKILL.md` code statements and the error rows, and the code-diff ledger

Depends on: Task 4, Task 12, Task 13, Task 14, Task 15

Reads: `.dev/brainstorms/20261215-pr1326-strip/evidence/verification-planning-2.md` (table B items B12, B13, B16; table U items IA-D2, IA-D4, IA-D7, IA-D11 to IA-D23) and `.dev/brainstorms/20261215-pr1326-strip/evidence/drift-sweep-i2c.md` as hypotheses to check against this branch's code.

Run the independent read loop of the constraints for `<skill>/SKILL.md`: one fresh reader for the Inputs and Term tables, the Rules and the four waits against `<skill>/scripts/iterplan.py`, `<skill>/scripts/lib/config.py` and `<skill>/scripts/lib/state.py`; one fresh reader for the return contract paragraph against `<skill>/scripts/lib/closeout.py`; and one fresh reader for every row of the `## Error handling` table against the raise sites of the code in `<skill>/scripts/` (the wave, the when text, the effect and the exit of each of the codes, for example where `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-GH-AUTH`, `E-ITER-USAGE` and `E-ITER-CYCLE` are raised and with which exit). Fix each `matters` item in the `SKILL.md` table and the same cell of `<skill>/data/error-codes.json` together so they stay equal (Task 3 left every cell but the `E-ITER-USAGE` record alone; this task decides the others from this branch's code, including the `E-ITER-CYCLE` wave, under the stop rule of the constraints (B2)), and never change the code. At most 3 reads per part; record the counts per read in the ledger. Then use `.dev/brainstorms/20261215-pr1326-strip/i1-vs-i2-code.diff` to find the places where this branch's code differs from what the patch's author read (the live overlay in `selection.py`, MAP-2, MAP-12 and MAP-22 and the cross-owner cycle in `mapcheck.py` and `workmap.py`, the guard hash in `workers.py`, the case-insensitive repository check in `config.py`, and the smaller hunks of `iterplan.py`, `state.py`, `intake.py`, `brief.py`, `snapshot.py`, `qa.py`, `live.py`, `planrecord.py`, `closeout.py`, `branches.py` and `writeplan.py`), and name every hunk of that diff in the ledger with the text it touched and where Tasks 13 to 15 checked it, or with the words "I-2 only, no text affected" for the parts that are I-2-only code inside shared files (the `apply` and `ready-check` verbs in `iterplan.py`, a hunk of `closeout.py`, the board-write lines of `state.py`). Add to the design page `docs/designs/sc-iteration-plan.md`, under DV15, each requirements-versus-code difference the reads found that Tasks 7 and 8 did not record. When a corrected sentence is one a test pins, note it for Task 17.

Acceptance criteria:
- The ledger has, for each of the three parts of `SKILL.md`, a row per read with the `matters` and note counts, and the last read of each part has `matters` 0 or the part has had 3 reads and the ledger lists what is left and why; its first line is `Status: complete`.
- The `## Error handling` table of `SKILL.md` and `<skill>/data/error-codes.json` are cell for cell equal after the repairs (script output in `./artifacts/t16-errors.log`), and the wave and exit cells of `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-GH-AUTH`, `E-ITER-USAGE` and `E-ITER-CYCLE` each carry a raise-site line in `./artifacts/t16-raises.md` (stub-first).
- A count of hunks in the code diff (`grep -c "^@@" .dev/brainstorms/20261215-pr1326-strip/i1-vs-i2-code.diff`) equals the count of hunks named in the ledger (both saved in `./artifacts/t16-hunks.log`).
- `uv run pytest tests/skills/iteration_plan tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py -q` passes (log `./artifacts/t16-test.log`).
- Start state: none, launch path unchanged: src/superclaude/commands/iteration-plan.md:56

## Phase 7: Static tests

## Task 17: Rewrite the protocol test for the new structure and remove every size constant

Depends on: Task 4, Task 5, Task 6, Task 7, Task 8, Task 9, Task 10, Task 16

Edit `tests/skills/test_iteration_plan_protocol.py`: start from the patch's hunks for this file (conflicts; resolve by hand, the file on this branch is the base). Remove `MAX_SKILL_LINES`, `MAX_REF_LINES`, `MAX_UNBUILT_REF_LINES`, the line asserts in `check_layout`, the three size negative tests, and rename `test_layout_and_size_caps` to `test_layout`. Change the 37-code assert at line 259 to read the new total from the data file. Change `check_skill_md` to the required whole-line headings of Task 4 and make its second assert pin the project command path with a failing case. `check_layout` drops `errors` and `files` from the ref list (`BUILT_REFS`, line 33) and asserts those two files do not exist. `check_file_table` reads only the `## Files of this skill` section (grouped rows allowed; an empty table, a malformed row, a blank cell and a path listed twice are rejected) and compares with the folder both ways; `check_error_codes` reads only the table under `## Error handling`, five cells per row, rejects malformed and duplicate rows, and compares with `data/error-codes.json` both ways. Add the new checks of the patch that fit this branch, each with a paired negative made by breaking one thing in a copy: the selection-rule numbers and reason words (Task 7), the map ids (Task 8), the assign and split slugs (Task 9), no citation of `REQ [0-9]`, `DV` ids, `D` plus two digits or "design section" in `SKILL.md` and refs, the loop pointers (Task 5), the Term table (Task 4), the copied values of `release-pieces.json` (Task 10), and the phrase checks for each condition Task 8 recorded. Leave out every check that tests something I-2-only (board write, `apply`, wave 11). Keep the eight importable names. Create `./artifacts/t17-negatives.md` stub-first and list each new check with its negative test.

Acceptance criteria:
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes (log `./artifacts/t17-test.log`), and `grep -n -E "MAX_SKILL_LINES|MAX_REF_LINES|MAX_UNBUILT_REF_LINES|MAX_LINES" tests/skills/test_iteration_plan_protocol.py` finds nothing.
- `uv run python -c "from tests.skills.test_iteration_plan_protocol import DENY_BRANCHES, DENY_NAMES, LITERAL_PATTERNS, _files, _frontmatter, _rel, _section, _table_rows"` exits 0 (output in `./artifacts/t17-imports.log`).
- Each new check has a negative test that fails when its one thing is broken (the test names are listed in `./artifacts/t17-negatives.md`).

## Task 18: Rewrite the command test for Options and Examples and remove the line limit

Depends on: Task 11

Edit `tests/commands/test_iteration_plan_command.py` from the patch's hunks for it (applies cleanly): remove `MAX_LINES` (line 37) and its assert and the long-file negative case, update `SECTIONS` (line 19) and its order check to the new section list, rename `test_size_worker_rule_and_no_literal` to `test_worker_rule_and_no_literal`, and add `check_options` (flags equal the Usage flags both ways, no flag twice, nonblank Default and Meaning) and `check_examples` (every example starts with `/sc:iteration-plan`, uses only Usage flags, is not a usage stop, and the set covers a first run, a `--resume` and a `--status`), each with a paired negative, plus the check that `argument-hint` lists every flag and that no text of the command contains `--wave` or `--unattended`. It still imports `DENY_BRANCHES` and `DENY_NAMES` from the protocol test (line 13).

Acceptance criteria:
- `uv run pytest tests/commands/test_iteration_plan_command.py -q` passes (log `./artifacts/t18-test.log`), and the file contains no `MAX_LINES`.
- Breaking one Options row, one example and the `argument-hint` in a scratch copy each makes its check fail (negative run recorded in `./artifacts/t18-negative.log`).

## Phase 8: Cap search and sync

## Task 19: Search for remaining size numbers, sync the project copies and run the full verification

Depends on: Task 12, Task 16, Task 17, Task 18

Run the cap search over every tracked file of the branch (`git ls-files -z | xargs -0 grep -n -E "at most 127|127 lines|at most 60 lines|refs at most 60|command at most 100|at most 100 lines|MAX_SKILL_LINES|MAX_REF_LINES|MAX_LINES|size ceiling|size cap|size limit"`, saved as `./artifacts/t19-capsearch.log`). Remove or reword every hit that still states a size as a limit for a file of the iteration planning skill in live text: this skill's files, its command, its tests, the user guide and the design page. Three kinds of hit stay: text that says there is no limit, another skill's own real tests, and frozen history (the plan packages and builder notes of the I-1 and I-2 builds under `.dev/tasks/` and `.dev/brainstorms/`, which record how the mistake happened, and this plan package's own text). Write `./artifacts/t19-hits.md` (stub-first) listing every hit that stays, with its path, its kind and the reason; the three kinds apply to limits on files. A real product limit on data, such as the theme-size limit of the skill (`E-ITER-THEME-TOO-LARGE`, "a theme exceeds the size limit", a limit on a theme's issue count and not on a file), is not one of the three kinds: if the search finds it, list it in the same file as a hit that names a real product limit on data, with its reason. Then run `make sync-dev`, `make verify-sync`, `make lint-architecture`, `uv run --with ruff==0.15.20 ruff check src/ tests/`, `uv run --with ruff==0.15.20 ruff format --check src/ tests/`, and `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/skills/test_iteration_plan_return_contract.py tests/skills/iteration_plan tests/hooks tests/docs tests/core tests/recommend -q`, plus `tests/skills` and `tests/commands`. Save each log under `./artifacts/t19-*.log`. For each failure, compare with the head before this work: export commit `a7a834320` (the merge commit that holds this branch before the plan's changes; `origin/integration` is not a base because it holds none of this skill) with `git archive a7a834320 | tar -x -C <folder>` into a new empty folder made with `mktemp -d`, run the same test there with `uv run pytest` started inside that folder, and record in `./artifacts/t19-failures.md` (stub-first) the output of `uv run python -c "import superclaude; print(superclaude.__file__)"` run inside that folder (to show which copy of `superclaude` the run imports), then for each failing test whether it also fails there.

Acceptance criteria:
- `./artifacts/t19-hits.md` accounts for every hit of `./artifacts/t19-capsearch.log`, each hit has one of the three kinds (or is listed as a real product limit on data, with its reason), and no hit in this skill's files, its command, its tests, the user guide or the design page states a size limit for a file.
- `make verify-sync` prints that all components are in sync, `make lint-architecture` has no error, and ruff check and format check pass (the logs are saved).
- Every failing test of the full run is named in `./artifacts/t19-failures.md` with whether it also fails at `a7a834320`; no failure is left that the changes of this plan caused.
- `git status --short` shows no path under the project's `.claude` folder to be staged except `.claude/settings.json` (saved as `./artifacts/t19-status.log`).
