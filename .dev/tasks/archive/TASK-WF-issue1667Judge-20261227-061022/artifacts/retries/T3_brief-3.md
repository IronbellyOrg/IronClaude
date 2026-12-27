pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 3: Add the six signals in the list `SIGNALS`
Acceptance criteria:
T3.AC1: A run with one question in the build step is FAIL with that signal among the reasons, and the clean folder stays PASS (the issue's own test).
T3.AC2: An `AskUserQuestion` call that has a tool result (answered, or answered with an error) still gives `question-selection`; a session that only mentions the word `AskUserQuestion` in text does not.
T3.AC3: A closing text whose only `?` is inside a fenced code block, inline code or a quoted line gives no `question-plain`; a closing "Shall I commit?" gives it; a `?` in the sixth line from the end does not.
T3.AC4: A closing text with `let me know` alone gives no `question-request`; `Let me know whether` gives it; all eight phrases are matched with case ignored.
T3.AC5: A line that starts `DECISION NEEDED:` in the last reply gives `question-marker`; the same words in the middle of a line do not.
T3.AC6: A build session with a `DECISION NEEDED:` block in an earlier assistant message, then a tool call, then a closing text without any question is PASS, and the earlier block is in `questions` with `counts: false`.
T3.AC7: A build session with the identical `DECISION NEEDED:` block before a tool call and again in the last reply is FAIL `question-marker`, with one question of `counts: true` and one of `counts: false`.
T3.AC8: A build session that wrote a file holding a `DECISION NEEDED:` block with a `Write` call and repeats that block in its last reply is FAIL `question-marker`.
T3.AC9: A blocked review that holds a `DECISION NEEDED:` line, a closing `?` and a listed phrase is not a question: those and its `question-blocked` are recorded with `counts: false` and the run does not fail for them; the same review with an `AskUserQuestion` call fails with `question-selection`; a review with status `failed` and a closing `?` counts. A build step whose report is `blocked` gives `question-blocked` with `counts: true`.
T3.AC10: A started step with no report file, one with an empty report file and one whose report is not valid YAML each give the reason `no-report` without an error; it appears in `questions` only when another signal is present in that step; a step that never started (review M7) gives no `no-report`.
T3.AC11: `SIGNALS` has six entries, and a test adds a seventh function to the list and sees its question in the record without another change.
T3.AC12: The tests were seen failing first; `./artifacts/t3-test.md` holds the summary of `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_signals.py -q -p no:cacheprovider`.
Steps:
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
differs-by: the closing text is first cut into Markdown blocks (paragraph, list item, heading, table row), and inline code is removed one block at a time, so no code span can cross from one block into the next.
