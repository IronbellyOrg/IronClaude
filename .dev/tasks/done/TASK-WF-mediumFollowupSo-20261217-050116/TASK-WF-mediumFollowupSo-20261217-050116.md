---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-mediumFollowupSo-20261217-050116
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Medium follow-up of the ClickUp skill

Source: ./source.md
Goal: The skill, its command, the user guide and the design page say only what is true of this version: Will Do and Will Not Do describe what the skill does now, no text says the planning skill calls this command, prose that restates what a template or the driver decides is gone from the refs, and the design page no longer names three test files that do not exist.

## Constraints

- Edit only under `src/superclaude/` (never `.claude/`), plus `docs/user-guide/commands.md`, `docs/designs/sc-iteration-clickup.md` and the result file `.dev/brainstorms/20261210-iteration-clickup-skill/result-strip-clickup.md`.
- The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), its data files and its templates are not changed.
- Plain English, no em dash and no en dash, and no size number written as a limit in any new text.
- Edit a file only after reading it; find each statement by its text and use the line numbers of the source only as a hint.

## Phase 1: The skill and the command say what this version does

## Task 1: Rewrite Will Do and Will Not Do in the skill and the command

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` (sections `## Will Do` and `## Will Not Do`) and `src/superclaude/commands/iteration-clickup.md` (`**Will:**` and `**Will Not:**` under `## Boundaries`), with the same text in both. Source section: Part A.

In Will Do keep the first bullet (read one approved planning run and write the preview) and the last bullet (the return contract and the result block) as they are, and replace the four bullets between them with these four, in this order:
- Answer a request for an approval or a write with the fixed sentence that says it is not built in this version, and write nothing to ClickUp or GitHub.
- Keep the iteration key, the imported receipts and the events of each run in the journal under the team's shared `state_root`.
- Report, as a finding of the preview, a task in ClickUp that looks like one of its items but that no mapping or imported receipt holds.
- Offer in the preview to close an old item with a comment that states each story's outcome, and close nothing in this version.

In Will Not Do replace the first bullet with "Delete anything in ClickUp or touch logged time." and the second bullet with "Write to ClickUp; this version has no approval or write step." Leave every other Will Not Do bullet unchanged.

Acceptance criteria:
- The Will Do and Will Not Do lists of `SKILL.md` and the Will and Will Not lists of the command's `## Boundaries` are equal word for word, and `uv run pytest tests/commands/test_iteration_clickup_command.py -q` passes (the parity test at lines 234 to 241 compares them).
- `grep -n "probe-delete" src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md src/superclaude/commands/iteration-clickup.md` prints nothing, and `grep -rn "probe-delete" tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py` prints nothing (no test asserts the old text; update one if it does).
- `uv run pytest tests/skills/test_iteration_clickup_protocol.py -q` passes, so the headings and the tables of `SKILL.md` that it checks still hold.

## Task 2: Say the planning skill does not call this command in this version

Depends on: Task 1

Edit `src/superclaude/commands/iteration-clickup.md`, `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` and the `/sc:iteration-clickup` section of `docs/user-guide/commands.md`. Source section: Part B. First run `grep -n "wave 13" ` on those files and on `src/superclaude/skills/sc-iteration-clickup-protocol/refs/` and use the lines found.

In the command: the Triggers sentence loses "or the planning skill's wave 13 calls it through the Skill tool" and keeps the rest; the sentence under the usage examples "The first line is the call the planning skill's wave 13 makes." becomes "The first line starts a run; the planning skill does not call it in this version."; the Related Commands row for `/sc:iteration-plan` becomes "Makes the plan this command reads; the planning skill does not call this command in this version; this command plans nothing".

In `SKILL.md`: the start form bullet "The planning skill's wave 13 uses this form only." becomes "A later version of the planning skill will call this form only; this version does not."; the paragraph "A call from the planning skill's wave 13 prints the block ..." starts instead "A call from another skill prints the block and returns with no `DECISION NEEDED:` line: the wait travels in the contract file." and keeps the rest of the paragraph.

In the user guide: the Related line "(makes the plan this command reads and calls it at its last wave)" becomes "(makes the plan this command reads; it does not call this command in this version)". Do not edit `docs/designs/sc-iteration-clickup.md` in this task: the design page states what the design plans.

