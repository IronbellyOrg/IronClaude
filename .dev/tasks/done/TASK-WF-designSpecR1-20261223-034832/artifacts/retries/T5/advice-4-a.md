model: claude-opus-5-5 family: claude rung: top launch: opus

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T5.AC1 | The criterion was marked met (`review-3.md:17-17`), but F3.4 (`review-3.md:26-26`) is a wrong count these tests never looked for. The shared test check compares ranges and hashes, never the left-out numbers (`attempt-3.diff:934-948`). The count is wrong because pytest titles go through a second list that stops at 1,000 lines, and only the stored ones are copied over (`attempt-3.diff:169-173`, `attempt-3.diff:275-277`). | Collect line numbers without any cap. Make the shared check prove, for every kind, that printed + cut + elided equals the raw line count (steps 2, 5 and 6). |
| T5.AC2 | met (`review-3.md:18-18`) | None. `_clean` stays as it is. |
| T5.AC3 | met (`review-3.md:19-19`) | None. `_prompt` and `_Slot` stay as they are. |
| T5.AC4 | met (`review-3.md:20-20`) | None to the pass rules. Keep `_read`, `_FAILING`, `quoted` and `_result`. |
| T5.AC5 | F3.3 (`review-3.md:25-25`). A line too long to store is counted as a lost failure (`attempt-3.diff:169-173`). One lost failure then refuses every lower priority, whatever room is left (`attempt-3.diff:740-741`, `attempt-3.diff:748-753`). The first 30 lines also sit in the lowest group (`attempt-3.diff:597-598`), and the fixture has no long line (`attempt-3.diff:1731-1740`). | Judge each line on its own, with no switch that closes later groups. Short failure lines and both ends go in before any line over 1,000 bytes (steps 3 and 4). |
| T5.AC6 | met (`review-3.md:22-22`) | The storage changes and the file is read more than once, so measure again and rewrite the record (step 7). |
| T5.AC7 | met (`review-3.md:23-23`) | Still one function and one row. The fake kind now adds a line number without its text. |

differs-by: While reading, a kind only marks line numbers, in sets that have no cap and hold no text. One function then re-reads the raw file, and it is the only place where a line can be left out. All left-out counts come from those sets and the raw line total, never from what overflowed a buffer.

steps:
1. Restore the nine files with `git show bf7210da5ace89632db7d0f5e26c83dc4d3a377a:<path>`: `src/superclaude/cli/evidence/summarize.py`, `tests/evidence/conftest.py`, and `tests/evidence/test_summarize_{command,diff,lint,never_pass,prompt,pytest,review,transcript}.py`. Write the tests of step 6 first and see the F3.3 and F3.4 cases fail.

2. In `summarize.py`, delete `_count`, the old `_Numbers`, the old `Keep`, `Pick.fallback` and `_fit`. Add the code below. The pages keep a nearly empty set small even in a file with millions of lines.
```python
OUTCOME, FAILING, END, START, REST, WHOLE = range(6)  # WHOLE: only if all fits
_LONG = 1000  # a longer line waits until the short failures and both ends are in

class _Numbers:
    """A set of line numbers, one bit each, in pages made on first use."""

    def __init__(self):
        self.pages: dict[int, bytearray] = {}
        self.size = self.last = 0

    def add(self, number: int) -> None:
        page = self.pages.get(number >> 15)
        if page is None:
            page = self.pages[number >> 15] = bytearray(4096)
        at, bit = (number >> 3) & 4095, 1 << (number & 7)
        if not page[at] & bit:
            page[at] |= bit
            self.size += 1
            self.last = max(self.last, number)

    def __contains__(self, number: int) -> bool:
        page = self.pages.get(number >> 15)
        return page is not None and bool(page[(number >> 3) & 4095] & 1 << (number & 7))

    def numbers(self, step: int = 1) -> Iterator[int]:
        """The members in order; ``step=-1`` gives them backwards."""
        for key in sorted(self.pages)[::step]:
            for at in range(4096)[::step]:
                if byte := self.pages[key][at]:
                    for bit in range(8)[::step]:
                        if byte >> bit & 1:
                            yield (key << 15) + (at << 3) + bit

class Keep:
    """The line numbers a kind picked, by rank; nothing is dropped here."""

    def __init__(self):
        self.ranks = [_Numbers() for _ in range(6)]

    def add(self, rank: int, number: int) -> None:
        self.ranks[rank].add(number)
```

