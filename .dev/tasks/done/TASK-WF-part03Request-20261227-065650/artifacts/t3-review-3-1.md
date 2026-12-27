**Earlier blocking findings**

F1.1 resolved
F1.2 resolved
F1.3 resolved
F2.1 resolved
F2.2 resolved

What each status rests on (paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/`):

- **F1.1 (path removal hit every `at=`):** only the first unquoted `at=` on the first line now loses its path (`.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py:53-57`).
- **F1.2 (wrapped or spaced phrase missed):** white space is collapsed before the word match (`ftd/protect.py:77` in the same workspace).
- **F1.3 (`isUnauthorized` not protected):** a capitalised prefix after a lower-case letter is now accepted (`protect.py:25`).
- **F2.1 (underscore bold or italics hid an answer):** `_` is now stripped with the other marks and no longer ends a value (`protect.py:14-15`).
- **F2.2 (no saved failing run for the added tests):** the saved failing run shows `protect` did not exist yet (`.dev/tasks/to-do/TASK-WF-part03Request-20261227-065650/artifacts/t3-red.md:18`). The log stops at the import error, so it cannot show which test cases were in the file then. I found no separate run of the added cases against the previous `protect.py`.

**Acceptance criteria**

Short paths: `tests` is `.dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py`, `code` is `.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py`, and `artifacts` is `.dev/tasks/to-do/TASK-WF-part03Request-20261227-065650/artifacts`.

| Criterion | Mark | Citation |
|---|---|---|
| T3.AC1: SQL injection is protected by the word list | met | T3.AC1@tests:135-138 |
| T3.AC2: tests per named kind and word form | met | T3.AC2@tests:141-153 |
| T3.AC3: each of the three signals protects alone | met | T3.AC3@tests:156-161, tests:135-138; code:78-89 |
| T3.AC4: words only in a path do not protect, other words do | met | T3.AC4@tests:164-188; code:51-57, code:77 |
| T3.AC5: words after the leading path protect | met | T3.AC5@tests:182, tests:191-193 |
| T3.AC6: a second answer or `safety=` protects | met | T3.AC6@tests:196-204, tests:246-254; code:33-48, code:78-82 |
| T3.AC7: line breaks and `superseded ` are still scanned | met | T3.AC7@tests:215-219; code:87 |
| T3.AC8: failing and passing runs are saved | met | T3.AC8@artifacts/t3-red.md:2-3; artifacts/t3-green.md:2-3 |

**Findings**

F3.1 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py:69 anchor="`_` separates words, M4" chk=n,n,n,y family=phrase-underscore fix=match the word list against the scanned text with `_` turned into a space (leave the text given to `scan_text` as it is), and add a test for `access_control` covers="(`_` separates words, M4)": The phrase `access control` is searched for with a literal space, so `access_control` does not match it. A finding tagged `safety=n` that says "The access_control check is skipped." holds no other listed word or scan word, so it gets no signal and goes to the disprove step. The same happens to `access-control` and `accessControl`, which the plan's matching rule does not mention.

F3.2 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py:25 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py:25 chk=n,n,n,n family=prefix-acronym fix=also accept a capitalised prefix that follows a run of capitals: `HTTPUnauthorized` is not matched by the word list. The prefix is only accepted at the start of a word or after a lower-case letter.

F3.3 ac=T3.AC4 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py:21 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py:21 chk=n,n,n,n family=path-chars fix=none needed unless such paths occur in the test cases: the path pattern stops at brackets and `@`. For `at=app/(login)/page.tsx:3`, the folder name `login` is still scanned and protects the finding. This errs toward protection, which the plan asks for when a rule is in doubt.

I did not run any code: the three findings come from tracing the patterns by hand, and the 751 passing tests are taken from the saved run. I did not open the retry folders or earlier review files.
