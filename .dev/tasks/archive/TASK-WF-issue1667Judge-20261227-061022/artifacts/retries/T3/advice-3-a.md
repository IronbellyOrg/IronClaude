model: claude-opus-5-6 family: claude rung: top launch: sonnet (owner: retry advisers on sonnet)

outcome: ready

T3.AC1: met before (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:4); restore the collection of outcome and reasons from .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:207-238.
T3.AC2: met before (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:4); restore the question-tool scan from .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:118-126.
T3.AC3: missed because one pattern removes inline code over the whole joined text and stops only at blank lines (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:156-157, .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:8); cut the text into blocks first and remove inline code inside each block only (step 2).
T3.AC4: missed because the whole-word match counts an underscore as a letter (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:170, .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:7); delete emphasis marks before matching (step 3).
T3.AC5: met before (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:4); restore .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:129-139.
T3.AC6: met before (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:4); keep the separate pass over earlier records, recorded as not counting (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:134-138).
T3.AC7: met before (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:4); keep the two separate detector calls, the last reply alone and then the rest (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:135-136).
T3.AC8: met before (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:4); keep both kinds of detected question, marker and file (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:137).
T3.AC9: met before (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:4); restore the rule for a blocked review (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:185-196).
T3.AC10: met before (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:4); restore the report reader, the step views and the missing-report signal, keeping the test for None so a report holding {} counts as readable (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:59-83, .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:175-176).
T3.AC11: met before (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:4); restore the list of six (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:179).
T3.AC12: met before (.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:4); write the tests first, see the new ones fail, then save the pass summary.

differs-by: the closing text is first cut into Markdown blocks (paragraph, list item, heading, table row), and inline code is removed one block at a time, so no code span can cross from one block into the next.

steps:
1. Restore attempt 2 from .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/attempt-2.md:24-478 (judge.py, example folders, test file). Restore the tests and examples first, add the cases in step 5, then restore judge.py and run them: the new cases must fail. Then apply steps 2 to 4.
2. Cleaning rule. Replace `_tail` with this:
```python
def _tail(text):
    """The last 5 non-empty lines without fenced code, inline code and quoted lines."""
    blocks, fence, join = [], "", False
    for row in text.split("\n"):
        bare = row.strip()
        opened = re.match(r"(?:(?:[-*+]|\d+[.)])\s+)*(`{3,}(?=[^`]*$)|~{3,})", bare)
        if fence:  # only a run of the same mark, at least as long, closes a block
            fence = "" if bare.startswith(fence) and set(bare) == {fence[0]} else fence
            join = False
        elif opened:
            fence, join = opened.group(1), False
        elif not bare or bare.startswith(">"):
            join = False
        else:
            alone = re.match(r"#{1,6}(\s|$)|\|", bare)  # a heading or table row is a block by itself
            if join and not alone and not re.match(r"(?:[-*+]|\d+[.)])\s", bare):
                blocks[-1] += "\n" + bare
            else:
                blocks.append(bare)
            join = not alone
    code = re.compile(r"(?<!`)(`+)(?!`).*?(?<!`)\1(?!`)", re.S)  # inside one block only
    return [r.strip() for b in blocks for r in code.sub("", b).split("\n") if r.strip()][-5:]
```
   In words: blank lines, quoted lines and code fences end a block. A list marker starts a new one. A heading or table row stands alone. Any other line continues the block above.
3. Phrase rule. In `question_request`, delete asterisks, and underscores that are not between two letters or digits, collapse whitespace, then keep the existing whole-word match:
   `tail = " ".join(re.sub(r"\*|(?<![^\W_])_+|_+(?![^\W_])", "", " ".join(_tail(_text(record)))).split())`
   This matches `_Please confirm_` and `**Please** confirm`, and still rejects "should improve".
4. Question mark rule: also allow curly closing quotes after the `?`, using `r"\?[)\]\"'”’*_]*(\s|$)"`. This covers the minor finding at .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-045454/artifacts/retries/T3/review-2.md:9.
5. Add these cases to `test_closing_text_rules` and keep all the old ones:
   - `"- a stray ` mark\n- Shall I commit? Run `x` after."` gives `["question-plain"]`
   - `"# The ` key\nShall I commit? Run `x` after."` gives `["question-plain"]`
   - `"_Please confirm before I push_."` gives `["question-request"]`
   - `"**Please** confirm."` gives `["question-request"]`
   - `"Reply “ship it?”"` gives `["question-plain"]`
6. Run the three test files (signals, record, tokens), check that judge.py stays under 500 lines, and write the summary to the plan folder's artifacts/t3-test.md.
7. Limits: I ran no code, so the new snippet is untested. Code blocks made by four-space indenting are still read as text, because the criteria name only fenced blocks. I tried to send this to team-lead as a message, but this session's launch-level guard (a hook that stops it messaging other agents) blocked it, so it is returned here as text only.

END ADVICE