3. Add the one selection function, and use it in `_blocks(raw, keep, of, lines_left, bytes_left)`.
```python
_ORDER = (
    (OUTCOME, BYTE_LIMIT),
    (FAILING, _LONG), (END, _LONG), (START, _LONG),
    (FAILING, BYTE_LIMIT), (END, BYTE_LIMIT), (START, BYTE_LIMIT), (REST, BYTE_LIMIT),
)

def _take(raw, chosen, wanted, longest, room) -> bool:
    """Copy into ``chosen`` each wanted line that fits; False if one did not.

    Each line is judged on its own: one that is too long never shuts out the next.
    """
    whole, last = True, max(numbers.last for numbers in wanted)
    for number, chunk, starts in _chunks(raw):
        if number > last:
            break
        if not starts or number in chosen or not any(number in n for n in wanted):
            continue
        text = _clean(chunk)
        blocks = 1 - (number - 1 in chosen) - (number + 1 in chosen)
        size = len(text) + 1 + blocks * _BLOCK_BYTES
        if len(text) <= longest and 1 + blocks <= room[0] and size <= room[1]:
            chosen[number] = text
            room[0] -= 1 + blocks
            room[1] -= size
        else:
            whole = False
            if room[0] <= 0:
                break
    return whole
```
   - First call `_take` once with all six ranks, `BYTE_LIMIT` and the full room. If it returns True, everything marked is printed and there are no notes.
   - Otherwise start again with an empty `chosen` and the room less 2 lines and `_NOTE_BYTES`, and call `_take` once for each row of `_ORDER`. `WHOLE` is not in `_ORDER`.
   - Return None if any `OUTCOME` number is missing from `chosen`.
   - Keep the existing code that drops blank lines at the end and writes the `@@ raw` blocks.
   - If not everything fitted, compute the notes only like this, where `numbers` is the final printed list:
```python
        printed, failing = set(numbers), keep.ranks[FAILING]
        elided = failing.size - sum(n in failing for n in numbers)
        cut = of - len(numbers) - elided
        if cut:
            body.append(f"@@ cut {cut} lines; see raw".encode())
        if elided:
            first = next(n for n in failing.numbers() if n not in printed)
            last = next(n for n in failing.numbers(-1) if n not in printed)
            body.append(f"failures-elided: {elided} raw: {first}-{last}".encode())
```
   - Add `lines: int = 0` to `_Seen`, set `seen.lines = number` inside the loop of `_read`, and pass it to `_blocks` as `of`.

4. Change every kind to `keep.add(rank, number)` without text. The `tail` and `before` queues hold numbers only. Leave the pass and fail logic alone.
   - `_command`: first 20 lines `START`, error lines `FAILING`, their context `REST`, last 40 `END`, last non-blank line `OUTCOME`.
   - `_transcript`: first 30 `START`, last 30 `END`, matching lines `FAILING`, failing and result lines `OUTCOME`.
   - `_review`: every line `REST` (not `END`, or plain text would go in ahead of findings over 1,000 bytes), `path:line` lines `FAILING`, verdict lines `OUTCOME`.
   - `_diff`: every line `WHOLE`, stat block and `diff ` lines `END`, hunk headers `REST`.
   - `_lint`: diagnostics `FAILING`, but a `--> file:line` line or a `: note: ` line goes to `REST`, because it belongs to a diagnostic already counted. It still sets `pick.failing`.

5. `_pytest`:
   - Make `names` a plain `_Numbers`. After the loop, `if not ids: keep.ranks[FAILING] = names`. This closes F3.4 because nothing is copied and nothing is capped.
   - Put the "short test summary info" title and the result line of an earlier run in `END`, so `FAILING` holds only failing ids and the count is a count of failures.
   - Match titles, result lines, `FAILED ` and `ERROR ` against the line without colour codes: `shown = _ANSI.sub(b"", text) if b"\x1b" in text else text`. Coloured pytest output is not recognized today. Store `shown` in `outcome`.

6. Tests.
   - `conftest.py`, in `_check`, for every kind except `prompt`: `kept=` equals the number of copied lines. If `truncated` is no, there is no cut or elided note. If it is yes, and the body is not the bounded error note, then copied + cut + elided equals `of`. Read the two notes only from the last lines of the file. Both ends of the elided range must be lines that were not printed.
   - `test_summarize_command.py`: a test over `command` and `transcript`, with 100 short lines and these error lines in the middle: one of 200,100 bytes, one of 199,000 bytes, and two of 150,000 bytes. Assert that all first and last lines (20 and 40 for `command`, 30 and 30 for `transcript`) are kept and that `failures-elided` is 1 in all three cases.
   - `test_summarize_pytest.py`: 1,500 failures with the short summary section removed. Kept titles plus `failures-elided` equals 1,500, and the range ends at the raw line number of the last title. Add a coloured passing log that is `pass`.
   - `test_summarize_lint.py`: 2,000 diagnostics in the two-line `F401 ...` and ` --> a.py:1:8` form. Kept `F401` lines plus `failures-elided` equals 2,000.
   - `test_summarize_review.py`: a report over the cap whose 20 findings are each about 1,500 bytes. All 20 are kept.
   - Fake kind: `pick.keep.add(0, number)`.

7. Run `uv run pytest tests/evidence -q -p no:cacheprovider` and `uv run ruff check src/superclaude/cli/evidence tests/evidence`. Rewrite `./artifacts/t5-memory.md` with the new peak of every shape. Also measure once, outside the suite, 50 MB of `b"x\n"` for `command`, `review` and `pytest`, and record it, because very short lines make the number sets largest. If any peak is over 65536 KiB, stop and report.

8. State these limits in the module docstring.
   - When there are more short failure lines than room, they still go in before the first and last lines. That follows the task's rule for a reached cap.
   - A failure line over 1,000 bytes goes in after both ends, and is counted if it does not fit.
   - An output over the cap is read several more times, which costs time but no memory.
   - I ran nothing. The code above is traced by reading only, so the tests of step 6 are the proof.

attempt-3.diff is now the summary attempt-3.md; the line numbers cited here refer to the full copy, .dev/evidence/TASK-WF-designSpecR1-20261223-034832/attempt-3-20261223T121933Z-6523270f.log.
