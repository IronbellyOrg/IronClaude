model: claude-gw-tier1a family: claude rung: top launch: opus

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | It was not missed. The review marks it met (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/retries/T1/review-2.md:2`), and the attempt failed on the form `E` fence rule alone. The code and tests that meet it are at `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/retries/T1/attempt-2.diff:234-258`. | Rebuild the form `B` builder and its two tests unchanged. |
| T1.AC2 | The listed cases were met (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/retries/T1/review-2.md:3`), but the fence rule behind form `E` is wrong (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/retries/T1/review-2.md:5`). The hand-written pattern allows only spaces before the fence marks, so it misses ``- ``` ``. It also accepts any text after them, so a line starting with inline triple backticks opens a fence (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/retries/T1/attempt-2.diff:90`). That false fence then drops every line to the end (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/retries/T1/attempt-2.diff:94-104`). The test cases cover neither shape (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/retries/T1/attempt-2.diff:342-350`). | Let the installed Markdown parser say which lines are fenced. Add a test case for each missed shape, and one for a never-closed fence inside a list item. |
| T1.AC3 | It was not missed. The review marks it met (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/retries/T1/review-2.md:4`), and the module only loads local files (`.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/retries/T1/attempt-2.diff:21-46`). | Keep that loading code. The one new import, `markdown_it`, only parses text in memory: no network, no subprocess. |

differs-by: The module no longer decides what a fence is with its own pattern. It takes the fenced line ranges from `markdown-it-py`, a Markdown parser already locked in this project (`uv.lock:633-634`) through the declared dependency `rich` (`uv.lock:1306-1310`, `pyproject.toml:37`).

steps:
1. Recreate `/home/coder/workspaces/worktrees/IronClaude/issue-1731/.dev/issues/1731/research/jevforms.py` and `/home/coder/workspaces/worktrees/IronClaude/issue-1731/tests/skills/test_issue_jev_forms.py` from `attempt-2.diff`. Change only what steps 2 to 4 name.
2. In `jevforms.py`, delete `_FENCE`. Add `from markdown_it import MarkdownIt` as a third-party import after the standard library ones. Beside the other constants add:
   ```python
   # Block structure only. "code" and "html_block" are off so that a deeply indented
   # fence, or one right under an HTML tag, still counts as a fence.
   _BLOCKS = MarkdownIt("commonmark").disable(["code", "html_block", "inline"])
   ```
   Turning off `inline` skips work this module never uses.
3. Replace the body of `outside_fences` and keep its name and caller:
   ```python
   def outside_fences(text: str) -> list[str]:
       """The lines outside code fences, as a Markdown parser finds them."""
       text = text.replace("\r\n", "\n").replace("\r", "\n")  # the parser's line ends
       fenced: set[int] = set()
       for token in _BLOCKS.parse(text):
           if token.type == "fence":
               fenced.update(range(*token.map))
       return [line for n, line in enumerate(text.split("\n")) if n not in fenced]
   ```
   Use `split("\n")`, not `splitlines()`. The latter also splits on other characters, which would shift the parser's line numbers. Leave `rich_line` as it is: comments are still removed first, then fences, then `_ITEM` picks the list lines, then `clean` runs.
4. In the tests, keep every existing case. Add this one to the list of bodies that must give the plain line:
   ``"- ```\n  - inside a fence after a list marker\n  ```\nPlain words."``
   Then add one parametrized test asserting `forms.rich_line(record(5, body)) == "#5 [OPEN] A title :: - real ask"` for these two bodies:
   - ``"```x``` is the flag.\n- real ask\n"`` (inline triple backticks do not open a fence)
   - ``"- ```\n  - inside\n- real ask\n"`` (a never-closed fence in a list item ends with that item)
5. Run `uv run pytest tests/skills/test_issue_jev_forms.py -v` and `uv run ruff check .dev/issues/1731/research tests/skills/test_issue_jev_forms.py`. I had no way to run code, so the expected results come from reading the parser's source (`.venv/lib/python3.11/site-packages/markdown_it/rules_block/fence.py:79-103`).
6. Do not edit `pyproject.toml`, which is outside the allowed files. Report one risk to the parent: the Task 3 freeze list does not cover the parser's version, so a dependency upgrade between freezing and scoring could change form `E` lines unnoticed.
