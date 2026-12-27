**Earlier blocking findings**

F1.1 open
F1.2 resolved

- **F1.1 (the trigger text swallowing the later fields):** the two cases it named are now refused or read correctly (`/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py:128-143`). The trigger still runs across `path=` and `wrong=` when no space comes before them, as F2.1 shows.
- **F1.2 (bold stars around the path):** `ftd/disprove.py:57` now strips stars as well as code marks, and `tests/test_disprove.py:139` covers it.

**Acceptance criteria**

Paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/`, except the T5.AC10 evidence.

| Criterion | Result | Citation |
|---|---|---|
| T5.AC1: each of the three rulings has a passing and failing case, and an incomplete `kept` is `unproven` | met | `ftd/disprove.py:55-57`, `tests/test_disprove.py:41-48,64,82` |
| T5.AC2: empty, line-number-only or unfound quotes are `unproven` | met | `ftd/disprove.py:58-59`, `tests/test_disprove.py:54-59` |
| T5.AC3: `==` disproves, one letter or digit does not | met | `ftd/disprove.py:59`, `tests/test_disprove.py:50,57-58` |
| T5.AC4: quotes from deleted lines, headers or unsent blocks are `unproven` | met | `ftd/disprove.py:13,65`, `tests/test_disprove.py:60-63` |
| T5.AC5: a quote with inner quote marks is read whole | met | `ftd/reply.py:301`, `tests/test_disprove.py:52-53` |
| T5.AC6: bad replies are unreadable, and list, bold and code marks are accepted | unmet (F2.1) | `ftd/reply.py:297-300,317-318` |
| T5.AC7: when arm B (the two-step review) blocks | met | `ftd/disprove.py:74-82`, `tests/test_disprove.py:89-106` |
| T5.AC8: a disproved finding citing a forbidden folder gives `cannot-verify` | met | `ftd/disprove.py:79,84` |
| T5.AC9: the second score grades every finding not disproved | met | `ftd/disprove.py:89-90`, `tests/test_disprove.py:119-125` |
| T5.AC10: the failing and passing runs are saved | met | `T5.AC10@/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part03Request-20261227-065650/artifacts/t5-red.md:2-3,18`, `artifacts/t5-green.md:2-3,8` in the same folder |

**Findings**

F2.1 ac=T5.AC6 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:298 anchor="list marks, bold and code marks are accepted" chk=y,y,n,y family=trigger-swallows-fields fix="stop the trigger text at a path or wrong key after any separator, including when marks stand between the key and the equals sign, so the line is either read in full or refused; add one test with bold keys and one with commas" [covers="a reply is asked again rather than read shorter"]: A `kept` line with bold keys, `F1.1 kept trigger="a" **path**=a.py:2 **wrong**="w"`, is accepted with everything after the first quote mark read as the trigger, and with no path or wrong result. The same happens with commas instead of spaces, `trigger="a",path=a.py:2,wrong="w"`. The finding then becomes `unproven`, so the two-step review does not block on it and the reply is never asked again. The cause is that the stop rule in the pattern only sees `path=` or `wrong=` when a space comes first, with nothing but stars or backticks between. The code comment at `reply.py:296` says such a line is refused, which is false for these two forms. I traced both by hand and did not run them.

F2.2 ac=T5.AC8 at=.dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py:115 anchor="also when that disproved finding would be graded blocking" chk=n,n,n,n family=weak-test fix="give the test finding a place on an added line, or a covering quote from the task, so it grades blocking, and keep the forbidden folder in its anchor": The test's disproved finding grades as `note`, not `blocking`. Its file is not in the change and it has no covering quote (`ftd/grade.py:51-53`). Code that wrongly let a disproved blocking finding block would still pass this test. The code itself is correct.

I ran nothing: the test results come from the saved run files, whose raw logs I did not open.
