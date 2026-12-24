pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 2: Catch quoted names and underscore-joined names
Acceptance criteria:
T2.AC1 - Tests report `assignment` for a quoted name before a colon in double and single quotes, and for an underscore-joined name in lower case and upper case.
T2.AC2 - `./artifacts/t2-red.log` shows the catching tests failing before this task's change (counts and test ids only), and the same tests pass after it.
T2.AC3 - Tests show no flag for, each with a quoted or underscore-joined name: the name followed by "is"; a value on a later line, both as a heading followed by a sentence and as a key with a nested block; a list with spaces after its commas; a list of quoted names in brackets; a quoted list using "and"; a keyword argument followed by a comma; each of the five empty literals (M1); a command substitution, braced variable, upper-case variable and placeholder, each also inside a code span (M1). A backticked name followed by a colon and `max_tokens` with a number stay quiet too.
T2.AC4 - One test puts an exempt value first and a real made-up value later in the same text, and reports `assignment`.
T2.AC5 - Each of the three narrowing rules, the empty-literal exemption and the reference-form exemption has a test that fails when it is removed (M1).
T2.AC6 - `uv run pytest tests/skills/test_issue_post_guards.py` passes, including every test of Task 1.
Steps:
1. Tests first, in tests/skills/test_issue_post_guards.py after `test_lists_and_ordinary_text_stay_quiet`: re-add attempt 2's tests and `import time` (attempt-2.diff:104-182), changed as in steps 4 and 5.
2. In src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py, re-apply attempt 2's scanner change without `_UNQUOTED_REACH` and its comment. Read the unquoted value as `token = _UNQUOTED.match(text, start)[0]`, then `value = token.rstrip(",;")`, and keep the list-start check after it.
3. Two small corrections in the same code:
   - Test the underscore with `text[max(named.start() - 1, 0) : named.start()] == "_"`, which fixes F2.3.
   - Start the name pattern with `(?<![^\W_])` instead of `(?<![A-Za-z0-9])`, so an accented letter before a name also blocks it, as the task text requires.
4. Long-value catching tests, built with string repetition and underscore-joined names so they also fail before the change:
   - a colon, then two letters, a comma, 600 letters and one digit;
   - the same value given to a second underscore-joined name that directly follows `db_token=$(`, which proves later names are read in full;
   - the existing long quoted case, with its name changed to a prefixed one.
5. Quiet inputs to replace:
   - nested block: `deploy_token:\n  name: ci`;
   - `true`: `"token": true}`;
   - Actions reference: `my_token: ${{secrets.X}}`;
   - backticked name: `` `token`: required ``.
6. Run the new tests before the scanner edit and write `artifacts/t2-red.log`. Then make the edit and run the whole test file.
7. Remove each of these in turn, confirm a test fails, and restore it: the "is" ban, the same-line rule, the list-start rule, each of the five literals, and each reference form.
8. Time one 65,000-character line of repeated `db_token=$(`. Dropping the limit should be safe: a run holding a later name and joiner contains `:` or `=`, so it is not a name list and is normally reported at once. Runs starting with `$(` or `${` are the main ones read again per name. I have not run this. If it takes over 10 seconds, report it and do not add a limit back.
differs-by: no value has a length limit. Attempt 1 cut every value at 500 characters and attempt 2 cut unquoted ones. The review's suggested fix still cuts later names in a run, which also breaks the Task 1 value rule.
