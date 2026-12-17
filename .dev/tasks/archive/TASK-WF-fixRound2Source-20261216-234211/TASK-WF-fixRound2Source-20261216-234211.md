---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-fixRound2Source-20261216-234211
version: "1"
priority: High
created_date: "2026-12-16"
---

# Fix round 2 of the planning skill strip

Source: ./source.md
Goal: the two Blocking findings of the second independent check are fixed (B-3: the design page no longer describes the tests the last round deleted; B-4: the loss of a run by a team file edit without `--amend-config`, and the rule that a stopped or closed run is not resumed or taken over, are back in the skill table, the command and the user guide), the six Medium items named by the brief are fixed (M-10 to M-14 and M-16), the fresh readers find no Blocking item in a changed file, and the result file carries a section 11 that lists the changes before they were made and records what was done, checked and pushed.

## Constraints

- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` or `templates/`, no data file, no hook, no worker agent, nothing under `tests/skills/iteration_plan/`. Those tests stay and must pass. The two stripped test files `tests/skills/test_iteration_plan_protocol.py` and `tests/commands/test_iteration_plan_command.py` are not edited unless a change below makes one fail, and then only that line.
- Delete, do not add, on the design page. Elsewhere add only the one-clause sentences that Tasks 1 to 5 name. Add no new file, section or rule.
- Add no size number as a limit anywhere. No em dash and no en dash in anything written; plain English.
- The list of changes in `./source.md` (section "Changes") is the scope of each task below; the same list was written into section 11.1 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` before any edit. M-15, the driver hazards D-1 to D-5, the old false statements of the design page (section 10.4 of the result file) and `refs/intake.md` are not touched.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy). The path `src/superclaude/` is never written into a skill, command or ref.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.

## Phase 1: Entry files

## Task 1: Fix SKILL.md (B-4, M-10, M-11, M-13)

Edit `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md`; read each line against the code first. Four changes. First, the `E-ITER-OVERWRITE-REFUSED` row of the error table (about line 124): add "or the team file" to the scenario ("an installed file or the team file changed") and say in the behavior that a changed installed file, or a team file edit not taken in with `intake --run --amend`, marks the run stopped for good and a new run must be started (`state.py:663-723`, `workers.py:256-263` and `500-509`). Second, the `waiting` clause of the exit legend (about line 43): call the verb again later when `why=changing`; with `why=deadline` the worker wrote nothing and must be replaced (`state.py:747-762`, `iterplan.py:1089-1100`). Third, the Behavior cells of the four codes that nothing in this version raises, `E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT`, `E-ITER-HAND-EDIT-UNVERIFIED` (about lines 130 to 132) and `E-ITER-KIND-NOT-APPROVED` (about line 140): say "Not raised in this version" the way the `when` text of `data/error-codes.json` does. Fourth, the last Will Not Do bullet (about line 164): add that two sessions that give no `--session` share one lock, keeping the `--status` carve-out (`iterplan.py:240-242`).

Acceptance criteria:
- The `E-ITER-OVERWRITE-REFUSED` row of the error table in `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` names the team file in its scenario and says a changed installed file or an unamended team file edit marks the run stopped for good; this agrees with `check_install` and `refuse_if_stopped` at `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py:687-723`.
- The exit legend says to call the verb again later only for `why=changing` and says a `why=deadline` worker must be replaced; this agrees with `quiet_status` at `scripts/lib/state.py:747-762` and the `why` value built at `scripts/iterplan.py:1089-1100`.
- The four rows named above no longer read as live rules: each Behavior cell says "Not raised in this version", and the table still has one row for each of the 38 codes of `data/error-codes.json` (the codes-both-ways test keeps passing).
- The last Will Not Do bullet says that two sessions with no `--session` share one lock and keeps "`--status` alone needs no run lock"; this agrees with `session_id` at `scripts/iterplan.py:240-242` and with the lock check at `scripts/iterplan.py:390-400`.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:1

## Task 2: Fix the command file (B-4, M-13)

Depends on: Task 1

