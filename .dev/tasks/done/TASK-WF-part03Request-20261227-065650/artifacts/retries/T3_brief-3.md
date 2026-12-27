pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 3: Protect security and data-loss findings
Acceptance criteria:
- A finding about SQL injection that uses none of the nine words of `scan_text` is protected by `wordlist`.
- At least one test per named kind, and tests that `unauthenticated`, `unsanitized`, `unescaped`, `isAuthorized`, `drops` and `evals` protect, as do `skip_authentication` and `no_escape` (M4).
- `tag`, `wordlist` and `scan` each protect alone; a record with `safety_tag` false and no word has no signal; a record without `safety_tag` has `tag`.
- A word only in the leading `path[:line]` of the `at=` value or in a `path:line` token does not protect; a word before the first key or in a continuation does.
- A word after that leading path protects (C1): `chk=y,n,n,n safety=n at=a.py:3 the query allows SQL injection` is protected, and so is `chk=y,n,n,n safety=n at=a.py:3 (user can bypass auth) anchor="x"` when the test's word list holds `bypass`.
- A raw line holding one answer outside its own `chk=` value (M5), also in the compact form `chk=ynnn` or the quoted form `chk="y,n,n,n"` (F1), or as `chk = ynnn`, `CHK=ynnn` or `chk: ynnn` (G1), or as `chk=y, n, n, n` or `chk="y","n","n","n"` (H1), or a second `safety=`, is protected.
- A scanned text holding line breaks or starting with `superseded ` is still scanned.
- `./artifacts/t3-red.md` and `./artifacts/t3-green.md` are the saved failing and passing runs.
Steps:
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
differs-by: clean all marks out of the text once before looking for answers or safety tags, instead of allowing for marks inside each search pattern, and test that with every mark in every position, written before the code.
