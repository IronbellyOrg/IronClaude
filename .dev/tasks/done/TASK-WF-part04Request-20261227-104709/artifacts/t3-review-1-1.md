**Earlier blocking findings:** none. This is the first review.

**Acceptance criteria**

| AC | Mark | Citations |
|---|---|---|
| T3.AC1: which cases count, and how failed or unverifiable repeats score | met | `.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py:95`, `:108-113`; `.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:115`, `:124`, `:136` |
| T3.AC2: two of three, and what a reader's "yes" or "no" counts for | met | `ftd/robustness.py:108-110`, `:139-140`; `tests/test_counts.py:144`, `:152`, `:160`, `:166` |
| T3.AC3: a missing label gives no verdict | met | `ftd/robustness.py:97-101`, `:108-116`; `tests/test_counts.py:184`, `:194` |
| T3.AC4: token sums and stand-ins for timed-out calls | met | `ftd/robustness.py:80-89`, `:119-130`, `:149-152`; `tests/test_counts.py:206`, `:214` |
| T3.AC5: the two security miss counts and the dismissed-security count | met | `ftd/robustness.py:114-116`, `:158-160`; `tests/test_counts.py:253`, `:263` |
| T3.AC6: a test for each stop rule | unmet (F1.1) | `tests/test_counts.py:289` |
| T3.AC7: saved failing and passing runs | met | `.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t3-red.md:2-4`; `.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t3-green.md:2-3`, `:8` |

Short paths in the table are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/`. Paths starting with `.dev/` are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/`.

**Findings**

F1.1 ac=T3.AC6 at=.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:289 anchor="Each stop of D6 and D7 has a test" chk=y,n,n,n family=test-does-not-exercise-stop fix=Add a real second copy of a row and keep the original, for example `made.rows["extra"] = dict(made.rows["p1", "A", 2])`, then expect `ScoreError`. covers="Each stop of D6 and D7 has a test": The test for a doubled row still passes if the doubled-row check is deleted. It renumbers repeat 1 to repeat 2, so the label written for repeat 1 no longer matches any finding. The label check then raises the same error type (`ftd/catch.py:56-57`). Without `or key in kept` at `ftd/robustness.py:34`, the real repeat 2 row silently overwrites the renumbered one, and the test still sees `ScoreError`. The product code is correct today, but nothing tests that stop. I traced this by reading the code, not by running it.

F1.2 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py:17 anchor="from the case list, the repeat rows and the labels" chk=n,n,n,n family=check-record-stop-belongs-to-task-4 fix=In Task 4, make `verdict` stop on a check record from another study or root hash, and test it: The plan's stop rule also covers a check record from another study or root hash. Task 3's function takes no check records, so it cannot do this. Task 4's acceptance criteria do not name this stop either, so it could be missed.

I did not run any tests (I have no shell), so the 948 passing tests come from the saved run record. I did not open the raw log or count the total changed lines.