Edit `src/superclaude/commands/iteration-plan.md`. Three changes. In the Options table (about lines 34 and 36): the `--resume` cell gains that a stopped or closed run is not continued or taken over; the `--amend-config` cell gains that without it a team file edit found at the start or end of a worker wave stops the run for good, and keeps "a change to a key the run cannot take in is refused" (`state.hold` at `scripts/lib/state.py:179-192`, `check_install` at `:687-705`, `reset_config_baseline` at `:708`). In the Boundaries section (about line 75), the Will Not bullet "Run as a worker, or work on another session's run without `--take-over`" gets the same clause as Task 1 gave the last Will Not Do bullet of `SKILL.md`, word for word, so the two stay equal.

Acceptance criteria:
- The `--resume` cell of `src/superclaude/commands/iteration-plan.md` says a stopped or closed run is not continued or taken over, and the `--amend-config` cell says that without it a team file edit found at the start or end of a worker wave stops the run for good; both agree with `scripts/lib/state.py:179-192` and `:687-723`.
- The Options table keeps four columns and seven flags, and every row still has a non-blank Default and Meaning (`test_options_name_every_usage_flag_once_with_a_default_and_a_meaning` in `tests/commands/test_iteration_plan_command.py` passes).
- The Will Not bullets of the command equal the Will Not Do bullets of `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` (`test_boundaries_match_the_skill_will_do_and_will_not_do` passes).
- Start state: none, launch path unchanged: src/superclaude/commands/iteration-plan.md:1

## Task 3: Fix the user guide rows (B-4)

Depends on: Task 2

Edit `docs/user-guide/commands.md`, section "/sc:iteration-plan - Plan the Next Iteration" only (about lines 463 to 511). The `--resume` row (about line 487) gains the same clause as the command's `--resume` cell, and the `--amend-config` row (about line 489) gains the same clause as the command's `--amend-config` cell, in the user guide's own sentence form.

Acceptance criteria:
- The two rows of `docs/user-guide/commands.md` say what Task 2 put in the command cells (a stopped or closed run is not continued or taken over; a team file edit without `--amend-config` stops the run for good), and nothing else of the guide changes: `git diff` of the file shows hunks only inside the `/sc:iteration-plan` section.
- The section has no em dash or en dash.

## Phase 2: Refs and design page

## Task 4: Fix the refs cards, themes, links and return-contract (M-10, M-12)

Edit under `src/superclaude/skills/sc-iteration-plan-protocol/refs/`: `cards.md` (step 3, about line 7), `themes.md` (step 2, about line 6) and `links.md` (step 3, about line 7): the sentence that a file still changing waits out its quiet time, exits 1 and prints `waiting` gains that the call is repeated later when `why=changing`, and that with `why=deadline` the worker wrote nothing and must be replaced (`scripts/iterplan.py:1089-1100`, `scripts/lib/state.py:747-762`). In `return-contract.md` (after the `--final` sentence, about line 5) add one sentence: in this version every run that has not stopped ends `partial`, because waves 8 and 12 are not built and each is listed in `escalations`, and the `next` text for them (install a later increment of the skill, then resume this run) cannot be followed once `status --final` has closed the run (`scripts/lib/closeout.py:60`, `:250-256`, `:260`).

Acceptance criteria:
- `refs/cards.md`, `refs/themes.md` and `refs/links.md` each say that a repeat call is right for `why=changing` and that a `why=deadline` worker must be replaced, which agrees with `quiet_status` at `scripts/lib/state.py:747-762`.
- `refs/return-contract.md` says every run that has not stopped ends `partial` in this version because waves 8 and 12 are not built, and that the `next` text for them cannot be followed after `status --final`; this agrees with `outcome_of` at `scripts/lib/closeout.py:260` and `NEXT_UNBUILT` at `:60`.
- The nine result keys are still named in `refs/return-contract.md` and in `SKILL.md` (`test_result_block_has_its_nine_keys_in_three_places` passes), and the four files hold no em dash, no en dash and no `src/superclaude/` path.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/refs/cards.md:1

## Task 5: Fix the refs apply and review (M-14, M-16)

