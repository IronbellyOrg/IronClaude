model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: GPT spawn path: none verified; served by claude-opus-5-6
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Not missed, judged met (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/review-2.md:3) | Keep layout and test; run and pair cells go through the new printer (steps 3, 5) |
| T4.AC2 | Not missed, judged met (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/review-2.md:4) | Keep the test; the numbers in `pass_rule` go through the new printer (step 4) |
| T4.AC3 | Not missed, judged met (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/review-2.md:5) | Keep layout and test |
| T4.AC4 | Not missed, judged met (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/review-2.md:6) | Keep the row and test; characters and ruling counts of any size are printed, not refused |
| T4.AC5 | Not missed, judged met (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/review-2.md:7) | Keep the lists and test; case names and reasons go through the new printer |
| T4.AC6 | Not missed, judged met (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/review-2.md:8) | Keep layout and test |
| T4.AC7 | Not missed, judged met (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/review-2.md:9) | Keep the test; compute the spread on exact fractions (step 5) |
| T4.AC8 | Not missed, judged met (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/review-2.md:10) | Keep code and test |
| T4.AC9 | Judged met (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/review-2.md:11), but the open blocker is here: a superseded whole number goes to a bare `str()` (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/attempt-2.md:145-146 and :90-91) | Print it in full through the new printer; add the oversize test (step 2b) |
| T4.AC10 | Judged met (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/review-2.md:12), but the test asserts only two spread rows, then one (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/attempt-2.md:362-364) | Assert all seven spread rows in both cases (step 1) |
| T4.AC11 | Not missed, judged met (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/review-2.md:13) | Keep text and test |
| T4.AC12 | Not missed, judged met (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/review-2.md:14) | Keep text and test; every list item stays on one line |
| T4.AC13 | Not missed: 170 tests passed (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/extras-2.md:8), but none gave a superseded line an oversize number | Capture new failing and passing runs (steps 2, 6) |

differs-by: The report accepts numbers of any size, because one function turns every value into text and all report arithmetic uses exact fractions. Earlier attempts instead refused large inputs or guarded single places (/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/attempt-2.md:26-40 and :77-91).

steps:
1. Add the report tests to `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/tests/test_score.py`. Start from the ones at `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/attempt-2.md:221-391`, with two changes:
   - Leave out the test at lines 246-266, which expects large numbers to be refused. Keep only its 123456.5 seconds check.
   - In the thin-case test, assert all seven spread rows, both with no both-accepted pair and with exactly one.
2. Add the tests below, then capture the failing run to `./artifacts/t4-red.md` before writing any code. The capture command replaces the old file. Build `huge = 10 ** 5000` inside each test body, never in `parametrize`, because pytest would try to print it as a test name. Compare with `"1" + "0" * 5000`, never with `str(huge)` or an f-string.
   - a. Two complete pairs with `huge` in, one field at a time: `added.total`, `added.code`, `added.tests`, `added.chars`, each token kind, `seconds` (while another line has decimal seconds), and both `rulings` counts of a side B line. `report` returns a text that holds the digits and ends with the verdict of `pass_rule`.
   - b. Superseded lines with `huge` in each of `case`, `side`, `repeat`, `state` and `reason`, and one of side A with a `huge` token kind. The digits are printed, the superseded token total includes them, and nothing raises. A `repeat` of -1 prints `-1`, and one of true prints `not recorded`.
   - c. A case file whose `scored` list is `list(range(12))`, with one complete pair of case 0. `pairs` accepts this, so `report` must return a text.
   - d. A `reason` holding a pipe, a carriage return with a newline, and the lone surrogate `"\ud800"`. The run stays one table row and `text.encode("utf-8")` works.
   - e. `seconds` of infinity and of not-a-number raise `ValueError`.
3. In `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/eval-workspaces/exp-subtract-first/score.py`, add no size limit and leave `whole()` as it is. In `number()`, change only the range test to `0 <= value < math.inf`; Python compares whole numbers of any size with infinity exactly. Import `Decimal` and `quantiles`, then add:
   ```python
   def plain(value: object) -> str:
       """Any value as one line of text: the only place where a recorded value becomes text."""
       if isinstance(value, Fraction):
           top, under = plain(value.numerator), plain(value.denominator)
           return top if under == "1" else f"{top}/{under}"
       # str() refuses a whole number of more than 4300 digits, Decimal does not
       return " ".join((str(Decimal(value)) if type(value) is int else str(value)).splitlines())


   def show(value: int | float | Fraction) -> str:
       """A number rounded to four decimals for reading, by exact arithmetic; nothing is decided on it."""
       scaled = round(Fraction(value) * 10_000)
       units, rest = divmod(abs(scaled), 10_000)
       return f"{'-' if scaled < 0 else ''}{plain(units)}.{rest:04}".rstrip("0").rstrip(".")


   def part(cut: Fraction) -> str:
       """A cut as a fraction and a percentage."""
       return f"{plain(cut)} ({show(cut * 100)}%)"
   ```
4. In `pass_rule`, change only the number texts. Use `part()` for the median cut and for `CUT_MIN`, and `plain()` for the two token medians. Do not change the order of the verdict branches or the `why` sentences, as attempt 2 did at `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/attempt-2.md:55-56`; task 2 fixes that order.
5. Write `report` with the layout and helpers at `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart03OfThe-20261226-044505/artifacts/retries/T4/attempt-2.md:66-210`, with these changes:
   - Drop `clean`, and replace its `show` and `part` with those of step 3.
   - Pass every value taken from `lines`, `cases` or `plan` through `plain`, `show` or `part` before it enters an f-string or a join. This includes case names, the added counts, `added.chars`, the token kinds, the ruling counts, the token totals, the reasons and the `differences` texts.
   - In `table()`, replace a pipe inside a cell with `\|`. Lists keep the pipe as it is.
   - In `seen()`, return `plain(line[key])` for a text or a whole number of any size, else `not recorded`. Do not use the reviewer's suggested fix (`not recorded` for large numbers): line 191 of the plan says a whole number is printed as it is.
   - Convert every spread value and every `seconds` value to `Fraction` before `sum`, `median` or `quantiles`, so no whole number is turned into a floating value.
   - End with `return "\n".join(out).encode("utf-8", "replace").decode("utf-8")`, so the file can always be written.
6. Read `report`, `run_row`, `pass_rule` and their helpers once more. Confirm that no recorded value reaches `str()`, `int()`, `float()` or an f-string outside `plain`, `show` and `part`. Then run `uv run ruff check .dev/eval-workspaces/exp-subtract-first/` and capture the passing full test run to `./artifacts/t4-green.md`.

I only read files and ran nothing, so the code in step 3 is untested; the tests in step 2 are its check. The plan values are assumed to have passed `plan_values`, so a plan with missing keys is not covered.