Acceptance criteria:
- `grep -n "wave 13\|calls it at its last wave\|calls it at wave 13" src/superclaude/commands/iteration-clickup.md src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` prints nothing, and the same search over `src/superclaude/skills/sc-iteration-clickup-protocol/refs/` and over the `/sc:iteration-clickup` section of `docs/user-guide/commands.md` prints no statement that the planning skill calls this command.
- `uv run pytest tests/commands/test_iteration_clickup_command.py tests/skills/test_iteration_clickup_protocol.py -q` passes.

## Phase 2: The refs, the guide and the design page keep only what is true and needed

## Task 3: Drop prose that restates what a template or the driver decides

Depends on: Task 2

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md`, `refs/texts.md`, `refs/preview.md`, the Rules section of `SKILL.md`, and the paragraph "What it does" of the `/sc:iteration-clickup` section of `docs/user-guide/commands.md`. Source section: Part C. Keep what the session does or says; drop what the driver, a template or a data file already decides.

Changes, one per place:
- `refs/return-contract.md`, "The result block": keep the first sentence (which verbs print a block, last), the root key and the list of the ten key names with only a one-line meaning for `step`, `preview`, `waits`, `escalations`, `stop` and `next`; drop the explanation of `codes`, of the nine counts and of `reassign` and `leave`; keep the sentence that lists the five `outcome` words.
- `refs/return-contract.md`, "The contract file": replace the key list and the outcome table with two sentences: the driver writes `<planning run dir>/clickup/return-contract.yaml` on a `--plan-run` start and the session reads and writes nothing there; its fields are in `scripts/lib/state.py` and pinned by `tests/skills/test_iteration_clickup_return_contract.py`.
- `refs/texts.md`, "1. texts --prepare": keep the command and "On success it prints `ITERCLICK texts ok agent=<name>`. The step has not ended."; drop what the command writes and the clause about asking the planning skill's driver to guard the step. In "3. texts --check" keep the three result bullets and drop the clause "checks that the worker changed nothing but its stub and judges each block of text". Keep the paragraph about `E-CLK-NEEDS-PLAN-SKILL` and `missing=worker-form`.
- `refs/preview.md`: delete the section "## The parts of preview.md" and shorten "## What the person finds" to one sentence that names `preview.md`, `rollover.md` and `handmade.md`; keep the sentence that the session never Reads them and relays their paths, and keep the last paragraph about the approval-lines block.
- `SKILL.md`, the error table row for `E-CLK-AMBIGUOUS` (about line 96): replace "a finding in part 4 of the preview" with "a finding in the preview" (F4: no ref defines the parts any more).
- `SKILL.md`, Rules: the bullet "A verb with `--run` takes the folder ..." keeps its first sentence and the instruction to take the run id from `run=` of the first line that prints it (or the one the person gave); keep one short clause for the run folder, `<state root>/<key>/runs/<run id>`, saying to find it by globbing `<state root>/*/runs/<run id>` when no `key=` was printed (as after `--resume`, which prints no `key=`); drop only the rest of the description of how the key is built (F1).
- `docs/user-guide/commands.md`: replace the paragraph "What it does" with a shorter one that keeps only these facts: a driver script does every step that can be counted or checked (team file, token, planning run, live ClickUp and GitHub, the wanted items, the rollover review, the preview files); one guarded worker writes two short fields per item and scripts check them; the run ends with a preview and a result block, and on a `--plan-run` start the return contract file is written in the planning run folder; and the sentence "Until the planning skill's worker verb takes the request this skill makes, setup stops at the start with `E-CLK-NEEDS-PLAN-SKILL` (`missing=worker-form`)." in place of the old sentence about `E-CLK-WORKER-STALLED`.

Then search the three refs for any other sentence that only describes what a driver verb writes or decides, and drop it if it names nothing the session must do or say.

Acceptance criteria:
- `grep -n "E-CLK-WORKER-STALLED" docs/user-guide/commands.md` prints nothing inside the `/sc:iteration-clickup` section, and the new sentence naming `E-CLK-NEEDS-PLAN-SKILL` and `missing=worker-form` is present there.
- `refs/preview.md` has no heading "The parts of preview.md", `grep -n "part 4 of the preview" src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` prints nothing (F4), and `refs/return-contract.md` has no table of `worker_status` values.
- `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/skills/test_iteration_clickup_return_contract.py tests/skills/iteration_clickup/test_data_files.py -q` passes, so every file of the skill is still listed in the SKILL.md files table and no test reads a removed sentence.

## Task 4: Check the M-5 and M-6 leftovers and delete the design page statements about missing files

Depends on: Task 3

Edit `docs/user-guide/commands.md` (only the table row of `/sc:iteration-clickup`, and only if a statement in it is false) and `docs/designs/sc-iteration-clickup.md`. Source sections: Part D and Part E.

Part D: the user guide table row must say the run folder, the iteration records under `state_root` and one return contract file are written and nothing to ClickUp or GitHub; the design page paragraph "The protocol file" in section 4 must match the headings of `SKILL.md` (Files of this skill, Rules, Steps, The three waits, Result block, Error handling, Will Do, Will Not Do). Change a statement only if it is false; record in Task 5 what you found.

Part E: find each of the 13 statements by its text and delete exactly these and nothing else:
- Row D7 (about line 70): the clause "`test_inv001_fresh_state_root.py` pins it" with its leading "; ".
- Row of `templates/build/close-comment.md` (about line 261): the name `test_no_delete_no_time.py` and its separating comma in the "Checked by" cell.
- Row of `templates/build/probe-results.md` (about line 266): the name `test_no_delete_no_time.py` and its separating "; " in the "Checked by" cell.
- The pre-create search paragraph (about line 508): the third part, the clause with `test_inv001_fresh_state_root.py`, and change "three parts" to "two parts" with the "; and" moved so the sentence reads correctly; and delete the last sentence of the paragraph, the one that starts "The test's cases:" and ends "plans zero creates." (F3: it lists the cases of the deleted test; it is on the same line, so the count of changed places stays 13). Leave "each pinned by a test" (about line 1000) as it is: it speaks of the six differences of `lib/clickup_api.py`, not of a deleted test (F3).
- The crash-point table lead-in (about line 512): the parenthesis "(each row is a case of `test_reconcile_resume.py`)".
- The receipt paragraph (about line 534): the parenthesis "(a case of `test_reconcile_resume.py`)", keeping the full stop.
- Section 14 (about line 1002): the whole sentence that starts "`test_no_delete_no_time.py` proves this statically" and ends "`refs/` and `templates/` are not matched."
- Section 16 table (about lines 1172, 1174 and 1175): the three whole rows whose first cell is `test_no_delete_no_time.py`, `test_reconcile_resume.py` and `test_inv001_fresh_state_root.py`.
- Row "C-0 write half" (about line 1253): the item `test_no_delete_no_time.py` and one comma in "Builds (files)", and in "Accepted when" the clause "`test_no_delete_no_time.py` passes, ..." up to "before the create);" with its trailing "; ".
- Row "C-2 Push with journal" (about line 1256): the clause "`test_inv001_fresh_state_root.py` passes;".
- Risk row 2 (about line 1339), "Mitigation" cell: the clause "`test_no_delete_no_time.py` with its static scan ..." up to its trailing "; ".

Do not touch the lines the audit lists as not candidates (about lines 119, 111, 639, 103 and 198).

Acceptance criteria:
- `grep -c "test_no_delete_no_time\|test_reconcile_resume\|test_inv001_fresh_state_root" docs/designs/sc-iteration-clickup.md` prints 0.
- Each design page table row that was edited has the same number of cells as the rows around it, and the whole table rows of section 16 are gone with their neighbours intact.
- `git diff --word-diff docs/designs/sc-iteration-clickup.md`, counting changed rows and lines and not hunks, shows 13 changed places in all: three whole rows removed (section 16) and ten lines shortened in place, one of them also changing "three parts" to "two parts" with the moved "; and" (F2).

## Task 5: Record the outcome in the result file and bring the mirrors in line

Depends on: Task 4

Append a closing paragraph to section "12. Medium follow-up" of `.dev/brainstorms/20261210-iteration-clickup-skill/result-strip-clickup.md`: what was changed in each of Parts A to E (files and the statements), what Part D found (none left, or what was changed), the line count of `docs/designs/sc-iteration-clickup.md` before and after, and the output of the checks of the source (`make sync-dev`, `make verify-sync`, `make lint-architecture`, `uv run ruff check src tests`, and the tests of both skills named in `./source.md`). Then run `make sync-dev` so the `.claude/` copies match `src/`.

Acceptance criteria:
- The result file's section 12 ends with that paragraph, written in plain English with no em dash, and it states the test counts passed and skipped from the actual run.
- `make verify-sync` prints "All components in sync." and `make lint-architecture` exits 0.
- `git status --short` shows no path under `.claude/` as staged (F5).
