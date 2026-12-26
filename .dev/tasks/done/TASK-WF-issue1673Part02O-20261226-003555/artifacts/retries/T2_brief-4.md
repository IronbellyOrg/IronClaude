pick: advice-4-a.md; runner-up: advice-4-b.md; reason: tie, -a
## Task 2: Rebuild the claim moment, the state of an issue and its blockers at that moment
Acceptance criteria:
- Tests show: T is the claimer's last assignment event inside the two hours before the claim comment; with no such event T is the comment's creation time; an assignment event older than two hours, or of another person, is not used; an edited claim comment still gives its creation time.
- A test shows that an event dated exactly at T counts (an issue closed exactly at T is `closed`; a person assigned exactly at T is in `assignees_at_t`).
- A test shows that a person assigned and then unassigned before T is not in `assignees_at_t`, and that one unassigned after T still is.
- A test shows that a second claim comment on the same issue adds no case and does not move T.
- Tests show: a comment whose body holds the marker on a line of its own is a claim comment; one that holds it inside a sentence, one that holds it behind a quote sign and one that holds it inside a fenced code block are not; a marker comment created one second before the start date and one created one second after the cutoff are not, while ones created exactly at the two ends are.
- A test shows that `reopened_after` holds a reopening at or before T and leaves out one after T, and that an issue closed, reopened and closed again before T is `closed`.
- A test shows that with the collection date 2026-12-25 a claim with T of 2026-12-18T23:59:59Z is not `too_young` and one with T one second later is.
- Tests show for the blockers: a blocker with an added event before T and open at T is listed; one added after T is not; one added before T and removed after T is listed; one added and removed before T is not; one on today's list without any dated event and open at T is listed; one closed before T is not listed while one closed after T is; one created after T is not; a blocker of another repository is not; a missing or incomplete history of a counting blocker gives the mark "blockers unreadable" and no list.
- `./artifacts/t2-red.log` shows the tests failing first and `./artifacts/t2-green.log` shows the folder's tests passing.
Steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/test_collect.py`, restore these lines of attempt-3.diff unchanged: 284 (the `itertools` import), 292-446 and 468-610. Lines 447-467 are replaced in step 3.

2. In the restored body test, add these cases directly after the case at attempt-3.diff:438:
   ```python
        ("<div>\n```\n\n```\n" + MARK, False),
        ("<details>\n```\n\n```\n" + MARK, False),
        ("<pre>\n```\n</pre>\n" + MARK, True),
        ("<br>\n~~~\n" + MARK, True),
        ("<pre>\n\n```\n</pre>\n" + MARK, True),
        ("<div>\n\n```\n" + MARK + "\n```", False),
        ("text\n<div>\n```\n" + MARK, True),
        ("text\n<br>\n```\n" + MARK + "\n```", False),
        ("<DIV>\n```\n" + MARK, True),
        ('<br class="a b" id=\'c\' x=1 />\n```\n' + MARK, True),
        ("<br> text\n```\n" + MARK, False),
        ("<https://example.com>\n```\n" + MARK + "\n```", False),
        ("> <div>\n```\n" + MARK, False),
        ("- <div>\n```\n" + MARK, False),
        ("- <div>\n  ```\n" + MARK, True),
   ```
   The first four are the reviewer's own examples.

3. Put this in place of attempt-3.diff:447-467. `markdown_it` is locked (uv.lock:634) as a dependency of `rich` (uv.lock:1312), which the project declares (pyproject.toml:37). Use plain imports, not a skip.
   ```python
   TRICKY = [
       "", "text", "```", "  ```", "    ```", "````", "~~~", "```x```", "- text",
       "- ```", "  - ```", "1. ```", "2. ```", "-", "===", "<!--", "-->",
       "<div>", "<pre>", "</pre>", "<br>",
   ]

   # One opening line and one closing-looking line for each kind of raw HTML block.
   HTML_KINDS = [
       ("<pre>", "</pre>"),
       ("<!--", "-->"),
       ("<?", "?>"),
       ("<!X", "x>"),
       ("<![CDATA[", "]]>"),
       ("<div>", "</div>"),
       ("<br>", "</b>"),
   ]


   def disagreements(alphabet):
       """Bodies on which is_claim_comment and an independent Markdown parser differ."""
       from markdown_it import MarkdownIt

       parser, c, wrong = MarkdownIt("commonmark"), C(), []
       for count in range(4):
           for lines in itertools.product(alphabet, repeat=count):
               for pad in ("", "  ", "    "):
                   body = "\n".join([*lines, pad + MARK])
                   inside = any(
                       token.type == "fence" and token.map[0] <= count < token.map[1]
                       for token in parser.parse(body)
                   )
                   if c.is_claim_comment(body, "2026-12-01T10:00:00Z", CUTOFF) is inside:
                       wrong.append(body)
       return wrong


   def test_t2_fence_rule_agrees_with_an_independent_markdown_parser():
       wrong = disagreements(TRICKY)
       assert not wrong, (len(wrong), wrong[:10])


   @pytest.mark.parametrize("opener,closer", HTML_KINDS)
   def test_t2_each_raw_html_block_kind_agrees_with_that_parser(opener, closer):
       wrong = disagreements(
           [
               "", "text", "```", "~~~", "- text", opener, closer,
               "  " + opener, "    " + opener, "- " + opener,
           ]
       )
       assert not wrong, (len(wrong), wrong[:10])


   def test_t2_every_html_block_name_may_follow_a_paragraph():
       from markdown_it.common.html_blocks import block_names

       c = C()
       for name in [*block_names, "pre", "script", "style", "textarea"]:
           body = f"text\n<{name}>\n```\n{MARK}"
           assert c.is_claim_comment(body, "2026-12-01T10:00:00Z", CUTOFF) is True, name


   def test_t2_event_kinds_that_are_not_used_need_no_date():
       got = state(
           [
               {"event": "reviewed", "submitted_at": "2026-12-01T09:00:00Z"},
               {"event": "committed", "sha": "abc"},
               assigned("2026-12-01T09:30:00Z", "bot"),
           ]
       )
       assert got["t"] == "2026-12-01T09:30:00Z"
   ```
   Keep quote lines (`>`) out of the generated lists. The previous brief reports that this parser departs from the reference algorithm on some quoted bodies. The hand-written bodies cover quotes.

4. Before any Task 2 code exists in `collect.py`, run `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q` from `/home/coder/workspaces/worktrees/IronClaude/issue-1673`. Save the failing output over `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/artifacts/t2-red.log`.

5. In `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/collect.py`, restore these lines of attempt-3.diff unchanged: 9 (the `datetime` import), 17-56, 71-86 and 163-275. In place of attempt-3.diff:57-70, write the code below. It also settles the non-blocking note at review-3.md:15, and it still reads each reply field in one place.
   ```python
   _USED_KINDS = (
       "closed",
       "reopened",
       "assigned",
       "unassigned",
       "blocked_by_added",
       "blocked_by_removed",
   )


   def _event(raw):
       """One timeline event, its reply fields read here and nowhere else.

       None for a kind that is not used: such an event may lack ``created_at``.
       """
       kind = _field(raw, "event")
       if kind not in _USED_KINDS:
           return None
       event = {"kind": kind, "at": parse_time(_field(raw, "created_at"))}
       if kind in ("assigned", "unassigned"):
           event["who"] = _field(raw, "assignee", "login")
       elif kind in ("blocked_by_added", "blocked_by_removed"):
           event["number"] = _field(raw, "blocking_issue", "number")
           event["repo"] = _field(raw, "blocking_issue", "repository", "full_name")
       return event


   def _events(timeline_items):
       events = [_event(raw) for raw in timeline_items]
       return sorted((e for e in events if e), key=lambda e: e["at"])
   ```

6. In place of attempt-3.diff:87-162 (the whole old `_lines_outside_fences`), write this. It uses only `re`.
   ```python
   # The raw HTML blocks of Markdown (CommonMark 0.31.2, section 4.6), in its order: how
   # one starts, how it ends ("^$" is a blank line), and whether it may interrupt a
   # paragraph. A fence line inside such a block is plain text.
   _HTML_NAMES = (
       "address|article|aside|base|basefont|blockquote|body|caption|center|col|colgroup|"
       "dd|details|dialog|dir|div|dl|dt|fieldset|figcaption|figure|footer|form|frame|"
       "frameset|h[1-6]|head|header|hr|html|iframe|legend|li|link|main|menu|menuitem|nav|"
       "noframes|ol|optgroup|option|p|param|search|section|summary|table|tbody|td|tfoot|"
       "th|thead|title|tr|track|ul"
   )
   _HTML_RAW = "(?:pre|script|style|textarea)"
   _HTML_TAG = (
       r"(?:<[a-z][a-z0-9-]*"
       r"(?: +[a-z_:][a-z0-9:._-]*(?: *= *(?:[^\x00-\x20\"'=<>`]+|'[^']*'|\"[^\"]*\"))?)*"
       r" */?>|</[a-z][a-z0-9-]* *>) *$"
   )
   _HTML_BLOCKS = [
       (re.compile(start, re.I | re.A), re.compile(end, re.I | re.A), interrupts)
       for start, end, interrupts in (
           (rf"<{_HTML_RAW}(?= |>|$)", rf"</{_HTML_RAW}>", True),
           (r"<!--", r"-->", True),
           (r"<\?", r"\?>", True),
           (r"<![a-z]", r">", True),
           (r"<!\[(?-i:CDATA)\[", r"\]\]>", True),
           (rf"</?(?:{_HTML_NAMES})(?= |/?>|$)", r"^$", True),
           (_HTML_TAG, r"^$", False),
       )
   ]


   def _lines_outside_fences(body):
       """Yield the lines that are neither in a fenced code block nor a fence."""
       holders = []  # the open list items and quotes, outermost first
       fence = None  # the run that opened the open fence
       html = None  # the pattern that ends the open raw HTML block
       para = bare = False  # the last line was paragraph text / an empty list item
       for line in re.split(r"\r\n|\r|\n", body):
           # 1. which open list items and quotes does this line still belong to?
           rest, depth = line.expandtabs(4), 0
           for holder in holders:
               indent, text = _split_indent(rest)
               if holder == _QUOTE:
                   if indent > 3 or not text.startswith(">"):
                       break
                   rest = text[1:].removeprefix(" ")
               elif text:
                   if indent < holder:
                       break
                   rest = rest[holder:]
               elif bare and depth == len(holders) - 1:
                   break
               depth += 1
           matched = depth == len(holders)
           indent, text = _split_indent(rest)
           # 2. an open HTML block or fence goes on until its end or its holder's end
           if html and matched:
               yield line
               if html.search(text):
                   html = None
               continue
           if fence and matched:
               run = text.rstrip(" ")
               if indent < 4 and len(run) >= len(fence) and not run.strip(fence[0]):
                   fence = None
               continue
           # 3. new quotes and list items on this line
           fence = html = None
           kept, in_para, bare = holders[:depth], para and matched, False
           while indent < 4 and text:
               mark = _LIST_MARK.match(text)
               if text[0] == ">":
                   kept.append(_QUOTE)
                   rest = text[1:].removeprefix(" ")
               elif mark and not _RULE.match(text):
                   after = text[mark.end() :]
                   gap, words = _split_indent(after)
                   # only a non-empty bullet or number 1 may interrupt a paragraph
                   if in_para and (not words or int(mark[1] or 1) != 1):
                       break
                   if not words or gap > 4:
                       gap = 1
                   kept.append(indent + mark.end() + gap)
                   rest = after[gap:]
               else:
                   break
               para = in_para = False
               indent, text = _split_indent(rest)
           # 4. what the rest of the line is; paragraph text keeps every holder open
           if not text:
               bare = len(kept) > depth and kept[-1] != _QUOTE
               holders, para = kept, False
           elif indent > 3:
               holders = holders if para else kept
               yield line
           elif opened := _FENCE.match(text):
               holders, para, fence = kept, False, opened[1] or opened[2]
           else:
               for start, end, interrupts in _HTML_BLOCKS:
                   if (interrupts or not para) and start.match(text):
                       html = end
                       break
               if html:
                   holders, para = kept, False
                   if html.search(text):
                       html = None
               elif (
                   _RULE.match(text)
                   or _HEADING.match(text)
                   or (in_para and _UNDERLINE.match(text))
               ):
                   holders, para = kept, False
               elif not para:
                   holders, para = kept, True
               yield line
   ```
   Three details must stay as written:
   - The last table row tests `para`, not `in_para`. A lone tag such as `<br>` cannot interrupt a paragraph, even one that continues from a list item.
   - The marker inside a raw HTML block is still yielded, because that block is not a fenced code block.
   - `re.A` stops `re.I` from matching look-alike non-English letters.

7. Run the same pytest command. Save the passing output over `t2-green.log` in the `artifacts` folder named in step 4. If a comparison test reports a body, correct the scanner. Do not remove a line from a list or change an expected answer.

8. Run `uv run ruff check .dev/eval-workspaces/exp-claim-preflight/collect.py .dev/eval-workspaces/exp-claim-preflight/test_collect.py`. Confirm that `datetime` is the only import Task 2 adds to `collect.py`, and that only the two delivery files and the two logs changed.

9. Put these limits in the task result:
   - I checked the HTML rules against the source of the installed parser and traced the code by hand, but ran nothing. The comparison tests are the proof.
   - The suite now compares about 52,000 bodies instead of about 15,700, so expect roughly 5 seconds instead of the 1.58 seconds at extras-3.log:3.
   - Link definitions (lines such as `[a]: /url`) count as paragraph text. From memory, the reference parser also keeps them in an open paragraph, while the installed parser does not, so the two can differ on the line that follows. One rare case stays wrong: a link definition, then `===`, then a fence that starts a list item numbered other than 1, or a lone tag followed by a fence.
   - GitHub's additions to Markdown (footnotes and tables) are not modelled.
differs-by: Raw HTML becomes its own kind of open block, driven by a table of all seven Markdown start and end rules, and each rule is tested against the independent parser. Attempts 1 and 2 did not model HTML at all. Attempt 3 special-cased only the comment.
