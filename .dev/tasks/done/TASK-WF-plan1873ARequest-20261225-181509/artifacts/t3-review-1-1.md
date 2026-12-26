**Earlier blocking findings:** none, because this is the first review.

**Marks**

All seven acceptance criteria are met.

- T3.AC1 (finding record): met. T3.AC1@/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:100-102 and :121-127; code at /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:68-78 and :181-183.
- T3.AC2 (call entry): met. T3.AC2@/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:109-114, :130-134 and :162-163.
- T3.AC3 (repeat row): met. T3.AC3@/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:107-108, :135, :141-148 and :163-167; code at /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:224-235.
- T3.AC4 (short finding): met. T3.AC4@/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:116-117 and :155-160.
- T3.AC5 (one table of values outside the listed sets): met, with the weakness in F1.1. T3.AC5@/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:128-129, :136-138, :149-153, :159 and :187-190.
- T3.AC6 (unknown key kept, byte-identical rewrite): met. T3.AC6@/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:115, :176-184 and :193-197.
- T3.AC7 (saved failing and passing runs): met. T3.AC7@/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t3-red.txt:1-18 and /home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t3-green.txt:1-6. I reproduced both counts: 82 failed and 23 passed with the old code, 105 passed with the new code.

**Findings**

F1.1 ac=T3.AC5 at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:149 anchor="refuses one value outside the listed set for each of `arm`, `repeat`, `state`" chk=n,n,n,n family=test-passes-without-check fix=Build the bad `arm` value on the arm A row (`arm_a_row`) and the bad `state` value on the failed row (`failed_row`), so only the listed-set check can refuse them: The tests for `arm` and `state` still pass with their checks removed (I tried both, 105 passed each time). Another rule refuses the same record: arm "C" still carries `b_today`, and state "done" has no reason or class. The code itself is correct today.

F1.2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:104 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:24 chk=n,y,n,n family=test-label-overstates fix=Remove all three of `safety_tag`, `signals` and `disprove_outcome` in that accepted case: The case is named "finding: without the two-step fields" but removes only `safety_tag`; `signals` and `disprove_outcome` stay in the record. Making those two required leaves all 105 tests passing, so nothing tests the task's "none is required" rule for them. The code itself is correct today.

F1.3 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:41 anchor="`seconds` (a number or null)" chk=n,n,n,n family=non-finite-number fix=Refuse NaN and infinity in `_number` (`math.isfinite`): The reader accepts `"seconds": NaN` or `Infinity`, but the writer then refuses the same record with a plain `ValueError`. The program's own writer cannot create such a file, so only a hand-edited or outside file would contain one.

**Not checked, and one risk:** I ran the tests and the check-removal trials on a temporary copy under `/tmp`, since deleted, and changed no repository file. The experiment folder is now at 1,370 lines, and the label and check formats, their tests and the README are still to come, so the plan's 1,500-line stop limit may well be reached.
