pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 12: Write `SKILL.md`, part B: nesting, result, errors, Will Do, Will Not Do, changing
Acceptance criteria:
- `## Nesting` has exactly six rows whose calls match section 2.3 character for character except the base value; no row names recommend, spec-panel, reflect or git; implement has neither `--unattended` nor `--commit-tasks`.
- `## Error handling` has 20 rows (`E-SKC-` and `W-SKC-` codes of section 2.4), each code is used outside the table in `SKILL.md`, a ref or the script, and the table's rule sentence matches section 2.4.
- The result block has the keys `status`, `stop`, `wave`, `run_folder`, `command`, `complexity`, `brainstorm_depth`, `workflow_depth`, `spec`, `plan`, `review`, `ledger`, `commit`, `branch`, `pull_request`, `pr_submit_status`, `pr_submit_reason`, `pr_submit_log`, `draft_guard`, `shared_files`, `left_out`, `write_scope` and `warnings`.
- `## Will Do` and `## Will Not Do` hold the items of section 2.7 (worker acceptance with automatic transfer, exclusive-use, no unattended mode, no second pull request, stage all of `.dev/tasks` and commit only the approved set), and the file holds no `DECISION NEEDED:` text and no typed branch name.
- `uv run pytest tests/identity/test_no_typed_names.py tests/skills/test_turn_end_marker.py -q` passes.
AC ids in bullet order: T12.AC1, T12.AC2, T12.AC3, T12.AC4, T12.AC5
Steps:
1. Read source.md:211-218 and SKILL.md `## Nesting`. Leave part A (everything above `## Nesting`) untouched. For each of the six table rows, make one Edit: the old text is the current row line, the new text is the matching source.md line (213, 214, 215, 216, 217, 218) copied exactly.
2. Apply the allowed changes to those rows, one Edit each, with the old text taken from the design wording:
   1. Line 213: `(table "When a wave counts as finished" below)` becomes `(table "When a wave counts as finished" under `## Resume`)`.
   2. Line 215: `(section 4)` becomes `(see `## Resume`)`.
   3. Line 215: delete `, `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:16,36`` (the leading comma and space go too). The rest of that wording stays, including `reflect_status`, `reflect_report_path` and "the package contract `review_verdict: FAIL`".
   4. Line 215: `coverage requirements of section 2.2 are met` becomes `coverage requirements of table "From need to working result" under `## Waves` are met`.
   5. Line 216: delete `, `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:82``.
   6. Line 217: `origin/integration` becomes `origin/<development-branch>`. The Callee cell stays `workflow's plan gate script`.
   7. Line 218: `--base integration` becomes `--base <development-branch>`.
   8. Line 218: `; section 2.6, "Wave 7 procedure")` becomes `; `refs/submit.md`, wave 7)`. "anywhere the creator reads" stays.
   9. Line 218: `(table "What a wave 7 stop prints" below)` becomes `(table "What a wave 7 stop prints" of `refs/submit.md`)`.
   10. Line 218: `(the identification rule below)` becomes `(the identification rule of `refs/submit.md`)`.
3. In the "Rules the table carries" bullets, change "anywhere the creator looks" (attempt-2.diff:33) to "anywhere the creator reads", as source.md:230 has it. This is the same drift as finding F2.3. Leave the other bullets alone: they only drop citations and labels and reword write commands, and both reviews accepted that.
4. In `## Error handling`, make two Edits:
   - E-SKC-OWNERSHIP row: `under the ownership rule of `## Resume`` becomes `under the rule of `## Resume``.
   - E-SKC-PUSH row: `the current branch is one named by a role of the roles file or by the shared protected-branch list` becomes `the branch is a branch named by a role of the roles file or by the shared protected-branch list`.
   Then read every other row against source.md:281-299. The only allowed differences are:
   - the "Used in" column is gone;
   - a section pointer is rewritten as a heading or as `refs/submit.md`, or deleted;
   - "(owner question 14, settled: option (a))" is deleted;
   - the branch phrase replaces the three branch names.
   Revert any other difference to the design wording.
5. In `## Will Not Do`, make the first item read `- Run outside an IronClaude checkout, or on a detached HEAD, a branch named by a role of the roles file or by the shared protected-branch list.`
6. Check by searching SKILL.md. Each search below must find nothing from `## Nesting` down:
   - `section [0-9]`
   - `\.md:[0-9]`
   - `integration`
   - ` below\)`
   - `creator looks`
   - `review of the package contract`
   - `plan gate of the workflow skill`
   - `contract's .review_verdict`
   - `ownership rule of`
   - `current branch is one`

   Each search below must find exactly one line inside the Nesting table:
   - `reflect_report_path`
   - `workflow's plan gate script`
   - `anywhere the creator reads;`

   The table must still have exactly six rows, and the error table exactly 20.
7. Run `uv run pytest tests/identity/test_no_typed_names.py tests/skills/test_turn_end_marker.py -q`.
differs-by: The rows are no longer typed in the executor's own words and fixed one finding at a time. Each exact-text row is first pasted unchanged from source.md. Each allowed change is then made as its own Edit, whose old text is the design's own words, taken from a fixed list. Anything the list does not name keeps the design's wording, and an Edit that cannot find its old text shows at once where the paste differs.
