7ea8a1b6a3f706b68b752208d76b3ef9a7d6a6ff 508096592590aa56595d80f869b28513ce778f77
| T3.AC1: a SQL injection finding is protected by the word list | met | `tests/test_protect.py:26-29` |
| T3.AC2: a test for each named kind and wording | met | `tests/test_protect.py:32-44`, `wordlist.txt:3-41` |
| T3.AC3: each of the three signals protects alone | met | `tests/test_protect.py:47-52`, `ftd/protect.py:74-80` |
| T3.AC4: words in file paths do not protect, words elsewhere do | met | `tests/test_protect.py:55-79`, `ftd/protect.py:73` |
| T3.AC5: words after the leading path protect | met | `tests/test_protect.py:71-84`, `ftd/protect.py:49-53` |
| T3.AC6: a second answer or safety tag on the line protects | unmet (F2.1) | `ftd/protect.py:13-15` |
| T3.AC7: text with line breaks or a `superseded ` start is still scanned | met | `tests/test_protect.py:106-110`, `ftd/protect.py:79` |
| T3.AC8: failing and passing runs are saved | met | `artifacts/t3-red.md:2-3`, `artifacts/t3-green.md:2-3` |
F2.1 sev=blocking trigger=B1 ac=T3.AC6 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py:14 anchor="A raw line holding one answer outside its own `chk=` value" chk=y,n,n,n family=underscore-marks fix=treat `_` as a bold mark around the sign and value (add it to `_MARKS` and drop it from `_END`), with a test for `__harm=n__` and `harm=__n__` first=A2 origin=late: An answer written with underscore bold or italics is not detected. In `__harm=n__` the end check rejects the `_` after `n`, and in `harm=__n__` the mark pattern cannot step over `_`. A finding tagged `safety=n` with no listed word then goes to the disprove step, although decision D8 says bold marks around the sign and value are ignored, and the reply reader counts `_` as a bold mark (`ftd/reply.py:16`).
F2.2 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py:113 anchor="in every task the tests are written first, run and seen to fail, and that failing run is saved under `./artifacts/`" chk=n,n,n,y family=repair-red-run fix=run the eight new cases against the previous `protect.py` and save that failing run under `./artifacts/`, stating that it was made after the fix first=A2 origin=fix-induced: The repair added eight test cases and the code that passes them, but no failing run for them is saved. The only failing run, `t3-red.md`, is the original import error. The passing run `t3-green-2.md` shows 668 passed against 660 before.
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.1 resolved
F1.2 resolved
F1.3 resolved
F2.1 resolved
F2.2 resolved
