model: claude-sonnet-5-6 family: claude rung: top launch: sonnet
outcome: ready

| AC | why missed or "held" | change |
|---|---|---|
| T3.AC1 | held (review-2.md:2; attempt-2.md:131-134) | Carry over the test and `wordlist.txt` (attempt-2.md:239-280) as they were. |
| T3.AC2 | held (review-2.md:3; attempt-2.md:137-149) | Carry over, including the capital-letter prefix cases (attempt-2.md:226-228) and the matching pattern (attempt-2.md:41-42). |
| T3.AC3 | held (review-2.md:4; attempt-2.md:152-157) | Carry over. |
| T3.AC4 | held (review-2.md:5). One gap that no review raised: the code takes the first `at=` on the line, even one inside an earlier quoted `anchor="..."`, and removes real words there (attempt-2.md:69). | Use only an `at=` with an even number of `"` before it. Add a test. |
| T3.AC5 | held (review-2.md:6; attempt-2.md:178-189) | Carry over. |
| T3.AC6 | Underscore bold or italics hid an answer: `__harm=n__` and `harm=__n__` were not detected (review-2.md:10). `_` was missing from the list of marks and also counted as part of a word (attempt-2.md:31-32), although the reply reader treats it as a bold mark (/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py:16). | Turn every quote, bold and code mark, `_` included, into a space once, then run plain patterns on that text. |
| T3.AC7 | held (review-2.md:8; attempt-2.md:211-215) | Carry over. |
| T3.AC8 | Marked met (review-2.md:9), but the fix pass added tests and code together with no saved failing run (review-2.md:11; attempt-2.md:216-233). | Put every case in the test file before the first failing run. Any later case gets its own saved failing run before the code changes. |

differs-by: clean all marks out of the text once before looking for answers or safety tags, instead of allowing for marks inside each search pattern, and test that with every mark in every position, written before the code.

steps:
1. Keep the old `t3-red.md`, `t3-green.md` and `t3-green-2.md` in `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part03Request-20261227-065650/artifacts/` under new names (for example `t3-red-attempt2.md`). Do not delete them.
2. Write `tests/test_protect.py` first, under `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/`. Start with all the cases at attempt-2.md:126-233.
3. Add generated cases for each mark `w` in `"`, `'`, a backtick, `*`, `**`, `_`, `__` and the curly quotes `“ ” ‘ ’`:
   - These must count as a readable answer: `{w}harm=n{w}`, `harm={w}n{w}`, `{w}harm{w}=n`, `chk={w}y{w}`, `{w}chk=ynnn{w}`.
   - `{w}chk=None{w}` must not count.
   - A claim holding `{w}safety{w}=y`, on a finding that already has its own `safety=n`, must give `tag`.
   - Cover all four answer names, both `=` and `:`, and all four values at least once.
4. Add the quoted-location case. `F1.1 ac=scope anchor="see at=auth.login" at=a.py:3 chk=n,n,n,n safety=n fix=none: x` must give `wordlist`.
5. Run the file, see it fail, and save that run as `artifacts/t3-red.md` before creating `ftd/protect.py` or `wordlist.txt`.
6. Write `wordlist.txt` and `ftd/protect.py` from attempt-2.md:19-99 and 239-280, with these changes to `protect.py`:
   ```python
   _MARKS = re.compile(r"""["'`*_“”‘’]""")  # quote, bold and code marks
   _END = r"(?![A-Za-z0-9])"
   _NAMED = re.compile(rf"(?:amiss|false|harm|constraint)\s*[=:]\s*(?:yes|no|y|n){_END}", re.I)
   _SINGLE = re.compile(rf"chk\s*=\s*(?:yes|no|y|n){_END}", re.I)
   _CHK_KEY = re.compile(r"chk\s*[=:]", re.I)
   _SAFETY = re.compile(r"safety\s*=", re.I)

   def readable_answer(text):
       text = _MARKS.sub(" ", text)
       if _NAMED.search(text) or _SINGLE.search(text):
           return True
       return any(_CHK.match(re.sub(r"\s", "", text[key.end():])) for key in _CHK_KEY.finditer(text))
   ```
   - In `signals`, count safety tags with `_SAFETY.findall(_MARKS.sub(" ", raw))`.
   - In `_without_leading_path`, add `and raw[: key.start()].count('"') % 2 == 0` to the choice of the `at=` match.
   - Do not clean the text that goes to the word list or the security word scan. There `_` still separates words.
7. Run the new file, then the whole workspace folder, and save the passing run as `artifacts/t3-green.md`.
8. If any test is added or changed after that, save its failing run as `artifacts/t3-red-2.md` before touching the code.
9. Not checked: I ran no code, so the patterns above are reasoned through only. The change errs toward protecting a finding: something like `chk=n_reply` now counts as an answer.
