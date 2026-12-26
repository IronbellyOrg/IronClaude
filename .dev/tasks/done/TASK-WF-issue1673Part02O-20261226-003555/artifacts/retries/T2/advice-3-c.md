model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Not missed, marked met at review-2.md:3 | Restore attempt-2.diff:142-170 and its tests unchanged |
| T2.AC2 | Not missed, marked met at review-2.md:4 | Restore unchanged |
| T2.AC3 | Not missed, marked met at review-2.md:5 | Restore unchanged |
| T2.AC4 | Not missed, marked met at review-2.md:6 | Restore attempt-2.diff:102-121 unchanged |
| T2.AC5 | Each line is stripped before the fence check (attempt-2.diff:87), so a fence indented 4 columns wrongly closes the block (review-2.md:12). A list marker is only an optional prefix in one pattern (attempt-2.diff:76), and only the fence run is remembered (attempt-2.diff:96), so the end of a list item never ends the block (review-2.md:13). The hand-picked bodies (attempt-2.diff:329-344) contain neither shape, so all 68 tests passed (extras-2.log:2). | Replace attempt-2.diff:73-99 with the scanner in step 4, and check it against an independent Markdown parser in the test file |
| T2.AC6 | Not missed, marked met at review-2.md:8 | Restore unchanged |
| T2.AC7 | Not missed, marked met at review-2.md:9 | Restore unchanged |
| T2.AC8 | Not missed, marked met at review-2.md:10 | Restore attempt-2.diff:173-202 unchanged |
| T2.AC9 | Not missed, marked met at review-2.md:11, but those logs belong to code that is being reverted | Record both logs again, in the order of steps 3 and 5 |

differs-by: The scanner keeps a stack of the open list items and quotes, and removes each one's indentation from a line before it looks for a fence. Both earlier attempts matched single stripped lines and kept no record of the enclosing block.

steps:
1. Restore the Task 2 tests from attempt-2.diff:211-491 into `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/test_collect.py`. Add these bodies to the parametrized body test (attempt-2.diff:326-348). M stands for the marker, so write them with `MARK`.
   - Expected False:
     - `"```\n    ```\nM\n```"` (finding F2.1)
     - `"```\n\t```\nM\n```"` (F2.1 with a tab)
     - `"   ```\ncode\n     ```\nM\n```"`
     - `"- ```\n  code\n\n  M\n  ```"`
     - `"- ```\n      ```\n  M\n  ```"`
     - `"1. a\n   - b\nlazy\n     ```\n     M\n     ```"`
     - `"> ```\n```\nM\n```"`
   - Expected True:
     - `"- ```\n  code\n\nM"` (finding F2.2)
     - `"    ```\nM"`
     - `"   ```\ncode\n  ```\nM"`
     - `"- a\n  - ```\n    code\n  M"`
     - `"text\n2. ```\nM"`
     - `"> ```\n> code\nM"`
     - `"- > text\nlazy\n  ```\n  code\nM"`
     - `"<!--\n```\n-->\nM"`

