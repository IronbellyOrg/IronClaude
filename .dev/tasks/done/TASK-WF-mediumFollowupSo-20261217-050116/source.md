# Medium follow-up of the ClickUp skill: source for the plan

Branch `clayphi/iteration-clickup-build-c1`, pull request 1430. Order from Clay: fix, do not ask. Plain English, no em dashes, no size number as a limit anywhere. The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), the data files and the templates are not changed, except that the tests that compare text with them are updated where a text changes. Never stage `.claude/`. After the edits run `make sync-dev`, `make verify-sync`, `make lint-architecture`, `uv run ruff check src tests`, and the tests of both skills (`tests/skills/iteration_clickup`, `tests/skills/iteration_plan`, `tests/skills/test_iteration_clickup_protocol.py`, `tests/skills/test_iteration_clickup_return_contract.py`, `tests/commands/test_iteration_clickup_command.py`, `tests/skills/test_iteration_plan_protocol.py`, `tests/commands/test_iteration_plan_command.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_turn_end_marker.py`). The files are under `src/superclaude/skills/sc-iteration-clickup-protocol/` (`SKILL.md`, `refs/`) and `src/superclaude/commands/iteration-clickup.md`; edit only `src/` (the `.claude/` copies come from `make sync-dev`).

## Part A: Will Do and Will Not Do say what this version does (M-3)

`SKILL.md` has `## Will Do` and `## Will Not Do`; the command has `**Will:**` and `**Will Not:**` under `## Boundaries`. A test (`tests/commands/test_iteration_clickup_command.py`, the Boundaries parity test) requires the command's bullets to equal the skill's word for word, so both files get the same new text.

Will Do, bullets 2 to 5 describe writes this version does not make. Replace those four bullets, keeping bullet 1 and the last bullet (the return contract) as they are, with these four, in this order:

- Answer a request for an approval or a write with the fixed sentence that says it is not built in this version, and write nothing to ClickUp or GitHub.
- Keep the iteration key, the imported receipts and the events of each run in the journal under the team's shared `state_root`.
- Report, as a finding of the preview, a task in ClickUp that looks like one of its items but that no mapping or imported receipt holds.
- Offer in the preview to close an old item with a comment that states each story's outcome, and close nothing in this version.

Will Not Do, the first bullet: replace "Delete anything in ClickUp, except the one scratch task of the build's first probe after the owner's own `probe-delete` line, or touch logged time." with "Delete anything in ClickUp or touch logged time." Replace the second bullet "Write to ClickUp during a `--plan-run` start, or before the matching approval line is recorded." with "Write to ClickUp; this version has no approval or write step." Leave every other Will Not Do bullet as it is.

Do not name `probe-delete` in `SKILL.md` or the command afterwards; check with a search that no test asserts the old text (`grep -rn "probe-delete" tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py`). Update any test that does.

## Part B: the planning skill does not call this command in this version (M-4)

The planning skill's `refs/return-contract.md` says that this version does not call the ClickUp skill. Change every statement that says the planning skill's wave 13 calls this command, in these places (find them with `grep -n "wave 13" ...` first and use the lines you find, not the numbers below):

- `src/superclaude/commands/iteration-clickup.md`: the Triggers sentence (line 21) loses "or the planning skill's wave 13 calls it through the Skill tool" and keeps the rest; the sentence under the Usage examples (line 50) "The first line is the call the planning skill's wave 13 makes." becomes "The first line starts a run; the planning skill does not call it in this version."; the Related Commands row for `/sc:iteration-plan` (line 97) becomes "Makes the plan this command reads; the planning skill does not call this command in this version; this command plans nothing".
- `SKILL.md`: line 55 "The planning skill's wave 13 uses this form only." becomes "A later version of the planning skill will call this form only; this version does not."; line 76 "A call from the planning skill's wave 13 prints the block ..." becomes "A call from another skill prints the block and returns with no `DECISION NEEDED:` line: the wait travels in the contract file." (keep the rest of that paragraph).
- `docs/user-guide/commands.md`: in the `/sc:iteration-clickup` section the Related line "(makes the plan this command reads and calls it at its last wave)" becomes "(makes the plan this command reads; it does not call this command in this version)".
- After the edits, search all of `src/superclaude/commands/iteration-clickup.md`, `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md`, `src/superclaude/skills/sc-iteration-clickup-protocol/refs/` and the user guide section for any other "wave 13" or "calls it" statement and make it say the same.
- Do not edit `docs/designs/sc-iteration-clickup.md` for this part: the design page states what the design plans.

## Part C: drop prose that restates what a template or the driver decides (M-7)

Keep what the session does or says; drop what the driver, a template or a data file already decides. Edit these only:

