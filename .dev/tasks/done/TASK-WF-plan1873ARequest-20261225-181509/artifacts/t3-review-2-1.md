**Earlier blocking finding**

F1.2 resolved

The base finding record no longer carries any of the three two-step-review fields (`safety_tag`, `signals`, `disprove_outcome`), at `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:12-23`, and the accepted case at line 96 uses it unchanged. I made `signals` and `disprove_outcome` required in a temporary copy of the folder, and that case then failed.

**Acceptance criteria**

All paths below are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/`. "Tests" means `eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py`, and "code" means `eval-workspaces/exp-find-then-disprove/ftd/formats.py`.

- **T3.AC1 (finding tests): met.** Tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:97-99` and `:120-126`. Code: `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:68-78` and `:181-183`.
- **T3.AC2 (call entry tests): met.** Tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:108-113`, `:129-134` and `:161-162`. Code, including the required comment on a null reply identifier: `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:241-255`.
- **T3.AC3 (repeat row tests): met.** Tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:106-107`, `:140-147` and `:163-166`. Code: `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:224-235`.
- **T3.AC4 (short finding tests): met.** Tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:115-116` and `:154-159`. Code: `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:201-213`.
- **T3.AC5 (one table of values outside the listed sets): met.** Tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:127-128`, `:135-137`, `:148-152` and `:158`.
- **T3.AC6 (unknown key kept, identical bytes on rewrite): met.** Tests: `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:114`, `:175-183` and `:192-196`. Code: `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:102-105`.
- **T3.AC7 (saved failing and passing runs): met.** `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t3-red.txt:1-18` and `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-plan1873ARequest-20261225-181509/artifacts/t3-green.txt:1-6`. My run on a temporary copy also gave 107 passed.

**Findings**

F2.1 ac=T3.AC5 at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:148 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:229 chk=n,n,n,n family=test-not-isolating fix=For the bad `arm` value use an arm A row (no `b_today`), and for the bad `state` value use a failed row that keeps its reason and class: The tests for a bad `arm` and a bad `state` are refused by a second rule as well. With either listed-set check removed, all 107 tests still pass. The code is correct today.

F2.2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:157 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:208 chk=n,n,n,n family=untested-rule fix=Add refused cases for a string in `find_tag`, `cites_added_line` and `scored`, and for a failed status without `reason`: No test notices if any of these four checks is removed. The acceptance criteria do not ask for these cases, and the code is correct today.

I changed no repository file; the probes ran on a copy in `/tmp` that was then removed. I did not re-create the earlier failing run, so I checked only its saved record, and I did not recount the whole change against the 1,500-line limit, which belongs to Task 5.
