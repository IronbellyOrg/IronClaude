model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T7.AC1 | Not missed: `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-071622/artifacts/retries/T7/review-2.md:3` says met. | Keep the option table and its test from attempt 2 unchanged (`attempt-2.diff:47-57` and `attempt-2.diff:216-229`). |
| T7.AC2 | Not missed: `review-2.md:4` says met. | Keep the server line and its test unchanged (`attempt-2.diff:13` and `attempt-2.diff:232-234`). |
| T7.AC3 | Not missed: `review-2.md:5` says met. The two failing tests (`extras-2.log:28-29`) list only lines of the skill file (`extras-2.log:5-12` and `extras-2.log:18-24`), and the plan gives those table rows to Task 13. | Keep the one added sentence and its test unchanged (`attempt-2.diff:133` and `attempt-2.diff:237-243`). |
| T7.AC4 | Not missed: `review-2.md:6` says met. | Keep the agreement test unchanged (`attempt-2.diff:246-256`). |
| T7.AC5 | Not missed: `review-2.md:7` says met. | Leave the argument-parsing step untouched (`attempt-2.diff:64` is unchanged context). |

**Why the task failed.** The fault is outside the five criteria, in the shell bullet of the tool list (`attempt-2.diff:94`).
- Both attempts described in their own words what the shell commands are for or limited to. Attempt 2 said six commands "handle the evidence folder and its files".
- That is false for `find` and `wc`, which work on the reviewed files (`src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:161` and `SKILL.md:163`), so the finding is supported.
- The attempt 2 test checks only that the names appear (`attempt-2.diff:267-274`), so it could not catch a false purpose.
- Do not use the reviewer's first example wording (`review-2.md:8`). It gives `date` and `jq` a purpose, but in the skill file those two words appear only on the permission line (`SKILL.md:4`). Use the reviewer's second option, which drops the purpose clause.

differs-by: The shell bullet states no purpose for any command, `git` and `gh` included. It gives only the program names from the skill's `allowed-tools` line, and a test requires the two sets of names to be equal.

steps:
1. Confirm that `/home/coder/workspaces/worktrees/IronClaude/issue-1793/src/superclaude/commands/auggie-review.md` and `/home/coder/workspaces/worktrees/IronClaude/issue-1793/tests/commands/test_auggie_review_engine.py` are back at the task's start state. Then re-apply `/home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-071622/artifacts/retries/T7/attempt-2.diff` to both. If it does not apply cleanly, copy its added and removed lines by hand. Do not reword anything except in steps 2 and 3.
2. In the command file, under `## Tool Coordination`, replace the whole bullet that starts `- **Bash (fixed commands only` (`attempt-2.diff:94`) with this one line. Add no purpose clause, no "fixed" and no wildcard remark:
   ```text
   - **Bash**: only the command forms on the skill's `allowed-tools` line, which use `git`, `gh`, `mkdir`, `find`, `wc`, `date`, `jq` and `printf`
   ```
3. In the test file, replace the whole function `test_command_bash_bullet_names_every_other_allowed_command` (`attempt-2.diff:267-274`) with the one below. `ALLOWED_TOOLS` and `_bullet` already exist in that file from Task 2.
   ```python
   def test_command_bash_bullet_names_exactly_the_allowed_programs():
       bullet = _bullet(COMMAND, "- **Bash**:")
       programs = set(re.findall(r"Bash\((\w+)", ALLOWED_TOOLS))
       assert set(re.findall(r"`([^`]+)`", bullet)) == programs | {"allowed-tools"}
       # No purpose clause: the skill is the only place that says what each is for.
       assert bullet.endswith("and `printf`")
   ```
4. Read the new bullet next to `SKILL.md:4` and confirm the eight program names match. Confirm that `handle the evidence folder` and `fixed commands only` no longer appear in the command file.
5. Run `uv run pytest tests/commands/test_auggie_review_engine.py tests/commands/test_auggie_review_revagent.py tests/commands/test_auggie_review_remediation_chain.py tests/skills/test_codegraph_adoption.py tests/pr_submit/test_static_grep.py tests/skills/test_worker_contract.py -v`. The only failures to accept are `test_every_write_verb_hit_is_classified` and `test_classification_table_has_no_stale_entries`, and only while they list nothing but lines of `SKILL.md`. Leave those for Task 13. I had no way to run tests, so neither the new test nor the re-applied diff has been run.
6. Check that the final diff touches only the two files and differs from attempt 2 only in the bullet and that one test. Do not edit `SKILL.md` or anything under `.claude/`.
