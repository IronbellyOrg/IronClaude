model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Not missed: marked met at review-3.md:5 | Restore attempt-3.diff:215-243 and its tests unchanged |
| T2.AC2 | Not missed: marked met at review-3.md:6 | Restore unchanged |
| T2.AC3 | Not missed: marked met at review-3.md:7 | Restore unchanged |
| T2.AC4 | Not missed: marked met at review-3.md:8 | Restore attempt-3.diff:175-194 unchanged |
| T2.AC5 | The finding is supported. Only a line that starts with `<!--` opens raw HTML (attempt-3.diff:151-153). Every other HTML line becomes paragraph text (attempt-3.diff:160-161), so the next three-backtick line opens a code block (attempt-3.diff:148-149) where Markdown sees HTML text. The comparison list holds no HTML tag (attempt-3.diff:447-450), so all 84 tests passed with the fault present (extras-3.log:3). The reviewer's bodies are at review-3.md:14. | Replace attempt-3.diff:73-162 with the code in step 4, and widen the comparison as in steps 1 and 2 |
| T2.AC6 | Not missed: marked met at review-3.md:10 | Restore unchanged |
| T2.AC7 | Not missed: marked met at review-3.md:11 | Restore unchanged |
| T2.AC8 | Not missed: marked met at review-3.md:12 | Restore attempt-3.diff:246-275 unchanged |
| T2.AC9 | Not missed: marked met at review-3.md:13, but those logs belong to code that is being reverted | Record both logs again, in the order of steps 3 and 5 |

differs-by: Raw HTML becomes its own kind of block, driven by one table of all seven CommonMark start and end rules, and the open paragraph's text is kept so that link definitions are judged correctly too. Every earlier attempt modelled only the shapes the last review had named; attempt 3 special-cased the HTML comment and left all other HTML as paragraph text.

steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/test_collect.py`, restore the Task 2 tests.
   - Add `import itertools` (attempt-3.diff:284) and, between `import json` and `import sys`, `import random`.
   - Restore attempt-3.diff:292-446 and attempt-3.diff:468-610 unchanged. Leave out attempt-3.diff:447-467, which step 2 replaces.
   - In the parametrized body test, insert these entries directly after attempt-3.diff:438:
   ```python
        # raw HTML: a fence line inside it is plain text, and each kind has its own end
        ("<div>\n```\n\n```\n" + MARK, False),
        ("<details>\n```\n\n```\n" + MARK, False),
        ("<br>\n\n~~~\n" + MARK + "\n~~~", False),
        ("text\n<br>\n```\n" + MARK, False),
        ("<divx\n```\n" + MARK, False),
        ("<!-- a -->\n```\n" + MARK, False),
        ("> <div>\n```\n" + MARK, False),
        ("<pre>\n```\n</pre>\n" + MARK, True),
        ("<PRE>\n\n```\n</Pre>\n" + MARK, True),
        ("<br>\n~~~\n" + MARK, True),
        ("</div>\n```\n" + MARK, True),
        ('<a href="x" b=1 />\n```\n' + MARK, True),
        ("<?x\n```\n?>\n" + MARK, True),
        ("<!X\n```\n>\n" + MARK, True),
        ("<![CDATA[\n```\n]]>\n" + MARK, True),
        ("- <pre>\n\n  ```\n  </pre>\n" + MARK, True),
        ("> <pre>\n> ```\n" + MARK, True),
        # a paragraph of link definitions only cannot be underlined into a heading
        ("text\n===\n2. ```\n   " + MARK, False),
        ("[a]: /u\n===\n<br>\n```\n" + MARK, False),
        ("[a]: /u\n===\n2. ```\n   " + MARK, True),
        ("[a]:\n/u\n'title'\n===\n2. ```\n   " + MARK, True),
   ```

2. Put this in place of attempt-3.diff:447-467. `markdown_it` is locked (uv.lock:634) through `rich` (uv.lock:1312), which the project declares (pyproject.toml:37). Use a plain import, not a skip.
   ```python
   TRICKY = [
       "", "text", "```", "  ```", "    ```", "````", "~~~", "```x```", "- text",
       "- ```", "  - ```", "1. ```", "2. ```", "-", "===", "<!--", "-->",
       "<div>", "<pre>", "</pre>", "<br>", "- <div>", "- <pre>", "# head", "- - -",
   ]
   PADS = ("", "  ", "    ")


   def fence_disagreements(bodies):
       """The bodies (marker on the last line) where the Markdown parser disagrees."""
       from markdown_it import MarkdownIt

       parser, c, wrong = MarkdownIt("commonmark"), C(), []
       for lines in bodies:
           body, last = "\n".join(lines), len(lines) - 1
           inside = any(
               token.type == "fence" and token.map[0] <= last < token.map[1]
               for token in parser.parse(body)
           )
           if c.is_claim_comment(body, "2026-12-01T10:00:00Z", CUTOFF) is inside:
               wrong.append(body)
       return wrong


   def test_t2_fence_rule_agrees_with_an_independent_markdown_parser():
       wrong = fence_disagreements(
           [*lines, pad + MARK]
           for count in range(4)
           for lines in itertools.product(TRICKY, repeat=count)
           for pad in PADS
       )
       assert not wrong, (len(wrong), wrong[:10])


   def test_t2_fence_rule_agrees_with_the_parser_on_longer_bodies():
       rng = random.Random(1673)
       wrong = fence_disagreements(
           [*rng.choices(TRICKY, k=rng.randint(4, 8)), rng.choice(PADS) + MARK]
           for _ in range(10000)
       )
       assert not wrong, (len(wrong), wrong[:10])
   ```
   Keep quote lines and link definitions out of `TRICKY`. `markdown_it` 4.4.0 handles some of those differently from the reference Markdown algorithm. The hand-written bodies in step 1 cover them.

3. Before any Task 2 code exists in `collect.py`, run `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q` from `/home/coder/workspaces/worktrees/IronClaude/issue-1673`. Save the failing output as `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/artifacts/t2-red.log`.

4. In `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/collect.py`, restore attempt-3.diff:9, attempt-3.diff:17-72 and attempt-3.diff:163-275 unchanged. In place of attempt-3.diff:73-162, write this:
   ```python
   # CommonMark block rules, needed to know which lines lie inside a fenced code block.
   _QUOTE = 0  # an open list item is held as the width of its indent, which is never 0
   _LIST_MARK = re.compile(r"(?:[-+*]|([0-9]{1,9})[.)])(?= |$)")
   _RULE = re.compile(r"([-*_])(?: *\1){2,} *$")
   _HEADING = re.compile(r"#{1,6}(?: |$)")
   _UNDERLINE = re.compile(r"(?:=+|-+) *$")
   _FENCE = re.compile(r"(`{3,})[^`]*$|(~{3,})")
   # A paragraph that holds nothing but link definitions: [label]: target "title"
   _DEFINITIONS = re.compile(
       r"(?:\[(?!\s*\])(?:\\.|[^\\\[\]])+\]:\s*"
       r"(?:<(?:\\.|[^\\<>\n])*>|[^\s<]\S*)"
       r"(?:\s+(?:\"(?:\\.|[^\\\"])*\"|'(?:\\.|[^\\'])*'|\((?:\\.|[^\\()])*\)))?"
       r" *(?:\n|\Z))+",
       re.DOTALL,
   )
   _HTML_NAMES = (
       "address|article|aside|base|basefont|blockquote|body|caption|center|col|colgroup"
       "|dd|details|dialog|dir|div|dl|dt|fieldset|figcaption|figure|footer|form|frame"
       "|frameset|h[1-6]|head|header|hr|html|iframe|legend|li|link|main|menu|menuitem"
       "|nav|noframes|ol|optgroup|option|p|param|search|section|summary|table|tbody|td"
       "|tfoot|th|thead|title|tr|track|ul"
   )
   _HTML_ATTRIBUTE = (
       r" +[a-z_:][a-z0-9_.:-]*"
       r"(?: *= *(?:[^\"'=<>`\x00-\x20]+|'[^']*'|\"[^\"]*\"))?"
   )
   # The seven kinds of raw HTML block: how each starts, and what its last line holds
   # ("^$": it ends at a blank line). Only the last kind cannot interrupt a paragraph.
   _HTML = [
       (re.compile(start, re.I | re.A), re.compile(end, re.I | re.A))
       for start, end in (
           (
               r"<(?:script|pre|style|textarea)(?= |>|$)",
               r"</(?:script|pre|style|textarea)>",
           ),
           (r"<!--", r"-->"),
           (r"<\?", r"\?>"),
           (r"<![a-z]", r">"),
           (r"<!\[(?-i:CDATA)\[", r"\]\]>"),
           (r"</?(?:" + _HTML_NAMES + r")(?= |/?>|$)", r"^$"),
           (
               r"<(?:[a-z][a-z0-9-]*(?:" + _HTML_ATTRIBUTE + r")* */?"
               r"|/[a-z][a-z0-9-]* *)> *$",
               r"^$",
           ),
       )
   ]


   def _split_indent(rest):
       text = rest.lstrip(" ")
       return len(rest) - len(text), text


   def _html_end(text, para):
       """What ends the raw HTML block that starts with this text; None: none starts."""
       for start, end in _HTML[: -1 if para else None]:
           if start.match(text):
               return end
       return None


   def _lines_outside_fences(body):
       """Yield the lines that CommonMark puts neither in a fenced code block nor on a fence."""
       holders = []  # the open list items and quotes, outermost first
       fence = html = None  # the run that opened a fence / what ends the raw HTML block
       para = ""  # the text of the open paragraph
       bare = False  # the last line was an empty list item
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
           # 2. open HTML or an open fence goes on until its end or the end of its holder
           if matched and html:
               yield line
               if html.search(text):
                   html = None
               continue
           if matched and fence:
               run = text.rstrip(" ")
               if indent < 4 and len(run) >= len(fence) and not run.strip(fence[0]):
                   fence = None
               continue
           # 3. new quotes and list items on this line
           kept, in_para = holders[:depth], para if matched else ""
           fence, html, bare = None, None, False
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
               para = in_para = ""
               indent, text = _split_indent(rest)
           # 4. what the rest of the line is; paragraph text keeps every holder open
           if not text:
               bare = len(kept) > depth and kept[-1] != _QUOTE
               holders, para = kept, ""
               continue
           if indent < 4 and (opening := _FENCE.match(text)):
               holders, para, fence = kept, "", opening[1] or opening[2]
               continue
           yield line
           if indent < 4 and (end := _html_end(text, para)):
               holders, para = kept, ""
               html = None if end.search(text) else end
           elif indent < 4 and (
               _RULE.match(text)
               or _HEADING.match(text)
               or (
                   in_para
                   and _UNDERLINE.match(text)
                   and not _DEFINITIONS.fullmatch(para)
               )
           ):
               holders, para = kept, ""
           elif para:
               para += "\n" + text
           else:
               holders, para = kept, text if indent < 4 else ""
   ```
   `is_claim_comment` (attempt-3.diff:165-172) already calls this function and stays as it is.

5. Run the same pytest command and save the passing output as `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/artifacts/t2-green.log`. If a comparison test reports a body, correct the scanner. Do not remove a line from `TRICKY`, lower a count or change an expected answer. If the CommonMark specification shows that the parser is wrong on a reported body, stop and report that body instead of editing the test.

6. Run `uv run ruff check .dev/eval-workspaces/exp-claim-preflight/collect.py .dev/eval-workspaces/exp-claim-preflight/test_collect.py`. Confirm that `datetime` is the only import added to `collect.py`, and that only the two delivery files and the two logs changed.

7. Leave the non-blocking note at review-3.md:15 alone. It asks for `created_at` only on the event kinds that are used. It blocks nothing and touches code already marked met. The parent can order it separately.

8. Put these limits in the task result:
   - I read the installed parser's block rules and traced the code by hand, but ran nothing. The two comparison tests (58,828 bodies, against 15,660 in attempt 3) are the proof.
   - "Fenced code block" here means what CommonMark defines. GitHub's own additions, such as footnotes and tables, are not modelled, and the comparison parser does not check them.
   - A lone tag such as `<br>` directly under a link definition is treated as paragraph text, because the reference algorithm keeps that paragraph open. `markdown_it` starts raw HTML there, so a reviewer using that parser could see a difference on that one shape.
