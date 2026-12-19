---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-stripClickFollow-20261216-225504
version: "1"
priority: Medium
created_date: "2026-12-16"
---

# Follow-up of the ClickUp strip: six Medium and Note items

Source: ./source.md
Goal: The six listed items of the independent check are corrected: two session instructions are restored in `SKILL.md`, the command and its user guide entry show `--take-over` with the flags the driver requires, the user guide table row names the iteration records, the design page no longer describes `SKILL.md` as it was before the strip, and the scanner and codes negative tests are gone from the protocol test.

## Constraints

- The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), the data files and the templates are not changed. Delete, do not move. No new file and no size number used as a limit.
- Edit only `src/`, `tests/` and `docs/`. The `.claude/` mirrors are made by `make sync-dev` and are not edited by hand.
- No em dash and no en dash in any text written.
- `docs/user-guide/commands.md` line 492 and the file `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` are not edited.

## Phase 1: Skill and command text

## Task 1: Restore the two session instructions in SKILL.md

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` (M-1 of `./source.md`). In "The three waits", replace the sentence "When the clash comes from an iteration named in `receipt_imports`, no ruling is taken (`refs/intake.md`)." of the `E-CLK-ITERATION-KEY` bullet by a sentence that says: for a clash that comes from an iteration named in `receipt_imports`, the `DECISION NEEDED:` line offers no ruling line and carries no `next`, so do not offer the ruling line and do not relay the block's `next`; tell the person to correct that entry in the team file and start again (`refs/intake.md`). In the Error handling table, in the last cell of the row "Approvals and writes (not built in this version), and a task that no mapping holds", add that `E-CLK-UNMAPPED-MATCH` arrives as a finding in the block's `escalations`, so the session also prints its `told` sentence from `data/error-codes.json`. Change nothing else in the file.

Acceptance criteria:
- The `E-CLK-ITERATION-KEY` bullet says to withhold the ruling line and the block's `next` for a receipt-import clash (the `DECISION NEEDED:` line then offers no ruling line and carries no `next`) and to tell the person to correct the entry, and the words "relay the `escalations` ruling line" for the other case are still there.
- The approvals row says `E-CLK-UNMAPPED-MATCH` arrives as a finding in `escalations` and that its `told` sentence is printed; the row still names exactly the same six codes.
- `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py tests/skills/test_turn_end_marker.py -q` passes (every code is still once in the Codes column, and the Will Do and Will Not Do sections are unchanged).
- No wide dash and no path under `src/superclaude` is added to the file.

## Task 2: Write --take-over with its four flags in the command, its test and the user guide syntax

Edit `src/superclaude/commands/iteration-clickup.md` (N-4 of `./source.md`): the `--resume` line of the Usage code block, and the first cell of the `--resume` row of the forms table, write `[--take-over --source "<quoted words>" --by <person id> --channel chat|relay [--relayed-by <name>] --at <time>]` in place of `[--take-over]`; inside the table cell the pipe is written `\|`. Keep every other line of the command. Edit `tests/commands/test_iteration_clickup_command.py`: `TABLE_FORMS` takes the new table cell text and `USAGE_FLAGS` gains `--source`, `--by`, `--channel`, `--relayed-by` and `--at`; no other check changes. Edit `docs/user-guide/commands.md`: the `--resume` line of the Syntax block gets the same form (with an unescaped `|`).

Acceptance criteria:
- `uv run pytest tests/commands/test_iteration_clickup_command.py -q` passes, and `uv run ruff check` and `uv run ruff format --check` pass on that test file.
- The `--resume` form reads the same in the command's Usage block, the command's forms table (with `\|`) and the user guide Syntax block, and all three show `--source`, `--by`, `--channel`, `--at` and `--relayed-by`.
- The command's Boundaries, Activation and STOP rules are unchanged, and `make lint-architecture` still passes for `iteration-clickup`.
- `make sync-dev` then `make verify-sync` run without a new error after Tasks 1 and 2; stage only the `src/` side, never `.claude/`.
- Start state: none, launch path unchanged: src/superclaude/commands/iteration-clickup.md:77

## Phase 2: Docs

## Task 3: Name the iteration records in the user guide table row

Edit `docs/user-guide/commands.md` line 46, the table row of `/sc:iteration-clickup` (M-5 of `./source.md`): change "Writes only its run folder and one return contract file" to "Writes only its run folder, the iteration records under `state_root` and one return contract file". Change nothing else on that line.

Acceptance criteria:
- The row says "Writes only its run folder, the iteration records under `state_root` and one return contract file; nothing is written to ClickUp or GitHub in this version".
- Line 492 of the file, the words "on `master` after the `v6.1.0` tag", is unchanged.

## Task 4: Correct the paragraph of the design page that describes SKILL.md as it was

Edit `docs/designs/sc-iteration-clickup.md` (M-6 of `./source.md`). In the paragraph that starts "The protocol file" in section 4, delete or correct these three statements, so each is true of the current `SKILL.md` (the Rules list of `SKILL.md` has no rule about class A files, its Steps table has the rows S0 to S4 and S9, and the Error handling table has no sentence about S2 or S9 variants): "every class A file is a stub before any content" in the Rules list, "the step table S0 to S9: step, verb, ref, one line", and "a row says where a code's kind differs on a `--plan-run` start, at S2 or at S9". In the R13 row of section 17 correct the witness "protocol test (every step row has its check)" so it names only a check that exists (`test_state_root.py`). Keep every section number and heading and every other sentence.

Acceptance criteria:
- A grep of the page for "every class A file is a stub", "step table S0 to S9" and "every step row has its check" finds nothing, and the paragraph's statement about where a code's kind differs no longer promises a row for S2 or S9.
- The headings of the page are the same as before (`git diff` shows no heading line changed), so every "section N" reference still resolves.
- No wide dash is added, and `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` is unchanged.

## Phase 3: Tests

## Task 5: Remove the scanner and codes negative tests from the protocol test

Edit `tests/skills/test_iteration_clickup_protocol.py` (M-2 of `./source.md`). Delete the three negative tests of the codes check (`test_a_code_dropped_from_the_data_fails`, `test_a_code_added_to_the_data_only_fails`, `test_a_code_outside_the_table_in_a_ref_fails`) and every test from the text-rules block to the end of the file: the negative tests of the literals, `orca`, dash and write-verb, source-path, evidence-string, owner-file, imports, token-name, planning-names and git-ignore scanners, their paired passing tests on a copy, and the `repo_copy` fixture. Keep every `check_*` function, every positive test on the real skill folder (lines before the paired-negatives block), the `copy` fixture and the `_edit` and `_append` helpers, and every class A, class P and class B template negative test. Then remove the imports and module constants that nothing uses any more, so ruff is clean.

Acceptance criteria:
- `uv run pytest tests/skills/test_iteration_clickup_protocol.py -q` passes and `uv run ruff check` and `uv run ruff format --check` pass on the file.
- The file has no test that edits a copy of the skill to trip a scanner or the codes check, and still has the class A, P and B template negative tests and the 17 positive tests on the real skill.
- No import or constant of the file is unused, and `tests/skills/test_iteration_plan_protocol.py` still imports and is unchanged.
