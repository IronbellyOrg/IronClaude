pick: advice-3-c.md; runner-up: none; reason: critique adviser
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
differs-by: The scanner keeps a stack of the open list items and quotes, and removes each one's indentation from a line before it looks for a fence. Both earlier attempts matched single stripped lines and kept no record of the enclosing block.
