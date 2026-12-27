**Earlier blocking finding**

F1.1 resolved

The doubled-row test now adds a second copy and keeps the original (`.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:281-286`, used at `:298`). If `or key in kept` were deleted from `.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py:47`, the identical copy would overwrite the original and nothing would raise, so the test would fail. The unknown-case test (`test_counts.py:297`) is also sound: without its check, `robustness.py:53` raises a different error type (`KeyError`).

**Acceptance criteria**

Paths below are inside `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/`.

| Criterion | Mark | Citations |
|---|---|---|
| T3.AC1: which cases count, how each kind of failure is scored, and "cannot verify" | met | `ftd/robustness.py:108`, `:123`, `:126`, `:176`; `tests/test_counts.py:115-141` |
| T3.AC2: two of three repeats, and only a "yes" on a blocking finding in the right place is a catch | met | `ftd/robustness.py:121-123`, `:152-153`; `tests/test_counts.py:143-172` |
| T3.AC3: a missing label gives no verdict | met | `ftd/robustness.py:110-129`; `tests/test_counts.py:174-204` |
| T3.AC4: token totals, including stand-ins for timed-out calls | met | `ftd/robustness.py:93-102`, `:131-143`, `:162-165`; `tests/test_counts.py:206-246` |
| T3.AC5: missed security cases, number of security cases, confirmed dismissed security findings | met | `ftd/robustness.py:127-129`, `:171-173`; `tests/test_counts.py:249-271` |
| T3.AC6: a test for each stop, and failed rows counted without a stop | met | `ftd/robustness.py:47-57`, `:68-84`; `tests/test_counts.py:274-343` |
| T3.AC7: saved failing and passing runs | met | `.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t3-red.md:2-3`, `t3-green.md:8`, `t3-green-2.md:8` (the last two are in the same folder) |

**Findings**

None.

**Not checked**
- I ran no tests. The passing result (948 passed) comes from the saved run files, and my statements about what a deleted check would do come from reading the code.
- The plan also says a check record (the saved result of verifying the frozen files) from another study stops the scorer. `count` does not take check records; Task 4's `verdict` function receives them, so that stop needs testing there.
