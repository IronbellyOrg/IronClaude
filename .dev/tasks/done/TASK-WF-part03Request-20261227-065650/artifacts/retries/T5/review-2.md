f8797dbfa94c1298e3fdd759ee4ef6e427b02691 16425cb41eeb736ec9df016cefbba11af944af28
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
F2.1 sev=blocking trigger=B1 ac=T5.AC6 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:298 anchor="list marks, bold and code marks are accepted" chk=y,y,n,y family=trigger-swallows-fields fix="stop the trigger text at a path or wrong key after any separator, including when marks stand between the key and the equals sign, so the line is either read in full or refused; add one test with bold keys and one with commas" [covers="a reply is asked again rather than read shorter"] first=A2 origin=fix-induced: A `kept` line with bold keys, `F1.1 kept trigger="a" **path**=a.py:2 **wrong**="w"`, is accepted with everything after the first quote mark read as the trigger, and with no path or wrong result. The same happens with commas instead of spaces, `trigger="a",path=a.py:2,wrong="w"`. The finding then becomes `unproven`, so the two-step review does not block on it and the reply is never asked again. The cause is that the stop rule in the pattern only sees `path=` or `wrong=` when a space comes first, with nothing but stars or backticks between. The code comment at `reply.py:296` says such a line is refused, which is false for these two forms. I traced both by hand and did not run them.
F1.1 open
F1.2 resolved
