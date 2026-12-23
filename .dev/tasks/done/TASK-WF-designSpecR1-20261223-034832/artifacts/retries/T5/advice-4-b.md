model: claude-opus-5-5 family: claude rung: top launch: opus

outcome: ready

All evidence citations point into `/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/retries/T5/`. I ran nothing; this comes from reading.

**Shared cause.** Attempt 3 decides what to drop while it is still reading, before it knows how much room there is. It then rebuilds the counts from several separate loss tallies.
- `Keep.add` stores text up to a per-group cap and tallies the rest (`attempt-3.diff:161-173`).
- `_fit` applies a second budget and reads "something was lost" as "there is no room" (`attempt-3.diff:739-753`).
- `_pytest` runs failure titles through a third capped list, whose losses are never carried over (`attempt-3.diff:275-277`).

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T5.AC1 | met (`review-3.md:17-17`). F3.4 sits beside it: titles past the temporary list's cap are never copied (`attempt-3.diff:236-236`, `attempt-3.diff:275-277`), and the stated range comes from the tallies (`attempt-3.diff:784-787`). Lint has the same fault by my trace: a headline and its `-->` line are both marked as failures, so one diagnostic counts as two (`attempt-3.diff:291-293`, `attempt-3.diff:330-332`). | Titles become uncapped line numbers. Counts and ranges come from marked minus printed lines (steps 2 to 5). The shared test check verifies the notes in every capture test (step 6). |
| T5.AC2 | met (`review-3.md:18-18`) | None. Keep `_clean`. |
| T5.AC3 | met (`review-3.md:19-19`) | None. `_prompt` and `_Slot` do not use the line selection. |
| T5.AC4 | met (`review-3.md:20-20`) | Keep `_read`, `_result`, every pattern and every pass/fail rule. Only what is stored per line changes. |
| T5.AC5 | An error line over the cap is tallied as lost when added (`attempt-3.diff:168-173`). That sets `full`, which refuses every first and last line (`attempt-3.diff:740-741`, `review-3.md:25-25`). Removing `full` alone is not enough: a 199,400-byte error line still fills its group's byte cap, starves later short error lines, and then does not fit in the summary either (`attempt-3.diff:169-171`). | Remove the group caps and the `full` rule. Each line is tried against the room really left, and one that does not fit costs only itself. |
| T5.AC6 | met (`review-3.md:22-22`) | Reading now stores one bit per marked line and no text. Measure again and rewrite the record. |
| T5.AC7 | met (`review-3.md:23-23`) | Still one function and one row. The fake kind calls `keep.add(0, number)` without text. |

differs-by: While reading, a kind only marks line numbers by priority, and nothing is stored, capped or dropped. One later function re-reads the raw copy and picks text against the real remaining room, and every left-out count and range is computed as marked lines minus printed lines.

steps:
1. Copy the nine files with `git show bf7210da5ace89632db7d0f5e26c83dc4d3a377a:<path>`: `src/superclaude/cli/evidence/summarize.py`, `tests/evidence/conftest.py`, and `tests/evidence/test_summarize_{command,diff,lint,never_pass,prompt,pytest,review,transcript}.py`. Write the tests of steps 6 and 7 first and see the new ones fail.

2. In `summarize.py`, delete `_count`, the text buckets, the `lost` tallies, `picked`, `failing` and `_fit`. Give `_Numbers` an iterator and replace `Keep`:
   ```python
   # in _Numbers
   def __iter__(self):
       for at, byte in enumerate(self._bits):
           while byte:
               low = byte & -byte
               yield at * 8 + low.bit_length() - 1
               byte ^= low

   class Keep:
       """The raw lines a kind wants, by priority: numbers only, so nothing is lost here."""

       def __init__(self):
           self.marks = [_Numbers() for _ in range(4)]
           self.wanted = _Numbers()  # each line once, whatever its priorities

       def add(self, priority: int, first: int, last: int | None = None) -> None:
           """Mark one line, or every line from ``first`` to ``last``."""
           for number in range(max(first, 1), (first if last is None else last) + 1):
               self.marks[priority].add(number)
               self.wanted.add(number)
   ```

3. Add the only place that applies a budget:
   ```python
   def _marked(raw, marks):
       left = len(marks)
       if not left:
           return
       for number, chunk, starts in _chunks(raw):
           if starts and number in marks:
               yield number, _clean(chunk)
               left -= 1
               if not left:
                   return

   def _whole(raw, wanted, lines_left, bytes_left):
       """Every wanted line, or None when they do not all fit."""
       if len(wanted) > lines_left:
           return None
       chosen = {}
       for number, text in _marked(raw, wanted):
           block = number - 1 not in chosen
           lines_left -= 1 + block
           bytes_left -= len(text) + 1 + block * _BLOCK_BYTES
           if lines_left < 0 or bytes_left < 0:
               return None
           chosen[number] = text
       return chosen

   def _choose(raw, keep, lines_left, bytes_left):
       """Lines by priority; one that does not fit costs only itself."""
       chosen = {}
       for marks in keep.marks:
           for number, text in _marked(raw, marks):
               if lines_left <= 0:
                   break
               if number in chosen:
                   continue
               # A line starts a block, extends one, or joins two into one.
               blocks = 1 - (number - 1 in chosen) - (number + 1 in chosen)
               size = len(text) + 1 + blocks * _BLOCK_BYTES
               if 1 + blocks <= lines_left and size <= bytes_left:
                   chosen[number] = text
                   lines_left -= 1 + blocks
                   bytes_left -= size
       return chosen
   ```