1. `refs/return-contract.md`, section "The result block": keep the first sentence (which verbs print a block, last), the root key and the list of the ten key names with nothing after each name except the one-line meaning of `step`, `preview`, `waits`, `escalations`, `stop` and `next`; drop the explanation of `codes` and of the nine counts and the sentence about `reassign` and `leave`; keep the sentence that lists the five `outcome` words.
2. `refs/return-contract.md`, section "The contract file": replace the key list and the table of outcomes and `worker_status` values with two sentences: the driver writes `<planning run dir>/clickup/return-contract.yaml` on a `--plan-run` start and the session reads and writes nothing there; its fields are in `scripts/lib/state.py` and pinned by `tests/skills/test_iteration_clickup_return_contract.py`.
3. `refs/texts.md`, section "1. texts --prepare": keep the command and the sentence "On success it prints `ITERCLICK texts ok agent=<name>`. The step has not ended."; drop what the command writes and the clause about asking the planning skill's driver to guard the step. In section "3. texts --check" keep the three result bullets; drop the clause "checks that the worker changed nothing but its stub and judges each block of text".
4. `refs/preview.md`: delete the section "## The parts of preview.md" (the five parts) and shorten "## What the person finds" to one sentence that names the three files; keep the sentence that none of them is Read by the session and that their paths are relayed, and keep the last paragraph about the approval-lines block.
5. `docs/user-guide/commands.md`, the paragraph "**What it does:**" of the `/sc:iteration-clickup` section: replace it with a shorter paragraph that keeps these facts and nothing else: a driver script does every step that can be counted or checked (team file, token, planning run, live ClickUp and GitHub, the wanted items, the rollover review, the preview files); one guarded worker writes two short fields per item and scripts check them; the run ends with a preview and a result block, and on a `--plan-run` start the return contract file is written in the planning run folder. The last sentence of the old paragraph says a real run can stop at the text step with `E-CLK-WORKER-STALLED`; replace it with: "Until the planning skill's worker verb takes the request this skill makes, setup stops at the start with `E-CLK-NEEDS-PLAN-SKILL` (`missing=worker-form`)."
6. `SKILL.md`, the Rules bullet "A verb with `--run` takes the folder ... optional `-<n>`." keeps its first sentence and the instruction to take the run id from `run=` of the first line that prints it (or the one the person gave); drop the description of how `<key>` is derived from the run id (the driver prints `key=` after `intake`).

After Part C, search the three refs for sentences that still describe what a driver verb writes or decides, and drop them only if they name nothing the session must do or say.

## Part D: leftovers of M-5 and M-6

Check, and change only if a statement is false: the user guide table row for `/sc:iteration-clickup` (it must say the run folder, the iteration records under `state_root` and one return contract file are written, and nothing to ClickUp or GitHub), and the design page paragraph "The protocol file" in section 4 (it must match the headings of `SKILL.md`: Files of this skill, Rules, Steps, The three waits, Result block, Error handling, Will Do, Will Not Do). Record in the result file that none was left, or what was changed.

## Part E: delete from the design page every statement about files, tests or tables that are not on disk

The page is `docs/designs/sc-iteration-clickup.md`. The list of deletions was made by a fresh reader and is in `.dev/brainstorms/20261210-iteration-clickup-skill/result-strip-clickup.md`, section 12.1, with the page line of each; the reader's own report with the checks is `/tmp/clk-impl/design-deletions.md` (if it is gone, re-check each name with `find`). Find each statement by its text, not only by the line number, because line numbers move after an edit above them. Delete exactly these 13 and nothing else:

1. Line 70, row D7: the clause "`test_inv001_fresh_state_root.py` pins it" with its leading "; ".
2. Line 261, row of `templates/build/close-comment.md`: the name `test_no_delete_no_time.py` and its separating comma in the "Checked by" cell.
3. Line 266, row of `templates/build/probe-results.md`: the name `test_no_delete_no_time.py` and its separating "; " in the "Checked by" cell.
4. Line 508: the third part of the pre-create search (the clause with `test_inv001_fresh_state_root.py`), and change "three parts" to "two parts" with the "; and" moved so the sentence reads correctly.
5. Line 512: the parenthesis "(each row is a case of `test_reconcile_resume.py`)".
6. Line 534: the parenthesis "(a case of `test_reconcile_resume.py`)", keeping the full stop.
7. Line 1002: the whole sentence that starts "`test_no_delete_no_time.py` proves this statically" (it ends "... `refs/` and `templates/` are not matched.").
8. Line 1172: the whole table row whose first cell is `test_no_delete_no_time.py`.
9. Line 1174: the whole table row whose first cell is `test_reconcile_resume.py`.
10. Line 1175: the whole table row whose first cell is `test_inv001_fresh_state_root.py`.
11. Line 1253, row "C-0 write half": the item `test_no_delete_no_time.py` (and one comma) in "Builds (files)", and in "Accepted when" the clause "`test_no_delete_no_time.py` passes, ..." up to "before the create);" with its trailing "; ".
12. Line 1256, row "C-2 Push with journal": the clause "`test_inv001_fresh_state_root.py` passes;".
13. Line 1339, risk row 2, "Mitigation" cell: the clause "`test_no_delete_no_time.py` with its static scan ..." up to its trailing "; ".

After the deletions, `grep -c "test_no_delete_no_time\|test_reconcile_resume\|test_inv001_fresh_state_root" docs/designs/sc-iteration-clickup.md` must print 0, and every table the edits touch must still have the same number of cells per row. Do not touch the lines the report lists as "looked absent, but not a candidate" (119, 111, 639, 103, 198).

## Acceptance

All five parts are done as written, the checks listed at the top pass, and the result file section 12 has a closing paragraph with what was changed and the check output. The new text names no number as a limit and uses no em dash.

## Revision 1

- Replaces package: TASK-WF-mediumFollowupSo-20261217-045116 (archived under .dev/tasks/archive/TASK-WF-mediumFollowupSo-20261217-045116/)
- Review report: .dev/tasks/archive/TASK-WF-mediumFollowupSo-20261217-045116/artifacts/review-1-REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-mediumFollowupSo-20261217-045822 (archived under .dev/tasks/archive/TASK-WF-mediumFollowupSo-20261217-045822/)
- Review report: .dev/tasks/archive/TASK-WF-mediumFollowupSo-20261217-045822/artifacts/review-2-REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
