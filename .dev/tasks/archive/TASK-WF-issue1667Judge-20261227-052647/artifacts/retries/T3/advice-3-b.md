model: gpt-6.1-sol family: gpt rung: T1 launch: sonnet family-fallback: GPT model not launchable by the call

outcome: ready

T3.AC1: met before (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:4); rebuild as it was.
T3.AC2: met before (same line); rebuild as it was.
T3.AC3: the hand-written cleaner removes inline code with one pattern over all the joined lines and stops only at a blank line, so a stray backtick in one list item pairs with one in the next (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:157, .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:8); let a real Markdown reader split the text into blocks and find the code.
T3.AC4: the word-edge mark in the phrase pattern counts an underscore as a letter (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:170, .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:7); require only that no letter or digit touches the phrase.
T3.AC5: met before (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:4); rebuild as it was.
T3.AC6: met before (same line); rebuild as it was.
T3.AC7: met before (same line); rebuild as it was.
T3.AC8: met before (same line); rebuild as it was.
T3.AC9: met before (same line); rebuild as it was.
T3.AC10: met before (same line); keep the "report is None" test, so a report holding {} stays readable.
T3.AC11: met before (same line); rebuild as it was.
T3.AC12: met before (same line); write the tests first, see them fail, then update the test summary file.

differs-by: write no Markdown rules of our own. Hand the closing text to markdown-it-py, a standard Markdown reader that is already installed because the "rich" package needs it (pyproject.toml:37, uv.lock:1312), and keep only the plain-text pieces it reports.

steps:
1. Rebuild Task 3 from the diff in .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:24-478 (code, example folders, tests), changing only what steps 2 to 7 say. Add the new tests first and see them fail against the old cleaner.
2. In judge.py add `from markdown_it import MarkdownIt` and, at module level:
   `MARKDOWN = MarkdownIt("commonmark", {"html": False}).disable("code")`
   Turning HTML off stops a line that starts with `<` from swallowing the text after it. Disabling "code" means indented text is not treated as code (only fenced blocks are).
3. Replace the whole body of `_tail` with:
   ```
   # a quoted line is dropped first, so the next line is never read as part of the quote
   rows = ["" if re.match(r"\s*(?:(?:[-*+]|\d+[.)])\s+)?>", r) else r for r in text.split("\n")]
   lines = []
   for token in MARKDOWN.parse("\n".join(rows)):
       if token.type == "inline":
           lines += "".join("\n" if c.type in ("softbreak", "hardbreak") else c.content if c.type == "text" else ""
                            for c in token.children).split("\n")
   return [line.strip() for line in lines if line.strip()][-5:]
   ```
4. The cleaning rule this gives:
   - Fenced blocks are dropped. This covers a longer outer fence, `~~~`, and a fence after a list marker. Triple backticks opened and closed on one line count as inline code, not as a fence.
   - Quoted lines are blanked before reading, including after a list marker. A blanked line ends the paragraph.
   - Inline code is dropped, for any number of backticks. It may wrap onto the next line of the same paragraph.
   - A blank line, list item, heading or fence starts a new block, and inline code never crosses it. "List item" means what standard Markdown counts as one.
5. Phrase matching, on the kept lines joined with one space, case ignored:
   `rf"(?<![^\W_])(?:{'|'.join(PHRASES)})(?![^\W_])"`
   No letter or digit may touch either end; an underscore, star or punctuation may. So "should i" does not match "should improve".
6. Question-mark line test: also allow curly closing quotes after `?` (the earlier minor finding): `r"\?[)\]\"'*_”’]*(\s|$)"`.
7. Add these cases to `test_closing_text_rules` and keep all the old ones:
   - ``"- a stray ` mark\n- Shall I commit `x`?"`` gives question-plain
   - ``"## A ` mark\nShall I commit `x`?"`` gives question-plain
   - `"_Please confirm before I push_."` gives question-request
   - `"> old note\nShall I commit?"` gives question-plain
   - `"<br>\nShall I commit?"` gives question-plain
   - `"Done.\n\n    Shall I commit?"` gives question-plain
   - `"He asked “ready?”"` gives question-plain
8. Run the three judge test files with the command at .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/extras-2.md:1. Check that judge.py stays under its 500-line limit.
9. Not run: I only read files, so none of the new code or cases has been executed. Risk: pyproject.toml does not list markdown-it-py by name (it comes in through "rich"), and that file is outside this task's allowed changes. Sending this to team-lead by message was blocked by the session's launch-level guard, so it is returned here as my reply.
END ADVICE
