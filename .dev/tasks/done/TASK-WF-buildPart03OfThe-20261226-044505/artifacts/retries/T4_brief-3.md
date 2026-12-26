pick: advice-3-a.md; runner-up: advice-3-b.md; reason: 1 vs 0 review findings cited
## Task 4: Write `report` in `score.py`
AC ids: T4.AC1 to T4.AC13 are the 13 bullets of the block below, in order.
Acceptance criteria:
- A test builds 24 made-up pairs that pass and shows that the text ends with the line `PASS`, holds one run row per side of each pair and one pair row per pair, and names each of the four pass lines with `met`.
- A test builds a failing set and shows that the text ends with `FAIL` and that the line that failed carries `not met` with its number.
- A test with four left-out pairs shows that the text ends with `incomplete`, lists each left-out pair with its sides and reasons and still shows the four pass lines; and that a left-out pair with a kept valid line shows that line's added lines and tokens with the words that it counts on neither side.
- A test shows the run row (findings M4 and M8): a not-accepted run shows its `reason` text; the four token kinds appear as four separate figures; `served` of two ids, one of them twice, prints the two ids once each; `repair` true prints `yes`; a side B line with `rulings` prints both counts; and a line without `served`, `repair` and `rulings`, or with `rulings` of a text, prints `not recorded` for each and raises nothing. A run row prints `added.chars`; a line without it, and a line with `added.chars` of -1, each print `not recorded` for it (R2:M5).
- A test shows the lists: a broken run with its reason, a late line, a pair where B is accepted and A is not (in its own row, with the words that it is not a win), an entry of `cases["replaced"]` with its reason (the lines of its `by` case are accepted while a line of the replaced case makes `report` raise), and the pairs not run named by case and repeat.
- A test shows the half-run row on the stop state of 7 both-accepted pairs that are not wins plus a pair whose A line is valid and not accepted and whose B has one broken line (M3): that A run has its row in the table of runs that did not finish, with its reason, added lines and four token kinds and the words that it counts in no pass line, and the text ends with `FAIL`.
- A test shows the spread on known values: for lines added by A of 10, 20, 30, 40 and 50 over five both-accepted pairs the row holds 10, 20, 30, 40 and 50; and the token total of a side includes a broken line's tokens, counting a token kind that the broken line lacks as 0.
- A test (R2:M6): three both-accepted pairs with A tokens 1, 100, 100 and B tokens 2, 50, 300 show a median ratio of 2, not the 1/2 that dividing the two side medians gives.
- Tests show superseded lines (M2): a pair that was left out and run again lists its old lines with their reasons, and their tokens are in the superseded figure and change no pass line; a superseded line with no `case`, a `side` of `C` and `tokens` of a text raises nothing; and a side with three broken lines of 10 tokens totals 30.
- Tests show that the report is still written in the thin cases (finding M5), each ending in the verdict of `pass_rule` for the same input: an empty list of lines (24 pairs not run, `incomplete`); broken lines only; complete pairs with no both-accepted pair (every spread row reads `no both-accepted pair`, the median ratio and the range read `none`); exactly one both-accepted pair (each spread row shows its one value five times); a both-accepted pair whose A token sum is 0 (the ratio names one skipped pair and nothing raises); a side with no accepted run (`no accepted run`); and the stop state of 16 complete pairs with 1 both-accepted, which ends with `FAIL`.
- A test shows that the text holds the line on cases that changed no product file with the two numbers of the plan values, every text of `differences` under its heading, and the three claim sentences word for word.
- A test shows that the text holds the section `## In plain words` with its three labelled lines, and no line that starts with a checkbox.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the summary of the failing-first run is `./artifacts/t4-red.md`, of the passing run `./artifacts/t4-green.md`.
Steps:
1. Do not re-create `TOO_LARGE`, and leave `whole()` as Task 1 wrote it. Do not use the reviewer's suggested fix (print `not recorded` for a large whole number). The task text says a whole number in a superseded line is "printed as it is", and a token kind is added whenever it is a whole number that is not negative.
2. Make one input change, in `number()`: `return type(value) in (int, float) and value >= 0 and value != math.inf`. Then `pairs` itself refuses infinity; not-a-number already fails `>= 0`. Do not call `math.isfinite`, because it raises on a huge whole number.
3. Add `from decimal import Decimal` and `quantiles`, then these formatters. `str()` refuses a whole number of more than 4300 digits, while `str(Decimal(n))` should print it in full. I have not run this; the test in step 7 proves it.
   ```python
   def show(value: object) -> str:
       """A number of any size, rounded to four decimals for reading; str() alone refuses over 4300 digits."""
       units = round(Fraction(value) * 10_000)
       full, rest = divmod(abs(units), 10_000)
       return "-" * (units < 0) + str(Decimal(full)) + (f".{rest:04}".rstrip("0") if rest else "")


   def part(cut: Fraction) -> str:
       """A cut as a fraction and a percentage."""
       below = f"/{show(cut.denominator)}" if cut.denominator > 1 else ""
       return f"{show(cut.numerator)}{below} ({show(cut * 100)}%)"


   def cell(value: object) -> str:
       """A text on one line that a table and a UTF-8 file can hold, a whole number in full, else `not recorded`."""
       if type(value) is int:
           return show(value)
       if not isinstance(value, str):
           return NOT_RECORDED
       return " ".join(value.splitlines()).replace("|", "/").encode("utf-8", "replace").decode()
   ```
