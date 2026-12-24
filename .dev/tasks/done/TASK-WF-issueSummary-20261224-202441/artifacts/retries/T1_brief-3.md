pick: advice-3-b.md; runner-up: advice-3-a.md; reason: 3 vs 2 review findings cited
## Task 1: Catch early commas, early semicolons and spaced quoted values
Acceptance criteria:
T1.AC1 - Tests report `assignment` for an early comma and for an early semicolon, each unquoted, double-quoted, single-quoted and backticked, with each of the three joiners.
T1.AC2 - Tests report `assignment` for: a quoted value with a space among its first three characters after a colon or equals sign, in each quote mark; an early comma followed by an escaped quote; letters, a comma, then letters and digits; an early comma in a value ending in an asterisk; an early comma in a value that begins with a dollar sign and a capital letter; an early comma in a value that begins with an angle bracket and is not a whole placeholder.
T1.AC3 - `./artifacts/t1-red.log` shows the catching tests failing on the unchanged scanner (counts and test ids only), and the same tests pass after the change.
T1.AC4 - Tests show no flag for: comma and semicolon lists of names (unquoted, quoted, backticked, inside a code span, in brackets, bold, spaced inside quotes, with a sha256-style name); ordinary sentences with "is" followed by a comma or a short word, by a quoted phrase, or by a backticked command; grouped numbers; a quote or backtick that closes a span opened before the name, then prose (M2). The `is` rule, the list rule and the grouped-number rule each have a test that fails when it is removed (M1).
T1.AC5 - The command line still prints `comment scan: ok` or `comment scan: secret-like text (<kinds>)`, with each kind named once, and keeps exit codes 0, 1 and 2.
T1.AC6 - The callers keep working: `main` in the same file, `_scan_kinds` in `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py` (line 52), and the exact output line `check_secrets` reads in `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh` (line 311). `uv run pytest tests/skills/test_issue_post_guards.py tests/skills/test_release_testing_record.py tests/skills/test_issue_create_kinds.py` passes.
Steps:
1. Write every test before any scanner code. Start from attempt-2.diff:108-184 and add the four below. Write no value into any log or note.
   - Catching, id `plural-possessive-before-name`: `the users' password: ` then a single-quoted made-up value that starts with a comma.
   - Catching, id `code-span-possessive-before-name`: the same value after `` `cfg`'s password: ``.
   - Quiet, id `closing-f-string-quote`: `print(f"token=" + name + "!")`.
   - Quiet, id `closing-shell-option-quote`: `curl -d"token=" -o "out.txt"`.

   Run them on the unchanged scanner with `--tb=no -rf`. Save only the ids (cut each line at " - ") and the counts to `t1-red.log`. Expect 37 failures, all catching tests; every quiet test must pass.
2. Rebuild the added check from attempt-2.diff:17-96, but drop `Counter`, `marks`, `seen` and the old `_MARK`. Use this instead:
   ```python
   # An escaped quote, a possessive 's, or a mark with an optional string prefix or shell option.
   _MARK = re.compile(
       r"""(?i)\\[\\"']|(?<=[\w.)\]*`"])'s\b(?!')"""
       r"""|((?<![a-z0-9_])(?:[bfru]|[bf]r|r[bf]|-[a-z]))?(["'`])"""
   )
   _ENDS_WORD = re.compile(r"[^\W_]|[.!?)\]}]")

   def _is_open(mark: str, before: str) -> bool:
       is_open = False
       for found in _MARK.finditer(before):
           if found[2] != mark:
               continue
           at = found.start(2)
           prev, after = before[at - 1 : at], before[at + 1 : at + 2]
           if is_open:  # the apostrophe of "don't" does not close a span
               is_open = mark == "'" and prev.isalnum() and after.isalnum()
           else:
               is_open = mark == "`" or bool(found[1]) or not _ENDS_WORD.match(prev)
       return is_open
   ```
   In the loop, call it only when the character after the joiner is one of the three marks and the next one is not a letter or digit. Pass the text from the start of the name's line up to the name. If it returns true, `continue`.
3. Keep both earlier repairs: no asterisk in the per-part strip (attempt-2.diff:56), and the "and"/"or" split that spares joined names (attempt-2.diff:54). Change `_UNQUOTED` (attempt-2.diff:24) to `<[^>\n]*>\S*|\S*`, because the task says "through the next `>`" and the old form gave up at a second `<`.
4. Run the three test files named in the task, then ruff. If any test changed after step 1, put the original scanner back temporarily (`git show a9b42489c`, the blob at attempt-2.diff:2), rerun step 1's command, rewrite the log and restore the new scanner. Then check that the log's FAILED ids equal the collected ids of the two catching tests.
5. Remove the `_is_open` call once, confirm that both new quiet tests and the two existing closing-mark tests (attempt-2.diff:179-180) fail, then put it back. I had read-only tools, so none of this code has been run. Known limit: a plural possessive inside a single-quoted span, or right after a code span, is still misread.
differs-by: each mark is classed as opening, closing or neither from its neighbours and whether a span is open; both earlier attempts used one mark pattern and an odd/even count.