Edit under `src/superclaude/skills/sc-iteration-plan-protocol/refs/`: `apply.md` (line 3) and `review.md` (line 15). In `apply.md` the `ready-check` description says it judges a story whose `approved` row last ended `verified`, and gains that after a repeat of `apply --approved` that row reads `already-correct` and the story is left to a person, so `ready-check` is run after the run that verified the rows (`scripts/lib/apply.py:478-481`, `scripts/lib/readycheck.py:350-357`). In `review.md` the sentence about repairing the cause after a verdict that is not PASS gains one clause: at the cap with a strict row still open, only a new loop helps (`scripts/lib/qa.py:120-140`).

Acceptance criteria:
- `refs/apply.md` says `ready-check` judges only stories whose `approved` row last ended `verified` and that it is run after the run that verified the rows; this agrees with `readycheck.py:350-357`.
- `refs/review.md` says that at the cap with a strict row still open only a new loop helps; this agrees with `check_cap` at `scripts/lib/qa.py:120-140`.
- The two files hold no em dash, no en dash and no `src/superclaude/` path, and still name `ledger verdict`, `revise` and `defer` (`refs/review.md`) and `apply --approved` (`refs/apply.md`).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md:1

## Task 6: Rewrite or cut the eight design page lines that describe deleted tests (B-3)

Edit `docs/designs/sc-iteration-plan.md` at the eight lines the check names, each rewritten or cut so that it says only what the two stripped tests do now (read `tests/skills/test_iteration_plan_protocol.py`, ten tests, and `tests/commands/test_iteration_plan_command.py`, nine tests, first). Delete, do not add. Line 279: the no-literal rule is enforced by a test in `tests/skills/test_iteration_plan_protocol.py` (drop the name `check_no_literals`). Line 571: the protocol test checks class A templates for the first line `Status: incomplete`, a fill marker and no marker of another class, class P for no stray `@@` and every name filled by a script, class B for no Status line and every `{{NAME}}` filled by a script; cut the sentence that says whether `card-file.md` and `links-report.md` fit the three-header rule is UNVERIFIED. Line 828 (R12): cut "One ref per built wave". Line 830 (R14): cut "Usage stops" and "command test", keeping the wave 0 config refusals and `test_config.py`. Line 852: say static checks of the folder and the command, not checks with paired negatives. Line 854: every example is a command line that uses only Usage flags. Line 855: rewrite to the checks of the ten protocol tests (frontmatter, headings and command paths; the nine result keys; the file table both ways; the error table against `data/error-codes.json` by code only; no source path, wide dash, Orca command, write verb, deny-listed name, literal or run of five digits outside code; the three template classes; the worker agent file, its tools and its guard), without the function names, the layout check, the paired negatives and the `check_*` names. Line 1195: cut "waves" from "files, codes, waves, keys". First grep the page for `check_layout`, `check_file_table`, `check_error_codes`, `check_result_block`, `check_skill_md`, `check_templates`, `check_no_literals` and `paired negative`; a further hit in a sentence about the two stripped tests is cut or rewritten the same way and listed in section 11 of the result file.

Acceptance criteria:
- Lines 279, 571, 828, 830, 852, 854, 855 and 1195 of `docs/designs/sc-iteration-plan.md` (as numbered at base 4cf7e6969) no longer name `check_no_literals`, `check_layout`, `check_file_table`, `check_error_codes`, `check_result_block`, `check_skill_md` or `check_templates_*`, no layout check of "the twelve built refs", no "paired negatives", no "usage stops" for the command test and no "waves" in the shapes the protocol test compares.
- Every statement left in those lines is true of `tests/skills/test_iteration_plan_protocol.py` and `tests/commands/test_iteration_plan_command.py` as they are now: each named check has a test function there, and the page names no check that no test makes.
- The only change in `docs/designs/sc-iteration-plan.md` is inside those lines (and any further hit found by the grep, listed in the result file); `git diff` shows no hunk elsewhere, and the file has no em dash or en dash.

## Phase 3: Checks, readers and the result

