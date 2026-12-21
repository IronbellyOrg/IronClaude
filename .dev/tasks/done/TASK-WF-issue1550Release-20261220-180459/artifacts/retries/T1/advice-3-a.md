model: claude-opus-5-5 family: claude rung: top launch: opus
ladder entry: escalation 1, adviser A (executor family Claude, executor tier unknown, so the top rung T1Model01)
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | Not missed. The review marks it met (review-2.md:4), with the flag at attempt-2.diff:62, 70-72 and 80. | None. Keep the attempt-2 `parse_flags` change as it is. |
| T1.AC2 | Not missed. The review marks it met (review-2.md:5). In full mode the function returns before changing anything (attempt-2.diff:107). | None. |
| T1.AC3 | Not missed. The review marks it met (review-2.md:6). The code reads only `.safety` (attempt-2.diff:111 and 119), and the guard runs before `ROWS_JSON` changes (attempt-2.diff:117-118). | None. |
| T1.AC4 | Both attempts added the code line `refuse mode_conflict` (attempt-2.diff:118) but kept every edit out of the skill's own text. The implementer said so on purpose (approach-2.md:6). The test collects every token that a script refuses with, read from the code lines of the scripts (tests/skills/test_release_testing_protocol.py:205-216). It then requires each token to appear inside a backtick span of one of the seven skill text files (tests/skills/test_release_testing_protocol.py:151-153 and 821-829). So the test fails on `['mode_conflict']` (extras-2.log:10-12, review-2.md:9). The other tokens that `common.sh` refuses with are named in the error table of `SKILL.md`, for example `bad_catalogue` at src/superclaude/skills/sc-release-testing-protocol/SKILL.md:133. | Add one row to the error table of `SKILL.md`, directly after the `bad_catalogue` row at SKILL.md:133. It covers only the refusal Task 1 builds: a fast parent that already holds a test issue for a row that is not a safety row (plan :37 (a)). The wording comes from the second half of Task 4's row text (plan :94). |
| T1.AC5 | Not missed. The review marks it met (review-2.md:8). `tests_mode` reads only its argument (attempt-2.diff:91-97). | None. |

differs-by: Task 1 itself names `mode_conflict` in the skill text by adding the select_rows half of Task 4's error-table row now. Both earlier attempts refused to touch any skill text and left the protocol test failing (approach-2.md:6).

steps:
1. Keep the attempt-2 tree as it is: the `common.sh` changes and the line-number-only edit to `docs/testing/release/a6-baseline.md`.
2. In `/home/coder/workspaces/worktrees/IronClaude/issue-1550/src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, insert this row directly below the `REFUSE bad_catalogue` row (line 133). Use no em or en dashes, and do not restate any script command:
   `| \`REFUSE mode_conflict\`: a fast parent holds a test issue for a row that is not a safety row | Nothing was written. Rerunning and closing the stray issue do not clear it: the owner drops the candidate (\`refs/promote.md\`) or detaches the stray sub-issue | Yes |`
   The Stops? cell starts with `Yes`. That keeps it out of the "No" rows pattern at tests/skills/test_release_testing_protocol.py:712, and no test pins the row count or order of this table.
3. Record in the task's approach note that Task 4 should widen this same row instead of adding a second one. Task 4 adds the case where the parent's mode differs from the one the owner asked for (which Task 2's `open` refusal produces) and the `NO-GO` sentence from plan :94. That keeps the plan's "one error-table row".
4. Run `make sync-dev`, then `make verify-sync`. Stage no `.claude/` path.
5. Run `uv run pytest tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_baselines.py tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_record.py tests/commands/test_release_testing_command.py -q`. Expect `test_every_refusal_token_of_the_scripts_is_named_in_the_text` to pass now. The new row is table prose, not a fenced code block, so the a6 baseline scan does not read it (docs/testing/release/a6-baseline.md:7).

I did not run any tests; this is read-only advice. Two risks:
- **Separate permissions failure:** `test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n` fails for another reason. The review found every script in this worktree on disk with permission 700, not 755 (review-2.md:7). This change will not fix that, so the full T1.AC4 run may still show that one failure.
- **Task 4 overlap:** Task 4's reviewer must accept that the row already exists and only gets widened.