2. Add one comparison test to the same file, and add `import itertools` at the top if it is missing. `markdown_it` is already locked (uv.lock:634) as a dependency of `rich` (uv.lock:1312), which the project declares (pyproject.toml:37). The standard-library rule covers only the collector. Use a plain import, not a skip.
   ```python
   TRICKY = [
       "", "text", "```", "  ```", "    ```", "````", "~~~", "```x```", "- text",
       "- ```", "  - ```", "1. ```", "2. ```", "-", "===", "<!--", "-->",
   ]


   def test_t2_fence_rule_agrees_with_an_independent_markdown_parser():
       from markdown_it import MarkdownIt

       parser, c, wrong = MarkdownIt("commonmark"), C(), []
       for count in range(4):
           for lines in itertools.product(TRICKY, repeat=count):
               for pad in ("", "  ", "    "):
                   body = "\n".join([*lines, pad + MARK])
                   inside = any(
                       token.type == "fence" and token.map[0] <= count < token.map[1]
                       for token in parser.parse(body)
                   )
                   if c.is_claim_comment(body, "2026-12-01T10:00:00Z", CUTOFF) is inside:
                       wrong.append(body)
       assert not wrong, (len(wrong), wrong[:10])
   ```
   Keep quote lines out of `TRICKY`. For a quoted fence followed by plain text and then `2.`, this parser departs from the reference Markdown algorithm. The hand-written bodies in step 1 cover quotes.

3. Before any Task 2 code exists in `collect.py`, run `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q` from the checkout root. Save the failing output as `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/artifacts/t2-red.log`.

4. Restore the Task 2 code from attempt-2.diff:9 and attempt-2.diff:19-202 into `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/collect.py`, with two changes.
   - Replace the two patterns and their "shortcut" comment (attempt-2.diff:73-77) with this code:
   ```python
   # Markdown block rules, needed to know which lines lie inside a fenced code block.
   _QUOTE = 0  # an open list item is held as the width of its indent, which is never 0
   _LIST_MARK = re.compile(r"(?:[-+*]|([0-9]{1,9})[.)])(?= |$)")
   _RULE = re.compile(r"([-*_])(?: *\1){2,} *$")
   _HEADING = re.compile(r"#{1,6}(?: |$)")
   _UNDERLINE = re.compile(r"(?:=+|-+) *$")
   _FENCE = re.compile(r"(`{3,})[^`]*$|(~{3,})")


   def _split_indent(rest):
       text = rest.lstrip(" ")
       return len(rest) - len(text), text


   def _lines_outside_fences(body):
       """Yield the non-blank lines that are neither in a fenced code block nor a fence."""
       holders = []  # the open list items and quotes, outermost first
       leaf = None  # the run that opened a fence, or "-->" inside an HTML comment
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
           # 2. an open fence or comment goes on until its end or the end of its holder
           if leaf and matched:
               run = text.rstrip(" ")
               if leaf == "-->":
                   yield line
                   if leaf in text:
                       leaf = None
               elif indent < 4 and len(run) >= len(leaf) and not run.strip(leaf[0]):
                   leaf = None
               continue
           # 3. new quotes and list items on this line
           kept, in_para, leaf, bare = holders[:depth], para and matched, None, False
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
           elif fence := _FENCE.match(text):
               holders, para, leaf = kept, False, fence[1] or fence[2]
           else:
               if text.startswith("<!--"):
                   holders, para = kept, False
                   leaf = None if "-->" in text else "-->"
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
   - In `is_claim_comment`, keep the signature and the claim-window check. Replace the loop (attempt-2.diff:85-99) with `return any(line.strip() == CLAIM_MARKER for line in _lines_outside_fences(body or ""))`.
   - Keep the closing-fence limit as written: at most 3 columns inside the enclosing list item or quote. The fix text at review-2.md:12 measures from the opening fence instead. Both give the result the finding asks for, but Markdown measures from the enclosing block. The third False body in step 1 pins this.

5. Run the same pytest command and save the passing output as `t2-green.log` in the same `artifacts` folder. If the comparison test reports a body, correct the scanner. Do not remove a line from `TRICKY` or change the expected answer.

6. Run `uv run ruff check .dev/eval-workspaces/exp-claim-preflight/collect.py .dev/eval-workspaces/exp-claim-preflight/test_collect.py`. Confirm that `collect.py` gained no import beyond `datetime` from the standard library, and that no file changed except the two delivery files and the logs.

7. Put these limits in the task result:
   - I traced the code by hand against the listed bodies and did not run it. The comparison test is the proof.
   - A fence written directly under an HTML tag such as `<details>`, with no blank line between, still counts as a fence. Strict Markdown treats it as raw HTML until the next blank line. HTML comments are handled.