## Task 7: Run the checks and record what was done in the result file

Depends on: Task 6

Run `make sync-dev`, `make verify-sync`, `make lint-architecture`, `uv run ruff check` and `uv run ruff format --check` on the two test files, and the tests of the skill, the command, the user guide and the design page: `uv run pytest tests/skills/iteration_plan tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/commands/test_iteration_plan_command.py tests/hooks/test_iterplan_worker_guard.py tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py tests/docs`, then `uv run pytest tests/unit/test_cli_install.py tests/cli/test_install_user_setup.py tests/cli/test_install_retired_files.py tests/agents tests/skills/test_primitive_dual_surface_lookup.py tests/core`. Check the import of the eight names. Write each command's log under `./artifacts/` (for example `./artifacts/t7-pytest.log`). Then add to section 11 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` a subsection 11.2 "What was done, item by item" (one line per item of 11.1: where, what changed, the code line checked), a counts table (lines and bytes before at base 4cf7e6969 and after, for each changed file) and the command results with their output, leaving one marker `{{PLACEHOLDER: reader rounds, not verified and deviations}}` for Task 8 and Task 9 to fill.

Acceptance criteria:
- Every command above exits 0, or each failing test is named with its output and compared with base commit 4cf7e6969 in section 11.2.
- Section 11.2 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` has one line for each item of 11.1 (B-3 with its eight lines, B-4 with its four places, M-10 to M-14 and M-16), a before and after count for each changed file, and the output of the commands; the import of the eight names is recorded as exit 0.
- The result file holds no em dash and no en dash, and exactly one placeholder marker.

## Task 8: Run fresh readers on the changed files and fix what holds

Depends on: Task 7

Start one fresh reader per changed prose file in parallel (`SKILL.md`, `refs/cards.md`, `refs/themes.md`, `refs/links.md`, `refs/return-contract.md`, `refs/apply.md`, `refs/review.md`, the command, the user guide section, and the changed lines of the design page), with the reader instructions of the earlier rounds (check every sentence against the code and data it describes, grade by what changes if the sentence is corrected, write a stub-first report) and no note of the edits; and one fresh comparer on the whole skill folder against the template of section 1 of the result file. Write each report under `./artifacts/t8-round-<n>/`. Fix what holds in the changed files, at most 3 rounds, and stop when a round has no Blocking item in a file this round changed. Rerun the checks of Task 7 after the last fix. Record each round in section 11 of the result file: the file and sentence of each finding, whether it held, what changed and what is left.

Acceptance criteria:
- Each report under `./artifacts/t8-round-1/` exists with `Status: complete`, and the last round has no Blocking item in a file this round changed.
- The result file lists every finding of every round with its file and sentence, whether it held and what was changed or left; a finding that is only a statement of the design page's old false statements is named as left for Clay, not repaired.
- The checks of Task 7 pass again after the last edit (`make verify-sync`, `make lint-architecture`, the skill, command and worker tests), recorded in the result file.

## Task 9: Finish the result file, commit and push

Depends on: Task 8

Fill the remaining placeholder and the not-verified and deviations lists of section 11 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md`, update the Status line of the file, stage `.dev/tasks` (`git add .dev/tasks`), the changed files under `src/superclaude/`, `docs/`, the result file and the source file `.dev/brainstorms/20261209-iteration-planning-skill/fix-round-2-source.md` (nothing under `.claude/`), commit on `clayphi/iteration-plan-build-i2` with a conventional message ending in the attribution line, and `git push origin clayphi/iteration-plan-build-i2` with no force and no pull request. Only after the push succeeds, write the pushed commit hash (from `git ls-remote origin clayphi/iteration-plan-build-i2`) into a subsection 11.3 of the result file and commit and push that line.

Acceptance criteria:
- `git status` is clean for tracked paths, `git ls-remote origin clayphi/iteration-plan-build-i2` shows the head commit, and no path under `.claude/` is in any commit of this round.
- The result file says "pushed" only with the hash of a commit that `git ls-remote` shows on the remote branch.
- The result file has no placeholder left and no wide dash.