4. In `pass_rule`, change only two number texts, because they also call `str()` on values of any size. The cut text becomes `median cut {part(held['cut'])} over {n} pairs, at least {part(CUT_MIN)}`. The token text becomes `median tokens B {show(held['tokens']['B'])}, A {show(held['tokens']['A'])}`. Change nothing else there.
5. Rebuild `report` and its helpers with the sections, order and wording of attempt-2.md:66-210, with these replacements:
   - Drop `clean` and `seen`. Every text from a line, the case file or `plan["differences"]` goes through `cell`, including the case name in `run_row`, in the pair table, in `name()` and in the list of pairs not run. An empty reason still prints `-` in run rows and in the late list.
   - A superseded line prints `f"{key} {cell(x.get(key))}"` for its five fields.
   - Every number read from a line, or computed from one, goes through `show`. That covers added total, code and tests, `added.chars`, the four token kinds, seconds, ruling counts, token totals, tokens per accepted result, ratios and summed seconds. The two `no_product_change` numbers do too. Leave no bare `str()` or f-string on such a value.
6. Make the arithmetic exact. Turn every value in `measures` into a `Fraction` before `five` calls `quantiles`, because `quantiles` on plain whole numbers divides into floats and can overflow. Sum seconds as `sum((Fraction(x.get("seconds", 0)) for x in live if x["side"] == s), Fraction(0))`. The Wilson range may stay in floats, because it reads only pair counts.
7. Write the tests first. Reuse those at attempt-2.md:221-391, but replace the one at attempt-2.md:246-266, which asserts the dropped bound. Extend the thin-case test to all seven spread rows. Add one test that builds these inputs inside its body (pytest may try to print a huge number used directly as a parameter), with `BIG = 10 ** 5000`:
   - a superseded line with `BIG` in each of `case`, `side`, `repeat`, `state` and `reason`: the text holds `"case 1" + "0" * 5000`;
   - a superseded line with `-BIG` as `repeat`, and one with `None`, `1.5`, `True`, `[]` and `{}` in the five fields: each of those five prints `not recorded`;
   - a superseded line of side A with `BIG` input tokens: the superseded figure for A shows it in full;
   - two both-accepted pairs with `BIG` in seconds, in added total, code, tests and chars, in all token kinds and in the ruling counts;
   - two both-accepted pairs with seconds of `1.7e308` on each line;
   - a run whose reason is `"a\r\nb\u2028c|d\ud800"`: its row stays on one line.

   For each input assert that the last line equals `rule(lines)["verdict"]` and that `text.encode("utf-8")` works. Also assert that infinity and not-a-number as `seconds` raise `ValueError`, that seconds of `123456.5` print as `123456.5`, and that a pair with A 10 and B 15 shows the cut `-1/2 (-50%)`.
8. Capture the failing run to `./artifacts/t4-red.md` before writing `report`, using the evidence command in the plan's Constraints.
9. Before the final run, read `report`, `run_row`, `five` and `pass_rule` once from top to bottom. Confirm that every value taken from `lines`, `cases` or `plan` reaches the text only through `show`, `part` or `cell`. The exceptions are values already known to be small: `side`, `repeat` and `state` of checked lines, pair counts, and the allowance.
10. Run `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` captured to `./artifacts/t4-green.md`, then `uv run ruff check .dev/eval-workspaces/exp-subtract-first/`. All tests of Tasks 1 to 3 must pass unchanged.
differs-by: The report prints every value through two formatters that work for any size, and computes on exact fractions, with no upper bound on input. Earlier attempts narrowed the input (attempt-2.md:26, attempt-2.md:35, attempt-2.md:40) or guarded one formatter (attempt-2.md:79-82), so each review found the next unguarded spot.
