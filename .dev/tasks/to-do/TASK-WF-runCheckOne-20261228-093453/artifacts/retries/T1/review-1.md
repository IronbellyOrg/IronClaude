**Task 1 review (finish the runner so check 1 can be frozen and scored).** Three acceptance criteria are unmet, and one sentence in a file that gets frozen is false. I found no logic fault that would break or bias the frozen run.

## Acceptance criteria

All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1672`. `EXP` below means `.dev/eval-workspaces/exp-proof-checks`, and `PKG` means `.dev/tasks/to-do/TASK-WF-runCheckOne-20261228-093453`.

| Criterion | What it asks | Mark | Citation |
|---|---|---|---|
| T1.AC1 | A result line from another freeze is refused | met | `EXP/fix_removed/figures.py:19-22`, `EXP/tests/test_fix_removed.py:372-380` |
| T1.AC2 | Planted weak tests caught and median time are counted correctly | met | `EXP/fix_removed/figures.py:23-29`, `EXP/tests/test_fix_removed.py:383-397` |
| T1.AC3 | Readers see both code and tests, within the size limit | met | `EXP/fix_removed/check.py:43-61`, `EXP/tests/test_fix_removed.py:423-451` |
| T1.AC4 | Reader items build with a fake model caller and made-up history | unmet (F1.1) | `EXP/tests/test_fix_removed.py:454-462` |
| T1.AC5 | The coverage sentence names the four ways planted and the one not tested | met | `EXP/rules/fix_removed.json:10` |
| T1.AC6 | Before the freeze, the figures script fails with "no freeze file" | met | `EXP/common.py:84-85`, `EXP/fix_removed/figures.py:36-43`, `EXP/tests/test_fix_removed.py:400-404` |
| T1.AC7 | Experiment tests pass and the code style checker (ruff) is clean | unmet (F1.2) | `PKG/artifacts/t1-test.md:1-8` |
| T1.AC8 | The repository's full tests, style check and copy-sync check all pass | unmet (F1.3) | `PKG/artifacts/t1-make.md:2` |
| T1.AC9 | Reads no runtime id at start | met | `EXP/proof.py:192` |

## Findings

F1.1 ac=T1.AC4 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/tests/test_fix_removed.py:454 anchor="With a fake caller and made-up history, the reader items of check 1 build from a flagged row and `fix_removed/controls.json`" chk=y,n,n,n family=untested-read-path fix=add one test that builds an item from a flagged row with a made-up saved history and runs `readers.read` on it with the known items and a fake caller (about 10 lines): The only test copies a known item and relabels it as the flagged one (line 460). It uses no flagged row, no history and no fake caller. From reading the code I expect the path to work, but nothing runs it before the paid calls, and the code cannot be changed after the freeze.

F1.2 ac=T1.AC7 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-runCheckOne-20261228-093453/artifacts/t1-test.md:1 anchor="ruff is clean" chk=y,n,n,n family=missing-evidence fix=run ruff with the experiment folder named explicitly, check that it really examined files, and record the result: The evidence file holds only the test run. The full style check passed, but it skips everything under `.dev/` (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/pyproject.toml:175`), so nothing shows these files were checked.

F1.3 ac=T1.AC8 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-runCheckOne-20261228-093453/artifacts/t1-make.md:2 anchor="`make test`, `make lint` and `make verify-sync` pass" chk=y,n,n,n family=failing-gates fix=with the coordinator's word, refresh the local `.claude/` copies (`make sync-dev`), settle the other two problems below, then rerun and record: In the named log, the full tests exit 2 and the copy-sync check exits 2; only the style check exits 0. There are 10 test failures. Eight compare source files with stale `.claude/` copies and one is the copy-sync test itself. The tenth is a live command-line test stuck at a "Trust this folder?" prompt, which refreshing the copies will not fix. The sync check also reports an extra hook file (`freshness-file-changed.sh`) in `.claude/` that has no source. Removing it needs a go-ahead. None of these is in a file this task changed.

F1.4 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/fix_removed/PLAN.md:34 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/fix_removed/check.py:291 chk=n,y,n,n family=overstated-doc fix=change "for each test run" to "for each test run that finishes" (one line, before the freeze): The plan file says the log has one time line for each run with and without the fix. A run that hits the time limit or writes no result file raises an error inside the call at line 291, so the print at line 293 never happens. The slowest runs are the ones with no line. This plan file is fingerprinted by the freeze, so it cannot be corrected afterwards.

F1.5 ac=T1.AC1 at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/tests/test_fix_removed.py:373 anchor=none chk=n,n,n,n family=missing-red-record fix=optional: save the failing run next to the other evidence: There is no saved record of the test failing first. It must fail without the script, because it imports it inside the test, and file times show the test file is older than the script.

F1.6 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/fix_removed/controls.json:10 anchor=none chk=n,n,n,n family=known-item-clarity fix=add the `def heading(title):` line to items r4 and h4 before the freeze: Item h4 (a known harmless example) tests `heading()`, but the code shown never names that function. A reader can infer it, but one unclear known item can stop all reading.

F1.7 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/fix_removed/PLAN.md:25 anchor=none chk=n,n,n,n family=overstated-doc fix=say "can stop all reading", in the same edit as F1.4: One wrong answer is retried and then passed to a stand-in model (`/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/readers.py:137`). Reading stops only if all three tries are rejected.

I did not run any code or tests, could not compare against the start commit (no shell), and did not open the retries folder. The main risk is that anything wrong in the hashed files (F1.4, F1.6, F1.7, or whatever the F1.1 test turns up) can only be fixed before the freeze.
