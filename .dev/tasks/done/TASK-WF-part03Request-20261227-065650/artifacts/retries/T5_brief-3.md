pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 5: Check the rulings and compute arm B's outcomes
Acceptance criteria:
- Each of `kept`, `disproved` and `unproven` has a passing and a failing example. A `kept` without a non-blank trigger, path or wrong result, or whose path cites no added line, is `unproven`.
- A `disproved` with an empty or blank quote, with a quote that is only a line number or mark, or not found as D9 says, is `unproven`.
- A quote `==` that stands in an added line disproves; a single letter or digit that stands there is `unproven` (M8).
- A `disproved` quote found only in a deleted line, only in a file header or `@@` line, or only in a block that was not sent, is `unproven` (M9).
- A quote that itself holds quote marks is read whole; an invented quote with an inner quote mark whose first part is in the change is `unproven`.
- A reply that leaves out a sent finding, rules on one not sent, rules twice on one, or uses another ruling word is unparseable; list marks, bold and code marks are accepted.
- Arm B blocks when a finding is `kept` or a protected finding is graded `blocking`; a protected finding that is not blocking does not block and stays in the returned list as a warning; no findings gives `does not block`.
- A disproved finding that cites a forbidden folder gives `cannot-verify` when nothing blocks, also when that disproved finding would be graded blocking.
- `b_today` grades every finding that is not `disproved`, protected ones included, and blocks when one is `blocking`.
- `./artifacts/t5-red.md` and `./artifacts/t5-green.md` are the saved failing and passing runs.
Steps:
1. Write `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py` first, starting from the cases in attempt-2.md:130-272, with the two test repairs from the T5.AC3 and T5.AC8 rows. Add these cases:
   - **Read as `kept`:** `**trigger**="a" **path**=a.py:2 **wrong**="w"`, the same with `__` around the keys, `path=__a.py:2__`, and `trigger="sets "x"" path=a.py:2 wrong="w"`.
   - **Path kept whole:** `path=__init__.py:2` must come back from the reader with its underscores.
   - **Refused:** `trigger="a",path=a.py:2,wrong="w"`, `trigger="a" path: a.py:2 wrong: "w"`, `trigger="a" wrong="w" path=a.py:2`, `trigger="a" wrong="the "x""`, and `trigger="a" path=a.py:2,wrong=w`.
2. Run the tests, see them fail, and save the run as `t5-red.md`.
3. In `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py`, add:
   ```python
   def _key(name):
       return rf"\s+{_RUN}{name}{_RUN}="

   _OPEN, _END = rf'{_RUN}"', rf'"{_RUN}'
   # "__" is stripped only as a pair, so __init__.py stays whole
   _PATH = rf'[*`]*(?P<u>__)?(?P<path>[^\s"*`,;=]*?)(?(u)__)[*`]*(?=\s|$)'
   # the full form: the only kept line whose values may hold quote marks
   _FULL = re.compile(
       _key("trigger") + _OPEN + "(?P<trigger>.*?)" + _END
       + _key("path") + _PATH
       + _key("wrong") + _OPEN + "(?P<wrong>.*)" + _END
   )
   # a field is missing: read only when no value holds a quote mark, so nothing can swallow a key
   _PART = re.compile(
       f'(?:{_key("trigger")}{_OPEN}(?P<trigger>[^"]*){_END})?'
       f'(?:{_key("path")}{_PATH})?'
       f'(?:{_key("wrong")}{_OPEN}(?P<wrong>[^"]*){_END})?'
   )
   _DISPROVED = re.compile(f'(?:{_key("quote")}{_OPEN}(?P<quote>.*){_END})?')
   ```
4. Write `parse_disprove` as in attempt-2.md:110-123, with these choices for the text after the ruling word:
   - `kept`: `_FULL.fullmatch(rest) or _PART.fullmatch(rest)`
   - `disproved`: `_DISPROVED.fullmatch(rest)`
   - `unproven`: `rest` must be empty

   For the start of the line, use the pattern at attempt-2.md:97, but write the colon part as `{_RUN}(?::{_RUN})?\s+` so two runs of marks never sit side by side.
5. In `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/ftd/disprove.py`, rebuild the ruling check and both outcome functions as in attempt-2.md:42-86. The one change: pass `ruling["path"]` to `reply.place` without `.strip(...)`, because the pattern now removes the marks.
6. Run the whole folder's tests and save the passing run as `t5-green.md`. For Task 6, record one limit: an incomplete `kept` line with quote marks inside a value is asked again, not marked `unproven`.

I read the patterns through by hand and ran nothing, so the failing and passing test runs are the real check.
differs-by: the reader states which `kept` lines are valid instead of listing what `trigger` may not cross. Quote marks inside a value are read only when all three fields are present and in order. Any other `kept` line may hold none, and anything left over refuses the reply.
