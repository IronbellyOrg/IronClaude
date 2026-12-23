model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path on this install

outcome: ready

All evidence citations below point into `/home/coder/workspaces/worktrees/IronClaude/issue-1591/.dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/retries/T5/`. I ran nothing; this comes from reading the files.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T5.AC1 | met (`review-2.md:10-10`) | None to behavior. Copy the tests, then apply step 9. |
| T5.AC2 | met (`review-2.md:11-11`) | None. Keep `_clean` as it is. |
| T5.AC3 | met (`review-2.md:12-12`) | Only the input changes: `_prompt` reads `scan.chunks()`. |
| T5.AC4 | Every kind had to remember to protect itself. `_lines` records skipped text only if the caller passes `pick` (`attempt-2.diff:66-72`), and `_transcript` does not (`attempt-2.diff:556-556`). `Pick` starts at "recognized" and "passed" (`attempt-2.diff:143-146`). Text after a passing JSON result blocks the pass only if it matches a list of failure forms (`attempt-2.diff:569-571`). `_command` keeps a line as an error by one pattern but judges it by narrower ones (`attempt-2.diff:318-330`). | One shared reader holds all the evidence for a pass and starts at "not proven" (steps 2 to 8). |
| T5.AC5 | Marked met (`review-2.md:14-14`), but F2.8 is a hole in the same requirement. Only one line gets the protected outcome slot, and a failure line pushes the result line out (`attempt-2.diff:582-583`). The fixture never puts a failure line and an unprotected result line in competition (`attempt-2.diff:1591-1599`). `_review` has the same weakness over the cap: a blocking finding that comes first takes the slot, and a later failing verdict is not remembered (`attempt-2.diff:498-507`). | Protect both lines in `_transcript` and `_review` (steps 6 and 7). |
| T5.AC6 | met (`review-2.md:15-15`) | The reader changes, so measure again and rewrite the record (step 10). |
| T5.AC7 | met (`review-2.md:16-16`) | Still one function and one row. The function now receives the reader, and a new kind cannot pass by default (step 9). |

differs-by: `pass` is no longer worked out by each kind from flags that default to success; one shared reader (`Scan`) that every kind must read through grants it, only when every byte was handed out, a kind explicitly said "pass", and no non-blank text came after that statement.

steps:
1. Restore the failed attempt's `src/superclaude/cli/evidence/summarize.py`, `tests/evidence/conftest.py` and all `tests/evidence/test_summarize_*.py` files with `git show 340f9a1e24605659b6888101df645d512fa907a7:<path>`. Keep `Keep`, `_fit`, `_blocks`, `_Slot`, `Summary`, the first-lines redaction and the `summarize` signature unchanged.

2. Write the new tests first (step 9) and see F2.7 and F2.8 fail. Then replace `_chunks` and `_lines` with this class. `_segments` stays.
   ```python
   FAIL, PASS, UNCLEAR = "fail", "pass", "unclear"

   class Scan:
       """The only way a kind reads the raw copy, and the only source of a pass."""
       def __init__(self, path):
           self.path, self.here = path, (0, b"")
           self.failed = None  # the first failing line
           self.passed = self.unclear = self.whole = False

       def chunks(self):
           number, starts = 0, True
           with open(self.path, "rb") as handle:
               while chunk := handle.readline(_CHUNK):
                   number += starts
                   yield number, chunk, starts
                   starts = chunk.endswith(b"\n")
           self.whole = True

       def lines(self):
           for number, chunk, starts in self.chunks():
               if not starts:  # the rest of an over-long line is not examined
                   self.unclear = True
                   continue
               self.here, parts = (number, _clean(chunk)), _segments(chunk)
               if any(part.strip() for part in parts):
                   self.passed = False  # a pass stands only while nothing follows it
               yield *self.here, parts

       def say(self, *signals):
           if FAIL in signals:
               self.failed = self.failed or self.here
           self.unclear |= UNCLEAR in signals
           if signals:
               self.passed = signals[-1] == PASS

       def judge(self, says, parts):
           self.say(*[says(part) for part in parts if part.strip()])
   ```

3. Remove `failing`, `passed` and `unread` from `Pick`, and make `recognized` default to `False`. Each kind sets it explicitly; it now only drives the `complete:` line. `summarize` builds `scan = Scan(raw)`, calls `row.pick(scan)` and passes `scan` to `_result`. In `_result`, use `scan.failed` where `pick.failing` was, and `proven = recognized and scan.whole and scan.passed and not scan.unclear`. Leave the order of the other rules alone.

