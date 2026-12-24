model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | Not missed: marked met at .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T1/review-2.md:3 | Restore the 24-case test as it was (.dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T1/attempt-2.diff:118-130). |
| T1.AC2 | The listed cases were met, but a plural possessive before the name counts as an open quote, so a real value is skipped (F2.3, review-2.md:11 in the same folder). Cause: any mark followed by a non-letter is counted, .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T1/attempt-2.diff:26 | Decide whether each mark opens or closes a span. A mark after a letter or digit never opens one. Add two catching tests (step 1). |
| T1.AC3 | The log was not rerun after `asterisk-beside-comma` was added: it has 34 failures for 35 catching tests, .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T1/review-2.md:9 | Write the log from the complete test set before editing the scanner. Rerun it if any catching test changes. |
| T1.AC4 | The listed cases were met, but the opening quote of an f-string has a letter on both sides, so it is never counted and the closing quote is read as a value (F2.2). Cause: .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T1/attempt-2.diff:26 and the odd-count test at line 77 | Let a string prefix (f, r, b, u, or r paired with f or b) come before an opening quote. Add a quiet test. Keep the three rule-removal tests. |
| T1.AC5 | Not missed: marked met at .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T1/review-2.md:7 | Restore `kinds_found` as at attempt-2.diff:92-96. Leave `main` alone. |
| T1.AC6 | Not missed: marked met at .dev/tasks/to-do/TASK-WF-issueSummary-20261224-202441/artifacts/retries/T1/review-2.md:8 | No caller edits: `kinds_found(text)` still serves src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py:60. |

differs-by: replace the odd/even count of quote marks with a small left-to-right reader that keeps a stack of open spans, where each mark is an opener, a closer or an apostrophe.

steps:
1. Restore the tests from attempt-2.diff:108-185, all made up, then add these (described in words, because evidence files may not quote values):
   - Catching, `plural-possessive-before-name`: the `apostrophe-before-name` text with a plural owner ending in s and an apostrophe.
   - Catching, `code-span-plural-before-name`: a backticked word directly followed by the letter s, then a listed name, a colon, and a backticked value that starts with a comma and holds a digit.
   - Quiet, `closing-fstring-quote`: a print call whose first argument is an f-string holding only a listed name and an equals sign, then a call with a number argument, then another double-quoted string. The number matters: without it, the list rule hides the fault.
2. With the scanner still unchanged, run the test file. Write only the failed test ids and the count line to `artifacts/t1-red.log`. Expect 37 failures (the 35 earlier catching tests plus 2). The new quiet test must pass here, which shows the existing pattern does not flag it.
3. Restore the scanner code from attempt-2.diff:17-96, without `Counter`, `marks`, `seen`, the newline bookkeeping and the old `_MARK`. Add:
```python
_MARK = re.compile(r"""\\["'\\]|["'`]""")  # an escaped quote is text, not a mark
_PREFIX = re.compile(r"(?i)(?<!\w)(?:[fbru]|[fb]r|r[fb])\Z")

def _open_marks(before: str) -> list[str]:
    opened: list[str] = []
    for found in _MARK.finditer(before):
        mark, left = found[0], before[: found.start()]
        if len(mark) > 1:
            continue
        after_word = left[-1:].isalnum()
        if mark in opened:
            if mark == "'" and after_word and before[found.end() :][:1].isalnum():
                continue  # the apostrophe in "it's"
            del opened[opened.index(mark) :]  # also drops marks opened inside it
        elif not after_word or (mark != "`" and _PREFIX.search(left[-3:])):
            opened.append(mark)
    return opened
```
4. In `_added_assignment`, after the joiner matches, skip the name only when all three hold: the next character is a quote or backtick; the character after it is not a letter or digit; and the mark is in `_open_marks(text[text.rfind("\n", 0, named.start()) + 1 : named.start()])`.
5. For the open note F2.4 (attempt-2.diff:54), use `core.removeprefix("**").strip("()[]{}.")`. A single leading asterisk then counts as a symbol, and the `bold-value-list` test stays quiet.
6. Run the three test files named in T1.AC6, then `make lint`. Check that every id in the red log now passes. If a catching test was added or renamed after step 2, put the original scanner back temporarily, rewrite the log, then restore the new scanner.

Not checked: I could not run anything, so the 37 count and the test outcomes come from reading the code. Remaining risk: a word-initial apostrophe (as in 'tis) or a one-letter owner (B's) before the name still looks like an opening quote, so a value starting with punctuation after it is missed.
