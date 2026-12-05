start=405d891919fb47d49f0bb36ba879b23199661055 tree=f29527dee7bdb35a5089ddbc82558c67065fa120
**Acceptance criteria**

- **T13.AC1 met.**
  - The new test is at `/home/coder/workspaces/worktrees/IronClaude/issue-1168/tests/commands/test_worktrees_command.py:178-187`.
  - The failing run before the fix is recorded at `/home/coder/workspaces/worktrees/IronClaude/issue-1168/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t13-red.log:7`. It shows `assert 0 == 2`, with 1 failed and 19 passed.
  - The full run after the fix passes; `t13-test.log:6-8` in the same folder shows 20 tests in `test_worktrees_command.py` and 1391 passed overall.
  - The two existing tests the criterion names are unchanged: `test_the_rule_changes_under_as_are_one_shared_block_in_both_surfaces` at `test_worktrees_command.py:164-168` and `test_the_shared_block_matches_the_script` at `test_worktrees_command.py:190-197`.
- **T13.AC2 met.**
  - The new sentence appears once in the `--as` row at `/home/coder/workspaces/worktrees/IronClaude/issue-1168/docs/user-guide/commands.md:661` and once in the eight-rules paragraph at `commands.md:664`.
  - A search of the whole guide finds it on only those two lines.
  - It names the failed process scan. That matches the script: the save stops on rules 1 to 5 at `/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py:5033`, on a failed scan at `worktree_cleanup.py:5040-5046`, and on a process inside at `worktree_cleanup.py:5047-5055`.
  - The save path in `worktree_cleanup.py:5056-5085` never checks rule 7 (the idle floor, `_rule7` at `worktree_cleanup.py:2182`) or rule 8 (pinning, `_rule8` at `worktree_cleanup.py:2196`), so "never block a save" is true.
  - The shared rules block `RULES_UNDER_AS` is still word for word in `commands.md:664`. The command file `src/superclaude/commands/worktrees.md` is not in the diff.
- **T13.AC3 met.**
  - `ruff check` prints "All checks passed!" (`t13-lint.log:1`) and the test run passes (`t13-test.log:8`).
  - `ruff format --check` lists 6 files it would reformat (`t13-lint.log:12`). All 6 are `src/` files this change does not touch. The test file is already in ruff's own wrapped style. I could not run the check at the start commit, so "these 6 were already like this before" is not verified.


F1.1 sev=note trigger=none first=A1 origin=new ac=T13.AC1 at=/home/coder/workspaces/worktrees/IronClaude/issue-1168/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t13-red.log:5 anchor=n/a chk=n,n,n,n family=evidence-form fix=none needed; optionally re-capture the red log against the final formatted test text: The red log shows the count assert on one line at 181, but the committed test wraps it across lines 181-183 (ruff's formatting). The check is the same, so the evidence is still valid. This is a difference of form only.
F1.2 sev=note trigger=none first=A1 origin=new ac=T13.AC3 at=/home/coder/workspaces/worktrees/IronClaude/issue-1168/.dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t13-lint.log:12 anchor=n/a chk=n,n,n,n family=gate-preexisting fix=none in this task; the 6 `src/` files are out of scope: `ruff format --check src/ tests/` does not exit clean because of 6 `src/` files outside this change. Nothing this task changed is in that list, and the scope rule ("Nothing else changes") forbids fixing them here.