4. `_command` and `_lint`: use one shared `_trouble(part)`, so that a line worth keeping as an error also blocks a pass.
   - First replace harmless text with a space using a new `_HARMLESS` pattern. Then return `FAIL` if `_FAILING_LINE` or `_FAILING_WORD` matches, `UNCLEAR` if `_ERRORISH` is found, else `None`.
   - Widen `_ERRORISH` with exception, denied, panic, abort, killed, crash, segmentation, not found, no such file, cannot, could not, unable to, timed out.
   - `_HARMLESS` covers only these: `Found N errors (N fixed, 0 remaining).`; a zero or "no" count of errors or failures at the start of the part, after punctuation, or after "with", "found" or "and"; `errors: 0` and `failures=0`; and file names with a fixed list of extensions.
   - Do not treat a bare `0 failed` after another word as harmless, because "step 0 failed" is a failure.
   - Start the file-name branch with `(?<![\w./-])`. Without it, a 200,000-byte line takes quadratic time.
   - `_command` judges every line with `_trouble`, sets `recognized=True` and calls `scan.say(PASS)` after the loop, since exit zero is its success signal.
   - `_lint` judges with a function that returns `PASS` for `_LINT_PASSED`, `FAIL` for `_LINT_DIAGNOSTIC` or `_LINT_FAILED`, else `_trouble(part)`. Remove the open `.*` endings from the `Success: no issues found` and `0 errors, N warnings` forms. `recognized` is true when a result line was found. `_LINT_FIXED` goes away.

5. `_pytest` and `_diff`:
   - `_pytest` judges each line with its existing failure patterns, keeping the `_PY_PASSED_ID` removal. Each place that set `pick.failing` calls `scan.say(FAIL)`. At a result line, say `FAIL` if `_PY_FAILED` matches, else `PASS` if `_PY_PASSED` matches, else nothing. Keep `unfinished` only for `recognized`.
   - `_diff` skips content lines (first part starts with `+`, `-` or a space). For any other non-blank part, say `FAIL` for `_DIFF_FAILED`, nothing for a known diff line, else `UNCLEAR`.
   - Known diff lines: `diff`, `index <hex>`, `@@`, mode, similarity, rename and copy lines, `Binary files`, `\ No newline`, `Only in`, `commit <hex>`, `Merge:`, `Author:`, `Date:`, numstat rows and `warning:`. Accept encoded binary lines only between a `literal N` or `delta N` line and the next blank line.
   - After the loop, set `recognized` as today and call `scan.say(PASS)` only when it is true.

6. `_review`: keep the heading logic, but report through `scan.say`.
   - Blocking findings and failing verdicts say `FAIL`; other stated verdicts say `UNCLEAR`. A part that starts with `error: `, `fatal: ` or `Traceback (most recent call last)` also says `FAIL`, and so does a criterion line marked `unmet`.
   - Remember a passing verdict in a local flag and call `scan.say(PASS)` after the loop, because findings may follow a verdict.
   - Set `stated` for every verdict line, failing ones included. Add both `scan.failed` and `stated` to the `OUTCOME` bucket.

7. `_transcript`: delete the `final`, `unknown` and `failed` bookkeeping and judge each line with `_said`, returning the three signals.
   - In `_said`, accept a JSON success only when `is_error` is absent or `False`.
   - `recognized` is `bool(scan.failed or (scan.passed and not scan.unclear))`.
   - Add every line that states a result to `END`. Add both `scan.failed` and the last result line to `OUTCOME`, and use the last non-blank line only when neither exists. This closes F2.8.

8. `_prompt` iterates `scan.chunks()`, returns `recognized=True` for a valid saved prompt, and never says `PASS`.

9. Tests:
   - In `test_summarize_never_pass.py` add a `PASSING` table with one passing sample per kind, and assert its keys equal `set(KINDS) - {"prompt"}`. For every kind, assert the sample alone is `pass`, and that the sample followed by `b"x" * 300_000 + b"\rerror: boom\n"` or by `b"error: boom\n"` is `fail` or `error`. The first case is F2.7, now covered for every kind.
   - Add never-pass rows: `Connection refused`, `Operation failed` and `step 0 failed` for command; `JSON_OK + b"API Error: 500\n"` for transcript; the lint and pytest success lines followed by `Killed`; a valid diff followed by `sh: 1: x: Permission denied`.
   - Add the F2.8 case from `review-2.md:19-19`, and an over-the-cap review whose first blocking finding comes before `Verdict: issues`. Assert both lines are kept in each.
   - Fake kind: change the function to read `scan.chunks()` and assert its result is `error`. Add a second fake kind that says `PASS` and stops after the first line, and assert it is not `pass`.
   - Three old expectations become `error` on purpose: the command fixture with `an error happened` (`attempt-2.diff:944-951`), the transcript whose result line has 100 more lines after it (`attempt-2.diff:1590-1600`), and the command line with a literal `\rerror: here` (`attempt-2.diff:1221-1221`). Move that last one out of the "is a pass" table and assert exactly `error`; `fail` would mean the line was split.

10. Run `uv run pytest tests/evidence -q -p no:cacheprovider` and `uv run ruff check src/superclaude/cli/evidence tests/evidence`. Rewrite `./artifacts/t5-memory.md` with the newly measured peaks. If any peak is over 64 MiB, stop and report it.

11. Accepted limits, to state in the module docstring:
    - The new design prefers a false `error` to a false `pass`. A valid diff or transcript with a line over 200,002 bytes, or a pytest or lint run with a closing message after its result line, is recorded as `error` at exit zero.
    - A `command` that exits zero and reports failure with none of the listed words is still `pass`, because exit zero is that kind's only success signal.

attempt-2.diff is now the summary attempt-2.md; the line numbers cited here refer to the full copy, .dev/evidence/TASK-WF-designSpecR1-20261223-034832/attempt-2-20261223T121932Z-de199dfb.log.
