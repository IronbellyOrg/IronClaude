model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | Why earlier attempts missed it (path:line) | Change |
|---|---|---|
| T12.AC1 | The six Nesting rows were written from memory and then patched only where a reviewer pointed, so each pass left other paraphrases behind. **Workflow row:** attempt-2.diff:18 swaps the field names `reflect_status` and `reflect_report_path` from source.md:215 for descriptions (review-2.md:7). The implementer dropped them on purpose because he read "no row names reflect" as "no row may contain the letters reflect". The design's own test text, source.md:757, says the same "no row names ... reflect" while its own row, source.md:215, holds both fields. So the phrase means the callee `/sc:reflect` (the "Not nested" list, source.md:258). It does not mean the field names. The same row also says "the package contract's `review_verdict: FAIL`" where source.md:215 says "the package contract `review_verdict: FAIL`". No reviewer flagged that one yet. **Gate row:** the Callee cell at attempt-2.diff:20 says "the plan gate of the workflow skill" where source.md:217 says "workflow's plan gate script" (review-2.md:8). **pr-submit row:** attempt-2.diff:21 says "anywhere the creator looks" where source.md:218 says "reads" (review-2.md:9). | Replace each of the six rows with the matching line from source.md:213-218, pasted unchanged. Then apply only the ten fixes in the "allowed changes" list (step 2), one Edit each. Keep `reflect_status` and `reflect_report_path`. Drop only the pointer `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md:16,36` (line pointers are banned in shipped text, source.md:912). |
| T12.AC2 | The reviewer marked it met (review-2.md:3), but two error rows still change words beyond the allowed swaps. **E-SKC-OWNERSHIP row:** attempt-2.diff:98 adds "ownership" to "under the rule of section 2.6". **E-SKC-PUSH row:** attempt-2.diff:101 writes "the current branch is one named by". The design text at source.md:293 is "the branch is `master`, `main` or `integration`", so only the branch names should be replaced. This is the same kind of drift that failed this task twice. | Rebuild each of the 20 rows from source.md:280-299. Delete the fourth column ("Used in"). Apply only the swaps in the step 4 list. Keep row 1 exactly as attempt-2.diff:88 has it, because the task asks for the roles-file and protected-list wording there and two reviews accepted it. |
| T12.AC3 | Met (review-2.md:4). The result block at attempt-2.diff:51-76 matches source.md:319-344, and attempt 2 restored the review line. | No change. Only check it again (step 6). |
| T12.AC4 | Met (review-2.md:5). One spot is still at risk: the first Will Not Do item, attempt-2.diff:127, turns source.md:536 "on a detached HEAD, `master`, `main` or `integration`" into "on a detached HEAD or a branch named ...", which changes a comma to "or". | Swap only the three branch names for the protected-branch phrase and keep the comma. Leave every other item as it is: they match source.md:520-550 apart from the allowed swaps (the pointer "(section 2.2)" and the commit command rewritten without its command text). |
| T12.AC5 | Never run: extras-2.log:2 says no checks ran for this task because it touches only Markdown. | After the edits, run `uv run pytest tests/identity/test_no_typed_names.py tests/skills/test_turn_end_marker.py -q`. The parent runs it if the executor has no Bash. |

differs-by: The rows are no longer typed in the executor's own words and fixed one finding at a time. Each exact-text row is first pasted unchanged from source.md. Each allowed change is then made as its own Edit, whose old text is the design's own words, taken from a fixed list. Anything the list does not name keeps the design's wording, and an Edit that cannot find its old text shows at once where the paste differs.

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

Files: /home/coder/workspaces/worktrees/IronClaude/issue-1572/src/superclaude/skills/sc-skill-creator-protocol/SKILL.md, /home/coder/workspaces/worktrees/IronClaude/issue-1572/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/source.md

I did not compare the "Rules the table carries" bullets or the `## Changing this skill` steps word by word against the design. Both rewrite the design's prose by necessity and two reviews accepted them. A stricter reviewer could still flag a bullet that was paraphrased.