4. Change `_blocks` to take `raw` first, and pass it from `summarize`. Keep the blank-tail removal and the block printing as they are. Replace the start and the counting:
   ```python
   source = pick.keep
   chosen = _whole(raw, source.wanted, lines_left, bytes_left)
   truncated = chosen is None
   if truncated:
       source = pick.fallback or source
       chosen = _choose(raw, source, lines_left - 2, bytes_left - _NOTE_BYTES)
   if any(number not in chosen for number in source.marks[OUTCOME]):
       return None
   # ... numbers, blank tail and body as before ...
   failures = first = last = 0
   if truncated:
       printed = set(numbers)
       for number in source.marks[FAILING]:
           if number not in printed:
               failures, first, last = failures + 1, first or number, number
   cut = len(pick.keep.wanted) - len(numbers) - failures if truncated else 0
   ```

5. Convert the kinds to numbers. Do not change what they recognize or judge.
   - Drop the text argument from every `keep.add` and `index.add`. Remove all `deque` use and its import. Set `number = 0` before each loop. A tail becomes `keep.add(END, number - 39, number)`, or `number - 29` for transcript.
   - `_command`: the context before an error becomes `keep.add(REST, number - 2, number - 1)`. `last` is a number.
   - `_pytest`: `names` becomes `_Numbers()`. If there are no short-summary ids, run `for number in names: keep.add(FAILING, number)`, after any tail marking, because the loop reuses `number`. Keep `outcome` as `(number, text)`, since its text is tested, but mark only `outcome[0]`. Mark an earlier run's result line `END`, never `FAILING`, because it is not a failing id.
   - `_lint`: `last` and `stated` are numbers. A line matching `\s*--> ` whose previous line is in `keep.marks[FAILING]` is marked `END`; every other diagnostic stays `FAILING`. Both still set `pick.failing`.
   - `_review` and `_transcript`: `failed`, `stated`, `result` and `last` are numbers starting at 0. Change `pick.failing = failed is not None` to `bool(failed)`; otherwise every review and transcript is recorded as failing.
   - Update the module docstring and the `Pick.fallback` comment to describe marking first and choosing later.

6. In `conftest.py`, extend `_check` so that every capture test verifies the notes:
   ```python
   _NOTES = re.compile(
       rb"(?:\n@@ cut (\d+) lines; see raw)?"
       rb"(?:\nfailures-elided: (\d+) raw: (\d+)-(\d+))?\n\Z"
   )
   # in _check, after the block loop
   cut, elided, a, b = (int(n or 0) for n in _NOTES.search(text).groups())
   printed = {n for x, y, *_ in blocks(text) for n in range(x, y + 1)}
   assert header["kept"] + cut + elided <= len(raw)
   assert header["truncated"] or not (cut or elided)
   if elided:
       assert 1 <= a <= b <= len(raw) and elided <= b - a + 1
       assert not {a, b} & printed
   ```

7. Add these tests:
   - `test_summarize_command.py`, F3.3 for every kind that marks failures (`command`, `transcript`, `lint`, `pytest`, `review`). Put one failing line among short lines, for `command` and `transcript` with at least 50 fillers on each side. Capture it once ending in `x`, and once ending in `x` repeated 199,400 and 200,100 times. Assert that the long capture's `kept` equals the short one's minus that line, that the text ends with `failures-elided: 1 raw: <n>-<n>`, and that there is no `@@ cut` line. Use `exit_code=1`.
   - `test_summarize_command.py`: one error line of 199,400 `x` followed by 500 short `ERROR: <i>` lines. Assert all 500 are kept.
   - `test_summarize_command.py`: change the fake kind to `pick.keep.add(0, number)`.
   - `test_summarize_pytest.py`, F3.4: give `log()` a `short=True` option that leaves out the short summary section when False. With 1,500 failures, assert that printed titles plus `failures-elided` equal 1,500 and that the range ends at the raw line number of the last title.
   - `test_summarize_lint.py`: 2,000 full-format diagnostics (headline, `-->` line, code line). Assert that printed headlines plus `failures-elided` equal 2,000.

8. Run `uv run pytest tests/evidence -q -p no:cacheprovider` and `uv run ruff check src/superclaude/cli/evidence tests/evidence`. Rewrite `./artifacts/t5-memory.md` with the new peak for every shape. If any shape exceeds 65536 KiB, stop and report.

9. State two accepted limits in the module docstring:
   - The raw copy is read again, up to five more times, to keep memory flat.
   - Failing lines rank above the first and last lines, so about 1,000 real error lines can still push those out. The notes then state exact numbers.

Not checked: none of the code above was run, and the added reading time on 50 MB inputs is unmeasured. I left the open minor notes alone, such as coloured pytest output not being recognized. The lint double count and the earlier-run result line are my own finds from reading, not reviewer findings. I included them because they are the same wrong-count fault.

attempt-3.diff is now the summary attempt-3.md; the line numbers cited here refer to the full copy, .dev/evidence/TASK-WF-designSpecR1-20261223-034832/attempt-3-20261223T121933Z-6523270f.log.
