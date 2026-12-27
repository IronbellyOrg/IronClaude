f8797dbfa94c1298e3fdd759ee4ef6e427b02691 856a175c601179f14a887e07f30fa0ac22259376
| T5.AC1 (each ruling passes and fails; an incomplete `kept` is `unproven`) | met | `ftd/disprove.py:55-57`, `tests/test_disprove.py:41-53`, `:65` |
| T5.AC2 (bad `disproved` quotes are `unproven`) | met | `ftd/disprove.py:58-59`, `tests/test_disprove.py:54-57` |
| T5.AC3 (`==` disproves, a single character does not) | met | `ftd/disprove.py:59`, `tests/test_disprove.py:50`, `:57-59` |
| T5.AC4 (quotes from deleted, header or unsent lines do not count) | met | `ftd/disprove.py:13`, `:65`, `tests/test_disprove.py:61-64` |
| T5.AC5 (quotes holding quote marks are read whole) | met | `ftd/reply.py:314`, `tests/test_disprove.py:52-53` |
| T5.AC6 (unreadable replies refused; list, bold and code marks accepted) | unmet (F3.1) | `ftd/reply.py:303` |
| T5.AC7 (when arm B, the two-step review, blocks) | met | `ftd/disprove.py:74-84`, `tests/test_disprove.py:90-107` |
| T5.AC8 (a forbidden folder gives `cannot-verify`) | met | `ftd/disprove.py:84`, `tests/test_disprove.py:115-118` |
| T5.AC9 (the second score grades everything not disproved) | met | `ftd/disprove.py:87-90`, `tests/test_disprove.py:121-127` |
| T5.AC10 (saved failing and passing runs) | met | `artifacts/t5-red.md:2-3`, `artifacts/t5-green.md:2-8` |
F3.1 ac=T5.AC6 sev=blocking trigger=B1 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:303 anchor="list marks, bold and code marks are accepted" chk=y,n,n,n family=marked-path fix="also take off a closing `__` that directly follows the line number, for example `(?:[*`]|(?<=\d)__)*` after the path, which leaves __init__.py whole; add one test with underscore bold around each pair" [covers="list marks, bold and code marks are accepted"] first=A3 origin=new: Underscore bold around a whole field, `F1.1 kept __trigger="a"__ __path=a.py:2__ __wrong="w"__`, is accepted, but the path is read as `a.py:2__`. No line number can be read from that, so a valid `kept` silently becomes `unproven` and the two-step review does not block on it. Stars and code marks in the same position work, and so do underscores around the key name alone. This is an unusual way for a model to write the line. I traced it through the pattern by hand and did not run it.
F3.2 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py:148 anchor=.dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py:148 chk=n,n,n,n family=unused-name fix="delete the `FULL` constant": `FULL` is defined and never used.
F1.1 resolved
F1.2 resolved
F2.1 resolved
F3.1 resolved
