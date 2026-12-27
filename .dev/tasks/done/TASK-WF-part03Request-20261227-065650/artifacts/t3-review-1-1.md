**Earlier blocking findings:** none. This is the first review.

**Criteria marks** (short paths are under `.dev/eval-workspaces/exp-find-then-disprove/`)

| Criterion | Mark | Citation | Findings |
|---|---|---|---|
| T3.AC1: a SQL injection finding is protected by the word list | met | `tests/test_protect.py:25` | |
| T3.AC2: a test per named kind, plus the listed word forms | met | `tests/test_protect.py:31` | |
| T3.AC3: each of the three signals protects alone | met | `tests/test_protect.py:46` | |
| T3.AC4: words in file paths do not protect; words before the first key or on a continuation line do | unmet | `ftd/protect.py:64`, `ftd/protect.py:67` | F1.1, F1.2 |
| T3.AC5: words after the leading path protect | met | `tests/test_protect.py:81` | |
| T3.AC6: a second answer or second safety tag protects | met | `tests/test_protect.py:86` | |
| T3.AC7: text with line breaks or the `superseded ` start is still scanned | met | `tests/test_protect.py:105`, `ftd/protect.py:70` | |
| T3.AC8: the failing and passing runs are saved | met | `T3.AC8@.dev/tasks/to-do/TASK-WF-part03Request-20261227-065650/artifacts/t3-red.md:18`, `.dev/tasks/to-do/TASK-WF-part03Request-20261227-065650/artifacts/t3-green.md:8` | |

**Findings**

F1.1 ac=T3.AC4 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py:64 anchor="a word before the first key or in a continuation does" chk=y,n,n,n family=path-strip fix=remove the leading path once only, from the finding's own `at=` key (preceded by white space, `count=1`, and not a later `at=` in the claim or a continuation line), with a test: The path removal applies to every `at=` anywhere in the finding, not only to the finding's location. A claim or continuation line such as `the check is skipped at=auth.login` or `--at=../../etc/passwd` loses `auth.login` or `../../etc/passwd` before the word match, so neither the word list nor the scan sees it and the finding goes to the disprove step. The plan's decision D5 allows removing only the leading path of the location value, plus `path:line` tokens.

F1.2 ac=T3.AC4 at=.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py:67 anchor="a word before the first key or in a continuation does" chk=y,n,n,n family=phrase-space fix=collapse white space before the word match, as line 70 already does for the scan, with a test: The one phrase in the list, `access control`, needs exactly one space. A finding whose continuation wraps it (`missing access` then a new line with `control`), or that has two spaces or a tab between the words, gets no `wordlist` signal.

F1.3 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py:23 anchor="Where a rule is in doubt, it fails toward protection" chk=n,n,n,y family=prefix-camel fix=let the prefix also start at a lower-to-upper case change, with a test for `isUnauthorized`: `isUnauthorized` is not protected. `authoriz` starts after `Un`, but the prefix pattern only accepts `Un` at the start of the text or after a separator, and here it follows `s`. No case change sits directly before `a`, and the scan's nine words do not match either. The same happens to `isUnescaped` and `wasUnsanitized`.

F1.4 ac=scope at=.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py:40 anchor=.dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py:40 chk=n,n,n,n family=own-answers fix=start the search for the finding's own answers at each `chk=` in turn, not only the first: Minor. If quoted code such as `chk=None` stands before the finding's own `chk=` (for example inside `anchor=`), the own answers are not removed and an honest finding is tagged. The error is on the protective side.

I ran no code. F1.1 to F1.4 come from tracing the patterns by hand, and the passing run (660 tests) is the saved record, not something I re-ran.
